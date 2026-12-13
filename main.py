from collections import deque
from pathlib import Path

def hop(m):
    h, w, u, v = len(m), len(m[0]), None, None
    for y, row in enumerate(m):
        for x, ch in enumerate(row):
            if ch == 'S': u = (y, x)
            elif ch == 'E': v = (y, x)
    if not u or not v: return -1
    dq, vis = deque([(u, 0)]), {u}
    while dq:
        (y, x), dist = dq.popleft()
        for dy, dx in ((-1,0),(1,0),(0,-1),(0,1)):
            ny, nx = y + dy, x + dx
            if 0 <= ny < h and 0 <= nx < w and m[ny][nx] != '#' and (ny, nx) not in vis:
                if (ny, nx) == v: return dist + 1
                vis.add((ny, nx)); dq.append(((ny, nx), dist + 1))
    return -1

def parse_mazes(raw):
    arr = raw.splitlines()
    if not arr: return []
    total, idx, ans = int(arr[0].strip()), 1, []
    for _ in range(total):
        n = int(arr[idx].split()[0]); idx += 1
        ans.append(str(hop(arr[idx:idx+n]))); idx += n
    return ans

dst = Path('/output')
dst.mkdir(parents=True, exist_ok=True)
for src in sorted(Path('/input').glob('*.in')):
    res = parse_mazes(src.read_text())
    (dst / f'{src.stem}.out').write_text('\n'.join(res) + ('\n' if res else ''))
