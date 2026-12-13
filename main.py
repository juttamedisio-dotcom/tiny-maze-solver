from collections import deque
from pathlib import Path

STEPS = ((-1, 0), (1, 0), (0, -1), (0, 1))

def min_path(grid):
    rows, cols = len(grid), len(grid[0])
    s = e = None
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch == 'S': s = (r, c)
            elif ch == 'E': e = (r, c)
    if s is None or e is None: return -1
    q, seen = deque([(s, 0)]), {s}
    while q:
        (r, c), d = q.popleft()
        for dr, dc in STEPS:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != '#' and (nr, nc) not in seen:
                if (nr, nc) == e: return d + 1
                seen.add((nr, nc)); q.append(((nr, nc), d + 1))
    return -1

def solve_file(text):
    lines = text.splitlines()
    if not lines: return []
    cases, pos, out = int(lines[0].strip()), 1, []
    for _ in range(cases):
        cnt = int(lines[pos].split()[0]); pos += 1
        out.append(str(min_path(lines[pos:pos+cnt]))); pos += cnt
    return out

out_dir = Path('/output')
out_dir.mkdir(parents=True, exist_ok=True)
for f in sorted(Path('/input').glob('*.in')):
    ans = solve_file(f.read_text())
    (out_dir / f'{f.stem}.out').write_text('\n'.join(ans) + ('\n' if ans else ''))
