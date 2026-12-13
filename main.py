from collections import deque
from pathlib import Path

DIRS = ((-1, 0), (1, 0), (0, -1), (0, 1))

def shortest(maze):
    h, w = len(maze), len(maze[0])
    s = t = None
    for r, row in enumerate(maze):
        for c, ch in enumerate(row):
            if ch == 'S': s = (r, c)
            elif ch == 'E': t = (r, c)
    if s is None or t is None: return -1
    dq, seen = deque([(s, 0)]), {s}
    while dq:
        (r, c), step = dq.popleft()
        for dr, dc in DIRS:
            nr, nc = r + dr, c + dc
            if 0 <= nr < h and 0 <= nc < w and maze[nr][nc] != '#' and (nr, nc) not in seen:
                if (nr, nc) == t: return step + 1
                seen.add((nr, nc))
                dq.append(((nr, nc), step + 1))
    return -1

def solve_all(payload):
    lines = payload.splitlines()
    if not lines: return []
    n_cases, idx, out = int(lines[0].strip()), 1, []
    for _ in range(n_cases):
        cnt = int(lines[idx].split()[0]); idx += 1
        out.append(str(shortest(lines[idx:idx+cnt]))); idx += cnt
    return out

dst = Path('/output')
dst.mkdir(parents=True, exist_ok=True)
for src in sorted(Path('/input').glob('*.in')):
    res = solve_all(src.read_text())
    (dst / f'{src.stem}.out').write_text('\n'.join(res) + ('\n' if res else ''))
