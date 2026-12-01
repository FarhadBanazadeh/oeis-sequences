"""OEIS A118676: ordered Pell-orbit generation.
Original sequence: Mohamed Bouhamida (2006).
Pell-orbit contribution: Farhad Banazadeh (2026).
"""
import argparse


def terms(count):
    """Yield the first count solution pairs (x, y), in increasing x order."""
    if count < 0:
        raise ValueError('count must be nonnegative')
    streams = [(0, 79), (20, 101), (161, 289)]
    for _ in range(count):
        i = min(range(3), key=lambda j: streams[j][0])
        x, y = streams[i]
        yield x, y
        streams[i] = (3*x + 2*y + 79, 4*x + 3*y + 158)


def a118676(n):
    """Return a(n), with OEIS indexing starting at 1."""
    if n < 1:
        raise ValueError('n must be >= 1')
    for x, y in terms(n):
        pass
    return x


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--terms', type=int, default=1000)
    args = parser.parse_args()
    if args.terms < 0:
        parser.error('--terms must be nonnegative')
    for n, (x, y) in enumerate(terms(args.terms), 1):
        print(n, x)
