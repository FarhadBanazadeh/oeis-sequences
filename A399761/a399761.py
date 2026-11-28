"""OEIS A399761 — Farhad Banazadeh.
https://oeis.org/A399761
Assumes eventual repetition; does not decide divergence.
"""

def T(k):
    y = 4*k + (2 if k % 3 == 1 else 1)
    while y % 3 == 0:
        y //= 3
    return y


def a(n):
    k, seen = (3*n - 1)//2, set()
    while k not in seen:
        seen.add(k)
        k = T(k)
    return len(seen)


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description='Generate OEIS A399761 in b-file format.')
    parser.add_argument('N', nargs='?', type=int, default=10000)
    args = parser.parse_args()
    for n in range(1, args.N + 1):
        print(n, a(n))
