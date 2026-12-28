# Prior work and scope

The search was bounded and used general keywords, in combinations of: tensor rank, border rank, approximate tensor rank, multipartite entanglement, marginal spectra, local unitary invariants, bipartitions, Schmidt rank. It was made on 27 December 2026. None of the sources below states [Theorem 1.2](proofs/PROOF.md#thm-main). Novelty is unknown, and no priority is claimed.

"Text" means that the cited passage was read in the paper. "Record" means that only the abstract or the bibliographic record was read.

## Ingredients

| Source | Read | Statement compared | Overlap |
|---|---|---|---|
| M. Gaeta, A. Klimov, J. Lawrence, *Maximally entangled states of four nonbinary particles*, Phys. Rev. A 91 (2015), 012332, [arXiv:1411.6178v2](https://arxiv.org/abs/1411.6178v2) | Text | Eqs. (6), (8), (9), p. 5, give the states with words $(i,i,i,i)$, $(i,i-k,k,i+k)$ and $(i,i+\gamma k,k,i+k)$. Table I, p. 8, gives their one-party and two-party purities. | The blocks are theirs. $G$ is (6). $C_{12}$ is (9) at $\gamma=0$. $M$ is (8) with $i=x+y$, $k=y$ and the sites read in the order 2, 3, 1, 4. They do not superpose the blocks with flags or treat approximation cost. |
| C. Eckart, G. Young, *The approximation of one matrix by another of lower rank*, Psychometrika 1 (1936), 211–218, [doi:10.1007/BF02288367](https://doi.org/10.1007/BF02288367) | Record | Best approximation of a matrix by one of given rank in the Euclidean norm. | Used as Lemma 2.1, which is proved in the report. |
| Y. Shitov, *Counterexamples to Strassen's direct sum conjecture*, Acta Math. 222 (2019), 363–379, [doi:10.4310/ACTA.2019.v222.n2.a3](https://doi.org/10.4310/ACTA.2019.v222.n2.a3) | Record | Tensor rank is not additive under direct sums in general. | Explains why the proof does not add the ranks of the blocks. Not used as an input. |

## States with equal spectra

| Source | Read | Statement compared | Overlap |
|---|---|---|---|
| B. Kraus, *Local unitary equivalence and entanglement of multipartite pure states*, Phys. Rev. A 82 (2010), 032121, [arXiv:1005.5295](https://arxiv.org/abs/1005.5295) | Text | Section VI. For every $n>2$ there are two $n$-qubit states with equal eigenvalues of all reduced matrices that are not equivalent under local unitaries. The second is the complex conjugate of the first. | Equal spectra on every cut without local unitary equivalence is known. Complex conjugation preserves tensor rank and $R_e$, so the pair does not separate costs. |
| L. Vandré, J. de Jong, F. Hahn, A. Burchardt, O. Gühne, A. Pappa, *Distinguishing graph states by the properties of their marginals*, Phys. Rev. A 111 (2025), 052449, [doi:10.1103/PhysRevA.111.052449](https://doi.org/10.1103/PhysRevA.111.052449) | Text | Section IV, Fig. 9 and Lemma 3. Two nine-qubit graph states have identical signatures of the marginals considered there and are not equivalent under local unitaries. | A statement about equivalence. No approximation cost. |
| C. H. Bennett, S. Popescu, D. Rohrlich, J. A. Smolin, A. V. Thapliyal, *Exact and asymptotic measures of multipartite pure-state entanglement*, Phys. Rev. A 63 (2000), 012307, [arXiv:quant-ph/9908073](https://arxiv.org/abs/quant-ph/9908073) | Text | Theorem 1. Pure states with equal one-party entropies are equivalent under local unitaries or incomparable under exact local operations and classical communication. Section III.D compares three Bell pairs around a triangle with two three-party cat states, which have equal entropies on all cuts. | The triangle comparison is a known pair with matching flat spectra and equal local dimensions, for three parties. It is a statement about conversion. For its rank see the next table. |

## Bounds on tensor rank

| Source | Read | Statement compared | Overlap |
|---|---|---|---|
| M. Christandl, P. Vrana, J. Zuiddam, *Asymptotic tensor rank of graph tensors: beyond matrix multiplication*, Comput. Complexity 28 (2019), 57–111, [arXiv:1609.07476v2](https://arxiv.org/abs/1609.07476v2) | Text | Definition 1.1.1 and the text after it identify the triangle tensor with matrix multiplication. Example 1.1.21, pp. 9–10, bounds rank from below by flattening along a maximum cut. | One flattening gives the same bound for two states with matching spectra. In exact rank, the triangle of pairs of dimension $n$ and the equal-word state on $n^2$ terms have exponents $\omega$ and 2 in $n$. A difference is equivalent to $\omega>2$, which is not known. The report uses neither tensor. |
| J. Cadney, M. Huber, N. Linden, A. Winter, *Inequalities for the ranks of multipartite quantum states*, Linear Algebra Appl. 452 (2014), 153–171, [arXiv:1308.0539](https://arxiv.org/abs/1308.0539) | Text | Theorems 1 and 2. For four-party states $r_A\le r_{AB}r_{AC}$ and a related inequality for the Schmidt ranks of the bipartitions. The conclusion names tensor ranks of partitions as an open direction. | Concerns which lists of Schmidt ranks occur. Does not compare states with the same list. |
| L. Schatzki, L. Ma, E. Solomonik, E. Chitambar, *Tensor rank and other multipartite entanglement measures of graph states*, [arXiv:2209.06320](https://arxiv.org/abs/2209.06320), related publication [doi:10.1103/PhysRevA.110.032409](https://doi.org/10.1103/PhysRevA.110.032409) | Text | Theorem II.1. The rank of the graph state of the ring on $2n+1$ vertices lies between $2^n+1$ and $3\cdot2^{n-1}$. | Exact rank. No bound at a fixed positive error. |
| W. Bruzda, S. Friedland, K. Życzkowski, *Rank of a tensor and quantum entanglement*, Linear Multilinear Algebra 72 (2024), 1796–1859, [arXiv:1912.06854](https://arxiv.org/abs/1912.06854), [doi:10.1080/03081087.2023.2211717](https://doi.org/10.1080/03081087.2023.2211717) | Record | Survey of generic, maximal and border rank of pure states. The arXiv listing has the title *Tensor rank and entanglement of pure quantum states*. | Background on rank and border rank. |

## Approximation at a fixed error

| Source | Read | Statement compared | Overlap |
|---|---|---|---|
| G. De las Cuevas, A. Klingler, T. Netzer, *Approximate tensor decompositions: disappearance of many separations*, J. Math. Phys. 62 (2021), 093502, [arXiv:2004.10219v2](https://arxiv.org/abs/2004.10219v2) | Text | Definition 16 defines approximate rank as the least rank in an $\varepsilon$-ball. Section 4.4, Theorem 22, gives upper bounds independent of the dimension that depend on a gauge function. | The same kind of cost. Their results are upper bounds, controlled by the gauge function of the tensor. They do not compare tensors with matching spectra. |
| L. Drescher, O. Fawzi, *On simultaneous min-entropy smoothing*, Proc. IEEE Int. Symp. Inform. Theory (2013), 161–165, [arXiv:1312.7642](https://arxiv.org/abs/1312.7642) | Text | Conjecture III.1 asks for one nearby state whose marginals attain all smooth min-entropies. Theorem V.2 is the classical case. | A related question about one approximant for several cuts, for entropies of mixed states. It does not constrain tensor rank. |

## The simpler example

The pair in [Section 8.1](proofs/PROOF.md#prop-simple) extends a three-party example from an earlier unpublished note. It already gives matching spectra on all seven cuts together with costs of order 1 and $n$, for local dimensions $2n+2,2n+2,2n+2,4$. Orthogonal flagged branches, a low-rank cut that changes from branch to branch, and a lower bound by projecting or measuring the branches occur there as well. Theorem 1.2 adds equal growing local dimensions, one-party matrices $I/D$, blocks that entangle all four parties and exponents 1 and 2. Theorem 7.1 adds independence of the error. The difference lies in these properties and not in a new lower-bound idea.

## Limits of the comparison

The search did not cover all of the literature on tensor rank, on graph states or on low-rank tensor approximation. Most papers were read in their arXiv versions, which may differ from the published ones. A closer source may exist.
