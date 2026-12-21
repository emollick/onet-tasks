# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## sections\_3\_4.pdf

[Open the file](output/sections_3_4.pdf) · PDF, 136 KB

```
--- page 1 of 10 ---
1
□
MSD-26-014, Sections 3 and 4, for working draft 0.6. Items numbered 2.x, Table 1 and Section 5 are in that draft.
3 Arbitrary masses
We show that |μ| S(μ) is a quadratic form in the masses whose coefficients are the effective resistances.
The formula is the same whether or not some masses are zero, and the rows of Table 1 are obtained by
choosing μ.
3.1 The spectral sum as a quadratic form
Lemma 3.1. For every a ∈ℝn,
1
2 aTRa = (1Ta) ∑
i
aiLii
+ −aTL+a.
(3.1)
If 1Td = 0, then dTRd = −2 dTL+d ≤0, with equality only for d = 0.
Proof. Let z = (L11
+ , …, Lnn
+ )T. By (2.2),
R = z1T + 1zT −2L+,
(3.2)
and (3.1) follows. Put a = d with 1Td = 0 to get dTRd = −2 dTL+d. The matrix L+ is positive semidefi‐
nite with the same kernel as L, so dTL+d ≥0, and equality forces d to be a multiple of 1. Since 1Td = 0,
this multiple is 0.
Theorem 3.2. For every mass vector μ,
|μ| S(μ) = ∑
i < j
μiμjRij = 1
2 μTRμ.
(3.3)
Proof. The second equality holds because R is symmetric with zero diagonal. For the first, let
W = supp μ, U = V\W, and let r be the number of elements of W. If r = 1, both sides are 0. Let r ≥2.
Write ˆL = L/W if U is nonempty and ˆL = L if U is empty. By Fact 2.2, ˆL is the Laplacian of a connected
network on W whose effective resistances are the numbers Rij with i, j ∈W. Let D = MWW, which is in‐
vertible. By the proof of Lemma 2.4, the finite eigenvalues of (2.5) are those of ˆLx = λDx, that is, those of
the symmetric matrix
A = D−1/2ˆLD−1/2.
This matrix is positive semidefinite, and 0 is a simple eigenvalue. Hence S(μ) is the trace of A+.
We now compute A+. From here to the end of the proof 1 has r entries. The vector u = |μ|−1/2D1/21 has
length 1 and spans the kernel of A. Let Q = I −uuT and
X = Q D1/2ˆL
+D1/2 Q.
Since AQ = A and ˆLˆL
+ = I −1r11T by (2.1),
AX = D−1/2ˆLˆL
+D1/2Q = Q −1
r D−1/21 (D1/21)
TQ = Q.

--- page 2 of 10 ---
2
□
In the last step (D1/21)
TQ = |μ|1/2uTQ = 0. As A, X and Q are symmetric, also XA = Q. Therefore
AXA = QA = A and XAX = QX = X, so X satisfies the four Penrose conditions and X = A+.
Let m = μW = D1. Because Q2 = Q,
S(μ) = tr(D1/2ˆL
+D1/2Q) =
∑
i ∈W
μi
ˆLii
+ −1
|μ| mTˆL
+m.
Multiply by |μ| = 1Tm and apply (3.1) to the network on W with a = m. This gives
|μ| S(μ) = 1
2mTRWWm = 1
2μTRμ.
Remark 3.3. A vertex of mass zero affects S(μ) only through the resistances between the other vertices.
When μi decreases to 0 and the other masses stay fixed, the number of finite eigenvalues drops by one, but
by (3.3) the spectral sum is continuous there. The largest eigenvalue is at least eiTLei/eiTMei = si/μi, so it
tends to infinity and its reciprocal to 0.
3.2 The four rows of Table 1
Corollary 3.4. The invariants in Table 1 satisfy
Kf = n S(1),
(3.4)
Kf× = |s| S(s),
(3.5)
K = S(s) = ∑
k ≥2
1
1 −ρk
,
(3.6)
Kf+ = (n + |s|) S(1 + s) −n S(1) −|s| S(s).
(3.7)
Proof. Kirchhoff index. Take μ = 1 in (3.3). Then |μ| = n and the right side is ∑i < j Rij = Kf.
Multiplicative index. Take μ = s. The right side is ∑i < j sisjRij = Kf×.
Kemeny’s constant. Since K = ∑j πjhij for every i, we may average over i with weights πi. Fact 2.3 gives
K = ∑
i, j
πiπjhij = 1
2 ∑
k
sk ∑
i, j
πiπj (Rij + Rjk −Rik).
For fixed k, the sums of πiπjRjk and of πiπjRik over all i and j are equal, so these two terms cancel. With
π = s/|s| and (3.3),
K = |s|
2 πTRπ = 1
2|s| sTRs = S(s).
The second expression for K in (3.6) is λk(s) = 1 −ρk.
Additive index. Since R is symmetric with zero diagonal,
Kf+ = 1
2 ∑
i, j
(si + sj)Rij = ∑
i, j
sjRij = 1TRs.
(3.8)
Expanding the quadratic form at 1 + s gives
1TRs = 1
2(1 + s)TR(1 + s) −1
21TR1 −1
2sTRs.

--- page 3 of 10 ---
3
□
□
By (3.3) the three terms are (n + |s|)S(1 + s), n S(1) and |s| S(s).
Formula (3.7) gives a spectral formula for the additive index. Written out, it is
Kf+ = (n + |s|) ∑
k ≥2
1
λk(1 + s) −n ∑
k ≥2
1
λk(1) −|s| ∑
k ≥2
1
1 −ρk
,
where the λk(1 + s) are the eigenvalues of Lx = λ (I + diag(s)) x. It uses eigenvalues only, from the
Laplacian, the normalized Laplacian, and one further problem in which vertex i has mass 1 + si.
Example 
3.5. 
For 
K5 
we 
have 
s = 4 ⋅1, 
so 
S(1 + s) = 5 S(1) = 4, 
and 
(3.7) 
gives
Kf+ = 25 ⋅4 −5 ⋅0.8 −20 ⋅3.2 = 32. For T11 the eigenvalues give S(1 + s) = 41.774468 and
Kf+ = 60.1 ⋅41.774468 −135.5 −1380.775 = 994.3705. Both agree with the values computed from the
resistance matrix.
3.3 An inequality between the three indices
In the computations of Section 5, Kf+/(n|s|) was never smaller than Kf/n2 + Kf×/|s|2. This always holds,
and the difference can be written exactly.
Theorem 3.6. Let d = 1
n1 −1
|s|s. Then
Kf+
n|s| −Kf
n2 −Kf×
|s|2 = dTL+d ≥0,
(3.9)
with equality if and only if all strengths si are equal. Consequently Kf+ ≥2√Kf Kf×, again with equality
if and only if all strengths are equal.
Proof. Let a = 1
n1 and b = 1
|s|s, so that d = a −b and 1Td = 0. By (3.8) and (3.3), the left side of (3.9) is
aTRb −1
2aTRa −1
2bTRb = −1
2 dTRd.
By Lemma 3.1 this equals dTL+d. It is nonnegative, and it is zero only for d = 0, that is, for s = |s|
n 1.
For the last statement, the inequality between the arithmetic and geometric means gives
Kf+
n|s| ≥Kf
n2 + Kf×
|s|2 ≥2√Kf Kf×
n|s|
.
Equality throughout requires equality in the first step, hence equal strengths. If all strengths are equal,
then Kf/n2 = Kf×/|s|2 and both steps are equalities.
All strengths are equal to 2 in R8 and to 4 in K5, which is why the two sides agree there. The other four
networks have unequal strengths, and the difference dTL+d is 0.016084 for P6, 0.148508 for T11,
0.000437 for M8 and 0.019285 for G12. It is the power dissipated in the network when the current 1/n is
fed in at every vertex and the current si/|s| is drawn out at vertex i. It is small for M8 because the strengths
there vary little, from 2.5 to 3.5.

--- page 4 of 10 ---
4
□
4 The largest spectral sum for a given total mass
Since S(tμ) = t S(μ), we may fix the total mass at 1. Let Δ be the set of mass vectors with |μ| = 1. By
Theorem 3.2,
S(μ) = 1
2 μTRμ
(μ ∈Δ).
(4.1)
The number (Rμ)i = ∑j Rijμj is the mean resistance between i and a vertex drawn at random from μ. By
(4.1),
∑
i
μi (Rμ)i = 2S(μ)
(μ ∈Δ).
(4.2)
4.1 The best placement and a test for it
Theorem 4.1. There is exactly one μ* ∈Δ at which S attains its maximum over Δ. A vector μ ∈Δ is
equal to μ* if and only if
(Rμ)i ≤2S(μ)
for every i ∈V.
(4.3)
In that case equality holds in (4.3) for every i ∈supp μ.
Proof. Let μ, ν ∈Δ. The entries of ν −μ have sum 0, so (4.1) and Lemma 3.1 give
S(ν) = S(μ) + (ν −μ)TRμ −(ν −μ)TL+(ν −μ).
(4.4)
Existence and uniqueness. By (4.1), S is continuous on the compact set Δ, so it attains a maximum.
Suppose that μ and ν are different maximizers. In the same way as (4.4),
S( 1
2(μ + ν)) = 1
2S(μ) + 1
2S(ν) + 1
4(μ −ν)TL+(μ −ν).
The last term is positive by Lemma 3.1, so the midpoint has a larger spectral sum than μ and ν. This is a
contradiction.
The test is sufficient. Let μ satisfy (4.3) and let ν ∈Δ. Then νTRμ ≤2S(μ) = μTRμ, so the second term on
the right of (4.4) is at most 0. The third term is also at most 0. Hence S(ν) ≤S(μ).
The test is necessary. Take μ = μ* and ν = (1 −t)μ* + tei with 0 < t ≤1 in (4.4). Since
ν −μ* = t(ei −μ*) and S(ν) ≤S(μ*),
t((Rμ*)i −2S(μ*)) −t2(ei −μ*)
TL+(ei −μ*) ≤0.
Divide by t and let t →0 to obtain (4.3).
Equality on the support. By (4.2), 2S(μ) is a weighted mean of the numbers (Rμ)i with weights μi. If none
of them exceeds 2S(μ), all those with positive weight are equal to 2S(μ).
Thus a placement is best exactly when all vertices that carry mass are at the same mean resistance from
the mass and no other vertex is at a larger one. In general, for any μ ∈Δ, (4.4) and νTRμ ≤maxi (Rμ)i
give
S(μ) ≤S(μ*) ≤max
i
(Rμ)i −S(μ),
(4.5)
which bounds the error of a numerical optimum.

--- page 5 of 10 ---
5
□
4.2 When the best placement can be written down directly
For i ∈V let
τi = 1 −1
2 ∑
j
cijRij,
τ = (τ1, …, τn)T.
(4.6)
These numbers may be negative.
Lemma 4.2. The vector τ has the following properties.
(a)
 ∑i τi = 1.
(b)
 LR = −2I + 2τ1T.
(c)
 All entries of Rτ are equal.
(d)
 If the removal of vertex i leaves m components, then τi ≤1 −m
2 . In particular τi ≤1
2 for every i, and
τi ≤0 if i is a cut vertex.
Proof. (a) By Fact 2.1, ∑i ∑j cijRij = 2(n −1), so ∑i τi = n −(n −1) = 1.
(b) Multiply (3.2) by L and use L1 = 0 and (2.1). This gives LR = −2I + y1T with y = Lz + 2
n1. The i-th
diagonal entry of LR is −∑j cijRij = 2τi −2, because Rii = 0. Hence y = 2τ.
(c) By (b) and its transpose RL = −2I + 2 1τT,
−2R + 2 (Rτ)1T = R(LR) = (RL)R = −2R + 2 1(Rτ)T.
Comparing the entries in position (i, j) gives (Rτ)i = (Rτ)j.
(d) Let C be the vertex set of one of the components, and let σ = ∑w ∈C ciw, which is positive because G
is connected. Let j ∈C be a neighbor of i, and let x = L+(ei −ej). By (2.1) and (2.2), Lx = ei −ej and
Rij = xi −xj.
The smallest entry of x is xj. Indeed, let v ≠j be a vertex where x is smallest. Then
0 ≤(Lx)v = ∑w cvw(xv −xw), and no term of this sum is positive, so xw = xv for all neighbors w of v.
Repeating this along a path from v to j gives xj = xv.
Now add the rows of Lx = ei −ej that belong to C. Edges inside C cancel, and all other edges at C end at
i. Therefore
1 =
∑
w ∈C
ciw(xi −xw) ≤σ (xi −xj) = σRij.
So Rij ≥1/σ for every neighbor j ∈C of i, and ∑j ∈C cijRij ≥1. Summing over the m components gives
∑j cijRij ≥m. Finally, m ≥1 always, and m ≥2 at a cut vertex.
Theorem 4.3. Let μ* be the best placement and let τ be the vector (4.6).
(a)
 We have μ* = τ, that is,
μi
* = 1 −1
2 ∑
j
cijRij
(i ∈V),
(4.7)

--- page 6 of 10 ---
6
□
□
if and only if ∑j cijRij ≤2 for every i. In this case S(μ*) = 1
2 ∑j Rijτj for any one vertex i.
(b)
 Every vertex has positive mass in μ* if and only if ∑j cijRij < 2 for every i.
Proof. (a) The condition says that τi ≥0 for every i. If it fails, τ is not a mass vector and μ* ≠τ. If it
holds, then τ ∈Δ by Lemma 4.2(a). By Lemma 4.2(c) all entries of Rτ are equal, and by (4.2) their com‐
mon value is 2S(τ). So τ passes the test (4.3) and μ* = τ.
(b) If every τi is positive, then μ* = τ by (a) and every mass is positive. Conversely, let every entry of μ*
be positive. By Theorem 4.1, Rμ* is a multiple of 1, and so is Rτ. Let d = μ* −τ. Then 1Td = 0 and Rd is
a multiple of 1, so dTRd = 0 and d = 0 by Lemma 3.1. Hence τ = μ* has positive entries.
Corollary 4.4. The best placement is μ* = 1
n1 if and only if ∑j cijRij has the same value for every i. This
is the case whenever any vertex can be moved to any other by a symmetry of the network. The maximum is
then Kf/n2.
Proof. If the sums are equal, then so are the τi, and τ = 1
n1 by Lemma  4.2(a). So μ* = 1
n1 by
Theorem 4.3(a). Conversely, if μ* = 1
n1, then τ is positive by Theorem 4.3(b), and τ = μ* by part (a). A
permutation of V that preserves the conductances preserves the resistances and hence the sums. The value
of the maximum is S(1
n1) = 1
nS(1) = Kf/n2.
Both R8 and K5 have such symmetries. For R8 each sum is 2 ⋅7
8 = 7
4 and τi = 1
8. For K5 each sum is
4 ⋅2
5 = 8
5 and τi = 1
5. For M8 the eight sums lie between 1.6240 and 1.8736. They are all less than 2, so
every vertex gets mass and (4.7) gives the best placement.
4.3 Vertices that get no mass
If ∑j cijRij > 2 for some i, then τ has a negative entry and (4.7) no longer applies. The best placement is
then found by removing vertices and applying (4.6) to the network on those that remain.
Let W ⊂V have at least two elements. For W ≠V let τW be the vector (4.6) computed for the network on
W with Laplacian L/W, and let τV = τ. By Fact 2.2 the resistances in this network are the Rij with i, j ∈W.
Lemma 4.5. Let W ⊂V have at least two elements, and let U = V\W be nonempty. Then
τW = τW + B τU,
B = −LWULUU
−1 ,
(4.8)
and for w ∈W and u ∈U the entry Bwu is the probability that the random walk started at u enters W at
w. In particular B has nonnegative entries and its columns sum to 1.
Proof. By Lemma 4.2(b), the blocks of LR satisfy
LWWRWW + LWURUW = −2I + 2τW1T,
LUWRWW + LUURUW = 2τU1T.
Multiply the second equation by B from the left and add it to the first. The terms with RUW cancel, and
(L/W) RWW = −2I + 2 (τW + BτU)1T.
Lemma 4.2(b) for the network on W says that the left side is −2I + 2τW1T. This proves (4.8).
In terms of the transition matrix, LUU = diag(sU)(I −PUU) and −LUW = diag(sU)PUW. Since G is con‐
nected, the walk leaves U with probability 1, so PUU
k
→0 and

--- page 7 of 10 ---
7
□
□
□
BT = −LUU
−1 LUW = (I −PUU)−1PUW = ∑
k ≥0
PUU
k
PUW.
The entry of PUU
k
PUW in row u and column w is the probability that the walk started at u enters W for the
first time at step k + 1, and at w.
Theorem 4.6. Let μ* be the best placement.
(a)
 Let W ⊂V have at least two elements and contain supp μ*. Then μi
* ≤τi
W for every i ∈supp μ*.
Hence μi
* = 0 for every i ∈W with τi
W ≤0.
(b)
 Let W0 = V and Wk + 1 = {i ∈Wk: τi
Wk > 0} for k ≥0. After at most n −2 steps these sets stop
changing. The final set W is supp μ*, and μW
* = τW.
Proof. (a) Let ˆL = L/W, or ˆL = L if W = V, and let −ˆcij be its off-diagonal entries, so that ˆcij ≥0. Let
f = RWWμW
* . Since μ* vanishes outside W, fi = (Rμ*)i for i ∈W, and the entries of μW
* have sum 1. By
Lemma 4.2(b) for the network on W,
ˆLf = −2μW
* + 2τW.
Let i ∈supp μ*. By Theorem 4.1, fi ≥fj for all j ∈W. Hence 0 ≤∑j ˆcij(fi −fj) = (ˆLf)i = 2(τi
W −μi
*).
(b) The support of μ* has at least two elements, because S is 0 at a single unit mass, while
S(1
2e1 + 1
2e2) = 1
4R12 > 0. By (a) and induction, every Wk contains supp μ*, so every τWk is defined. Each
step before the sets stop changing removes at least one vertex, and at least two remain, so there are at
most n −2 such steps. For the final set W all entries of τW are positive. By Theorem 4.3(a) for the network
on W and (4.1), τW is the one maximizer of 1
2νTRWWν among the mass vectors ν on W with total mass 1.
As supp μ* ⊂W, the vector μW
* is also such a maximizer. Hence μW
* = τW, and supp μ* = W.
Corollary 4.7. In the best placement no vertex has mass greater than 1
2, and every cut vertex has mass 0.
Proof. Combine Theorem 4.6(a) for W = V with Lemma 4.2(d).
There are therefore two ways in which a vertex can end with mass zero.
(i)
 It has ∑j cijRij ≥2, so that τi ≤0, and it is removed in the first step. This includes every cut vertex.
(ii)
 It has τi > 0 but is removed later. Call −τu the deficit of a vertex u with τu < 0. By (4.8), when u is
removed its deficit is charged to the remaining vertices in proportion to the probability that the walk
from u reaches them first. A vertex that the walk reaches easily from the removed vertices can be
charged more than it has. It is then removed in turn, and its own deficit is passed on in the same way.
At each step only numbers τu ≤0 are redistributed, so the values at the remaining vertices never increase.
This uses (4.8) for the network on Wk in place of G. It is allowed because block elimination in several
steps leads to the same reduced Laplacian as elimination in one step.
4.4 Trees
Let G be a tree. We write deg i for the number of neighbors of i. A leaf is a vertex with one neighbor, and
the other vertices are called interior.

--- page 8 of 10 ---
8
□
Corollary 4.8. Let G be a tree.
(a)
 For every vertex ∑j cijRij = deg i, so τi = 1 −1
2deg i. In the best placement every interior vertex
has mass 0.
(b)
 Formula (4.7) gives the best placement if and only if G is a path. Then each end of the path has
mass 1
2, and S(μ*) is one quarter of the resistance between the ends. If G is not a path, at least three
leaves have positive mass.
(c)
 Let n ≥3 and let Λ be the set of leaves. Then
τℓ
Λ = 1
2 −1
2
∑
u interior
(deg u −2) Bℓu
(ℓ∈Λ),
(4.9)
where Bℓu is the probability that the random walk from u reaches ℓ before any other leaf. A leaf with
τℓ
Λ ≤0 has mass 0.
(d)
 Let n ≥3, let ℓ be a leaf with neighbor p, and let κ = 2S(μ*). Then
μℓ
* = 1
2 max {0, 1 −cℓp(κ −(Rμ*)p)}.
(4.10)
So ℓ has mass 0 exactly when the resistance 1/cℓp of its edge is at most κ −(Rμ*)p.
Proof. We first note that Rij is the sum of 1/cpq over the edges {p, q} of the path from i to j. Let
x = L+(ei −ej), so that Lx = ei −ej and Rij = xi −xj. Let {p, q} be an edge of the path, with p on the
side of i. Removing it splits the tree into two parts. Adding the rows of Lx = ei −ej that belong to the part
containing p gives cpq(xp −xq) = 1. Summing xp −xq along the path proves the claim.
(a) By the claim cijRij = 1 for every edge, which gives the formula for τi. Interior vertices have τi ≤0,
and Theorem 4.6(a) with W = V applies.
(b) By (a) the condition of Theorem 4.3(a) is deg i ≤2 for every i, which for a tree means that G is a path.
Then τ is 1
2 at the two ends and 0 elsewhere, and S(τ) = 1
4Rab for ends a and b. Now suppose that supp μ*
has only two elements a and b. By Corollary 4.7 each has mass 1
2, so (4.3) reads 1
2(Ria + Rib) ≤1
2Rab for
every i. If i is not on the path from a to b and t > 0 is its resistance to the nearest vertex of that path, then
Ria + Rib = Rab + 2t > Rab. So every vertex is on this path, and G is a path.
(c) This is (4.8) with W = Λ, with τ taken from (a), and Theorem 4.6(a). That theorem applies because
supp μ* ⊂Λ.
(d) For j ≠ℓ we have Rℓj = Rpj + 1/cℓp, and Rℓℓ= 0 = Rpℓ−1/cℓp. Hence
(Rμ*)ℓ= (Rμ*)p +
1 −2μℓ
*
cℓp
.
(4.11)
If μℓ
* > 0, then (Rμ*)ℓ= κ by Theorem 4.1, and solving for μℓ
* gives (4.10). If μℓ
* = 0, then (Rμ*)ℓ≤κ,
and (4.11) gives 1/cℓp ≤κ −(Rμ*)p. So the maximum in (4.10) is 0.
A vertex of degree 2 has no deficit, and a branching vertex of degree g ≥3 has deficit 1
2(g −2). In (4.9)
every leaf starts with 1
2 and is charged for the branching vertices. The leaves most heavily charged are

--- page 9 of 10 ---
9
those that the walk from a branching vertex reaches easily, typically leaves on edges of low resistance
next to such a vertex.
4.5 The networks of Section 5
Table 2 gives the best placements for T11, M8 and G12 obtained from Theorems 4.3 and 4.6, next to those
found by the numerical search. They agree in every decimal reported by the search. Table 3 shows the
steps of Theorem 4.6(b) for T11 and G12.
Table 2: Best placements with total mass 1. The columns “result” come from Theorem 4.6, and
for M8 directly from (4.7). The columns “search” are the output of the numerical maximization.
T11
M8
G12
Vertex
result
search
result
search
result
search
1
0
0
0.149070
0.1491
0.128509
0.1285
2
0
0
0.089011
0.0890
0
0
3
0
0
0.144579
0.1446
0.130436
0.1304
4
0
0
0.109568
0.1096
0
0
5
0
0
0.188010
0.1880
0
0
6
0.299616
0.2996
0.143136
0.1431
0
0
7
0
0
0.113411
0.1134
0
0
8
0.207774
0.2078
0.063215
0.0632
0.343037
0.3430
9
0
0
0
0
10
0.291075
0.2911
0
0
11
0.201536
0.2015
0
0
12
0.398018
0.3980
S
1.769590
1.76959
0.307199
0.3072
0.668982
0.66898
P6. This is a path, so by Corollary 4.8(b) each end gets 1
2 and the maximum is 1
4 ⋅5.55 = 1.3875. Here
(Rμ*)i is the same at all six vertices, although only two have mass. Equality in (4.3) at a vertex therefore
does not mean that the vertex has mass.
T11. The interior vertices are 2, 3, 4, 5 and 7. They have mass 0 by Corollary 4.8(a). Vertices 2, 3, 4 and 7
have degree 3 and deficit 1
2 each. When these are charged to the leaves, leaf 1 goes from 0.5 to −0.0939
and leaf 9 from 0.5 to −0.3162, so both are removed. The remaining four leaves have positive values in
the next step, and these are the best masses. In exact form
μ6
* = 1561
5210,
μ8
* = 433
2084,
μ10
* = 3033
10420,
μ11
* = 105
521,
S(μ*) = 147513
83360 .
Formula (4.10) shows the same from the side of the leaves. Leaves 1 and 6 are both attached to vertex 2,
where κ −(Rμ*)2 = 0.8015. The edge of leaf 6 has resistance 2 and the edge of leaf 1 only 0.4. Leaves 8
and 9 are both attached to vertex 7, where κ −(Rμ*)7 = 0.5845. The edge of leaf 8 has resistance 1 and
the edge of leaf 9 only 0.08.

--- page 10 of 10 ---
10
Table 3: The numbers τi
Wk in the steps of Theorem 4.6(b). Vertices with a value ≤0 are re‐
moved before the next step. The last column for each network is the best placement.
T11
G12
Vertex
τW0
τW1
τW2
τW0
τW1
τW2
1
0.5000
−0.0939
0.3923
0.1919
0.1285
2
−0.5000
−0.0594
3
−0.5000
0.3934
0.1873
0.1304
4
−0.5000
−0.2422
5
0
−0.1504
6
0.5000
0.3812
0.2996
0.0410
−0.1347
7
−0.5000
−0.3104
8
0.5000
0.4347
0.2078
0.5000
0.4057
0.3430
9
0.5000
−0.3162
0.1224
−0.1150
10
0.5000
0.3329
0.2911
−0.0047
11
0.5000
0.2613
0.2015
−0.1819
12
0.5000
0.4648
0.3980
G12. The sum ∑j cijRij exceeds 2 at the vertices 2, 4, 5, 7, 10 and 11, so these have mass 0. Vertices 7 and
11 are the cut vertices, which separate 8 and 12 from the rest. Vertices 6 and 9 have positive τi, namely
0.0410 and 0.1224, but all their neighbors are removed in the first step and have deficits to pass on. Their
values in the second step are −0.1347 and −0.1150, so they are removed as well. The vertices 1, 3, 8 and
12 remain, with positive values. The leaves 8 and 12 get the most.
M8. Formula (4.7) applies, as noted after Corollary 4.4, and no vertex is removed. The masses are unequal
because the sums ∑j cijRij are.
```

