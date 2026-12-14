<?php
/**
 * Schematic mouth drawings for sounds that don't exist in English.
 * Front view of the lips ("from" → "to"), or a side view for g/ch.
 * Colours come from CSS classes, so they follow light/dark theme.
 */
declare(strict_types=1);

function mouth_lips(float $rx, float $ry, float $orx, float $ory, bool $teeth = false): string
{
    $svg = '<svg viewBox="0 0 90 60" class="mouth__lips" aria-hidden="true">';
    $svg .= '<ellipse cx="45" cy="30" rx="' . $rx . '" ry="' . $ry . '" class="mouth__lip"/>';
    $svg .= '<ellipse cx="45" cy="30" rx="' . $orx . '" ry="' . $ory . '" class="mouth__open"/>';
    if ($teeth) {
        $svg .= '<rect x="' . (45 - $orx * 0.8) . '" y="' . (30 - $ory) . '" width="' . ($orx * 1.6) . '" height="' . max(1.5, $ory * 0.55) . '" rx="1" class="mouth__teeth"/>';
    }
    return $svg . '</svg>';
}

function mouth_svg(string $type): string
{
    $panels = [
        // from-label, from-lips, to-label, to-lips, caption
        'uu' => ['ee', [34, 11, 27, 4, true], 'uu', [17, 15, 6, 6, false],
            'Say "ee" (see). Keep your tongue exactly there — only your lips move: round them like a whistle.'],
        'eu' => ['ee', [32, 13, 25, 6, true], 'eu', [22, 15, 10, 7, false],
            'Say Dutch "ee" (ay). Keep your tongue still and round your lips — less tight than for uu.'],
        'ui' => ['u (hut)', [28, 16, 20, 10, true], 'ui → uu', [18, 15, 7, 6, false],
            'Start with an open, relaxed mouth, then round your lips and glide towards uu in one sound.'],
    ];
    if ($type === 'g') {
        return '<figure class="mouth mouth--side">'
            . '<svg viewBox="0 0 170 110" class="mouth__side" aria-hidden="true">'
            . '<path d="M14 44 Q16 26 40 22 Q90 12 122 26 Q140 34 142 56 L142 106" class="mouth__palate"/>'
            . '<path d="M18 78 Q40 70 70 68 Q100 64 112 42 Q122 30 132 46 Q136 60 134 106" class="mouth__tongue"/>'
            . '<path d="M150 104 Q152 70 134 44 Q126 33 116 32 Q90 32 30 50" class="mouth__air"/>'
            . '<polygon points="26,52 36,44 36,57" class="mouth__arrow"/>'
            . '<circle cx="121" cy="33" r="7" class="mouth__spot"/>'
            . '<text x="110" y="14" class="mouth__label" text-anchor="end">schuren · scrape ↘</text>'
            . '<text x="4" y="64" class="mouth__label">voor · front</text>'
            . '<text x="128" y="104" class="mouth__label" text-anchor="end">keel · throat →</text>'
            . '</svg>'
            . '<figcaption class="body-medium">Lift the back of your tongue close to the soft palate — almost touching — and push air through. It should scrape, like clearing your throat softly. Never a hard English "g".</figcaption>'
            . '</figure>';
    }
    if (!isset($panels[$type])) {
        return '';
    }
    [$fromLabel, $from, $toLabel, $to, $caption] = $panels[$type];
    return '<figure class="mouth">'
        . '<div class="mouth__row">'
        . '<div class="mouth__panel">' . mouth_lips(...$from) . '<span class="label-large" lang="nl">' . h($fromLabel) . '</span></div>'
        . '<span class="mouth__to" aria-hidden="true">→</span>'
        . '<div class="mouth__panel">' . mouth_lips(...$to) . '<span class="label-large" lang="nl">' . h($toLabel) . '</span></div>'
        . '</div>'
        . '<figcaption class="body-medium">' . h($caption) . '</figcaption>'
        . '</figure>';
}
