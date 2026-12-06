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

    total_distance = 0
    prev = map[input[0]]

    for color in input:
        cur = map[color]
        distance = cur - prev

        if distance <= 0:
            distance += 6

        total_distance += distance
        prev = cur

    return total_distance


if __name__ == "__main__":
    print(solve())
