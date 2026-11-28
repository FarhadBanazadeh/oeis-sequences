# OEIS A400182 — First-Repeat Times in the Reduced 6k ± {1,2}/5 Collatz-Type Map

## Author

**Farhad Banazadeh**

- OEIS submission date: September 20, 2026
- OEIS status: Approved
- OEIS sequence: [A400182](https://oeis.org/A400182)
- Research DOI: [10.5281/zenodo.22786203](https://doi.org/10.5281/zenodo.22786203)
- Research publication: [Zenodo 22786203](https://zenodo.org/records/22786203)

## 1. Overview

This repository directory contains the mathematical documentation, computational implementation, and sequence data associated with OEIS A400182, introduced by Farhad Banazadeh.

The sequence counts the number of iterations starting from the n-th positive integer not divisible by 5 until the first repeated value under the reduced residue-dependent 6k ± {1,2} Collatz-type map, or −1 if no value ever repeats.

The transformation incorporates complete power-of-5 reduction and exhibits three known positive cycles: two fixed points and one cycle of period nine.

The associated research investigates the dynamics of this transformation and reports computational verification up to 10^11.

## 2. Mathematical Definition

Let

$$b(n)=\left\lfloor\frac{5n-1}{4}\right\rfloor,\qquad n\geq1.$$

The starting values are precisely the positive integers not divisible by 5, corresponding to [OEIS A047201](https://oeis.org/A047201).

Define the reduced transformation

$$T(k)=\begin{cases}
\dfrac{6k-1}{5^{v_5(6k-1)}},&k\equiv1\pmod5,\\
\dfrac{6k-2}{5^{v_5(6k-2)}},&k\equiv2\pmod5,\\
\dfrac{6k+2}{5^{v_5(6k+2)}},&k\equiv3\pmod5,\\
\dfrac{6k+1}{5^{v_5(6k+1)}},&k\equiv4\pmod5.
\end{cases}$$

Here, $v_5(m)$ denotes the exponent of the highest power of 5 dividing m, corresponding to [OEIS A112765](https://oeis.org/A112765).

The sequence is defined by

$$a(n)=\min\{j\geq1:T^j(b(n))=T^i(b(n)),\ 0\leq i<j\},$$

if such j exists, and a(n) = −1 otherwise.

If a trajectory has preperiod length μ and eventual cycle length λ, then

$$a(n)=\mu+\lambda.$$

### 2.1. Complete Power-of-5 Reduction

For each admissible residue class, the numerator is divisible by 5.

| Residue k mod 5 | Numerator |
|---|---|
| 1 | 6k − 1 |
| 2 | 6k − 2 |
| 3 | 6k + 2 |
| 4 | 6k + 1 |

All factors of 5 are removed in a single reduced iteration.

Consequently, the transformation preserves the domain

$$D=\{k\in\mathbb{Z}_{>0}:5\nmid k\}.$$

The reduced iteration count must therefore be distinguished from the number of individual divisions by 5.

## 3. Known Positive Cycles

Three positive cycles are known for this reduced transformation.

### Cycle I — Fixed Point

$$1\rightarrow1.$$

The cycle length is

$$\lambda_1=1.$$

### Cycle II — Fixed Point

$$2\rightarrow2.$$

The cycle length is

$$\lambda_2=1.$$

### Cycle III — Period 9

$$22\rightarrow26\rightarrow31\rightarrow37\rightarrow44\rightarrow53\rightarrow64\rightarrow77\rightarrow92\rightarrow22.$$

The cycle length is

$$\lambda_3=9.$$

| Cycle | Representative | Period |
|---|---|---|
| I | 1 | 1 |
| II | 2 | 1 |
| III | 22 | 9 |

Starting values already belonging to either fixed point have first-repeat times of 1, while starting values already belonging to the nine-cycle have first-repeat times of 9.

## 4. Initial Sequence Terms

```text
1, 1, 3, 2, 4, 3, 2, 15, 14, 5,
13, 4, 12, 3, 10, 11, 2, 9, 10, 5,
9, 18, 9, 4, 9, 17, 3, 8, 18, 9,
16, 16, 7, 2, 17, 9, 15, 15, 6, 6
```

**OEIS offset:** 1,3

**OEIS keyword:** nonn

The initial values agree with the sequence data published in OEIS A400182.

## 5. Examples

### Example 1 — Starting at a Fixed Point

For n = 1,

$$b(1)=1.$$

The trajectory is

$$1\rightarrow1.$$

The first repeated value occurs after one iteration.

Therefore,

$$a(1)=1.$$

### Example 2 — Convergence to the Fixed Point 1

For n = 3,

$$b(3)=3.$$

The trajectory is

$$3\rightarrow4\rightarrow1\rightarrow1.$$

The first repeated value occurs after three iterations.

Therefore,

$$a(3)=3.$$

### Example 3 — Convergence to the Fixed Point 2

For n = 20,

$$b(20)=24.$$

The trajectory is

$$24\rightarrow29\rightarrow7\rightarrow8\rightarrow2\rightarrow2.$$

The first repeated value occurs after five iterations.

Therefore,

$$a(20)=5.$$

### Example 4 — Convergence to the Nine-Cycle

For n = 29,

$$b(29)=36.$$

The trajectory is

```text
36 → 43 → 52 → 62 → 74 → 89 → 107 → 128 → 154
   → 37 → 44 → 53 → 64 → 77 → 92 → 22 → 26 → 31 → 37
```

The first repeated value is 37, occurring after 18 iterations.

The preperiod and eventual cycle lengths are

$$\mu=9,\qquad\lambda=9.$$

Therefore,

$$a(29)=9+9=18.$$

### Summary of Examples

| n | Starting value b(n) | Eventual cycle | Preperiod μ | Period λ | a(n) |
|---|---|---|---|---|---|
| 1 | 1 | Fixed point 1 | 0 | 1 | 1 |
| 2 | 2 | Fixed point 2 | 0 | 1 | 1 |
| 3 | 3 | Fixed point 1 | 2 | 1 | 3 |
| 20 | 24 | Fixed point 2 | 4 | 1 | 5 |
| 29 | 36 | Nine-cycle | 9 | 9 | 18 |

## 6. Repository Contents

| File | Description |
|---|---|
| [README.md](README.md) | Mathematical definition, research documentation, examples, and references |
| [b400182.txt](b400182.txt) | Extended sequence data for n = 1 through 10000 |
| [a400182.py](a400182.py) | Python implementation of the reduced map and first-repeat sequence |

## 7. Python Implementation

The following reference implementation is based on the Python algorithm published in OEIS A400182.

```python
def T(k):
    y = 6*k + {1:-1, 2:-2, 3:2, 4:1}[k % 5]

    while y % 5 == 0:
        y //= 5

    return y


def a(n):
    k, seen = (5*n - 1)//4, set()

    while k not in seen:
        seen.add(k)
        k = T(k)

    return len(seen)
```

The implementation uses exact Python integer arithmetic and performs complete power-of-5 reduction at each iteration.

The set `seen` stores the distinct values encountered before the first repetition.

The number of distinct values encountered is equal to the first-repeat time.

The implementation assumes that the trajectory eventually repeats. It does not decide divergence or establish universal convergence.

### 7.1. Reproducing the B-file

The accompanying Python script includes a command-line interface for generating indexed sequence data.

To reproduce the first 10,000 terms, run:

```bash
python a400182.py --terms 10000 > b400182.txt
```

To generate the first 100 terms, run:

```bash
python a400182.py --terms 100
```

The output follows the standard OEIS two-column format:

```text
n a(n)
```

## 8. Computational Data and Reproducibility

The accompanying repository B-file contains 10,000 sequence terms covering the index range

$$1\leq n\leq10000.$$

All 10,000 entries have been independently reproduced using the mathematical algorithm and compared against the supplied B-file, with exact agreement.

| Verification parameter | Result |
|---|---|
| Number of indexed terms | 10,000 |
| First index | 1 |
| Last index | 10,000 |
| First sequence value | 1 |
| Last sequence value | 30 |
| Number of discrepancies | 0 |
| Verification result | Exact agreement |

The first entries are

```text
1 1
2 1
3 3
4 2
5 4
6 3
7 2
8 15
9 14
10 5
```

The final entry is

```text
10000 30
```

### 8.1. Official OEIS Data and Extended Repository Data

The official OEIS entry, as documented in the available November 13, 2026 snapshot, links to a table covering n = 1 through 76.

**Official OEIS data:** [b400182.txt](https://oeis.org/A400182/b400182.txt)

**Extended repository data:** [b400182.txt](b400182.txt)

The extended repository B-file contains 10,000 terms and provides a larger reproducible dataset for independent mathematical and computational investigation.

The verification of these 10,000 sequence terms is distinct from the research-scale computational investigation up to 10^11.

## 9. Research Background and Publication History

The mathematical framework underlying OEIS A400182 is documented in the following research publication.

### Primary Research — Official OEIS Reference

**The Reduced 6k ± {1, 2}/5 Collatz-Type Domain with Three Observed Attractors up to 10^11**

- Author: Farhad Banazadeh
- Publication year: 2026
- Repository: Zenodo
- Zenodo record ID: 22786203
- Computational investigation bound: 10^11
- DOI: [10.5281/zenodo.22786203](https://doi.org/10.5281/zenodo.22786203)
- Publication record: [Zenodo 22786203](https://zenodo.org/records/22786203)

This publication constitutes the primary research reference recorded in the LINKS section of OEIS A400182.

The research concerns the reduced residue-dependent transformation defined on positive integers not divisible by 5.

The associated mathematical and computational framework includes:

- Residue-dependent integer transformations.
- Complete power-of-5 reduction.
- Preservation of the reduced positive integer domain.
- Investigation of two fixed points.
- Investigation of a positive cycle of period nine.
- First-repeat times and eventual periodicity.
- Computational investigation up to 10^11.

### 9.1. Research and Documentation

| Research component | Reference |
|---|---|
| Primary mathematical and computational research | [Zenodo 22786203](https://zenodo.org/records/22786203) |
| OEIS sequence submission | [A400182](https://oeis.org/A400182) |
| OEIS submission date | September 20, 2026 |
| OEIS editorial history | [A400182 — Revision History](https://oeis.org/history?seq=A400182) |
| Official OEIS sequence data | [OEIS B-file](https://oeis.org/A400182/b400182.txt) |
| Extended computational dataset | [10,000-term B-file](b400182.txt) |
| Reproducible Python implementation | [a400182.py](a400182.py) |

## 10. Computational Results and Open Problems

The associated research reports three observed positive attractors in the computational investigation up to

$$10^{11}=100,000,000,000.$$

The three observed attractors are:

- The fixed point 1.
- The fixed point 2.
- The nine-cycle 22 → 26 → 31 → 37 → 44 → 53 → 64 → 77 → 92 → 22.

A natural universal convergence conjecture is that every positive integer not divisible by 5 eventually enters one of these three cycles.

Let

$$C=\{1,2,22,26,31,37,44,53,64,77,92\}.$$

The conjecture can be expressed as

$$\forall k\in D,\quad\exists j\geq0:\ T^j(k)\in C.$$

Additional positive cycles or divergent trajectories have not been excluded globally.

Finite computational verification does not constitute a mathematical proof of universal convergence.

The distinction between observed computational behavior, mathematical identities, and unresolved conjectures is maintained throughout this repository documentation.

## 11. Related OEIS Sequences

The following sequences are cross-referenced in the official OEIS entry:

- [A006666](https://oeis.org/A006666)
- [A047201](https://oeis.org/A047201) — Positive integers not divisible by 5.
- [A112765](https://oeis.org/A112765) — 5-adic valuation.
- [A330920](https://oeis.org/A330920)
- [A400174](https://oeis.org/A400174)

### Related Collatz-Type Investigations

Additional related investigations by Farhad Banazadeh include:

- [A399120](https://oeis.org/A399120) — First-repeat times under the reduced ternary 4k − {1,2} Collatz-type map.
- [A399761](https://oeis.org/A399761) — First-repeat times under the reduced ternary 4k + {1,2} Collatz-type map.
- [A185023](https://oeis.org/A185023) — First-arrival times at 1 under the ternary (4k ± 1)/3 transformation, originally submitted by Michel Lagneau, with subsequent independent investigation and computational contributions by Farhad Banazadeh.

These sequences belong to related Collatz-type investigations but involve distinct transformations, reduction rules, or stopping criteria.

## 12. References

1. Farhad Banazadeh, [OEIS A400182](https://oeis.org/A400182), The On-Line Encyclopedia of Integer Sequences, September 20, 2026.

2. Farhad Banazadeh, *The Reduced 6k ± {1, 2}/5 Collatz-Type Domain with Three Observed Attractors up to 10^11*, Zenodo, 2026. DOI: [10.5281/zenodo.22786203](https://doi.org/10.5281/zenodo.22786203).

3. [Official OEIS B-file for A400182](https://oeis.org/A400182/b400182.txt).

4. [OEIS A400182 — Historical Revision Record](https://oeis.org/history?seq=A400182).

5. [OEIS A047201](https://oeis.org/A047201), positive integers not divisible by 5.

6. [OEIS A112765](https://oeis.org/A112765), 5-adic valuation.

## 13. Citation

### OEIS Sequence

Banazadeh, F. (2026). OEIS A400182 — First-Repeat Times in the Reduced 6k ± {1,2}/5 Collatz-Type Map. The On-Line Encyclopedia of Integer Sequences.

https://oeis.org/A400182

### Associated Research Publication

Banazadeh, F. (2026). *The Reduced 6k ± {1, 2}/5 Collatz-Type Domain with Three Observed Attractors up to 10^11*. Zenodo.

https://doi.org/10.5281/zenodo.22786203

## 14. Researcher Information

**Farhad Banazadeh**

Independent Mathematics Researcher

- ORCID: [0009-0004-7023-0298](https://orcid.org/0009-0004-7023-0298)
- GitHub: [FarhadBanazadeh](https://github.com/FarhadBanazadeh)
- OEIS contributor profile: [Farhad Banazadeh](https://oeis.org/wiki/User:Farhad_Banazadeh)

---

## Research Integrity Statement

The mathematical definition, known positive cycles, sequence data, and computational implementation are documented in accordance with OEIS A400182 and its associated research publication.

The extended 10,000-term repository dataset has been independently reproduced and checked with exact agreement.

The reported computational investigation up to 10^11 is distinguished from the local verification of the accompanying sequence dataset.

Finite computational evidence does not establish universal convergence or globally exclude additional cycles.

---

**Research and sequence author:** Farhad Banazadeh

**Year:** 2026

**OEIS status:** Approved

**Known positive cycles:** 3

**Cycle periods:** 1, 1, 9

**Computational investigation bound reported in the research:** 10^11

**Independently reproduced repository sequence terms:** 10,000

**Primary research DOI:** [10.5281/zenodo.22786203](https://doi.org/10.5281/zenodo.22786203)
