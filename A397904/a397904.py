"""OEIS A397904 — Farhad Banazadeh (2026)."""
import argparse

def T(k):
    if k <= 0 or k % 6 not in (1, 5):
        raise ValueError('k must be positive and coprime to 6')
    y = 7*k + (-1 if k % 6 == 1 else 1)
    while y % 2 == 0:
        y //= 2
    while y % 3 == 0:
        y //= 3
    return y

def a(n):
    """First-repeat time; assumes eventual repetition."""
    if n < 1:
        raise ValueError('n must be positive')
    k = 3*n - 2 + int(n % 2 == 0)
    seen = set()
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
