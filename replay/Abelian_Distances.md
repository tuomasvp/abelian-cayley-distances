# Distances in random abelian Cayley graphs

## One entropy minimum for typical distance and diameter

Research draft · 22 December 2026

### Abstract

For a finite abelian group $G$ of order $n$, let $k$ independent uniform elements generate a random Cayley graph. Suppose $k\to\infty$, $k=O(\log n)$ and $k-d(G)\to\infty$, where $d(G)$ is the least number of generators. We give a deterministic variational formula for both the typical distance and the diameter, with relative error tending to zero in probability, for the directed and undirected metrics. In particular the ratio of the two statistics tends to one in probability, defining the ratio arbitrarily off the generation event. The formula imposes one entropy constraint for each quotient $G/qG$. In the regime $k=o(\log n)$ and $k-d(G)\asymp k$ it gives respectively $k n^{1/k}/e$ and $k n^{1/k}/(2e)$. These statements answer Conjecture 1 and the accompanying diameter question in §8 of Hermon and Olesker-Taylor [1].

The main steps are an exact uniformity construction for the nearly saturated quotient constraints, a Fourier estimate giving exponentially small uncovered proportion with high probability, and an amplification argument using random roots and integer carries. The last step works even when discarding a fixed number of generators would change the principal distance scale. All arguments below are unconditional. This is a proof draft, with no claim of historical priority.

## 1. Statement

Use natural logarithms and Shannon entropy $H$. Write $G$ additively. Let $Z_1,\ldots,Z_k$ be independent uniform elements of $G$, sampled with replacement. Put
$$
 Zv=\sum_{i=1}^k v_i Z_i,\qquad
 A_q=|G/qG|,\quad A_0=n,\qquad
 B=n^{1/k},\qquad s=k-d(G).
$$
Take $\mathcal A=\mathbb Z_{\ge0}$ for directed edges $x\mapsto x+Z_i$, and $\mathcal A=\mathbb Z$ for undirected edges. A ball of radius $r$ around zero is the image of the vectors in $\mathcal A^k$ of $\ell^1$ norm at most $r$. Write $D_Z(\beta)$ for the least radius containing at least $\beta n$ vertices, with value infinity if necessary. By translation invariance $D_Z(1)$ is the diameter.

For $q=0$ interpret reduction modulo $q$ as the identity. Define
$$
 a=a(G,k,\mathcal A)=
 \inf_X\left\{\mathbb E|X|:\ X\in\mathcal A,\
 H(X\bmod q)\ge h_q:=\frac1k\log A_q
 \quad(q=0,1,2,\ldots)\right\}.
 \tag{1}
$$
The infimum is over single-coordinate probability distributions of finite first moment. The same distribution must satisfy all the inequalities. For $q>0$ the constraint for $\gcd(q,\exp G)$ implies that for $q$. In fact this is a finite-dimensional minimum whenever $k\ge d(G)$. Write $E=\exp G$, the least positive integer annihilating the group. Replacing each coefficient by a least-cost representative of its residue modulo $E$ in $\mathcal A$ preserves the constraint for every divisor of $E$. The constraint for $E$ implies that at zero since $A_E=n$. This reduction never raises the mean cost. A uniform residue modulo $E$ is feasible since $A_q\le q^k$ for every divisor $q$ of $E$. Compactness and entropy continuity on the resulting finite simplex prove attainment.

**Theorem 1 [PROVED].** Along every sequence with $n\to\infty$,
$$
 k\to\infty,\qquad k=O(\log n),\qquad s\to\infty,
 \tag{2}
$$
for each fixed $0<\beta\le1$ in either metric,
$$
                    D_Z(\beta)/(ka)\ \longrightarrow\ 1
                 \quad\text{in probability}.
 \tag{3}
$$
In particular this holds jointly for typical distances and diameter. A uniform vertex has distance $(1+o_{\Pr}(1))ka$ from zero. More precisely, for each fixed $\xi>0$, the fraction of vertices whose distance from zero lies outside $[(1-\xi)ka,(1+\xi)ka]$ tends to zero in probability over generator lists. The deterministic lower bound below holds for every list of generators.

**Theorem 2 [PROVED].** If also $k=o(\log n)$ and $s\asymp k$, then
$$
 a\sim B/e \quad\text{for directed distance},\qquad
 a\sim B/(2e) \quad\text{for undirected distance}.
 \tag{4}
$$
Both conclusions in (3) and (4) hold for uniform samples without replacement, also excluding zero, because the probability of a zero or repeated generator in the original sample is $O(k^2/n)=o(1)$.

### Organization

The mean cost of an independent coordinate is the natural scale because entropy is subadditive. The reverse inequality is harder. Random generators send different coefficient vectors to the same point at rates controlled by the common divisors of their differences. At a nearly saturated quotient, even a small marginal bias can obstruct an exponentially accurate estimate. We obtain exact uniformity there. We then reserve finitely many coordinates, keeping most of their entropy, to turn the exponentially small unresolved fraction into full coverage.

## 2. Arithmetic of the constraints

