<?php
/**
 * Live public data shown inside lessons (section type "live"):
 *  - peilingen:   the poll average per party for the Tweede Kamer, read from allepeilingen.com
 *                 (its numbers come from Wikipedia, CC BY-SA) — Thema 10, the Tweede Kamer lesson;
 *  - minimumloon: the gross minimum wage per hour by age, read from rijksoverheid.nl — Thema 10, the minimum wage lesson.
 *
 * The server reads the public page at most every few hours and keeps the parsed numbers in a small cache file in the
 * temp folder (public data only — nothing about visitors is stored). When the page can't be read or its layout
 * changed, the last good cache is used, and otherwise the snapshot committed in public/data/live/*.json.
 * Every result says where it came from (`via`: live / cache / snapshot) and when it was read.
 */
declare(strict_types=1);

const LIVE_UA = 'LeerNL/1.0 (self-hosted Dutch learning app; shows public numbers in a lesson, cached for hours)';

/** GET a public https page; null on any failure. Short timeouts: a lesson page must never hang on it. */
function live_fetch(string $url): ?string
{
    if (function_exists('curl_init')) {
        $c = curl_init($url);
        curl_setopt_array($c, [
            CURLOPT_RETURNTRANSFER => true, CURLOPT_FOLLOWLOCATION => true, CURLOPT_MAXREDIRS => 3,
            CURLOPT_CONNECTTIMEOUT => 3, CURLOPT_TIMEOUT => 6, CURLOPT_USERAGENT => LIVE_UA,
            CURLOPT_PROTOCOLS => CURLPROTO_HTTPS, CURLOPT_REDIR_PROTOCOLS => CURLPROTO_HTTPS,
            CURLOPT_HTTPHEADER => ['Accept: text/html', 'Accept-Language: nl'],
        ]);
        $body = curl_exec($c);
        $code = (int) curl_getinfo($c, CURLINFO_RESPONSE_CODE);
        curl_close($c);
        return is_string($body) && $code === 200 ? $body : null;
    }
    $ctx = stream_context_create(['http' => ['timeout' => 6, 'user_agent' => LIVE_UA, 'header' => "Accept: text/html\r\n"]]);
    $body = @file_get_contents($url, false, $ctx);
    return is_string($body) && $body !== '' ? $body : null;
}

/** Plain number from Dutch notation: "29,3" → 29.3, "€ 15,29" → 15.29, "1.234,5" → 1234.5. */
function live_number(string $s): ?float
{
    if (!preg_match('/-?\d[\d.]*(?:,\d+)?/', str_replace("\u{2212}", '-', $s), $m)) return null;
    return (float) str_replace(['.', ','], ['', '.'], $m[0]);
}

function live_dom(string $html): DOMXPath
{
    $doc = new DOMDocument();
    libxml_use_internal_errors(true);
    $doc->loadHTML('<?xml encoding="utf-8"?>' . $html, LIBXML_NONET | LIBXML_NOWARNING | LIBXML_NOERROR);
    libxml_clear_errors();
    return new DOMXPath($doc);
}

function live_text(DOMNode $n): string
{
    return trim(preg_replace('/\s+/u', ' ', $n->textContent));
}

/**
 * allepeilingen.com front page: <table> with the header Partij · Peiling · Verschil · Uitslag (checked 2026-12-22).
 * Columns are found by their header text, so a new column or another order doesn't break it.
 * @return array{parties: list<array{name:string,poll:float,result:int}>, newest: string}|null
 */
function live_parse_peilingen(string $html): ?array
{
    $x = live_dom($html);
    foreach ($x->query('//table') as $table) {
        $head = [];
        foreach ($x->query('.//tr[th]|.//thead//tr', $table) as $tr) {
            foreach ($x->query('./th|./td', $tr) as $i => $cell) $head[$i] = mb_strtolower(live_text($cell));
            break;
        }
        $col = fn(string $word) => array_key_first(array_filter($head, fn($h) => str_contains($h, $word)));
        $cParty = $col('partij'); $cPoll = $col('peiling'); $cRes = $col('uitslag');
        if ($cParty === null || $cPoll === null) continue;
        $parties = [];
        foreach ($x->query('.//tr[td]', $table) as $tr) {
            $cells = iterator_to_array($x->query('./td|./th', $tr));
            $name = isset($cells[$cParty]) ? live_text($cells[$cParty]) : '';
            $poll = isset($cells[$cPoll]) ? live_number(live_text($cells[$cPoll])) : null;
            if ($name === '' || $poll === null || mb_strlen($name) > 40) continue;
            $res = $cRes !== null && isset($cells[$cRes]) ? live_number(live_text($cells[$cRes])) : null;
            $parties[] = ['name' => $name, 'poll' => round($poll, 1), 'result' => (int) round($res ?? 0)];
        }
        $sumPoll = array_sum(array_column($parties, 'poll'));
        if (count($parties) >= 5 && $sumPoll > 100 && $sumPoll <= 151) {
            $newest = '';
            if (preg_match('/nieuwste van (\d{1,2} \w+ \d{4})/u', live_text($x->document->documentElement), $m)) $newest = $m[1];
            return ['parties' => $parties, 'newest' => $newest];
        }
    }
    return null;
}

