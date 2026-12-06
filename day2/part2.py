from collections import Counter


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

    freq = Counter(input)
    current = "r"
    total_distance = 0

    for _ in input:
        best_distance = 0
        best_color = current

        for color, count in freq.items():
            if count > 0:
                distance = (map[color] - map[current]) % 6 or 6
                if distance > best_distance:
                    best_distance = distance
                    best_color = color

        freq[best_color] -= 1
        current = best_color
        total_distance += best_distance

    return total_distance


if __name__ == "__main__":
    print(solve())
