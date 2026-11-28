"""OEIS A118337: ordered Pell orbits, Farhad Banazadeh (2026).
Original sequence: Mohamed Bouhamida (2006).
"""
import argparse

def terms(count):
    streams = [(0, 23), (12, 37), (33, 65)]
    for _ in range(count):
        i = min(range(3), key=lambda j: streams[j][0])
        x, y = streams[i]
        yield x, y
        streams[i] = (3*x + 2*y + 23, 4*x + 3*y + 46)

def a118337(n):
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
