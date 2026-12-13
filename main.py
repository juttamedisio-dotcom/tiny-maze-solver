import sys
from pathlib import Path as P


def s(g):
    if g and g[0][:1].isdigit():
        g = g[1:]
    a = b = None
    for r, x in enumerate(g):
        if 'S' in x:
            a = r, x.index('S')
        if 'E' in x:
            b = r, x.index('E')
    if None in (a, b):
        return -1
    d = {a: 0}
    q = [a]
    for r, c in q:
        if (r, c) == b:
            return d[r, c]
        for n in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
            if 0 <= n[0] < len(g) and 0 <= n[1] < len(g[n[0]]) and g[n[0]][n[1]] != '#' and n not in d:
                d[n] = d[r, c] + 1
                q.append(n)
    return -1


t = sys.stdin.read()
if t.strip():
    print(s(t.splitlines()))
else:
    (o := P('/output')).mkdir(parents=True, exist_ok=True)
    for f in P('/input').glob('*.in'):
        (o / (f.stem + '.out')).write_text(str(s(f.read_text().splitlines())) + '\n')
