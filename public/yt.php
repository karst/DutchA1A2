<?php
/**
 * YouTube search for the Liedjes page: GET /yt.php?q=artist+title
 * Needs the environment variable YOUTUBE_API_KEY (YouTube Data API v3). The key stays on the server.
 * Without a key it answers {"ok":false,"error":"nokey"} and the page asks for a pasted link instead.
 * Nothing is stored or logged. Each search costs 100 of the free 10,000 daily quota units.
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

$key = getenv('YOUTUBE_API_KEY') ?: '';
if ($key === '') { out(200, ['ok' => false, 'error' => 'nokey']); }

$q = trim((string)($_GET['q'] ?? ''));
if ($q === '' || mb_strlen($q) > 120) { out(400, ['ok' => false, 'error' => 'query']); }

$url = 'https://www.googleapis.com/youtube/v3/search?' . http_build_query([
    'part' => 'snippet', 'type' => 'video', 'maxResults' => 6, 'videoEmbeddable' => 'true',
    'regionCode' => 'NL', 'relevanceLanguage' => 'nl', 'q' => $q, 'key' => $key,
]);
$ctx = stream_context_create(['http' => ['timeout' => 15, 'ignore_errors' => true]]);
$body = @file_get_contents($url, false, $ctx);
$code = 0;
foreach ($http_response_header ?? [] as $hdr) {
    if (preg_match('#^HTTP/\S+\s+(\d{3})#', $hdr, $m)) { $code = (int)$m[1]; }
}
$data = is_string($body) ? json_decode($body, true) : null;
if ($code === 403) { out(502, ['ok' => false, 'error' => 'quota']); }
if ($code !== 200 || !is_array($data)) { out(502, ['ok' => false, 'error' => 'unreachable', 'status' => $code]); }

$items = [];
foreach ($data['items'] ?? [] as $it) {
    $id = $it['id']['videoId'] ?? '';
    if (!preg_match('/^[A-Za-z0-9_-]{11}$/', $id)) { continue; }
    $s = $it['snippet'] ?? [];
    $items[] = [
        'id' => $id,
        'title' => html_entity_decode((string)($s['title'] ?? ''), ENT_QUOTES | ENT_HTML5, 'UTF-8'),
        'channel' => html_entity_decode((string)($s['channelTitle'] ?? ''), ENT_QUOTES | ENT_HTML5, 'UTF-8'),
    ];
}
out(200, ['ok' => true, 'items' => $items]);