By the invariant factor decomposition, pad with trivial cyclic factors to write $G=\bigoplus_{i=1}^k\mathbb Z/m_i\mathbb Z$ for all sufficiently large $k$, with at least $s$ entries equal to one. For $q\ge1$ put
$$
 \delta_q=\log q-h_q,\qquad b_q=\log B-h_q .
$$
We will use
$$
 A_q=\prod_i\gcd(q,m_i),\quad
 \delta_q\ge(s/k)\log q,\quad b_q\ge0,\quad
 A_u A_v=A_{\gcd(u,v)} A_{\operatorname{lcm}(u,v)} .
 \tag{5}
$$
The last identity follows by ordering the two valuations at each prime. The function $\delta$ is additive over relatively prime factors, nondecreasing under divisibility, and satisfies $\delta_{\operatorname{lcm}(u,v)}\le\delta_u+\delta_v$. Also $q\le B e^{\delta_q}$.

**Lemma 3 [PROVED] (a feasible comparison law).** There is an absolute $C$ and a nonnegative law of mean at most $CB$ meeting (1). Its surplus in entropy is at least $\delta_q/2$ for $2\le q\le2B$, and at least an absolute positive constant for $q>2B$ and $q=0$.

*Proof.* Let $L$ be the least common multiple of the integers $2\le q\le2B$ with $\delta_q<q/(16B)$, taking $L=1$ if none. Select the largest such integer $q_1$, then successively the largest not yet dividing the running least common multiple. If $r$ integers are selected and $u=q_1/B\le2$, then
$$
   q_1 2^{r-1}\le L\le B\exp(ru/16).
$$
The first bound uses strict divisibility and the second uses (5). Thus $r(\log 2-u/16)\le\log(2/u)$ and $ru$ is absolutely bounded. In particular $L=O(B)$. Take the uniform law on an interval starting at zero of length the smallest multiple of $L$ at least $64B$. Its residues are exactly uniform for the selected divisors and those they cover. For every other $2\le q\le2B$, its maximal residue probability is at most $1/q+1/(64B)$, so its entropy deficit from $\log q$ is at most $q/(64B)\le\delta_q/2$. For $q>2B$ that atom bound is at most $(1/2+1/64)/B$, and the unreduced law has even smaller maximum. This proves the claim. $\square$

Consequently $a\le CB$. Also $a\ge cB$ with $c>0$ depending only on the implicit constant in (2). Indeed, $B$ is bounded away from one and $H(X)\ge\log B$. For $v=\mathbb E|X|$ the Gibbs inequality gives for any $t>0$
$$
 H(X)\le tv+\log\sum_{j\in\mathcal A} e^{-t|j|}.
 \tag{6}
$$
This upper bound tends to zero as $v\downarrow0$ on taking $t=1/\sqrt v$. For $v\ge1$ it is at most $\log v+O(1)$ on taking $t=1/v$.

**Lemma 4 [PROVED] (deterministic converse).** For fixed $\beta>0$ any ball with at least $\beta n$ vertices has radius at least $ka-o(kB)$.

*Proof.* Choose one representative vector per vertex of the ball and take a uniform one, $V$. Put $X=V_I$ for an independent uniform index $I$. If the radius is $r$, $\mathbb E|X|\le r/k$. In $G/qG$ the image of $ZV$ has maximum probability at most $1/(\beta A_q)$ since each coset has $n/A_q$ elements. The image is a function of $V\bmod q$. Entropy subadditivity and concavity imply
$$
 k H(X\bmod q)\ge H(V\bmod q)\ge\log A_q+\log\beta .
$$
For $q=1$ the constraint is automatic. Otherwise the least entropy surplus of Lemma 3 is at least $c_1s/k$ for an absolute $c_1>0$, by (5). Mix the law of $X$ with the law in that lemma with probability $|\log\beta|/(c_1s+|\log\beta|)$. Concavity gives feasibility with added mean cost at most $O_\beta(B/s)=o(B)$. $\square$

## 3. Exact treatment of nearly saturated quotients

For $0<\tau<1/4$ let
$$
 \mathcal Q(\tau)=\{q\ge2:\delta_q\le\tau\},\qquad
 Q(\tau)=\operatorname{lcm}\mathcal Q(\tau),\qquad W(\tau)=\delta_{Q(\tau)} .
$$
Use $Q=1$ for an empty family. Each member is at most $B e^\tau<2B$. The property we need is uniformity modulo every member separately. Uniformity modulo their least common multiple can be much more expensive.

**Lemma 5 [PROVED] (cover by divisors).** For each $0<\eta<1/4$ there is $M=M(\eta)$ such that if $W(\tau)\ge M\tau$, then $\mathcal Q(\tau)$ is covered by divisors of $Q(\tau)$ of total length at most $\eta B$. Explicitly, there are integers $d_i$ with $\sum_i d_i\le\eta B$ such that each $q\in\mathcal Q(\tau)$ divides some $d_i$.

