from math import prod
from collections import Counter

def parts() -> (int, int):
    nums = [int(line.strip()) for line in open("input.txt")]
    sorted_by_freq = [num for (num, freq) in Counter(nums).most_common()]
    return prod(sorted_by_freq[0:3]), prod(sorted_by_freq[-3:])

if __name__ == "__main__":
    print(parts())
