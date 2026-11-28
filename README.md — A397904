# OEIS A397904 — First-Repeat Times in the Fully Reduced (7k ± 1)/6 Collatz-Type Map

## Author

**Farhad Banazadeh**

- OEIS submission date: October 9, 2026
- OEIS status: Approved
- OEIS sequence: [A397904](https://oeis.org/A397904)
- Research DOI: [10.5281/zenodo.22829703](https://doi.org/10.5281/zenodo.22829703)
- Research publication: [Zenodo 22829703](https://zenodo.org/records/22829703)
- Computational verification bound reported in the research: 10^11

## 1. Overview

This repository directory contains the mathematical documentation, computational implementation, and sequence data associated with OEIS A397904, introduced by Farhad Banazadeh.

The sequence counts the number of iterations starting from the n-th positive integer coprime to 6 until the first repeated value under the fully reduced residue-dependent (7k ± 1)/6 Collatz-type map, or −1 if no value ever repeats.

Unlike transformations involving reduction by powers of a single prime, this dynamical system incorporates complete reduction by both powers of 2 and powers of 3.

The associated research investigates the algebraic and computational properties of this transformation and reports exhaustive computational verification up to 10^11, with a single observed positive attractor: the fixed point at 1.

## 2. Mathematical Definition

Let

$$b(n)=3n-2+\frac{1+(-1)^n}{2},\qquad n\geq1.$$

The starting values are precisely the positive integers coprime to 6, corresponding to [OEIS A007310](https://oeis.org/A007310).

The initial starting values are

```text
1, 5, 7, 11, 13, 17, 19, 23, 25, 29,
31, 35, 37, 41, 43, 47, 49, 53, 55, 59
```

Define the fully reduced transformation

$$T(k)=\begin{cases}
\dfrac{7k-1}{2^{v_2(7k-1)}3^{v_3(7k-1)}},&k\equiv1\pmod6,\\
\dfrac{7k+1}{2^{v_2(7k+1)}3^{v_3(7k+1)}},&k\equiv5\pmod6.
\end{cases}$$

Here, $v_p(m)$ denotes the exponent of the highest power of the prime p dividing m.

In particular:

- $v_2(m)$ corresponds to [OEIS A007814](https://oeis.org/A007814).
- $v_3(m)$ corresponds to [OEIS A007949](https://oeis.org/A007949).

The sequence is defined by

$$a(n)=\min\{j\geq1:T^j(b(n))=T^i(b(n)),\ 0\leq i<j\},$$

if such j exists, and a(n) = −1 otherwise.

If a trajectory has preperiod length μ and eventual cycle length λ, then

$$a(n)=\mu+\lambda.$$

### 2.1. Complete (2,3)-Adic Reduction

The numerator is divisible by 6 in both admissible residue classes.

| Residue k mod 6 | Numerator | Minimum reduction factor |
|---|---|---|
| 1 | 7k − 1 | 6 |
| 5 | 7k + 1 | 6 |

All factors of 2 and 3 are removed within a single reduced iteration.

Consequently, the transformation preserves the domain

$$D=\{k\in\mathbb{Z}_{>0}:\gcd(k,6)=1\}.$$

Equivalently,

$$D=\{k\in\mathbb{Z}_{>0}:k\equiv1,5\pmod6\}.$$

The reduction is not restricted to division by powers of 6. The powers of 2 and 3 are removed independently, including any remaining factors of either prime.

The reduced iteration count must therefore be distinguished from the number of individual divisions by 2 or 3.

## 3. Known Positive Cycle

### Cycle I — Fixed Point at 1

The single observed positive attractor is

$$1\rightarrow1.$$

Indeed,

$$T(1)=\frac{7-1}{2^1 3^1}=1.$$

The cycle length is

$$\lambda=1.$$

| Cycle | Representative | Period |
|---|---|---|
| I | 1 | 1 |

The associated research reports that every admissible starting value within the investigated finite range eventually enters this fixed point.

This computational observation does not globally exclude additional cycles or divergent trajectories.

### 3.1. Relationship Between First-Arrival and First-Repeat Times

For trajectories that reach 1, define the first-arrival time

$$\tau(k)=\min\{j\geq0:T^j(k)=1\}.$$

Since 1 is a fixed point, the first-repeat time satisfies

$$a(n)=\tau(b(n))+1.$$

In particular,

$$a(1)=1,$$

although the first-arrival time of the starting value 1 is zero.

This distinction is essential when comparing A397904 with other Collatz-type stopping-time sequences.

## 4. Initial Sequence Terms

```text
1, 2, 2, 4, 3, 3, 5, 2, 5, 4,
2, 3, 7, 2, 6, 3, 6, 3, 2, 3,
9, 6, 4, 8, 6, 3, 3, 7, 5, 4,
4, 8, 6, 4, 3, 8, 9, 5, 5, 3
```

**OEIS offset:** 1,2

**OEIS keyword:** nonn

These initial values agree with the sequence data published in OEIS A397904.

## 5. Examples

### Example 1 — Starting at the Fixed Point

For n = 1,

$$b(1)=1.$$

The trajectory is

$$1\rightarrow1.$$

The first repeated value occurs after one iteration.

Therefore,

$$a(1)=1.$$

### Example 2 — Direct Convergence to 1

For n = 2,

$$b(2)=5.$$

Since

$$T(5)=\frac{36}{2^2 3^2}=1,$$

the trajectory is

$$5\rightarrow1\rightarrow1.$$

Therefore,

$$a(2)=2.$$

### Example 3 — A Four-Step First-Repeat Trajectory

For n = 4,

$$b(4)=11.$$

The trajectory is

$$11\rightarrow13\rightarrow5\rightarrow1\rightarrow1.$$

The preperiod and eventual cycle lengths are

$$\mu=3,\qquad\lambda=1.$$

Therefore,

$$a(4)=4.$$

### Example 4 — A Longer Transient Trajectory

For n = 13,

$$b(13)=37.$$

The trajectory is

$$37\rightarrow43\rightarrow25\rightarrow29\rightarrow17\rightarrow5\rightarrow1\rightarrow1.$$

The first repeated value occurs after seven iterations.

Thus,

$$\mu=6,\qquad\lambda=1,$$

and

$$a(13)=7.$$

### Example 5 — Complete Reduction of a Larger Starting Value

For n = 29,

$$b(29)=85.$$

The first reduced iteration is

$$T(85)=\frac{594}{2^1 3^3}=11.$$

The complete trajectory is

$$85\rightarrow11\rightarrow13\rightarrow5\rightarrow1\rightarrow1.$$

Therefore,

$$a(29)=5.$$

### Summary of Examples

| n | Starting value b(n) | Eventual cycle | Preperiod μ | Period λ | a(n) |
|---|---|---|---|---|---|
| 1 | 1 | Fixed point 1 | 0 | 1 | 1 |
| 2 | 5 | Fixed point 1 | 1 | 1 | 2 |
| 4 | 11 | Fixed point 1 | 3 | 1 | 4 |
| 13 | 37 | Fixed point 1 | 6 | 1 | 7 |
| 29 | 85 | Fixed point 1 | 4 | 1 | 5 |

## 6. Repository Contents

| File | Description |
|---|---|
| [README.md](README.md) | Mathematical definition, research documentation, examples, and references |
| [b397904.txt](b397904.txt) | Official sequence data for n = 1 through 10000 |
| [a397904.py](a397904.py) | Python implementation of the fully reduced transformation and first-repeat sequence |

## 7. Python Implementation

The following reference implementation is based on the Python algorithm published in OEIS A397904.

```python
def T(k):
    y = 7*k + (-1 if k % 6 == 1 else 1)

    while y % 2 == 0:
        y //= 2

    while y % 3 == 0:
        y //= 3

    return y


def a(n):
    k = 3*n - 2 + (1 if n % 2 == 0 else 0)
    seen = set()

    while k not in seen:
        seen.add(k)
        k = T(k)

    return len(seen)
```

The implementation uses exact Python integer arithmetic and performs complete reduction by powers of both 2 and 3.

The set `seen` stores the distinct values encountered before the first repetition.

The number of distinct values encountered is equal to the first-repeat time.

The implementation assumes eventual repetition. It does not decide divergence or establish universal convergence.

### 7.1. Reproducing the B-file

The accompanying Python script includes input validation and a command-line interface for generating indexed sequence data.

To reproduce the first 10,000 sequence terms, run:

```bash
python a397904.py --terms 10000 > b397904.txt
```

To generate the first 100 terms, run:

```bash
python a397904.py --terms 100
```

The output follows the standard OEIS two-column format:

```text
n a(n)
```

No external Python libraries are required.

## 8. Computational Data and Reproducibility

The accompanying B-file contains 10,000 indexed sequence terms covering

$$1\leq n\leq10000.$$

The corresponding starting values are the first 10,000 positive integers coprime to 6, with the largest starting value given by

$$b(10000)=29999.$$

All 10,000 entries have been independently recomputed using the mathematical algorithm and compared against the supplied B-file, with exact agreement.

Every trajectory in this dataset was also checked to confirm that its first repeated value is 1.

| Verification parameter | Result |
|---|---|
| Number of indexed terms | 10,000 |
| First index | 1 |
| Last index | 10,000 |
| Largest starting value | 29,999 |
| First sequence value | 1 |
| Last sequence value | 5 |
| Maximum first-repeat time in the dataset | 25 |
| Maximum first-arrival time at 1 in the dataset | 24 |
| Distinct first repeated values | 1 only |
| Number of discrepancies | 0 |
| Verification result | Exact agreement |

The first entries are

```text
1 1
2 2
3 2
4 4
5 3
6 3
7 5
8 2
9 5
10 4
```

The final entry is

```text
10000 5
```

### 8.1. Official OEIS Data and Repository Data

The official OEIS B-file is credited to Farhad Banazadeh and contains 10,000 indexed sequence terms.

**Official OEIS data:** [b397904.txt](https://oeis.org/A397904/b397904.txt)

**Repository data:** [b397904.txt](b397904.txt)

**Reproducible implementation:** [a397904.py](a397904.py)

The local verification establishes agreement between the supplied sequence dataset and the implemented first-repeat algorithm over the specified finite index range.

The verification of these 10,000 sequence terms is distinct from the research-scale exhaustive computational investigation up to 10^11.

## 9. Research Background and Publication History

The mathematical framework underlying OEIS A397904 is documented in the following research publication.

### Primary Research — Official OEIS Reference

**Ternary (7k ± 1)/6 Collatz-Type Map with a Single Observed Attractor: Complete (2, 3)-Adic Reduction, Algebraic Cycle Analysis, and Exhaustive Computational Verification up to 10^11**

- Author: Farhad Banazadeh
- Publication year: 2026
- Repository: Zenodo
- Zenodo record ID: 22829703
- Computational verification bound: 10^11
- DOI: [10.5281/zenodo.22829703](https://doi.org/10.5281/zenodo.22829703)
- Publication record: [Zenodo 22829703](https://zenodo.org/records/22829703)

This publication constitutes the primary research reference recorded in the LINKS section of OEIS A397904.

The associated mathematical and computational framework includes:

- Residue-dependent integer transformations.
- Complete 2-adic reduction.
- Complete 3-adic reduction.
- Preservation of the positive integer domain coprime to 6.
- Algebraic cycle analysis.
- Investigation of the fixed point at 1.
- First-arrival and first-repeat statistics.
- Exhaustive computational verification up to 10^11.
- Investigation of universal convergence as an open mathematical problem.

### 9.1. Research and Documentation

| Research component | Reference |
|---|---|
| Primary mathematical and computational research | [Zenodo 22829703](https://zenodo.org/records/22829703) |
| Permanent research DOI | [10.5281/zenodo.22829703](https://doi.org/10.5281/zenodo.22829703) |
| OEIS sequence submission | [A397904](https://oeis.org/A397904) |
| OEIS submission date | October 9, 2026 |
| OEIS editorial history | [A397904 — Revision History](https://oeis.org/history?seq=A397904) |
| Official OEIS sequence data | [OEIS B-file](https://oeis.org/A397904/b397904.txt) |
| Repository computational dataset | [10,000-term B-file](b397904.txt) |
| Reproducible Python implementation | [a397904.py](a397904.py) |

## 10. Computational Results and Open Problems

The associated research reports exhaustive computational verification for admissible positive starting values up to

$$10^{11}=100,000,000,000.$$

The reported computational results identify a single observed positive attractor:

$$1\rightarrow1.$$

A natural universal convergence conjecture is that every positive integer coprime to 6 eventually reaches 1.

Formally,

$$\forall k\in D,\quad\exists j\geq0:\ T^j(k)=1.$$

If this conjecture holds, every admissible positive starting value has a finite first-repeat time, and the fixed point at 1 is the only positive cycle.

However, the following questions remain open globally:

- Whether every admissible positive starting value eventually reaches 1.
- Whether additional positive cycles exist outside the investigated computational range.
- Whether divergent trajectories exist.
- Whether universal convergence can be established through a rigorous mathematical argument.

Finite computational verification does not constitute a mathematical proof of universal convergence.

The distinction between exact mathematical identities, observed computational behavior, and unresolved conjectures is maintained throughout this repository documentation.

## 11. Related OEIS Sequences

The following sequences are cross-referenced in the official OEIS entry:

- [A006666](https://oeis.org/A006666)
- [A007310](https://oeis.org/A007310) — Positive integers coprime to 6.
- [A330920](https://oeis.org/A330920)
- [A400174](https://oeis.org/A400174) — First-repeat times under the reduced (5k ± 1)/4 Collatz-type map.
- [A400182](https://oeis.org/A400182) — First-repeat times under the reduced residue-dependent 6k ± {1,2} Collatz-type map.

### 11.1. Related Collatz-Type Investigations

Additional related investigations by Farhad Banazadeh include:

- [A399120](https://oeis.org/A399120) — First-repeat times under the reduced ternary 4k − {1,2} Collatz-type map.
- [A399761](https://oeis.org/A399761) — First-repeat times under the reduced ternary 4k + {1,2} Collatz-type map.
- [A185023](https://oeis.org/A185023) — First-arrival times at 1 under the ternary (4k ± 1)/3 transformation, originally submitted by Michel Lagneau, with subsequent independent investigation and computational contributions by Farhad Banazadeh.

### 11.2. Related Mathematical Sequences

- [A007814](https://oeis.org/A007814) — 2-adic valuation.
- [A007949](https://oeis.org/A007949) — 3-adic valuation.

These sequences belong to related mathematical and computational investigations but involve distinct transformations, reduction rules, or stopping criteria.

## 12. References

1. Farhad Banazadeh, [OEIS A397904](https://oeis.org/A397904), The On-Line Encyclopedia of Integer Sequences, October 9, 2026.

2. Farhad Banazadeh, *Ternary (7k ± 1)/6 Collatz-Type Map with a Single Observed Attractor: Complete (2, 3)-Adic Reduction, Algebraic Cycle Analysis, and Exhaustive Computational Verification up to 10^11*, Zenodo, 2026. DOI: [10.5281/zenodo.22829703](https://doi.org/10.5281/zenodo.22829703).

3. [Official OEIS B-file for A397904](https://oeis.org/A397904/b397904.txt).

4. [OEIS A397904 — Historical Revision Record](https://oeis.org/history?seq=A397904).

5. [OEIS A007310](https://oeis.org/A007310), positive integers coprime to 6.

6. [OEIS A007814](https://oeis.org/A007814), 2-adic valuation.

7. [OEIS A007949](https://oeis.org/A007949), 3-adic valuation.

## 13. Citation

### OEIS Sequence

Banazadeh, F. (2026). OEIS A397904 — First-Repeat Times in the Fully Reduced (7k ± 1)/6 Collatz-Type Map. The On-Line Encyclopedia of Integer Sequences.

https://oeis.org/A397904

### Associated Research Publication

Banazadeh, F. (2026). *Ternary (7k ± 1)/6 Collatz-Type Map with a Single Observed Attractor: Complete (2, 3)-Adic Reduction, Algebraic Cycle Analysis, and Exhaustive Computational Verification up to 10^11*. Zenodo.

https://doi.org/10.5281/zenodo.22829703

## 14. Researcher Information

**Farhad Banazadeh**

Independent Mathematics Researcher

- ORCID: [0009-0004-7023-0298](https://orcid.org/0009-0004-7023-0298)
- GitHub: [FarhadBanazadeh](https://github.com/FarhadBanazadeh)
- OEIS contributor profile: [Farhad Banazadeh](https://oeis.org/wiki/User:Farhad_Banazadeh)

---

## Research Integrity Statement

The mathematical definition, observed positive attractor, sequence data, and computational implementation are documented in accordance with OEIS A397904 and its associated research publication.

The accompanying 10,000-term repository dataset has been independently recomputed and checked with exact agreement.

All trajectories in the locally verified dataset reach the fixed point at 1.

The reported research-scale computational verification up to 10^11 is distinguished from the independent local verification of the accompanying sequence dataset.

Finite computational evidence does not establish universal convergence or globally exclude additional cycles.

---

**Research and sequence author:** Farhad Banazadeh

**Year:** 2026

**OEIS status:** Approved

**Observed positive attractors:** 1

**Observed cycle period:** 1

**Reduction method:** Complete (2,3)-adic reduction

**Computational verification bound reported in the research:** 10^11

**Independently reproduced repository sequence terms:** 10,000

**Primary research DOI:** [10.5281/zenodo.22829703](https://doi.org/10.5281/zenodo.22829703)
