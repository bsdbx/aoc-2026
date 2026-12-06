def solve() -> int:
    with open("./input", "r", encoding="utf-8") as file:
        grid = [[c for c in line.rstrip()] for line in file]

    total = 0
    r = 0

    while r < len(grid):
        c = 0
        while c < len(grid[r]):
            if grid[r][c] == "#":
                dist = 1

                while r + dist < len(grid) and c + dist < len(grid[r]):
                    nr, nc = r + dist, c + dist

                    if (
                        grid[r][nc] == "#"
                        and grid[nr][c] == "#"
                        and grid[nr][nc] == "#"
                    ):
                        total += 1

                    dist += 1

            c += 1
        r += 1

    return total


if __name__ == "__main__":
    print(solve())