*Proof.* Write $Q=\prod_{i=1}^v p_i^{e_i}$ with the distinct primes ordered so $w_i=\delta_{p_i^{e_i}}$ is nonincreasing. Then $\sum w_i=W$ and $0\le w_i\le\tau$, since some member contains each top power. For a member $q$, call index $i$ omitted if $p_i^{e_i}\nmid q$. The nonomitted indices have total weight at most $\tau$ by (5). Put $m_0=\lfloor W/(4\tau)\rfloor$ and take $M\ge16$. There must be a prefix of length $m\ge m_0$ with at least $m/2$ omitted indices. Indeed, writing $O_m$ for the number omitted through $m$ and $w_{v+1}=0$, otherwise the omitted weight would be
$$
 \sum_{m=1}^v (w_m-w_{m+1})O_m
 \le m_0\tau+W/2\le3W/4<W-\tau.
$$
For every such prefix length and each subset $J$ of its indices of size $\lceil m/2\rceil$, use the divisor $Q/\prod_{i\in J}p_i$. These divisors cover the family. Distinct primes have product at least the factorial of their number, whence the total length is at most
$$
 B e^W \sum_{m\ge m_0}\frac{2^m}{\lceil m/2\rceil!}
 \le B\sum_{m\ge m_0}\frac{e^{m+1}2^m}{\lceil m/2\rceil!}.
 \tag{7}
$$
Here $W\le m_0+1$ because $4\tau\le1$. This last series has a vanishing tail as $M$ increases. $\square$

For such a cover, adding independent uniforms of lengths $d_i$ (intervals starting at zero) makes every required residue uniform and costs at most $\eta B$ even pointwise. The same holds for $Q\le\eta B$ by using just one interval.

**Lemma 6 [PROVED] (a bounded law with a gap).** Fix $\epsilon>0$. There are positive constants $C_\epsilon,\gamma_\epsilon$ independent of $G,k$ and a threshold $0<\tau<1/4$ bounded below by a positive constant depending on $\epsilon$, such that there is a law $P$ on $\mathcal A$ with
$$
 \begin{aligned}
 \operatorname{supp}P&\subseteq[-C_\epsilon B,C_\epsilon B],\qquad
 \mathbb E_P|X|\le a+\epsilon B,\qquad
 \max_x P(x)\le C_\epsilon/B,\\
 P\bmod q&=\mathrm{Unif}(\mathbb Z/q\mathbb Z)
                           \quad(q\in\mathcal Q(\tau)),\\
 H(P\bmod q)&\ge h_q+\gamma_\epsilon
                           \quad(q\ge2,\ q\notin\mathcal Q(\tau),\ \text{or }q=0).
 \end{aligned}
 \tag{8}
$$

*Proof.* Take a feasible $X$ of cost at most $a+\eta B$, with $0<\eta<\min(1/8,\epsilon/30)$. Introduce independent noise $V$, a mixture of uniforms on intervals starting at zero of lengths $\lceil\eta B\rceil$ and $\lceil8B\rceil$, with respective probabilities $1-\eta,\eta$. Its maximum value is at most $8B$ and its mean is at most $9\eta B$.

For $2\le q\le 2B$ the second interval puts probability at least $1/(2q)$ on every residue. Thus $V\bmod q$ contains the uniform law with mixture weight $\eta/2$. Entropy cannot decrease under convolution by independent noise, by concavity applied to translates. Consequently
$$
 H((X+V)\bmod q)\ge h_q+(\eta/2)\delta_q .
 \tag{9}
$$
For $q>2B$ and $q=0$, the long uniform interval alone has maximal atom at most $5/(8B)$ after reduction. Conditional on drawing that interval the entropy after addition is at least $\log B+\log(8/5)$. Conditional on the other interval it is at least $h_q$. This gives a surplus $\eta\log(8/5)$.

Here are two uniform continuity facts for this smoothing. At $2\le q\le2B$ the smoothed probabilities multiplied by $q$ lie between $\eta/2$ and $1+2/\eta$. Therefore the difference of the two smoothed entropies for two input laws of total variation distance $u$ is at most $C_\eta u$. Apply the bounded derivative of $x\log x$ on this interval to their deficits from $\log q$. At $q>2B$ or $q=0$ the difference tends to zero uniformly with $u$ if the input costs are bounded by $(C+3)B$, with $C$ from Lemma 3. To verify this, for an output $Y$ before reduction let $p$ be its reduced law. Then $Bp(y)\le1+1/\eta$ and
$$
 \Pr\{-\log(Bp(Y\bmod q))>t\}\le C'_\eta e^{-t/2},\qquad t\ge0 .
$$
Indeed $|Y|\le B e^{t/2}$ leaves at most $2Be^{t/2}+1$ residues and the complement is bounded by Markov. Clip $-\log(Bp)$ above at $T$. The clipped sum for entropy minus $\log B$ has error at most $2C'_\eta e^{-T/2}$ by integration, and its change is at most $2(T+2+|\log(1+1/\eta)|)u$ by the scalar derivative bound for $x\min(T,-\log(Bx))$. This proves the assertion.

Fix $M=M(\eta)$ from Lemma 5. Choose a finite decreasing sequence of positive thresholds
$$
 \tau_0>\tau_1>\cdots>\tau_J,\qquad
 \tau_0<\min(1/4,(\log 2)/M),\qquad 2^J>2/\eta .
