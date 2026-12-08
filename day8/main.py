import math

# How many elements would there be after N steps?
# step here refers to the algorithm. seed = "abcde"
# after(1, seed) == 6, after(2, seed) == 8, after(3, seed) == 11
# after(4, seed) == 15 etc.
def after(n, seed):
    return ((n*n+n)//2)+len(seed)

# Which step would produce a point in the expanded string?
# seed = "abcde"
# reach(0, seed) == 0, reach(5, seed) == 0, reach(6, seed) == 1
# reach(7, seed) == 2, reach(17, seed) == 5
# for instance if we know p
# after(N) = p
# (N^2+N)/2+len(seed) = p
# (N^2+N)/2 = p - len(seed)
# N^2+N = 2*(p-len(seed))
# N^2+N = x where x = 2*(p-len(seed))
# N^2+N - x = 0 # Use quadratic formula
# N = (sqrt(1 + 4x) - 1)/2
# N = (sqrt(1 + 4(2*(p-len(seed)))/2
# N = sqrt(1 + 8(p-len(seed)))/2

# So for instance step 3 would produce 3 new chars at position 9,10,11
# reach(9, seed) would give us 2.3722813232690143
# reach(10, seed) would give us 2.7015621187164243
# reach(11, seed) would give us 3.0
# To get a whole number we just apply math.ceil to the whole expression
def reach(p, seed):
    return math.ceil((math.sqrt(1+8*(p-len(seed)))-1)/2)

# Any value over len(seed) comes from a previous value following the algo.
def source(p, seed):
    if p <= len(seed):
        return p
    return reach(p, seed) + after(reach(p, seed), seed)-p

def solve(seed, start, length):
    result = ""
    for i in range(start, start+length):
        curr = i
        while True:
            curr = source(curr, seed)
            if curr <= len(seed):
                result += seed[curr-1]
                break
    return result

def main():
    print(solve("krdhjtcf", 1589, 16))
    print(solve("krdhjtcf", 1589 + 100000000000000, 16))

if __name__ == "__main__":
    main()
