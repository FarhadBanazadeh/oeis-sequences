"""OEIS A400174 — Farhad Banazadeh (2026)."""
import argparse

def T(k):
    if k <= 0 or k % 2 == 0:
        raise ValueError("k must be a positive odd integer")
    y = 5*k + (-1 if k % 4 == 1 else 1)
    while y % 2 == 0:
        y //= 2
    return y

def a(n):
    """First-repeat time, assuming eventual repetition."""
    if n < 1:
        raise ValueError("n must be positive")
    k, seen = 2*n - 1, set()
    while k not in seen:
        seen.add(k)
        k = T(k)
    return len(seen)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--terms", type=int, default=10000)
    args = parser.parse_args()
    for n in range(1, args.terms + 1):
        print(n, a(n))
