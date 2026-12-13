import os
from collections import deque
from pathlib import Path


def shortest(R, C, rows):
    if R <= 0 or C <= 0:
        return -1
    grid = [(rows[i] if i < len(rows) else "")[:C].ljust(C, "#") for i in range(R)]
    start = end = None
    for r, row in enumerate(grid):
        if start is None:
            c = row.find("S")
            if c != -1:
                start = (r, c)
        if end is None:
            c = row.find("E")
            if c != -1:
                end = (r, c)
    if start is None or end is None:
        return -1
    if start == end:
        return 0
    seen = [bytearray(C) for _ in range(R)]
    q = deque([start])
    seen[start[0]][start[1]] = 1
    dist = 0
    while q:
        dist += 1
        for _ in range(len(q)):
            r, c = q.popleft()
            for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                if 0 <= nr < R and 0 <= nc < C and not seen[nr][nc] and grid[nr][nc] != "#":
                    if (nr, nc) == end:
                        return dist
                    seen[nr][nc] = 1
                    q.append((nr, nc))
    return -1


def solve_file(text):
    lines = text.splitlines()
    i = 0
    n = len(lines)
    while i < n and lines[i].strip() == "":
        i += 1
    if i >= n:
        return []
    try:
        t = int(lines[i].strip().split()[0])
    except (ValueError, IndexError):
        return []
    i += 1
    if t < 0:
        return []
    answers = []
    for _ in range(t):
        while i < n and lines[i].strip() == "":
            i += 1
        if i >= n:
            answers.append(-1)
            continue
        parts = lines[i].strip().split()
        i += 1
        try:
            R, C = int(parts[0]), int(parts[1])
        except (ValueError, IndexError):
            answers.append(-1)
            continue
        if R < 0 or C < 0:
            answers.append(-1)
            continue
        rows = []
        for _ in range(R):
            if i < n:
                rows.append(lines[i])
                i += 1
            else:
                rows.append("")
        answers.append(shortest(R, C, rows))
    return answers


def main():
    in_dir = Path(os.environ.get("MAKEFUN_INPUT_DIR") or "/input")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    if not in_dir.is_dir():
        return
    for in_file in sorted(in_dir.glob("*.in")):
        text = in_file.read_text(encoding="utf-8-sig")
        answers = solve_file(text)
        out_text = "\n".join(str(a) for a in answers)
        if out_text:
            out_text += "\n"
        (out_dir / (in_file.stem + ".out")).write_text(out_text, encoding="utf-8")


if __name__ == "__main__":
    main()
