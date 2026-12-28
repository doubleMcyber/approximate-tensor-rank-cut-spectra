# Approximate tensor rank of four-party states with matching cut spectra

Preliminary technical report, version 0.1.0. [PDF](../report/report.pdf) · [Source](../report/report.tex) · [Crosswalk](CROSSWALK.md) · [Prior work](../PRIORART.md)

This is the Markdown edition of Sections 1 to 8.1 of the report. Sections, statements, equations and proof steps 1 to 28 have the same numbers as in the PDF. Related work is in Section 8.2 of the PDF and in the prior-work file. Limitations and the verification status are in Sections 9 and 10 of the PDF.

The error is measured in the Euclidean norm. The cost is the number of arbitrary complex product terms, with no restriction on coefficients, factor norms or support.

## 1. Introduction

A pure state of four parties has seven bipartitions, and each of them yields a list of squared Schmidt coefficients. We ask how far these seven lists determine the number of product vectors needed to approximate the state at a fixed error. They do not determine even its order of growth. This remains true when all four local dimensions are equal and every one-party reduced matrix is maximally mixed.

<a id="def-cost"></a>

**Definition 1.1.**
Let $T\in V=(\mathbb{C}^D)^{\otimes4}$ be a unit vector and let $e\ge0$. A tensor in $V$ has *rank at most $r$* if it is a sum of $r$ product tensors $x_1\otimes x_2\otimes x_3\otimes x_4$ with arbitrary $x_i\in\mathbb{C}^D$, zero included. Put

$$
R_e(T)=\min\lbrace r\in\mathbb{Z}_{\ge0}:\ \lVert T-X\rVert_2\le e\ \text{for some $X\in V$ of rank at most $r$}\rbrace.
$$

Let $\underline{R}_e(T)$ be defined in the same way, with $X$ ranging over all limits in $V$ of sequences of tensors of rank at most $r$. Then $\underline{R}_e(T)\le R_e(T)$.

