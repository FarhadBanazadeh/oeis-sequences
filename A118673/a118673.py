"""OEIS A118673: ordered Pell-orbit generation.
Original sequence: Mohamed Bouhamida (2006).
Pell-orbit research: Farhad Banazadeh (2026).
"""
import argparse


def terms(count):
    if count < 0:
        raise ValueError('count must be nonnegative')
    streams = [(0, 71), (13, 85), (160, 281)]
    for _ in range(count):
        i = min(range(3), key=lambda j: streams[j][0])
        x, y = streams[i]
        yield x, y
        streams[i] = (3*x + 2*y + 71, 4*x + 3*y + 142)


def a118673(n):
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
