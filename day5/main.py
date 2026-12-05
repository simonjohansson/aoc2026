from functools import reduce
from itertools import product

def bksp(i: int):
    if i <= 9:
        return 0
    return int(str(i)[0:-1])

def o(i: int):
    return int(oct(i)[2:])

def chng(search: int, replace: int):
    return lambda i: int(str(i).replace(str(search), str(replace)))

def div(by: int):
    return lambda i: int(i//by)

def mul(by: int):
    return lambda i: int(i*by)

def add(i: str):
    return lambda j: i if j == 0 else int(str(j)+str(i))

def parse(i: str):
    def toOp(i):
        match i:
            case "bksp":
                return bksp
            case "oct":
                return o
            case s if "->" in s:
                (search, replace) = s.split("->")
                return chng(int(search), int(replace))
            case s if "/" in s:
                return div(int(s[1:]))
            case s if "*" in s:
                return mul(int(s[1:]))
            case _:
                return add(int(s))
            
    return [toOp(instruction[1:-1]) for instruction in i.split(" ")]

def part1(ops):
    candidates = []
    for i in [1,2,3]:
        candidates = candidates + list(product(ops, repeat=i))
        
    return sum({
        reduce(lambda n, op: op(n), c, 0)
        for c in candidates
    })

def traverse(ops, next=set({0}), seen=set()):
    if not next:
        return seen

    nxt = {
        op(n)
        for n in next
        for op in ops
        if op(n) <= 9999
    } - seen

    return traverse(ops, nxt, seen | nxt)

def part2(ops):
    return sum(traverse(ops))

def main():
    ops = parse(open('input.txt').readline())
    print(part1(ops))
    print(part2(ops))

if __name__ == "__main__":
    main()