The error is measured in the Euclidean norm on $V$. One product term costs one unit. Its coefficient is an arbitrary complex number, and there is no bound on the norms of the factors or on cancellation between terms. The approximant $X$ need not be normalized and may be supported anywhere. Remark [6.3](#rem-unit) treats unit approximants.

<a id="thm-main"></a>

**Theorem 1.2.**
Let $d\ge3$ be an odd integer and put $D=250d$. The tensors $E_d,H_d\in(\mathbb{C}^D)^{\otimes4}$ defined in [(7)](#eq-E) and [(8)](#eq-H) are unit vectors with the following properties.

- (a) On each of the seven bipartitions of $\lbrace 1,2,3,4\rbrace$ the squared Schmidt spectra of $E_d$ and $H_d$ are equal, with multiplicities. Every one-party reduced matrix of $E_d$ and of $H_d$ equals $I/D$.

- (b) $\underline{R}_{1/10}(E_d)=R_{1/10}(E_d)=\lceil 247.5\,d\rceil$.

- (c) $247d+\bigl\lceil(2d^2+d)/6\bigr\rceil \le \underline{R}_{1/10}(H_d) \le R_{1/10}(H_d) \le 247d+\bigl\lceil d^2/2\bigr\rceil$.

Consequently, as $d\to\infty$ through the odd integers,

<a id="eq-exponents"></a>

$$
\frac{\log R_{1/10}(E_d)}{\log D}\to1,\qquad \frac{\log R_{1/10}(H_d)}{\log D}\to2, \tag{1}
$$

and the same holds with $\underline{R}$ in place of $R$.

Part (a) is proved in Section 4 and parts (b) and (c) in Section 5. The limits [(1)](#eq-exponents) follow from (b) and (c), since $d=D/250$. In terms of $D$, part (c) gives

<a id="eq-inD"></a>

$$
0.988\,D+\frac{D^2}{187500}+\frac{D}{1500}\ \le\ R_{1/10}(H_d)\ \le\ 0.988\,D+\frac{D^2}{125000}+1 . \tag{2}
$$

### Idea of the proof

Both states are superpositions of $250$ four-party blocks, with a flag stored at every site to keep the blocks orthogonal. In $E_d$ two blocks have large Schmidt rank on every balanced cut. In $H_d$ there are three blocks, each of which has small Schmidt rank on exactly one balanced cut, a different one for each block. On any single cut the two states then look alike. A product expansion of $H_d$ has to serve all three balanced cuts at once. We make this quantitative with a three-outcome measurement at party 1, and flatten outcome $j$ across the cut $1j$. The squared errors of the three outcomes add up to the squared error of the approximant.

### Scope

A lower bound computed from the Schmidt spectra on separate bipartitions takes the same value on $E_d$ and $H_d$. We do not claim that every entanglement measure, or every quantity built from reduced matrices, fails to separate them. The number $R_e$ counts product terms. It is not a circuit size or a preparation time. The proof uses no conjecture, no additivity of tensor rank under direct sums, which fails in general [Shitov, Acta Math. 222 (2019)], and no value of the matrix multiplication exponent.

The bare fact that matching spectra on all cuts allow different growth of approximation costs also follows from a simpler example with unequal local dimensions, given in Section 8.1. The lower-bound idea is the same there. What Theorem [1.2](#thm-main) adds is the list of properties in (a), equal growing local dimensions, and explicit bounds with exponents $1$ and $2$. Section 8 compares the result with the literature. The search was bounded, and novelty is unknown.

## 2. Conventions and two lemmas

All spaces are finite-dimensional over $\mathbb{C}$, with a fixed orthonormal basis at each site. For a nonempty proper subset $S\subset\lbrace 1,2,3,4\rbrace$ let $[T]_{S}$ be the matrix of $T$ with rows indexed by the basis of the sites in $S$ and columns by the basis of the other sites. The *squared Schmidt spectrum* of $T$ on the cut $S|S^c$ is the multiset of nonzero squared singular values of $[T]_{S}$. It is the nonzero spectrum of the reduced matrix on either side. The dimensions fix the number of zero eigenvalues, so equality of these multisets includes the zeros. There are four one-party cuts and three balanced cuts $12|34$, $13|24$, $14|23$. For a matrix $A$ with singular values $\sigma_1\ge\sigma_2\ge\cdots$, continued by zeros, put

<a id="eq-tau"></a>

$$
\tau_r(A)=\sum_{k>r}\sigma_k(A)^2 . \tag{3}
$$

<a id="lem-trunc"></a>

**Lemma 2.1 (Eckart and Young [Psychometrika 1 (1936)]).**
Let $A,B$ be complex matrices of the same size with $\operatorname{rank} B\le r$. Then $\lVert A-B\rVert_2^2\ge\tau_r(A)$.

*Proof.*

<a id="step-1"></a>

**1.** Let $P$ be the orthogonal projection onto the column space of $B$. Then $(I-P)B=0$, so $\lVert A-B\rVert_2^2\ge\lVert (I-P)A\rVert_2^2=\lVert A\rVert_2^2-\operatorname{tr}(PAA^*)$. In an orthonormal eigenbasis $u_k$ of the Gram matrix $AA^*$ we have $\operatorname{tr}(PAA^*)=\sum_k\sigma_k(A)^2\langle u_k,Pu_k\rangle$. The weights $\langle u_k,Pu_k\rangle$ lie in $[0,1]$ and add up to at most $r$, so the trace is at most the sum of the $r$ largest $\sigma_k(A)^2$.
∎

<a id="lem-meas"></a>

**Lemma 2.2.**
Let $K_1,\dots,K_m$ be linear operators on $\mathbb{C}^D$ with $\sum_jK_j^*K_j=I$, acting on site $1$, and let $S_1,\dots,S_m$ be nonempty proper subsets of $\lbrace 1,2,3,4\rbrace$. If $T,X\in V$ and $X$ has rank at most $r$, or is a limit of tensors of rank at most $r$, then

<a id="eq-meas"></a>

$$
\lVert T-X\rVert_2^2\ \ge\ \sum_{j=1}^m\tau_r\bigl([K_jT]_{S_j}\bigr). \tag{4}
$$

*Proof.*

<a id="step-2"></a>

**2.** For every $Y\in V$ we have $\sum_j\lVert K_jY\rVert_2^2=\langle Y,(\sum_jK_j^*K_j)Y\rangle=\lVert Y\rVert_2^2$. Take $Y=T-X$.

<a id="step-3"></a>

**3.** The operator $K_j$ maps a product tensor to a product tensor, whose matrix on any cut has rank at most $1$. So $[K_jX]_{S_j}$ has rank at most $r$ if $X$ does. This passes to limits, because the vanishing of all minors of order $r+1$ is a closed condition. Lemma [2.1](#lem-trunc) gives $\lVert K_jT-K_jX\rVert_2^2\ge\tau_r([K_jT]_{S_j})$ for each $j$. Sum over $j$.
∎

Nothing is assumed about the support of $X$. If $X$ moves weight between parts of $T$ or puts weight outside the support of $T$, that error is counted in [(4)](#eq-meas). With $m=1$ and $K_1=I$ the lemma is the usual bound from one cut.

## 3. The two states

Fix an odd integer $d\ge3$. For a finite set $W$ of words of length four let $\lvert W\rangle=|W|^{-1/2}\sum_{w\in W}\lvert w_1w_2w_3w_4\rangle$. In the following lists $x$ and $y$ run independently over $\mathbb{Z}/d$.

<a id="eq-words"></a>

$$
\begin{aligned}
G&=\lbrace (x,x,x,x)\rbrace, & |G|&=d,\\
M&=\lbrace (x,y,x+y,x+2y)\rbrace, & |M|&=d^2,\\
C_{12}&=\lbrace (x,x,y,x+y)\rbrace, & |C_{12}|&=d^2,\\
C_{13}&=\lbrace (x,y,x,x+y)\rbrace, & |C_{13}|&=d^2,\\
C_{14}&=\lbrace (x,x+y,y,x)\rbrace, & |C_{14}|&=d^2.
\end{aligned} \tag{5}
$$

The list $C_{13}$ is $C_{12}$ with sites $2$ and $3$ exchanged, and $C_{14}$ is $C_{12}$ with sites $2$ and $4$ exchanged. The index names the two sites that carry the same symbol.

These blocks are the four-party states of Gaeta, Klimov and Lawrence [Eqs. (6), (8), (9), arXiv:1411.6178v2]. The list $G$ is their Eq. (6), and $C_{12}$ is their Eq. (9) with parameter $0$. Their Eq. (8) has the words $(i,i-k,k,i+k)$. Put $i=x+y$, $k=y$ and read the sites in the order $2,3,1,4$ to obtain $M$. We prove what we need directly for all odd $d$, composite values included.

Each site has the orthonormal basis $\lvert b,x\rangle$ with a *flag* $b\in\lbrace 0,\dots,249\rbrace$ and a symbol $x\in\mathbb{Z}/d$, so the local dimension is $D=250d$. Let $\lvert b;W\rangle$ be the state $\lvert W\rangle$ with the flag $b$ attached at every site,

<a id="eq-flag"></a>

$$
\lvert b;W\rangle=|W|^{-1/2}\sum_{w\in W}\lvert b,w_1\rangle\otimes\lvert b,w_2\rangle\otimes\lvert b,w_3\rangle\otimes\lvert b,w_4\rangle. \tag{6}
$$

Define

<a id="eq-E"></a>

$$
E_d=\frac1{\sqrt{250}}\Bigl(\sum_{b=0}^{246}\lvert b;G\rangle+\lvert 247;M\rangle+\lvert 248;M\rangle+\lvert 249;G\rangle\Bigr), \tag{7}
$$

<a id="eq-H"></a>

$$
H_d=\frac1{\sqrt{250}}\Bigl(\sum_{b=0}^{246}\lvert b;G\rangle+\lvert 247;C_{12}\rangle+\lvert 248;C_{13}\rangle+\lvert 249;C_{14}\rangle\Bigr). \tag{8}
$$

The $250$ summands are orthonormal, so $E_d$ and $H_d$ are unit vectors. They have $248d+2d^2$ and $247d+3d^2$ nonzero entries. The flag is part of each of the four sites and is counted in $D$. There is no fifth party.

## 4. The seven spectra

<a id="prop-blocks"></a>

**Proposition 4.1.**
Let $d\ge3$ be odd. Each of the blocks $G,M,C_{12},C_{13},C_{14}$ has all one-party reduced matrices equal to $I/d$. On each balanced cut the nonzero squared Schmidt coefficients of a block are all equal to $1/n$, with multiplicity $n$, where $n$ is given by

<a id="eq-blockranks"></a>

$$
\begin{array}{lccccc}
\hline
\text{Cut} & G & M & C_{12} & C_{13} & C_{14}\\
\hline
12|34 & d & d^2 & d & d^2 & d^2\\
13|24 & d & d^2 & d^2 & d & d^2\\
14|23 & d & d^2 & d^2 & d^2 & d\\
\hline
\end{array} \tag{9}
$$

*Proof.*

<a id="step-4"></a>

**4.** *Which pairs of coordinates determine a word.* In $M$ and $C_{12}$ the coordinates are linear forms in $(x,y)$. Two of them determine $(x,y)$ if and only if their $2\times2$ minor is a unit in $\mathbb{Z}/d$. For the pairs $12,13,14,23,24,34$ the minors are

<a id="eq-minors"></a>

$$
M:\ 1,\,1,\,2,\,-1,\,-1,\,1,\qquad\qquad C_{12}:\ 0,\,1,\,1,\,1,\,1,\,-1 . \tag{10}
$$

Since $d$ is odd, $2$ is a unit. So every pair determines the word in $M$, and every pair except $12$ does in $C_{12}$.

<a id="step-5"></a>

**5.** *One-party matrices.* In each block any three coordinates determine the word. This is clear for $G$ and follows from step [4](#step-4) for the others. Hence the one-party reduced matrices are diagonal. Each coordinate takes every value in $\mathbb{Z}/d$ equally often, because it is $x$, $y$, $x+y$ or $x+2y$. So the matrices are $I/d$.

<a id="step-6"></a>

**6.** *Cuts on which both sides determine the word.* There the flattening has at most one nonzero entry in each row and column, and all $|W|$ nonzero entries equal $|W|^{-1/2}$. It is a scaled permutation matrix bordered by zeros, with $|W|$ squared singular values $1/|W|$. This covers all balanced cuts of $G$ and $M$, and the cuts $13|24$ and $14|23$ of $C_{12}$.

<a id="step-7"></a>

**7.** *The cut $12|34$ of $C_{12}$.* The rows are labelled $(x,x)$ and the columns $(y,x+y)$. The column determines the word, so rows with different $x$ have disjoint supports. Each of the $d$ nonzero rows has $d$ entries $1/d$ and squared norm $1/d$. The Gram matrix of the rows is $1/d$ times the identity on these $d$ labels. This gives $n=d$. Exchanging sites $2$ and $3$ exchanges the cuts $12|34$ and $13|24$, and exchanging sites $2$ and $4$ exchanges $12|34$ and $14|23$. The columns for $C_{13}$ and $C_{14}$ follow.
∎

<a id="prop-spectra"></a>

**Proposition 4.2.**
Let $d\ge3$ be odd. The one-party reduced matrices of $E_d$ and $H_d$ all equal $I/D$. On each of the cuts $12|34$, $13|24$, $14|23$ both states have the squared Schmidt spectrum

<a id="eq-spectrum"></a>

$$
\frac1{250d}\ \text{ with multiplicity } 248d,\qquad \frac1{250d^2}\ \text{ with multiplicity } 2d^2 . \tag{11}
$$

*Proof.*

<a id="step-8"></a>

**8.** On every cut each side contains a site and can read the flag. The flattening is therefore a direct sum over $b$ of $250^{-1/2}$ times the flattening of the $b$-th block, up to zero rows and columns. Its squared singular values are those of the blocks divided by $250$. For a single site this gives $I/(250d)=I/D$ by step [5](#step-5).

<a id="step-9"></a>

**9.** On a balanced cut the $248$ blocks $G$ in $E_d$ contribute $248d$ values $1/(250d)$, and the two blocks $M$ contribute $2d^2$ values $1/(250d^2)$. In $H_d$ the $247$ blocks $G$ contribute $247d$ values $1/(250d)$. By [(9)](#eq-blockranks) exactly one of $C_{12},C_{13},C_{14}$ has $n=d$ on the given cut and contributes $d$ more values $1/(250d)$. The other two contribute $2d^2$ values $1/(250d^2)$. Both lists are [(11)](#eq-spectrum).
∎

Three-party subsets are complements of single sites, so Theorem [1.2](#thm-main)(a) is proved. The $2d^2$ small coefficients come from the same two flags of $E_d$ on every balanced cut. In $H_d$ the pair of flags that carries them changes with the cut.

## 5. The cost at error one tenth

### 5.1. The state $E_d$

*Proof of Theorem [1.2](#thm-main)(b).*

<a id="step-10"></a>

**10.** *Lower bound.* Let $X$ have rank at most $r<247.5\,d$, or be a limit of such tensors. By [(11)](#eq-spectrum) the $248d$ largest squared singular values of $E_d$ on a balanced cut are $1/(250d)$. Lemma [2.2](#lem-meas) with one outcome gives $\lVert E_d-X\rVert_2^2\ge1-r/(250d)>1/100$.

<a id="step-11"></a>

**11.** *Upper bound.* The expansion [(7)](#eq-E) contains $248d$ orthonormal product vectors $\lvert b,x\rangle^{\otimes4}$ from the blocks $G$, each with coefficient $(250d)^{-1/2}$. Since $d$ is odd, $r=\lceil 247.5\,d\rceil=(495d+1)/2\le248d$. Let $X$ be the sum of $r$ of these terms with their coefficients. Then

<a id="eq-Eerror"></a>

$$
\lVert E_d-X\rVert_2^2=1-\frac r{250d}=\frac{5d-1}{500d}<\frac1{100}. \tag{12}
$$

∎

### 5.2. Upper bound for $H_d$

*Proof of the upper bound in Theorem [1.2](#thm-main)(c).*

<a id="step-12"></a>

**12.** Let $X$ consist of the $247d$ terms of [(8)](#eq-H) with flag at most $246$ and any $q=\lceil d^2/2\rceil=(d^2+1)/2$ of the $d^2$ terms of $\lvert 247;C_{12}\rangle$, with their coefficients in $H_d$. The omitted terms are orthogonal, so

<a id="eq-Herror"></a>

$$
\lVert H_d-X\rVert_2^2=1-\frac{247}{250}-\frac q{250d^2}=\frac{5d^2-1}{500d^2}<\frac1{100}. \tag{13}
$$

∎

### 5.3. Lower bound for $H_d$

*Proof of the lower bound in Theorem [1.2](#thm-main)(c).*

<a id="step-13"></a>

**13.** *The measurement.* For $j\in\lbrace 2,3,4\rbrace$ the flag of $C_{1j}$ in $H_d$ is $b_j=245+j$. Let $K_j$ be the diagonal operator on $\mathbb{C}^D$ with $K_j\lvert b,x\rangle=\sqrt{\kappa_j(b)}\,\lvert b,x\rangle$ and

<a id="eq-kappa"></a>

$$
\kappa_j(b)=
\begin{cases}
1/3, & 0\le b\le246,\\
1/(2d+1), & b=b_j,\\
d/(2d+1), & b\in\lbrace 247,248,249\rbrace,\ b\ne b_j.
\end{cases} \tag{14}
$$

For $b\le246$ the three values add up to $1$. For each of the flags $247,248,249$ one value is $1/(2d+1)$ and two are $d/(2d+1)$, which again add up to $1$. So $\sum_jK_j^*K_j=I$ on all of $\mathbb{C}^D$. Let $K_j$ act on site $1$.

<a id="step-14"></a>

**14.** *The measured spectra.* Flatten $K_jH_d$ across the cut $1j$ versus the other two sites. As in step [8](#step-8) this is a direct sum over flags, with the $b$-th block now multiplied by $\sqrt{\kappa_j(b)/250}$. By [(9)](#eq-blockranks) the squared singular values are

<a id="eq-lists"></a>

$$
\begin{array}{llll}
\hline
\text{Flags} & \text{Block} & \text{Squared singular value} & \text{Multiplicity}\\
\hline
0,\dots,246 & G & \frac13\cdot\frac1{250}\cdot\frac1d=\alpha & 247d\\[2pt]
b_j & C_{1j} & \frac1{2d+1}\cdot\frac1{250}\cdot\frac1d=\beta & d\\[2pt]
\text{the other two} & C_{1k},\ k\ne j & \frac d{2d+1}\cdot\frac1{250}\cdot\frac1{d^2}=\beta & 2d^2\\
\hline
\end{array} \tag{15}
$$

with

<a id="eq-alphabeta"></a>

$$
\alpha=\frac1{750d},\qquad\beta=\frac1{250d(2d+1)},\qquad\alpha>\beta . \tag{16}
$$

For every $j$ the list in decreasing order is $\alpha$ repeated $247d$ times, followed by $\beta$ repeated $2d^2+d$ times. Its sum is $\frac{247}{750}+\frac1{250}=\frac13$.

<a id="step-15"></a>

**15.** *Conclusion.* Let $X$ have rank at most $r$, or be a limit of such tensors, and suppose $\lVert H_d-X\rVert_2\le1/10$. By Lemma [2.2](#lem-meas),

<a id="eq-key"></a>

$$
\frac1{100}\ \ge\ \sum_{j=2}^4\tau_r\bigl([K_jH_d]_{\lbrace 1,j\rbrace}\bigr)=1-3c_r, \tag{17}
$$

where $c_r$ is the sum of the $r$ largest entries of the common list. So $3c_r\ge\frac{99}{100}=\frac{247.5}{250}$. The first $247d$ entries give $3\cdot247d\,\alpha=\frac{247}{250}$, which is too small. Hence $r>247d$. Every further entry adds at most $3\beta$ to $3c_r$, so

<a id="eq-count"></a>

$$
(r-247d)\cdot\frac3{250d(2d+1)}\ \ge\ \frac{0.5}{250},\qquad\text{that is}\qquad r-247d\ \ge\ \frac{2d^2+d}6 . \tag{18}
$$

Since $r$ is an integer, $r\ge247d+\lceil (2d^2+d)/6\rceil$.
∎

The estimate [(17)](#eq-key) adds squared errors over the outcomes. It does not add ranks, and it does not condition on an outcome or divide by its probability.

<a id="rem-short"></a>

**Remark 5.1 (A shorter argument for the exponent).**

<a id="step-16"></a>

**16.** Let $X$ and $r$ be as in step [15](#step-15), and let $\Pi_b$ project all four sites onto the flag $b$. The projections $\Pi_{247},\Pi_{248},\Pi_{249}$ are mutually orthogonal and do not increase rank. For the flag $b_j$ choose a balanced cut other than $1j$ versus the rest. There $\Pi_{b_j}H_d$ has $d^2$ equal squared singular values with sum $1/250$. Lemma [2.1](#lem-trunc) on the three flags gives

<a id="eq-short"></a>

$$
\frac1{100}\ \ge\ \frac3{250}\max\Bigl(0,1-\frac r{d^2}\Bigr),\qquad\text{so}\qquad r\ge\frac{d^2}6 . \tag{19}
$$

This gives exponent $2$ with weaker lower-order terms.

### 5.4. Distance from the local unitary orbit

<a id="prop-lu"></a>

**Proposition 5.2.**
Let $d\ge3$ be odd, and let $U$ be a composition of local unitaries, a permutation of the four parties and a global phase. Then

<a id="eq-lu"></a>

$$
\lVert H_d-UE_d\rVert_2\ \ge\ \sqrt{\frac3{250}\Bigl(1-\frac1{2d+1}\Bigr)}-\sqrt{\frac2{250}}\ >\ 0 . \tag{20}
$$

*Proof.*

<a id="step-17"></a>

**17.** Let $X$ be the sum of the $248d$ terms of $E_d$ from the blocks $G$. Then $\lVert E_d-X\rVert_2^2=2/250$, and $UX$ has rank at most $248d$. The measured lists at $r=248d$ omit $2d^2$ entries $\beta$ in each outcome, so Lemma [2.2](#lem-meas) gives $\lVert H_d-UX\rVert_2^2\ge6d^2\beta=\frac{6d}{250(2d+1)}$. This is the first term in [(20)](#eq-lu), squared. Now use the triangle inequality. The difference is positive because $6d>2(2d+1)$ for $d>1$.
∎

## 6. Small values, other errors and unit approximants

<a id="ex-three"></a>

**Example 6.1 (The case $d=3$, partly open).**

<a id="step-18"></a>

**18.** Here $D=750$. On a balanced cut both states have $744$ squared coefficients $1/750$ and $18$ squared coefficients $1/2250$. For $E_3$, $742$ terms leave squared error at least $8/750>1/100$, and $743$ terms reach $7/750<1/100$. So $R_{1/10}(E_3)=743$. For $H_3$ the common measured list is $1/2250$ repeated $741$ times and $1/5250$ repeated $21$ times. The bound [(17)](#eq-key) gives squared error at least $18/1750>1/100$ at $744$ terms, but only $17/1750<1/100$ at $745$ terms. The truncation in step [12](#step-12) has squared error $22/2250<1/100$ with $746$ terms, and with one term fewer it has $23/2250>1/100$. Therefore

<a id="eq-three"></a>

$$
R_{1/10}(H_3)\in\lbrace 745,746\rbrace. \tag{21}
$$

We do not know which value is correct. We have neither an approximant with $745$ terms nor a proof that none exists. For general $d$ the two bounds in Theorem [1.2](#thm-main)(c) differ by $d^2/6$ to leading order, and the exact value is open for every $d$ in Table [1](#tab-values).

<a id="tab-values"></a>

**Table 1.** Values of the formulas in Theorem 1.2 at error $1/10$. The last two columns are rounded.

| $d$ | $D$ | $R(E_d)$ | lower, $R(H_d)$ | upper, $R(H_d)$ | ratio at least | ratio at most |
|---:|---:|---:|---:|---:|---:|---:|
| 3 | 750 | 743 | 745 | 746 | 1.0027 | 1.0040 |
| 5 | 1250 | 1238 | 1245 | 1248 | 1.0057 | 1.0081 |
| 9 | 2250 | 2228 | 2252 | 2264 | 1.0108 | 1.0162 |
| 101 | 25250 | 24998 | 28365 | 30048 | 1.1347 | 1.2020 |
| 1001 | 250250 | 247748 | 581415 | 748248 | 2.3468 | 3.0202 |
| 10001 | 2500250 | 2475248 | 35811915 | 52480248 | 14.4680 | 21.2020 |

At small $d$ the two costs are close, because the $247$ common flags account for most of both. The upper bound in Theorem [1.2](#thm-main)(c) keeps the ratio below $2$ for all odd $d\le495$. The lower bound certifies a ratio of at least $2$ from $d=745$ on, where $D=186250$.

<a id="prop-window"></a>

**Proposition 6.2 (Other errors).**
Let $d\ge3$ be odd, $0\le e\le1$ and $t=250e^2$. Then $R_e(E_d)=\underline{R}_e(E_d)$ has the value in the second column below, and $\underline{R}_e(H_d)\le R_e(H_d)$ both lie between the values in the third and fourth columns.

<a id="eq-window"></a>

$$
\begin{array}{llll}
\hline
\text{Range} & R_e(E_d) & \text{Lower bound for }H_d & \text{Upper bound for }H_d\\
\hline
0\le t\le2 & 248d+\lceil (2-t)d^2\rceil & 247d+\lceil (3-t)(2d^2+d)/3\rceil & 247d+\lceil (3-t)d^2\rceil\\[2pt]
2\le t\le3 & \lceil (250-t)d\rceil & 247d+\lceil (3-t)(2d^2+d)/3\rceil & 247d+\lceil (3-t)d^2\rceil\\[2pt]
3\le t\le250 & \lceil (250-t)d\rceil & \lceil (250-t)d\rceil & \lceil (250-t)d\rceil\\
\hline
\end{array} \tag{22}
$$

For fixed $e<1$ the growth exponents of $R_e(E_d)$ and $R_e(H_d)$ in $D$ differ exactly when $2\le t<3$, that is, for $\sqrt{2/250}\le e<\sqrt{3/250}$, or about $0.0894\le e<0.1095$.

*Proof.*

<a id="step-19"></a>

**19.** *The state $E_d$.* The squared coefficients of its basis products are exactly the list [(11)](#eq-spectrum). Keeping the largest ones attains the bound of Lemma [2.1](#lem-trunc) on a balanced cut. So $R_e(E_d)=\underline{R}_e(E_d)$ is the least $r$ for which the $r$ largest entries of [(11)](#eq-spectrum) add up to at least $1-e^2=(250-t)/250$. The first $248d$ entries add up to $248/250$. This gives the second column.

<a id="step-20"></a>

**20.** *The state $H_d$.* By Lemma [2.2](#lem-meas) and step [14](#step-14), the $r$ largest entries of the list $3\alpha=1/(250d)$, taken $247d$ times, and $3\beta=3/(250(2d^2+d))$, taken $2d^2+d$ times, must add up to at least $(250-t)/250$. This gives the third column. For the fourth, keep words of $G$ from the flags up to $246$ first and then words of $C_{12},C_{13},C_{14}$, whose squared coefficients are $1/(250d^2)$. The statement about exponents is read off from the table. For $t<2$ both costs are quadratic in $d$, and for $3\le t<250$ both are linear.
∎

The number of flags was chosen for the error $1/10$, where $t=2.5$. The pair in Theorem [1.2](#thm-main) depends on this choice.

<a id="rem-unit"></a>

**Remark 6.3 (Unit approximants).**

<a id="step-21"></a>

**21.** Suppose the approximant is required to be a unit vector within Euclidean distance $e<\sqrt2$ of $T$. For $Y\ne0$ of rank at most $r$ put $F=|\langle T,Y\rangle|^2/\lVert Y\rVert_2^2$. Optimizing a scalar multiple of $Y$ gives the least squared error $1-F$. Optimizing the phase of the normalized vector gives the least squared error $2-2\sqrt F$. Since

<a id="eq-unit"></a>

$$
2-2\sqrt F\le e^2\iff\sqrt F\ge1-\frac{e^2}2\iff1-F\le e^2-\frac{e^4}4, \tag{23}
$$

the requirement of unit norm amounts to replacing $e^2$ by $e^2-e^4/4$ in Proposition [6.2](#prop-window). The same applies to limits. At $e=1/10$ this changes $t=2.5$ to $t=2.49375$. The exponents remain $1$ and $2$, and for $d=3$ the integers $743$, $745$ and $746$ do not change.

## 7. A pair independent of the error

This section concerns a different pair of families. Its states do not depend on the error, and its growth exponents differ at every fixed error in $(0,1)$. The result is asymptotic. At error $1/10$ the exponents are $1.985$ and $1.99$, a difference of $0.005$, compared with $1$ and $2$ in Theorem [1.2](#thm-main).

Let $m\ge1$ and $d=3^m$. Each site carries a flag $(i,a)$ with $1\le i\le m$ and $a\in\lbrace 2,3,4\rbrace$, together with $m$ digits in $\mathbb{Z}/3$. The local dimension is $D=3m\cdot3^m$ at all four sites. For $B\in\lbrace G,M,C_{12},C_{13},C_{14}\rbrace$ let $B^{(i)}$ be the set of four-tuples of digit strings in which each of the first $i$ digit positions carries a word of $B$ over $\mathbb{Z}/3$ and each of the last $m-i$ positions carries a word of $G$ over $\mathbb{Z}/3$, independently. All digits of one party stay at one site. Put

<a id="eq-family"></a>

$$
\begin{aligned}
E'_m&=\frac1{\sqrt{3m}}\sum_{i=1}^m\Bigl(\lvert (i,2);G^{(i)}\rangle+\lvert (i,3);M^{(i)}\rangle+\lvert (i,4);M^{(i)}\rangle\Bigr),\\
H'_m&=\frac1{\sqrt{3m}}\sum_{i=1}^m\sum_{a=2}^4\lvert (i,a);C_{1a}^{(i)}\rangle .
\end{aligned} \tag{24}
$$

<a id="thm-scales"></a>

**Theorem 7.1.**
For every $m\ge1$ the unit vectors $E'_m$ and $H'_m$ have equal squared Schmidt spectra on all seven cuts, and all their one-party reduced matrices equal $I/D$. For every fixed real $e$ with $0<e<1$, as $m\to\infty$,

<a id="eq-scaleexp"></a>

$$
\frac{\log R_e(E'_m)}{\log D}\to\max\Bigl(1,\,2-\frac{3e^2}2\Bigr),\qquad
\frac{\log R_e(H'_m)}{\log D}\to2-e^2 . \tag{25}
$$

The limits differ by $\min(e^2/2,\,1-e^2)>0$. The same limits hold for $\underline{R}_e$.

*Proof.*

<a id="step-22"></a>

**22.** *Spectra.* On any cut the flattening of $\lvert B^{(i)}\rangle$ is a Kronecker product over the digit positions, so Proposition [4.1](#prop-blocks) at modulus $3$ gives its squared singular values. The one-party matrices are $I/d$. On a balanced cut $G^{(i)}$ has $d$ values $1/d$, and $M^{(i)}$ has $9^i3^{m-i}=d3^i$ values $1/(d3^i)$. The block $C_{1a}^{(i)}$ has $d$ values $1/d$ on the cut $1a$ versus the rest, and $d3^i$ values $1/(d3^i)$ on the other two. The flags give a direct sum as in step [8](#step-8). So the one-party matrices are $I/D$, and on every balanced cut both states have

<a id="eq-scalespec"></a>

$$
\frac1{3md}\ \text{ with multiplicity } md,\qquad\frac1{3md3^i}\ \text{ with multiplicity } 2d3^i\quad(1\le i\le m). \tag{26}
$$

<a id="step-23"></a>

**23.** *Cost of $E'_m$.* Fix $e\in(0,1)$ and put $f=1-e^2$. The squared coefficients of the basis products of $E'_m$ are exactly the list [(26)](#eq-scalespec). As in step [19](#step-19), $R_e(E'_m)=\underline{R}_e(E'_m)$ is the least $r$ for which the $r$ largest entries add up to at least $f$. The first $md$ entries add up to $1/3$. If $f\le1/3$ then $r=\lceil 3mdf\rceil$ and the exponent is $1$. If $f>1/3$ put $u=(3f-1)/2\in(0,1)$ and $k=\lfloor mu\rfloor$. Each level $i$ carries mass $2/(3m)$, and the mass still needed after the first $md$ entries is $mu$ times this. So levels $1,\dots,k$ are used completely and no level beyond $k+1$ is used. For $k\ge1$ this gives

<a id="eq-scE"></a>

$$
2d3^k\ \le\ r\ \le\ md+\sum_{i=1}^{k+1}2d3^i\ \le\ md+3d\,3^{k+1} . \tag{27}
$$

Since $\log_3D=m+O(\log m)$, the exponent is $1+u=2-\frac32e^2$, which exceeds $1$ exactly when $f>1/3$.

<a id="step-24"></a>

**24.** *Upper bound for $H'_m$.* Let $k=\lceil mf\rceil\le m$ and keep all basis products in the levels $i\le k$. Their squared weight is $k/m\ge f$, and their number is $\sum_{i\le k}3d3^i=O(d\,3^{mf})$.

<a id="step-25"></a>

**25.** *Lower bound for $H'_m$.* Let $X$ have rank at most $r$, or be a limit of such tensors, with $\lVert H'_m-X\rVert_2\le e$. Let $\Pi_{i,a}$ project all four sites onto the flag $(i,a)$. These projections are mutually orthogonal and do not increase rank. For each flag use a balanced cut other than $1a$ versus the rest. There $\Pi_{i,a}H'_m$ has $d3^i$ equal squared singular values with sum $1/(3m)$. Lemma [2.1](#lem-trunc) gives $e^2\ge\sum_{i,a}\frac1{3m}\max\bigl(0,1-r/(d3^i)\bigr)$, that is,

<a id="eq-sclow"></a>

$$
mf\ \le\ \sum_{i=1}^m\min\Bigl(1,\frac r{d3^i}\Bigr). \tag{28}
$$

If $r<d$ the right side is less than $\frac12$, which is impossible for large $m$. If $r\ge d$ let $k=\lfloor \log_3(r/d)\rfloor$. The terms with $i\le k$ contribute at most $k$. The others contribute at most $\frac rd\cdot\frac{3^{-k}}2<\frac32$. Hence

<a id="eq-scfinal"></a>

$$
mf\le\log_3(r/d)+\tfrac32,\qquad r\ge d\,3^{mf-3/2} . \tag{29}
$$

With step [24](#step-24) the exponent is $1+f=2-e^2$. The differences of the exponents are $\frac12e^2$ if $f\ge1/3$ and $1-e^2$ if $f\le1/3$.
∎

The limits [(25)](#eq-scaleexp) are pointwise in $e$. The difference tends to $0$ as $e\to0$ and as $e\to1$, and we claim no uniformity near these endpoints. The next proposition gives explicit bounds at finite $m$.

<a id="prop-finite"></a>

**Proposition 7.2.**
For positive integers $c_1<\dots<c_m$ and $0\le t\le1$ let $k=\lfloor mt\rfloor$ and

<a id="eq-N"></a>

$$
N(c,t)=\sum_{i=1}^kc_i+\lceil (mt-k)\,c_{k+1}\rceil, \tag{30}
$$

with the last term omitted if $k=m$. Let $0\le e\le1$ and $f=1-e^2$. Then $R_e(E'_m)=\lceil 3mdf\rceil$ if $f\le1/3$, $R_e(E'_m)=md+N\bigl((2d3^i)_i,(3f-1)/2\bigr)$ if $f\ge1/3$, and

<a id="eq-finite"></a>

$$
N\bigl((d(1+2\cdot3^i))_i,f\bigr)\ \le\ \underline{R}_e(H'_m)\ \le\ R_e(H'_m)\ \le\ N\bigl((3d3^i)_i,f\bigr). \tag{31}
$$

*Proof.*

<a id="step-26"></a>

**26.** The number $N(c,t)$ counts the entries needed for mass $t$ from a list in which level $i$ has mass $1/m$ spread evenly over $c_i$ entries. The formulas for $E'_m$ restate step [23](#step-23), and the upper bound for $H'_m$ keeps basis products in order of $i$. For the lower bound let $K_j$, $j=2,3,4$, be diagonal at site $1$ with squared multiplier $1/(1+2\cdot3^i)$ at the flag $(i,j)$ and $3^i/(1+2\cdot3^i)$ at the flags $(i,a)$, $a\ne j$. These add up to $1$ over $j$ at every flag. On the cut $1j$ versus the rest, each of the three blocks in level $i$ of $K_jH'_m$ has the squared singular value $1/(3md(1+2\cdot3^i))$, with total multiplicity $d(1+2\cdot3^i)$. The three lists agree, and each has mass $1/3$. Lemma [2.2](#lem-meas) gives the left side of [(31)](#eq-finite).
∎

At error $1/10$ the values of $R_e(E'_m)$, the lower bound and the upper bound for $R_e(H'_m)$ are $(21,21,27)$ for $m=1$, $(230,231,320)$ for $m=2$ and $(2122,2143,3094)$ for $m=3$. These bounds do not separate the two costs at $m=1$, and at $m=2,3$ the certified difference is $1$ and $21$. At this error the content of Theorem [7.1](#thm-scales) is asymptotic.

## 8. A simpler example and related work

### 8.1. A simpler example with unequal dimensions

The following pair is a short extension of a three-party example from an earlier unpublished note. It already shows that spectra on all seven cuts can match while the approximation costs grow differently.

Let $n\ge2$ be even and $0<f<1$, where $f=1-e^2$ is the required squared fidelity. Put $p=\max(0,(3f-1)/2)$ and $q=(1-p)/3$. Parties $1,2,3$ hold a superposition of one product vector of weight $p$ and three branches of weight $q$ each, where a weight is a squared amplitude. A branch is a uniform entangled pair of size $n$ on one of the pairs $12$, $13$, $23$, with a fixed vector at the third site, and every pair occurs once. Different branches use orthogonal subspaces at every site. Party $4$ holds the four-valued branch label. For the comparison state keep the product vector of weight $p$, and replace the three branches by one product vector and two states $n^{-1/2}\sum_{i\le n}\lvert iii\rangle$, again on orthogonal subspaces with the label at party $4$. The local dimensions are $2n+2$ for parties $1,2,3$ and $4$ for party $4$.

<a id="prop-simple"></a>

**Proposition 8.1.**
The two states have equal squared Schmidt spectra on all seven cuts. The comparison state is approximated with squared error at most $1-f$ by at most two product terms. For the other state at least $n(f-p)/(1-p)$ terms are needed, which is $n/3$ at $f=0.99$.

*Proof.*

<a id="step-27"></a>

**27.** The cut between party $4$ and the rest has spectrum $p,q,q,q$ for both states. Every other cut splits parties $1,2,3$ into one site and two. In the first state the single site is entangled in two branches and not in the third. In the comparison state each of the two states $n^{-1/2}\sum_i\lvert iii\rangle$ contributes $n$ values $q/n$. So both spectra consist of $p$, $q$ and $2n$ values $q/n$. If $p=0$ omit it.

<a id="step-28"></a>

**28.** Keeping the two product vectors of the comparison state captures $p+q\ge f$. For the other state project onto the three branches, and for each use a cut that separates its pair. A tensor of rank at most $r$ leaves squared error at least $3q\max(0,1-r/n)$ by Lemma [2.1](#lem-trunc). If this is at most $1-f$ then $r\ge n(f-p)/(1-p)$.
∎

The mechanism is the one used for Theorem [1.2](#thm-main). Both arguments use orthogonal flagged branches, change the cut of low rank from branch to branch, and bound the cost from below by projecting or measuring the branches. Theorem [1.2](#thm-main) contributes no new lower-bound idea beyond this. It adds four equal growing local dimensions, maximally mixed one-party matrices, blocks in which all four parties are entangled, and exponents $1$ and $2$. Theorem [7.1](#thm-scales) adds independence of the error. In the simpler example party $4$ has bounded dimension, the one-party spectra of the other parties are not flat, and the states depend on $f$. More elaborate modifications of the simpler example might also give the stronger properties. We have not excluded this.
