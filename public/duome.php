<?php
/**
 * Duolingo words via duome.eu (unofficial Duolingo statistics site).
 * GET /duome.php?user=<Duolingo username>
 *
 * Fetches the public duome profile (for the user's duome id) and the Dutch word list,
 * and returns them as JSON. The browser parses the pages (assets/js/woorden.js) and keeps
 * the words ONLY on the device. Nothing is stored or logged here.
 *
 * Fallbacks when duome changes or blocks us: the progress page also accepts a pasted
 * word list and a saved duome page.
 */
declare(strict_types=1);

header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
header('X-Robots-Tag: noindex');

function out(int $status, array $data): never
{
    http_response_code($status);
    echo json_encode($data, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES);
    exit;
}

$user = (string)($_GET['user'] ?? '');
// Duolingo usernames: letters, digits, _ . - (we only ever build duome.eu URLs from it)
if (!preg_match('/^[A-Za-z0-9_.\-]{1,40}$/', $user)) {
    out(400, ['ok' => false, 'error' => 'username']);
}

function fetch_page(string $url): array
{
    $ua = 'LeerNL/1.0 (self-hosted Dutch learning app; imports a learner\'s own word list)';
    if (function_exists('curl_init')) {
        $c = curl_init($url);
        curl_setopt_array($c, [
            CURLOPT_RETURNTRANSFER => true, CURLOPT_FOLLOWLOCATION => true, CURLOPT_MAXREDIRS => 3,
            CURLOPT_CONNECTTIMEOUT => 8, CURLOPT_TIMEOUT => 25, CURLOPT_USERAGENT => $ua,
            CURLOPT_PROTOCOLS => CURLPROTO_HTTPS, CURLOPT_REDIR_PROTOCOLS => CURLPROTO_HTTPS,
            CURLOPT_HTTPHEADER => ['Accept: text/html'],
        ]);
        $body = curl_exec($c);
        $code = (int)curl_getinfo($c, CURLINFO_RESPONSE_CODE);
        curl_close($c);
        return [$code, is_string($body) ? $body : ''];
    }
    $ctx = stream_context_create(['http' => ['timeout' => 25, 'user_agent' => $ua, 'ignore_errors' => true]]);
    $body = @file_get_contents($url, false, $ctx);
    $code = 0;
    foreach ($http_response_header ?? [] as $hdr) {
        if (preg_match('#^HTTP/\S+\s+(\d{3})#', $hdr, $m)) { $code = (int)$m[1]; }
    }
    return [$code, is_string($body) ? $body : ''];
}

[$code, $profile] = fetch_page('https://duome.eu/' . rawurlencode($user));
if ($code === 403 || $code === 429) { out(502, ['ok' => false, 'error' => 'blocked', 'status' => $code]); }
if ($code !== 200 || $profile === '') { out(502, ['ok' => false, 'error' => 'unreachable', 'status' => $code]); }

if (!preg_match('#<small class="uin">(\d+)</small>#', $profile, $m) && !preg_match('#<!--\s*[^/]+/\s*(\d+)\s*/#', $profile, $m)) {
    out(404, ['ok' => false, 'error' => 'nouser']);
}
$id = $m[1];

// Only the parts the browser needs (keeps the response small).
$head = '';
if (preg_match('#<div class="flexi profile">.*?<!--flex-->#s', $profile, $p)) { $head = $p[0]; }

[$code, $vocab] = fetch_page('https://duome.eu/vocabulary/en/dn/' . $id);
if ($code === 403 || $code === 429) { out(502, ['ok' => false, 'error' => 'blocked', 'status' => $code]); }
if ($code !== 200 || $vocab === '') { out(502, ['ok' => false, 'error' => 'unreachable', 'status' => $code]); }

// Drop Duolingo's text-to-speech buttons (we never use their audio) and scripts.
$vocab = preg_replace('#<div class="playback[^"]*"[^>]*></div>#', '', $vocab) ?? $vocab;
$vocab = preg_replace('#<script\b.*?</script>#s', '', $vocab) ?? $vocab;
$start = strpos($vocab, '<div id="words"');
if ($start !== false) { $vocab = substr($vocab, $start); }

out(200, ['ok' => true, 'user' => $user, 'id' => $id, 'profile' => $head, 'words' => $vocab]);
