"""OEIS A118120: Pell-orbit implementation by Farhad Banazadeh (2026).
Original sequence: Mohamed Bouhamida (2006).
"""
import argparse

def terms(count):
    streams = [(0, 17), (7, 25), (28, 53)]
    for _ in range(count):
        i = min(range(3), key=lambda j: streams[j][0])
        x, y = streams[i]
        yield x, y
        streams[i] = (3*x + 2*y + 17, 4*x + 3*y + 34)

def a118120(n):
    if n < 0:
        raise ValueError('n must be >= 0')
    for x, y in terms(n+1):
        pass
    return x

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--terms', type=int, default=1001)
    args = parser.parse_args()
    for n, (x, y) in enumerate(terms(args.terms)):
        print(n, x)
