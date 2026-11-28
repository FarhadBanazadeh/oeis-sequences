"""OEIS A118674 — Pell-orbit contribution by Farhad Banazadeh (2026).
Original sequence author: Mohamed Bouhamida (2006).
"""
import argparse
from itertools import islice


def terms(count):
    """Generate count ordered solution pairs (x, y)."""
    if count < 0:
        raise ValueError('count must be nonnegative')
    streams = [(0, 31), (9, 41), (60, 109)]
    for _ in range(count):
        i = min(range(3), key=lambda j: streams[j][0])
        x, y = streams[i]
        yield x, y
        streams[i] = (3*x + 2*y + 31, 4*x + 3*y + 62)


def a118674(n):
    if n < 1:
        raise ValueError('n must be >= 1')
    return next(islice(terms(n), n-1, None))[0]


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--terms', type=int, default=1000)
    args = parser.parse_args()
    for n, (x, y) in enumerate(terms(args.terms), 1):
        print(n, x)
