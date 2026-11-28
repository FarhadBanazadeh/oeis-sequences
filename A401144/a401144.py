"""OEIS A401144 — Farhad Banazadeh (2026)."""
import argparse

def T(k):
    if k < 1:
        raise ValueError('k must be positive')
    y = 6*k//5 + 1
    while y % 5 == 0:
        y //= 5
    return y

def a(n):
    """First-repeat time; assumes eventual repetition."""
    k, seen = n, set()
    while k not in seen:
        seen.add(k)
        k = T(k)
    return len(seen)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--terms', type=int, default=10000)
    args = parser.parse_args()
    for n in range(1, args.terms + 1):
        print(n, a(n))