$$
At each step choose $\tau_{j+1}$ so small that $u_j=\sqrt{M\tau_{j+1}/2}$ satisfies $4u_j\le\eta$ and $2C_\eta u_j\le\eta\tau_j/4$. Also require that the second continuity estimate at distance at most $2u_j$ be at most $\eta\log(8/5)/2$. These are finitely many choices made independently of the group.

If any threshold satisfies $W(\tau)\ge M\tau$ or $Q(\tau)\le\eta B$, use that threshold and the independent uniform intervals following Lemma 5. Otherwise all $Q_j=Q(\tau_j)$ satisfy
$$
           \eta B<Q_j\le B e^{W(\tau_j)}<2B.
$$
Since $Q_{j+1}\mid Q_j$, some adjacent pair coincides, say $Q_j=Q_{j+1}=Q$. Choose $\tau=\tau_j$. In this case $W(\tau_j)=W(\tau_{j+1})< M\tau_{j+1}$.

In either case first truncate $X$ by replacing it with zero when $|X|>KB$, for a sufficiently large fixed $K$. This costs total variation at most $v=(C+1)/K$ by Markov. Denote the truncated variable by $X_0$.

* In the independent-interval case add the indicated independent uniforms to $X_0+V$. This preserves the uniformity they impose and cannot decrease any entropy of $X_0+V$.
* In the adjacent-pair case, the law of $X\bmod Q$ has relative entropy from uniform at most $W(\tau_j)$ by feasibility. Pinsker gives total variation at most $u_j$. Couple $X_0\bmod Q$ to a uniform residue with mismatch probability at most $u_j+v$, and add the least nonnegative correction giving that residue. This changes $X_0$ by at most $Q<2B$ and increases the mean cost by at most $2B(u_j+v)$. The corrected law is uniform on every required quotient. Finally add the independent $V$.

Choose $K$ so that $2v\le\min_{j<J}u_j$ and the continuity losses at distance $v$ are at most $\eta\tau_J/4$ for small moduli and $\eta\log(8/5)/2$ for the others. In the second case the input to the smoothing is within $u_j+2v\le2u_j$ of $X$ in total variation. In the first case compare just $X_0$ with $X$ before the final independent additions. All input costs are at most $(C+3)B$. The entropy surpluses in (9) and the large-modulus case now give a fixed positive gap at every noncritical modulus. The mean is at most $a+12\eta B$. The support and point mass bounds follow from the truncation, bounded corrections, and the short and long uniform intervals. $\square$

## 4. Exponentially small uncovered fraction

The next estimate reserves finitely many generators for the proof of diameter. The rate in the exponential must be independent of all reservation parameters.

**Lemma 7 [PROVED].** Fix $\epsilon>0$. There is $c_\epsilon>0$ such that for any fixed positive integers $T,D$ and any fixed $0<\rho\le1$, the set
$$
 \mathcal B=\{v\in\mathcal A^k:\ \|v\|_1\le k(a+2\epsilon B),\
            v_i\in D^2\mathbb Z\cap[0,\rho B]\ (1\le i\le T)\}
 \tag{10}
$$
satisfies
$$
       \Pr_Z\{|Z\mathcal B|\ge(1-e^{-c_\epsilon k})n\}\to1 .
 \tag{11}
$$
The probability of exceptional generator lists is only claimed to be $o(1)$.

*Proof.* Take the law $P$ of Lemma 6 with parameter $\epsilon$. Draw the last $k-T$ coordinates independently from $P$ and the first $T$ uniformly and independently from the reserved set of values in (10). This defines a product law $\pi$. All coordinates lie in $[-CB,CB]$ with $C\ge2$ depending only on $\epsilon$, enlarging constants from Lemma 6. The mean norm is at most $k(a+\epsilon B)+TB$. The probability of exceeding the norm bound in (10) is $\exp(-\Omega_\epsilon(k))$ by the bounded-variable exponential inequality, for sufficiently large $k$ depending on $T$.

### 4.1. Counting relevant moduli

Use moduli $2\le q\le 2CB$ and $q=0$, setting $m_q=\min(q,B)$ for positive $q$ and $m_0=B$. Put
$$
         u_q=\log m_q-h_q\ge0.
$$
For each fixed $c>0$,
$$
          \sum_q e^{-cku_q}=O_{C,c}(1).
 \tag{12}
$$
Indeed, for $q\le B$ the sum is at most $\sum_{q\ge2}q^{-cs}=o(1)$. For $B<q\le2CB$, $u_q=b_q$. Among those with $u_q\le l$, any two satisfy
$$
       \gcd(q,q')^k\ge A_q A_{q'}/n\ge n e^{-2kl}
$$
by (5). Fix one such $q'$ if the set is nonempty. The numerator and denominator of $q/q'$ in lowest terms are at most $2Ce^{2l}$. Thus there are at most $(2Ce^{2l})^2$ choices. Grouping by $j\le u_q<j+1$, $j\ge0$, proves (12), with one more term for zero. No bound on how fast $B$ can diverge is used here.

### 4.2. A simultaneous restriction on the coefficients