/**
 * rijksoverheid.nl "Bedragen minimumloon <year>": a table Leeftijd · Minimumloon per uur. When there are several
 * tables (from 1 January and from 1 July), the last one is the newest.
 * @return array{rows: list<array{age:string,min:int,hour:float}>, from: string}|null
 */
function live_parse_minimumloon(string $html): ?array
{
    $x = live_dom($html);
    $best = null;
    foreach ($x->query('//table') as $table) {
        $rows = [];
        foreach ($x->query('.//tr[td]', $table) as $tr) {
            $cells = iterator_to_array($x->query('./td|./th', $tr));
            if (count($cells) < 2) continue;
            $age = live_text($cells[0]);
            $hour = live_number(live_text($cells[count($cells) - 1]));
            if (!preg_match('/(\d{2})\s*jaar/u', $age, $m) || $hour === null || $hour <= 0 || $hour > 100) continue;
            $rows[] = ['age' => $age, 'min' => (int) $m[1], 'hour' => round($hour, 2)];
        }
        if (count($rows) < 5) continue;
        $from = '';
        $h = $x->query('preceding::*[self::h2 or self::h3 or self::h4 or self::p][1]', $table)->item(0);
        if ($h && preg_match('/1 (januari|juli) \d{4}/u', live_text($h), $m)) $from = $m[0];
        $best = ['rows' => $rows, 'from' => $from];
    }
    return $best;
}

/**
 * Cached live data. $kind: peilingen | minimumloon.
 * @return array the parsed data + via (live|cache|snapshot), read (date), source (url)
 */
function live_data(string $kind): array
{
    $ttl = ['peilingen' => 6 * 3600, 'minimumloon' => 24 * 3600][$kind] ?? 3600;
    $dir = sys_get_temp_dir() . '/leernl-live';
    $file = "$dir/$kind.json";
    $cached = is_file($file) ? json_decode((string) file_get_contents($file), true) : null;
    if (!empty($cached['data']) && time() - (int) ($cached['ts'] ?? 0) < $ttl) return $cached['data'] + ['via' => 'cache'];

    $year = (int) date('Y');
    $sources = $kind === 'peilingen'
        ? ['https://www.allepeilingen.com/']
        : ["https://www.rijksoverheid.nl/onderwerpen/minimumloon/bedragen-minimumloon/bedragen-minimumloon-$year",
           'https://www.rijksoverheid.nl/onderwerpen/minimumloon/bedragen-minimumloon/bedragen-minimumloon-' . ($year - 1)];
    $tries = (int) ($cached['tries'] ?? 0);
    // after a failed read, wait 30 minutes before trying again (the cache or snapshot is shown meanwhile)
    if (!$cached || time() - (int) ($cached['tried'] ?? 0) > 1800) {
        foreach ($sources as $url) {
            $html = live_fetch($url);
            $data = $html === null ? null : ($kind === 'peilingen' ? live_parse_peilingen($html) : live_parse_minimumloon($html));
            if ($data) {
                $data += ['source' => $url, 'read' => date('Y-m-d H:i')];
                if (!is_dir($dir)) @mkdir($dir, 0775, true);
                @file_put_contents($file, json_encode(['ts' => time(), 'tried' => time(), 'data' => $data], JSON_UNESCAPED_UNICODE));
                return $data + ['via' => 'live'];
            }
        }
        if (!is_dir($dir)) @mkdir($dir, 0775, true);
        @file_put_contents($file, json_encode(['ts' => (int) ($cached['ts'] ?? 0), 'tried' => time(), 'tries' => $tries + 1, 'data' => $cached['data'] ?? null], JSON_UNESCAPED_UNICODE));
    }
    if (!empty($cached['data'])) return $cached['data'] + ['via' => 'cache'];
    $snap = load_json("live/$kind.json") ?? [];
    unset($snap['_readme']);
    return $snap + ['read' => $snap['fetched'] ?? '', 'via' => 'snapshot'];
}
