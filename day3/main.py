from itertools import combinations


def squares(pairs, trees):
    hits = 0
    for (a, b) in pairs:
        v = (b[0] - a[0], b[1] - a[1])
        rv = (-v[1], v[0])

        a1 = (a[0] + rv[0], a[1] + rv[1])
        b1 = (b[0] + rv[0], b[1] + rv[1])
        a2 = (a[0] - rv[0], a[1] - rv[1])
        b2 = (b[0] - rv[0], b[1] - rv[1])

        if a1 in trees and b1 in trees:
            hits += 1
        if a2 in trees and b2 in trees:
            hits += 1

    return hits


def part1(trees):
    def is_horizontal(points):
        a, b = points
        return a[1] == b[1]

    to_check = filter(is_horizontal, combinations(trees, 2))
    return squares(to_check, trees) // 2


def part2(trees):
    return squares(combinations(trees, 2), trees) // 4


def main():
    with open("input.txt") as f:
        trees = {
            (x, y)
            for y, line in enumerate(f.read().splitlines())
            for x, char in enumerate(line)
            if char == "#"
        }

        print(part1(trees))
        print(part2(trees))


if __name__ == "__main__":
    main()
