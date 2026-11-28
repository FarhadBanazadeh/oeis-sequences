# OEIS A401143 — First-Repeat Times in the Reduced 5k + 1(3)/4 Collatz-Type Map

## Author

**Farhad Banazadeh**

- OEIS submission date: October 16, 2026
- OEIS status: Approved
- OEIS sequence: [A401143](https://oeis.org/A401143)
- Research DOI: [10.5281/zenodo.22726453](https://doi.org/10.5281/zenodo.22726453)
- Research publication: [Zenodo 22726453](https://zenodo.org/records/22726453)
- Computational verification bound reported in the research: 10^10

## 1. Overview

This repository directory contains the mathematical documentation, computational implementation, and sequence data associated with OEIS A401143, introduced by Farhad Banazadeh.

The sequence counts the number of reduced iterations starting from the n-th positive odd integer, 2n − 1, until the first repeated value under a residue-dependent 5k + {1,3} Collatz-type transformation, or −1 if no value ever repeats.

The transformation incorporates complete power-of-2 reduction and exhibits four observed positive attractors: a fixed point at 1 and three distinct cycles of period three.

The associated research investigates the algebraic structure, basin statistics, probabilistic contraction, and computational behavior of this generalized Collatz-type dynamical system.

## 2. Mathematical Definition

Let

$$b(n)=2n-1,\qquad n\geq1.$$

The starting values are precisely the positive odd integers, corresponding to [OEIS A005408](https://oeis.org/A005408).

Define the reduced transformation

$$T(k)=\begin{cases}
\dfrac{5k+3}{2^{v_2(5k+3)}},&k\equiv1\pmod4,\\
\dfrac{5k+1}{2^{v_2(5k+1)}},&k\equiv3\pmod4.
\end{cases}$$

Here, $v_2(m)$ denotes the exponent of the highest power of 2 dividing m, corresponding to [OEIS A007814](https://oeis.org/A007814).

The sequence is defined by

$$a(n)=\min\{j\geq1:T^j(b(n))=T^i(b(n)),\ 0\leq i<j\},$$

if such j exists, and a(n) = −1 otherwise.

If a trajectory has preperiod length μ and eventual cycle length λ, then

$$a(n)=\mu+\lambda.$$

### 2.1. Complete Power-of-2 Reduction

The numerator is divisible by 4 in both admissible residue classes.

| Residue k mod 4 | Numerator | Minimum reduction factor |
|---|---|---|
| 1 | 5k + 3 | 4 |
| 3 | 5k + 1 | 4 |

All factors of 2 are removed in a single reduced iteration.

Consequently, the transformation preserves the domain

$$D=\{k\in\mathbb{Z}_{>0}:k\equiv1\pmod2\}.$$

The reduced iteration count is distinct from the number of individual divisions by 2.

### 2.2. Relationship to OEIS A400174

This transformation belongs to the same residue-dependent reduced 5k + c family as [OEIS A400174](https://oeis.org/A400174).

The difference between the two maps is the additive constant in the branch corresponding to k ≡ 1 (mod 4).

| Residue class | A400174 numerator | A401143 numerator |
|---|---|---|
| k ≡ 1 (mod 4) | 5k − 1 | 5k + 3 |
| k ≡ 3 (mod 4) | 5k + 1 | 5k + 1 |
| Reduction | Complete 2-adic | Complete 2-adic |
| Observed positive cycles | 2 | 4 |
| Observed cycle periods | 1, 3 | 1, 3, 3, 3 |

Although the transformations differ in only one additive constant, their observed cycle structures are substantially different.

## 3. Known Positive Cycles

Four positive cycles are directly verified for this reduced transformation.

### Cycle I — Fixed Point

$$1\rightarrow1.$$

Indeed,

$$T(1)=\frac{8}{2^3}=1.$$

The cycle length is

$$\lambda_1=1.$$

### Cycle II — Period 3

$$31\rightarrow39\rightarrow49\rightarrow31.$$

The individual transitions are

$$T(31)=\frac{156}{2^2}=39,$$

$$T(39)=\frac{196}{2^2}=49,$$

$$T(49)=\frac{248}{2^3}=31.$$

Therefore,

$$\lambda_2=3.$$

### Cycle III — Period 3

$$37\rightarrow47\rightarrow59\rightarrow37.$$

The individual transitions are

$$T(37)=\frac{188}{2^2}=47,$$

$$T(47)=\frac{236}{2^2}=59,$$

$$T(59)=\frac{296}{2^3}=37.$$

Therefore,

$$\lambda_3=3.$$

### Cycle IV — Period 3

$$61\rightarrow77\rightarrow97\rightarrow61.$$

The individual transitions are

$$T(61)=\frac{308}{2^2}=77,$$

$$T(77)=\frac{388}{2^2}=97,$$

$$T(97)=\frac{488}{2^3}=61.$$

Therefore,

$$\lambda_4=3.$$

### 3.1. Summary of Observed Cycles

| Cycle | Representative | Members | Period |
|---|---|---|---|
| I | 1 | 1 | 1 |
| II | 31 | 31, 39, 49 | 3 |
| III | 37 | 37, 47, 59 | 3 |
| IV | 61 | 61, 77, 97 | 3 |

The four known cycles contain ten distinct positive integers.

Starting at the fixed point produces a first-repeat time of 1, while starting on any of the three-cycles produces a first-repeat time of 3.

## 4. Initial Sequence Terms

```text
1, 2, 5, 4, 3, 5, 7, 4, 6, 3,
8, 5, 2, 7, 4, 3, 9, 6, 3, 3,
8, 8, 5, 3, 3, 2, 10, 13, 4, 3,
3, 6, 9, 9, 12, 6, 6, 4, 3, 5
```

**OEIS offset:** 1,2

**OEIS keyword:** nonn

These initial values agree with the sequence data published in OEIS A401143.

## 5. Examples

### Example 1 — Starting at the Fixed Point

For n = 1,

$$b(1)=1.$$

The trajectory is

$$1\rightarrow1.$$

Therefore,

$$a(1)=1.$$

### Example 2 — Direct Convergence to the Fixed Point

For n = 2,

$$b(2)=3.$$

The trajectory is

$$3\rightarrow1\rightarrow1.$$

Therefore,

$$a(2)=2.$$

### Example 3 — A Longer Transient Trajectory

For n = 3,

$$b(3)=5.$$

The trajectory is

$$5\rightarrow7\rightarrow9\rightarrow3\rightarrow1\rightarrow1.$$

The preperiod and eventual cycle lengths are

$$\mu=4,\qquad\lambda=1.$$

Therefore,

$$a(3)=5.$$

### Example 4 — Starting Within Cycle II

For n = 16,

$$b(16)=31.$$

The trajectory is

$$31\rightarrow39\rightarrow49\rightarrow31.$$

Therefore,

$$a(16)=3.$$

### Example 5 — Starting Within Cycle III

For n = 19,

$$b(19)=37.$$

The trajectory is

$$37\rightarrow47\rightarrow59\rightarrow37.$$

Therefore,

$$a(19)=3.$$

### Example 6 — Starting Within Cycle IV

For n = 31,

$$b(31)=61.$$

The trajectory is

$$61\rightarrow77\rightarrow97\rightarrow61.$$

Therefore,

$$a(31)=3.$$

### Summary of Examples

| n | Starting value | Eventual cycle | Preperiod μ | Period λ | a(n) |
|---|---|---|---|---|---|
| 1 | 1 | I | 0 | 1 | 1 |
| 2 | 3 | I | 1 | 1 | 2 |
| 3 | 5 | I | 4 | 1 | 5 |
| 16 | 31 | II | 0 | 3 | 3 |
| 19 | 37 | III | 0 | 3 | 3 |
| 31 | 61 | IV | 0 | 3 | 3 |

## 6. Repository Contents

| File | Description |
|---|---|
| [README.md](README.md) | Mathematical definition, research documentation, examples, and references |
| [b401143.txt](b401143.txt) | Sequence data for n = 1 through 10000 |
| [a401143.py](a401143.py) | Python implementation of the reduced transformation and first-repeat sequence |

## 7. Python Implementation

The following reference implementation is based on the Python algorithm published in OEIS A401143.

```python
def T(k):
    y = 5*k + (3 if k % 4 == 1 else 1)

    while y % 2 == 0:
        y //= 2

    return y


def a(n):
    k, seen = 2*n - 1, set()

    while k not in seen:
        seen.add(k)
        k = T(k)

    return len(seen)
```

The implementation uses exact Python integer arithmetic and performs complete power-of-2 reduction at every iteration.

The set `seen` stores all distinct values encountered before the first repetition.

The number of distinct values encountered is equal to the first-repeat time.

The implementation assumes eventual repetition. It does not decide divergence or establish universal convergence.

### 7.1. Reproducing the B-file

The accompanying Python script includes input validation and a command-line interface.

To reproduce the first 10,000 sequence terms, run:

```bash
python a401143.py --terms 10000 > b401143.txt
```

To generate the first 100 terms, run:

```bash
python a401143.py --terms 100
```

The output follows the standard OEIS two-column format:

```text
n a(n)
```

No external Python libraries are required.

## 8. Computational Data and Reproducibility

The accompanying B-file contains 10,000 indexed sequence terms covering

$$1\leq n\leq10000.$$

The corresponding positive odd starting values cover

$$1\leq 2n-1\leq19999.$$

All 10,000 entries have been independently recomputed using the accompanying Python implementation and compared against the supplied B-file, with exact agreement.

| Verification parameter | Result |
|---|---|
| Number of indexed terms | 10,000 |
| First index | 1 |
| Last index | 10,000 |
| Largest starting value | 19,999 |
| First sequence value | 1 |
| Last sequence value | 15 |
| Maximum first-repeat time in the dataset | 49 |
| Distinct observed cycles | 4 |
| Number of discrepancies | 0 |
| Verification result | Exact agreement |

The first entries are

```text
1 1
2 2
3 5
4 4
5 3
6 5
7 7
8 4
9 6
10 3
```

The final entry is

```text
10000 15
```

**Official OEIS data:** [b401143.txt](https://oeis.org/A401143/b401143.txt)

**Repository data:** [b401143.txt](b401143.txt)

**Reproducible implementation:** [a401143.py](a401143.py)

## 9. Basin Statistics for the Repository Dataset

In addition to reproducing the first-repeat times, all 10,000 trajectories were independently classified according to their eventual cycles.

The resulting finite-sample basin statistics are:

| Attractor | Period | Starting values | Percentage |
|---|---|---|---|
| 1 | 1 | 6,361 | 63.61% |
| 31 → 39 → 49 → 31 | 3 | 1,291 | 12.91% |
| 37 → 47 → 59 → 37 | 3 | 1,942 | 19.42% |
| 61 → 77 → 97 → 61 | 3 | 406 | 4.06% |
| Total | — | 10,000 | 100.00% |

The fixed point at 1 has the largest observed basin within this finite dataset.

Among the three nontrivial cycles, the cycle represented by 37 has the largest observed basin.

Every starting value in the repository dataset eventually enters one of the four documented cycles.

These percentages are empirical statistics for the first 10,000 positive odd starting values. They are not asserted to be asymptotic basin densities or the basin proportions of the full research-scale computational investigation.

## 10. Research Background and Publication History

The mathematical framework underlying OEIS A401143 is documented in the following research publication.

### Primary Research — Official OEIS Reference

**The Reduced 5k + 1(3)/4 Collatz-Type Domain with Four Observed Attractors: Algebraic Structure, Basin Statistics, Probabilistic Contraction, and Exhaustive Verification up to 10^10**

- Author: Farhad Banazadeh
- Publication year: 2026
- Repository: Zenodo
- Zenodo record ID: 22726453
- Computational verification bound: 10^10
- DOI: [10.5281/zenodo.22726453](https://doi.org/10.5281/zenodo.22726453)
- Publication record: [Zenodo 22726453](https://zenodo.org/records/22726453)

This publication constitutes the primary research reference recorded in the LINKS section of OEIS A401143.

The associated research framework includes:

- Residue-dependent 5k + {1,3} transformations.
- Complete 2-adic reduction.
- Algebraic structure of the reduced transformation.
- Preservation of the positive odd integer domain.
- Analysis of four observed positive attractors.
- Basin statistics and attractor classification.
- Probabilistic contraction.
- First-repeat times and eventual periodicity.
- Exhaustive computational verification up to 10^10.

### 10.1. Research and Documentation

| Research component | Reference |
|---|---|
| Primary mathematical and computational research | [Zenodo 22726453](https://zenodo.org/records/22726453) |
| Permanent research DOI | [10.5281/zenodo.22726453](https://doi.org/10.5281/zenodo.22726453) |
| OEIS sequence submission | [A401143](https://oeis.org/A401143) |
| OEIS submission date | October 16, 2026 |
| OEIS editorial history | [A401143 — Revision History](https://oeis.org/history?seq=A401143) |
| Official OEIS sequence data | [OEIS B-file](https://oeis.org/A401143/b401143.txt) |
| Repository computational dataset | [10,000-term B-file](b401143.txt) |
| Reproducible Python implementation | [a401143.py](a401143.py) |

## 11. Computational Results and Open Problems

The associated research reports exhaustive computational verification up to

$$10^{10}=10,000,000,000.$$

The four observed positive attractors are

$$C_1=\{1\},$$

$$C_2=\{31,39,49\},$$

$$C_3=\{37,47,59\},$$

$$C_4=\{61,77,97\}.$$

Let

$$C=C_1\cup C_2\cup C_3\cup C_4.$$

A natural universal convergence conjecture is that every positive odd integer eventually enters one of these four cycles.

Formally,

$$\forall k\in D,\quad\exists j\geq0:\ T^j(k)\in C.$$

If this conjecture holds, every admissible starting value has a finite first-repeat time, and the four documented cycles constitute the complete positive cycle structure of the transformation.

However, the following questions remain open globally:

- Whether every positive odd integer eventually enters one of the four observed cycles.
- Whether additional positive cycles exist.
- Whether divergent trajectories exist.
- Whether the four basins possess asymptotic densities.
- Whether probabilistic contraction can be developed into a rigorous universal convergence argument.

Finite computational verification does not constitute a mathematical proof of universal convergence.

## 12. Mathematica Implementation

The following Mathematica implementation was contributed to OEIS A401143 by Paolo Xausa on October 21, 2026.

```mathematica
A401143[n_] :=
 Length[
   NestWhileList[
     #/2^IntegerExponent[#, 2] &[
       5*# + If[Mod[#, 4] == 1, 3, 1]
     ] &,
     2*n - 1,
     UnsameQ,
     All
   ]
 ] - 1;

Array[A401143, 100]
```

This implementation computes the same first-repeat statistic using Mathematica's integer valuation and trajectory iteration functions.

## 13. Related OEIS Sequences

The following sequences are cross-referenced in the official OEIS entry:

- [A005408](https://oeis.org/A005408) — Positive odd integers.
- [A007814](https://oeis.org/A007814) — 2-adic valuation.
- [A400174](https://oeis.org/A400174) — First-repeat times under the reduced (5k ± 1)/4 Collatz-type map.
- [A399120](https://oeis.org/A399120) — First-repeat times under the reduced ternary 4k − {1,2} Collatz-type map.
- [A399761](https://oeis.org/A399761) — First-repeat times under the reduced ternary 4k + {1,2} Collatz-type map.

### 13.1. Additional Related Collatz-Type Investigations

- [A397904](https://oeis.org/A397904) — First-repeat times under the fully reduced (7k ± 1)/6 Collatz-type map with complete (2,3)-adic reduction.
- [A185023](https://oeis.org/A185023) — First-arrival times at 1 under the ternary (4k ± 1)/3 transformation, originally submitted by Michel Lagneau, with subsequent independent research and computational contributions by Farhad Banazadeh.

These investigations involve related dynamical questions but distinct transformations, reduction rules, or stopping criteria.

## 14. References

1. Farhad Banazadeh, [OEIS A401143](https://oeis.org/A401143), The On-Line Encyclopedia of Integer Sequences, October 16, 2026.

2. Farhad Banazadeh, *The Reduced 5k + 1(3)/4 Collatz-Type Domain with Four Observed Attractors: Algebraic Structure, Basin Statistics, Probabilistic Contraction, and Exhaustive Verification up to 10^10*, Zenodo, 2026. DOI: [10.5281/zenodo.22726453](https://doi.org/10.5281/zenodo.22726453).

3. [Official OEIS B-file for A401143](https://oeis.org/A401143/b401143.txt).

4. [OEIS A401143 — Historical Revision Record](https://oeis.org/history?seq=A401143).

5. Paolo Xausa, Mathematica implementation contributed to OEIS A401143, October 21, 2026.

6. [OEIS A400174](https://oeis.org/A400174), related residue-dependent reduced 5k + c transformation.

7. [OEIS A007814](https://oeis.org/A007814), 2-adic valuation.

## 15. Citation

### OEIS Sequence

Banazadeh, F. (2026). OEIS A401143 — First-Repeat Times in the Reduced 5k + 1(3)/4 Collatz-Type Map. The On-Line Encyclopedia of Integer Sequences.

https://oeis.org/A401143

### Associated Research Publication

Banazadeh, F. (2026). *The Reduced 5k + 1(3)/4 Collatz-Type Domain with Four Observed Attractors: Algebraic Structure, Basin Statistics, Probabilistic Contraction, and Exhaustive Verification up to 10^10*. Zenodo.

https://doi.org/10.5281/zenodo.22726453

## 16. Researcher Information

**Farhad Banazadeh**

Independent Mathematics Researcher

- ORCID: [0009-0004-7023-0298](https://orcid.org/0009-0004-7023-0298)
- GitHub: [FarhadBanazadeh](https://github.com/FarhadBanazadeh)
- OEIS contributor profile: [Farhad Banazadeh](https://oeis.org/wiki/User:Farhad_Banazadeh)

---

## Research Integrity Statement

The mathematical definition, four directly verified positive cycles, sequence data, and computational implementation are documented in accordance with OEIS A401143.

The accompanying 10,000-term repository dataset has been independently recomputed and checked with exact agreement.

The basin statistics presented in this README were independently calculated for the repository dataset.

The reported research-scale computational verification up to 10^10 is distinguished from the independent local verification of the accompanying sequence dataset.

Finite computational evidence and probabilistic contraction arguments do not, by themselves, establish universal convergence or globally exclude additional positive cycles.

---

**Research and sequence author:** Farhad Banazadeh

**Year:** 2026

**OEIS status:** Approved

**Observed positive attractors:** 4

**Observed cycle periods:** 1, 3, 3, 3

**Reduction method:** Complete 2-adic reduction

**Computational verification bound reported in the research:** 10^10

**Independently reproduced repository sequence terms:** 10,000

**Primary research DOI:** [10.5281/zenodo.22726453](https://doi.org/10.5281/zenodo.22726453)
