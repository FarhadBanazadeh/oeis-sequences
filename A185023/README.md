# OEIS A185023 — Ternary (4k ± 1)/3 Collatz-Type Map

## Authors and Research Contributions

**Original OEIS sequence author:** Michel Lagneau (2012)

**Independent investigation and computational extension:** Farhad Banazadeh (2026)

- Original OEIS submission date: February 4, 2012
- Research contribution date: September 15, 2026
- OEIS status: Approved
- OEIS sequence: [A185023](https://oeis.org/A185023)
- Historical OEIS submission: [A397114 — Revision History](https://oeis.org/history?seq=A397114)
- Foundational research DOI: [10.5281/zenodo.22195652](https://doi.org/10.5281/zenodo.22195652)
- Extended computational research DOI: [10.5281/zenodo.22685074](https://doi.org/10.5281/zenodo.22685074)
- Extended theoretical research DOI: [10.5281/zenodo.22964212](https://doi.org/10.5281/zenodo.22964212)

## 1. Sequence Definition

OEIS A185023 gives the number of iterations required to reach 1 under the residue-dependent ternary Collatz-type map.

For positive integers k, define:

$$T(k)=\begin{cases}
\dfrac{k}{3},&k\equiv0\pmod3,\\
\dfrac{4k-1}{3},&k\equiv1\pmod3,\\
\dfrac{4k+1}{3},&k\equiv2\pmod3.
\end{cases}$$

Equivalently:

- If k ≡ 0 (mod 3): T(k) = k/3.
- If k ≡ 1 (mod 3): T(k) = (4k − 1)/3.
- If k ≡ 2 (mod 3): T(k) = (4k + 1)/3.

The initial value is k = n.

The sequence is defined by

$$a(n)=\min\{j\geq0:T^j(n)=1\},$$

if such j exists, and a(n) = −1 otherwise.

In particular,

$$a(1)=0.$$

For a starting value that never reaches 1, the conventional value is −1.

The transformation has the fixed point

$$T(1)=1.$$

Unlike first-repeat sequences, A185023 measures the first arrival at 1 rather than the first occurrence of any repeated trajectory value.

**OEIS offset:** 1,2

**OEIS keyword:** nonn

## 2. Independent Research and Historical Background

This map was independently investigated by Farhad Banazadeh in 2026 without prior knowledge of the existing OEIS entry A185023, originally submitted by Michel Lagneau on February 4, 2012.

Banazadeh independently studied the dynamics of the ternary (4k ± 1)/3 map, conducted extensive computational verification, and prepared research publications presenting the mathematical and computational results.

A related sequence was submitted to OEIS under A397114 in September 2026. The revision history documents the submission, including its mathematical definition, sequence data, computational results, formulas, examples, and source code.

Following recognition of the earlier A185023 entry, the separate submission was recycled, and Banazadeh's relevant contributions were incorporated into A185023.

This history documents an independent investigation and subsequent computational extension of an already existing OEIS sequence. It does not imply priority over the original 2012 entry.

The original OEIS authorship remains attributed to Michel Lagneau, while the additional mathematical formulas, computational verification, research reference, and C implementation are attributed to Farhad Banazadeh.

## 3. Computational Verification up to 10^11

Farhad Banazadeh reported an exhaustive computational verification of the ternary (4k ± 1)/3 Collatz-type map for positive starting values up to

$$10^{11}=100,000,000,000.$$

The research employed 128-bit arithmetic to support the large-scale computation.

The verification reported convergence to 1 throughout the tested finite range.

The computational investigation developed from an initial verification up to 10^9 to an extended verification up to 10^11, increasing the tested upper bound by a factor of 100.

The following conjecture is recorded in OEIS A185023 under Banazadeh's contribution dated September 15, 2026:

**Conjecture:** Every positive integer eventually reaches 1 under iteration of the ternary transformation T.

The conjecture has been computationally verified over the finite range

$$1\leq n\leq10^{11}.$$

This computational evidence does not constitute a mathematical proof that every positive integer eventually reaches 1.

Universal convergence remains a conjecture.

## 4. Contributions to OEIS A185023

Banazadeh's documented contributions include:

- Independent mathematical investigation of the ternary (4k ± 1)/3 map.
- Exhaustive computational verification up to 10^11.
- Use of 128-bit arithmetic in the extended computational research.
- Additional recurrence formulas for the sequence.
- A C implementation for computing sequence terms.
- Publication of the computational research on Zenodo.
- Contribution of computational findings and references to the existing OEIS record.
- Explicit formulation of the universal convergence conjecture together with its finite computational verification bound.

These contributions are recorded in the relevant sections of OEIS A185023.

### 4.1. Recurrence Formulas

The following formulas were contributed by Farhad Banazadeh on September 15, 2026.

The initial condition is

$$a(1)=0.$$

For n ≥ 1,

$$a(3n)=\begin{cases}
a(n)+1,&a(n)\geq0,\\
-1,&\text{otherwise}.
\end{cases}$$

For n ≥ 1,

$$a(3n+1)=\begin{cases}
a(4n+1)+1,&a(4n+1)\geq0,\\
-1,&\text{otherwise}.
\end{cases}$$

For n ≥ 0,

$$a(3n+2)=\begin{cases}
a(4n+3)+1,&a(4n+3)\geq0,\\
-1,&\text{otherwise}.
\end{cases}$$

These identities follow directly from the three residue classes of the transformation:

$$T(3n)=n,$$

$$T(3n+1)=4n+1,$$

$$T(3n+2)=4n+3.$$

The formulas express the first-arrival time at 1 in terms of the corresponding transformed starting value.

The conditional formulation preserves the value −1 for trajectories that never reach 1.

### 4.2. C Implementation Published in OEIS

The following C implementation was contributed by Farhad Banazadeh and recorded in OEIS A185023 on September 15, 2026.

```c
#include <stdio.h>

int main() {
    long long n, k, s;

    for (n = 1; n <= 100; n++) {
        k = n;
        s = 0;

        while (k != 1) {
            if (k % 3 == 0)
                k = k / 3;
            else if (k % 3 == 1)
                k = (4*k - 1) / 3;
            else
                k = (4*k + 1) / 3;

            s++;
        }

        printf("%lld, ", s);
    }

    return 0;
}
```

This program generates the first 100 sequence terms using the original residue-dependent transformation.

The program assumes that each tested trajectory eventually reaches 1.

This illustrative OEIS implementation uses `long long` arithmetic and should be distinguished from the specialized 128-bit implementation employed in the extended computational research. It is not the full large-scale verification program.

## 5. Example Trajectory

Starting with n = 8:

$$8\rightarrow11\rightarrow15\rightarrow5\rightarrow7\rightarrow9\rightarrow3\rightarrow1.$$

The trajectory reaches 1 after seven iterations.

Therefore,

$$a(8)=7.$$

### 5.1. Additional Examples

| n | Trajectory until reaching 1 | a(n) |
|---|---|---|
| 1 | 1 | 0 |
| 2 | 2 → 3 → 1 | 2 |
| 3 | 3 → 1 | 1 |
| 4 | 4 → 5 → 7 → 9 → 3 → 1 | 5 |
| 5 | 5 → 7 → 9 → 3 → 1 | 4 |
| 6 | 6 → 2 → 3 → 1 | 3 |
| 7 | 7 → 9 → 3 → 1 | 3 |
| 8 | 8 → 11 → 15 → 5 → 7 → 9 → 3 → 1 | 7 |
| 9 | 9 → 3 → 1 | 2 |

### 5.2. Initial Sequence Terms

```text
0, 2, 1, 5, 4, 3, 3, 7, 2, 21,
6, 6, 20, 10, 5, 5, 19, 4, 9, 4,
4, 23, 18, 8, 8, 8, 3, 27, 22, 22,
17, 12, 7, 7, 7, 7, 26, 21, 21, 16
```

These values correspond to the initial terms published in OEIS A185023.

## 6. Sequence Data and Reproducibility

The official OEIS b-file contains 10,000 indexed sequence terms and is credited to Michel Lagneau.

The indexed range is

$$1\leq n\leq10000.$$

**Official sequence data:** [b185023.txt](https://oeis.org/A185023/b185023.txt)

The b-file follows the standard OEIS two-column format:

```text
n a(n)
```

The first entries are:

```text
1 0
2 2
3 1
4 5
5 4
6 3
7 3
8 7
9 2
10 21
```

The Python implementation in this repository provides an additional method for generating and checking sequence terms.

The research publications document the extended computational verification and mathematical investigation.

### 6.1. Repository Contents

| File | Description |
|---|---|
| README.md | Mathematical documentation, research contributions, publication history, and references |
| b185023.txt | Official OEIS sequence data for n = 1 through 10000, credited to Michel Lagneau |
| a185023.py | Python implementation for generating and checking sequence terms |

### 6.2. Python Reference Implementation

```python
def T(k):
    if k % 3 == 0:
        return k // 3
    elif k % 3 == 1:
        return (4*k - 1) // 3
    else:
        return (4*k + 1) // 3


def a(n):
    k = n
    steps = 0
    seen = set()

    while k != 1:
        if k in seen:
            return -1

        seen.add(k)
        k = T(k)
        steps += 1

    return steps
```

This reference implementation uses exact Python integer arithmetic and follows the mathematical definition of the sequence.

It returns the first-arrival time at 1 for convergent trajectories and returns −1 if a repeated value is detected before reaching 1.

A trajectory that grows indefinitely without repeating cannot generally be classified by this algorithm in finite time.

Consequently, the implementation does not decide universal convergence.

### 6.3. Generating Sequence Data

The following Python code generates sequence data in the standard OEIS b-file format:

```python
for n in range(1, 10001):
    print(n, a(n))
```

The generated values can be compared against the official b-file credited to Michel Lagneau.

Reproduction of the first 10,000 sequence terms and the research-scale verification up to 10^11 are distinct computational tasks.

## 7. OEIS Submission History

The OEIS revision history for A397114 preserves the earlier submission and subsequent editorial changes.

| Date | Historical activity |
|---|---|
| February 4, 2012 | Original submission of A185023 by Michel Lagneau |
| February 6, 2012 | Comment by T. D. Noe identifying the map as a variation of the 3x+1 problem |
| August 19, 2026 | Earlier activity and edits under A397114 |
| September 11, 2026 | Submission of the ternary (4k ± 1)/3 sequence definition, data, formulas, examples, and C implementation |
| September 15, 2026 | Recycling of the A397114 submission |
| September 15, 2026 | Banazadeh's computational contributions, recurrence formulas, C implementation, and related research reference recorded in A185023 |
| September 30, 2026 | Alternative Maple implementation contributed by Alois P. Heinz |

**Historical revision record:** [OEIS A397114 — Revision History](https://oeis.org/history?seq=A397114)

**Current OEIS entry:** [OEIS A185023](https://oeis.org/A185023)

**Current sequence revision history:** [OEIS A185023 — Revision History](https://oeis.org/history?seq=A185023)

The historical record provides documentation of the independent investigation while preserving the distinction between original sequence authorship and subsequent research contributions.

## 8. Research Background and Publication History

The independent investigation of the ternary (4k ± 1)/3 Collatz-type map is documented through three related research publications.

### 8.1. Foundational Computational Research

**A Ternary (4k±1)/3 Collatz-Type Map: Computational Verification up to 10^9**

- Author: Farhad Banazadeh
- Publication year: 2026
- Repository: Zenodo
- Zenodo record ID: 22195652
- Computational verification bound: 10^9
- DOI: [10.5281/zenodo.22195652](https://doi.org/10.5281/zenodo.22195652)
- Publication record: [Zenodo 22195652](https://zenodo.org/records/22195652)

This publication documents the foundational independent computational investigation of the ternary transformation and the initial verification up to 10^9.

### 8.2. Extended Computational Research — Primary OEIS Reference

**Extended Computational Verification of the Ternary (4k +/- 1)/3 Collatz-Type Map up to 10^11: A 128-Bit Exhaustive Certification**

- Author: Farhad Banazadeh
- Publication year: 2026
- Repository: Zenodo
- Zenodo record ID: 22685074
- Computational verification bound: 10^11
- Computational arithmetic: 128-bit
- DOI: [10.5281/zenodo.22685074](https://doi.org/10.5281/zenodo.22685074)
- Publication record: [Zenodo 22685074](https://zenodo.org/records/22685074)

This research extends the computational verification bound from 10^9 to 10^11.

It constitutes the primary research publication directly referenced in the LINKS section of OEIS A185023.

The publication documents the extended computational investigation associated with Banazadeh's contribution to the existing OEIS sequence.

### 8.3. Extended Theoretical and Computational Research

**A Ternary (4k±1)/3 Collatz-Type Map: Exact 3-Adic Symbolic Dynamics, Density-One First Descent, Algebraic Cycle Analysis, and Exhaustive Verification up to 10^11**

- Author: Farhad Banazadeh
- Publication year: 2026
- Repository: Zenodo
- Zenodo record ID: 22964212
- Computational verification bound: 10^11
- DOI: [10.5281/zenodo.22964212](https://doi.org/10.5281/zenodo.22964212)
- Publication record: [Zenodo 22964212](https://zenodo.org/records/22964212)

This publication presents an extended mathematical investigation of the ternary transformation, addressing:

- Exact 3-adic symbolic dynamics.
- Density-one first descent.
- Algebraic cycle analysis.
- Exhaustive computational verification up to 10^11.

It complements the foundational and extended computational publications by documenting a broader theoretical framework for the investigation.

### 8.4. Research Development

| Research stage | Computational bound | Publication record |
|---|---|---|
| Foundational computational investigation | Up to 10^9 | [22195652](https://zenodo.org/records/22195652) |
| Extended 128-bit computational investigation | Up to 10^11 | [22685074](https://zenodo.org/records/22685074) |
| Extended theoretical and computational investigation | Up to 10^11 | [22964212](https://zenodo.org/records/22964212) |
| Historical independent OEIS submission | September 2026 | [A397114](https://oeis.org/history?seq=A397114) |
| Contribution to the existing OEIS sequence | September 15, 2026 | [A185023](https://oeis.org/A185023) |

The three research publications document complementary stages of the independent mathematical and computational investigation.

## 9. Computational Results and Open Problems

The reported exhaustive computational verification establishes that all tested positive starting values up to 10^11 reach 1 under iteration of T.

The main unresolved question is whether

$$\forall n\in\mathbb{Z}_{>0},\quad \exists j\geq0:\ T^j(n)=1.$$

The existence of additional positive cycles or nonconvergent trajectories outside the verified finite range has not been excluded globally.

Finite exhaustive computational verification does not establish universal convergence.

The distinction between mathematical theorems, finite computational results, and unresolved conjectures is maintained throughout this repository documentation.

## 10. Related OEIS Sequences

The following sequences are cross-referenced in the official OEIS entry:

- [A006369](https://oeis.org/A006369)
- [A006577](https://oeis.org/A006577) — Number of steps to reach 1 in the classical 3x+1 problem.
- [A006666](https://oeis.org/A006666)

Related ternary Collatz-type investigations by Farhad Banazadeh include:

- [A399120](https://oeis.org/A399120) — First-repeat times under the reduced residue-dependent 4k − {1,2} map.
- [A399761](https://oeis.org/A399761) — First-repeat times under the reduced residue-dependent 4k + {1,2} map.

These related sequences involve distinct transformations and stopping criteria and should not be identified with A185023.

## 11. References

1. Michel Lagneau, [OEIS A185023](https://oeis.org/A185023), The On-Line Encyclopedia of Integer Sequences, original submission, February 4, 2012.

2. Farhad Banazadeh, *A Ternary (4k±1)/3 Collatz-Type Map: Computational Verification up to 10^9*, Zenodo, 2026. DOI: [10.5281/zenodo.22195652](https://doi.org/10.5281/zenodo.22195652).

3. Farhad Banazadeh, *A Ternary (4k±1)/3 Collatz-Type Map: Exact 3-Adic Symbolic Dynamics, Density-One First Descent, Algebraic Cycle Analysis, and Exhaustive Verification up to 10^11*, Zenodo, 2026. DOI: [10.5281/zenodo.22964212](https://doi.org/10.5281/zenodo.22964212).

4. Farhad Banazadeh, *Extended Computational Verification of the Ternary (4k +/- 1)/3 Collatz-Type Map up to 10^11: A 128-Bit Exhaustive Certification*, Zenodo, 2026. DOI: [10.5281/zenodo.22685074](https://doi.org/10.5281/zenodo.22685074). Primary research reference recorded in OEIS A185023.

5. [OEIS A397114 — Historical Revision Record](https://oeis.org/history?seq=A397114), 2026.

6. Michel Lagneau, [Official OEIS B-file for A185023](https://oeis.org/A185023/b185023.txt), sequence data for n = 1 through 10000.

7. [OEIS A185023 — Revision History](https://oeis.org/history?seq=A185023).

## 12. Citation

### Original OEIS Sequence

Lagneau, M. (2012). OEIS A185023 — Number of steps to reach 1 under the ternary residue-dependent Collatz-type map. The On-Line Encyclopedia of Integer Sequences.

https://oeis.org/A185023

### Independent Research and Computational Contribution

Banazadeh, F. (2026). Extended Computational Verification of the Ternary (4k +/- 1)/3 Collatz-Type Map up to 10^11: A 128-Bit Exhaustive Certification. Zenodo.

https://doi.org/10.5281/zenodo.22685074

### Foundational Research

https://doi.org/10.5281/zenodo.22195652

### Extended Theoretical Research

https://doi.org/10.5281/zenodo.22964212

### Historical Independent Submission

https://oeis.org/history?seq=A397114

## 13. Researcher Information

**Farhad Banazadeh**

Independent Mathematics Researcher

- ORCID: [0009-0004-7023-0298](https://orcid.org/0009-0004-7023-0298)
- GitHub: [FarhadBanazadeh](https://github.com/FarhadBanazadeh)
- OEIS contributor profile: [Farhad Banazadeh](https://oeis.org/wiki/User:Farhad_Banazadeh)

---

## Research Integrity Statement

The independent investigation, historical OEIS submission, and computational contributions are documented separately from the original authorship of A185023.

The original sequence and its official b-file are credited to Michel Lagneau.

Farhad Banazadeh's contributions concern independent mathematical investigation, recurrence formulas, computational implementation, extended computational verification, and associated research publications.

The historical submission A397114 documents the independent investigation and subsequent editorial integration of relevant contributions into A185023. It is not presented as a separate currently approved sequence or as a claim of priority over the original 2012 entry.

The finite computational verification does not establish universal convergence.

---

**Original OEIS sequence author:** Michel Lagneau

**Original submission year:** 2012

**Independent research and computational contributor:** Farhad Banazadeh

**Research contribution year:** 2026

**OEIS status:** Approved

**Foundational computational verification bound:** 10^9

**Extended computational verification bound reported in the research:** 10^11

**Primary research DOI:** [10.5281/zenodo.22685074](https://doi.org/10.5281/zenodo.22685074)
