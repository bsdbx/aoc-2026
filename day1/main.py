from collections import Counter
from math import prod


def solve() -> int:
    with open("./input", "r", encoding="utf-8") as input:
        lines = [int(line.rstrip()) for line in input]

    return prod([k[0] for k in Counter(lines).most_common(3)])


if __name__ == "__main__":
    print(solve())
