from collections import deque
from pathlib import Path

def bfs(g):
    h, w, s, e = len(g), len(g[0]), None, None
    for r, row in enumerate(g):
        for c, ch in enumerate(row):
            if ch == 'S': s = (r, c)
            elif ch == 'E': e = (r, c)
    if not s or not e: return -1
    q, vis = deque([(s, 0)]), {s}
    while q:
        (r, c), d = q.popleft()
        for nr, nc in ((r-1,c),(r+1,c),(r,c-1),(r,c+1)):
            if 0 <= nr < h and 0 <= nc < w and g[nr][nc] != '#' and (nr, nc) not in vis:
                if (nr, nc) == e: return d + 1
                vis.add((nr, nc)); q.append(((nr, nc), d + 1))
    return -1

def solve(raw):
    ln, i, res = raw.splitlines(), 1, []
    for _ in range(int(ln[0].strip())):
        n = int(ln[i].split()[0]); i += 1
        res.append(str(bfs(ln[i:i+n]))); i += n
    return res

dst = Path('/output'); dst.mkdir(parents=True, exist_ok=True)
for f in sorted(Path('/input').glob('*.in')):
    out = solve(f.read_text())
    (dst / f'{f.stem}.out').write_text('\n'.join(out) + ('\n' if out else ''))
