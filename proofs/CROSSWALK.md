# Crosswalk from the report to the reviewed proofs

This file maps every numbered display, statement and proof step of the [report](../report/report.pdf) to the text that the two referees reviewed. Links point to the [Markdown edition](PROOF.md), which has the same numbers. Page numbers refer to the PDF.

## Sources

The reviewed texts are research notes and are not needed to read the proofs. The digests identify the exact versions. Numbers after a key are line numbers.

| Key | Text | SHA-256 |
|---|---|---|
| P | Research note, construction of $E_d,H_d$ and their costs | `b7d081973e723630d99c89c9074c7df94c872e0864f26c71bf9ac886a9f78324` |
| S | Research note, error-independent pair | `0dc7e570f988714657941bee46e93fd626e146c8a419412155fd6fd4c67dbd0c` |
| Q | Research note, simpler example and comparison | `60a298e429b6f80c517c9d707d8d01813931de92bce5a6803c68a79a8400dfb8` |
| A | First referee report | `db5db2985e03ee6852f8e8d8fc1df3be371a9c142e8cd9a0b2fdc24e4a498c95` |
| B | Second referee report | `c96cda1f5470d1ec8ead1f9054d1414c5f0062cf5179d2c36fdd994dbb8a8c56` |

## Meaning of the status column

- **A, B**: both referees confirm the statement, and the step follows the note or a referee's own derivation of it.
- **B**: the second referee confirms it. The first gives no explicit verdict on it.
- **drafter-only, not independently reviewed**: checked by the drafter of this report only.

The referees read the notes, not this report. Its wording is new throughout and has had no independent review.

## Statements

