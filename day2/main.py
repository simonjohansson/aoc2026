from itertools import pairwise
from collections import Counter


def distance(a, b):
    # Lazy way to calculate the distance between any combination. I think there is a better way with modulo..?
    options = ["r", "o", "y", "g", "b", "v"] * 2
    sub = options[options.index(a) + 1:]
    return len(sub[:sub.index(b) + 1])


def rearrange(instructions):
    # remaining will be a set like {('b', 3), ('o', 1)...} i.e char and occurrences
    def go(start, remaining):
        if not remaining:
            return ""
        curr = max(remaining, key=lambda r: distance(start, r[0]))
        char, occurrences = curr
        return char * occurrences + go(char, remaining - {curr})

    return go("r", set(Counter(instructions).items()))


def part2(instructions):
    return part1(rearrange(instructions))


def part1(instructions):
    return sum([distance(a, b) for a, b in pairwise("r" + instructions)])


if __name__ == "__main__":
    with open("input.txt") as input:
        i = input.read()
        print(part1(i))
        print(part2(i))