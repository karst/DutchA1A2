<?php
/**
 * Landing page: serves index.html with link-preview tags (needs the site's full address, so PHP adds them).
 */
declare(strict_types=1);
require __DIR__ . '/includes/layout.php';

$html = file_get_contents(__DIR__ . '/index.html');
$tags = og_tags(
    'Leer Nederlands · Dutch A1–A2 for English speakers',
    'Learn Dutch basics (A1–A2) as an English speaker: listen, repeat and practise with short audio lessons. No account needed.',
    'home'
);
// replace the plain description with the full set of tags
$html = preg_replace('~^\s*<meta name="description"[^>]*>\n~m', alias_meta() . points_meta() . $tags, $html, 1);
$html = str_replace('  <!-- app-shell -->' . "\n", app_shell(null), $html);
// versioned static files (see asset() in layout.php) + the icon sprite URL for the scripts
$html = preg_replace_callback('~(href|src)="(/assets/(?:css|js)/[^"?]+)"~', fn($m) => $m[1] . '="' . h(asset($m[2])) . '"', $html);
$html = str_replace('"' . ICONS . '#', '"' . asset(ICONS) . '#', $html);
$html = preg_replace('~(\s*<link rel="stylesheet")~', "\n" . rtrim(icons_meta()) . '$1', $html, 1);
header('Content-Type: text/html; charset=utf-8');
echo $html;
