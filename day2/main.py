def solve() -> int:
    with open("./input", "r", encoding="utf-8") as file:
        input = file.read().rstrip()

    map = {
        "r": 0,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5,
    }

    total_distance = 6

    for i in range(1, len(input)):
        cur, prev = map[input[i]], map[input[i - 1]]
        total_distance += (
            6 if cur == prev else (cur - prev if cur > prev else (6 - prev) + cur)
        )

    return total_distance


if __name__ == "__main__":
    print(solve())
