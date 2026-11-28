"""OEIS A129289: ordered Pell-orbit generation.
Original sequence: Mohamed Bouhamida (2007).
Pell-orbit contribution: Farhad Banazadeh (2026).
"""
import argparse

def terms(count):
    if count < 0:
        raise ValueError('count must be nonnegative')
    streams = [(0, 73), (44, 125), (95, 193)]
    for _ in range(count):
        i = min(range(3), key=lambda j: streams[j][0])
        x, y = streams[i]
        yield x, y
        streams[i] = (3*x + 2*y + 73, 4*x + 3*y + 146)

def a129289(n):
    if n < 1:
        raise ValueError('n must be >= 1')
    for x, y in terms(n):
        pass
    return x

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--terms', type=int, default=1000)
    args = parser.parse_args()
    for n, (x, y) in enumerate(terms(args.terms), 1):
        print(n, x)
