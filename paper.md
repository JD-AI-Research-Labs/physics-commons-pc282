# Two local weights on the same pure state of qubits

## Result and relation to prior work

Consider the single-copy Bell experiment of [Physics Commons PC-282](https://openrsi.foundation/openrsi-physics/#commons/p/PC-282). Two possible models for the hidden response of a group lead to different conclusions. A **Svetlichny model** is a convex mixture of products of two group responses across a nontrivial bipartition. The partition may depend on the mixture term, and each group may respond jointly to all its inputs. An **NS2 model** requires each group response in each term to be nonsignaling among its members. Nonsignaling means that the output marginal on any subset is independent of the inputs on the complementary subset. The distinction matters even for observed data that are nonsignaling.

For a finite correlation table $P$ let $w_{\mathcal C}(P)$ be the largest $t$ in $[0,1]$ for which $P=tQ+(1-t)R$, where $Q$ is in the indicated class $\mathcal C$ and $R$ is a nonsignaling table. Denote the two weights by $w_{\mathrm{S2}}$ and $w_{\mathrm{NS2}}$. A pure state is genuinely multipartite entangled (GME) if it factors across no nontrivial bipartition.

[Li, Scholin and Zhang, arXiv:2612.27125v1](https://arxiv.org/abs/2612.27125) already give a negative answer to the universal question with arbitrary group responses. Their Theorem 2 gives the two weight conclusions below in a construction with one qubit and large local dimensions elsewhere. Their Corollary 11 gives Svetlichny models across **each** single-qubit cut of typical large pure qubit states. The additional property we establish for an all-qubit family is that the NS2 weight can be driven to zero while retaining a Svetlichny model across **one fixed** cut. We use their Lemma 8 as an external input.

**Theorem.** For every sufficiently large integer $n$ there is a pure GME state of $n$ qubits with all one-qubit marginals maximally mixed and the following two properties.

1. For every finite family of local POVMs the correlations have a Svetlichny model across the same cut $B\mid\text{rest}$. In particular $w_{\mathrm{S2}}=1$.
2. For every integer $M\ge2$ there is a finite family of single-qubit projective settings on this state giving a table $P_M$ with

$$
w_{\mathrm{NS2}}(P_M)
\le 2M(n-1)\sin^2\!\left(\frac{\pi}{4M}\right)
\le \frac{\pi^2(n-1)}{8M}.
\tag{1}
$$

Throughout, experiments have finitely many settings and outcomes at every site. The result concerns the infimum over such experiments. No single finite experiment with zero NS2 weight is asserted. The existence proof is probabilistic. It gives no claim for three parties or for a specific small number of qubits.

## 1. A phase recording parity

Take $m=n-3$, $D=2^m$. Use index qubits $I_1,\ldots,I_m$, a qubit $R$, a central qubit $C$ and Bob's qubit $B$. For $x\in\{0,1\}^m$ write $\pi(x)$ for its parity. Choose one $U_x\in SU(2)$ for each string. With $Z$ the Pauli matrix and $|+\rangle=(|0\rangle+|1\rangle)/\sqrt2$, set

$$
|\Psi_U\rangle=
\frac1{\sqrt{2D}}\sum_{x,r}
|x\rangle_I |r\rangle_R
Z^{\pi(x)\oplus r}|+\rangle_C\ U_x|r\rangle_B ,
\qquad r\in\{0,1\}.
\tag{2}
$$

Equivalently start the index qubits and $C$ in $|+\rangle$ and $RB$ in a Bell pair. Apply $U_x$ on Bob controlled by the index and a controlled $Z$ between $C$ and each of the $m+1$ bits $I_j,R$. These operations specify the shared state prepared before the test.

The terms are orthogonal with equal norm. Flipping just one bit of $x,r$ changes the $C$ state to its orthogonal partner. This kills the off-diagonal entries of the marginals of the index qubits and $R$. Parity is balanced and the two columns of $U_x$ are orthonormal, giving the maximally mixed marginals also for $C,B$.

## 2. A Bell pair on each edge

Use the tree with edges $RB,CR,CI_j$ for $1\le j\le m$. For any chosen edge, call the other $n-2$ observers helpers. There is a prescription for measuring the helpers such that every outcome string leaves the endpoints in a maximally entangled two-qubit state. The prescriptions below describe conditional states. Section 3 converts them into a single table of local measurements with independent choices of input and no communication.

- **Edge $RB$.** Read the index and $C$ in the computational basis. For outcomes $x,c$ the endpoints are proportional to $\sum_r(-1)^{cr}|r\rangle U_x|r\rangle$, a Bell pair up to local unitaries.
- **Edge $CR$.** Read the index. For label $x$, use Bob's basis $U_x|\pm\rangle$ where $|\pm\rangle=(|0\rangle\pm|1\rangle)/\sqrt2$. Both values of $r$ have equal overlap magnitude with either outcome. Their two $C$ states are orthogonal, so the two Schmidt coefficients are equal.
- **Edge $CI_j$.** Read the other index bits and $R$. Let $x^0,x^1$ be the two strings consistent with those outcomes and write $v_b=U_{x^b}|r\rangle$. Use a spin axis for Bob perpendicular to the Bloch vectors of both $v_0$ and $v_1$. Such an axis always exists, including for parallel or opposite vectors. Either outcome has squared overlap $1/2$ with both spinors. The two values of the endpoint bit give orthogonal states on $C$ with equal weights, again a Bell pair.

For each edge every complete helper history $h$ has probability $1/(2D)$ under its specified settings. All these statements hold for **every** choice of the unitaries. In particular (2) is GME. Any nontrivial cut crosses some tree edge, and contracting local bras at the helpers on a state that factors across the cut could only leave a product at the separated endpoints.

## 3. A finite Bell expression with no discarded trials

We use the chained-test argument of [Li, Scholin and Zhang, §4.2](https://arxiv.org/pdf/2612.27125), accounting explicitly for the helper settings. For each edge $e$ and each possible history $h$, preassign the helper inputs $y_e(h)$ from §2. Only Bob's helper input can vary with earlier helper outcomes. It depends only on the computational outcomes at the other helpers. **Every input used below is fixed in advance as a label in a finite measurement menu.** In an actual trial all parties can choose their settings independently.

For each $e,h$ choose Schmidt bases in which the conditional pair is $(|00\rangle+|11\rangle)/\sqrt2$. Assign the $2M$ binary observables

$$
A_\ell=Z\cos\theta_\ell+X\sin\theta_\ell,\qquad
\theta_\ell=\frac{\ell\pi}{2M},\quad 0\le \ell<2M
$$

alternately to the two endpoints, expressed in their respective Schmidt bases. Here $X$ is the other real off-diagonal Pauli matrix. Compare every consecutive pair, counting a loss for disagreement. In the comparison of the last and first, count a loss for agreement. For a deterministic assignment at least one of the $2M$ comparisons loses. For the conditional quantum state every comparison loses with probability $\sin^2(\pi/(4M))$ since the correlation is the cosine of the angle difference.

For each edge define $I_e(P)$ to be the sum over histories and comparisons of

$$
P\big(\text{helper outputs }h,\ \text{endpoint loss}
\mid y_e(h),\ \text{the two assigned endpoint inputs for this comparison}\big).
$$

This is a nonnegative linear expression in the **joint** probabilities. The history in a summand is part of the event. There is no conditioning of the experimental data on success or assumption that the endpoints learn which helper outcomes occurred.

To bound it, consider a single product term of an NS2 model on a cut crossed by $e$. For fixed $h$ and helper inputs $y_e(h)$ the probability $p_h$ of the helper outputs is independent of the two endpoint inputs by nonsignaling within the groups. Given those outputs with $p_h>0$, the endpoints have product responses since each is on a different side. The ordinary local chain bound thus contributes at least $p_h$ after summing over comparisons.

Crucially $\sum_h p_h=1$ even though different histories can select different helper inputs. For $RB$ all helper inputs are fixed. In the other two cases fix the string $h_0$ of computational helper outputs and sum over Bob's two outcomes at the specified basis for $h_0$. This gives the marginal probability of $h_0$, independent of Bob's setting by nonsignaling. The computational helper inputs are the same for every $h_0$, so the remaining sum equals one. This step uses the internal nonsignaling condition on each hidden term.

Every cut crosses an edge. Nonnegativity on the other edges and convexity give $\sum_e I_e(Q)\ge1$ for every NS2 table $Q$, so $w_{\mathrm{NS2}}(P)\le\sum_e I_e(P)$. On (2) the sum for each edge is $2M\sin^2(\pi/(4M))$, proving (1).

## 4. A fixed-cut model for all finite measurements

Now take the $U_x$ independently Haar distributed on $SU(2)$. We show that with probability tending to one the same state (2) admits the model required by part 1.

### 4.1. Input from the earlier work

Treat all sites other than $B$ as one group, Alice. Her possible measurements are products of local POVMs. Refine every effect locally into rank-one effects, with zero effects allowed as padding. Coarse graining preserves a fixed-cut model. For any one of Alice's product settings $a$, outcome $j$ has probability $p_{aj}$ and, if positive, prepares a pure state of Bloch vector $u_{aj}$ on $B$. Write

$$
\mu_a=\sum_j p_{aj}\delta_{u_{aj}}.
$$

All these probability measures have common mean zero by Bob's maximally mixed marginal. Write a rank-one effect of Bob's setting $b$ as $\nu_{bk}(1-v_{bk}\cdot\sigma)$, with $\sigma$ the vector of Pauli matrices, $|v_{bk}|=1$, $\sum_k\nu_{bk}=1$ and $\sum_k\nu_{bk}v_{bk}=0$. The joint table is

$$
P(j,k\mid a,b)=p_{aj}\nu_{bk}(1-u_{aj}\cdot v_{bk}).
$$

We invoke [Li, Scholin and Zhang, Lemma 8 and Appendix E](https://arxiv.org/pdf/2612.27125). For this table there is a fixed weak neighborhood of uniform measure on the sphere such that membership of all $\mu_a$ in it, together with a common mean, suffices for bipartite Bell locality for any finite menu. Alice's local response in that bipartite model is a joint response of the $m+2$ sites, as allowed in PC-282. We use the lemma as stated in the preprint, with no requirement of internal nonsignaling for that response.

It remains to show uniformity over all products of rank-one POVMs for our state family. It suffices to control the integrals of finitely many fixed real Lipschitz functions $f$ on the unit sphere to within a fixed tolerance $\delta>0$ of their uniform averages. This follows from the definition of the weak topology and uniform Lipschitz approximation of continuous functions on a compact metric space.

### 4.2. Fixed settings and stability

For one product setting let $w_j\in\mathbb C^2$ be the unnormalized spinor on Bob's side obtained by contracting the rank-one measurement bras with (2). Write

$$
F_f=\int f\,d\mu_a=\sum_j \|w_j\|^2 f(u(w_j)),
$$

with the term at zero defined to vanish. Rotating all $U_x$ on the left by the same element of $SU(2)$ preserves their joint law and rotates every spinor on Bob. Thus the mean of $\mu_a$ over the unitaries is rotation invariant, hence uniform.

As in Appendix F of the preprint, $F_f$ is Lipschitz in the direct sum of spinors with a constant independent of outcome count. Indeed the change of a single term for spinors $w,w'$ is at most

$$
(\|f\|_\infty+4\,\operatorname{Lip}(f))
(\|w\|+\|w'\|)\|w-w'\|.
$$

First account for the difference of squared norms. The smaller squared norm multiplies the remaining change of direction. For nonzero spinors the distance of the normalized vectors is bounded by $2\|w-w'\|/\min(\|w\|,\|w'\|)$, and the Bloch map on normalized vectors is $2$-Lipschitz. The zero case follows directly. Sum using Cauchy–Schwarz and $\sum_j\|w_j\|^2=1$. Denote the resulting constant by $L_f$.

The measurement bras at each site form the rows of an isometry since the effects sum to identity. The tensor product of these isometries, with identity at Bob, maps the state to the direct sum of spinors. In particular $F_f$ is $L_f$-Lipschitz in the state vector. For two products of measurement isometries on the same state the difference of $F_f$ is at most $L_f$ times the sum of their sitewise operator norm differences, by telescoping.

### 4.3. Concentration for the controlled rotations

Identify $U_x$ with its first column $z_x\in S^3\subset\mathbb C^2$. The second column is $(-\overline{z_{x,2}},\overline{z_{x,1}})^T$, and the $z_x$ are independent uniform sphere points. Orthonormality of the labels $x,r$ in (2) gives the exact identity

$$
\|\Psi_U-\Psi_{U'}\|^2
=\frac1D\sum_x\|z_x-z_x'\|^2.
$$

Thus on the product of $D$ unit three-spheres with its product Riemannian metric the Lipschitz constant is at most $l=L_f/\sqrt D$.

For clarity a variance estimate suffices to obtain the needed exponential tail. The unit three-sphere satisfies $\operatorname{Var} H\le\frac13\mathbb E|\nabla H|^2$ by its first nonconstant spherical harmonic eigenvalue $3$ (the eigenvalues are $k(k+2)$). This inequality holds on the product by summing conditional variances over independent coordinates, and extends to Lipschitz functions by approximation. For a centered $l$-Lipschitz function $G$, let $Z(t)=\mathbb E e^{tG}$. Applying the inequality to $e^{tG/2}$ gives

$$
(1-t^2 l^2/12) Z(t)\le Z(t/2)^2.
$$

For $|t|l\le1$, iterate and use $-\log(1-y)\le2y$ for $0\le y\le1/12$. The geometric sum yields $\log Z(t)\le t^2l^2/3$, using $\log Z(t/2^j)=O(4^{-j})$ by centering. At $t=\pm1/l$ this implies

$$
\Pr\big(|F_f-\mathbb E F_f|>\delta/2\big)
\le 2\exp\!\left(\tfrac13-\frac{\delta\sqrt D}{2L_f}\right)
\tag{3}
$$

for any fixed product setting and $L_f>0$. Constant tests need no estimate.

### 4.4. Simultaneous control of all products

A qubit rank-one POVM with fixed projector directions and variable nonnegative weights satisfying completeness forms a bounded polytope in the weights. Every extreme point has at most four nonzero weights by real dimension four of the Hermitian matrices. For fixed directions $F_f$ is linear in the weights at any one site, because they only scale the corresponding conditional probabilities. Decomposing each site's weights into extreme points gives a convex combination of values for products with at most four outcomes per site. This reduction works separately for each test function.

Pad with zeros. Each local isometry now belongs to the compact set of complex $4\times2$ isometries. In operator norm this set admits an $\varepsilon$-net of size at most $(c/\varepsilon)^{16}$ for $0<\varepsilon<1$ by Euclidean packing in its ambient real space, using the Frobenius norm. Let $s=m+2$ and $L$ be the maximum of one and all $L_f$. Take $\varepsilon=\min(1/2,\delta/(2sL))$. On a product of nets, apply (3) and a union bound over the finitely many test functions and at most $(c/\varepsilon)^{16s}$ product settings. The failure probability is at most

$$
\exp\!\big(O(s\log s)-c'\sqrt{2^m}\big)
$$

for a constant $c'>0$ independent of $m$. It tends to zero. The measurement stability estimate adds at most $\delta/2$ in passing from the nets to all settings. The extreme-point reduction then covers arbitrary finite numbers of local outcomes.

For all sufficiently large $m$ one can therefore fix a single choice of the unitaries satisfying the locality criterion for every finite experiment. Sections 2–3 apply to that very choice. This proves the theorem.

## Scope of verification

The external mathematical input specific to Bell locality is Lemma 8 of the cited preprint. The computational check concerns the conditional Bell pairs, the finite chained expression and the isometry of the controlled family. A sampled finite state need not satisfy the all-measurement locality conclusion. That conclusion follows from the asymptotic argument and the cited lemma.
