import sys
from collections import deque

DEFAULT_MAZE = ["S..#", "##..", "...E"]


def find(grid, symbol):
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            if ch == symbol:
                return (r, c)


def open_neighbors(grid, r, c):
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        nr, nc = r + dr, c + dc
        if 0 <= nr < len(grid) and 0 <= nc < len(grid[nr]) and grid[nr][nc] != "#":
            yield nr, nc


def solve(grid, method):
    start, end = find(grid, "S"), find(grid, "E")
    frontier = deque([start])
    parent = {start: None}
    explored = 0

    while frontier:
        cell = frontier.popleft() if method == "BFS" else frontier.pop()
        explored += 1

        if cell == end:
            path = []
            while cell is not None:
                path.append(cell)
                cell = parent[cell]
            return path[::-1], explored

        for nxt in open_neighbors(grid, *cell):
            if nxt not in parent:
                parent[nxt] = cell
                frontier.append(nxt)

    return None, explored


def draw(grid, path):
    rows = [list(row) for row in grid]
    for r, c in path[1:-1]:
        rows[r][c] = "*"
    return "\n".join("".join(row) for row in rows)


def main():
    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding="utf-8") as f:
            grid = [line.rstrip("\n") for line in f if line.strip()]
    else:
        grid = DEFAULT_MAZE

    for method in ("BFS", "DFS"):
        path, explored = solve(grid, method)
        print(f"=== {method} ===")
        if path is None:
            print("No path found\n")
            continue
        print(f"Moves: {len(path) - 1}")
        print(f"Cells explored: {explored}")
        print(draw(grid, path))
        print()


if __name__ == "__main__":
    main()
