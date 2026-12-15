<?php
/**
 * Router for PHP's built-in server, so local tests use the same clean addresses as Apache
 * (docker/apache.conf): /les/t3-01, /thema/3, /spel … — and old .php links still work.
 *   cd public && php -S 127.0.0.1:8099 ../tools/dev-router.php
 * Keep in sync with the RewriteRules in docker/apache.conf.
 */
$root = __DIR__ . '/../public';
$path = parse_url($_SERVER['REQUEST_URI'], PHP_URL_PATH) ?: '/';
if ($path !== '/' && is_file($root . $path)) {
    return false; // real files (assets, data, *.php) are served as they are
}
$run = function (string $file, array $get = []) use ($root) {
    $_GET = $get + $_GET;
    $_SERVER['SCRIPT_NAME'] = '/' . $file;
    chdir(dirname($root . '/' . $file));
    require $root . '/' . $file;
    return true;
};
if (preg_match('#^/les/([A-Za-z0-9-]+)/?$#', $path, $m)) { return $run('les.php', ['id' => $m[1]]); }
if (preg_match('#^/thema/([A-Za-z0-9]+)/?$#', $path, $m)) { return $run('thema.php', ['t' => $m[1]]); }
if (preg_match('#^/debug/?$#', $path)) { return $run('debug/index.php'); }
if (preg_match('#^/([a-z0-9-]+)/?$#', $path, $m) && is_file("$root/{$m[1]}.php")) { return $run($m[1] . '.php'); }
return false;