| Item | Page | Proof steps | Source | A | B | Status |
|---|---:|---|---|---|---|---|
| [Definition 1.1](PROOF.md#def-cost), unnumbered display | 1 | | P 20–24, 77 | 7 | 60–61, 73–79 | A, B |
| [Theorem 1.2](PROOF.md#thm-main)(a) | 1 | 4–9 | P 10–12, 60–73 | 5 | 27–40 | A, B |
| Theorem 1.2(b) | 1 | 10, 11 | P 15, 77–82 | 7 | 58–68 | A, B |
| Theorem 1.2(c), upper bound | 2 | 12 | P 16, 112–113 | 7 | 90–91 | A, B |
| Theorem 1.2(c), lower bound | 2 | 13–15 | P 16, 84–112 | 7 | 70–88 | A, B |
| Theorem 1.2, limit version of (b) and (c) | 1, 2 | 3, 10, 15 | P 23–24 | 7 | 60–61, 85 | A, B |
| [Lemma 2.1](PROOF.md#lem-trunc) | 2 | 1 | P 77–81 | 7 | 59, 74–75 | A, B |
| [Lemma 2.2](PROOF.md#lem-meas) | 3 | 2, 3 | P 93–105 | 7 | 70–79, 85 | A, B |
| [Proposition 4.1](PROOF.md#prop-blocks) | 4 | 4–7 | P 31–37, 60–66 | 5 | 27–32 | A, B |
| [Proposition 4.2](PROOF.md#prop-spectra) | 4 | 8, 9 | P 68–73 | 5 | 32–39 | A, B |
| [Remark 5.1](PROOF.md#rem-short) | 6 | 16 | P 115–118 | 9 (method) | 86–88 | A, B |
| [Proposition 5.2](PROOF.md#prop-lu) | 6 | 17 | P 124–133 | none | 110–111 | B |
| [Example 6.1](PROOF.md#ex-three) | 6 | 18 | P 20–21 | 7 | 67–68, 81–85, 91, 102–104 | A, B, with the exceptions listed below |
| [Table 1](PROOF.md#tab-values) | 7 | | Theorem 1.2 | $d=3$ | $d=3$ | rows $d\ge5$ and ratios: drafter-only, not independently reviewed (arithmetic, reproduced by the checks) |
| [Proposition 6.2](PROOF.md#prop-window) | 7 | 19, 20 | P 145–154 | none | 106–108 | B |
| [Remark 6.3](PROOF.md#rem-unit) | 7 | 21 | P 155–159 | none | 108–109 | B, with the exceptions listed below |
| [Theorem 7.1](PROOF.md#thm-scales), spectra | 8 | 22 | S 18–57 | 9 | 118–119, 124–126 | A, B |
| Theorem 7.1, exponents | 8 | 23–25 | S 98–103, 107–118 | 9 | 120–124, 129–132 | A, B |
| [Proposition 7.2](PROOF.md#prop-finite) | 9 | 26 | S 61–96 | none | 118–122, 126 | B |
| [Proposition 8.1](PROOF.md#prop-simple) | 10 | 27, 28 | Q 73–100 | 11 | 136–146 | A, B |

## Numbered displays

| Display | Page | Step | Source | A | B | Status |
|---|---:|---|---|---|---|---|
| [(1)](PROOF.md#eq-exponents) growth exponents | 2 | | P 20 | 7 | 152–153 | A, B |
| [(2)](PROOF.md#eq-inD) bounds in terms of $D$ | 2 | | Theorem 1.2(c), $d=D/250$ | none | none | drafter-only, not independently reviewed (substitution) |
| [(3)](PROOF.md#eq-tau) truncation tail | 2 | | P 97–102 | 7 | 75 | A, B (notation) |
| [(4)](PROOF.md#eq-meas) measurement inequality | 3 | 2, 3 | P 99–105 | 7 | 73–79 | A, B |
| [(5)](PROOF.md#eq-words) word lists | 3 | | P 28–37 | 5 | 27–32 | A, B |
| [(6)](PROOF.md#eq-flag) flagged block | 3 | | P 44–47 | 5 | 32–33 | A, B |
| [(7)](PROOF.md#eq-E), [(8)](PROOF.md#eq-H) the two states | 3 | | P 44–56 | 5 | 34–37, 53–54 | A, B |
| [(9)](PROOF.md#eq-blockranks) block ranks | 4 | 4–7 | P 31–37 | 5 | 29–32 | A, B |
| [(10)](PROOF.md#eq-minors) minors | 4 | 4 | P 62–66 | 5 | 29–30 | A, B. The minors of $M$ are in A. For $C_{12}$, A states one repeated pair and five invertible pairs. |
| [(11)](PROOF.md#eq-spectrum) common balanced spectrum | 4 | 8, 9 | P 69–71 | 5 | 34–37 | A, B |
| [(12)](PROOF.md#eq-Eerror) error for $E_d$ | 5 | 11 | P 81–82 | 7 | 63–68 | A, B |
| [(13)](PROOF.md#eq-Herror) error for $H_d$ | 5 | 12 | P 112–113 | 7 | 90–91 | A, B |
| [(14)](PROOF.md#eq-kappa) multipliers | 5 | 13 | P 84–93 | 7 | 70–72 | A, B |
| [(15)](PROOF.md#eq-lists), [(16)](PROOF.md#eq-alphabeta) measured lists | 5 | 14 | P 107–110 | 7 | 79–82 | A, B |
| [(17)](PROOF.md#eq-key), [(18)](PROOF.md#eq-count) count of terms | 6 | 15 | P 110–112 | 7 | 82–85 | A, B |
| [(19)](PROOF.md#eq-short) projection bound | 6 | 16 | P 115–118 | 9 (method) | 86–88 | A, B |
| [(20)](PROOF.md#eq-lu) distance bound | 6 | 17 | P 124–133 | none | 110–111 | B |
| [(21)](PROOF.md#eq-three) the case $d=3$ | 6 | 18 | P 20–21 | 7 | 84, 91, 102–104 | A, B |
| [(22)](PROOF.md#eq-window) other errors | 7 | 19, 20 | P 147–151 | none | 106–107 | B |
| [(23)](PROOF.md#eq-unit) unit approximants | 7 | 21 | P 155–158 | none | 108–109 | B |
| [(24)](PROOF.md#eq-family) error-independent pair | 8 | | S 18–37 | 9 | 118–126 | A, B |
| [(25)](PROOF.md#eq-scaleexp) exponents | 8 | 23–25 | S 6–14 | 9 | 121–124 | A, B |
| [(26)](PROOF.md#eq-scalespec) balanced spectrum | 8 | 22 | S 45–57 | 9 | 124–126 | A, B |
| [(27)](PROOF.md#eq-scE) sandwich for $E'_m$ | 8 | 23 | S 98–102 | 9 | 121–123 | A, B for the argument. The explicit constants are drafter-only, not independently reviewed (geometric sum). |
| [(28)](PROOF.md#eq-sclow), [(29)](PROOF.md#eq-scfinal) lower bound for $H'_m$ | 9 | 25 | S 107–118 | 9 | 121–123 (other route) | A, B |
| [(30)](PROOF.md#eq-N), [(31)](PROOF.md#eq-finite) finite bounds | 9 | 26 | S 61–96 | none | 118–122 | B |

The display in the abstract repeats Theorem 1.2(c).

## Items that only the drafter has checked

Each entry is **drafter-only, not independently reviewed**.

- Display (2), which substitutes $d=D/250$ in Theorem 1.2(c).
- Table 1 for $d\ge5$ and its ratios, and the statements after it that the ratio stays below $2$ for odd $d\le495$ and is certified to be at least $2$ from $d=745$ on. The programs reproduce the numbers.
- Example 6.1, the two fractions at $745$ terms, $17/1750$ from the reviewed lists and $23/2250$ for the basis truncation. The programs reproduce them.
- Remark 6.3, the sentence on limits and the sentence that the integers at $d=3$ do not change. The programs reproduce the integers.
- The explicit constants in (27).
- Section 8.2, two remarks. A state and its complex conjugate have equal cost. For the pair built from a triangle of entangled pairs, the exponents of exact rank differ if and only if $\omega>2$.
- The descriptions of cited papers in Section 8.2 and in the [prior-work file](../PRIORART.md), except for the blocks from Gaeta, Klimov and Lawrence and the sources that the referee reports name.

## Referee corrections and scope notes

- Scope of Theorem 7.1 (B 129–132). At error $1/10$ the exponents differ by $0.005$, and the finite values are close. Section 7 says so in its first paragraph and after Proposition 7.2.
- Scope of the comparison (B 148–155, A 11). The simpler example has the same lower-bound mechanism. Section 8.1 states this and lists the properties that are added.
- The hypothesis that $d$ is odd (A 5, B 39–40). The failure at $d=2$ on the cut $14|23$ is in Section 9 and among the controls.
- No conclusion about the exact value at $d=3$ (A 7, B 102–104). See (21).
- The blocks (A 21). The exchange of positions stated in A does not give $M$ and is corrected here. The order of sites that turns Eq. (8) of Gaeta, Klimov and Lawrence into $M$ is $2,3,1,4$, as in Section 3 and in Q 32–40.

## Parts of the notes that are not used

The report omits the exclusion of equivalence under invertible local maps, the optimality of the measurement within a class of measurements, the study of four-qubit graph states and the variant with flat spectra. No statement here depends on them.
