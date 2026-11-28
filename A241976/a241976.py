"""OEIS A241976. Original sequence: Colin Barker (2014).
Pell-orbit implementation: Farhad Banazadeh (2026).
"""
import argparse

def a241976(n):
    if n < 1:
        raise ValueError('n must be positive')
    x, y = 0, 3
    for _ in range(n - 1):
        x, y = 3*x + 2*y + 3, 4*x + 3*y + 6
    return x

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--terms', type=int, default=200)
    args = parser.parse_args()
    for n in range(1, args.terms + 1):
        print(n, a241976(n))
