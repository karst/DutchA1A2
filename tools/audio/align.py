"""Group speech segments into N lines (each line = 1..3 segments, ideally `ideal`) by DP:
maximise pause length at line boundaries, small penalty for unusual group sizes.
Allows skipping up to `max_header` leading segments (spoken titles)."""
import re, numpy as np

def syllables(t):
    return max(1, len(re.findall(r"[aeiouyAEIOUY]+", t.replace("ij", "y"))))

def align(segs, n, ideal=2, max_header=12, size_pen=0.35):
    M = len(segs)
    gap = [segs[i + 1][0] - segs[i][1] for i in range(M - 1)]
    best = None
    for k in range(0, min(max_header, M - n) + 1):
        L = M - k
        INF = -1e9
        # dp[i][j]: best score using first i segments (after header) in j groups
        dp = np.full((L + 1, n + 1), INF); back = {}
        dp[0][0] = 0
        for i in range(1, L + 1):
            for j in range(1, n + 1):
                for sz in (1, 2, 3):
                    p = i - sz
                    if p < 0 or dp[p][j - 1] == INF: continue
                    bonus = gap[k + p - 1] if p > 0 else 0       # pause before this group
                    sc = dp[p][j - 1] + bonus - size_pen * abs(sz - ideal)
                    if sc > dp[i][j]: dp[i][j] = sc; back[(i, j)] = sz
        if dp[L][n] == INF: continue
        score = dp[L][n] - 0.6 * k
        if best is None or score > best[0]:
            groups, i, j = [], L, n
            while j > 0:
                sz = back[(i, j)]; groups.append((k + i - sz, k + i - 1)); i -= sz; j -= 1
            best = (score, k, groups[::-1])
    _, k, groups = best
    return k, [(segs[a][0], segs[b][1], b - a + 1) for a, b in groups]

def check(groups, texts):
    d = np.array([b - a for a, b, _ in groups]); s = np.array([syllables(t) for t in texts])
    return float(np.corrcoef(d, s)[0, 1])
