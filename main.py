from collections import deque
from pathlib import Path

def trace(board):
    h, w = len(board), len(board[0])
    a = b = None
    for i, row in enumerate(board):
        for j, c in enumerate(row):
            if c == 'S': a = (i, j)
            elif c == 'E': b = (i, j)
    if a is None or b is None: return -1
    q, seen = deque([(a, 0)]), {a}
    while q:
        (i, j), d = q.popleft()
        for di, dj in ((-1,0),(1,0),(0,-1),(0,1)):
            ni, nj = i + di, j + dj
            if 0 <= ni < h and 0 <= nj < w and board[ni][nj] != '#' and (ni, nj) not in seen:
                if (ni, nj) == b: return d + 1
                seen.add((ni, nj)); q.append(((ni, nj), d + 1))
    return -1

def run(raw):
    ln = raw.splitlines()
    if not ln: return []
    n, k, res = int(ln[0].strip()), 1, []
    for _ in range(n):
        r = int(ln[k].split()[0]); k += 1
        res.append(str(trace(ln[k:k+r]))); k += r
    return res

out = Path('/output')
out.mkdir(parents=True, exist_ok=True)
for f in sorted(Path('/input').glob('*.in')):
    ans = run(f.read_text())
    (out / f'{f.stem}.out').write_text('\n'.join(ans) + ('\n' if ans else ''))
