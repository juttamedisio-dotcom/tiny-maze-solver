from collections import deque
from pathlib import Path

def min_steps(grid):
    rows, cols = len(grid), len(grid[0])
    start = goal = None
    for y, line in enumerate(grid):
        for x, cell in enumerate(line):
            if cell == 'S': start = (y, x)
            elif cell == 'E': goal = (y, x)
    if start is None or goal is None: return -1
    queue, visited = deque([(start, 0)]), {start}
    while queue:
        (y, x), dist = queue.popleft()
        for dy, dx in ((-1,0),(1,0),(0,-1),(0,1)):
            ny, nx = y + dy, x + dx
            if 0 <= ny < rows and 0 <= nx < cols and grid[ny][nx] != '#' and (ny, nx) not in visited:
                if (ny, nx) == goal: return dist + 1
                visited.add((ny, nx))
                queue.append(((ny, nx), dist + 1))
    return -1

def run_cases(raw):
    raw_lines = raw.splitlines()
    if not raw_lines: return []
    total, ptr, results = int(raw_lines[0].strip()), 1, []
    for _ in range(total):
        n_rows = int(raw_lines[ptr].split()[0]); ptr += 1
        results.append(str(min_steps(raw_lines[ptr:ptr+n_rows]))); ptr += n_rows
    return results

out_root = Path('/output')
out_root.mkdir(parents=True, exist_ok=True)
for inp in sorted(Path('/input').glob('*.in')):
    ans = run_cases(inp.read_text())
    (out_root / f'{inp.stem}.out').write_text('\n'.join(ans) + ('\n' if ans else ''))
