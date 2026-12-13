from collections import deque
from pathlib import Path as P

def bfs(g):
    R, C = len(g), len(g[0])
    s = e = None
    for r, row in enumerate(g):
        for c, ch in enumerate(row):
            if ch == 'S': s = (r, c)
            elif ch == 'E': e = (r, c)
    if s is None or e is None: return -1
    q, seen = deque([(s, 0)]), {s}
    while q:
        (r, c), d = q.popleft()
        for dr, dc in ((-1,0),(1,0),(0,-1),(0,1)):
            nr, nc = r+dr, c+dc
            if 0 <= nr < R and 0 <= nc < C and g[nr][nc] != '#' and (nr, nc) not in seen:
                if (nr, nc) == e: return d + 1
                seen.add((nr, nc))
                q.append(((nr, nc), d + 1))
    return -1

def solve(txt):
    lines = txt.splitlines()
    if not lines: return []
    t, i, ans = int(lines[0].strip()), 1, []
    for _ in range(t):
        r = int(lines[i].split()[0]); i += 1
        ans.append(str(bfs(lines[i:i+r]))); i += r
    return ans

out_dir = P('/output')
out_dir.mkdir(parents=True, exist_ok=True)
for f in sorted(P('/input').glob('*.in')):
    res = solve(f.read_text())
    (out_dir / (f.stem + '.out')).write_text('\n'.join(res) + ('\n' if res else ''))
