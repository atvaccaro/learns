def is_nice_1(word: str) -> bool:
    vowels = len([c for c in word if c in "aeiou"]) >= 3
    doubles = any(word[i] == word[i + 1] for i in range(len(word) - 1))
    clean = all(s not in word for s in ["ab", "cd", "pq", "xy"])
    return vowels and doubles and clean


def is_nice_2(word: str) -> bool:
    pairs = [(i, word[i], word[i + 1]) for i in range(len(word) - 1)]
    triples = [word[i] == word[i + 1] == word[i + 2] for i in range(len(word) - 2)]
    # Known bug: pairs include their index, so the set never shrinks.
    double_pair = len(set(pairs)) + sum(triples) < len(pairs)
    repeat = any(word[i] == word[i + 2] for i in range(len(word) - 2))
    return double_pair and repeat


def part1(data: str) -> int:
    return sum(is_nice_1(word) for word in data.split())


def part2(data: str) -> int:
    return sum(is_nice_2(word) for word in data.split())
