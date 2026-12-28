# Finite checks

Run from the repository root with Python 3.10 or newer.

~~~sh
python3 -I -B checks/run_all.py
~~~

[run_all.py](run_all.py) starts each program in a fresh isolated interpreter and compares its output byte for byte with the file of the same name in [expected](expected). Any difference, diagnostic or nonzero exit status fails the run. The programs use the standard library, exact integer and rational arithmetic and one thread. They write no files and use no network. Floating point appears only when ratios are printed in the table.

## [check_main_pair.py](check_main_pair.py)

- The six coordinate minors of $M$ and $C_{12}$ in [(10)](../proofs/PROOF.md#eq-minors).
- For $d=3,5,9$, the sparse tensors $E_d$ and $H_d$, their norms and numbers of entries, and all seven spectra [(11)](../proofs/PROOF.md#eq-spectrum). Two methods must agree. One infers constant rectangular blocks from the support. The other verifies an annihilating polynomial of the Gram matrix and finds multiplicities from traces.
- The multipliers [(14)](../proofs/PROOF.md#eq-kappa) at all 250 flags, and the three measured lists [(15)](../proofs/PROOF.md#eq-lists) by both methods.
- The formulas of [Theorem 1.2](../proofs/PROOF.md#thm-main) and [Proposition 6.2](../proofs/PROOF.md#prop-window) against direct truncation of the lists at ten values of $t$, including the value for unit approximants.
- The squared quantity in [Proposition 5.2](../proofs/PROOF.md#prop-lu), the fractions in [Example 6.1](../proofs/PROOF.md#ex-three) and [Table 1](../proofs/PROOF.md#tab-values).

Corrupted inputs must be rejected. With $d=2$ the spectra differ on $14|23$ only. With $C_{12}$ on all three special flags they differ on every balanced cut. A multiplier $1/2$ in place of $d/(2d+1)$ breaks the sum over outcomes. The measured lists do not support 746 as a lower bound at $d=3$.

## [check_error_family.py](check_error_family.py)

For $m=1,2,3,4$ this checks the seven spectra of $E'_m$ and $H'_m$, the three measured lists and the bounds of [Proposition 7.2](../proofs/PROOF.md#prop-finite) against direct truncation at 426 values of $f$ in total. It also checks the inequality [(28)](../proofs/PROOF.md#eq-sclow) at the lower bound. The control puts three different orientations inside one flag. The grouped cut ranks are then 243 and not 729, so cuts may not be chosen separately for the digits of one flag. The exponents in [Theorem 7.1](../proofs/PROOF.md#thm-scales) are limits and are not checked.

## [check_simple_example.py](check_simple_example.py)

For $n=2,4,8,20$ and four values of $f$ this checks the seven spectra, the two-term approximation and the lower bound of [Proposition 8.1](../proofs/PROOF.md#prop-simple). The control uses the pair 12 twice and must fail.

## What the checks do not show

They do not search for approximants with few terms, and they do not decide whether $R(H_3)$ is 745 or 746. The statements for all $d$, $m$ and $n$ rest on the [proofs](../proofs/PROOF.md).
