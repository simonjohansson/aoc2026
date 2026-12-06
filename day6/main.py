from collections import defaultdict

def parse(lines: [str]):
    grid = defaultdict(set)
    for line in lines:
        start, nodes = line.strip().split("-")
        for node in nodes.split(","):
            grid[int(start)] = grid[int(start)] | {int(node)}
            grid[int(node)] = grid[int(node)] | {int(start)}
    return [(k, v) for k,v in grid.items()]
    
def edge_node(node):
    (_, connected_nodes) = node
    return len(connected_nodes) <= 3

def find_middle(grid: list[tuple[str, set[str]]]):
    if len(grid) == 1:
        return grid
    
    edge_nodes = {
        n[0]
        for n
        in (filter(lambda n: edge_node(n), grid))
    }
    inner_nodes = [
        (n[0], n[1] - edge_nodes)
        for n 
        in (filter(lambda n: n[0] not in edge_nodes, grid))
    ]
    
    return find_middle(inner_nodes)

def part1(grid):
    print(find_middle(grid))

    
def main():
    part1(parse(open('input.txt').readlines()))

if __name__ == "__main__":
    main()