## sections\_3\_4.tex

[Open the file](output/sections_3_4.tex) · LaTeX, 28 KB

```
% MSD-26-014  Sections 3 and 4, SA, for working draft 0.6 of 11 February 2026
%
% To use: replace the two headings "Arbitrary masses" and "The largest spectral
% sum for a given total mass" in the draft, with the "SA to write" lines under
% them, by everything below. Only the packages, macros and theorem environments
% of the draft preamble are used, and the labels sec:masses and sec:largest are
% kept. References to Section 2 go through the labels already in the draft.

\section{Arbitrary masses}\label{sec:masses}

We show that $|\mu|\,S(\mu)$ is a quadratic form in the masses whose coefficients are the effective resistances. The formula is the same whether or not some masses are zero, and the rows of Table~\ref{tab:inv} are obtained by choosing $\mu$.

\subsection{The spectral sum as a quadratic form}

\begin{lemma}\label{lem:quad}
For every $a\in\mathbb{R}^n$,
\begin{equation}\label{eq:quad}
\tfrac12\,a^{T}Ra=(\one^{T}a)\sum_{i}a_iL^{+}_{ii}-a^{T}L^{+}a .
\end{equation}
If $\one^{T}d=0$, then $d^{T}Rd=-2\,d^{T}L^{+}d\le 0$, with equality only for $d=0$.
\end{lemma}

\begin{proof}
Let $z=(L^{+}_{11},\dots,L^{+}_{nn})^{T}$. By \eqref{eq:R},
\begin{equation}\label{eq:Rz}
R=z\one^{T}+\one z^{T}-2L^{+},
\end{equation}
and \eqref{eq:quad} follows. Put $a=d$ with $\one^{T}d=0$ to get $d^{T}Rd=-2\,d^{T}L^{+}d$. The matrix $L^{+}$ is positive semidefinite with the same kernel as $L$, so $d^{T}L^{+}d\ge 0$, and equality forces $d$ to be a multiple of $\one$. Since $\one^{T}d=0$, this multiple is $0$.
\end{proof}

\begin{theorem}\label{thm:main}
For every mass vector $\mu$,
\begin{equation}\label{eq:main}
|\mu|\,S(\mu)=\sum_{i<j}\mu_i\mu_jR_{ij}=\tfrac12\,\mu^{T}R\mu .
\end{equation}
\end{theorem}

\begin{proof}
The second equality holds because $R$ is symmetric with zero diagonal. For the first, let $W=\supp\mu$, $U=V\setminus W$, and let $r$ be the number of elements of $W$. If $r=1$, both sides are $0$. Let $r\ge 2$.

Write $\hat L=L/W$ if $U$ is nonempty and $\hat L=L$ if $U$ is empty. By Fact~\ref{fact:kron}, $\hat L$ is the Laplacian of a connected network on $W$ whose effective resistances are the numbers $R_{ij}$ with $i,j\in W$. Let $D=M_{WW}$, which is invertible. By the proof of Lemma~\ref{lem:finite}, the finite eigenvalues of \eqref{eq:pencil} are those of $\hat Lx=\lambda Dx$, that is, those of the symmetric matrix
\[
A=D^{-1/2}\hat LD^{-1/2}.
\]
This matrix is positive semidefinite, and $0$ is a simple eigenvalue. Hence $S(\mu)$ is the trace of $A^{+}$.

We now compute $A^{+}$. From here to the end of the proof $\one$ has $r$ entries. The vector $u=|\mu|^{-1/2}D^{1/2}\one$ has length $1$ and spans the kernel of $A$. Let $Q=I-uu^{T}$ and
\[
X=Q\,D^{1/2}\hat L^{+}D^{1/2}\,Q .
\]
Since $AQ=A$ and $\hat L\hat L^{+}=I-\frac1r\one\one^{T}$ by \eqref{eq:pinv},
\[
AX=D^{-1/2}\hat L\hat L^{+}D^{1/2}Q=Q-\frac1r\,D^{-1/2}\one\,(D^{1/2}\one)^{T}Q=Q .
\]
In the last step $(D^{1/2}\one)^{T}Q=|\mu|^{1/2}u^{T}Q=0$. As $A$, $X$ and $Q$ are symmetric, also $XA=Q$. Therefore $AXA=QA=A$ and $XAX=QX=X$, so $X$ satisfies the four Penrose conditions and $X=A^{+}$.

Let $m=\mu_W=D\one$. Because $Q^2=Q$,
\[
S(\mu)=\operatorname{tr}\bigl(D^{1/2}\hat L^{+}D^{1/2}Q\bigr)
=\sum_{i\in W}\mu_i\hat L^{+}_{ii}-\frac{1}{|\mu|}\,m^{T}\hat L^{+}m .
\]
Multiply by $|\mu|=\one^{T}m$ and apply \eqref{eq:quad} to the network on $W$ with $a=m$. This gives $|\mu|\,S(\mu)=\frac12m^{T}R_{WW}m=\frac12\mu^{T}R\mu$.
\end{proof}

\begin{remark}\label{rem:zeros}
A vertex of mass zero affects $S(\mu)$ only through the resistances between the other vertices. When $\mu_i$ decreases to $0$ and the other masses stay fixed, the number of finite eigenvalues drops by one, but by \eqref{eq:main} the spectral sum is continuous there. The largest eigenvalue is at least $e_i^{T}Le_i/e_i^{T}Me_i=s_i/\mu_i$, so it tends to infinity and its reciprocal to $0$.
\end{remark}

\subsection{The four rows of Table~\ref{tab:inv}}

\begin{corollary}\label{cor:rows}
The invariants in Table~\ref{tab:inv} satisfy
\begin{align}
\Kf&=n\,S(\one),\label{eq:row1}\\
\Kfx&=|s|\,S(s),\label{eq:row2}\\
K&=S(s)=\sum_{k\ge2}\frac1{1-\rho_k},\label{eq:row3}\\
\Kfp&=(n+|s|)\,S(\one+s)-n\,S(\one)-|s|\,S(s).\label{eq:row4}
\end{align}
\end{corollary}

\begin{proof}
\emph{Kirchhoff index.} Take $\mu=\one$ in \eqref{eq:main}. Then $|\mu|=n$ and the right side is $\sum_{i<j}R_{ij}=\Kf$.

\emph{Multiplicative index.} Take $\mu=s$. The right side is $\sum_{i<j}s_is_jR_{ij}=\Kfx$.

\emph{Kemeny's constant.} Since $K=\sum_j\pi_jh_{ij}$ for every $i$, we may average over $i$ with weights $\pi_i$. Fact~\ref{fact:tetali} gives
\[
K=\sum_{i,j}\pi_i\pi_jh_{ij}
=\frac12\sum_ks_k\sum_{i,j}\pi_i\pi_j\,(R_{ij}+R_{jk}-R_{ik}).
\]
For fixed $k$, the sums of $\pi_i\pi_jR_{jk}$ and of $\pi_i\pi_jR_{ik}$ over all $i$ and $j$ are equal, so these two terms cancel. With $\pi=s/|s|$ and \eqref{eq:main},
\[
K=\frac{|s|}{2}\,\pi^{T}R\pi=\frac{1}{2|s|}\,s^{T}Rs=S(s).
\]
The second expression for $K$ in \eqref{eq:row3} is $\lambda_k(s)=1-\rho_k$.

\emph{Additive index.} Since $R$ is symmetric with zero diagonal,
\begin{equation}\label{eq:Kfp}
\Kfp=\frac12\sum_{i,j}(s_i+s_j)R_{ij}=\sum_{i,j}s_jR_{ij}=\one^{T}Rs .
\end{equation}
Expanding the quadratic form at $\one+s$ gives
\[
\one^{T}Rs=\tfrac12(\one+s)^{T}R(\one+s)-\tfrac12\one^{T}R\one-\tfrac12s^{T}Rs .
\]
By \eqref{eq:main} the three terms are $(n+|s|)S(\one+s)$, $n\,S(\one)$ and $|s|\,S(s)$.
\end{proof}

Formula \eqref{eq:row4} gives a spectral formula for the additive index. Written out, it is
\[
\Kfp=(n+|s|)\sum_{k\ge2}\frac{1}{\lambda_k(\one+s)}-n\sum_{k\ge2}\frac1{\lambda_k(\one)}-|s|\sum_{k\ge2}\frac1{1-\rho_k},
\]
where the $\lambda_k(\one+s)$ are the eigenvalues of $Lx=\lambda\,(I+\diag(s))\,x$. It uses eigenvalues only, from the Laplacian, the normalized Laplacian, and one further problem in which vertex $i$ has mass $1+s_i$.

\begin{example}\label{ex:additive}
For K5 we have $s=4\cdot\one$, so $S(\one+s)=5\,S(\one)=4$, and \eqref{eq:row4} gives $\Kfp=25\cdot4-5\cdot0.8-20\cdot3.2=32$. For T11 the eigenvalues give $S(\one+s)=41.774468$ and $\Kfp=60.1\cdot41.774468-135.5-1380.775=994.3705$. Both agree with the values computed from the resistance matrix.
\end{example}

\subsection{An inequality between the three indices}

In the computations of Section~\ref{sec:comp}, $\Kfp/(n|s|)$ was never smaller than $\Kf/n^2+\Kfx/|s|^2$. This always holds, and the difference can be written exactly.

\begin{theorem}\label{thm:ineq}
Let $d=\frac1n\one-\frac1{|s|}s$. Then
\begin{equation}\label{eq:gap}
\frac{\Kfp}{n|s|}-\frac{\Kf}{n^2}-\frac{\Kfx}{|s|^2}=d^{T}L^{+}d\ \ge\ 0 ,
\end{equation}
with equality if and only if all strengths $s_i$ are equal. Consequently $\Kfp\ge2\sqrt{\Kf\,\Kfx}$, again with equality if and only if all strengths are equal.
\end{theorem}

\begin{proof}
Let $a=\frac1n\one$ and $b=\frac1{|s|}s$, so that $d=a-b$ and $\one^{T}d=0$. By \eqref{eq:Kfp} and \eqref{eq:main}, the left side of \eqref{eq:gap} is
\[
a^{T}Rb-\tfrac12a^{T}Ra-\tfrac12b^{T}Rb=-\tfrac12\,d^{T}Rd .
\]
By Lemma~\ref{lem:quad} this equals $d^{T}L^{+}d$. It is nonnegative, and it is zero only for $d=0$, that is, for $s=\frac{|s|}{n}\one$.

For the last statement, the inequality between the arithmetic and geometric means gives
\[
\frac{\Kfp}{n|s|}\ \ge\ \frac{\Kf}{n^2}+\frac{\Kfx}{|s|^2}\ \ge\ \frac{2\sqrt{\Kf\,\Kfx}}{n|s|} .
\]
Equality throughout requires equality in the first step, hence equal strengths. If all strengths are equal, then $\Kf/n^2=\Kfx/|s|^2$ and both steps are equalities.
\end{proof}

All strengths are equal to $2$ in R8 and to $4$ in K5, which is why the two sides agree there. The other four networks have unequal strengths, and the difference $d^{T}L^{+}d$ is $0.016084$ for P6, $0.148508$ for T11, $0.000437$ for M8 and $0.019285$ for G12. It is the power dissipated in the network when the current $1/n$ is fed in at every vertex and the current $s_i/|s|$ is drawn out at vertex $i$. It is small for M8 because the strengths there vary little, from $2.5$ to $3.5$.


\section{The largest spectral sum for a given total mass}\label{sec:largest}

Since $S(t\mu)=t\,S(\mu)$, we may fix the total mass at $1$. Let $\Delta$ be the set of mass vectors with $|\mu|=1$. By Theorem~\ref{thm:main},
\begin{equation}\label{eq:Sdelta}
S(\mu)=\tfrac12\,\mu^{T}R\mu\qquad(\mu\in\Delta).
\end{equation}
The number $(R\mu)_i=\sum_jR_{ij}\mu_j$ is the mean resistance between $i$ and a vertex drawn at random from $\mu$. By \eqref{eq:Sdelta},
\begin{equation}\label{eq:avg}
\sum_i\mu_i\,(R\mu)_i=2S(\mu)\qquad(\mu\in\Delta).
\end{equation}

\subsection{The best placement and a test for it}

\begin{theorem}\label{thm:opt}
There is exactly one $\mu^{*}\in\Delta$ at which $S$ attains its maximum over $\Delta$. A vector $\mu\in\Delta$ is equal to $\mu^{*}$ if and only if
\begin{equation}\label{eq:test}
(R\mu)_i\le 2S(\mu)\qquad\text{for every } i\in V .
\end{equation}
In that case equality holds in \eqref{eq:test} for every $i\in\supp\mu$.
\end{theorem}

\begin{proof}
Let $\mu,\nu\in\Delta$. The entries of $\nu-\mu$ have sum $0$, so \eqref{eq:Sdelta} and Lemma~\ref{lem:quad} give
\begin{equation}\label{eq:expand}
S(\nu)=S(\mu)+(\nu-\mu)^{T}R\mu-(\nu-\mu)^{T}L^{+}(\nu-\mu).
\end{equation}

\emph{Existence and uniqueness.} By \eqref{eq:Sdelta}, $S$ is continuous on the compact set $\Delta$, so it attains a maximum. Suppose that $\mu$ and $\nu$ are different maximizers. In the same way as \eqref{eq:expand},
\[
S\bigl(\tfrac12(\mu+\nu)\bigr)=\tfrac12S(\mu)+\tfrac12S(\nu)+\tfrac14(\mu-\nu)^{T}L^{+}(\mu-\nu).
\]
The last term is positive by Lemma~\ref{lem:quad}, so the midpoint has a larger spectral sum than $\mu$ and $\nu$. This is a contradiction.

\emph{The test is sufficient.} Let $\mu$ satisfy \eqref{eq:test} and let $\nu\in\Delta$. Then $\nu^{T}R\mu\le2S(\mu)=\mu^{T}R\mu$, so the second term on the right of \eqref{eq:expand} is at most $0$. The third term is also at most $0$. Hence $S(\nu)\le S(\mu)$.

\emph{The test is necessary.} Take $\mu=\mu^{*}$ and $\nu=(1-t)\mu^{*}+te_i$ with $0<t\le1$ in \eqref{eq:expand}. Since $\nu-\mu^{*}=t(e_i-\mu^{*})$ and $S(\nu)\le S(\mu^{*})$,
\[
t\bigl((R\mu^{*})_i-2S(\mu^{*})\bigr)-t^2(e_i-\mu^{*})^{T}L^{+}(e_i-\mu^{*})\le0 .
\]
Divide by $t$ and let $t\to0$ to obtain \eqref{eq:test}.

\emph{Equality on the support.} By \eqref{eq:avg}, $2S(\mu)$ is a weighted mean of the numbers $(R\mu)_i$ with weights $\mu_i$. If none of them exceeds $2S(\mu)$, all those with positive weight are equal to $2S(\mu)$.
\end{proof}

Thus a placement is best exactly when all vertices that carry mass are at the same mean resistance from the mass and no other vertex is at a larger one. In general, for any $\mu\in\Delta$, \eqref{eq:expand} and $\nu^{T}R\mu\le\max_i(R\mu)_i$ give
\begin{equation}\label{eq:cert}
S(\mu)\le S(\mu^{*})\le\max_i\,(R\mu)_i-S(\mu),
\end{equation}
which bounds the error of a numerical optimum.

\subsection{When the best placement can be written down directly}

For $i\in V$ let
\begin{equation}\label{eq:tau}
\tau_i=1-\frac12\sum_jc_{ij}R_{ij},\qquad \tau=(\tau_1,\dots,\tau_n)^{T}.
\end{equation}
These numbers may be negative.

\begin{lemma}\label{lem:tau}
The vector $\tau$ has the following properties.
\begin{enumerate}
\item[(a)] $\sum_i\tau_i=1$.
\item[(b)] $LR=-2I+2\tau\one^{T}$.
\item[(c)] All entries of $R\tau$ are equal.
\item[(d)] If the removal of vertex $i$ leaves $m$ components, then $\tau_i\le1-\frac m2$. In particular $\tau_i\le\frac12$ for every $i$, and $\tau_i\le0$ if $i$ is a cut vertex.
\end{enumerate}
\end{lemma}

\begin{proof}
(a) By Fact~\ref{fact:foster}, $\sum_i\sum_jc_{ij}R_{ij}=2(n-1)$, so $\sum_i\tau_i=n-(n-1)=1$.

(b) Multiply \eqref{eq:Rz} by $L$ and use $L\one=0$ and \eqref{eq:pinv}. This gives $LR=-2I+y\one^{T}$ with $y=Lz+\frac2n\one$. The $i$-th diagonal entry of $LR$ is $-\sum_jc_{ij}R_{ij}=2\tau_i-2$, because $R_{ii}=0$. Hence $y=2\tau$.

(c) By (b) and its transpose $RL=-2I+2\,\one\tau^{T}$,
\[
-2R+2\,(R\tau)\one^{T}=R(LR)=(RL)R=-2R+2\,\one(R\tau)^{T}.
\]
Comparing the entries in position $(i,j)$ gives $(R\tau)_i=(R\tau)_j$.

(d) Let $C$ be the vertex set of one of the components, and let $\sigma=\sum_{w\in C}c_{iw}$, which is positive because $G$ is connected. Let $j\in C$ be a neighbor of $i$, and let $x=L^{+}(e_i-e_j)$. By \eqref{eq:pinv} and \eqref{eq:R}, $Lx=e_i-e_j$ and $R_{ij}=x_i-x_j$.

The smallest entry of $x$ is $x_j$. Indeed, let $v\ne j$ be a vertex where $x$ is smallest. Then $0\le(Lx)_v=\sum_wc_{vw}(x_v-x_w)$, and no term of this sum is positive, so $x_w=x_v$ for all neighbors $w$ of $v$. Repeating this along a path from $v$ to $j$ gives $x_j=x_v$.

Now add the rows of $Lx=e_i-e_j$ that belong to $C$. Edges inside $C$ cancel, and all other edges at $C$ end at $i$. Therefore
\[
1=\sum_{w\in C}c_{iw}(x_i-x_w)\le\sigma\,(x_i-x_j)=\sigma R_{ij}.
\]
So $R_{ij}\ge1/\sigma$ for every neighbor $j\in C$ of $i$, and $\sum_{j\in C}c_{ij}R_{ij}\ge1$. Summing over the $m$ components gives $\sum_jc_{ij}R_{ij}\ge m$. Finally, $m\ge1$ always, and $m\ge2$ at a cut vertex.
\end{proof}

\begin{theorem}\label{thm:direct}
Let $\mu^{*}$ be the best placement and let $\tau$ be the vector \eqref{eq:tau}.
\begin{enumerate}
\item[(a)] We have $\mu^{*}=\tau$, that is,
\begin{equation}\label{eq:direct}
\mu^{*}_i=1-\frac12\sum_jc_{ij}R_{ij}\qquad(i\in V),
\end{equation}
if and only if $\sum_jc_{ij}R_{ij}\le2$ for every $i$. In this case $S(\mu^{*})=\frac12\sum_jR_{ij}\tau_j$ for any one vertex $i$.
\item[(b)] Every vertex has positive mass in $\mu^{*}$ if and only if $\sum_jc_{ij}R_{ij}<2$ for every $i$.
\end{enumerate}
\end{theorem}

\begin{proof}
(a) The condition says that $\tau_i\ge0$ for every $i$. If it fails, $\tau$ is not a mass vector and $\mu^{*}\ne\tau$. If it holds, then $\tau\in\Delta$ by Lemma~\ref{lem:tau}(a). By Lemma~\ref{lem:tau}(c) all entries of $R\tau$ are equal, and by \eqref{eq:avg} their common value is $2S(\tau)$. So $\tau$ passes the test \eqref{eq:test} and $\mu^{*}=\tau$.

(b) If every $\tau_i$ is positive, then $\mu^{*}=\tau$ by (a) and every mass is positive. Conversely, let every entry of $\mu^{*}$ be positive. By Theorem~\ref{thm:opt}, $R\mu^{*}$ is a multiple of $\one$, and so is $R\tau$. Let $d=\mu^{*}-\tau$. Then $\one^{T}d=0$ and $Rd$ is a multiple of $\one$, so $d^{T}Rd=0$ and $d=0$ by Lemma~\ref{lem:quad}. Hence $\tau=\mu^{*}$ has positive entries.
\end{proof}

\begin{corollary}\label{cor:uniform}
The best placement is $\mu^{*}=\frac1n\one$ if and only if $\sum_jc_{ij}R_{ij}$ has the same value for every $i$. This is the case whenever any vertex can be moved to any other by a symmetry of the network. The maximum is then $\Kf/n^2$.
\end{corollary}

\begin{proof}
If the sums are equal, then so are the $\tau_i$, and $\tau=\frac1n\one$ by Lemma~\ref{lem:tau}(a). So $\mu^{*}=\frac1n\one$ by Theorem~\ref{thm:direct}(a). Conversely, if $\mu^{*}=\frac1n\one$, then $\tau$ is positive by Theorem~\ref{thm:direct}(b), and $\tau=\mu^{*}$ by part (a). A permutation of $V$ that preserves the conductances preserves the resistances and hence the sums. The value of the maximum is $S(\frac1n\one)=\frac1nS(\one)=\Kf/n^2$.
\end{proof}

Both R8 and K5 have such symmetries. For R8 each sum is $2\cdot\frac78=\frac74$ and $\tau_i=\frac18$. For K5 each sum is $4\cdot\frac25=\frac85$ and $\tau_i=\frac15$. For M8 the eight sums lie between $1.6240$ and $1.8736$. They are all less than $2$, so every vertex gets mass and \eqref{eq:direct} gives the best placement.

\subsection{Vertices that get no mass}\label{sec:nomass}

If $\sum_jc_{ij}R_{ij}>2$ for some $i$, then $\tau$ has a negative entry and \eqref{eq:direct} no longer applies. The best placement is then found by removing vertices and applying \eqref{eq:tau} to the network on those that remain.

Let $W\subset V$ have at least two elements. For $W\ne V$ let $\tau^{W}$ be the vector \eqref{eq:tau} computed for the network on $W$ with Laplacian $L/W$, and let $\tau^{V}=\tau$. By Fact~\ref{fact:kron} the resistances in this network are the $R_{ij}$ with $i,j\in W$.

\begin{lemma}\label{lem:sweep}
Let $W\subset V$ have at least two elements, and let $U=V\setminus W$ be nonempty. Then
\begin{equation}\label{eq:sweep}
\tau^{W}=\tau_W+B\,\tau_U,\qquad B=-L_{WU}L_{UU}^{-1},
\end{equation}
and for $w\in W$ and $u\in U$ the entry $B_{wu}$ is the probability that the random walk started at $u$ enters $W$ at $w$. In particular $B$ has nonnegative entries and its columns sum to $1$.
\end{lemma}

\begin{proof}
By Lemma~\ref{lem:tau}(b), the blocks of $LR$ satisfy
\[
L_{WW}R_{WW}+L_{WU}R_{UW}=-2I+2\tau_W\one^{T},\qquad
L_{UW}R_{WW}+L_{UU}R_{UW}=2\tau_U\one^{T}.
\]
Multiply the second equation by $B$ from the left and add it to the first. The terms with $R_{UW}$ cancel, and
\[
(L/W)\,R_{WW}=-2I+2\,(\tau_W+B\tau_U)\one^{T}.
\]
Lemma~\ref{lem:tau}(b) for the network on $W$ says that the left side is $-2I+2\tau^{W}\one^{T}$. This proves \eqref{eq:sweep}.

In terms of the transition matrix, $L_{UU}=\diag(s_U)(I-P_{UU})$ and $-L_{UW}=\diag(s_U)P_{UW}$. Since $G$ is connected, the walk leaves $U$ with probability $1$, so $P_{UU}^k\to0$ and
\[
B^{T}=-L_{UU}^{-1}L_{UW}=(I-P_{UU})^{-1}P_{UW}=\sum_{k\ge0}P_{UU}^kP_{UW}.
\]
The entry of $P_{UU}^kP_{UW}$ in row $u$ and column $w$ is the probability that the walk started at $u$ enters $W$ for the first time at step $k+1$, and at $w$.
\end{proof}

\begin{theorem}\label{thm:zeros}
Let $\mu^{*}$ be the best placement.
\begin{enumerate}
\item[(a)] Let $W\subset V$ have at least two elements and contain $\supp\mu^{*}$. Then $\mu^{*}_i\le\tau^{W}_i$ for every $i\in\supp\mu^{*}$. Hence $\mu^{*}_i=0$ for every $i\in W$ with $\tau^{W}_i\le0$.
\item[(b)] Let $W_0=V$ and $W_{k+1}=\{i\in W_k:\tau^{W_k}_i>0\}$ for $k\ge0$. After at most $n-2$ steps these sets stop changing. The final set $W$ is $\supp\mu^{*}$, and $\mu^{*}_W=\tau^{W}$.
\end{enumerate}
\end{theorem}

\begin{proof}
(a) Let $\hat L=L/W$, or $\hat L=L$ if $W=V$, and let $-\hat c_{ij}$ be its off-diagonal entries, so that $\hat c_{ij}\ge0$. Let $f=R_{WW}\mu^{*}_W$. Since $\mu^{*}$ vanishes outside $W$, $f_i=(R\mu^{*})_i$ for $i\in W$, and the entries of $\mu^{*}_W$ have sum $1$. By Lemma~\ref{lem:tau}(b) for the network on $W$,
\[
\hat Lf=-2\mu^{*}_W+2\tau^{W}.
\]
Let $i\in\supp\mu^{*}$. By Theorem~\ref{thm:opt}, $f_i\ge f_j$ for all $j\in W$. Hence $0\le\sum_j\hat c_{ij}(f_i-f_j)=(\hat Lf)_i=2(\tau^{W}_i-\mu^{*}_i)$.

(b) The support of $\mu^{*}$ has at least two elements, because $S$ is $0$ at a single unit mass, while $S(\frac12e_1+\frac12e_2)=\frac14R_{12}>0$. By (a) and induction, every $W_k$ contains $\supp\mu^{*}$, so every $\tau^{W_k}$ is defined. Each step before the sets stop changing removes at least one vertex, and at least two remain, so there are at most $n-2$ such steps. For the final set $W$ all entries of $\tau^{W}$ are positive. By Theorem~\ref{thm:direct}(a) for the network on $W$ and \eqref{eq:Sdelta}, $\tau^{W}$ is the one maximizer of $\frac12\nu^{T}R_{WW}\nu$ among the mass vectors $\nu$ on $W$ with total mass $1$. As $\supp\mu^{*}\subset W$, the vector $\mu^{*}_W$ is also such a maximizer. Hence $\mu^{*}_W=\tau^{W}$, and $\supp\mu^{*}=W$.
\end{proof}

\begin{corollary}\label{cor:half}
In the best placement no vertex has mass greater than $\frac12$, and every cut vertex has mass $0$.
\end{corollary}

\begin{proof}
Combine Theorem~\ref{thm:zeros}(a) for $W=V$ with Lemma~\ref{lem:tau}(d).
\end{proof}

There are therefore two ways in which a vertex can end with mass zero.
\begin{enumerate}
\item[(i)] It has $\sum_jc_{ij}R_{ij}\ge2$, so that $\tau_i\le0$, and it is removed in the first step. This includes every cut vertex.
\item[(ii)] It has $\tau_i>0$ but is removed later. Call $-\tau_u$ the deficit of a vertex $u$ with $\tau_u<0$. By \eqref{eq:sweep}, when $u$ is removed its deficit is charged to the remaining vertices in proportion to the probability that the walk from $u$ reaches them first. A vertex that the walk reaches easily from the removed vertices can be charged more than it has. It is then removed in turn, and its own deficit is passed on in the same way.
\end{enumerate}
At each step only numbers $\tau_u\le0$ are redistributed, so the values at the remaining vertices never increase. This uses \eqref{eq:sweep} for the network on $W_k$ in place of $G$. It is allowed because block elimination in several steps leads to the same reduced Laplacian as elimination in one step.

\subsection{Trees}

Let $G$ be a tree. We write $\deg i$ for the number of neighbors of $i$. A leaf is a vertex with one neighbor, and the other vertices are called interior.

\begin{corollary}\label{cor:tree}
Let $G$ be a tree.
\begin{enumerate}
\item[(a)] For every vertex $\sum_jc_{ij}R_{ij}=\deg i$, so $\tau_i=1-\frac12\deg i$. In the best placement every interior vertex has mass $0$.
\item[(b)] Formula \eqref{eq:direct} gives the best placement if and only if $G$ is a path. Then each end of the path has mass $\frac12$, and $S(\mu^{*})$ is one quarter of the resistance between the ends. If $G$ is not a path, at least three leaves have positive mass.
\item[(c)] Let $n\ge3$ and let $\Lambda$ be the set of leaves. Then
\begin{equation}\label{eq:leafcharge}
\tau^{\Lambda}_\ell=\frac12-\frac12\sum_{u\ \mathrm{interior}}(\deg u-2)\,B_{\ell u}\qquad(\ell\in\Lambda),
\end{equation}
where $B_{\ell u}$ is the probability that the random walk from $u$ reaches $\ell$ before any other leaf. A leaf with $\tau^{\Lambda}_\ell\le0$ has mass $0$.
\item[(d)] Let $n\ge3$, let $\ell$ be a leaf with neighbor $p$, and let $\kappa=2S(\mu^{*})$. Then
\begin{equation}\label{eq:leafmass}
\mu^{*}_\ell=\frac12\max\bigl\{0,\ 1-c_{\ell p}\bigl(\kappa-(R\mu^{*})_p\bigr)\bigr\}.
\end{equation}
So $\ell$ has mass $0$ exactly when the resistance $1/c_{\ell p}$ of its edge is at most $\kappa-(R\mu^{*})_p$.
\end{enumerate}
\end{corollary}

\begin{proof}
We first note that $R_{ij}$ is the sum of $1/c_{pq}$ over the edges $\{p,q\}$ of the path from $i$ to $j$. Let $x=L^{+}(e_i-e_j)$, so that $Lx=e_i-e_j$ and $R_{ij}=x_i-x_j$. Let $\{p,q\}$ be an edge of the path, with $p$ on the side of $i$. Removing it splits the tree into two parts. Adding the rows of $Lx=e_i-e_j$ that belong to the part containing $p$ gives $c_{pq}(x_p-x_q)=1$. Summing $x_p-x_q$ along the path proves the claim.

(a) By the claim $c_{ij}R_{ij}=1$ for every edge, which gives the formula for $\tau_i$. Interior vertices have $\tau_i\le0$, and Theorem~\ref{thm:zeros}(a) with $W=V$ applies.

(b) By (a) the condition of Theorem~\ref{thm:direct}(a) is $\deg i\le2$ for every $i$, which for a tree means that $G$ is a path. Then $\tau$ is $\frac12$ at the two ends and $0$ elsewhere, and $S(\tau)=\frac14R_{ab}$ for ends $a$ and $b$. Now suppose that $\supp\mu^{*}$ has only two elements $a$ and $b$. By Corollary~\ref{cor:half} each has mass $\frac12$, so \eqref{eq:test} reads $\frac12(R_{ia}+R_{ib})\le\frac12R_{ab}$ for every $i$. If $i$ is not on the path from $a$ to $b$ and $t>0$ is its resistance to the nearest vertex of that path, then $R_{ia}+R_{ib}=R_{ab}+2t>R_{ab}$. So every vertex is on this path, and $G$ is a path.

(c) This is \eqref{eq:sweep} with $W=\Lambda$, with $\tau$ taken from (a), and Theorem~\ref{thm:zeros}(a). That theorem applies because $\supp\mu^{*}\subset\Lambda$.

(d) For $j\ne\ell$ we have $R_{\ell j}=R_{pj}+1/c_{\ell p}$, and $R_{\ell\ell}=0=R_{p\ell}-1/c_{\ell p}$. Hence
\begin{equation}\label{eq:leafpot}
(R\mu^{*})_\ell=(R\mu^{*})_p+\frac{1-2\mu^{*}_\ell}{c_{\ell p}} .
\end{equation}
If $\mu^{*}_\ell>0$, then $(R\mu^{*})_\ell=\kappa$ by Theorem~\ref{thm:opt}, and solving for $\mu^{*}_\ell$ gives \eqref{eq:leafmass}. If $\mu^{*}_\ell=0$, then $(R\mu^{*})_\ell\le\kappa$, and \eqref{eq:leafpot} gives $1/c_{\ell p}\le\kappa-(R\mu^{*})_p$. So the maximum in \eqref{eq:leafmass} is $0$.
\end{proof}

A vertex of degree $2$ has no deficit, and a branching vertex of degree $g\ge3$ has deficit $\frac12(g-2)$. In \eqref{eq:leafcharge} every leaf starts with $\frac12$ and is charged for the branching vertices. The leaves most heavily charged are those that the walk from a branching vertex reaches easily, typically leaves on edges of low resistance next to such a vertex.

\subsection{The networks of Section~\ref{sec:comp}}

Table~\ref{tab:opt} gives the best placements for T11, M8 and G12 obtained from Theorems~\ref{thm:direct} and~\ref{thm:zeros}, next to those found by the numerical search. They agree in every decimal reported by the search. Table~\ref{tab:steps} shows the steps of Theorem~\ref{thm:zeros}(b) for T11 and G12.

\begin{table}[ht]
\centering
\caption{Best placements with total mass $1$. The columns ``result'' come from Theorem~\ref{thm:zeros}, and for M8 directly from \eqref{eq:direct}. The columns ``search'' are the output of the numerical maximization.}\label{tab:opt}
\begin{tabular}{crrrrrr}
\toprule
 & \multicolumn{2}{c}{T11} & \multicolumn{2}{c}{M8} & \multicolumn{2}{c}{G12}\\
\cmidrule(lr){2-3}\cmidrule(lr){4-5}\cmidrule(lr){6-7}
Vertex & result & search & result & search & result & search\\
\midrule
1 & 0 & 0 & 0.149070 & 0.1491 & 0.128509 & 0.1285\\
2 & 0 & 0 & 0.089011 & 0.0890 & 0 & 0\\
3 & 0 & 0 & 0.144579 & 0.1446 & 0.130436 & 0.1304\\
4 & 0 & 0 & 0.109568 & 0.1096 & 0 & 0\\
5 & 0 & 0 & 0.188010 & 0.1880 & 0 & 0\\
6 & 0.299616 & 0.2996 & 0.143136 & 0.1431 & 0 & 0\\
7 & 0 & 0 & 0.113411 & 0.1134 & 0 & 0\\
8 & 0.207774 & 0.2078 & 0.063215 & 0.0632 & 0.343037 & 0.3430\\
9 & 0 & 0 &  &  & 0 & 0\\
10 & 0.291075 & 0.2911 &  &  & 0 & 0\\
11 & 0.201536 & 0.2015 &  &  & 0 & 0\\
12 &  &  &  &  & 0.398018 & 0.3980\\
\midrule
$S$ & 1.769590 & 1.76959 & 0.307199 & 0.3072 & 0.668982 & 0.66898\\
\bottomrule
\end{tabular}
\end{table}

\emph{P6.} This is a path, so by Corollary~\ref{cor:tree}(b) each end gets $\frac12$ and the maximum is $\frac14\cdot5.55=1.3875$. Here $(R\mu^{*})_i$ is the same at all six vertices, although only two have mass. Equality in \eqref{eq:test} at a vertex therefore does not mean that the vertex has mass.

\emph{T11.} The interior vertices are 2, 3, 4, 5 and 7. They have mass $0$ by Corollary~\ref{cor:tree}(a). Vertices 2, 3, 4 and 7 have degree $3$ and deficit $\frac12$ each. When these are charged to the leaves, leaf 1 goes from $0.5$ to $-0.0939$ and leaf 9 from $0.5$ to $-0.3162$, so both are removed. The remaining four leaves have positive values in the next step, and these are the best masses. In exact form
\[
\mu^{*}_6=\tfrac{1561}{5210},\quad \mu^{*}_8=\tfrac{433}{2084},\quad \mu^{*}_{10}=\tfrac{3033}{10420},\quad \mu^{*}_{11}=\tfrac{105}{521},\quad S(\mu^{*})=\tfrac{147513}{83360}.
\]
Formula \eqref{eq:leafmass} shows the same from the side of the leaves. Leaves 1 and 6 are both attached to vertex 2, where $\kappa-(R\mu^{*})_2=0.8015$. The edge of leaf 6 has resistance $2$ and the edge of leaf 1 only $0.4$. Leaves 8 and 9 are both attached to vertex 7, where $\kappa-(R\mu^{*})_7=0.5845$. The edge of leaf 8 has resistance $1$ and the edge of leaf 9 only $0.08$.

\begin{table}[ht]
\centering
\caption{The numbers $\tau^{W_k}_i$ in the steps of Theorem~\ref{thm:zeros}(b). Vertices with a value $\le0$ are removed before the next step. The last column for each network is the best placement.}\label{tab:steps}
\begin{tabular}{crrrrrr}
\toprule
 & \multicolumn{3}{c}{T11} & \multicolumn{3}{c}{G12}\\
\cmidrule(lr){2-4}\cmidrule(lr){5-7}
Vertex & $\tau^{W_0}$ & $\tau^{W_1}$ & $\tau^{W_2}$ & $\tau^{W_0}$ & $\tau^{W_1}$ & $\tau^{W_2}$\\
\midrule
1 & 0.5000 & $-0.0939$ &  & 0.3923 & 0.1919 & 0.1285\\
2 & $-0.5000$ &  &  & $-0.0594$ &  & \\
3 & $-0.5000$ &  &  & 0.3934 & 0.1873 & 0.1304\\
4 & $-0.5000$ &  &  & $-0.2422$ &  & \\
5 & 0 &  &  & $-0.1504$ &  & \\
6 & 0.5000 & 0.3812 & 0.2996 & 0.0410 & $-0.1347$ & \\
7 & $-0.5000$ &  &  & $-0.3104$ &  & \\
8 & 0.5000 & 0.4347 & 0.2078 & 0.5000 & 0.4057 & 0.3430\\
9 & 0.5000 & $-0.3162$ &  & 0.1224 & $-0.1150$ & \\
10 & 0.5000 & 0.3329 & 0.2911 & $-0.0047$ &  & \\
11 & 0.5000 & 0.2613 & 0.2015 & $-0.1819$ &  & \\
12 &  &  &  & 0.5000 & 0.4648 & 0.3980\\
\bottomrule
\end{tabular}
\end{table}

\emph{G12.} The sum $\sum_jc_{ij}R_{ij}$ exceeds $2$ at the vertices 2, 4, 5, 7, 10 and 11, so these have mass $0$. Vertices 7 and 11 are the cut vertices, which separate 8 and 12 from the rest. Vertices 6 and 9 have positive $\tau_i$, namely $0.0410$ and $0.1224$, but all their neighbors are removed in the first step and have deficits to pass on. Their values in the second step are $-0.1347$ and $-0.1150$, so they are removed as well. The vertices 1, 3, 8 and 12 remain, with positive values. The leaves 8 and 12 get the most.

\emph{M8.} Formula \eqref{eq:direct} applies, as noted after Corollary~\ref{cor:uniform}, and no vertex is removed. The masses are unequal because the sums $\sum_jc_{ij}R_{ij}$ are.
```
