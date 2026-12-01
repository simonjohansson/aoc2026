from collections import defaultdict, Counter
from functools import reduce


def part1() -> int:
    nums = [int(line.strip()) for line in open("input.txt")]
    counts = Counter(nums)
    most_common = [x[0] for x in counts.most_common(3)]
    return reduce(lambda result, curr: result * curr, most_common)

if __name__ == "__main__":
    print(part1())