For a coordinate $X$ of law $P$ write $P_q$ for its residue law. It has at most $C_1m_q$ possible atoms, each at most $C_1/m_q$, with $C_1$ depending only on $\epsilon$, by counting representatives in the support interval. The random variable
$$
             I_q=-\log P_q(X\bmod q)
$$
therefore satisfies $I_q-\log m_q\ge-\log C_1$ and
$\Pr\{I_q-\log m_q>v\}\le C_1e^{-v}$ for $v\ge0$. At each noncritical modulus, including zero, its mean is at least $h_q+\gamma_\epsilon$.

There is $c_2>0$ depending only on $\epsilon$ such that, except on probability $\exp(-\Omega_\epsilon(k))$, simultaneously at every noncritical modulus in (12),
$$
       \sum_{i>T} I_q(X_i)\ge(k-T)\big(h_q+c_2(1+u_q)\big).
 \tag{13}
$$
To see this, choose a fixed $U$ so large that $u-\log C_1\ge(1+u)/2$ for $u\ge U$. These moduli need no probability bound. For $u_q<U$ take $c_2\le\min(1/2,\gamma_\epsilon/(2(1+U)))$. Each lower deviation costs $\exp(-\Omega_\epsilon(k))$ uniformly. For instance, clip $I_q-\log m_q$ above at a fixed constant so its mean loss is at most $\gamma_\epsilon/4$ by the displayed tail, and use Hoeffding's inequality. For $q\le B$ and $u_q<U$ there are at most $\exp(kU/s)=e^{o(k)}$ choices by (5), and for $q>B$ the preceding counting argument gives only boundedly many. This proves (13).

Condition $\pi$ on (13) and the norm bound, an event of probability $1-\alpha$ with $\alpha\le e^{-c_3 k}$, where $c_3>0$ depends only on $\epsilon$. Call the conditioned law $\nu$. For a reserved coordinate the maximum residue atom is at most $C_{D,\rho}/m_q$. Indeed the number of possible values is greater than or equal to $\rho B/D^2$, and the number mapping to a specified residue is at most $1+\rho B/q$ for positive $q$. The same bound with numerator one applies at zero. Thus, for any residue vector having a preimage in the conditioning event, (13) applied to that preimage gives
$$
 \begin{aligned}
 \nu_q(\text{vector})&\le
 \frac{(C_{D,\rho}/m_q)^T}{1-\alpha}
       \exp\big(-(k-T)(h_q+c_2(1+u_q))\big),\\
 A_q\|\nu_q\|_\infty &\le e^{-c_4 k(1+u_q)}
 \end{aligned}
 \tag{14}
$$
for noncritical moduli, with $c_4>0$ depending only on $\epsilon$ for large $k$. The factor from the reserved coordinates after canceling $A_q$ is $C_{D,\rho}^T e^{-Tu_q}$. In particular no factor $B^T$ remains.

### 4.3. Fourier splitting by character order

For a fixed $Z$ let $\omega_Z$ be the law of $Zv$ for $v\sim\nu$. With characters of modulus one, finite Fourier orthogonality gives
$$
 n\sum_{y\in G}(\omega_Z(y)-1/n)^2
    =\sum_{\chi\ne1}\left|\mathbb E_\nu\chi(Zv)\right|^2 .
 \tag{15}
$$
For a character of exact order $q$, averaging its summand over $Z$ gives $\Pr_{v,v'\sim\nu}(v\equiv v'\bmod q)$ for independent copies, since the $\chi(Z_i)$ are independent uniform $q$th roots of unity. This is at most $\|\nu_q\|_\infty$. At most $A_q$ characters have order dividing $q$ by (5) or duality of $G/qG$. For all orders above $2CB$ the coincidence event is just $v=v'$, so their combined cost is at most $n\|\nu_0\|_\infty$. Equations (12) and (14) bound the expected contribution of all noncritical orders by $O_\epsilon(e^{-c_4k})$.

For critical orders use a different estimate. With probability $1-o(1)$ the last $k-T$ generators generate $G$. Indeed a proper subgroup is annihilated by a character of prime order, and the union bound is at most $\sum_{p\ \mathrm{prime}}p^{d(G)-(k-T)}=o(1)$. On this event the unconditioned output for $\pi$ is exactly uniform in $G/qG$ for each critical $q$, by (8) and surjectivity. After conditioning, each atom in that quotient is at most $1/((1-\alpha)A_q)$. Hence its chi-square divergence from uniform is at most $\alpha/(1-\alpha)$. By (15) on the quotient this bounds the contribution of **all** nontrivial characters of order dividing $q$. There are at most $\exp(\tau k/s)=e^{o(k)}$ critical moduli. Their combined contribution is exponentially small, even after possible overcounting.

By Markov's inequality for the noncritical contribution and the high-probability generation event for the rest, the left side of (15) is at most $e^{-c_\epsilon k}$ with probability tending to one for a sufficiently small $c_\epsilon>0$ independent of $T,D,\rho$. Each unvisited point contributes $1/n$ to this quantity. For example, take $c_\epsilon=\min(c_3,c_4)/4$. Eventually the critical contribution on generation is at most $e^{-2c_\epsilon k}$, and the exceptional probability in (11) is at most
$$
 O_\epsilon(e^{-(c_4-c_\epsilon)k})+O(2^{T-s}).
