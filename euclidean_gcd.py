from argparse import ArgumentParser


def gcd(a: int, b: int) -> int:
    while True:
        a %= b
        if (a == 0): return b

        b %= a
        if (b == 0): return a


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("a", type=int)
    parser.add_argument("b", type=int)
    args = parser.parse_args()

    a, b = args.a, args.b
    print(gcd(a, b))
