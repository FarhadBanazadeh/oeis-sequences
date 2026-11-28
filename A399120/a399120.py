"""OEIS A399120 — Farhad Banazadeh (2026)."""
import argparse

def T(k):
    if k <= 0 or k % 3 == 0:
        raise ValueError("k must be positive and not divisible by 3")
    y = 4*k - (k % 3)
    while y % 3 == 0:
        y //= 3
    return y

def a(n):
    """First-repeat time; assumes eventual repetition."""
    if n < 1:
        raise ValueError("n must be positive")
    k, seen = (3*n - 1)//2, set()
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