$$
This follows by bounding the prime sum by the sum over all integers from two onward. It proves (11). $\square$

## 5. From almost all points to every point

This step cannot simply throw away $T$ generators. Even the ratio $n^{1/(k-T)}/n^{1/k}$ can diverge. We preserve the law of all $k$ generators.

**Lemma 8 [PROVED] (amplification).** Suppose $C=C(G,k)\le C_*$, $B=n^{1/k}$ and $k\to\infty$. Suppose the assertion (11) holds with radius $CkB$ in (10), at a rate $c>0$ independent of the fixed parameters $T,D,\rho$. Then for every $\epsilon>0$ the diameter is at most $(C+\epsilon)kB$ with probability tending to one, in the chosen metric.

*Proof.* Write $A$ for the restricted coefficient set, $S=ZA$, and call $Z$ good when $|S|\ge (1-e^{-ck})n$. Fix a small $\eta>0$. Use the correction set $F$ of vectors whose first $T$ coordinates are in $D^2\mathbb Z\cap[0,\rho B]$ and whose other coordinates are integers in $[0,\eta B]$. For every good $Z$,
$$
                       |ZF|\ge n e^{-C_\eta k},
 \tag{16}
$$
where $C_\eta$ depends only on $\eta,C_*$. Indeed partition each nonreserved coordinate of $A$ into consecutive intervals of integer width $l=\lfloor\eta B\rfloor+1$ indexed by $\lfloor v_i/l\rfloor$. Subtract the lower endpoint, including for negative coordinates. The absolute sum of the indices is at most $(C_*/\eta+1)k$. Thus $A$ lies in at most $2^k\binom{k+\lfloor(C_*/\eta+1)k\rfloor}{k}$ translates of $F$, and (16) follows since $|S|>n/2$ for large $k$.

Choose $T$ so $cT>C_\eta+1$. The argument will produce a generator tuple $Z'$ with the original law and $T$ uniform shifts $V_i$ of $S$. We first give the construction for $B\ge1/\rho$.

**A random root.** Conditional on good $Z$, let $b$ be uniform on
$$
 \mathcal R_Z=\{b\in\{0,\ldots,D-1\}^k:\ b_1=\cdots=b_T=0,\ Zb\in DG\}.
$$
This set contains zero. Given $b$, draw $Y$ uniformly among the solutions of $DY=Zb$. No invertibility of $D$ in $G$ is necessary. The law of $(b,Y)$ depends only on nonreserved columns. Independently draw $X$ uniformly on $G$. Since $S+S=G$, choose deterministically for every $x$ a vector $h(x)\in A+A$ with $Zh(x)=Dx$. Use coordinatewise integer division to write
$$
          h(X)+b=Dw+b',\qquad 0\le b'_j<D,\qquad
          Y'=X+Y-Zw .
 \tag{17}
$$
Conditional on $X,Z$, adding $h(X)$ modulo $D$ permutes $\mathcal R_Z$. Its first $T$ entries vanish modulo $D$ and its image under $Z$ is in $DG$. For each $b$ the translation on roots is a bijection since $DY'=Zb'$ and both root fibers have cardinality $|\ker D|$, for multiplication by $D$ on $G$. Thus $(b',Y')$ has the original conditional law of $(b,Y)$.

Use $T$ independent copies conditional on $Z$. Subscripts $i$ on $b_i',w_i$ denote entire vectors. Set
$$
 Z'_i=Z_i+Y'_i,\quad
 V_i=Z_i+X_i+Y_i=Z'_i+Zw_i\quad(1\le i\le T),\qquad
 Z'_j=Z_j\quad(j>T).
 \tag{18}
$$
On bad $Z$, use independent copies of the original root law to generate the $Y'_i$ and define the same $Z'$ without requiring the shifts. Consequently, conditional on any $Z$, the added variables have a joint law depending only on the nonreserved columns. Averaging over the original uniform reserved columns shows that $Z'$ has precisely the independent uniform law. Conditional on good $Z$ the shifts $V_i$ are independent uniform on $G$. We do not require them to be independent of $Z'$.

For $B<1/\rho$, all reserved coefficients in $A,F$ are zero. Use $Z'=Z$, $w_i=b'_i=0$ and $V_i=Z_i$ instead. Condition in this case just on the nonreserved columns, which determine $S$, $ZF$ and goodness.

**Amplification.** Under the relevant conditioning on good data, the expected number of points missed by $\bigcup_{i=1}^T(S+V_i)$ is at most $n e^{-ckT}$. By (16) and Markov, except with probability at most $e^{-(cT-C_\eta)k}$ this is smaller than $|ZF|$. Thus for every $y$, the translate $y-ZF$ intersects the union. There are $i$, $v\in A$ and $u\in F$ with
$$
                 y=Z'_i+Zs',\qquad s'=v+w_i+u .
 \tag{19}
$$

