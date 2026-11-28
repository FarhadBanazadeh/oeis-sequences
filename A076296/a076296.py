"""OEIS A076296. Original sequence: Henry Bottomley (2002).
Pell-orbit contribution: Farhad Banazadeh (2026).
"""
import argparse


def terms(count):
    """Yield (x, y) pairs, including the exceptional initial term."""
    if count < 0:
        raise ValueError('count must be nonnegative')
    if count == 0:
        return
    yield -3, 5
    streams = [(0, 7), (5, 13), (8, 17)]
    for _ in range(count - 1):
        i = min(range(3), key=lambda j: streams[j][0])
        x, y = streams[i]
        yield x, y
        streams[i] = (3*x + 2*y + 7, 4*x + 3*y + 14)


def a076296(n):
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
