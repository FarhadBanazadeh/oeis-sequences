# OEIS A401144 — First-Repeat Times in the Reduced (⌊6k/5⌋ + 1)/5 Collatz-Type Map

## Author

**Farhad Banazadeh**

- OEIS submission date: October 16, 2026
- OEIS status: Approved
- OEIS sequence: [A401144](https://oeis.org/A401144)
- Research DOI: [10.5281/zenodo.22856438](https://doi.org/10.5281/zenodo.22856438)
- Research publication: [Zenodo 22856438](https://zenodo.org/records/22856438)
- Computational verification bound reported in the research: 10^11

## 1. Overview

This repository directory contains the mathematical documentation, computational implementation, and sequence data associated with OEIS A401144, introduced by Farhad Banazadeh.

The sequence counts the number of reduced iterations starting from a positive integer n until the first repeated value under a generalized floor-based Collatz-type transformation with complete power-of-5 reduction, or −1 if no value ever repeats.

The transformation exhibits one observed positive attractor, consisting of the four-cycle

$$1\rightarrow2\rightarrow3\rightarrow4\rightarrow1.$$

Unlike several related residue-dependent Collatz-type transformations, this map accepts every positive integer as an initial starting value.

The associated research investigates complete 5-adic reduction, residue algebra, critical multiplicative statistics, algebraic cycle constraints, and exhaustive first-descent verification up to 10^11.

## 2. Mathematical Definition

Let

$$G(k)=\left\lfloor\frac{6k}{5}\right\rfloor+1.$$

Define the reduced transformation

$$T(k)=\frac{G(k)}{5^{v_5(G(k))}},$$

where $v_5(m)$ denotes the 5-adic valuation of m:

$$v_5(m)=\max\{e\geq0:5^e\mid m\}.$$

The sequence is defined by

$$a(n)=\min\{j\geq1:T^j(n)=T^i(n),\ 0\leq i<j\},$$

if such j exists, and a(n) = −1 otherwise.

For an eventually periodic orbit with preperiod length μ and cycle length λ,

$$a(n)=\mu+\lambda.$$

### 2.1. Equivalent Residue-Dependent Form

Writing

$$r=k\bmod5,$$

we obtain

$$5G(k)=6k+5-r.$$

Consequently, the reduced transformation can equivalently be expressed as

$$T(k)=\frac{6k+5-r}{5^{v_5(6k+5-r)}}.$$

The corresponding residue-dependent numerators are:

| Residue k mod 5 | Additive constant | Numerator |
|---|---|---|
| 0 | 5 | 6k + 5 |
| 1 | 4 | 6k + 4 |
| 2 | 3 | 6k + 3 |
| 3 | 2 | 6k + 2 |
| 4 | 1 | 6k + 1 |

Every numerator is divisible by 5.

This representation connects the floor-based transformation to the broader family of residue-dependent generalized Collatz-type maps.

### 2.2. Complete Power-of-5 Reduction

All factors of 5 are removed in a single reduced iteration.

The initial domain is

$$D=\mathbb{Z}_{>0}.$$

After one application of T, every resulting value belongs to the reduced domain

$$D_5=\{k\in\mathbb{Z}_{>0}:5\nmid k\}.$$

In particular,

$$T(D)\subseteq D_5,$$

and

$$T(D_5)\subseteq D_5.$$

The starting value n is not normalized before the first iteration.

The sequence counts applications of the complete reduced transformation, rather than individual divisions by 5.

## 3. Known Positive Cycle

The directly verified positive cycle is

$$1\rightarrow2\rightarrow3\rightarrow4\rightarrow1.$$

Indeed,

$$T(1)=2,$$

$$T(2)=3,$$

$$T(3)=4,$$

and

$$T(4)=\frac{5}{5}=1.$$

The cycle length is

$$\lambda=4.$$

| Cycle representative | Members | Period |
|---|---|---|
| 1 | 1, 2, 3, 4 | 4 |

Every starting value belonging to this cycle has first-repeat time 4.

Therefore,

$$a(1)=a(2)=a(3)=a(4)=4.$$

The associated research reports entry into this cycle for every positive starting integer up to 10^11.

The existence of this cycle is directly established by the transformation itself. Its global uniqueness as a positive attractor remains a conjectural property beyond the verified computational range.

## 4. Initial Sequence Terms

```text
4, 4, 4, 4, 18, 6, 17, 5, 16, 7,
15, 5, 6, 14, 10, 5, 13, 9, 9, 5,
12, 8, 8, 19, 65, 11, 7, 7, 18, 18,
64, 10, 6, 6, 72, 14, 17, 63, 9, 10
```

**OEIS offset:** 1,1

**OEIS keyword:** nonn

These initial values agree with the sequence data published in OEIS A401144.

## 5. Examples

### Example 1 — Starting Within the Four-Cycle

For n = 1, the trajectory is

$$1\rightarrow2\rightarrow3\rightarrow4\rightarrow1.$$

The first repeated value occurs after four reduced iterations.

Therefore,

$$a(1)=4.$$

### Example 2 — Starting at Another Cycle Member

For n = 2, the trajectory is

$$2\rightarrow3\rightarrow4\rightarrow1\rightarrow2.$$

Therefore,

$$a(2)=4.$$

### Example 3 — Starting at 4

For n = 4, the trajectory is

$$4\rightarrow1\rightarrow2\rightarrow3\rightarrow4.$$

Therefore,

$$a(4)=4.$$

### Example 4 — A Longer Transient Trajectory

For n = 5, the trajectory is

```text
5 → 7 → 9 → 11 → 14 → 17 → 21 → 26
  → 32 → 39 → 47 → 57 → 69 → 83
  → 4 → 1 → 2 → 3 → 4
```

The preperiod length is

$$\mu=14,$$

and the eventual cycle length is

$$\lambda=4.$$

Consequently,

$$a(5)=14+4=18.$$

This example also illustrates that starting values divisible by 5 are included in the initial domain.

### Example 5 — Starting at 6

For n = 6, the trajectory is

$$6\rightarrow8\rightarrow2\rightarrow3\rightarrow4\rightarrow1\rightarrow2.$$

The preperiod and eventual cycle lengths are

$$\mu=2,\qquad\lambda=4.$$

Therefore,

$$a(6)=6.$$

### 5.1. Summary of Examples

| Starting value n | First cycle entry | Preperiod μ | Period λ | a(n) |
|---|---|---|---|---|
| 1 | 1 | 0 | 4 | 4 |
| 2 | 2 | 0 | 4 | 4 |
| 3 | 3 | 0 | 4 | 4 |
| 4 | 4 | 0 | 4 | 4 |
| 5 | 4 | 14 | 4 | 18 |
| 6 | 2 | 2 | 4 | 6 |
| 8 | 2 | 1 | 4 | 5 |

## 6. First-Repeat Time and First-Descent Time

An important distinction between OEIS A401144 and the associated research publication concerns the stopping criterion.

### 6.1. First-Repeat Time

The OEIS sequence measures the number of reduced iterations until the first repeated value:

$$a(n)=\min\{j\geq1:T^j(n)=T^i(n),\ 0\leq i<j\}.$$

For an eventually periodic trajectory,

$$a(n)=\mu(n)+\lambda(n).$$

### 6.2. First-Descent Time

The first-descent time measures the number of reduced iterations required to reach a value strictly smaller than the initial starting value.

For starting values admitting such a descent, define

$$\sigma(n)=\min\{j\geq1:T^j(n)<n\}.$$

This statistic is distinct from the first-repeat time.

For example, starting at n = 6,

$$6\rightarrow8\rightarrow2.$$

The first descent occurs after two reduced iterations:

$$\sigma(6)=2.$$

However, the first repeated value occurs after six reduced iterations:

$$a(6)=6.$$

### 6.3. Comparison of Computational Statistics

| Statistic | Description |
|---|---|
| First-descent time | Number of reduced iterations until a value below the starting value is reached |
| Preperiod length | Number of reduced iterations before entering the eventual cycle |
| Cycle length | Number of distinct values in the eventual periodic orbit |
| First-repeat time | Sum of the preperiod and eventual cycle lengths |
| Elementary step count | A separate count that may include individual reduction operations |

The associated research distinguishes reduced macro-steps from elementary steps and investigates first-descent behavior.

OEIS A401144 specifically records first-repeat times.

### 6.4. Finite First-Descent Certification

If every starting value n in a finite interval

$$5\leq n\leq N$$

eventually reaches a positive integer smaller than n, then strong induction, together with the directly verified four-cycle, establishes that every starting value in

$$1\leq n\leq N$$

eventually enters that cycle.

This implication explains how finite first-descent verification can establish finite-range convergence without requiring first-repeat time to be the primary computational statistic.

It does not establish convergence for starting values beyond N.

## 7. Repository Contents

| File | Description |
|---|---|
| [README.md](README.md) | Mathematical definition, research documentation, examples, and references |
| [b401144.txt](b401144.txt) | Sequence data for n = 1 through 10000 |
| [a401144.py](a401144.py) | Python implementation of the reduced transformation and first-repeat sequence |

## 8. Python Implementation

The following reference implementation is based on the Python algorithm published in OEIS A401144.

```python
def T(k):
    y = 6*k//5 + 1

    while y % 5 == 0:
        y //= 5

    return y


def a(n):
    k, seen = n, set()

    while k not in seen:
        seen.add(k)
        k = T(k)

    return len(seen)
```

The implementation uses exact Python integer arithmetic.

At each iteration, all factors of 5 are removed from the intermediate value.

The set `seen` records all distinct values encountered before the first repetition.

The number of distinct values encountered is equal to the first-repeat time.

This implementation assumes eventual repetition. It does not decide divergence or establish universal convergence.

### 8.1. Reproducing the B-file

The accompanying Python script includes positive-input validation in the transformation and a command-line interface.

To reproduce the first 10,000 sequence terms, run:

```bash
python a401144.py --terms 10000 > b401144.txt
```

To generate the first 100 terms, run:

```bash
python a401144.py --terms 100
```

The output follows the standard OEIS two-column format:

```text
n a(n)
```

No external Python libraries are required.

## 9. Computational Data and Reproducibility

The accompanying B-file contains 10,000 indexed sequence terms covering

$$1\leq n\leq10000.$$

Unlike sequences indexed by admissible residue classes, the index n is itself the starting value.

All 10,000 entries have been independently recomputed using the accompanying Python implementation and compared against the supplied B-file, with exact agreement.

| Verification parameter | Result |
|---|---|
| Number of indexed terms | 10,000 |
| First index | 1 |
| Last index | 10,000 |
| Largest starting value | 10,000 |
| First sequence value | 4 |
| Last sequence value | 94 |
| Number of discrepancies | 0 |
| Verification result | Exact agreement |

The first entries are

```text
1 4
2 4
3 4
4 4
5 18
6 6
7 17
8 5
9 16
10 7
```

The final entry is

```text
10000 94
```

**Official OEIS data:** [b401144.txt](https://oeis.org/A401144/b401144.txt)

**Repository data:** [b401144.txt](b401144.txt)

**Reproducible implementation:** [a401144.py](a401144.py)

## 10. Independent Finite-Sample Computational Statistics

In addition to reproducing the B-file, all 10,000 trajectories were independently classified according to their eventual cycles.

Every starting value entered the directly verified four-cycle

$$1\rightarrow2\rightarrow3\rightarrow4\rightarrow1.$$

No additional cycle was observed within this dataset.

### 10.1. First-Repeat Statistics

| Statistical parameter | Result |
|---|---|
| Number of starting values | 10,000 |
| Minimum first-repeat time | 4 |
| Maximum first-repeat time | 174 |
| Starting value attaining the maximum | 9185 |
| Mean first-repeat time | 54.2909 |
| Observed positive attractors | 1 |
| Eventual cycle length | 4 |
| Starting values entering the four-cycle | 10,000 |
| Observed convergence proportion | 100% |

The maximum first-repeat time within the repository dataset is

$$\max_{1\leq n\leq10000}a(n)=174,$$

attained at

$$n=9185.$$

Thus,

$$a(9185)=174.$$

### 10.2. Preperiod Statistics

Since all trajectories in the repository dataset enter the same four-cycle,

$$\mu(n)=a(n)-4.$$

Consequently, the maximum observed preperiod is

$$\mu_{\max}=174-4=170.$$

The mean preperiod is

$$\overline{\mu}=54.2909-4=50.2909.$$

| Preperiod parameter | Result |
|---|---|
| Minimum preperiod | 0 |
| Maximum preperiod | 170 |
| Starting value attaining the maximum | 9185 |
| Mean preperiod | 50.2909 |

These statistics are restricted to the first 10,000 positive starting values.

They are not asserted to be global maxima, asymptotic averages, or statistics for the complete research-scale computational range.

## 11. Research Background and Publication History

The mathematical framework underlying OEIS A401144 is documented in the following research publication.

### Primary Research — Official OEIS Reference

**The Reduced (floor(6k/5)+1)/5 Collatz-Type Domain with One Observed Attractor up to 10^11: Complete 5-Adic Reduction, Residue Algebra, Critical Multiplicative Statistics, Cycle Constraints, and Exhaustive First-Descent Verification**

- Author: Farhad Banazadeh
- Publication year: 2026
- Repository: Zenodo
- Zenodo record ID: 22856438
- Computational verification bound: 10^11
- DOI: [10.5281/zenodo.22856438](https://doi.org/10.5281/zenodo.22856438)
- Publication record: [Zenodo 22856438](https://zenodo.org/records/22856438)

This publication constitutes the primary research reference recorded in the LINKS section of OEIS A401144.

The associated research framework includes:

- Floor-based generalized Collatz-type transformations.
- Complete 5-adic reduction.
- Residue-dependent algebraic representations.
- Critical multiplicative statistics.
- Algebraic cycle constraints.
- Analysis of the observed four-cycle.
- Reduced macro-steps and elementary steps.
- Exhaustive first-descent verification up to 10^11.
- Finite-range convergence certification.

### 11.1. Research and Documentation

| Research component | Reference |
|---|---|
| Primary mathematical and computational research | [Zenodo 22856438](https://zenodo.org/records/22856438) |
| Permanent research DOI | [10.5281/zenodo.22856438](https://doi.org/10.5281/zenodo.22856438) |
| OEIS sequence submission | [A401144](https://oeis.org/A401144) |
| OEIS submission date | October 16, 2026 |
| OEIS editorial history | [A401144 — Revision History](https://oeis.org/history?seq=A401144) |
| Official OEIS sequence data | [OEIS B-file](https://oeis.org/A401144/b401144.txt) |
| Repository computational dataset | [10,000-term B-file](b401144.txt) |
| Reproducible Python implementation | [a401144.py](a401144.py) |

## 12. Computational Results and Open Problems

The associated research reports exhaustive finite first-descent verification up to

$$10^{11}=100,000,000,000.$$

According to the research description recorded in OEIS A401144, every positive starting integer in this finite range eventually enters the observed four-cycle.

Let

$$C=\{1,2,3,4\}.$$

A natural universal convergence conjecture is that every positive integer eventually enters C.

Formally,

$$\forall k\in\mathbb{Z}_{>0},\quad\exists j\geq0:\ T^j(k)\in C.$$

If this conjecture holds, every positive starting value has a finite first-repeat time, and

$$a(n)=\mu(n)+4$$

for every positive integer n.

Furthermore, the observed four-cycle would constitute the unique positive periodic orbit.

The following questions remain open globally:

- Whether every positive integer eventually enters the observed four-cycle.
- Whether additional positive cycles exist.
- Whether divergent trajectories exist.
- Whether universal first-descent behavior can be established analytically for starting values greater than 4.
- Whether the algebraic cycle constraints exclude every additional positive cycle.
- Whether critical multiplicative statistics can be developed into a rigorous universal convergence argument.
- Whether the asymptotic distribution of first-repeat times admits a precise theoretical characterization.

Finite computational verification does not constitute a mathematical proof of universal convergence.

## 13. Mathematica Implementation

The following Mathematica implementation was contributed to OEIS A401144 by Paolo Xausa on October 21, 2026.

```mathematica
A401144[n_] :=
 Length[
   NestWhileList[
     #/5^IntegerExponent[#, 5] &[
       Quotient[6*#, 5] + 1
     ] &,
     n,
     UnsameQ,
     All
   ]
 ] - 1;

Array[A401144, 100]
```

This implementation computes the same first-repeat statistic using Mathematica's integer valuation and trajectory iteration functions.

## 14. Related OEIS Sequences

The following sequences are cross-referenced in the official OEIS entry:

- [A399120](https://oeis.org/A399120) — First-repeat times under the reduced ternary 4k − {1,2} Collatz-type map.
- [A399761](https://oeis.org/A399761) — First-repeat times under the reduced ternary 4k + {1,2} Collatz-type map.
- [A400174](https://oeis.org/A400174) — First-repeat times under the reduced (5k ± 1)/4 Collatz-type map.
- [A401143](https://oeis.org/A401143) — First-repeat times under the reduced 5k + {1,3} Collatz-type map.

### 14.1. Additional Related Collatz-Type Investigations

- [A400182](https://oeis.org/A400182) — First-repeat times under the reduced 6k ± {1,2}/5 Collatz-type map.
- [A397904](https://oeis.org/A397904) — First-repeat times under the fully reduced (7k ± 1)/6 Collatz-type map.
- [A185023](https://oeis.org/A185023) — First-arrival times at 1 under the ternary (4k ± 1)/3 transformation, originally submitted by Michel Lagneau, with subsequent independent research and computational contributions by Farhad Banazadeh.

### 14.2. Comparison with OEIS A400182

Both A400182 and A401144 employ complete power-of-5 reduction, but their transformations and initial domains differ.

| Property | A400182 | A401144 |
|---|---|---|
| Transformation family | Residue-dependent 6k ± {1,2} | Floor-based 6k/5 + 1 |
| Initial starting values | Positive integers not divisible by 5 | All positive integers |
| Reduction | Complete 5-adic | Complete 5-adic |
| Observed positive attractors | 3 | 1 |
| Observed cycle periods | 1, 1, 9 | 4 |
| Research verification bound | 10^11 | 10^11 |
| OEIS stopping criterion | First repetition | First repetition |

These investigations illustrate how distinct residue-dependent and floor-based transformations can produce substantially different observed cycle structures despite sharing the same reduction base.

## 15. References

1. Farhad Banazadeh, [OEIS A401144](https://oeis.org/A401144), The On-Line Encyclopedia of Integer Sequences, October 16, 2026.

2. Farhad Banazadeh, *The Reduced (floor(6k/5)+1)/5 Collatz-Type Domain with One Observed Attractor up to 10^11: Complete 5-Adic Reduction, Residue Algebra, Critical Multiplicative Statistics, Cycle Constraints, and Exhaustive First-Descent Verification*, Zenodo, 2026. DOI: [10.5281/zenodo.22856438](https://doi.org/10.5281/zenodo.22856438).

3. [Official OEIS B-file for A401144](https://oeis.org/A401144/b401144.txt).

4. [OEIS A401144 — Historical Revision Record](https://oeis.org/history?seq=A401144).

5. Paolo Xausa, Mathematica implementation contributed to OEIS A401144, October 21, 2026.

6. [OEIS A400182](https://oeis.org/A400182), related generalized Collatz-type transformation with complete 5-adic reduction.

## 16. Citation

### OEIS Sequence

Banazadeh, F. (2026). OEIS A401144 — First-Repeat Times in the Reduced (⌊6k/5⌋ + 1)/5 Collatz-Type Map. The On-Line Encyclopedia of Integer Sequences.

https://oeis.org/A401144

### Associated Research Publication

Banazadeh, F. (2026). *The Reduced (floor(6k/5)+1)/5 Collatz-Type Domain with One Observed Attractor up to 10^11: Complete 5-Adic Reduction, Residue Algebra, Critical Multiplicative Statistics, Cycle Constraints, and Exhaustive First-Descent Verification*. Zenodo.

https://doi.org/10.5281/zenodo.22856438

## 17. Researcher Information

**Farhad Banazadeh**

Independent Mathematics Researcher

- ORCID: [0009-0004-7023-0298](https://orcid.org/0009-0004-7023-0298)
- GitHub: [FarhadBanazadeh](https://github.com/FarhadBanazadeh)
- OEIS contributor profile: [Farhad Banazadeh](https://oeis.org/wiki/User:Farhad_Banazadeh)

---

## Research Integrity Statement

The mathematical definition, directly verified four-cycle, sequence data, and computational implementation are documented in accordance with OEIS A401144.

The accompanying 10,000-term repository dataset has been independently recomputed and checked with exact agreement.

The first-repeat statistics, preperiod statistics, and eventual cycle classifications presented in this README were independently calculated for the repository dataset or derived directly from those calculations.

The reported research-scale first-descent verification up to 10^11 is distinguished from the independent local verification of the accompanying sequence dataset.

First-descent time, first-repeat time, reduced macro-step count, and elementary step count are treated as distinct computational statistics.

Finite computational evidence does not, by itself, establish universal convergence or globally exclude additional positive cycles.

---

**Research and sequence author:** Farhad Banazadeh

**Year:** 2026

**OEIS status:** Approved

**Observed positive attractors:** 1

**Observed cycle period:** 4

**Reduction method:** Complete 5-adic reduction

**Computational verification bound reported in the research:** 10^11

**Independently reproduced repository sequence terms:** 10,000

**Primary research DOI:** [10.5281/zenodo.22856438](https://doi.org/10.5281/zenodo.22856438)
