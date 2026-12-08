from itertools import count

def part1():
    seed = "krdhjtcf"
    start = 1589
    length = 16
    
    for i in count():
        seed += seed[i:i+i+1][::-1]
        if len(seed) > start+length:
            break
    print(seed[start-1:start-1+length])


def main():
    part1()

if __name__ == "__main__":
    main()
