# OEIS A399120 — First-Repeat Times in a Reduced Ternary Collatz-Type Map

## Author

**Farhad Banazadeh**

- OEIS submission date: September 30, 2026
- OEIS status: Approved
- OEIS sequence: [A399120](https://oeis.org/A399120)
- Primary research DOI: [10.5281/zenodo.22834517](https://doi.org/10.5281/zenodo.22834517)
- Foundational research DOI: [10.5281/zenodo.22662980](https://doi.org/10.5281/zenodo.22662980)

## Overview

This repository directory contains the mathematical documentation, computational implementation, and sequence data associated with OEIS A399120, introduced by Farhad Banazadeh.

The sequence counts the number of iterations starting from the n-th positive integer not divisible by 3 until the first repeated value under the reduced residue-dependent 4k − {1,2} Collatz-type map, or −1 if no value ever repeats.

## Mathematical Definition

Let

$$b(n)=\left\lfloor\frac{3n-1}{2}\right\rfloor,\qquad n\geq1.$$

The starting values are precisely the positive integers not divisible by 3, corresponding to OEIS A001651.

Define the reduced transformation

$$T(k)=\begin{cases}
\dfrac{4k-1}{3^{v_3(4k-1)}},&k\equiv1\pmod3,\\
\dfrac{4k-2}{3^{v_3(4k-2)}},&k\equiv2\pmod3.
\end{cases}$$

Here, $v_3(m)$ denotes the exponent of the highest power of 3 dividing m, corresponding to OEIS A007949.

The sequence is defined by

$$a(n)=\min\{j\geq1:T^j(b(n))=T^i(b(n)),\ 0\leq i<j\},$$

if such j exists, and a(n) = −1 otherwise.

If a trajectory has preperiod length μ and eventual cycle length λ, then

$$a(n)=\mu+\lambda.$$

## Known Positive Cycles

Three positive cycles are known for this reduced transformation.

**Cycle I — Fixed Point**

$$1\rightarrow1.$$

**Cycle II — Fixed Point**

$$2\rightarrow2.$$

**Cycle III — Period 4**

$$22\rightarrow29\rightarrow38\rightarrow50\rightarrow22.$$

Starting values belonging to either fixed point have first-repeat times of 1, while starting values on the four-cycle have first-repeat times of 4.

## Initial Sequence Terms

```
1, 1, 3, 2, 2, 8, 7, 3, 6, 2,
3, 5, 5, 5, 4, 8, 4, 4, 9, 4,
3, 3, 3, 4, 8, 4, 6, 2, 6, 6
```

**OEIS offset:** 1,3

## Examples

| n | Starting value b(n) | Trajectory until first repetition | a(n) |
|---|---|---|---|
| 1 | 1 | 1 → 1 | 1 |
| 3 | 4 | 4 → 5 → 2 → 2 | 3 |
| 6 | 8 | 8 → 10 → 13 → 17 → 22 → 29 → 38 → 50 → 22 | 8 |
| 15 | 22 | 22 → 29 → 38 → 50 → 22 | 4 |

## Repository Contents

| File | Description |
|---|---|
| README.md | Mathematical definition, research documentation, and references |
| b399120.txt | Sequence data for n = 1 through 10000 |
| a399120.py | Python implementation of the reduced map and first-repeat sequence |

## Python Implementation

```python
def T(k):
    y = 4*k - (k % 3)
    while y % 3 == 0:
        y //= 3
    return y


def a(n):
    k, seen = (3*n - 1)//2, set()
    while k not in seen:
        seen.add(k)
        k = T(k)
    return len(seen)
```

The implementation assumes that the trajectory eventually repeats. It does not decide divergence or establish universal convergence.

## Computational Data and Reproducibility

The accompanying B-file contains 10,000 sequence terms covering the index range

$$1\leq n\leq10000.$$

All 10,000 entries have been independently reproduced using the mathematical algorithm above and checked against the supplied B-file, with exact agreement.

- Number of verified entries: 10,000
- Number of discrepancies: 0
- First entry: a(1) = 1
- Last entry: a(10000) = 10

The B-file follows the standard OEIS two-column format:

```
n a(n)
```

## Research Background and Publication History

The mathematical framework underlying OEIS A399120 was developed through two successive versions of the associated research preprint.

### Version 1.0 — Foundational Research

**A Ternary (4k−1(2))/3 Collatz-Type Map: Complete 3-Adic Reduction, Algebraic Cycle Analysis, and Exhaustive Computational Verification up to 10^9**

- Author: Farhad Banazadeh
- Publication date: September 8, 2026
- Version: 1.0
- Publication type: Open-access preprint
- Repository: Zenodo
- Zenodo record ID: 22662980
- DOI: [10.5281/zenodo.22662980](https://doi.org/10.5281/zenodo.22662980)

This foundational version presents the reduced ternary Collatz-type map, complete 3-adic reduction, algebraic cycle analysis, and exhaustive computational verification up to 10^9.

### Version 2.0 — Extended Research and Primary OEIS Reference

**A Ternary (4k−1(2))/3 Collatz-Type Map: Complete 3-Adic Reduction, Algebraic Cycle Analysis, and Exhaustive Computational Verification up to 10^11**

- Author: Farhad Banazadeh
- Publication date: September 18, 2026
- Version: 2.0
- Publication type: Open-access preprint
- Repository: Zenodo
- Zenodo record ID: 22834517
- DOI: [10.5281/zenodo.22834517](https://doi.org/10.5281/zenodo.22834517)

Version 2.0 extends the exhaustive computational verification from 10^9 to 10^11.

This version constitutes the primary research reference associated with the submission and registration of OEIS A399120.

## Research Development

| Publication | Date | Computational verification | Zenodo record |
|---|---|---|---|
| Version 1.0 | September 8, 2026 | Up to 10^9 | 22662980 |
| Version 2.0 | September 18, 2026 | Up to 10^11 | 22834517 |
| OEIS A399120 | September 30, 2026 | Sequence registration | A399120 |

The second version extends the computational verification bound by a factor of 100 relative to the foundational version.

## Computational Results and Open Problems

The associated research reports that every positive starting value k ≤ 10^11 not divisible by 3 enters one of the three known positive cycles:

- The fixed point 1.
- The fixed point 2.
- The four-cycle 22 → 29 → 38 → 50 → 22.

It remains unknown whether every positive integer not divisible by 3 eventually enters a cycle.

Additional cycles or divergent trajectories have not been excluded globally.

Finite exhaustive computational verification does not constitute a proof of universal convergence.

## Related OEIS Sequences

- [A001651](https://oeis.org/A001651) — Positive integers not divisible by 3.
- [A006666](https://oeis.org/A006666)
- [A007949](https://oeis.org/A007949) — 3-adic valuation.
- [A400174](https://oeis.org/A400174)
- [A399761](https://oeis.org/A399761) — Related residue-dependent 4k + {1,2} Collatz-type map.

## References

1. Farhad Banazadeh, [OEIS A399120](https://oeis.org/A399120), The On-Line Encyclopedia of Integer Sequences, 2026.

2. Farhad Banazadeh, *A Ternary (4k−1(2))/3 Collatz-Type Map: Complete 3-Adic Reduction, Algebraic Cycle Analysis, and Exhaustive Computational Verification up to 10^11*, Version 2.0, Zenodo, September 18, 2026. DOI: [10.5281/zenodo.22834517](https://doi.org/10.5281/zenodo.22834517).

3. Farhad Banazadeh, *A Ternary (4k−1(2))/3 Collatz-Type Map: Complete 3-Adic Reduction, Algebraic Cycle Analysis, and Exhaustive Computational Verification up to 10^9*, Version 1.0, Zenodo, September 8, 2026. DOI: [10.5281/zenodo.22662980](https://doi.org/10.5281/zenodo.22662980).

4. Farhad Banazadeh, [Official OEIS B-file for A399120](https://oeis.org/A399120/b399120.txt).

## Citation

Banazadeh, F. (2026). OEIS A399120 — First-Repeat Times in a Reduced Ternary Collatz-Type Map. The On-Line Encyclopedia of Integer Sequences.

https://oeis.org/A399120

Primary research DOI: https://doi.org/10.5281/zenodo.22834517

Foundational research DOI: https://doi.org/10.5281/zenodo.22662980

---

**Research and sequence author:** Farhad Banazadeh

**Year:** 2026

**OEIS status:** Approved

**Primary research version:** 2.0

**Exhaustive computational verification bound reported in the research:** 10^11
