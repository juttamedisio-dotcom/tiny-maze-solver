import sys
from collections import deque
from pathlib import Path as P


def solve_grid(g):
    R, C = len(g), len(g[0]) if g else 0
    s = e = None
    for r in range(R):
        for c, ch in enumerate(g[r][:C]):
            if ch == 'S':
                s = (r, c)
            elif ch == 'E':
                e = (r, c)
    if s is None or e is None:
        return -1
    if s == e:
        return 0
    dist = {s: 0}
    q = deque([s])
    while q:
        r, c = q.popleft()
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < R and 0 <= nc < C and g[nr][nc] != '#' and (nr, nc) not in dist:
                if (nr, nc) == e:
                    return dist[(r, c)] + 1
                dist[(nr, nc)] = dist[(r, c)] + 1
                q.append((nr, nc))
    return -1


def solve_stream(text):
    lines = text.splitlines()
    if not lines:
        return []
    t = int(lines[0].strip())
    idx = 1
    out = []
    for _ in range(t):
        while idx < len(lines) and not lines[idx].strip():
            idx += 1
        if idx >= len(lines):
            break
        parts = lines[idx].split()
        r_cnt = int(parts[0])
        idx += 1
        grid = lines[idx : idx + r_cnt]
        idx += r_cnt
        out.append(str(solve_grid(grid)))
    return out


raw = sys.stdin.read()
if raw.strip():
    res = solve_stream(raw)
    if res:
        sys.stdout.write('\n'.join(res) + '\n')
else:
    out_dir = P('/output')
    out_dir.mkdir(parents=True, exist_ok=True)
    for f in sorted(P('/input').glob('*.in')):
        res = solve_stream(f.read_text())
        (out_dir / (f.stem + '.out')).write_text('\n'.join(res) + ('\n' if res else ''))
