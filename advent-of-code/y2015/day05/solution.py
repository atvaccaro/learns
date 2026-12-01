def is_nice_1(word: str) -> bool:
    vowels = len([c for c in word if c in "aeiou"]) >= 3
    doubles = any(word[i] == word[i + 1] for i in range(len(word) - 1))
    clean = all(s not in word for s in ["ab", "cd", "pq", "xy"])
    return vowels and doubles and clean


def is_nice_2(word: str) -> bool:
    double_pair = any(word[i : i + 2] in word[i + 2 :] for i in range(len(word) - 1))
    repeat = any(word[i] == word[i + 2] for i in range(len(word) - 2))
    return double_pair and repeat


def part1(data: str) -> int:
    return sum(is_nice_1(word) for word in data.split())


def part2(data: str) -> int:
    return sum(is_nice_2(word) for word in data.split())
