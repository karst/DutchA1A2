<?php
/**
 * Shared helpers + page chrome (top app bar, footer) for PHP pages.
 * This folder is not web-accessible (see docker/apache.conf).
 */

declare(strict_types=1);

const DATA_DIR  = __DIR__ . '/../data';
const AUDIO_DIR = __DIR__ . '/../audio';
const ICONS     = '/assets/icons/icons.svg';

/**
 * Static file URL with a fingerprint of its contents: /assets/js/app.js?v=1a2b3c4d.
 * Cloudflare turns our "no-cache" into a 4-hour browser cache for .js/.css/.svg, so after an update browsers
 * could mix a new page with old scripts. A changed file gets a new URL, so no cache can hand out the old one.
 */
function asset(string $path): string
{
    static $memo = [];
    if (!isset($memo[$path])) {
        $file = __DIR__ . '/..' . $path;
        $memo[$path] = is_file($file) ? $path . '?v=' . hash_file('crc32b', $file) : $path;
    }
    return $memo[$path];
}
/** <meta> that tells the scripts the versioned icon sprite URL (read by palette.js → window.LEERNL_ICONS). */
function icons_meta(): string
{
    return '  <meta name="leernl-icons" content="' . h(asset(ICONS)) . '">' . "\n";
}

function h(?string $s): string
{
    return htmlspecialchars((string) $s, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
}

function icon(string $name, string $class = 'icon'): string
{
    return '<svg class="' . h($class) . '" aria-hidden="true"><use href="' . asset(ICONS) . '#' . h($name) . '"/></svg>';
}

function load_json(string $relPath): ?array
{
    $path = DATA_DIR . '/' . $relPath;
    if (!is_file($path)) {
        return null;
    }
    $data = json_decode((string) file_get_contents($path), true);
    return is_array($data) ? $data : null;
}

/** Same rules as slug() in lesson.js — keep them in sync. */
function audio_slug(string $text): string
{
    $t = mb_strtolower($text, 'UTF-8');
    if (class_exists('Normalizer')) {
        $t = Normalizer::normalize($t, Normalizer::FORM_D);
        $t = preg_replace('/\p{Mn}+/u', '', $t);
    } else {
        $t = strtr($t, ['é' => 'e', 'è' => 'e', 'ë' => 'e', 'ê' => 'e', 'á' => 'a', 'à' => 'a', 'ä' => 'a',
            'ó' => 'o', 'ö' => 'o', 'ô' => 'o', 'ú' => 'u', 'ü' => 'u', 'í' => 'i', 'ï' => 'i']);
    }
    $t = preg_replace('/[^a-z0-9]+/', '-', $t);
    return trim((string) $t, '-');
}

/**
 * Which recordings a lesson needs, in order of appearance.
 *  - native: Dutch speaker, no accent — <slug>.nl.mp3 — used for LISTENING
 *  - accent: English-accent version   — <slug>.mp3    — used for REPEATING
 * Rules must match lesson.js: vocab + info examples = both, text lines + listen = native,
 * say + repeat = accent.
 * @return array{native: array<string,string>, accent: array<string,string>} slug => text
 */
function lesson_audio_needs(array $lesson): array
{
    $need = ['native' => [], 'accent' => []];
    $add = function (string $text, array $variants) use (&$need) {
        if ($text === '') {
            return;
        }
        foreach ($variants as $v) {
            $need[$v][audio_slug($text)] = $text;
        }
    };
    foreach ($lesson['sections'] ?? [] as $s) {
        $type = $s['type'] ?? '';
        if ($type === 'vocab') {
            foreach ($s['items'] ?? [] as $i) { $add($i['nl'] ?? '', ['native', 'accent']); }
        } elseif ($type === 'text') {
            foreach ($s['lines'] ?? [] as $l) { $add($l['nl'] ?? '', ['native']); }
        } elseif ($type === 'info') {
            foreach ($s['examples'] ?? [] as $x) { $add($x['nl'] ?? '', ['native', 'accent']); }
        } elseif ($type === 'exercise') {
            $kind = $s['kind'] ?? '';
            foreach ($s['items'] ?? [] as $i) {
                if ($kind === 'listen') { $add($i['audio'] ?? '', ['native']); }
                if ($kind === 'say' || $kind === 'repeat') { $add($i['nl'] ?? '', ['accent']); }
                if ($kind === 'conjugate') { $add(conjugate_full($i), ['native']); }
                if ($kind === 'order') { foreach ((array) ($i['a'] ?? []) as $ans) { $add((string) $ans, ['native']); } }
            }
        }
    }
    return $need;
}

/** Conjugate exercise: the sentence with the answers filled in. Keep in sync with fullSentence() in lesson.js. */
function conjugate_full(array $item): string
{
    $want = (array) ($item['a'] ?? []);
    $i = 0;
    $out = preg_replace_callback('/___/', function () use (&$i, $want) { return $want[$i++] ?? ''; }, (string) ($item['q'] ?? ''));
    $out = preg_replace('/\s*\n\s*/', ' ', $out);
    $out = preg_replace('/\s+([.!?,])/', '$1', $out);
    return trim(preg_replace('/\s+/', ' ', $out));
}

/** Recordings the pronunciation page needs (every item: both versions). */
function uitspraak_audio_needs(array $data): array
{
    $need = ['native' => [], 'accent' => []];
    foreach ($data['sections'] ?? [] as $s) {
        foreach ($s['items'] ?? [] as $i) {
            foreach (['native', 'accent'] as $v) { $need[$v][audio_slug($i['nl'])] = $i['nl']; }
        }
    }
    return $need;
}

/** Letter names for "spell your name": Dutch voice only (listening). */
function letters_audio_needs(array $data): array
{
    $need = ['native' => [], 'accent' => []];
    foreach ($data['sections'] ?? [] as $s) {
        foreach ($s['items'] ?? [] as $i) {
            if (isset($i['name'])) { $need['native'][audio_slug($i['name'])] = $i['name']; }
        }
    }
    foreach ($data['spelling']['extra'] ?? [] as $x) { $need['native'][audio_slug($x['name'])] = $x['name']; }
    return $need;
}

/** Words for the sound drill: Dutch voice only (listening). */
function drill_audio_needs(array $data): array
{
    $need = ['native' => [], 'accent' => []];
    foreach ($data['drill']['pairs'] ?? [] as $p) {
        foreach ([$p['a'], $p['b']] as $w) { $need['native'][audio_slug($w)] = $w; }
    }
    return $need;
}

/** Landing page words: both voices. */
function landing_audio_needs(): array
{
    $words = ['Hallo', 'Dank je wel', 'Tot ziens'];
    $need = ['native' => [], 'accent' => []];
    foreach ($words as $w) { foreach (['native', 'accent'] as $v) { $need[$v][audio_slug($w)] = $w; } }
    return $need;
}

/** Dutch number words (tweeëntwintig). Keep in sync with dutchNumber() in spel.js / station.js. */
function dutch_number(int $n): string
{
    $units = ['', 'een', 'twee', 'drie', 'vier', 'vijf', 'zes', 'zeven', 'acht', 'negen'];
    $teens = ['tien', 'elf', 'twaalf', 'dertien', 'veertien', 'vijftien', 'zestien', 'zeventien', 'achttien', 'negentien'];
    $tens  = ['', '', 'twintig', 'dertig', 'veertig', 'vijftig', 'zestig', 'zeventig', 'tachtig', 'negentig'];
    if ($n < 10) { return $units[$n] ?: 'nul'; }
    if ($n < 20) { return $teens[$n - 10]; }
    $u = $n % 10; $t = intdiv($n, 10);
    if (!$u) { return $tens[$t]; }
    return $units[$u] . (str_ends_with($units[$u], 'e') ? 'ën' : 'en') . $tens[$t];
}

/**
 * Op tijd! (station game): every recorded piece per audio folder (Dutch voice only).
 * station/ = train announcements + numbers 0–59 (also used for gates, flight numbers and times),
 * schiphol/, metro/ (also the shared tram/metro phrases), tram/. Letters (track a/b, gates, airline codes)
 * reuse the recorded letter names in letters/ (aa, bee, cee …). The bus station has no audio.
 * Returns [folder => ['native' => [slug => text], 'accent' => []]] in recording order.
 */
function station_audio_groups(array $data): array
{
    $out = [];
    $add = function (string $folder, string $text) use (&$out) {
        $out[$folder] ??= ['native' => [], 'accent' => []];
        $out[$folder]['native'][audio_slug($text)] = $text;
    };
    foreach ($data['locations'] as $id => $loc) {
        if (empty($loc['folder'])) { continue; }
        $f = $loc['folder'];
        foreach ($loc['pieces'] ?? [] as $p) { $add($p['folder'] ?? $f, $p['nl']); }
        foreach ($loc['extras'] ?? [] as $p) { $add($p['folder'] ?? $f, $p['nl']); }
        foreach ($loc['destinations'] ?? [] as $d) { $add($f, $d['nl']); }
        foreach ($loc['stops'] ?? [] as $k => $d) { $add($f, is_string($k) ? $k : $d['nl']); }
        foreach ($loc['more'] ?? [] as $st) {                        // other stations: their end stations are announced
            foreach ($st['lines'] as $l) { $add($f, end($l['stops'])); }
        }
        foreach ($loc['others'] ?? [] as $o) { $add($f, $o['to']); }
        foreach ($loc['termini'] ?? [] as $t) { $add($f, $t); }
        foreach ($loc['lines'] ?? [] as $l) { foreach ($l['ends'] ?? [] as $t) { $add($f, $t); } }
    }
    for ($n = 0; $n <= 59; $n++) { $add('station', dutch_number($n)); }
    return $out;
}

/** Letter names used by Op tijd! (they live in letters/, recorded for the pronunciation page). */
const STATION_LETTERS = ['a' => 'aa', 'b' => 'bee', 'c' => 'cee', 'd' => 'dee', 'e' => 'ee', 'f' => 'ef', 'g' => 'gee',
    'h' => 'haa', 'k' => 'kaa', 'l' => 'el', 'm' => 'em', 'v' => 'vee'];

function audio_file(string $folder, string $slug, string $variant): string
{
    return $folder . '/' . audio_name($slug) . ($variant === 'native' ? '.nl.mp3' : '.mp3');
}

/**
 * File name (without .nl.mp3/.mp3) for a slug. Windows can't create a file whose name before the first dot is
 * CON, PRN, AUX, NUL, COM1–9 or LPT1–9, so "nul.nl.mp3" would break Git checkout on Windows: such slugs get
 * another file name — "nul" → "0", others get a "_" suffix. Only the FILE name changes; word and lesson ids
 * (audio_slug) stay as they are. Keep in sync with AUDIO_RESERVED in lesson.js, uitspraak.js, station-core.js,
 * tools/audio/import_studio.py + process.py (tools/test/audio-names.mjs checks this).
 */
const AUDIO_RESERVED = ['nul' => '0'];
function audio_name(string $slug): string
{
    if (!preg_match('/^(con|prn|aux|nul|com[1-9]|lpt[1-9])$/', $slug)) { return $slug; }
    return AUDIO_RESERVED[$slug] ?? $slug . '_';
}

/** Two buttons: Dutch speaker (listen) + English accent (repeat). */
function audio_pair(string $folder, string $text, string $size = 'icon-btn--sm'): string
{
    $slug = audio_slug($text);
    $out = '<div class="audio-pair">';
    foreach ([
        'native' => ['hearing', 'icon-btn--tonal audio-btn--native', 'Luister (Nederlands) · Listen (Dutch)'],
        'accent' => ['record_voice_over', 'audio-btn--accent', 'Zeg na (met accent) · Repeat (English accent)'],
    ] as $variant => [$ic, $cls, $label]) {
        $out .= '<button type="button" class="icon-btn ' . $cls . ' ' . h($size) . ' audio-btn state-layer"'
            . ' data-audio="/audio/' . h(audio_file($folder, $slug, $variant)) . '"'
            . ' aria-label="' . h($label . ': ' . $text) . '" title="' . h($label) . '">'
            . icon($ic, 'icon icon--speaker') . icon('graphic_eq', 'icon icon--eq') . '</button>';
    }
    return $out . '</div>';
}

/** A small, non-clickable copy of a sound/record button, for instructions and legends (instead of emojis). */
function btn_glyph(string $icon, string $cls, string $label): string
{
    return '<span class="btn-glyph ' . h($cls) . '" role="img" aria-label="' . h($label) . '" title="' . h($label) . '">'
        . icon($icon) . '</span>';
}

/** Legend above a lesson: what the listen / repeat (/ record) buttons do. */
function sound_legend(bool $withMic): string
{
    $items = [
        [btn_glyph('hearing', 'audio-btn--native', 'Luister · Listen'), '<b lang="nl">Luister</b> · Listen: a Dutch speaker'],
        [btn_glyph('record_voice_over', 'audio-btn--accent', 'Zeg na · Repeat'), '<b lang="nl">Zeg na</b> · Repeat after me: the same with an English accent, easy to copy'],
    ];
    if ($withMic) {
        $items[] = [btn_glyph('mic', 'audio-btn--record', 'Neem op · Record'), '<b lang="nl">Neem op</b> · Record yourself and compare with “Zeg na”. Kept on this device for the Zinnenmixer'];
    }
    $out = '<ul class="sound-legend body-medium" aria-label="Knoppen · Buttons">';
    foreach ($items as [$g, $t]) { $out .= '<li>' . $g . '<span>' . $t . '</span></li>'; }
    return $out . '</ul>';
}

/**
 * Zinnenmixer words a lesson lets you record: lesson text (vocab card / repeat chip) → word.
 * Exact match, or the word without its article ("de vader" → "vader"; the learner then says just "vader").
 * @return array<string, array{id: string, nl: string}>
 */
function lesson_mixer_words(array $lesson): array
{
    $game = load_json('spel.json');
    if (!$game) { return []; }
    $bySlug = [];
    foreach ($game['words'] as $w) { $bySlug[audio_slug($w['nl'])] = $w['nl']; }
    $out = [];
    foreach ($lesson['sections'] ?? [] as $s) {
        $isVocab = ($s['type'] ?? '') === 'vocab';
        $isRepeat = ($s['type'] ?? '') === 'exercise' && ($s['kind'] ?? '') === 'repeat';
        if (!$isVocab && !$isRepeat) { continue; }
        foreach ($s['items'] ?? [] as $it) {
            $text = (string) ($it['nl'] ?? '');
            foreach ([$text, (string) preg_replace('/^(de|het|een)\s+/iu', '', $text)] as $try) {
                $slug = audio_slug($try);
                if ($slug !== '' && isset($bySlug[$slug])) { $out[$text] = ['id' => $slug, 'nl' => $bySlug[$slug]]; break; }
            }
        }
    }
    return $out;
}

function find_lesson_meta(array $themes, string $id): ?array
{
    foreach ($themes['themes'] as $theme) {
        foreach ($theme['lessons'] as $i => $lesson) {
            if ($lesson['id'] === $id) {
                return ['theme' => $theme, 'index' => $i, 'lesson' => $lesson];
            }
        }
    }
    return null;
}

function not_found(string $message = 'Deze pagina bestaat niet · This page does not exist.'): never
{
    http_response_code(404);
    page_start('Niet gevonden · Not found', ['back' => '/']);
    echo '<main id="main" class="container page-pad"><h1 class="headline-large">Oeps!</h1><p class="body-large">' . h($message) . '</p></main>';
    page_end();
    exit;
}

/** The site's own address (https://dutch.glidersho.me), for link previews. APP_URL overrides it. */
function site_url(): string
{
    $env = getenv('APP_URL');
    if ($env) {
        return rtrim($env, '/');
    }
    $proto = $_SERVER['HTTP_X_FORWARDED_PROTO'] ?? ((!empty($_SERVER['HTTPS']) && $_SERVER['HTTPS'] !== 'off') ? 'https' : 'http');
    $proto = str_contains($proto, 'https') ? 'https' : 'http';
    $host  = $_SERVER['HTTP_X_FORWARDED_HOST'] ?? $_SERVER['HTTP_HOST'] ?? 'localhost';
    $host  = preg_replace('/[^A-Za-z0-9.\-:\[\]]/', '', explode(',', $host)[0]);
    return $proto . '://' . $host;
}

/**
 * Open Graph / Twitter tags, so a pasted link shows a preview card (Discord, Telegram, WhatsApp, Signal, Slack …).
 * $image is a file name in /assets/og/ without .png.
 */
/**
 * Renamed lesson/word/profile ids (data/aliases.json) as a meta tag, only when there are any.
 * app.js renames data already on the device; voortgang.js renames imported files.
 */
function alias_meta(): string
{
    $a = load_json('aliases.json') ?? [];
    $map = array_filter(['lessons' => $a['lessons'] ?? [], 'words' => $a['words'] ?? [], 'profile' => $a['profile'] ?? []]);
    return $map ? '  <meta name="leernl-aliases" content="' . h(json_encode($map, JSON_UNESCAPED_UNICODE)) . "\">\n" : '';
}

/**
 * Points data for app.js: correct-answer slots + theme per lesson, point values and milestones
 * (data/milestones.json) with their thresholds worked out here:
 *  - `points`: fixed;
 *  - `theme` + `share`: all earlier themes of the A1 path + that share of this theme. Built lessons count exactly;
 *    lessons in data/boek.json that aren't built yet are estimated with the average of the built ones (`estimated`);
 *  - `track` + `share`: a share of one theme's own maximum (the extra themes 9 and 10), measured on that theme only.
 */
function points_meta(): string
{
    static $out = null;
    if ($out !== null) return $out;
    $m = load_json('milestones.json') ?? ['milestones' => []];
    $book = load_json('boek.json') ?? ['themes' => []];
    $themes = load_json('themes.json') ?? ['themes' => []];
    $per = $m['pointsPerAnswer'] ?? 10;
    $bonus = $m['lessonBonus'] ?? 50;
    $lessons = [];                 // id => ['n' => answer slots, 't' => theme id]
    $built = [];                   // theme id => ['max' => points, 'count' => lessons]
    foreach ($themes['themes'] as $t) {
        foreach ($t['lessons'] as $l) {
            if (empty($l['ready'])) continue;
            $tid = (string) $t['id'];
            if (is_test($l)) {          // SO / toets: one slot per question (best attempt), bonus when passed; not counted as a lesson
                $n = (int) ($l['questions'] ?? 0);
                $lessons[$l['id']] = ['n' => $n, 't' => $tid];
                $built[$tid]['max'] = ($built[$tid]['max'] ?? 0) + $n * $per + $bonus;
                continue;
            }
            $data = load_json('lessons/' . $l['id'] . '.json');
            $n = 0;
            foreach ($data['sections'] ?? [] as $sec) {
                if (($sec['type'] ?? '') !== 'exercise') continue;
                $n += ($sec['kind'] ?? '') === 'match' ? count($sec['pairs'] ?? []) : count($sec['items'] ?? []);
            }
            $tid = (string) $t['id'];
            $lessons[$l['id']] = ['n' => $n, 't' => $tid];
            $built[$tid]['max'] = ($built[$tid]['max'] ?? 0) + $n * $per + $bonus;
            $built[$tid]['count'] = ($built[$tid]['count'] ?? 0) + 1;
        }
    }
    // average points per lesson on the main path (numbered themes), for themes that aren't built yet
    $mainMax = 0; $mainCount = 0;
    $extra = [];
    foreach ($themes['themes'] as $t) { if (($t['kind'] ?? '') === 'extra') $extra[(string) $t['id']] = true; }
    foreach ($built as $tid => $b) { if (ctype_digit((string) $tid) && !isset($extra[(string) $tid])) { $mainMax += $b['max']; $mainCount += $b['count']; } }
    $avg = $mainCount ? $mainMax / $mainCount : 300;
    $start = []; $size = []; $estimated = []; $run = 0;
    foreach ($book['themes'] as $bt) {
        $tid = (string) $bt['id'];
        $have = $built[$tid] ?? ['max' => 0, 'count' => 0];
        $missing = max(0, ($bt['lessons'] ?? 0) - $have['count']);
        $size[$tid] = $have['max'] + $missing * $avg;
        $estimated[$tid] = $missing > 0;
        $start[$tid] = $run;
        $run += $size[$tid];
    }
    $ms = [];
    foreach ($m['milestones'] as $x) {
        if (!empty($x['retired'])) continue;   // kept in milestones.json (ids are never removed) but no longer shown or used
        $o = array_intersect_key($x, array_flip(['id', 'kind', 'nl', 'en', 'desc', 'href', 'gate']));
        if (isset($x['class'])) {       // a class (A2) that opens when the previous class is passed (app.js: grades.classPassed)
            $o['class'] = (string) $x['class'];
            $o['points'] = (int) (round($run) / 50) * 50;   // sorted after the whole A1 path
        } elseif (isset($x['test'])) {        // badge for passing a SO/toets: sorted at the end of the test's theme
            $o['test'] = (string) $x['test'];
            $o['points'] = 0;
            foreach ($themes['themes'] as $t) {
                foreach ($t['lessons'] as $l) {
                    if ($l['id'] === $o['test']) { $tid = (string) $t['id']; $o['theme'] = $tid; $o['points'] = (int) (round(($start[$tid] ?? 0) + ($size[$tid] ?? 0)) / 50) * 50; }
                }
            }
        } elseif (isset($x['track'])) {
            $tr = (string) $x['track'];
            $o['track'] = $tr;
            $o['points'] = (int) ceil(($built[$tr]['max'] ?? 0) * ($x['share'] ?? 1));
        } elseif (isset($x['theme'])) {
            $tid = (string) $x['theme'];
            $o['theme'] = $tid;
            $o['share'] = $x['share'] ?? 1;
            $o['points'] = (int) (round(($start[$tid] ?? 0) + ($size[$tid] ?? 0) * $o['share']) / 50) * 50;   // round to 50
            if (!empty($estimated[$tid])) $o['estimated'] = true;
        } else {
            $o['points'] = (int) ($x['points'] ?? 0);
        }
        $ms[] = $o;
    }
    usort($ms, fn ($a, $b) => isset($a['track']) <=> isset($b['track']) ?: $a['points'] <=> $b['points']);
    // SO / toets / examen per level, for grade averages (cijferlijst, home page) and the A2 lock
    $tests = [];
    foreach ($themes['themes'] as $t) {
        foreach ($t['lessons'] as $l) {
            if (is_test($l) && !empty($l['ready'])) {
                $row = ['id' => $l['id'], 'kind' => $l['kind'], 'n' => (int) $l['questions'], 'pass' => (float) $l['pass'], 'w' => test_weight($l['kind']), 'level' => $t['level'] ?? 'A1'];
                if (!empty($l['parts'])) $row['parts'] = exam_graded_parts($themes, $l);   // Examen A2: grade = average of its parts
                $tests[] = $row;
            }
        }
    }
    $data = ['per' => $per, 'bonus' => $bonus, 'lessons' => $lessons, 'milestones' => $ms, 'tests' => $tests];
    return $out = '  <meta name="leernl-punten" content="' . h(json_encode($data, JSON_UNESCAPED_UNICODE)) . "\">\n";
}

/** Points chip for the top bar (filled in by app.js). */
function points_chip(): string
{
    return '<a class="points-chip state-layer" href="/#mijlpalen" data-points-chip aria-label="Punten · Points" title="Punten · Points">' . icon('star') . '<span class="points-chip__n">0</span></a>';
}

/**
 * The same top bar + navigation on every page (home included, via index.php).
 * Top bar: [menu (phones/tablets)] [back] [brand] … [points]. Navigation: a rail on the left on
 * desktop, a drawer from the left on smaller screens (Material 3) — same element, styled per width.
 */
function nav_current(): string
{
    $script = $_SERVER['SCRIPT_NAME'] ?? '';
    if ($script === '/index.php' || $script === '/') { return 'home'; }
    $page = basename($script, '.php');
    return match ($page) {
        'a1', 'a2', 'thema', 'les' => 'lessen',
        'spellen', 'spel', 'station', 'kruiswoord', 'liedjes' => 'spel',
        'uitspraak' => 'uitspraak',
        'woordenboek' => 'woorden',
        'extra', 'theorie', 'bronnen' => 'extra',
        'voortgang' => 'voortgang',
        'cijfers' => 'cijfers',
        default => '',
    };
}

function app_shell(?string $back = null): string
{
    $cur = nav_current();
    $items = [
        ['home', '/', 'home', 'Home', 'Start page'],
        ['lessen', '/a1', 'school', 'Lessen', 'Lessons'],
        ['spel', '/spellen', 'casino', 'Spel', 'Games'],
        ['uitspraak', '/uitspraak', 'record_voice_over', 'Uitspraak', 'Pronunciation'],
        ['woorden', '/woordenboek', 'menu_book', 'Woorden', 'Dictionary'],
        ['extra', '/extra', 'apps', 'Extra', 'Extras'],
        ['cijfers', '/cijfers', 'grading', 'Cijfers', 'Grades'],
        ['voortgang', '/voortgang', 'save', 'Voortgang', 'Save progress'],
    ];
    $o = '  <header class="top-app-bar" id="topbar">' . "\n";
    $o .= '    <button class="icon-btn state-layer nav-toggle" type="button" aria-controls="app-nav" aria-expanded="false" aria-label="Menu">' . icon('menu') . '</button>' . "\n";
    if ($back) {
        $o .= '    <a class="icon-btn state-layer top-back" href="' . h($back) . '" aria-label="Terug · Back">' . icon('arrow_back') . '</a>' . "\n";
    }
    $o .= '    <a class="brand" href="/" aria-label="Leer Nederlands — home">'
        . '<svg class="brand__mark" viewBox="0 0 100 100" aria-hidden="true"><path data-shape="cookie9"/></svg>'
        . '<span class="brand__text">Leer <span>NL</span></span></a>' . "\n";
    $o .= '    <div class="top-app-bar__spacer"></div>' . "\n";
    $o .= '    ' . points_chip() . "\n";
    $o .= '  </header>' . "\n";
    $o .= '  <div class="nav-scrim" hidden></div>' . "\n";
    $o .= '  <nav class="app-nav" id="app-nav" aria-label="Menu">' . "\n";
    $o .= '    <div class="app-nav__head"><span class="title-medium">Leer <b>NL</b></span>'
        . '<button class="icon-btn state-layer nav-close" type="button" aria-label="Sluiten · Close">' . icon('close') . '</button></div>' . "\n";
    $o .= '    <ul class="app-nav__list">' . "\n";
    foreach ($items as [$key, $href, $ic, $nl, $en]) {
        $here = $key === $cur ? ' aria-current="page"' : '';
        $o .= '      <li><a class="app-nav__item state-layer" href="' . h($href) . '"' . $here . '>'
            . '<span class="app-nav__icon">' . icon($ic) . '</span>'
            . '<span class="app-nav__label"><span lang="nl">' . h($nl) . '</span><span class="app-nav__en">' . h($en) . '</span></span></a></li>' . "\n";
    }
    $o .= '    </ul>' . "\n";
    $o .= '    <div class="app-nav__settings">' . "\n";
    $o .= '      <button class="app-nav__item state-layer slow-toggle" type="button" aria-pressed="false" title="Langzaam · Slow playback (75%)">'
        . '<span class="app-nav__icon">' . icon('slow_motion_video') . '</span>'
        . '<span class="app-nav__label"><span lang="nl">Langzaam</span><span class="app-nav__en">Slow audio</span></span></button>' . "\n";
    $o .= '      <button class="app-nav__item state-layer" id="theme-toggle" type="button" aria-label="Switch to dark theme" title="Licht / donker · Light / dark (not saved)">'
        . '<span class="app-nav__icon">' . icon('dark_mode', 'icon icon--dark') . '</span>'
        . '<span class="app-nav__label"><span lang="nl" class="theme-nl">Donker</span><span class="app-nav__en theme-en">Dark mode</span></span></button>' . "\n";
    $o .= '    </div>' . "\n";
    $o .= '  </nav>' . "\n";
    return $o;
}

function og_tags(string $title, string $description, string $image = 'home'): string
{
    $base = site_url();
    $path = strtok($_SERVER['REQUEST_URI'] ?? '/', '#');
    $img  = is_file(__DIR__ . "/../assets/og/$image.png") ? $image : 'home';
    $tags = [
        ['name', 'description', $description],
        ['property', 'og:type', 'website'],
        ['property', 'og:site_name', 'Leer NL · Dutch A1–A2'],
        ['property', 'og:title', $title],
        ['property', 'og:description', $description],
        ['property', 'og:url', $base . $path],
        ['property', 'og:image', "$base/assets/og/$img.png"],
        ['property', 'og:image:width', '1200'],
        ['property', 'og:image:height', '630'],
        ['property', 'og:image:alt', $title],
        ['property', 'og:locale', 'en_GB'],
        ['name', 'twitter:card', 'summary_large_image'],
        ['name', 'twitter:title', $title],
        ['name', 'twitter:description', $description],
        ['name', 'twitter:image', "$base/assets/og/$img.png"],
    ];
    return implode("\n", array_map(fn($t) => '  <meta ' . $t[0] . '="' . h($t[1]) . '" content="' . h($t[2]) . '">', $tags)) . "\n";
}

function page_start(string $title, array $opts = []): void
{
    $back    = $opts['back'] ?? null;
    $scripts = $opts['scripts'] ?? [];
    $styles  = $opts['styles'] ?? [];
    $unlock  = $opts['unlock'] ?? null;     // milestone id that must be reached to use this page
    $robots  = $opts['noindex'] ?? false;
    header('Content-Type: text/html; charset=utf-8');
    ?>
<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title><?= h($title) ?> · Leer Nederlands</title>
<?php if ($robots): ?>
  <meta name="robots" content="noindex, nofollow">
<?php endif; ?>
<?= alias_meta() ?><?= points_meta() ?><?= og_tags($opts['og_title'] ?? $title, $opts['description'] ?? 'Learn Dutch basics (A1–A2) as an English speaker: listen, repeat and practise with short audio lessons.', $opts['og_image'] ?? 'home') ?>  <meta name="theme-color" content="#fff8f5" media="(prefers-color-scheme: light)">
  <meta name="theme-color" content="#1a120e" media="(prefers-color-scheme: dark)">
  <link rel="icon" href="/assets/icons/favicon.svg" type="image/svg+xml">
  <link rel="preload" href="/assets/fonts/roboto-flex-latin.woff2" as="font" type="font/woff2" crossorigin>
<?= icons_meta() ?>  <link rel="stylesheet" href="<?= h(asset('/assets/css/tokens.css')) ?>">
  <link rel="stylesheet" href="<?= h(asset('/assets/css/app.css')) ?>">
<?php foreach ($styles as $s): ?>
  <link rel="stylesheet" href="<?= h(asset($s)) ?>">
<?php endforeach; ?>
  <link rel="stylesheet" href="<?= h(asset('/assets/css/palettes.css')) ?>">
  <script src="<?= h(asset('/assets/js/palette.js')) ?>"></script>
  <script src="<?= h(asset('/assets/js/app.js')) ?>" defer></script>
<?php foreach ($scripts as $s): ?>
  <script src="<?= h(asset($s)) ?>" defer></script>
<?php endforeach; ?>
</head>
<body<?= $unlock ? ' data-unlock-page="' . h($unlock) . '"' : '' ?>>
  <a class="skip-link" href="#main">Skip to content</a>
<?= app_shell($back) ?>
<?php
}

function page_end(): void
{
    ?>
  <footer class="footer">
    <div class="container footer__grid">
      <p class="body-medium">
        The order of topics is inspired by the approach of <i>TaalCompleet A1</i>, nt2taalmenu.nl and the
        Can't Dutch This A1 course. All texts, exercises and audio are made for this site.
      </p>
      <p class="body-medium footer__links"><a href="/voortgang">Voortgang meenemen · Move progress</a> · <a href="/bronnen">Bronnen · Sources</a></p>
    </div>
  </footer>
  <div class="snackbar body-medium" id="snackbar" role="status" aria-live="polite"></div>
</body>
</html>
<?php
}

/**
 * Ready lessons in course order (all themes), for the lesson locks.
 * @return list<array{id:string,number:string,nl:string,en:string}>
 */
function lesson_order(array $themes): array
{
    $out = [];
    foreach ($themes['themes'] as $theme) {
        if (($theme['kind'] ?? '') === 'extra') {
            continue; // extra themes (9, 10) open as a whole with their milestone; their lessons aren't part of the chain
        }
        foreach ($theme['lessons'] as $l) {
            if (!empty($l['ready'])) {
                $out[] = ['id' => $l['id'], 'number' => $l['number'], 'nl' => $l['nl'], 'en' => $l['en'], 'level' => $theme['level'] ?? 'A1'] + (is_test($l) ? ['kind' => $l['kind']] : []);
            }
        }
    }
    return $out;
}

/** Clean page addresses (Apache rewrites them to the .php files; see docker/apache.conf). */
function lesson_url(string $id): string
{
    return '/les/' . rawurlencode($id);
}
function theme_url(int|string $id): string
{
    return '/thema/' . rawurlencode((string) $id);
}

/** The milestone that unlocks a theme: its own "unlock" (extra themes 9–10: a1-extra), else the class (A2: a2; A1: none). */
function class_unlock(array $theme): ?string
{
    if (!empty($theme['unlock'])) return (string) $theme['unlock'];
    return ($theme['level'] ?? 'A1') === 'A2' ? 'a2' : null;
}

/** "Thema 1". */
function theme_label(array $theme): string
{
    return 'Thema ' . $theme['id'];
}

/**
 * The lesson that has to be done before $id (null for the very first lesson). SO/toets never lock
 * anything (they only add a grade to the cijferlijst): the chain skips them, and a test itself opens
 * once the lesson before it is done.
 */
function lesson_requires(array $themes, string $id): ?array
{
    $order = lesson_order($themes);
    foreach ($order as $i => $l) {
        if ($l['id'] === $id) {
            for ($j = $i - 1; $j >= 0; $j--) {
                if ($order[$j]['level'] !== $l['level']) return null;   // a new class starts open (the class itself is locked by its milestone)
                if (!isset($order[$j]['kind'])) return $order[$j];
            }
            return null;
        }
    }
    return null;
}

/** How often a grade counts in the cijferlijst average: SO 1×, toets 3×, examen 5× (like Magister at school). */
function test_weight(string $kind): int
{
    return ['so' => 1, 'toets' => 3, 'examen' => 5][$kind] ?? 1;
}

/**
 * The site's own vocabulary (dictionary page + crossword): every vocab item of every ready lesson,
 * plus Zinnenmixer words that no lesson lists. Each entry knows its lesson, so the browser can tell
 * which words are unlocked (lesson finished) — the dictionary page shows them all.
 * @return list<array<string,mixed>>
 */
function own_dictionary(array $themes): array
{
    $out = [];
    $seen = [];
    $audioRoot = __DIR__ . '/../audio/';
    foreach ($themes['themes'] as $theme) {
        foreach ($theme['lessons'] as $meta) {
            if (empty($meta['ready'])) { continue; }
            $lesson = load_json('lessons/' . $meta['id'] . '.json');
            if (!$lesson) { continue; }
            foreach ($lesson['sections'] as $s) {
                if (($s['type'] ?? '') !== 'vocab') { continue; }
                foreach ($s['items'] as $it) {
                    $key = mb_strtolower($it['nl']);
                    if (isset($seen[$key])) { continue; }
                    $seen[$key] = true;
                    $slug = audio_slug($it['nl']);
                    $e = ['nl' => $it['nl'], 'en' => $it['en'], 'lesson' => $meta['id'], 'num' => $meta['number']];
                    if (!empty($it['say'])) { $e['say'] = $it['say']; }
                    if (!empty($it['note'])) { $e['note'] = $it['note']; }
                    if (is_file($audioRoot . audio_file($meta['id'], $slug, 'native'))
                        || is_file($audioRoot . audio_file($meta['id'], $slug, 'accent'))) {
                        $e['audio'] = $meta['id'] . '/' . audio_name($slug);
                    }
                    $out[] = $e;
                }
            }
        }
    }
    // Zinnenmixer words not in any lesson word list (e.g. "op", "dat")
    $ready = [];
    foreach ($themes['themes'] as $theme) {
        foreach ($theme['lessons'] as $meta) { if (!empty($meta['ready'])) { $ready[$meta['id']] = $meta['number']; } }
    }
    $heads = [];
    foreach ($out as $e) { $heads[mb_strtolower(preg_replace('/^(de|het)\s+(?=\S+$)/iu', '', explode(' · ', $e['nl'])[0]))] = true; }
    foreach ((load_json('spel.json')['words'] ?? []) as $w) {
        $k = mb_strtolower($w['nl']);
        if (isset($heads[$k]) || isset($seen[$k]) || !isset($ready[$w['lesson']])) { continue; }
        $seen[$k] = true;
        $out[] = ['nl' => $w['nl'], 'en' => $w['gloss'] ?? $w['en'], 'lesson' => $w['lesson'], 'num' => $ready[$w['lesson']]];
    }
    return $out;
}

/** A SO (quiz after a theme) or toets (test after a third of a level): an entry in themes.json with kind so/toets. */
function is_test(array $lesson): bool
{
    return in_array($lesson['kind'] ?? '', ['so', 'toets', 'examen'], true);
}

/**
 * Questions for one SO/toets attempt, picked at random on every page load from the exercises of the
 * lessons it covers (our own exercises): reading (a lesson text with its waar/niet waar items),
 * listening (only clips that are recorded in the Dutch voice), and words & grammar (choice,
 * conjugate, word order). Items with a 24-hour time are left out (the test shows no clock help);
 * so are choice sets that only make sense next to their lesson text.
 * @return array{texts: list<array>, questions: list<array>}
 */
function test_questions(array $themes, array $test): array
{
    $n = (int) ($test['questions'] ?? 15);
    $covers = array_map('strval', $test['covers'] ?? []);
    $skipTitles = ['Lees de folder', 'Wie zegt het?'];
    $hasTime = fn($x) => (bool) preg_match('/\b([01]?\d|2[0-3]):[0-5]\d\b/', json_encode($x, JSON_UNESCAPED_UNICODE));
    $pool = ['reading' => [], 'listen' => [], 'choice' => [], 'conj' => [], 'order' => []];   // [theme][lesson] => items
    foreach ($themes['themes'] as $t) {
        $tid = (string) $t['id'];
        if (!in_array($tid, $covers, true)) continue;
        foreach ($t['lessons'] as $meta) {
            if (empty($meta['ready']) || is_test($meta)) continue;
            $lid = $meta['id'];
            $lesson = load_json('lessons/' . $lid . '.json');
            if (!$lesson) continue;
            $text = null;
            foreach ($lesson['sections'] as $sec) {
                $type = $sec['type'] ?? '';
                if ($type === 'text') { $text = $sec; continue; }
                if ($type !== 'exercise') continue;
                $kind = $sec['kind'] ?? '';
                $head = ['title' => $sec['title'] ?? '', 'ten' => $sec['en'] ?? '', 'les' => $meta['number']];
                if ($kind === 'truefalse') {
                    if ($text && !$hasTime($text)) {
                        $items = array_values(array_filter($sec['items'] ?? [], fn($i) => !$hasTime($i)));
                        if (count($items) >= 3) {
                            $pool['reading'][$tid][$lid][] = ['text' => ['title' => $text['title'], 'en' => $text['en'], 'les' => $meta['number'],
                                'lines' => array_values(array_map(fn($l) => array_filter(['who' => $l['who'] ?? null, 'nl' => $l['nl']]), array_filter($text['lines'], fn($l) => isset($l['nl']))))], 'items' => $items];
                        }
                    }
                    $text = null;
                    continue;
                }
                foreach ($sec['items'] ?? [] as $it) {
                    if ($hasTime($it)) continue;
                    if ($kind === 'listen') {
                        $slug = audio_slug((string) ($it['audio'] ?? ''));
                        if ($slug !== '' && is_file(AUDIO_DIR . '/' . audio_file($lid, $slug, 'native'))) {
                            $pool['listen'][$tid][$lid][] = $head + ['type' => 'listen', 'audio' => '/audio/' . audio_file($lid, $slug, 'native'),
                                'options' => $it['options'], 'a' => $it['a'], 'heard' => $it['options'][$it['a']] ?? ''];
                        }
                    } elseif ($kind === 'choice' && !in_array($sec['title'] ?? '', $skipTitles, true)) {
                        $pool['choice'][$tid][$lid][] = $head + ['type' => 'choice', 'q' => $it['q'] ?? null, 'options' => $it['options'], 'a' => $it['a'],
                            'en' => $it['en'] ?? null, 'why' => $it['why'] ?? null];
                    } elseif ($kind === 'conjugate') {
                        $pool['conj'][$tid][$lid][] = $head + ['type' => 'conj', 'q' => $it['q'], 'verb' => $it['verb'] ?? null, 'a' => (array) $it['a'],
                            'en' => $it['en'] ?? null, 'why' => $it['why'] ?? null, 'full' => conjugate_full($it)];
                    } elseif ($kind === 'order') {
                        $pool['order'][$tid][$lid][] = $head + ['type' => 'order', 'words' => $it['words'], 'a' => (array) $it['a'],
                            'en' => $it['en'] ?? null, 'why' => $it['why'] ?? null];
                    }
                }
            }
        }
    }
    // Pick $k items spread over the themes, then over different lessons, at random.
    $pick = function (array $byTheme, int $k) {
        $out = [];
        $themesLeft = array_keys($byTheme);
        $buckets = [];
        foreach ($byTheme as $tid => $byLesson) {
            $ls = array_keys($byLesson);
            shuffle($ls);
            foreach ($ls as $lid) { $items = $byLesson[$lid]; shuffle($items); $buckets[$tid][] = $items; }
        }
        while (count($out) < $k && $buckets) {
            $tids = array_keys($buckets);
            shuffle($tids);
            foreach ($tids as $tid) {
                if (count($out) >= $k) break;
                $lessonItems = array_shift($buckets[$tid]);
                $out[] = array_shift($lessonItems);
                if ($lessonItems) $buckets[$tid][] = $lessonItems;      // this lesson again later, after the others
                if (!$buckets[$tid]) unset($buckets[$tid]);
            }
        }
        return $out;
    };
    $isToets = ($test['kind'] ?? '') === 'toets';
    $texts = [];
    $qs = ['read' => [], 'listen' => [], 'words' => []];
    foreach ($pick($pool['reading'], $isToets ? 2 : 1) as $r) {
        $items = $r['items'];
        shuffle($items);
        $g = count($texts);
        $texts[] = $r['text'];
        foreach (array_slice($items, 0, 4) as $it) {
            $qs['read'][] = ['type' => 'tf', 'group' => $g, 'q' => $it['q'], 'a' => (bool) $it['a'], 'en' => $it['en'] ?? null, 'why' => $it['why'] ?? null];
        }
    }
    $qs['listen'] = $pick($pool['listen'], min($isToets ? 5 : 3, $n - count($qs['read'])));
    $rest = $n - count($qs['read']) - count($qs['listen']);
    $nConj = (int) round($rest * 0.15);
    $nOrder = (int) round($rest * 0.15);
    $conj = $pick($pool['conj'], $nConj);
    $order = $pick($pool['order'], $nOrder);
    $choice = $pick($pool['choice'], $rest - count($conj) - count($order));
    $qs['words'] = array_merge($choice, $conj, $order);
    shuffle($qs['words']);
    if (count($qs['words']) < $rest) {      // not enough of one kind: top up with any other
        $more = $pick($pool['choice'], $rest);
        foreach ($more as $m) { if (count($qs['words']) >= $rest) break; if (!in_array($m, $qs['words'], true)) $qs['words'][] = $m; }
    }
    $part = ['read' => 'lezen', 'listen' => 'luisteren', 'words' => 'woorden'];
    $questions = [];
    foreach ($qs as $k => $list) { foreach ($list as $q) { $questions[] = $q + ['part' => $part[$k]]; } }
    return ['texts' => $texts, 'questions' => $questions];
}

/**
 * Listening clips for an exam: every "listen" item in the covered lessons whose Dutch-voice recording exists.
 * Cheap when nothing is recorded yet: lessons without an audio folder are skipped before any JSON is read.
 * @return list<array>
 */
function exam_listen_pool(array $themes, array $covers): array
{
    static $memo = [];
    $key = implode(',', $covers);
    if (isset($memo[$key])) return $memo[$key];
    $out = [];
    foreach ($themes['themes'] as $t) {
        if (!in_array((string) $t['id'], array_map('strval', $covers), true)) continue;
        foreach ($t['lessons'] as $meta) {
            if (empty($meta['ready']) || is_test($meta) || !is_dir(AUDIO_DIR . '/' . $meta['id'])) continue;
            $lesson = load_json('lessons/' . $meta['id'] . '.json');
            foreach ($lesson['sections'] ?? [] as $sec) {
                if (($sec['type'] ?? '') !== 'exercise' || ($sec['kind'] ?? '') !== 'listen') continue;
                foreach ($sec['items'] ?? [] as $it) {
                    $slug = audio_slug((string) ($it['audio'] ?? ''));
                    if ($slug === '' || !is_file(AUDIO_DIR . '/' . audio_file($meta['id'], $slug, 'native'))) continue;
                    $out[] = ['type' => 'listen', 'audio' => '/audio/' . audio_file($meta['id'], $slug, 'native'), 'options' => $it['options'],
                        'a' => $it['a'], 'heard' => $it['options'][$it['a']] ?? '', 'les' => $meta['number']];
                }
            }
        }
    }
    return $memo[$key] = $out;
}

/** The graded parts of a test with parts (Examen A2) that can be taken right now: [{key, slot, n, pass}]. */
function exam_graded_parts(array $themes, array $test): array
{
    $bank = load_json((string) $test['parts']) ?? ['parts' => []];
    $out = [];
    foreach ($bank['parts'] as $p) {
        if (empty($p['graded'])) continue;
        if ($p['key'] === 'luisteren' && count(exam_listen_pool($themes, $test['covers'] ?? [])) < (int) $p['n']) continue;
        $out[] = ['key' => $p['key'], 'slot' => (int) $p['slot'], 'n' => (int) $p['n'], 'pass' => (float) $p['pass']];
    }
    return $out;
}

/** Shuffle the options of a multiple-choice item and move the answer index with them. */
function shuffle_options(array $q): array
{
    $idx = array_keys($q['options']);
    shuffle($idx);
    $q['a'] = array_search($q['a'], $idx, true);
    $q['options'] = array_map(fn($i) => $q['options'][$i], $idx);
    return $q;
}

/**
 * A fresh set for every part of an exam with parts (data file named in themes.json "parts", e.g. examen-a2.json):
 * Lezen texts until n questions, KNM spread over the themes, Luisteren from recorded lesson clips (or unavailable),
 * Schrijven the form + 3 tasks, Spreken 8 situations. Answer options are shuffled here.
 * @return array{parts: list<array>}
 */
function exam_parts(array $themes, array $test): array
{
    $bank = load_json((string) $test['parts']) ?? ['parts' => []];
    $parts = [];
    foreach ($bank['parts'] as $p) {
        $n = (int) ($p['n'] ?? 0);
        $part = $p + ['available' => true, 'texts' => [], 'questions' => []];
        if ($p['key'] === 'lezen') {
            $texts = $bank['lezen'];
            shuffle($texts);
            foreach ($texts as $t) {
                if (count($part['questions']) >= $n) break;
                $g = count($part['texts']);
                $part['texts'][] = ['title' => $t['title'], 'en' => $t['en'], 'kind' => $t['kind'], 'lines' => array_map(fn($l) => ['nl' => $l], $t['lines'])];
                foreach ($t['questions'] as $q) {
                    if (count($part['questions']) >= $n) break;
                    $part['questions'][] = shuffle_options($q) + ['type' => 'mc', 'group' => $g, 'part' => 'lezen'];
                }
            }
        } elseif ($p['key'] === 'knm') {
            $byTheme = [];
            foreach ($bank['knm'] as $q) $byTheme[$q['theme']][] = $q;
            $per = (int) ceil($n / max(1, count($byTheme)));
            $pick = [];
            foreach ($byTheme as $qs) { shuffle($qs); $pick = array_merge($pick, array_slice($qs, 0, $per)); }
            shuffle($pick);
            foreach (array_slice($pick, 0, $n) as $q) $part['questions'][] = shuffle_options($q) + ['type' => 'mc', 'part' => 'knm'];
        } elseif ($p['key'] === 'luisteren') {
            $pool = exam_listen_pool($themes, $test['covers'] ?? []);
            $part['have'] = count($pool);
            if (count($pool) < $n) { $part['available'] = false; }
            else { shuffle($pool); foreach (array_slice($pool, 0, $n) as $q) $part['questions'][] = shuffle_options($q) + ['part' => 'luisteren']; }
        } elseif ($p['key'] === 'schrijven') {
            $tasks = $bank['schrijven']['tasks'];
            shuffle($tasks);
            $part['form'] = $bank['schrijven']['form'];
            $part['tasks'] = array_slice($tasks, 0, 3);
        } elseif ($p['key'] === 'spreken') {
            $s = $bank['spreken'];
            shuffle($s);
            $part['prompts'] = array_slice($s, 0, 8);
        }
        $parts[] = $part;
    }
    return ['parts' => $parts];
}

