from collections import Counter
from math import prod


def solve() -> tuple[int, int]:
    with open("./input", "r", encoding="utf-8") as file:
        lines = [int(line.rstrip()) for line in file]

    return prod(k for k, _ in Counter(lines).most_common()[:-4:-1])


if __name__ == "__main__":
    print(solve())
