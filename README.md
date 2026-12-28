# Approximate tensor rank of four-party states with matching cut spectra

[Preliminary report, version 0.1.0](report/report.pdf) · [LaTeX source](report/report.tex) · [Markdown proof](proofs/PROOF.md) · [Crosswalk](proofs/CROSSWALK.md) · [Prior work](PRIORART.md)

A four-party pure state has seven bipartitions, each with a list of squared Schmidt coefficients. This report gives pairs of states that agree on all seven lists, with multiplicities, while the numbers of product terms needed to approximate them grow at different rates.

## Result

**Cost and error.** For a unit vector $T\in(\mathbb C^D)^{\otimes4}$, let $R(T)$ be the least $r$ such that a sum $X$ of $r$ product tensors satisfies $\lVert T-X\rVert_2\le1/10$ in the Euclidean norm. The product terms are arbitrary complex ones. Their coefficients, the norms of their factors, cancellation between them and the support of $X$ are unrestricted. $X$ need not be normalized.

**Theorem.** For every odd integer $d\ge3$, with $D=250d$, there are explicit unit vectors $E_d,H_d\in(\mathbb C^D)^{\otimes4}$ such that

- the squared Schmidt spectra of $E_d$ and $H_d$ are equal on each of the seven bipartitions, and every one-party reduced matrix of both equals $I/D$,
- $R(E_d)=\lceil247.5\,d\rceil$,
- $247d+\lceil(2d^2+d)/6\rceil\le R(H_d)\le247d+\lceil d^2/2\rceil$.

The same bounds hold if $X$ may be a limit of sums of $r$ product tensors (border rank). In terms of $D$ the costs grow with exponents 1 and 2.

**Open.** At $d=3$ the costs are $R(E_3)=743$ and $R(H_3)\in\{745,746\}$. Which of the two values is correct is not known.

The report also gives a [second pair](proofs/PROOF.md#thm-scales) that does not depend on the error. For every fixed error $e$ in $(0,1)$ its exponents are $\max(1,2-3e^2/2)$ and $2-e^2$. This is an asymptotic statement. At error $1/10$ the exponents are 1.985 and 1.99, and the bounds at small sizes barely separate the costs.

## Limits

- The separation is one of growth. At $d=3$ the costs differ by two or three terms. The certified ratio first reaches 2 at $D=186250$.
- The pair $E_d,H_d$ is built for error $1/10$. Its exponents differ only for errors from $\sqrt{2/250}$ up to, but not including, $\sqrt{3/250}$.
- The count of product terms is not a circuit size or a preparation time.
- A [simpler example](proofs/PROOF.md#prop-simple) with unequal local dimensions already shows that matching spectra allow different growth of costs, with the same lower-bound idea. The theorem adds the equal growing dimensions, the maximally mixed one-party matrices and the exponents 1 and 2.

## Reproduction

Run the [finite checks](checks/README.md) with Python 3.10 or newer. They use the standard library only and take a few seconds.

~~~sh
python3 -I -B checks/run_all.py
~~~

The checks cover finite instances in exact arithmetic. They do not prove the theorems.

Rebuild the PDF from a TeX Live installation.

~~~sh
cd report
latexmk -pdf -no-shell-escape -interaction=nonstopmode -halt-on-error report.tex
~~~

## Status

Two independent AI referees checked the research result on which the report is based and found that it holds. The text of the report has not been independently reviewed. The [crosswalk](proofs/CROSSWALK.md) shows which statements each referee confirmed and which items only the drafter has checked. No human referee has reviewed the proofs, and there is no machine-checked proof. Novelty is unknown.

The research, the proofs, the checks and the text were produced with AI systems working under the author's direction. The author takes responsibility for the content.

## Citation and licenses

See [CITATION.cff](CITATION.cff), [Zenodo metadata](.zenodo.json) and [licensing](LICENSING.md). The text uses CC BY 4.0. The checks use Apache-2.0.