In the large-$B$ branch, division in (17) gives $\|w_i\|_1\le 2C_* kB/D+k$ and $(w_i)_j=h_j(X_i)/D\in D\mathbb Z\cap[0,2\rho B/D]$ for $j\le T$. Take $D\ge2$. Also $k\le\rho kB$ here. In the small branch $w_i=0$. In either case the reserved entries of $s'$ lie in $D\mathbb Z\cap[0,3\rho B]$. All entries of $s'$ are nonnegative in the directed metric. The extra factor $D$ in the reservation $D^2\mathbb Z$ is what makes this divisibility survive taking the integer carries.

Since $D(Z'_j-Z_j)=Zb'_j=Z'b'_j$ for $j\le T$, (19) is represented under $Z'$ by
$$
              e_i+s'-\sum_{j\le T}(s'_j/D)b'_j .
 \tag{20}
$$
The vector being subtracted is zero on the reserved coordinates and between zero and $\lfloor3T\rho B\rfloor$ on each other coordinate. Add to (20) a single fixed vector having that upper endpoint on all nonreserved coordinates and zero on reserved coordinates. This translates all represented vertices by the same element, so they still cover $G$. It also restores nonnegativity in the directed case. The combined effect of subtraction and addition costs at most $3T\rho kB$ in norm.

Finally $\|u\|_1\le\eta kB+T\rho B$. Thus the resulting diameter for $Z'$ is at most
$$
             1+(C+\eta+2C_*/D+5T\rho)kB.
$$
Choose $\eta$ small, then $T$ as above, then $D$ sufficiently large and $\rho$ sufficiently small. Since the good event has probability tending to one and $Z'$ has the original law, this proves the lemma. $\square$

**Proof of Theorem 1.** Apply Lemma 8 to Lemma 7 with $C=a/B+2\epsilon$, uniformly bounded by Lemma 3. This bounds $D_Z(1)$ above by $ka+3\epsilon kB$ with high probability. Use Lemma 4, monotonicity in $\beta$, and $a\ge cB$. Letting $\epsilon$ decrease proves (3). For every fixed $\xi>0$ the fraction closer than $(1-\xi)ka$ tends to zero uniformly in $Z$ by Lemma 4 applied at arbitrarily small fixed $\beta>0$. With probability tending to one there is no vertex farther than $(1+\xi)ka$. This gives the fraction assertion and hence the uniform-vertex assertion. $\square$

## 6. The universal constants

**Proof of Theorem 2.** Here $B\to\infty$ and $s\ge\alpha k$ for some $\alpha>0$. Let $b=1$ for nonnegative coefficients and $b=2$ for signed coefficients. As $t\downarrow0$, the partition sum $F(t)=\sum_{j\in\mathcal A}e^{-t|j|}$ is $b/t+O(1)$ by the geometric series. By (6) at $t=1/v$ every feasible mean $v$ satisfies
$$
          \log B\le 1+\log(bv)+O(1/v).
$$
We already know $v\ge cB$. Thus $a\ge(1-o(1))B/(be)$.

For the other direction fix $\epsilon>0$ and take $X$ of probabilities $e^{-t|j|}/F(t)$ with $t=be/((1+\epsilon)B)$. Differentiating the geometric series gives mean absolute value $-F'(t)/F(t)=1/t+O(1)$. Therefore
$$
 H(X)=\log F(t)+t\mathbb E|X|
     =\log B+\log(1+\epsilon)+o(1).
$$
For each $q\ge2$ its maximum residue probability is at most $1/q+O_\epsilon(1/B)$. Indeed on the nonnegative half-line, in each consecutive block of length $q$ the difference between any residue's mass and the block average is bounded by the range of the decreasing masses. The sum of the ranges is at most the initial mass. The negative half-line, when present, gives the same bound in reverse order. Thus for $q\le C B$ with $C$ fixed the entropy deficit from $\log q$ is at most $\log(1+C_\epsilon q/B)$. This is at most $\alpha\log q\le\delta_q$ for large $B$, uniformly, by first separating the finitely many $q$ for which $\alpha\log q\le\log(1+C_\epsilon C)$.

For $q>CB$ write $X=qJ+R$ with $J$ a nearest integer to $X/q$ and $R$ in a fixed centered interval of $q$ consecutive integers. Then $\mathbb E|J|\le2\mathbb E|X|/q=O_\epsilon(1/C)$. By (6) on $\mathbb Z$, $H(J)$ tends uniformly to zero as $C$ increases. Since $H(X\bmod q)\ge H(X)-H(J)$, choose $C$ large enough to retain at least $\log B$ for all large $B$. The law is feasible. Sending $\epsilon$ to zero proves (4). $\square$

## 7. A case where the group changes the answer

For $G=\mathbb F_2^d$ and $d/k\to\theta\in(0,1]$ in (2), both metrics give
$$
                a\longrightarrow H_2^{-1}(\theta),
$$
where $H_2$ is the binary entropy in bits, inverted on $[0,1/2]$. In fact, for finite $d\le k$ this is exact with $\theta=d/k$. The constraint modulo two forces the probability of odd coefficients to be at least that number. The corresponding Bernoulli law attains every constraint because all positive even moduli retain its entropy, and odd moduli have $A_q=1$.

