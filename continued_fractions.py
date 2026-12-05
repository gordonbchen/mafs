from argparse import ArgumentParser


def euclid(a: int, b: int) -> list[int]:
    ai = []
    while True:
        ai.append(a // b)
        a %= b
        if (a == 0): break

        ai.append(b // a)
        b %= a
        if (b == 0): break
    return ai


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("a", type=int)
    parser.add_argument("b", type=int)
    args = parser.parse_args()

    ai = euclid(args.a, args.b)
    print(ai)

    pi = [0, 1]
    qi = [1, 0]
    for a in ai:
        pi.append(a*pi[-1] + pi[-2])
        qi.append(a*qi[-1] + qi[-2])
    print(pi)
    print(qi)
