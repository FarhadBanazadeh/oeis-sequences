# OEIS A400174 — First-Repeat Times in the Reduced (5k ± 1)/4 Collatz-Type Map

## Author

**Farhad Banazadeh**

- OEIS submission date: September 20, 2026
- OEIS status: Approved
- OEIS sequence: [A400174](https://oeis.org/A400174)
- Research DOI: [10.5281/zenodo.22709065](https://doi.org/10.5281/zenodo.22709065)
- Research publication: [Zenodo 22709065](https://zenodo.org/records/22709065)

## 1. Overview

This repository directory contains the mathematical documentation, computational implementation, and sequence data associated with OEIS A400174, introduced by Farhad Banazadeh.

The sequence counts the number of reduced iterations starting from the n-th positive odd integer, 2n − 1, until the first repeated value under a residue-dependent 5k ± 1 Collatz-type transformation, or −1 if no value ever repeats.

The transformation incorporates complete power-of-2 reduction and exhibits two known positive cycles: a fixed point at 1 and a cycle of period three.

The associated research investigates this dynamical system within the broader framework of generalized Collatz-type transformations.

## 2. Mathematical Definition

Let

$$b(n)=2n-1,\qquad n\geq1.$$

The starting values are precisely the positive odd integers, corresponding to [OEIS A005408](https://oeis.org/A005408).

Define the reduced transformation

$$T(k)=\begin{cases}
\dfrac{5k-1}{2^{v_2(5k-1)}},&k\equiv1\pmod4,\\
\dfrac{5k+1}{2^{v_2(5k+1)}},&k\equiv3\pmod4.
\end{cases}$$

Here, $v_2(m)$ denotes the exponent of the highest power of 2 dividing m, corresponding to [OEIS A007814](https://oeis.org/A007814).

The sequence is defined by

$$a(n)=\min\{j\geq1:T^j(2n-1)=T^i(2n-1),\ 0\leq i<j\},$$

if such j exists, and a(n) = −1 otherwise.

If a trajectory has preperiod length μ and eventual cycle length λ, then

$$a(n)=\mu+\lambda.$$

### 2.1. Complete Power-of-2 Reduction

The numerator is divisible by 4 in both admissible residue classes.

| Residue k mod 4 | Numerator | Minimum reduction factor |
|---|---|---|
| 1 | 5k − 1 | 4 |
| 3 | 5k + 1 | 4 |

All factors of 2 are removed in a single reduced iteration.

Consequently, the transformation preserves the domain

$$D=\{k\in\mathbb{Z}_{>0}:k\equiv1\pmod2\}.$$

The reduced iteration count is distinct from the number of individual divisions by 2.

## 3. Known Positive Cycles

Two positive cycles are known for this reduced transformation.

### Cycle I — Fixed Point

$$1\rightarrow1.$$

Indeed,

$$T(1)=\frac{5-1}{2^2}=1.$$

The cycle length is

$$\lambda_1=1.$$

### Cycle II — Period 3

$$7\rightarrow9\rightarrow11\rightarrow7.$$

The individual transitions are

$$T(7)=\frac{36}{2^2}=9,$$

$$T(9)=\frac{44}{2^2}=11,$$

$$T(11)=\frac{56}{2^3}=7.$$

The cycle length is

$$\lambda_2=3.$$

| Cycle | Members | Period |
|---|---|---|
| I | 1 | 1 |
| II | 7, 9, 11 | 3 |

Starting values already belonging to the three-cycle have first-repeat times equal to 3.

## 4. Initial Sequence Terms

```text
1, 2, 3, 3, 3, 3, 2, 4, 4, 3,
3, 5, 8, 5, 4, 7, 4, 4, 6, 6,
3, 6, 4, 8, 5, 2, 5, 8, 11, 7,
4, 10, 13, 4, 7, 10, 13, 9, 3, 9
```

**OEIS offset:** 1,2

**OEIS keyword:** nonn

These initial values agree with the sequence data published in OEIS A400174.

## 5. Examples

### Example 1 — Starting at the Fixed Point

For n = 1,

$$b(1)=1.$$

The trajectory is

$$1\rightarrow1.$$

The first repeated value occurs after one iteration.

Therefore,

$$a(1)=1.$$

### Example 2 — Convergence to the Fixed Point

For n = 2,

$$b(2)=3.$$

The trajectory is

$$3\rightarrow1\rightarrow1.$$

The preperiod and eventual cycle lengths are

$$\mu=1,\qquad\lambda=1.$$

Therefore,

$$a(2)=2.$$

### Example 3 — Starting Within the Three-Cycle

For n = 4,

$$b(4)=7.$$

The trajectory is

$$7\rightarrow9\rightarrow11\rightarrow7.$$

The first repeated value occurs after three iterations.

Therefore,

$$a(4)=3.$$

### Example 4 — Convergence to the Three-Cycle

For n = 8,

$$b(8)=15.$$

The trajectory is

$$15\rightarrow19\rightarrow3\rightarrow1\rightarrow1.$$

This trajectory enters the fixed point rather than the three-cycle, illustrating that the first-repeat time depends on both the transient trajectory and the eventual cycle.

Thus,

$$\mu=3,\qquad\lambda=1,$$

and

$$a(8)=4.$$

For an example of convergence to the three-cycle, take n = 9, corresponding to b(9) = 17:

$$17\rightarrow21\rightarrow13\rightarrow1\rightarrow1.$$

This trajectory also reaches the fixed point. A direct example of entry into the three-cycle is obtained from n = 12:

$$23\rightarrow29\rightarrow9\rightarrow11\rightarrow7\rightarrow9.$$

Therefore,

$$\mu=2,\qquad\lambda=3,$$

and

$$a(12)=5.$$

### Summary of Examples

| n | Starting value | Eventual cycle | Preperiod μ | Period λ | a(n) |
|---|---|---|---|---|---|
| 1 | 1 | Fixed point | 0 | 1 | 1 |
| 2 | 3 | Fixed point | 1 | 1 | 2 |
| 3 | 5 | Fixed point | 2 | 1 | 3 |
| 4 | 7 | Three-cycle | 0 | 3 | 3 |
| 5 | 9 | Three-cycle | 0 | 3 | 3 |
| 6 | 11 | Three-cycle | 0 | 3 | 3 |
| 8 | 15 | Fixed point | 3 | 1 | 4 |
| 12 | 23 | Three-cycle | 2 | 3 | 5 |

## 6. Repository Contents

| File | Description |
|---|---|
| [README.md](README.md) | Mathematical definition, research documentation, examples, and references |
| [b400174.txt](b400174.txt) | Sequence data for n = 1 through 10000 |
| [a400174.py](a400174.py) | Python implementation of the reduced transformation and first-repeat sequence |

## 7. Python Implementation

The following reference implementation is based on the Python algorithm published in OEIS A400174.

```python
def T(k):
    y = 5*k + (-1 if k % 4 == 1 else 1)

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

The accompanying Python script includes a command-line interface.

To reproduce the first 10,000 sequence terms, run:

```bash
python a400174.py --terms 10000 > b400174.txt
```

To generate the first 100 terms, run:

```bash
python a400174.py --terms 100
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

All 10,000 entries have been independently recomputed using the mathematical algorithm and compared against the supplied B-file, with exact agreement.

| Verification parameter | Result |
|---|---|
| Number of indexed terms | 10,000 |
| First index | 1 |
| Last index | 10,000 |
| Largest starting value | 19,999 |
| First sequence value | 1 |
| Last sequence value | 12 |
| Maximum first-repeat time in the dataset | 57 |
| Number of discrepancies | 0 |
| Verification result | Exact agreement |

The first entries are

```text
1 1
2 2
3 3
4 3
5 3
6 3
7 2
8 4
9 4
10 3
```

The final entry is

```text
10000 12
```

**Official OEIS data:** [b400174.txt](https://oeis.org/A400174/b400174.txt)

**Repository data:** [b400174.txt](b400174.txt)

The local verification establishes agreement between the supplied sequence dataset and the implemented first-repeat algorithm over the specified finite index range.

## 9. Research Background and Publication History

The mathematical framework underlying OEIS A400174 is documented in the following research publication.

### Primary Research — Official OEIS Reference

**Ternary (5k ± 1)/4 Collatz-Type Map with Two Observed Attractors**

- Author: Farhad Banazadeh
- Publication year: 2026
- Repository: Zenodo
- Zenodo record ID: 22709065
- DOI: [10.5281/zenodo.22709065](https://doi.org/10.5281/zenodo.22709065)
- Publication record: [Zenodo 22709065](https://zenodo.org/records/22709065)

This publication constitutes the primary research reference recorded in the LINKS section of OEIS A400174.

The associated mathematical framework concerns:

- Residue-dependent 5k ± 1 transformations.
- Complete power-of-2 reduction.
- Dynamics on positive odd integers.
- The fixed point at 1.
- The positive three-cycle 7 → 9 → 11 → 7.
- First-repeat times and eventual periodicity.
- Computational investigation of generalized Collatz-type dynamics.

### 9.1. Research and Documentation

| Research component | Reference |
|---|---|
| Primary research publication | [Zenodo 22709065](https://zenodo.org/records/22709065) |
| OEIS sequence submission | [A400174](https://oeis.org/A400174) |
| OEIS submission date | September 20, 2026 |
| OEIS editorial history | [Revision History](https://oeis.org/history?seq=A400174) |
| Official OEIS sequence data | [OEIS B-file](https://oeis.org/A400174/b400174.txt) |
| Repository computational dataset | [10,000-term B-file](b400174.txt) |
| Reproducible Python implementation | [a400174.py](a400174.py) |

## 10. Computational Results and Open Problems

The two known positive attractors are:

- The fixed point 1.
- The three-cycle 7 → 9 → 11 → 7.

A natural universal convergence conjecture is that every positive odd integer eventually enters one of these two cycles.

Let

$$C=\{1,7,9,11\}.$$

The conjecture can be expressed as

$$\forall k\in D,\quad\exists j\geq0:\ T^j(k)\in C.$$

Additional positive cycles or divergent trajectories have not been excluded globally by the finite sequence verification presented here.

Finite computational evidence does not constitute a mathematical proof of universal convergence.

## 11. Mathematica Implementation

The following Mathematica implementation was contributed to OEIS A400174 by Paolo Xausa on October 21, 2026.

```mathematica
A400174[n_] :=
 Length[
   NestWhileList[
     #/2^IntegerExponent[#, 2] &[
       5*# + If[Mod[#, 4] == 1, -1, 1]
     ] &,
     2*n - 1,
     UnsameQ,
     All
   ]
 ] - 1;

Array[A400174, 100]
```

This implementation computes the same first-repeat statistic using Mathematica's integer valuation and trajectory iteration functions.

## 12. Related OEIS Sequences

The following sequences are cross-referenced in the official OEIS entry:

- [A005408](https://oeis.org/A005408) — Positive odd integers.
- [A006666](https://oeis.org/A006666)
- [A007814](https://oeis.org/A007814) — 2-adic valuation.
- [A090691](https://oeis.org/A090691)
- [A133420](https://oeis.org/A133420)
- [A401143](https://oeis.org/A401143)

### Related Collatz-Type Investigations

Additional related investigations by Farhad Banazadeh include:

- [A399120](https://oeis.org/A399120) — First-repeat times under the reduced ternary 4k − {1,2} Collatz-type map.
- [A399761](https://oeis.org/A399761) — First-repeat times under the reduced ternary 4k + {1,2} Collatz-type map.
- [A400182](https://oeis.org/A400182) — First-repeat times under the reduced residue-dependent 6k ± {1,2} Collatz-type map with complete power-of-5 reduction.

These investigations involve related dynamical questions but distinct transformations and reduction rules.

## 13. References

1. Farhad Banazadeh, [OEIS A400174](https://oeis.org/A400174), The On-Line Encyclopedia of Integer Sequences, September 20, 2026.

2. Farhad Banazadeh, *Ternary (5k ± 1)/4 Collatz-Type Map with Two Observed Attractors*, Zenodo, 2026. DOI: [10.5281/zenodo.22709065](https://doi.org/10.5281/zenodo.22709065).

3. [Official OEIS B-file for A400174](https://oeis.org/A400174/b400174.txt).

4. [OEIS A400174 — Historical Revision Record](https://oeis.org/history?seq=A400174).

5. Paolo Xausa, Mathematica implementation contributed to OEIS A400174, October 21, 2026.

6. [OEIS A007814](https://oeis.org/A007814), 2-adic valuation.

## 14. Citation

### OEIS Sequence

Banazadeh, F. (2026). OEIS A400174 — First-Repeat Times in the Reduced (5k ± 1)/4 Collatz-Type Map. The On-Line Encyclopedia of Integer Sequences.

https://oeis.org/A400174

### Associated Research Publication

Banazadeh, F. (2026). *Ternary (5k ± 1)/4 Collatz-Type Map with Two Observed Attractors*. Zenodo.

https://doi.org/10.5281/zenodo.22709065

---

## Research Integrity Statement

The mathematical definition, known positive cycles, sequence data, and computational implementation are documented in accordance with OEIS A400174.

The accompanying 10,000-term dataset has been independently recomputed and checked with exact agreement.

The local computational verification is limited to the specified sequence dataset and does not constitute a proof of universal convergence.

The distinction between mathematical identities, finite computational evidence, and unresolved conjectures is maintained throughout this repository documentation.

---

**Research and sequence author:** Farhad Banazadeh

**Year:** 2026

**OEIS status:** Approved

**Known positive cycles:** 2

**Cycle periods:** 1, 3

**Independently reproduced sequence terms:** 10,000

**Primary research DOI:** [10.5281/zenodo.22709065](https://doi.org/10.5281/zenodo.22709065)