At the same order $n=2^d$ with $G$ cyclic and $k=d+o(d)$, the nonnegative geometric law of mean $1/3$ already gives $a\le1/3$ for all sufficiently large $d$. Its entropy is $(4/3)\log(4/3)+(1/3)\log 3>\log 2$. For large $q$, folding loses uniformly little entropy by the nearest-integer argument above. For the remaining finitely many $q\ge2$ the entropy is strictly positive, while $h_q\le(\log q)/k$. This separates the group-dependent scales by order $k$ when $k=d+\lceil\sqrt d\rceil$. It also illustrates why the unrestricted entropy constraint alone cannot give the general answer.

### Why the constraints must be met by one law

**Example [PROVED].** For directed distance put $d=k-\lceil\sqrt{k}\rceil$ and take
$$
 G_k=(\mathbb Z/2\mathbb Z)^{d-1}\oplus\mathbb Z/2^{2k-d+1}\mathbb Z .
$$
Here $n=4^k$. For each $q$ let $a_q$ be the minimum cost imposing just the $q$th constraint of (1). Then
$$
 \lim_{k\to\infty}\left(\sup_{q\ge0}a_q\right)=1,\qquad
 \lim_{k\to\infty}a=\tfrac12+2v>1,\qquad
 (1+v)\log(1+v)-v\log v=\log 2 .
$$
Thus optimizing for each quotient separately misses a positive fraction of the distance.

*Proof.* Let $g(w)$ be the entropy of a nonnegative geometric variable of mean $w$, given by the expression on the left of the last equation with $w$ in place of $v$. It is strictly increasing, and by (6) with $t=\log(1+1/w)$ it is the maximum entropy at that mean. We have $g(1)=\log 4$ and $g(1/4)<\log 2$ since $5^5<2^{12}$. Hence $a_0=1$ and $v>1/4$.

For any feasible law write $X=2J+R$ with $R$ a bit. The constraint at two gives $H(R)\ge(d/k)\log 2$, so $\Pr(R=1)=1/2+o(1)$ uniformly. Also $H(J)\ge H(X)-H(R)\ge\log 2$, so $\mathbb E J\ge v$.

For odd $q$, $A_q=1$. For positive even $q$,
$$
 h_q=\frac{d-1+\min\{\nu_2(q),2k-d+1\}}k\log 2 ,
$$
where $\nu_2(q)$ is the exponent of two in $q$. Thus if $q>0$ and $h_q>\log 2$ then $q\ge 2^{\lceil\sqrt{k}\rceil+2}$. For the reverse bound on $a$, take $J$ geometric of mean $v+\epsilon$ independent of a fair bit $R$. The parity of $X$ supplies entropy $\log 2$ in every even quotient. The full entropy strictly exceeds $\log 4$, so every remaining constraint holds for all large $k$ by the uniform folding argument of §6. Send $\epsilon$ to zero.

For the separate minima use a fair bit when $h_q\le\log 2$ and a geometric variable of mean $1+\epsilon$ otherwise. The latter has entropy greater than $\log 4$ and again the folding loss tends uniformly to zero. Together with $a_0=1$ this gives the first limit. $\square$


**Numerical enclosure [EXPLICIT].** The limiting joint cost is strictly between $1.0876$ and $1.0878$. For $b=10000$, the sign of $g(r/b)-\log 2$ is the sign of
$$
       (r+b)^{r+b}-2^b b^b r^r .
$$
This integer is negative at $r=2938$ and positive at $r=2939$. The replay checks the comparisons with integers. The strict separation proved above does not require the enclosure.

## 8. Scope and prior work

The conjecture in [1, §8, item 1] concerns the fraction of vertices reached within a given distance for a typical random generator tuple. Its second assertion asks for group-independent concentration in the sublogarithmic regime at proportional excess rank. The authors also ask for diameter concentration and for conditions giving equivalence of typical distance and diameter. Theorem 1 gives diameter concentration and equivalence throughout (2). Theorem 2 gives the group-independent formula under its additional hypotheses. We use the metric names to specify the constants in (4).

The quotient-entropy viewpoint is related to the use of entropic times for random walks in [2, §3]. Section 7 explains why taking the largest of the separate minimum costs can fail for distance. The observable here is the radius of a metric ball. The optimization is over coefficient laws with a cost constraint. Its upper bound uses exact uniformity at the critical orders and amplification of a large image. An earlier study of ordered subproducts motivated asking how far a small uncovered fraction is from diameter control. None of its theorems are hypotheses in this proof.

No assertion is made for bounded $k-d(G)$, for arbitrary nonabelian groups, or about the fluctuations below the relative-error scale. We give no uniform finite-size threshold for the two asymptotic theorems. The finite checks in the accompanying archive are separate from the proof.

1. J. Hermon and S. Olesker-Taylor, [Geometry of random Cayley graphs of Abelian groups](https://doi.org/10.1214/22-AAP1899), *Annals of Applied Probability* (2023). [Author version, §8](https://arxiv.org/pdf/2102.02801#page=33).
2. J. Hermon and S. Olesker-Taylor, [Cutoff for almost all random walks on Abelian groups](https://ems.press/journals/jems/articles/14299483), *Journal of the European Mathematical Society*. [Author version](https://arxiv.org/abs/2102.02809).

