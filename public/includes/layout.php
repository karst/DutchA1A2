<?php
/**
 * Shared helpers + page chrome (top app bar, footer) for PHP pages.
 * This folder is not web-accessible (see docker/apache.conf).
 */

declare(strict_types=1);

const DATA_DIR  = __DIR__ . '/../data';
const AUDIO_DIR = __DIR__ . '/../audio';
const ICONS     = '/assets/icons/icons.svg';

function h(?string $s): string
{
    return htmlspecialchars((string) $s, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8');
}

function icon(string $name, string $class = 'icon'): string
{
    return '<svg class="' . h($class) . '" aria-hidden="true"><use href="' . ICONS . '#' . h($name) . '"/></svg>';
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

/** All texts in a lesson that have an audio recording, in order of appearance. */
function lesson_audio_texts(array $node): array
{
    $out = [];
    $walk = function ($n) use (&$walk, &$out) {
        if (!is_array($n)) {
            return;
        }
        foreach ($n as $k => $v) {
            if (($k === 'nl' || $k === 'audio') && is_string($v) && $v !== '') {
                $out[audio_slug($v)] = $v;
            } elseif (is_array($v)) {
                $walk($v);
            }
        }
    };
    $walk($node['sections'] ?? []);
    return $out; // slug => text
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

function page_start(string $title, array $opts = []): void
{
    $back    = $opts['back'] ?? null;
    $scripts = $opts['scripts'] ?? [];
    $styles  = $opts['styles'] ?? [];
    header('Content-Type: text/html; charset=utf-8');
    ?>
<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title><?= h($title) ?> · Leer Nederlands</title>
  <meta name="theme-color" content="#fff8f5" media="(prefers-color-scheme: light)">
  <meta name="theme-color" content="#1a120e" media="(prefers-color-scheme: dark)">
  <link rel="icon" href="/assets/icons/favicon.svg" type="image/svg+xml">
  <link rel="preload" href="/assets/fonts/roboto-flex-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/assets/css/tokens.css">
  <link rel="stylesheet" href="/assets/css/app.css">
<?php foreach ($styles as $s): ?>
  <link rel="stylesheet" href="<?= h($s) ?>">
<?php endforeach; ?>
  <script src="/assets/js/app.js" defer></script>
<?php foreach ($scripts as $s): ?>
  <script src="<?= h($s) ?>" defer></script>
<?php endforeach; ?>
</head>
<body>
  <a class="skip-link" href="#main">Skip to content</a>
  <header class="top-app-bar" id="topbar">
<?php if ($back): ?>
    <a class="icon-btn state-layer" href="<?= h($back) ?>" aria-label="Terug · Back"><?= icon('arrow_back') ?></a>
<?php endif; ?>
    <a class="brand" href="/" aria-label="Leer Nederlands — home">
      <svg class="brand__mark" viewBox="0 0 100 100" aria-hidden="true"><path data-shape="cookie9"/></svg>
      <span class="brand__text">Leer <span>NL</span></span>
    </a>
    <div class="top-app-bar__spacer"></div>
    <button class="icon-btn state-layer" id="theme-toggle" type="button" aria-label="Switch to dark theme" title="Light / dark (not saved)">
      <?= icon('dark_mode', 'icon icon--dark') ?>
    </button>
  </header>
<?php
}

function page_end(): void
{
    ?>
  <footer class="footer">
    <div class="container footer__grid">
      <p class="body-medium">
        Lesson topics follow <i>TaalCompleet A1 — Nederlands voor anderstaligen</i> and
        <a href="https://nt2taalmenu.nl/" rel="noopener">nt2taalmenu.nl</a>. Texts and audio made for this site.
      </p>
      <p class="body-medium"><a href="/opnames.php">Opnames · Recordings</a></p>
    </div>
  </footer>
  <div class="snackbar body-medium" id="snackbar" role="status" aria-live="polite"></div>
</body>
</html>
<?php
}
