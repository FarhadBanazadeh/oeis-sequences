"""OEIS A118554. Original sequence: Mohamed Bouhamida (2006).
Pell-orbit research contribution: Farhad Banazadeh (2026).
"""
import argparse


def terms(count):
    if count < 0:
        raise ValueError('count must be nonnegative')
    streams = [(0, 49), (11, 61), (35, 91), (56, 119), (104, 185)]
    for _ in range(count):
        i = min(range(5), key=lambda j: streams[j][0])
        x, y = streams[i]
        yield x, y
        streams[i] = (3*x + 2*y + 49, 4*x + 3*y + 98)


def a118554(n):
    if n < 0:
        raise ValueError('n must be >= 0')
    for x, y in terms(n + 1):
        pass
    return x


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--terms', type=int, default=1001)
    args = parser.parse_args()
    for n, (x, y) in enumerate(terms(args.terms)):
        print(n, x)
