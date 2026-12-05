from collections import Counter
from math import prod


def solve() -> tuple[int, int]:
    with open("./input", "r", encoding="utf-8") as file:
        lines = [int(line.rstrip()) for line in file]

    counts = Counter(lines)
    most_common = prod(k for k, _ in counts.most_common(3))
    least_common = prod(k for k, _ in counts.most_common()[:-4:-1])

    return (most_common, least_common)


if __name__ == "__main__":
    print(solve())
