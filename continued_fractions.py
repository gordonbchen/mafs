import sys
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

def make_table(ai: list[int], d: int | None = None):
    pi = [0, 1]
    qi = [1, 0]
    r = []
    pell = []
    for a in ai:
        pi.append(a*pi[-1] + pi[-2])
        qi.append(a*qi[-1] + qi[-2])
        r.append(pi[-1] / qi[-1])
        if d: pell.append(pi[-1]*pi[-1] - d*qi[-1]*qi[-1])
    print(pi)
    print(qi)
    print(r)
    if d: print(pell)

def forward_cf(args):
    ai = euclid(args.a, args.b)
    print(ai)
    make_table(ai)

def reverse_cf(args):
    p = 1
    q = 0
    for a in reversed(args.a):
        p_new = a*p + q
        q = p
        p = p_new
    print(p, q)
    make_table(args.a, args.d)


if __name__ == "__main__":
    parser = ArgumentParser()
    subparsers = parser.add_subparsers(dest="mode")

    forward_parser = subparsers.add_parser("f")
    forward_parser.add_argument("a", type=int)
    forward_parser.add_argument("b", type=int)
    forward_parser.set_defaults(func=forward_cf)

    reverse_parser = subparsers.add_parser("r")
    reverse_parser.add_argument("a", nargs="+", type=int)
    reverse_parser.add_argument("-d", type=int)
    reverse_parser.set_defaults(func=reverse_cf)

    valid_modes = {"f", "r"}
    if len(sys.argv) == 1 or ((sys.argv[1] not in valid_modes) and
                              (sys.argv[1] not in {"-h", "--help"})):
        sys.argv.insert(1, "f")

    args = parser.parse_args()
    args.func(args)
