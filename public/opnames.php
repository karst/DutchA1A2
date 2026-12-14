<?php
/** The recordings page moved to /debug (not linked). Keep old links and bookmarks working. */
declare(strict_types=1);
$q = $_SERVER['QUERY_STRING'] ?? '';
header('Location: /debug/' . ($q !== '' ? '?' . $q : '') . ($q === '' ? '#opnames' : ''), true, 301);
