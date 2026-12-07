from typing import NamedTuple, Self


class Point(NamedTuple):
    x: int
    y: int

    def __add__(self, other: Self):
        return Point(other.x + self.x, other.y + self.y)

    def between(self, other: Self):
        return self + Point((other.x - self.x) // 2, (other.y - self.y) // 2)


def parse(locs: set[tuple[str, str]], parsed={}):
    if not locs:
        return parsed

    known_locs = {l for l, _ in locs} | {l for l in parsed.keys()}
    for loc in locs:
        l, full_line = loc
        if "is at" in full_line:
            locs = locs - {loc}
            _, _, _, cords = full_line.split(" ")
            parsed[l] = Point(*[int(c) for c in cords.split(",")])
        if "from" in full_line:
            _, _, deltas, _, origin = full_line.split(" ")
            if origin not in known_locs:
                locs = locs - {loc}
            if origin in parsed:
                parsed[l] = parsed[origin] + Point(*[int(d) for d in deltas.split(",")])
                locs = locs - {loc}
        if "between" in full_line:
            _, _, _, a, _, b = full_line.split(" ")
            if a in parsed and b in parsed:
                parsed[l] = parsed[b].between(parsed[a])
                locs = locs - {loc}
            if a not in known_locs or b not in known_locs:
                locs = locs - {loc}
    return parse(locs, parsed)


def part1(lines):
    shovel = parse(lines)["SHOVEL"]
    return str(shovel.x)+","+str(shovel.y)

def main():
    lines = {
        (ls.strip().split(" ")[0], ls.strip())
        for ls in open('input.txt').readlines()
    }
    print(part1(lines))


if __name__ == "__main__":
    main()
