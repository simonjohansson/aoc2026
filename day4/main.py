from itertools import count


def valid(barcode, p=1):
    return all(
        len(set(barcode[i::p]) - {'?'}) <= 1 for i in range(p)
    )


def find_p_for_barcode(barcode):
    return next(
        p for p in count(1)
        if valid(barcode, p)
    )


def main():
    with open('input.txt') as f:
        document = f.read()
        print(sum(map(find_p_for_barcode, document.splitlines())))
        print(find_p_for_barcode(document.replace("\n", "")))


if __name__ == "__main__":
    main()
