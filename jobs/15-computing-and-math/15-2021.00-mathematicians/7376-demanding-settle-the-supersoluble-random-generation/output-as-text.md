# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## memo\_to\_peggy.docx

[Open the file](output/memo_to_peggy.docx) · Word document, 40 KB

**To:** Peggy Le **From:** Tuan Boyd **Date:** June 2026 **Re:** Random generation paper, version 8 (EF-2024-017)

**Conjecture 5.1 is false, and the paper now proves that.** No bound of the form “d(G) plus a constant” holds for supersoluble groups. The paper proves the sharp bound that takes its place, so every part of Task 3 is answered. The Fund accepts a negative result (Schedule A, 3.5). I also found that the dihedral constant in v7 was wrong and that our “new” nilpotent constant is, as I recall, already known. Every theorem has a full proof; no conjecture is left. Three citations are unconfirmed and are marked so.

##### What the paper now claims

Here e is the average number of draws and d the least number of generators. A second invariant matters: s(G), the least number of generators of G/F(G), where F(G) is the Fitting subgroup. Nilpotent groups are those with s = 0. None of the bounds below is attained, and all are proved best possible.

| **Class**               | **v7**                        | **v8**                                                                                                                                                             |
|-------------------------|-------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Nilpotent               | e \< d + 2.118456, “new”      | e \< d + σ, σ = 2.118456…; credited to Pomerance for abelian groups                                                                                                |
| Dihedral Dₙ             | e \< 3.482504 for all n       | e \< 3.892587 for all n; 3.482504 is right for odd n only                                                                                                          |
| Supersoluble, Task 3(a) | Conjecture: e \< d + 2.678046 | False. For each d and s the exact supremum M(d,s) is given (tabulated for d ≤ 5). Hence e \< d + s + 1.678046 if G is not nilpotent, and e \< 2d + 1.324898 always |
| What survives, 3(a)     | –                             | e \< d + 2.678046 when G/F(G) is cyclic. More generally, a best constant for each fixed s                                                                          |
| Draws needed, 3(b)      | d + 2, from the outline       | d + s + 1 draws generate G with probability above 0.4357; with d + s it can be arbitrarily small                                                                   |

##### What changed from v7, and why

- **Section 5 is new.** Step 3 of Igor’s outline counts the p − 1 scalars by which an element can act on a chief factor of order p. What has to be counted is homomorphisms from G to those scalars, and there can be (p − 1)^(s) of them. With s = 1 the two counts agree, which is why his constant is exactly right there. A four-generator group of order 2⁴·3⁴⁵ already has excess 3.1668.

- **The census could not have shown this.** Its record holder (order 972, excess 2.101) is the first of a family whose excess climbs to 3.3249, but the next member has order about 3·10¹⁵. I recomputed all 7,795 rows and found no errors. I did not check that the list is complete.

- **Theorem 4.2 (now 4.3) was wrong for even n.** The proof dropped a factor for the prime 2. D₆ breaks the old bound: e(D₆) = 3.5788.

- **Additions:** a proof of Gaschütz’s formula, a lemma on limits, how the constants were computed and their error, bounds in terms of d(G/G′), and the subject classification codes that Schedule A asks for. The paper is 16 pages (limit 20) and the abstract is under 200 words. In constants_v7.xlsx, the Dihedral sheet now applies to odd n only and the Supersoluble sheet to s = 1 only.

##### Tiffany’s seven comments

| **Her point**                                        | **What I did**                                                                                                                                                                                                                                                                                                              |
|------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1\. Open with the nilpotent constant and call it new | **Not done.** I believe Pomerance published it for abelian groups in about 2001, and the nilpotent case follows in one line. “New” is gone; he is credited.                                                                                                                                                                 |
| 2\. Truncated decimal in Theorem 3.2                 | **Done; she is right.** The bound is stated with σ. The same is done for the other constants.                                                                                                                                                                                                                               |
| 3\. Limit inside the infinite sum                    | **Done.** Lemma 2.4 gives the reason and is cited each time.                                                                                                                                                                                                                                                                |
| 4\. Theorem 4.1 wrong for \|A\| even; assume odd     | **Not done.** Theorem 4.1 is right: every reflection has order 2 and inverts A, whichever class it is in. Remark 4.2 says so and counts D₄ directly (24 of 64 pairs). But her doubt about even n led me to the real error, in Theorem 4.2. Limiting it to odd n would leave Task 2 unanswered, so both constants are given. |
| 5\. Add S₃, e = 29/10                                | **Done; 29/10 is correct.** Example 2.6.                                                                                                                                                                                                                                                                                    |
| 6\. Why d + 2 and not d + 1?                         | **Answered in Theorem 5.8.** The number is d + s + 1. It is d + 2 when G/F(G) is cyclic and G is not nilpotent, and d + 1 is then proved not to be enough.                                                                                                                                                                  |
| 7\. Content to leave it as a conjecture              | **Not done.** It is false. Section 5.7 explains why the census misleads.                                                                                                                                                                                                                                                    |

##### Liam’s question

No, 5.1 was not already known; it is false. As I recall Lucchini’s theorem (about 2016, constant 2.875), it assumes that every *Sylow subgroup* is generated by d elements, not that G is. With “G is generated by d elements” the statement fails, by the Kantor–Lubotzky example in our own introduction and by our Proposition 5.1. So it does not cover Section 5, and Section 5 should not be cut to a page. It does cover nilpotent groups, with a larger constant than ours. The introduction cites it and explains the difference.

##### Text for Sara King

> “Manzano Algebra, a seven-person company in Albuquerque, set out to learn how many elements must be picked at random from a finite group before they generate it. For the nilpotent groups the team proved, following earlier work, that fewer than three extra picks are enough on average. They found the exact answer for the dihedral groups. They expected the far larger family of supersoluble groups to behave the same way, but proved that it does not: no fixed number of extra picks is always enough, and the worst cases need about twice the minimum number.”

Her draft had two errors: the constant is not our discovery, and the supersoluble claim is the reverse of the truth. She says she wrote it from your January letter, which I have not seen. If the letter made those claims, tell her that the paper corrects them.

##### Before you sign

1.  **Citations.** I had no access to MathSciNet or a library. Pomerance, Lucchini, and Lucchini–Menegazzo–Morigi are cited from memory and marked unconfirmed, which Schedule A 3.4 allows. My leads: Period. Math. Hungar. 43 (2001); Arch. Math. 107 (2016); Israel J. Math. 155 (2006). Someone should look these up before June 30, and check Acciaro (1996) for overlap with Section 4. The other references stand as in v7. No proof depends on the three.

2.  **Priority.** I know of no earlier source for the Section 5 bounds, but I could not search. The paper does not call them new, and you should not either until someone has searched.

3.  **Second reader.** Nobody else has checked the new proofs. I would ask Tiffany to read Section 5, Theorem 4.3 and the proof of Lemma 2.2 before the 30th.

4.  **Authors.** I left the three names from v7. Igor and Lucas have not seen that the paper now says the opposite of what they expected; they should agree before it goes out under their names.

5.  **Files.** I had no LaTeX installation. The PDF was made from the .tex with another converter, and I checked its pages, but the .tex has not been compiled. Compile it once before sending it as source.

## random\_generation\_v8.pdf

[Open the file](output/random_generation_v8.pdf) · PDF, 202 KB

```
--- page 1 of 16 ---
RANDOM GENERATION OF NILPOTENT, DIHEDRAL AND
SUPERSOLUBLE GROUPS
Igor Lane, Lucas Huang and Peggy Le
Abstract. Let 𝑒(𝐺) be the expected number of elements that must be drawn from a fi‐
nite group 𝐺, uniformly at random and with replacement, before they generate 𝐺, and
let 𝑑(𝐺) be the least number of elements that generate 𝐺. For nilpotent 𝐺 we prove
𝑒(𝐺) < 𝑑(𝐺) + 𝜎 with the best possible constant 𝜎≈2.118457; for abelian groups we
believe this to be a theorem of Pomerance. We find 𝑒(𝐺) exactly for generalized dihe‐
dral groups; its supremum over the dihedral groups is ≈3.892587. For supersoluble
groups no bound of the form 𝑑(𝐺) plus a constant holds. Let 𝑠(𝐺) = 𝑑(𝐺/𝐹(𝐺)), where
𝐹(𝐺) is the Fitting subgroup. For each pair of values of 𝑑(𝐺) and 𝑠(𝐺) we find the least
upper bound of 𝑒(𝐺). It follows that 𝑒(𝐺) < 𝑑(𝐺) + 𝜅 when 𝐺/𝐹(𝐺) is cyclic, that
𝑒(𝐺) < 𝑑(𝐺) + 𝑠(𝐺) + 𝜅−1 when 𝐺 is not nilpotent, and that 𝑒(𝐺) < 2𝑑(𝐺) + 𝜇 always,
with best possible constants 𝜅≈2.678046 and 𝜇≈1.324898. The least number of ran‐
dom elements that generates every such group with probability bounded away from
zero is 𝑑(𝐺) + 𝑠(𝐺) + 1. None of the bounds is attained.
1. Introduction
Draw elements 𝑥1, 𝑥2, … independently and uniformly from a finite group 𝐺, with replace‐
ment, and stop as soon as the elements drawn generate 𝐺. Write 𝑒(𝐺) for the expected num‐
ber of draws. Plainly 𝑒(𝐺) ≥𝑑(𝐺), where 𝑑(𝐺) is the minimal number of generators, and
we call 𝑒(𝐺) −𝑑(𝐺) the excess of 𝐺. The question in this paper is how large the excess can
be when 𝐺 runs through a given class of groups.
Some restriction on the class is needed. Kantor and Lubotzky [4] observed that the direct
product of 𝑛!/8 copies of the alternating group 𝐴𝑛 can be generated by two elements when
𝑛 is large, while for any fixed 𝑘 the probability that 𝑘 random elements generate it tends to 0
as 𝑛→∞. Over all finite groups, then, the excess is unbounded even when 𝑑(𝐺) = 2.
Lubotzky [5] gives a bound for all 𝐺 in terms of 𝑑(𝐺) and log log|𝐺|.
At the other end are the nilpotent groups. Their excess is less than 𝜎= 2.118456…, what‐
ever the order of the group and whatever the number of generators (Section 3). Section 4
treats the generalized dihedral groups, which are the simplest supersoluble groups that need
not be nilpotent. Section 5 turns to supersoluble groups in general. There the excess is un‐
bounded. The group 𝐶3
45 ⋊𝐶2
4 of Proposition  5.1 needs four generators and has excess
3.166847, and the groups of the same kind with 𝑑 generators have excess tending to infinity
with 𝑑.
What decides the matter is a second invariant. Let 𝐹(𝐺) be the Fitting subgroup of 𝐺 and
put
𝑠(𝐺) = 𝑑(𝐺/𝐹(𝐺)).
If 𝐺 is supersoluble then 𝐺/𝐹(𝐺) is abelian, 0 ≤𝑠(𝐺) ≤𝑑(𝐺), and 𝑠(𝐺) = 0 exactly when 𝐺
is nilpotent. Our main results on supersoluble groups are these.
1

--- page 2 of 16 ---
1. For every pair (𝑑, 𝑠) that occurs, we give a formula for the supremum 𝑀(𝑑, 𝑠) of 𝑒(𝐺)
over the supersoluble groups with 𝑑(𝐺) = 𝑑 and 𝑠(𝐺) = 𝑠. The supremum is not at‐
tained (Theorem 5.5).
2. The form “𝑑(𝐺) plus a constant” survives when 𝑠(𝐺) is bounded. For each 𝑠 there is a
best possible constant 𝜅𝑠 with 𝑒(𝐺) < 𝑑(𝐺) + 𝜅𝑠 whenever 𝑠(𝐺) = 𝑠. Here 𝜅0 = 𝜎, and
𝜅= 𝜅1 = 2.678045… is the constant for groups in which 𝐺/𝐹(𝐺) is cyclic
(Theorem 5.6).
3. In general 𝑒(𝐺) < 𝑑(𝐺) + 𝑠(𝐺) + 𝜎, and 𝑒(𝐺) < 𝑑(𝐺) + 𝑠(𝐺) + 𝜅−1 if 𝐺 is not nilpo‐
tent. In terms of 𝑑(𝐺) alone, 𝑒(𝐺) < 2𝑑(𝐺) + 𝜇 with 𝜇= 1.324897… All these con‐
stants are best possible (Theorem 5.6).
4. With 𝑑(𝐺) + 𝑠(𝐺) + 1 random elements the probability of generating 𝐺 is greater than
0.435757 for every supersoluble 𝐺≠1. With one element fewer it can be arbitrarily
small, for every possible pair of values of 𝑑(𝐺) and 𝑠(𝐺) (Theorem 5.8).
Theorem 5.9 gives the sharp bounds in terms of 𝑑(𝐺) and 𝑑(𝐺/𝐺′) instead. Table 1 collects
the constants.
Table 1. Supremum of the excess 𝑒(𝐺) −𝑑(𝐺) over each class, to the nearest sixth
decimal.
Class
Supremum
Attained?
Reference
Cyclic groups
1.705211
no
Table 2, 𝑑= 1
Nilpotent groups
2.118457
no
Theorem 3.2
Dihedral groups 𝐷𝑛, 𝑛≥3 odd
1.482504
no
Theorem 4.3
Dihedral groups 𝐷𝑛, 𝑛≥3
1.892587
no
Theorem 4.3
Supersoluble groups
∞
–
Proposition 5.1
Supersoluble, 𝐺/𝐹(𝐺) cyclic
2.678046
no
Theorem 5.6
Supersoluble, 𝐺/𝐺′ cyclic
2.263561
no
Theorem 5.9
Supersoluble, 𝑑(𝐺) = 2
3.324898
no
Theorem 5.5
Earlier work.
Formula (2) below is due to Gaschütz [2] and goes back to Hall [3]. The bound
𝑒(𝐺) < 𝑑(𝐺) + 𝜎 for abelian groups, with the same constant and the statement that it is best
possible, was as we recall it proved by Pomerance [8]; the nilpotent case follows at once,
because 𝑒(𝐺) = 𝑒(𝐺/𝛷(𝐺)) and 𝐺/𝛷(𝐺) is abelian when 𝐺 is nilpotent. We therefore claim
no priority for Section 3, and give the proof in full because Section 5 is built on it.
Lucchini [6] proved, again as we recall it, that 𝑒(𝐺) ≤𝐷+ 2.875065… for every finite
group 𝐺 all of whose Sylow subgroups can be generated by 𝐷 elements. The hypothesis is
on the Sylow subgroups. It cannot be replaced by 𝑑(𝐺) ≤𝐷: the Kantor–Lubotzky example
shows this for finite groups in general, and Proposition 5.1 shows it for supersoluble groups.
For nilpotent 𝐺 the largest 𝑑(𝑃) over the Sylow subgroups 𝑃 is 𝑑(𝐺), and Lucchini’s theo‐
rem then gives 𝑑(𝐺) plus a constant, with a constant larger than 𝜎. It does not give Section
5, where the Sylow subgroups may need many more than 𝑑(𝐺) generators.
The question for which 𝑘 the probability of generation is positive in free prosoluble groups
was studied by Lucchini, Menegazzo and Morigi [7]. We have not been able to check
2

--- page 3 of 16 ---
whether the threshold 2𝑑+ 1 in Theorem 5.8 can be read off from that work, and claim no
priority for that number. The entries [6], [7] and [8] are quoted from memory and are
marked as unconfirmed in the list of references. No proof in this paper depends on them.
2. Notation and preliminaries
All groups are finite. 𝐷𝑛 is the dihedral group of order 2𝑛, 𝐶𝑛 is the cyclic group of order
𝑛, 𝛷(𝐺) is the Frattini subgroup, 𝐹(𝐺) the Fitting subgroup and 𝐺′ the derived subgroup.
The letter 𝑝 always stands for a prime, and a product or sum over 𝑝 with no other condition
is over all primes. 𝑃𝐺(𝑘) is the probability that 𝑘 elements of 𝐺, drawn independently and
uniformly with replacement, generate 𝐺; we set 𝑃𝐺(0) = 1 if 𝐺= 1 and 𝑃𝐺(0) = 0 other‐
wise. Since more than 𝑘 draws are needed exactly when the first 𝑘 do not generate,
For numbers 𝑥𝑖∈[0, 1] we shall often use
1 −∑
𝑖𝑥𝑖≤∏
𝑖
(1 −𝑥𝑖) ≤exp(−∑
𝑖𝑥𝑖),
and in particular (1 −𝑥)𝑛≥1 −𝑛𝑥 for 𝑛≥1.
Lemma 2.1. Let 𝑁 be a normal subgroup of 𝐺. Then 𝑃𝐺(𝑘) ≤𝑃𝐺/𝑁(𝑘) for all 𝑘, so
𝑒(𝐺) ≥𝑒(𝐺/𝑁). If 𝑁≤𝛷(𝐺) then equality holds throughout, and 𝑑(𝐺) = 𝑑(𝐺/𝑁).
Proof. If 𝑥1, …, 𝑥𝑘 generate 𝐺 then their images generate 𝐺/𝑁, and the images of indepen‐
dent uniform elements of 𝐺 are independent and uniform in 𝐺/𝑁. If 𝑁≤𝛷(𝐺) and the im‐
ages generate 𝐺/𝑁, then ⟨𝑥1, …, 𝑥𝑘⟩𝑁= 𝐺, and so ⟨𝑥1, …, 𝑥𝑘⟩= 𝐺. □
A chief factor 𝐻/𝐾 of 𝐺 is complemented if it has a complement in 𝐺/𝐾. In a supersoluble
group every chief factor has prime order. A chief factor 𝑁= 𝐻/𝐾 of prime order is either
complemented or contained in 𝛷(𝐺/𝐾), and not both: if a maximal subgroup 𝑀 of 𝐺/𝐾
does not contain 𝑁 then 𝑀𝑁= 𝐺/𝐾 and 𝑀∩𝑁= 1, and a complement of 𝑁 is a proper sub‐
group whose product with 𝑁 is 𝐺/𝐾.
Lemma 2.2 (Gaschütz [2]). Let 𝐺 be a finite supersoluble group and fix a chief series of 𝐺.
Let 𝐴1, …, 𝐴𝑟 represent the 𝐺-isomorphism classes of the complemented factors in the series.
Let 𝑝𝑖= |𝐴𝑖|, let 𝑚𝑖 be the number of complemented factors in the series that are 𝐺-isomor‐
phic to 𝐴𝑖, and let 𝜃𝑖= 0 if 𝐴𝑖 is central and 𝜃𝑖= 1 if it is not. Then for all 𝑘≥0
The numbers 𝑟, 𝑝𝑖, 𝑚𝑖, 𝜃𝑖 do not depend on the series chosen.
This is the supersoluble case of Gaschütz’s formula for the Eulerian function of a finite sol‐
uble group; the function itself goes back to Hall [3]. We include a short proof so that the
paper can be checked without other sources.
Proof. For a group 𝑄 and an 𝔽𝑝𝑄-module 𝐴 let Der(𝑄, 𝐴) be the group of maps 𝛿: 𝑄→𝐴
with 𝛿(𝑔ℎ) = 𝛿(𝑔) + 𝑔𝛿(ℎ).
𝑒(𝐺) = ∑
𝑘≥0
(1 −𝑃𝐺(𝑘)).
(1)
𝑃𝐺(𝑘) =
𝑟
∏
𝑖= 1
𝑚𝑖−1
∏
𝑗= 0
(1 −𝑝𝑖
𝜃𝑖+ 𝑗−𝑘).
(2)
3

--- page 4 of 16 ---
Step 1. Let 𝑄 be supersoluble, let 𝐴 be an 𝔽𝑝𝑄-module of order 𝑝, let 𝜃= 0 if 𝐴 is trivial and
𝜃= 1 if not, and let 𝑚 be the number of complemented factors 𝑄-isomorphic to 𝐴 in a chief
series of 𝑄. Then |Der(𝑄, 𝐴)| = 𝑝𝜃+ 𝑚. In particular 𝑚 does not depend on the series. We
use induction on |𝑄|; for 𝑄= 1 both sides are 1. Let 𝑁 be the last non-trivial term of the se‐
ries, so that |𝑁| is prime.
Suppose first that 𝑁 acts non-trivially on 𝐴. Then 𝜃= 1, the order of 𝑁 divides 𝑝−1, and
no non-zero element of 𝐴 is fixed by 𝑁. Let 𝛿∈Der(𝑄, 𝐴). As |𝑁| is prime to 𝑝, the restric‐
tion of 𝛿 to 𝑁 is inner, and after subtracting an inner derivation of 𝑄 we may assume that 𝛿
vanishes 
on 
𝑁. 
For 
𝑔∈𝑄 
and 
𝑛∈𝑁 
write 
𝑛𝑔= 𝑔𝑛′ 
with 
𝑛′ ∈𝑁. 
Then
𝑛𝛿(𝑔) = 𝛿(𝑛𝑔) = 𝛿(𝑔𝑛′) = 𝛿(𝑔), so 𝛿(𝑔) = 0. Hence all derivations are inner, and since no
non-zero element of 𝐴 is fixed by 𝑄 there are |𝐴| = 𝑝 of them. On the other hand 𝑚= 0,
because 𝑁 acts trivially on itself and on every factor of the series above it.
Suppose next that 𝑁 acts trivially on 𝐴. The derivations that vanish on 𝑁 are those of 𝑄/𝑁,
and by induction there are 𝑝𝜃+ 𝑚′ of them, where 𝑚′ counts the complemented factors
above 𝑁 that are 𝑄-isomorphic to 𝐴. If 𝛿∈Der(𝑄, 𝐴), 𝑛∈𝑁 and 𝑔∈𝑄 then
𝛿(𝑔𝑛𝑔−1) = 𝛿(𝑔) + 𝑔𝛿(𝑛) −(𝑔𝑛𝑔−1)𝛿(𝑔) = 𝑔𝛿(𝑛), so restriction to 𝑁 maps Der(𝑄, 𝐴) into
Hom𝑄(𝑁, 𝐴). This group is trivial unless 𝑁 is 𝑄-isomorphic to 𝐴, and then it has order 𝑝. It
remains to show that, when 𝑁 is 𝑄-isomorphic to 𝐴, some derivation is non-zero on 𝑁 ex‐
actly when 𝑁 is complemented. If 𝛿 is non-zero on 𝑁, let 𝐷= {𝑔∈𝑄: 𝛿(𝑔) = 0}. This is a
subgroup with 𝐷∩𝑁= 1, and 𝛿(𝑔) = 𝛿(ℎ) if and only if 𝑔−1ℎ∈𝐷, so |𝑄: 𝐷| ≤𝑝 and 𝐷 is a
complement of 𝑁. Conversely, if 𝐷 is a complement and 𝛼: 𝑁→𝐴 is a 𝑄-isomorphism,
then 𝑛𝑑↦𝛼(𝑛) (𝑛∈𝑁, 𝑑∈𝐷) is a derivation. This proves Step 1.
Step 2. We prove (2) by induction on |𝐺|; for 𝐺= 1 the product is empty. Let 𝑁 be the last
non-trivial term of the chief series, |𝑁| = 𝑝. If 𝑁 is not complemented then 𝑁≤𝛷(𝐺), and
(2) for 𝐺 is (2) for 𝐺/𝑁 by Lemma 2.1. Let 𝑁 be complemented, let 𝜃 be its value of 𝜃𝑖,
and let 𝑚′ be the number of complemented factors above 𝑁 that are 𝐺-isomorphic to 𝑁.
Take a 𝑘-tuple that generates 𝐺/𝑁. It has 𝑝𝑘 lifts to 𝐺. A lift that does not generate 𝐺 gener‐
ates a subgroup 𝑆≠𝐺 with 𝑆𝑁= 𝐺, that is, a complement of 𝑁. Conversely each comple‐
ment of 𝑁 contains exactly one lift of the tuple, and this lift generates it. So the number of
lifts that do not generate 𝐺 is the number of complements of 𝑁 in 𝐺, which is
|Der(𝐺/𝑁, 𝑁)| = 𝑝𝜃+ 𝑚′ by Step 1. Therefore 𝑃𝐺(𝑘) = 𝑃𝐺/𝑁(𝑘)(1 −𝑝𝜃+ 𝑚′ −𝑘). The new fac‐
tor is the one with 𝑗= 𝑚′ in (2) for the type of 𝑁. □
By the type of a complemented chief factor we mean its 𝐺-isomorphism class, and by the
multiplicity of the type the number 𝑚𝑖.
Lemma 2.3. In the notation of Lemma 2.2, 𝑑(𝐺) = max𝑖(𝑚𝑖+ 𝜃𝑖) for every finite supersolu‐
ble group 𝐺≠1.
Proof. 𝑑(𝐺) is the least 𝑘 with 𝑃𝐺(𝑘) > 0. For 𝑘≥max𝑖(𝑚𝑖+ 𝜃𝑖) every exponent in (2) is
negative, so every factor is positive. Let 1 ≤𝑘< 𝑚𝑖+ 𝜃𝑖 for some 𝑖. Then 𝑗= 𝑘−𝜃𝑖 satisfies
0 ≤𝑗≤𝑚𝑖−1, and the corresponding factor is 0. □
Several proofs below let a family of groups grow and pass to the limit in (1). The next
lemma justifies the step.
4

--- page 5 of 16 ---
Lemma 2.4. For 𝑘≥0 let 𝑓1(𝑘) ≤𝑓2(𝑘) ≤⋯ be numbers in [0, 1] with limit 𝑓(𝑘). Then
∑𝑘𝑓𝑛(𝑘) →∑𝑘𝑓(𝑘) as 𝑛→∞, whether or not the last sum is finite. In particular, if
𝐺1, 𝐺2, … are groups such that 𝑃𝐺𝑛(𝑘) is non-increasing in 𝑛 for every 𝑘, with limit 𝑃(𝑘),
then 𝑒(𝐺𝑛) →∑𝑘≥0 (1 −𝑃(𝑘)).
Proof. For every 𝐾 we have ∑𝑘≤𝐾𝑓(𝑘) = lim𝑛∑𝑘≤𝐾𝑓𝑛(𝑘) ≤lim𝑛∑𝑘𝑓𝑛(𝑘) ≤∑𝑘𝑓(𝑘).
Let 𝐾→∞. (This is the monotone convergence theorem for series.) The second statement
is the case 𝑓𝑛(𝑘) = 1 −𝑃𝐺𝑛(𝑘). □
Example 2.5. Let 𝐺= 𝐶6. There are two complemented factors, both central, of orders 2
and 3, and 𝑃𝐺(𝑘) = (1 −2−𝑘)(1 −3−𝑘). Summing (1) as geometric series gives
𝑒(𝐶6) = 1 + 1 + 1
2 −1
5 = 23
10.
Example 2.6. Let 𝐺= 𝑆3 = 𝐷3. The factor of order 2 is central and the factor of order 3 is
not, so 𝑃𝐺(𝑘) = (1 −2−𝑘)(1 −31 −𝑘). This is 0 for 𝑘= 0 and 𝑘= 1, and 𝑑(𝑆3) = 2 in agree‐
ment with Lemma  2.3. For 𝑘≥1 we have 1 −𝑃𝐺(𝑘) = 2−𝑘+ 31 −𝑘−3 ⋅6−𝑘, and so
𝑒(𝑆3) = 1 + 1 + 3
2 −3
5 = 29
10.
3. Nilpotent groups
Theorem 3.1. Let 𝐺 be a finite nilpotent group, and for each prime 𝑝 let 𝑑𝑝 be the minimal
number of generators of the Sylow 𝑝-subgroup of 𝐺. Then
𝑃𝐺(𝑘) = ∏
𝑝
𝑑𝑝−1
∏
𝑖= 0
(1 −𝑝𝑖−𝑘),
𝑑(𝐺) = max
𝑝𝑑𝑝.
Proof. By Lemma 2.1 we may replace 𝐺 by 𝐺/𝛷(𝐺), which is the direct product of the ele‐
mentary abelian groups 𝐶𝑝
𝑑𝑝. Elements generate a direct product of groups of coprime or‐
ders exactly when their components generate every factor, so 𝑃𝐺(𝑘) is the product over 𝑝 of
the probability that 𝑘 random vectors span 𝔽𝑝
𝑑𝑝. This is the probability that a random 𝑑𝑝× 𝑘
matrix over 𝔽𝑝 has linearly independent rows, which is ∏𝑖= 0
𝑑𝑝−1 (1 −𝑝𝑖−𝑘). It is positive ex‐
actly when 𝑘≥𝑑𝑝 for every 𝑝. □
Theorem 3.2. Let
𝜎= 1 + ∑
𝑢≥1
(
1 −
∏
𝑗≥𝑢+ 1
𝜁(𝑗)
−1)
= 2.118456…
Then 𝑒(𝐺) < 𝑑(𝐺) + 𝜎 for every finite nilpotent group 𝐺, and 𝜎 cannot be replaced by a
smaller number. For 𝑑≥1 let
𝜎𝑑= 𝑑+ 1 +
∑
𝑘≥𝑑+ 1
(
1 −
𝑘
∏
𝑗= 𝑘−𝑑+ 1
𝜁(𝑗)
−1)
.
Then 𝑒(𝐺) < 𝜎𝑑 for every finite nilpotent group 𝐺 with 𝑑(𝐺) = 𝑑, and 𝜎𝑑 cannot be replaced
by a smaller number.
Proof. If 𝐺= 1 then 𝑒(𝐺) = 𝑑(𝐺) = 0. Let 𝑑= 𝑑(𝐺) ≥1. Since 𝑑𝑝≤𝑑 for every 𝑝, and
𝑑𝑝= 0 for all but finitely many 𝑝, Theorem 3.1 gives, for 𝑘≥𝑑+ 1,
5

--- page 6 of 16 ---
𝑃𝐺(𝑘) > ∏
𝑝
𝑑−1
∏
𝑖= 0
(1 −𝑝𝑖−𝑘) =
𝑘
∏
𝑗= 𝑘−𝑑+ 1
𝜁(𝑗)
−1 >
∏
𝑗≥𝑘−𝑑+ 1
𝜁(𝑗)
−1.
For 𝑘≤𝑑 we use only 1 −𝑃𝐺(𝑘) ≤1, which accounts for 𝑑+ 1 terms of (1). Writing
𝑘= 𝑑+ 𝑢 in the remaining terms gives 𝑒(𝐺) < 𝜎𝑑< 𝑑+ 𝜎. The series for 𝜎 converges, be‐
cause 1 −∏𝑗≥𝑢+ 1 𝜁(𝑗)−1 ≤∑𝑗≥𝑢+ 1 (𝜁(𝑗) −1), which is at most a constant times 2−𝑢.
For the second statement let 𝑥≥2, let 𝑚 be the product of the primes 𝑝≤𝑥, and let
𝐺𝑥= 𝐶𝑚
𝑑. Then 𝑑(𝐺𝑥) = 𝑑, and 𝑃𝐺𝑥(𝑘) = ∏𝑝≤𝑥∏𝑖= 0
𝑑−1 (1 −𝑝𝑖−𝑘). For fixed 𝑘 this does not
increase with 𝑥. It is 0 for 𝑘< 𝑑. As 𝑥→∞ it tends to 0 for 𝑘= 𝑑, because the factors with
𝑖= 𝑑−1 are 1 −1/𝑝 and ∑𝑝1/𝑝 diverges, and to ∏𝑗= 𝑘−𝑑+ 1
𝑘
𝜁(𝑗)−1 for 𝑘≥𝑑+ 1. By
Lemma 2.4, 𝑒(𝐺𝑥) tends to 𝜎𝑑. Finally
𝜎𝑑−𝑑= 1 + ∑
𝑢≥1
(
1 −
𝑢+ 𝑑
∏
𝑗= 𝑢+ 1
𝜁(𝑗)
−1)
,
where each term increases with 𝑑 to the corresponding term of 𝜎. By Lemma 2.4 again,
𝜎𝑑−𝑑→𝜎 as 𝑑→∞. □
The bounds are not attained, since the inequalities are strict. Table 2 gives the first few 𝜎𝑑.
Table 2. Supremum 𝜎𝑑 of 𝑒(𝐺)
over finite nilpotent groups 𝐺
with 𝑑(𝐺) = 𝑑.
𝑑
𝜎𝑑
𝜎𝑑−𝑑
1
2.705211
1.705211
2
3.936158
1.936158
3
5.032946
2.032946
4
6.077199
2.077199
5
7.098256
2.098256
6
8.108484
2.108484
4. Generalized dihedral groups
For an abelian group 𝐴 let Dih(𝐴) = 𝐴⋊⟨𝑠⟩, where 𝑠2 = 1 and 𝑠𝑎𝑠−1 = 𝑎−1 for all 𝑎∈𝐴.
Thus Dih(𝐶𝑛) = 𝐷𝑛. The elements of 𝐴 are called rotations and those of the coset 𝐴𝑠
reflections.
Theorem 4.1. Let 𝐴 be a finite abelian group. Then for all 𝑘≥1
𝑃Dih(𝐴)(𝑘) = (1 −2−𝑘) 𝑃𝐴(𝑘−1).
Proof. Let 𝑥1, …, 𝑥𝑘 be random elements of Dih(𝐴). They cannot generate unless at least
one of them is a reflection, and this happens with probability 1 −2−𝑘. Suppose that it does,
and let 𝑥𝑖= 𝑎𝑠 be the first reflection among them. For 𝑗≠𝑖 put 𝑦𝑗= 𝑥𝑗 if 𝑥𝑗 is a rotation
and 𝑦𝑗= 𝑥𝑗𝑥𝑖
−1 if it is a reflection. Every 𝑦𝑗 is in 𝐴, and ⟨𝑥1, …, 𝑥𝑘⟩= ⟨𝑥𝑖, 𝑦𝑗(𝑗≠𝑖)⟩. As 𝑥𝑖
has order 2 and inverts 𝐴, it normalizes every subgroup of 𝐴, so this group is 𝐵⟨𝑥𝑖⟩ with
𝐵= ⟨𝑦𝑗(𝑗≠𝑖)⟩, and it meets 𝐴 in 𝐵. It is therefore the whole group exactly when 𝐵= 𝐴.
6

--- page 7 of 16 ---
Given the index 𝑖, given which of the 𝑥𝑗 are reflections, and given 𝑥𝑖, the 𝑘−1 elements 𝑦𝑗
are independent and uniform on 𝐴. So the conditional probability that 𝐵= 𝐴 is 𝑃𝐴(𝑘−1). □
In particular 𝑑(Dih(𝐴)) = 𝑑(𝐴) + 1.
Remark 4.2. There is no restriction on the order of 𝐴. If |𝐴| is even the reflections fall into
several conjugacy classes, but the proof uses only two properties of 𝑥𝑖, that its order is 2
and that it inverts 𝐴, and every reflection has both. The conditional probability is the same
whichever reflection 𝑥𝑖 is. For example, the theorem gives 𝑃𝐷4(2) = 3
4 ⋅1
2 = 3
8. A direct
count agrees: an ordered pair generates 𝐷4 exactly if it consists of two reflections from dif‐
ferent classes (8 pairs) or of a reflection and a rotation of order 4, in either order (16 pairs),
and of the 64 pairs these are 24.
We turn to the dihedral groups themselves.
Theorem 4.3. Let
𝛿= 3 + ∑
𝑘≥3
(1 −(1 −2−𝑘) 𝜁(𝑘−1)−1) = 3.892586…
and
𝛿′ = 3 + ∑
𝑘≥3
(
1 −(1 −2−𝑘) ∏
𝑝> 2
(1 −𝑝1 −𝑘)
)
= 3.482503…
Then 𝑒(𝐷𝑛) < 𝛿 for every 𝑛≥3, and 𝑒(𝐷𝑛) < 𝛿′ for every odd 𝑛≥3. Neither number can be
replaced by a smaller one.
Proof. By Theorem 4.1 and Theorem 3.1, for 𝑘≥1
𝑃𝐷𝑛(𝑘) = (1 −2−𝑘) ∏
𝑝∣𝑛
(1 −𝑝1 −𝑘).
If 𝑛 is even, the prime 2 contributes both 1 −2−𝑘 and 1 −21 −𝑘. As only finitely many
primes divide 𝑛,
𝑃𝐷𝑛(𝑘) > (1 −2−𝑘) ∏
𝑝
(1 −𝑝1 −𝑘) = (1 −2−𝑘) 𝜁(𝑘−1)−1
(𝑘≥3).
If 𝑛 is odd, the same holds with the product taken over 𝑝> 2 only. The terms of (1) with
𝑘≤2 contribute at most 3, and both bounds follow.
Let 𝑛𝑥 be the product of the primes 𝑝≤𝑥, where 𝑥≥3. Then 𝑃𝐷𝑛𝑥(𝑘) does not increase
with 𝑥. It is 0 for 𝑘≤1, it tends to 0 for 𝑘= 2, because ∏𝑝≤𝑥(1 −1/𝑝) →0, and to
(1 −2−𝑘)𝜁(𝑘−1)−1 for 𝑘≥3. By Lemma 2.4, 𝑒(𝐷𝑛𝑥) →𝛿. Taking the product of the odd
primes up to 𝑥 instead gives 𝛿′. □
The second bound can fail when 𝑛 is even, and the smallest example is 𝑛= 6:
𝑒(𝐷6) = 1181
330 = 3.578787…, and this is larger than 𝛿′.
Corollary 4.4. Let 𝐴≠1 be a finite abelian group. Then 𝑒(Dih(𝐴)) < 𝑒(𝐴) + 1 + 2−𝑑(𝐴).
Proof. By (1) and Theorem 4.1,
7

--- page 8 of 16 ---
𝑒(Dih(𝐴)) = 1 + ∑
𝑗≥0
(1 −(1 −2−𝑗−1)𝑃𝐴(𝑗)) = 1 + 𝑒(𝐴) +
∑
𝑗≥𝑑(𝐴)
2−𝑗−1𝑃𝐴(𝑗),
because 𝑃𝐴(𝑗) = 0 for 𝑗< 𝑑(𝐴). Since 𝑃𝐴(𝑗) < 1, the last sum is less than
∑𝑗≥𝑑(𝐴) 2−𝑗−1 = 2−𝑑(𝐴). □
Remark 4.5. By Theorem 4.3 the excess of a dihedral group is less than 1.892587. The ex‐
cess of a two-generator supersoluble group can be much larger, but is always less than
3.324898, and this is best possible (Section 5). Acciaro [1] gives generation probabilities
for some common families of groups. Theorems 3.1 and 4.1 are of the same elementary
kind, and we claim no priority for them.
5. Supersoluble groups
5.1. The excess is unbounded
Proposition 5.1. Let 𝑑≥2, let 𝐻= 𝐶2
𝑑, and let 𝑉 be the direct sum of the 2𝑑−1 non-trivial
𝔽3𝐻-modules of order 3, each taken 𝑑−1 times. Let 𝐺= 𝑉⋊𝐻. Then 𝐺 is supersoluble,
𝑑(𝐺) = 𝑑, and
𝑒(𝐺) −𝑑(𝐺) ≥(1 −exp(−1))⌊log3(2𝑑−1)⌋.
Hence there is no constant 𝑐 such that 𝑒(𝐺) ≤𝑑(𝐺) + 𝑐 for all finite supersoluble groups 𝐺.
Proof. A module of order 3 for 𝐻 is given by a homomorphism from 𝐻 to 𝔽3
× = {1, −1}, two
modules are isomorphic only if the homomorphisms are equal, and there are 2𝑑 homomor‐
phisms. Refine 1 < 𝑉< 𝐺 to a chief series through partial sums of the given modules. The
factors in 𝑉 are complemented, each by the product of 𝐻 with the remaining summands.
They are non-central and form 2𝑑−1 types, each of multiplicity 𝑑−1. The factors above 𝑉
are central of order 2, and 𝑑 in number, all complemented. By Lemma  2.3,
𝑑(𝐺) = max(𝑑, (𝑑−1) + 1) = 𝑑, and by (2)
𝑃𝐺(𝑘) =
𝑑−1
∏
𝑖= 0
(1 −2 𝑖−𝑘) ⋅
𝑑−1
∏
𝑗= 1
(1 −3 𝑗−𝑘)
2𝑑−1
(𝑘≥𝑑).
Let 𝑙= ⌊log3(2𝑑−1)⌋, so that 𝑙≥1. If 𝑑≤𝑘≤𝑑−1 + 𝑙 then, from the factor with
𝑗= 𝑑−1,
𝑃𝐺(𝑘) ≤(1 −3 𝑑−1 −𝑘)
2𝑑−1 ≤exp(−(2𝑑−1)3 𝑑−1 −𝑘) ≤exp(−1).
The 𝑑 terms of (1) with 𝑘< 𝑑 are equal to 1, and each of the 𝑙 terms with 𝑑≤𝑘≤𝑑−1 + 𝑙
is at least 1 −exp(−1). □
For 𝑑= 4 this is a group of order 24 ⋅345, and formula (2) gives 𝑒(𝐺) −𝑑(𝐺) = 3.166847…
A chief factor of order 𝑝 is a module on which each element of 𝐺 acts as a scalar, and there
are only 𝑝−1 scalars. But the type of the factor is determined by the whole homomor‐
phism 𝐺→𝔽𝑝×, not by a single scalar, and the number of homomorphisms grows with the
number of generators of 𝐺/𝐹(𝐺). This is what the next lemma measures.
8

--- page 9 of 16 ---
5.2. Counting the types
For a supersoluble group 𝐺 put 𝑠(𝐺) = 𝑑(𝐺/𝐹(𝐺)).
Lemma 5.2. Let 𝐺≠1 be supersoluble, 𝑑= 𝑑(𝐺), 𝑠= 𝑠(𝐺) and 𝑟= 𝑑(𝐺/𝐺′).
Proof. (a) Fix a chief series of 𝐺 and let 𝐶 be the intersection of the centralizers in 𝐺 of its
factors. We show that 𝐶= 𝐹(𝐺). The group 𝐶 is nilpotent, since intersecting the series with
𝐶 gives a central series of 𝐶; so 𝐶≤𝐹(𝐺). Conversely let 𝐻/𝐾 be a factor of the series, put
𝑁= 𝐻/𝐾 and let 𝐸 be the image of 𝐹(𝐺) in 𝐺/𝐾. If 𝑁∩𝐸= 1 then 𝑁 and 𝐸 commute. If
not, then 𝑁≤𝐸 because 𝑁 is minimal normal. As 𝐸 is nilpotent, 𝑁∩𝑍(𝐸) ≠1, and so
𝑁≤𝑍(𝐸). In both cases 𝐹(𝐺) centralizes 𝐻/𝐾, so 𝐹(𝐺) ≤𝐶.
For a factor of order 𝑝, 𝐺 modulo its centralizer embeds in 𝔽𝑝
×. So 𝐺/𝐹(𝐺) is abelian. It is
therefore a quotient of 𝐺/𝐺′, which gives 𝑠≤𝑟≤𝑑. Clearly 𝑠= 0 if and only if 𝐺= 𝐹(𝐺).
If 𝑑= 1 then 𝐺 is cyclic, and 𝑠= 0.
(b) A non-central factor of order 𝑝 is an 𝔽𝑝𝐺-module given by a non-trivial homomorphism
𝜆: 𝐺→𝔽𝑝
×, and two factors are 𝐺-isomorphic if and only if they give the same 𝜆. By the
proof of (a), 𝐹(𝐺) ≤ker𝜆. So 𝜆 is determined by the images of 𝑠 elements that generate 𝐺
modulo 𝐹(𝐺). This leaves at most (𝑝−1)𝑠 homomorphisms, one of which is trivial. The
multiplicity is at most 𝑑−1 by Lemma 2.3, since 𝜃𝑖= 1.
(c) By Lemma 2.2 we may use a chief series that passes through 𝐺′ and through the sub‐
group 𝐿 with 𝐿/𝐺′ = 𝛷(𝐺/𝐺′). Let 𝐻/𝐾 be a central complemented factor and 𝑀/𝐾 a com‐
plement of it in 𝐺/𝐾. Since 𝐻/𝐾 is central, 𝑀 is normal in 𝐺, and 𝐺/𝑀≅𝐻/𝐾 is abelian, so
𝐺′ ≤𝑀. If 𝐻≤𝐺′ this would give 𝐻≤𝑀, which is false. So no such factor lies below 𝐺′. A
factor 𝐻/𝐾 with 𝐺′ ≤𝐾< 𝐻≤𝐿 is contained in 𝛷(𝐺/𝐾) and is not complemented. Finally
𝐺/𝐿 is the direct product of the groups 𝐶𝑝
𝑑𝑝. All its chief factors are central and comple‐
mented, and 𝑑𝑝 of them have order 𝑝. □
5.3. The sharp bound
Call a pair (𝑑, 𝑠) of integers admissible if either 𝑠= 0 and 𝑑≥1, or 1 ≤𝑠≤𝑑 and 𝑑≥2. By
Lemma 5.2 the pair (𝑑(𝐺), 𝑠(𝐺)) is admissible for every supersoluble 𝐺≠1. For an admis‐
sible pair and 𝑘≥𝑑+ 𝑠+ 1 put
and let
𝐺/𝐹(𝐺) is abelian, 0 ≤𝑠≤𝑟≤𝑑, and 𝑠= 0 if and only if 𝐺 is nilpotent. If 𝑠≥1 then
𝑑≥2.
(a)
For each prime 𝑝 there are at most (𝑝−1)𝑠−1 types of non-central complemented
chief factors of order 𝑝, and each has multiplicity at most 𝑑−1.
(b)
For each prime 𝑝 the central type of order 𝑝 has multiplicity 𝑑𝑝, the minimal number of
generators of the Sylow 𝑝-subgroup of 𝐺/𝐺′. In particular its multiplicity is at most 𝑟.
(c)
𝐵𝑑, 𝑠(𝑘) = ∏
𝑝
(
(1 −𝑝−𝑘)
𝑘−1
∏
𝑡= 𝑘−𝑑+ 1
(1 −𝑝−𝑡)
(𝑝−1)
𝑠)
,
(3)
𝑀(𝑑, 𝑠) = 𝑑+ 𝑠+ 1 + ∑
𝑢≥1
(1 −𝐵𝑑, 𝑠(𝑑+ 𝑠+ 𝑢)).
(4)
9

--- page 10 of 16 ---
For 𝑠= 0 the product (3) is ∏𝑡= 𝑘−𝑑+ 1
𝑘
𝜁(𝑡)−1, so that 𝑀(𝑑, 0) = 𝜎𝑑.
Lemma 5.3. Let (𝑑, 𝑠) be admissible and 𝑢≥1. Then 0 < 1 −𝐵𝑑, 𝑠(𝑑+ 𝑠+ 𝑢) < 3 ⋅2−𝑢 and
𝐵𝑑, 𝑠(𝑑+ 𝑠+ 𝑢) > 0. In particular 𝑀(𝑑, 𝑠) is finite.
Proof. Let 𝑘= 𝑑+ 𝑠+ 𝑢. The sum over all factors 1 −𝑦 in (3) of the numbers 𝑦, with multi‐
plicity, is
∑
𝑝
(𝑝−𝑘+ (𝑝−1)
𝑠
𝑘−1
∑
𝑡= 𝑘−𝑑+ 1
𝑝−𝑡) ≤∑
𝑝
∑
𝑡≥𝑠+ 𝑢+ 1
𝑝𝑠−𝑡≤2 ∑
𝑝𝑝−𝑢−1.
Since every 𝑦 is less than 1 and the sum is finite, the product is positive. Moreover
∑𝑝𝑝−𝑢−1 is less than 2−𝑢−1 + ∫2
∞𝑥−𝑢−1 𝑑𝑥= 2−𝑢(1
2 + 1
𝑢) ≤3
2 ⋅2−𝑢. The upper bound fol‐
lows from ∏(1 −𝑦) ≥1 −∑𝑦. □
We now construct the groups that show the bounds to be best possible.
Lemma 5.4. Let 1 ≤𝑟≤𝑑 and 0 ≤𝑠≤𝑟, where 𝑑≥2 if 𝑠≥1 and 𝑟= 𝑑 if 𝑠= 0. Let
𝑥≥3, and let 𝑚 be the least common multiple of the numbers 𝑝(𝑝−1) for 𝑝≤𝑥. Let
𝐻= 𝐶𝑚
𝑟 with standard generators ℎ1, …, ℎ𝑟. For 𝑝≤𝑥 let 𝑋𝑝 be the set of homomorphisms
𝜆: 𝐻→𝔽𝑝× with 𝜆(ℎ𝑖) = 1 for all 𝑖> 𝑠, and let 𝑉 be the direct sum, over all 𝑝≤𝑥 and all
non-trivial 𝜆∈𝑋𝑝, of 𝑑−1 copies of the 𝔽𝑝𝐻-module of order 𝑝 given by 𝜆. Let
𝐺= 𝐺(𝑑, 𝑟, 𝑠; 𝑥) = 𝑉⋊𝐻. Then 𝐺 is supersoluble, 𝑑(𝐺) = 𝑑, 𝑑(𝐺/𝐺′) = 𝑟, 𝑠(𝐺) = 𝑠, and
Proof. Let 𝑝≤𝑥. Since 𝑝−1 divides 𝑚, the images of ℎ1, …, ℎ𝑠 under 𝜆∈𝑋𝑝 can be pre‐
scribed freely, and |𝑋𝑝| = (𝑝−1)𝑠. Take a chief series of 𝐺 that passes through 𝑉 and
through partial sums of the given summands of 𝑉. All its factors have prime order, so 𝐺 is
supersoluble. A factor in 𝑉 is complemented by the product of 𝐻 with the later summands.
It is non-central, and its type is given by the corresponding 𝜆. So for 𝑝≤𝑥 there are
(𝑝−1)𝑠−1 non-central types of order 𝑝, each of multiplicity 𝑑−1, and there are none for
𝑝> 𝑥.
No non-zero element of a summand of 𝑉 is fixed by 𝐻, so [𝑉, 𝐻] = 𝑉 and 𝐺′ = 𝑉. Thus
𝐺/𝐺′ ≅𝐻. Every prime 𝑝≤𝑥 divides 𝑚, and no other prime does. So 𝑑(𝐺/𝐺′) = 𝑟, and by
Lemma 5.2(c) the central type of order 𝑝 has multiplicity 𝑟 if 𝑝≤𝑥 and does not occur oth‐
erwise. Now (5) is (2).
If 𝑠≥1 then 𝑋3 contains a non-trivial 𝜆, whose type has multiplicity 𝑑−1, and Lemma 2.3
gives 𝑑(𝐺) = max(𝑟, 𝑑) = 𝑑. If 𝑠= 0 then 𝑉= 0 and 𝑑(𝐺) = 𝑟= 𝑑.
By the proof of Lemma 5.2(a), 𝐹(𝐺) is the intersection of the centralizers of the chief fac‐
tors, so 𝐺/𝐹(𝐺) ≅𝐻/𝑅, where 𝑅 is the intersection of the kernels of all 𝜆∈𝑋𝑝, 𝑝≤𝑥. As
ℎ𝑠+ 1, …, ℎ𝑟 lie in 𝑅, 𝑑(𝐻/𝑅) ≤𝑠. The intersection 𝑅3 of the kernels of the 2𝑠 elements of
𝑋3 contains 𝑅, and 𝐻/𝑅3 ≅𝐶2
𝑠. So 𝑑(𝐻/𝑅) ≥𝑠, and 𝑠(𝐺) = 𝑠. □
Theorem 5.5. Let 𝐺≠1 be a finite supersoluble group, 𝑑= 𝑑(𝐺) and 𝑠= 𝑠(𝐺). Then
𝑒(𝐺) < 𝑀(𝑑, 𝑠).
𝑃𝐺(𝑘) = ∏
𝑝≤𝑥
( 𝑟−1
∏
𝑖= 0
(1 −𝑝𝑖−𝑘)
𝑑−1
∏
𝑗= 1
(1 −𝑝𝑗−𝑘)
(𝑝−1)
𝑠−1)
(𝑘≥0).
(5)
10

--- page 11 of 16 ---
For every admissible pair (𝑑, 𝑠) the number 𝑀(𝑑, 𝑠) is the supremum of 𝑒(𝐺) over the finite
supersoluble groups 𝐺 with 𝑑(𝐺) = 𝑑 and 𝑠(𝐺) = 𝑠. It is not attained.
Proof. Upper bound. Let 𝑘≥𝑑+ 𝑠+ 1. By (2), 𝑃𝐺(𝑘) is a product over the finitely many
primes dividing |𝐺|. By Lemma 5.2 the contribution of 𝑝 is at least
𝑑−1
∏
𝑖= 0
(1 −𝑝𝑖−𝑘)
𝑑−1
∏
𝑗= 1
(1 −𝑝𝑗−𝑘)
(𝑝−1)
𝑠−1.
Put 𝑡= 𝑘−𝑖 in the first product and 𝑡= 𝑘−𝑗 in the second. The result is the factor of (3)
for 𝑝. The infinitely many primes not dividing |𝐺| contribute 1 to 𝑃𝐺(𝑘) and less than 1 to
(3). Hence 𝑃𝐺(𝑘) > 𝐵𝑑, 𝑠(𝑘). The 𝑑+ 𝑠+ 1 terms of (1) with 𝑘≤𝑑+ 𝑠 are at most 1, and
𝑒(𝐺) < 𝑀(𝑑, 𝑠) follows.
Sharpness. Let 𝐺𝑥= 𝐺(𝑑, 𝑑, 𝑠; 𝑥) be the group of Lemma 5.4 with 𝑟= 𝑑. By (5), 𝑃𝐺𝑥(𝑘)
does not increase with 𝑥, at least for 𝑘≥𝑑, and it is 0 for 𝑘< 𝑑. For 𝑘≥𝑑+ 𝑠+ 1 it tends to
𝐵𝑑, 𝑠(𝑘). We claim that it tends to 0 for 𝑘≤𝑑+ 𝑠. Since 𝑃𝐺(𝑘) increases with 𝑘 it is enough
to take 𝑘= 𝑑+ 𝑠. If 𝑠= 0 the factors with 𝑖= 𝑑−1 in (5) are 1 −1/𝑝, and their product
over 𝑝≤𝑥 tends to 0. Let 𝑠≥1. Then 𝑑≥2, and the factors with 𝑗= 𝑑−1 give
𝑃𝐺𝑥(𝑑+ 𝑠) ≤
∏
3 ≤𝑝≤𝑥
(1 −𝑝−𝑠−1)
(𝑝−1)
𝑠−1 ≤exp
(
−
∑
3 ≤𝑝≤𝑥
(𝑝−1)
𝑠−1
𝑝𝑠+ 1
)
.
For 𝑝≥3 we have (𝑝−1)𝑠−1 ≥1
2(𝑝−1)𝑠 and (𝑝−1)/𝑝≥2
3, so the sum is at least
1
2(2
3)
𝑠∑3 ≤𝑝≤𝑥1/𝑝, which tends to infinity. This proves the claim. By Lemma  2.4,
𝑒(𝐺𝑥) →𝑀(𝑑, 𝑠) as 𝑥→∞. □
Table 3 gives 𝑀(𝑑, 𝑠) for 𝑑≤5. The last row anticipates Theorem 5.6.
Table 3. Supremum 𝑀(𝑑, 𝑠) of 𝑒(𝐺) over finite supersoluble groups with 𝑑(𝐺) = 𝑑 and
𝑑(𝐺/𝐹(𝐺)) = 𝑠. The last row is 𝜅𝑠, the limit of 𝑀(𝑑, 𝑠) −𝑑 as 𝑑→∞.
𝑑
𝑠= 0
𝑠= 1
𝑠= 2
𝑠= 3
𝑠= 4
𝑠= 5
1
2.705211
2
3.936158
4.543397
5.324898
3
5.032946
5.619387
6.377767
7.238939
4
6.077199
6.650890
7.398173
8.251693
9.166499
5
7.098256
7.665088
8.406942
9.256912
10.169580
11.117780
𝜅𝑠
2.118457
2.678046
3.414562
4.261217
5.171978
6.119118
5.4. The constants
For 𝑠≥0 let
Then 𝜅0 = 𝜎. We write 𝜅 for 𝜅1. Shifting 𝑢 and 𝑡 by one gives
𝜅𝑠= 𝑠+ 1 + ∑
𝑢≥1
(
1 −∏
𝑝
∏
𝑡≥𝑢+ 1
(1 −𝑝−(𝑠+ 𝑡))
(𝑝−1)
𝑠)
.
(6)
11

--- page 12 of 16 ---
𝜅= 2 + ∑
𝑢≥2
(
1 −∏
𝑝
∏
𝑡≥𝑢+ 1
(1 −𝑝−𝑡)
𝑝−1)
= 2.678045…
Theorem 5.6. Let 𝐺≠1 be a finite supersoluble group.
None of these bounds is attained.
Proof. (a) Fix 𝑠 and 𝑢≥1. By (3),
𝐵𝑑, 𝑠(𝑑+ 𝑠+ 𝑢) = ∏
𝑝
(
(1 −𝑝−(𝑑+ 𝑠+ 𝑢))
𝑢+ 𝑑−1
∏
𝑡= 𝑢+ 1
(1 −𝑝−(𝑠+ 𝑡))
(𝑝−1)
𝑠)
.
When 𝑑 is replaced by 𝑑+ 1, the factor for 𝑝 is multiplied by
(1 −𝑝−(𝑑+ 𝑠+ 𝑢))
(𝑝−1)
𝑠−1(1 −𝑝−(𝑑+ 𝑠+ 𝑢+ 1)) < 1.
So 𝐵𝑑, 𝑠(𝑑+ 𝑠+ 𝑢) decreases strictly as 𝑑 increases. Its limit is the product in (6), since
∏𝑝(1 −𝑝−(𝑑+ 𝑠+ 𝑢)) →1. By Lemma 2.4, 𝑀(𝑑, 𝑠) −𝑑 increases strictly to 𝜅𝑠 as 𝑑→∞. By
Theorem 5.5, 𝑒(𝐺) < 𝑀(𝑑, 𝑠) < 𝑑+ 𝜅𝑠, and 𝜅𝑠 is best possible. The group 𝐺/𝐹(𝐺) is cyclic
when 𝑠 is 0 or 1, and 𝜅0 < 𝜅1 by the numerical values.
(b) We show that 𝜅𝑠−𝑠 decreases strictly as 𝑠 increases. Let 𝑦= 𝑝−(𝑠+ 𝑡). Then
(1 −𝑝−(𝑠+ 1 + 𝑡))
(𝑝−1)
𝑠+ 1
≥(1 −
𝑝−1
𝑝
𝑦)
(𝑝−1)
𝑠
> (1 −𝑦)
(𝑝−1)
𝑠
.
So each product in (6) increases strictly when 𝑠 is replaced by 𝑠+ 1, and the sum over 𝑢 de‐
creases. Now (b) follows from (a): 𝜅𝑠≤𝑠+ 𝜅0 for all 𝑠, 𝜅𝑠≤𝑠+ 𝜅1 −1 for 𝑠≥1, and by (a)
the constants are best possible already for 𝑠= 0 and for 𝑠= 1 respectively.
(c) Let 𝑑≥2 and 0 ≤𝑠< 𝑑. For 𝑘≥𝑑+ 𝑠+ 2 we have 𝐵𝑑, 𝑠(𝑘) ≥𝐵𝑑, 𝑠+ 1(𝑘) by (3), and
1 −𝐵𝑑, 𝑠(𝑑+ 𝑠+ 1) < 1. So
𝑀(𝑑, 𝑠) < 𝑑+ 𝑠+ 2 +
∑
𝑘≥𝑑+ 𝑠+ 2
(1 −𝐵𝑑, 𝑠+ 1(𝑘)) = 𝑀(𝑑, 𝑠+ 1).
Hence the supremum for given 𝑑≥2 is 𝑀(𝑑, 𝑑). For 𝑑≥3 we have, by (a) and the mono‐
tonicity in (b),
𝑀(𝑑, 𝑑) −2𝑑< 𝜅𝑑−𝑑≤𝜅3 −3 = 1.261217… < 𝜇.
For 𝑑= 1 the group is cyclic and 𝑒(𝐺) −2 < 𝜎1 −2 < 𝜇. This proves the bound, and 𝜇 is
best possible because 𝑀(2, 2) is a supremum. Finally, as in the proof of Lemma  5.3,
𝑀(𝑑, 𝑑) −2𝑑 lies between 1 and 𝜅𝑑−𝑑, and
𝑒(𝐺) < 𝑑(𝐺) + 𝜅𝑠, where 𝑠= 𝑠(𝐺). For each 𝑠≥0 the constant 𝜅𝑠 is best possible for the
supersoluble groups with 𝑠(𝐺) = 𝑠. In particular 𝑒(𝐺) < 𝑑(𝐺) + 𝜅 if 𝐺/𝐹(𝐺) is cyclic,
and 𝜅 is best possible for this class.
(a)
𝑒(𝐺) < 𝑑(𝐺) + 𝑠(𝐺) + 𝜎, and if 𝐺 is not nilpotent then 𝑒(𝐺) < 𝑑(𝐺) + 𝑠(𝐺) + 𝜅−1.
Here 𝜅−1 = 1.678045…, and neither constant can be replaced by a smaller one.
(b)
𝑒(𝐺) < 2𝑑(𝐺) + 𝜇, where 𝜇= 𝑀(2, 2) −4 = 1.324897…, and 𝜇 cannot be replaced by
a smaller number. For given 𝑑≥2 the supremum of 𝑒(𝐺) over all supersoluble groups
with 𝑑(𝐺) = 𝑑 is 𝑀(𝑑, 𝑑), and 𝑀(𝑑, 𝑑) −2𝑑→1 as 𝑑→∞.
(c)
12

--- page 13 of 16 ---
𝜅𝑑−𝑑≤1 + ∑
𝑢≥1
∑
𝑝2(1 −1
𝑝
)
𝑑
𝑝−𝑢−1 = 1 + 2 ∑
𝑝
(1 −1
𝑝
)
𝑑
1
𝑝(𝑝−1)
.
The last sum tends to 0 as 𝑑→∞, since each term does and the terms are at most
1/(𝑝(𝑝−1)). □
Remark 5.7. A bound on 𝑠(𝐺) is sufficient for a bound of the form 𝑑(𝐺) + 𝑐, but it is not
necessary. Let 𝑛≥2, let 𝑞1, …, 𝑞𝑛 be distinct odd primes and 𝐺= 𝐷𝑞1 × ⋯× 𝐷𝑞𝑛. Then
𝑑(𝐺) = 𝑠(𝐺) = 𝑛, and for 𝑘≥𝑛+ 1
𝑃𝐺(𝑘) =
𝑛−1
∏
𝑖= 0
(1 −2 𝑖−𝑘)
𝑛
∏
𝑖= 1
(1 −𝑞𝑖
1 −𝑘) > ∏
𝑝
𝑛−1
∏
𝑖= 0
(1 −𝑝𝑖−𝑘),
so that 𝑒(𝐺) < 𝑑(𝐺) + 𝜎 by the proof of Theorem 3.2. What Theorem 5.5 says is that 𝑑(𝐺)
and 𝑠(𝐺) alone permit nothing better than 𝑀(𝑑, 𝑠).
5.5. How many elements generate with positive probability
Theorem 5.8.
Proof. 
(a) 
Let 
𝑑= 𝑑(𝐺) 
and 
𝑠= 𝑠(𝐺). 
By 
the 
proof 
of 
Theorem 
5.5,
𝑃𝐺(𝑑+ 𝑠+ 1) > 𝐵𝑑, 𝑠(𝑑+ 𝑠+ 1). By the proof of Theorem  5.6(a) this is greater than the
product in (6) for 𝑢= 1, and by the proof of (b) that product increases with 𝑠. Its value for
𝑠= 0 is ∏𝑗≥2 𝜁(𝑗)−1 and its value for 𝑠= 1 is ∏𝑝∏𝑡≥3 (1 −𝑝−𝑡)𝑝−1.
(b) This was shown in the proof of Theorem 5.5: 𝑃𝐺𝑥(𝑑+ 𝑠) →0 as 𝑥→∞. □
So 𝑑(𝐺) + 𝑠(𝐺) + 1 is the least number of random elements that generates every supersolu‐
ble group with probability bounded away from zero, for each pair of values of 𝑑(𝐺) and
𝑠(𝐺). For nilpotent groups it is 𝑑(𝐺) + 1. When 𝐺/𝐹(𝐺) is cyclic and 𝐺 is not nilpotent it is
𝑑(𝐺) + 2, and 𝑑(𝐺) + 1 is not enough. In terms of 𝑑= 𝑑(𝐺) alone, the number is 2𝑑+ 1 for
𝑑≥2 and 2 for 𝑑= 1.
5.6. Bounds in terms of the derived quotient
One may prefer 𝑑(𝐺/𝐺′) to 𝑑(𝐺/𝐹(𝐺)) as the second invariant. It is easier to find but less
precise: for nilpotent 𝐺 it is 𝑑(𝐺), where 𝑠(𝐺) is 0. The sharp bounds are as follows. For
1 ≤𝑟≤𝑑 and 𝑑≥2 put
Let 𝐺≠1 be a finite supersoluble group. Then 𝑑(𝐺) + 𝑠(𝐺) + 1 random elements gener‐
ate 𝐺 with probability greater than
∏
𝑗≥2
𝜁(𝑗)
−1 = 0.435757…,
and if 𝐺 is not nilpotent, with probability greater than
∏
𝑝
∏
𝑡≥3
(1 −𝑝−𝑡)
𝑝−1 = 0.627994…
(a)
Let (𝑑, 𝑠) be admissible. For every 𝜀> 0 there is a finite supersoluble group 𝐺 with
𝑑(𝐺) = 𝑑 and 𝑠(𝐺) = 𝑠 which is generated by 𝑑+ 𝑠 random elements with probability
less than 𝜀.
(b)
13

--- page 14 of 16 ---
for 𝑘≥𝑑+ 𝑟+ 1, and let
𝑀′(𝑑, 𝑟) = 𝑑+ 𝑟+ 1 +
∑
𝑘≥𝑑+ 𝑟+ 1
(1 −𝐵′𝑑, 𝑟(𝑘)).
Theorem 5.9. Let 𝑑≥2 and 1 ≤𝑟≤𝑑. Then 𝑀′(𝑑, 𝑟) is the supremum of 𝑒(𝐺) over the fi‐
nite supersoluble groups 𝐺 with 𝑑(𝐺) = 𝑑 and 𝑑(𝐺/𝐺′) = 𝑟, and it is not attained. If 𝐺 is su‐
persoluble and 𝐺/𝐺′ is cyclic, then 𝑒(𝐺) < 𝑑(𝐺) + 𝜈, where 𝜈= 𝑀′(2, 1) −2 = 2.263560…,
and 𝜈 cannot be replaced by a smaller number.
Proof. Let 𝐺 be a supersoluble group with 𝑑(𝐺) = 𝑑 and 𝑑(𝐺/𝐺′) = 𝑟, and let 𝑠= 𝑠(𝐺). By
Lemma 5.2, 𝑠≤𝑟, the central type of order 𝑝 has multiplicity at most 𝑟, and there are at
most (𝑝−1)𝑠−1 ≤(𝑝−1)𝑟−1 non-central types of order 𝑝, each of multiplicity at most
𝑑−1. So, for 𝑘≥𝑑+ 𝑟+ 1, 𝑃𝐺(𝑘) > 𝐵′𝑑, 𝑟(𝑘), and 𝑒(𝐺) < 𝑀′(𝑑, 𝑟) follows as in
Theorem  5.5. Since 𝐵′𝑑, 𝑟(𝑘) ≥𝐵𝑑, 𝑟(𝑘), the number 𝑀′(𝑑, 𝑟) is finite. For the groups
𝐺(𝑑, 𝑟, 𝑟; 𝑥) of Lemma  5.4, 𝑃𝐺(𝑘) does not increase with 𝑥 and tends to 𝐵′𝑑, 𝑟(𝑘) for
𝑘≥𝑑+ 𝑟+ 1, and to 0 for 𝑘≤𝑑+ 𝑟 by the argument in the proof of Theorem 5.5, which
for 𝑠≥1 used only the non-central types. By Lemma 2.4, 𝑒(𝐺) →𝑀′(𝑑, 𝑟).
Let 𝑟= 1 and put 𝑅𝑑(𝑢) = 𝐵′𝑑, 1(𝑑+ 1 + 𝑢) for 𝑢≥1. Then
𝑅𝑑(𝑢) = ∏
𝑝
(
(1 −𝑝−(𝑑+ 1 + 𝑢))
𝑢+ 𝑑
∏
𝑡= 𝑢+ 2
(1 −𝑝−𝑡)
𝑝−2)
.
Put 𝑛= 𝑑+ 1 + 𝑢, so that 𝑛≥4. Then
𝑅𝑑+ 1(𝑢)
𝑅𝑑(𝑢)
= ∏
𝑝
(1 −𝑝−𝑛)
𝑝−3(1 −𝑝−𝑛−1).
The factor for 𝑝= 2 is (1 −2−𝑛−1)/(1 −2−𝑛) > 1 + 2−𝑛−1. The product of the other factors
is at least
1 −3−𝑛−1 −∑
𝑝≥5
((𝑝−3)𝑝−𝑛+ 𝑝−𝑛−1) ≥1 −3−𝑛−1 −∑
𝑝≥5
𝑝1 −𝑛.
Write 1 −𝑏𝑛 for the right-hand side and 𝑎𝑛= 2−𝑛−1. We need (1 + 𝑎𝑛)(1 −𝑏𝑛) > 1, that is,
𝑏𝑛< 𝑎𝑛/(1 + 𝑎𝑛). Now 𝑏4 =
1
243 + ∑𝑝≥5 𝑝−3 < 0.0169, and 𝑏𝑛+ 1 ≤1
3𝑏𝑛. On the other hand
𝑎𝑛/(1 + 𝑎𝑛) ≥32
33𝑎𝑛= 24 −𝑛/33 > 24 −𝑛⋅0.0303. So the condition holds for all 𝑛≥4. So
𝑅𝑑+ 1(𝑢) > 𝑅𝑑(𝑢) for all 𝑢≥1, and 𝑀′(𝑑, 1) −𝑑 decreases as 𝑑 increases from 2. Hence
𝑒(𝐺) < 𝑑(𝐺) + 𝜈 when 𝑑(𝐺) ≥2. When 𝑑(𝐺) = 1 the group is cyclic, 𝑒(𝐺) < 1 + 1.705212,
and the bound holds as well. □
𝐵′𝑑, 𝑟(𝑘) = ∏
𝑝
( 𝑟−1
∏
𝑖= 0
(1 −𝑝𝑖−𝑘)
𝑑−1
∏
𝑗= 1
(1 −𝑝𝑗−𝑘)
(𝑝−1)𝑟−1)
(7)
14

--- page 15 of 16 ---
Table 4. Supremum 𝑀′(𝑑, 𝑟) of 𝑒(𝐺) over finite supersoluble groups with
𝑑(𝐺) = 𝑑 and 𝑑(𝐺/𝐺′) = 𝑟.
𝑑
𝑟= 1
𝑟= 2
𝑟= 3
𝑟= 4
𝑟= 5
2
4.263561
5.324898
3
5.217468
6.247289
7.238939
4
6.191339
7.205749
8.188065
9.166499
5
7.177624
8.184447
9.162331
10.138151
11.117780
For 𝑑= 1 the group is cyclic and the supremum is 𝜎1 = 2.705211… We have
𝑀′(𝑑, 𝑑) = 𝑀(𝑑, 𝑑).
5.7. Numerical evidence from small groups
Lucas Huang has listed all groups of order at most 1000 of the form 𝑉⋊𝐻 with 𝐻 abelian
and 𝑉 a direct sum of non-trivial one-dimensional modules for 𝐻 (𝑉= 0 is allowed), 7795
groups in all. The largest excess in the list is 2.101074, for a group of order 972 with
𝑑(𝐺) = 2. This is below 𝜅, and the list by itself would suggest a bound of the form
𝑑(𝐺) + 𝑐. It misleads because the groups with large excess are very large. The group of or‐
der 972 is 𝐺(2, 2, 2; 3) in the notation of Lemma  5.4. The next group in that family,
𝐺(2, 2, 2; 5), has order 24 ⋅35 ⋅517, about 3 ⋅1015, and excess 2.469133. The first in the
family whose excess is greater than 𝜅 is 𝐺(2, 2, 2; 11), with excess 2.754747. The excess in
the family tends to 3.324898. No proof in this paper depends on the list.
6. How the constants were computed
Every constant in the paper is a finite sum of simple terms plus a sum over 𝑢≥1 of num‐
bers 1 −𝐵, where 𝐵 is a product over the primes. Each was computed in two ways.
First method. Taking logarithms in (3) and expanding gives
−log 𝐵𝑑, 𝑠(𝑘) = ∑
𝑙≥1
1
𝑙
(𝑍(𝑘𝑙) +
𝑘−1
∑
𝑡= 𝑘−𝑑+ 1
𝑠
∑
𝑖= 0
(−1)𝑠−𝑖(𝑠
𝑖
)𝑍(𝑡𝑙−𝑖)),
where 𝑍(𝑛) = ∑𝑝𝑝−𝑛= ∑𝑗≥1 𝜇(𝑗)𝑗−1log 𝜁(𝑗𝑛) is the prime zeta function. All arguments of
𝑍 that occur are at least 2. The primes below 100 were taken out and treated directly, and
the expansion was used only for the rest of the product. The terms omitted from it have to‐
tal less than 10−50. The arithmetic was done with 60 digits. The sum over 𝑢 was stopped at
𝑢= 99. By Lemma 5.3 the rest of it is less than 3 ⋅2−99, and the same bound holds for (6)
and (7). In (6) the product over 𝑡 was stopped after 129 terms, with an error of the same
small order.
Second method. The products were evaluated directly over the 1857859 primes up to
𝑁= 3 ⋅107. As in the proof of Lemma 5.3, leaving out the primes above 𝑁 changes the sum
over 𝑢 by at most
∑
𝑢≥1 ∑
𝑝> 𝑁2𝑝−𝑢−1 =
∑
𝑝> 𝑁
2
𝑝(𝑝−1)
< 2
𝑁< 7 ⋅10−8,
15

--- page 16 of 16 ---
and always makes the computed value too small. The sum over 𝑢 was stopped at 𝑢= 45,
with an error of less than 10−12.
The two methods agree within this margin for 𝛿, 𝛿′ and every entry of Tables 2, 3 and 4.
The values printed are those of the first method. A decimal followed by dots has been cut
off. The decimals in the tables, those after the sign ≈, and the excesses of single groups are
rounded to the nearest sixth place. A decimal without dots that stands in an inequality has
been rounded in the direction that keeps the inequality true. For 𝛿 and 𝛿′ the first method is
simpler, because the product over the primes is 𝜁(𝑘−1)−1, with the factor for 𝑝= 2 re‐
moved in the case of 𝛿′. The terms with 𝑘≥120 were dropped. They add less than 10−30.
Formula (2) was also compared with exact counts of generating 𝑘-tuples for 𝑘≤4 in 𝐷3,
𝐷4, 𝐷6, 𝐷9, 𝐷12 and the group 𝐶3
3 ⋊𝐶2
2 of Proposition 5.1 with 𝑑= 2. All agreed.
Acknowledgment
This work was supported by the Estancia Fund for Basic Mathematics under award EF-
2024-017.
References
Manzano Algebra, LLC, Albuquerque, New Mexico
June 2026
2020 Mathematics Subject Classification. Primary 20P05; Secondary 20D10, 20D15, 20F05.
Key words and phrases. random generation, expected number of generators, supersoluble groups, nilpotent
groups, dihedral groups.
V. Acciaro, The probability of generating some common families of finite groups, Utilitas
Math. 49 (1996), 243–254.
[1]
W. Gaschütz, Die Eulersche Funktion endlicher auflösbarer Gruppen, Illinois J. Math. 3 (1959),
469–476.
[2]
P. Hall, The Eulerian functions of a group, Quart. J. Math. 7 (1936), 134–151.
[3]
W. M. Kantor and A. Lubotzky, The probability of generating a finite classical group, Geom.
Dedicata 36 (1990), 67–87.
[4]
A. Lubotzky, The expected number of random elements to generate a finite group, J. Algebra
257 (2002), 452–459.
[5]
A. Lucchini, paper on the expected number of random elements that generate a finite group
whose Sylow subgroups are 𝑑-generated, about 2016. Citation unconfirmed.
[6]
A. Lucchini, F. Menegazzo and M. Morigi, paper on the probability of generating prosoluble
groups, about 2006. Citation unconfirmed.
[7]
C. Pomerance, paper on the expected number of random elements that generate a finite abelian
group, about 2001. Citation unconfirmed.
[8]
16
```

## random\_generation\_v8.tex

[Open the file](output/random_generation_v8.tex) · LaTeX, 47 KB

```
% random_generation_v8.tex   I. Lane, L. Huang, P. Le
% June 2026, version 8 (final paper, award EF-2024-017)
\documentclass[11pt]{amsart}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{amsmath,amssymb,amsthm}
\usepackage{booktabs}
\newtheorem{theorem}{Theorem}[section]
\newtheorem{lemma}[theorem]{Lemma}
\newtheorem{proposition}[theorem]{Proposition}
\newtheorem{corollary}[theorem]{Corollary}
\theoremstyle{definition}
\newtheorem{example}[theorem]{Example}
\newtheorem{remark}[theorem]{Remark}
\title{Random generation of nilpotent, dihedral and supersoluble groups}
\author{Igor Lane}
\author{Lucas Huang}
\author{Peggy Le}
\address{Manzano Algebra, LLC, Albuquerque, New Mexico}
\subjclass[2020]{Primary 20P05; Secondary 20D10, 20D15, 20F05}
\keywords{random generation, expected number of generators, supersoluble groups, nilpotent groups, dihedral groups}
\date{June 2026}
\begin{document}
\begin{abstract}
Let $e(G)$ be the expected number of elements that must be drawn from a
finite group $G$, uniformly at random and with replacement, before they
generate $G$, and let $d(G)$ be the least number of elements that
generate $G$. For nilpotent $G$ we prove $e(G)<d(G)+\sigma$ with the best
possible constant $\sigma\approx 2.118457$; for abelian groups we believe this to
be a theorem of Pomerance. We find $e(G)$ exactly for generalized
dihedral groups; its supremum over the dihedral groups is
$\approx 3.892587$. For supersoluble groups no bound of the form $d(G)$ plus a
constant holds. Let $s(G)=d(G/F(G))$, where $F(G)$ is the Fitting
subgroup. For each pair of values of $d(G)$ and $s(G)$ we find the least
upper bound of $e(G)$. It follows that $e(G)<d(G)+\kappa$ when $G/F(G)$ is
cyclic, that $e(G)<d(G)+s(G)+\kappa-1$ when $G$ is not nilpotent, and
that $e(G)<2d(G)+\mu$ always, with best possible constants
$\kappa\approx 2.678046$ and $\mu\approx 1.324898$. The least number of
random elements that generates every such group with probability bounded
away from zero is $d(G)+s(G)+1$. None of the bounds is attained.
\end{abstract}
\maketitle

\section{Introduction}

Draw elements $x_1,x_2,\dots$ independently and uniformly from a
finite group $G$, with replacement, and stop as soon as the elements
drawn generate $G$. Write $e(G)$ for the expected number of draws.
Plainly $e(G)\ge d(G)$, where $d(G)$ is the minimal number of
generators, and we call $e(G)-d(G)$ the \emph{excess} of $G$. The
question in this paper is how large the excess can be when $G$ runs
through a given class of groups.

Some restriction on the class is needed. Kantor and Lubotzky \cite{KL}
observed that the direct product of $n!/8$ copies of the alternating
group $A_n$ can be generated by two elements when $n$ is large,
while for any fixed $k$ the probability that $k$ random elements
generate it tends to $0$ as $n\to\infty$. Over all finite groups,
then, the excess is unbounded even when $d(G)=2$. Lubotzky \cite{Lubotzky}
gives a bound for all $G$ in terms of $d(G)$ and $\log\log|G|$.

At the other end are the nilpotent groups. Their excess is less than
$\sigma=2.118456\ldots$, whatever the order of the group and whatever the
number of generators (Section 3). Section 4 treats the generalized
dihedral groups, which are the simplest supersoluble groups that need
not be nilpotent. Section 5 turns to supersoluble groups in general.
There the excess is unbounded. The group
$C_3^{45}\rtimes C_2^4$ of Proposition~\ref{prop:three} needs four
generators and has excess $3.166847$, and the groups of the same kind
with $d$ generators have excess tending to infinity with $d$.

What decides the matter is a second invariant. Let $F(G)$ be the Fitting
subgroup of $G$ and put
\[s(G)=d(G/F(G)).\]
If $G$ is supersoluble then $G/F(G)$ is abelian, $0\le s(G)\le d(G)$,
and $s(G)=0$ exactly when $G$ is nilpotent. Our main results on
supersoluble groups are these.
\begin{enumerate}
\item For every pair $(d,s)$ that occurs, we give a formula for the
supremum $M(d,s)$ of $e(G)$ over the supersoluble groups with $d(G)=d$
and $s(G)=s$. The supremum is not attained (Theorem~\ref{thm:main}).
\item The form ``$d(G)$ plus a constant'' survives when $s(G)$ is
bounded. For each $s$ there is a best possible constant $\kappa_s$ with
$e(G)<d(G)+\kappa_s$ whenever $s(G)=s$. Here $\kappa_0=\sigma$, and
$\kappa=\kappa_1=2.678045\ldots$ is the constant for groups in which
$G/F(G)$ is cyclic (Theorem~\ref{thm:const}).
\item In general $e(G)<d(G)+s(G)+\sigma$, and
$e(G)<d(G)+s(G)+\kappa-1$ if $G$ is not nilpotent. In terms of $d(G)$
alone, $e(G)<2d(G)+\mu$ with $\mu=1.324897\ldots$ All these constants are best
possible (Theorem~\ref{thm:const}).
\item With $d(G)+s(G)+1$ random elements the probability of generating
$G$ is greater than $0.435757$ for every supersoluble $G\ne 1$. With one
element fewer it can be arbitrarily small, for every possible pair of
values of $d(G)$ and $s(G)$ (Theorem~\ref{thm:prob}).
\end{enumerate}
Theorem~\ref{thm:derived} gives the sharp bounds in terms of $d(G)$ and
$d(G/G')$ instead. Table~\ref{tab:1} collects the constants.

\begin{table}[ht]
\caption{Supremum of the excess $e(G)-d(G)$ over each class, to the nearest sixth decimal.}\label{tab:1}
\begin{tabular}{llll}
\toprule
Class & Supremum & Attained? & Reference \\
\midrule
Cyclic groups & $1.705211$ & no & Table~\ref{tab:2}, $d=1$ \\
Nilpotent groups & $2.118457$ & no & Theorem~\ref{thm:nil} \\
Dihedral groups $D_n$, $n\ge 3$ odd & $1.482504$ & no & Theorem~\ref{thm:dih} \\
Dihedral groups $D_n$, $n\ge 3$ & $1.892587$ & no & Theorem~\ref{thm:dih} \\
Supersoluble groups & $\infty$ & -- & Proposition~\ref{prop:three} \\
Supersoluble, $G/F(G)$ cyclic & $2.678046$ & no & Theorem~\ref{thm:const} \\
Supersoluble, $G/G'$ cyclic & $2.263561$ & no & Theorem~\ref{thm:derived} \\
Supersoluble, $d(G)=2$ & $3.324898$ & no & Theorem~\ref{thm:main} \\
\bottomrule
\end{tabular}
\end{table}

\subsection*{Earlier work}
Formula (2) below is due to Gasch\"utz \cite{Gaschutz} and goes back
to Hall \cite{Hall}. The bound $e(G)<d(G)+\sigma$ for \emph{abelian}
groups, with the same constant and the statement that it is best
possible, was as we recall it proved by Pomerance \cite{Pomerance}; the
nilpotent case follows at once, because
$e(G)=e(G/\Phi(G))$ and $G/\Phi(G)$ is abelian when $G$ is nilpotent. We therefore claim no priority for
Section 3, and give the proof in full because Section 5 is built on it.

Lucchini \cite{Lucchini} proved, again as we recall it, that $e(G)\le D+2.875065\ldots$
for every finite group $G$ all of whose Sylow subgroups can be generated by
$D$ elements. The hypothesis is on the Sylow subgroups. It cannot be
replaced by $d(G)\le D$: the Kantor--Lubotzky example shows this for finite groups
in general, and Proposition~\ref{prop:three} shows it for supersoluble
groups. For nilpotent $G$ the largest $d(P)$ over the
Sylow subgroups $P$ is $d(G)$, and Lucchini's theorem then gives $d(G)$ plus a
constant, with a constant larger than $\sigma$. It does not give Section 5, where the Sylow subgroups may need
many more than $d(G)$ generators.

The question for which $k$ the probability of generation is positive in free
prosoluble groups was studied by Lucchini, Menegazzo and Morigi
\cite{LMM}. We have not been able to check whether the threshold
$2d+1$ in Theorem~\ref{thm:prob} can be read off from that
work, and claim no priority for that number. The entries \cite{Lucchini}, \cite{LMM} and \cite{Pomerance} are
quoted from memory and are marked as unconfirmed in the list of references.
No proof in this paper depends on them.

\section{Notation and preliminaries}

All groups are finite. $D_n$ is the dihedral group of order $2n$,
$C_n$ is the cyclic group of order $n$, $\Phi(G)$ is the Frattini
subgroup, $F(G)$ the Fitting subgroup and $G'$ the derived subgroup. The letter $p$ always stands
for a prime, and a product or sum over $p$ with no other condition is
over all primes. $P_G(k)$ is the probability that $k$ elements of
$G$, drawn independently and uniformly with replacement, generate
$G$; we set $P_G(0)=1$ if $G=1$ and $P_G(0)=0$ otherwise. Since
more than $k$ draws are needed exactly when the first $k$ do not
generate,
\begin{equation}\tag{1}
e(G)=\sum_{k\ge 0}\left(1-P_G(k)\right).
\end{equation}
For numbers $x_i\in[0,1]$ we shall often use
\[1-\sum_i x_i\ \le\ \prod_i(1-x_i)\ \le\ \exp\left(-\sum_i x_i\right),\]
and in particular $(1-x)^n\ge 1-nx$ for $n\ge 1$.

\begin{lemma}\label{lem:quot}
Let $N$ be a normal subgroup of $G$. Then $P_G(k)\le P_{G/N}(k)$
for all $k$, so $e(G)\ge e(G/N)$. If $N\le\Phi(G)$ then equality
holds throughout, and $d(G)=d(G/N)$.
\end{lemma}

\begin{proof}
If $x_1,\dots,x_k$ generate $G$ then their images generate $G/N$,
and the images of independent uniform elements of $G$ are independent
and uniform in $G/N$. If $N\le\Phi(G)$ and the images generate
$G/N$, then $\langle x_1,\dots,x_k\rangle N=G$, and so
$\langle x_1,\dots,x_k\rangle=G$.
\end{proof}

A chief factor $H/K$ of $G$ is \emph{complemented} if it has a
complement in $G/K$. In a supersoluble group
every chief factor has prime order. A chief factor $N=H/K$ of prime order is either
complemented or contained in $\Phi(G/K)$, and not both: if a maximal subgroup
$M$ of $G/K$ does not contain $N$ then $MN=G/K$ and $M\cap N=1$, and
a complement of $N$ is a proper subgroup whose product with $N$ is $G/K$.

\begin{lemma}[Gasch\"utz {\cite{Gaschutz}}]\label{lem:gasch}
Let $G$ be a finite supersoluble group and fix a chief series of
$G$. Let $A_1,\dots,A_r$ represent the $G$-isomorphism classes of
the complemented factors in the series. Let $p_i=|A_i|$, let $m_i$
be the number of complemented factors in the series that are
$G$-isomorphic to $A_i$, and let $\theta_i=0$ if $A_i$ is
central and $\theta_i=1$ if it is not. Then for all $k\ge 0$
\begin{equation}\tag{2}
P_G(k)=\prod_{i=1}^{r}\ \prod_{j=0}^{m_i-1}\left(1-p_i^{\,\theta_i+j-k}\right).
\end{equation}
The numbers $r$, $p_i$, $m_i$, $\theta_i$ do not depend on the
series chosen.
\end{lemma}

This is the supersoluble case of Gasch\"utz's formula for the Eulerian
function of a finite soluble group; the function itself goes back to
Hall \cite{Hall}. We include a short proof so that the paper can be
checked without other sources.

\begin{proof}
For a group $Q$ and an $\mathbb F_pQ$-module $A$ let $\mathrm{Der}(Q,A)$ be
the group of maps $\delta\colon Q\to A$ with $\delta(gh)=\delta(g)+g\delta(h)$.

\emph{Step 1. Let $Q$ be supersoluble, let $A$ be an $\mathbb F_pQ$-module of
order $p$, let $\theta=0$ if $A$ is trivial and $\theta=1$ if not,
and let $m$ be the number of complemented factors $Q$-isomorphic to
$A$ in a chief series of $Q$. Then $|\mathrm{Der}(Q,A)|=p^{\theta+m}$.}
In particular $m$ does not depend on the series. We use induction on
$|Q|$; for $Q=1$ both sides are $1$. Let $N$ be the last non-trivial
term of the series, so that $|N|$ is prime.

Suppose first that $N$ acts non-trivially on $A$. Then $\theta=1$, the
order of $N$ divides $p-1$, and no non-zero element of $A$ is fixed by $N$. Let
$\delta\in\mathrm{Der}(Q,A)$. As $|N|$ is prime to $p$, the restriction of $\delta$
to $N$ is inner, and after subtracting an inner derivation of $Q$ we may
assume that $\delta$ vanishes on $N$. For $g\in Q$ and $n\in N$ write
$ng=gn'$ with $n'\in N$. Then
$n\delta(g)=\delta(ng)=\delta(gn')=\delta(g)$, so $\delta(g)=0$. Hence
all derivations are inner, and since no non-zero element of $A$ is
fixed by $Q$ there are $|A|=p$ of them. On the other hand
$m=0$, because $N$ acts trivially on itself and on every factor of the series above it.

Suppose next that $N$ acts trivially on $A$. The derivations that vanish on
$N$ are those of $Q/N$, and by induction there are $p^{\theta+m'}$ of
them, where $m'$ counts the complemented factors above $N$ that
are $Q$-isomorphic to $A$. If $\delta\in\mathrm{Der}(Q,A)$, $n\in N$ and $g\in Q$ then
$\delta(gng^{-1})=\delta(g)+g\delta(n)-(gng^{-1})\delta(g)=g\delta(n)$,
so restriction to $N$ maps $\mathrm{Der}(Q,A)$ into
$\mathrm{Hom}_Q(N,A)$. This group is trivial unless $N$ is $Q$-isomorphic to $A$,
and then it has order $p$. It remains to show that, when $N$ is $Q$-isomorphic to $A$, some derivation is non-zero on
$N$ exactly when $N$ is complemented. If $\delta$ is
non-zero on $N$, let $D=\{g\in Q:\delta(g)=0\}$. This is a subgroup with
$D\cap N=1$, and $\delta(g)=\delta(h)$ if and only if $g^{-1}h\in D$,
so $|Q:D|\le p$ and $D$ is a complement of $N$. Conversely, if $D$ is a complement
and $\alpha\colon N\to A$ is a $Q$-isomorphism, then $nd\mapsto\alpha(n)$ $(n\in N,\ d\in D)$ is a
derivation. This proves Step 1.

\emph{Step 2.} We prove (2) by induction on $|G|$; for $G=1$ the product is
empty. Let $N$ be the last non-trivial term of the chief series, $|N|=p$. If $N$
is not complemented then $N\le\Phi(G)$, and (2) for $G$ is (2) for
$G/N$ by Lemma~\ref{lem:quot}. Let $N$ be complemented, let $\theta$ be its
value of $\theta_i$, and let $m'$ be the number of complemented factors above $N$ that are
$G$-isomorphic to $N$. Take a $k$-tuple that generates $G/N$. It
has $p^k$ lifts to $G$. A lift that does not generate $G$ generates a
subgroup $S\ne G$ with $SN=G$, that is, a complement of $N$. Conversely each complement of $N$ contains exactly
one lift of the tuple, and this lift generates it. So the number of
lifts that do not generate $G$ is the number of complements of $N$ in $G$, which
is $|\mathrm{Der}(G/N,N)|=p^{\theta+m'}$ by Step 1. Therefore
$P_G(k)=P_{G/N}(k)(1-p^{\theta+m'-k})$. The new factor is the one with $j=m'$ in (2)
for the type of $N$.
\end{proof}

By the \emph{type} of a complemented chief factor we mean its
$G$-isomorphism class, and by the \emph{multiplicity} of the type the
number $m_i$.

\begin{lemma}\label{lem:d}
In the notation of Lemma~\ref{lem:gasch}, $d(G)=\max_i\,(m_i+\theta_i)$ for every
finite supersoluble group $G\ne 1$.
\end{lemma}

\begin{proof}
$d(G)$ is the least $k$ with $P_G(k)>0$. For
$k\ge\max_i(m_i+\theta_i)$ every exponent in (2) is negative, so every
factor is positive. Let $1\le k<m_i+\theta_i$ for some $i$. Then
$j=k-\theta_i$ satisfies $0\le j\le m_i-1$, and the corresponding
factor is $0$.
\end{proof}

Several proofs below let a family of groups grow and pass to the limit in
(1). The next lemma justifies the step.

\begin{lemma}\label{lem:lim}
For $k\ge 0$ let $f_1(k)\le f_2(k)\le\cdots$ be numbers in $[0,1]$ with
limit $f(k)$. Then $\sum_k f_n(k)\to\sum_k f(k)$ as $n\to\infty$,
whether or not the last sum is finite. In particular, if $G_1,G_2,\dots$ are
groups such that $P_{G_n}(k)$ is non-increasing in $n$ for every $k$, with
limit $P(k)$, then $e(G_n)\to\sum_{k\ge 0}(1-P(k))$.
\end{lemma}

\begin{proof}
For every $K$ we have
$\sum_{k\le K}f(k)=\lim_n\sum_{k\le K}f_n(k)\le\lim_n\sum_k f_n(k)\le\sum_k f(k)$.
Let $K\to\infty$. (This is the monotone convergence theorem for series.) The
second statement is the case $f_n(k)=1-P_{G_n}(k)$.
\end{proof}

\begin{example}\label{ex:c6}
Let $G=C_6$. There are two complemented factors, both central, of
orders $2$ and $3$, and $P_G(k)=(1-2^{-k})(1-3^{-k})$. Summing (1)
as geometric series gives
$e(C_6)=1+1+\tfrac12-\tfrac15=\tfrac{23}{10}$.
\end{example}

\begin{example}\label{ex:s3}
Let $G=S_3=D_3$. The factor of order $2$ is central and the factor of
order $3$ is not, so $P_G(k)=(1-2^{-k})(1-3^{1-k})$. This is $0$ for
$k=0$ and $k=1$, and $d(S_3)=2$ in agreement with Lemma~\ref{lem:d}. For $k\ge 1$ we have
$1-P_G(k)=2^{-k}+3^{1-k}-3\cdot 6^{-k}$, and so
$e(S_3)=1+1+\tfrac32-\tfrac35=\tfrac{29}{10}$.
\end{example}

\section{Nilpotent groups}

\begin{theorem}\label{thm:nilP}
Let $G$ be a finite nilpotent group, and for each prime $p$ let
$d_p$ be the minimal number of generators of the Sylow $p$-subgroup
of $G$. Then
\[P_G(k)=\prod_{p}\ \prod_{i=0}^{d_p-1}\left(1-p^{\,i-k}\right),\qquad d(G)=\max_p d_p .\]
\end{theorem}

\begin{proof}
By Lemma~\ref{lem:quot} we may replace $G$ by $G/\Phi(G)$, which is the direct
product of the elementary abelian groups $C_p^{d_p}$. Elements
generate a direct product of groups of coprime orders exactly when their
components generate every factor, so $P_G(k)$ is the product over
$p$ of the probability that $k$ random vectors span
$\mathbb F_p^{d_p}$. This is the probability that a random
$d_p\times k$ matrix over $\mathbb F_p$ has linearly independent
rows, which is $\prod_{i=0}^{d_p-1}(1-p^{i-k})$. It is positive exactly when
$k\ge d_p$ for every $p$.
\end{proof}

\begin{theorem}\label{thm:nil}
Let
\[\sigma=1+\sum_{u\ge 1}\left(1-\prod_{j\ge u+1}\zeta(j)^{-1}\right)=2.118456\ldots\]
Then $e(G)<d(G)+\sigma$ for every finite nilpotent group $G$, and
$\sigma$ cannot be replaced by a smaller number. For $d\ge 1$ let
\[\sigma_d=d+1+\sum_{k\ge d+1}\left(1-\prod_{j=k-d+1}^{k}\zeta(j)^{-1}\right).\]
Then $e(G)<\sigma_d$ for every finite nilpotent group $G$ with $d(G)=d$, and $\sigma_d$
cannot be replaced by a smaller number.
\end{theorem}

\begin{proof}
If $G=1$ then $e(G)=d(G)=0$. Let $d=d(G)\ge 1$. Since $d_p\le d$ for every $p$, and $d_p=0$ for all but finitely many $p$, Theorem~\ref{thm:nilP}
gives, for $k\ge d+1$,
\[P_G(k)\ >\ \prod_p\prod_{i=0}^{d-1}\left(1-p^{\,i-k}\right)=\prod_{j=k-d+1}^{k}\zeta(j)^{-1}\ >\ \prod_{j\ge k-d+1}\zeta(j)^{-1}.\]
For $k\le d$ we use only $1-P_G(k)\le 1$, which accounts for $d+1$
terms of (1). Writing $k=d+u$ in the remaining terms gives
$e(G)<\sigma_d<d+\sigma$. The series for $\sigma$ converges, because
$1-\prod_{j\ge u+1}\zeta(j)^{-1}\le\sum_{j\ge u+1}(\zeta(j)-1)$, which is at most a constant
times $2^{-u}$.

For the second statement let $x\ge 2$, let $m$ be the product of the
primes $p\le x$, and let $G_{x}=C_m^{\,d}$. Then $d(G_x)=d$, and
$P_{G_x}(k)=\prod_{p\le x}\prod_{i=0}^{d-1}(1-p^{i-k})$. For fixed $k$ this does not increase
with $x$. It is $0$ for $k<d$. As
$x\to\infty$ it tends to $0$ for $k=d$, because the factors with $i=d-1$ are $1-1/p$ and
$\sum_p 1/p$ diverges, and to $\prod_{j=k-d+1}^{k}\zeta(j)^{-1}$ for
$k\ge d+1$. By Lemma~\ref{lem:lim}, $e(G_x)$ tends to $\sigma_d$. Finally
\[\sigma_d-d=1+\sum_{u\ge 1}\left(1-\prod_{j=u+1}^{u+d}\zeta(j)^{-1}\right),\]
where each term increases with $d$ to the corresponding term of $\sigma$. By
Lemma~\ref{lem:lim} again, $\sigma_d-d\to\sigma$ as $d\to\infty$.
\end{proof}

The bounds are not attained, since the inequalities are strict. Table~\ref{tab:2} gives the first few $\sigma_d$.

\begin{table}[ht]
\caption{Supremum $\sigma_d$ of $e(G)$ over finite nilpotent groups $G$ with $d(G)=d$.}\label{tab:2}
\begin{tabular}{lll}
\toprule
$d$ & $\sigma_d$ & $\sigma_d-d$ \\
\midrule
1 & 2.705211 & 1.705211 \\
2 & 3.936158 & 1.936158 \\
3 & 5.032946 & 2.032946 \\
4 & 6.077199 & 2.077199 \\
5 & 7.098256 & 2.098256 \\
6 & 8.108484 & 2.108484 \\
\bottomrule
\end{tabular}
\end{table}

\section{Generalized dihedral groups}

For an abelian group $A$ let
$\mathrm{Dih}(A)=A\rtimes\langle s\rangle$, where $s^2=1$ and
$sas^{-1}=a^{-1}$ for all $a\in A$. Thus $\mathrm{Dih}(C_n)=D_n$.
The elements of $A$ are called rotations and those of the coset $As$
reflections.

\begin{theorem}\label{thm:dihP}
Let $A$ be a finite abelian group. Then for all $k\ge 1$
\[P_{\mathrm{Dih}(A)}(k)=\left(1-2^{-k}\right)\,P_A(k-1).\]
\end{theorem}

\begin{proof}
Let $x_1,\dots,x_k$ be random elements of $\mathrm{Dih}(A)$. They
cannot generate unless at least one of them is a reflection, and this
happens with probability $1-2^{-k}$. Suppose that it does, and let
$x_i=as$ be the first reflection among them. For $j\ne i$ put
$y_j=x_j$ if $x_j$ is a rotation and $y_j=x_jx_i^{-1}$ if it is a
reflection. Every $y_j$ is in $A$, and
$\langle x_1,\dots,x_k\rangle=\langle x_i,\ y_j\ (j\ne i)\rangle$. As
$x_i$ has order $2$ and inverts $A$, it normalizes every subgroup
of $A$, so this group is $B\langle x_i\rangle$ with
$B=\langle y_j\ (j\ne i)\rangle$, and it meets $A$ in $B$. It is
therefore the whole group exactly when $B=A$. Given the index $i$,
given which of the $x_j$ are reflections, and given $x_i$, the
$k-1$ elements $y_j$ are independent and uniform on $A$. So the
conditional probability that $B=A$ is $P_A(k-1)$.
\end{proof}

In particular $d(\mathrm{Dih}(A))=d(A)+1$.

\begin{remark}\label{rem:even}
There is no restriction on the order of $A$. If $|A|$ is even the reflections
fall into several conjugacy classes, but the proof uses only two properties of $x_i$, that its
order is $2$ and that it inverts $A$, and every reflection has both. The conditional
probability is the same whichever reflection $x_i$ is. For example, the
theorem gives $P_{D_4}(2)=\tfrac34\cdot\tfrac12=\tfrac38$. A direct count agrees: an ordered pair generates
$D_4$ exactly if it consists of two reflections from different classes
($8$ pairs) or of a reflection and a rotation of order $4$, in either order ($16$ pairs), and
of the $64$ pairs these are $24$.
\end{remark}

We turn to the dihedral groups themselves.

\begin{theorem}\label{thm:dih}
Let
\[\delta=3+\sum_{k\ge 3}\left(1-(1-2^{-k})\,\zeta(k-1)^{-1}\right)=3.892586\ldots\]
and
\[\delta'=3+\sum_{k\ge 3}\left(1-(1-2^{-k})\prod_{p>2}\left(1-p^{\,1-k}\right)\right)=3.482503\ldots\]
Then $e(D_n)<\delta$ for every $n\ge 3$, and $e(D_n)<\delta'$ for every odd $n\ge 3$.
Neither number can be replaced by a smaller one.
\end{theorem}

\begin{proof}
By Theorem~\ref{thm:dihP} and Theorem~\ref{thm:nilP}, for $k\ge 1$
\[P_{D_n}(k)=(1-2^{-k})\prod_{p\mid n}\left(1-p^{\,1-k}\right).\]
If $n$ is even, the prime $2$ contributes both $1-2^{-k}$ and $1-2^{1-k}$. As
only finitely many primes divide $n$,
\[P_{D_n}(k)\ >\ (1-2^{-k})\prod_{p}\left(1-p^{\,1-k}\right)=(1-2^{-k})\,\zeta(k-1)^{-1}\qquad(k\ge 3).\]
If $n$ is odd, the same holds with the product taken over $p>2$ only. The terms of (1)
with $k\le 2$ contribute at most $3$, and both bounds follow.

Let $n_x$ be the product of the primes $p\le x$, where $x\ge 3$. Then
$P_{D_{n_x}}(k)$ does not increase with $x$. It is $0$ for $k\le 1$, it tends to $0$ for
$k=2$, because $\prod_{p\le x}(1-1/p)\to 0$, and to $(1-2^{-k})\zeta(k-1)^{-1}$ for $k\ge 3$.
By Lemma~\ref{lem:lim}, $e(D_{n_x})\to\delta$. Taking the product of the odd
primes up to $x$ instead gives $\delta'$.
\end{proof}

The second bound can fail when $n$ is even, and the smallest example is $n=6$:
$e(D_6)=\tfrac{1181}{330}=3.578787\ldots$, and this is larger than $\delta'$.

\begin{corollary}\label{cor:dih}
Let $A\ne 1$ be a finite abelian group. Then
$e(\mathrm{Dih}(A))<e(A)+1+2^{-d(A)}$.
\end{corollary}

\begin{proof}
By (1) and Theorem~\ref{thm:dihP},
\[e(\mathrm{Dih}(A))=1+\sum_{j\ge 0}\left(1-(1-2^{-j-1})P_A(j)\right)=1+e(A)+\sum_{j\ge d(A)}2^{-j-1}P_A(j),\]
because $P_A(j)=0$ for $j<d(A)$. Since $P_A(j)<1$, the last sum is
less than $\sum_{j\ge d(A)}2^{-j-1}=2^{-d(A)}$.
\end{proof}

\begin{remark}\label{rem:two}
By Theorem~\ref{thm:dih} the excess of a dihedral group is less than
$1.892587$. The excess of a two-generator supersoluble group can be much larger, but is
always less than $3.324898$, and this is best possible (Section 5). Acciaro \cite{Acciaro} gives
generation probabilities for some common families of groups. Theorems~\ref{thm:nilP}
and~\ref{thm:dihP} are of the same elementary kind, and we claim no
priority for them.
\end{remark}

\section{Supersoluble groups}

\subsection{The excess is unbounded}

\begin{proposition}\label{prop:three}
Let $d\ge 2$, let $H=C_2^d$, and let $V$ be the direct sum of the $2^d-1$ non-trivial
$\mathbb F_3H$-modules of order $3$, each taken $d-1$ times. Let $G=V\rtimes H$. Then $G$ is
supersoluble, $d(G)=d$, and
\[e(G)-d(G)\ \ge\ (1-\exp(-1))\left\lfloor\log_3(2^d-1)\right\rfloor .\]
Hence there is no constant $c$ such that $e(G)\le d(G)+c$ for all finite supersoluble groups $G$.
\end{proposition}

\begin{proof}
A module of order $3$ for $H$ is given by a homomorphism from $H$ to
$\mathbb F_3^\times=\{1,-1\}$, two modules are isomorphic only if the homomorphisms are equal,
and there are $2^d$ homomorphisms. Refine $1<V<G$ to a
chief series through partial sums of the given modules. The factors in $V$ are complemented, each by the product of $H$ with the remaining summands.
They are non-central and form $2^d-1$ types, each of multiplicity
$d-1$. The factors above $V$ are central of order $2$, and $d$
in number, all complemented. By Lemma~\ref{lem:d}, $d(G)=\max(d,(d-1)+1)=d$, and by (2)
\[P_G(k)=\prod_{i=0}^{d-1}\left(1-2^{\,i-k}\right)\cdot\prod_{j=1}^{d-1}\left(1-3^{\,j-k}\right)^{2^d-1}\qquad(k\ge d).\]
Let $l=\lfloor\log_3(2^d-1)\rfloor$, so that $l\ge 1$. If $d\le k\le d-1+l$ then, from the factor with $j=d-1$,
\[P_G(k)\le\left(1-3^{\,d-1-k}\right)^{2^d-1}\le\exp\left(-(2^d-1)3^{\,d-1-k}\right)\le\exp(-1).\]
The $d$ terms of (1) with $k<d$ are equal to $1$, and each of the $l$ terms with $d\le k\le d-1+l$ is at least $1-\exp(-1)$.
\end{proof}

For $d=4$ this is a group of order $2^4\cdot 3^{45}$, and formula (2) gives
$e(G)-d(G)=3.166847\ldots$

A chief factor of order $p$ is a module on which each element of $G$ acts as a scalar, and there are
only $p-1$ scalars. But the type of the factor is determined by the whole
homomorphism $G\to\mathbb F_p^\times$, not by a single scalar, and the number of homomorphisms grows with the
number of generators of $G/F(G)$. This is what the next lemma measures.

\subsection{Counting the types}

For a supersoluble group $G$ put $s(G)=d(G/F(G))$.

\begin{lemma}\label{lem:types}
Let $G\ne 1$ be supersoluble, $d=d(G)$, $s=s(G)$ and $r=d(G/G')$.
\begin{enumerate}
\item[(a)] $G/F(G)$ is abelian, $0\le s\le r\le d$, and $s=0$ if and only if $G$ is nilpotent. If
$s\ge 1$ then $d\ge 2$.
\item[(b)] For each prime $p$ there are at most $(p-1)^s-1$ types of non-central complemented chief
factors of order $p$, and each has multiplicity at most $d-1$.
\item[(c)] For each prime $p$ the central type of order $p$ has multiplicity $d_p$, the minimal number of generators
of the Sylow $p$-subgroup of $G/G'$. In particular its multiplicity is at most $r$.
\end{enumerate}
\end{lemma}

\begin{proof}
(a) Fix a chief series of $G$ and let $C$ be the intersection of the
centralizers in $G$ of its factors. We show that $C=F(G)$. The group $C$ is nilpotent, since
intersecting the series with $C$ gives a central series of $C$; so $C\le F(G)$. Conversely
let $H/K$ be a factor of the series, put $N=H/K$ and let $E$ be the image of $F(G)$ in $G/K$. If $N\cap E=1$ then $N$ and $E$ commute. If not, then
$N\le E$ because $N$ is minimal normal. As $E$ is nilpotent, $N\cap Z(E)\ne 1$, and so $N\le Z(E)$. In both cases $F(G)$
centralizes $H/K$, so $F(G)\le C$.

For a factor of order $p$, $G$ modulo its centralizer embeds in
$\mathbb F_p^\times$. So $G/F(G)$ is abelian. It is therefore a
quotient of $G/G'$, which gives $s\le r\le d$. Clearly $s=0$ if and only if $G=F(G)$. If $d=1$ then $G$ is cyclic,
and $s=0$.

(b) A non-central factor of order $p$ is an $\mathbb F_pG$-module given by a non-trivial homomorphism
$\lambda\colon G\to\mathbb F_p^\times$, and two factors are $G$-isomorphic if and only if they give the same
$\lambda$. By the proof of (a), $F(G)\le\ker\lambda$. So $\lambda$ is determined by the images of $s$ elements that generate
$G$ modulo $F(G)$. This leaves at most $(p-1)^s$ homomorphisms, one of which is trivial. The
multiplicity is at most $d-1$ by Lemma~\ref{lem:d}, since $\theta_i=1$.

(c) By Lemma~\ref{lem:gasch} we may use a chief series that passes through $G'$ and through the
subgroup $L$ with $L/G'=\Phi(G/G')$. Let $H/K$ be a central complemented factor and $M/K$ a complement of it in $G/K$. Since $H/K$
is central, $M$ is normal in $G$, and $G/M\cong H/K$ is abelian, so $G'\le M$. If
$H\le G'$ this would give $H\le M$, which is false. So no such factor lies below $G'$. A factor $H/K$ with
$G'\le K<H\le L$ is contained in $\Phi(G/K)$ and is not complemented. Finally $G/L$ is
the direct product of the groups $C_p^{d_p}$. All its chief factors are central and complemented, and $d_p$ of them have order $p$.
\end{proof}

\subsection{The sharp bound}

Call a pair $(d,s)$ of integers \emph{admissible} if either $s=0$ and $d\ge 1$, or $1\le s\le d$ and
$d\ge 2$. By Lemma~\ref{lem:types} the pair $(d(G),s(G))$ is
admissible for every supersoluble $G\ne 1$. For an admissible pair and $k\ge d+s+1$ put
\begin{equation}\tag{3}
B_{d,s}(k)=\prod_p\left(\left(1-p^{-k}\right)\prod_{t=k-d+1}^{k-1}\left(1-p^{-t}\right)^{(p-1)^s}\right),
\end{equation}
and let
\begin{equation}\tag{4}
M(d,s)=d+s+1+\sum_{u\ge 1}\left(1-B_{d,s}(d+s+u)\right).
\end{equation}
For $s=0$ the product (3) is $\prod_{t=k-d+1}^{k}\zeta(t)^{-1}$, so that $M(d,0)=\sigma_d$.

\begin{lemma}\label{lem:conv}
Let $(d,s)$ be admissible and $u\ge 1$. Then
$0<1-B_{d,s}(d+s+u)<3\cdot 2^{-u}$ and $B_{d,s}(d+s+u)>0$. In particular
$M(d,s)$ is finite.
\end{lemma}

\begin{proof}
Let $k=d+s+u$. The sum over all factors $1-y$ in (3) of the numbers $y$, with
multiplicity, is
\[\sum_p\left(p^{-k}+(p-1)^s\sum_{t=k-d+1}^{k-1}p^{-t}\right)\ \le\ \sum_p\sum_{t\ge s+u+1}p^{\,s-t}\ \le\ 2\sum_p p^{-u-1}.\]
Since every $y$ is less than $1$ and the sum is finite, the product is positive. Moreover $\sum_pp^{-u-1}$
is less than $2^{-u-1}+\int_2^\infty x^{-u-1}\,dx=2^{-u}(\tfrac12+\tfrac1u)\le\tfrac32\cdot 2^{-u}$. The upper bound follows from
$\prod(1-y)\ge 1-\sum y$.
\end{proof}

We now construct the groups that show the bounds to be best possible.

\begin{lemma}\label{lem:family}
Let $1\le r\le d$ and $0\le s\le r$, where $d\ge 2$ if $s\ge 1$ and $r=d$ if $s=0$. Let $x\ge 3$, and let $m$ be the
least common multiple of the numbers $p(p-1)$ for $p\le x$. Let $H=C_m^{\,r}$ with standard generators
$h_1,\dots,h_r$. For $p\le x$ let $X_p$ be the set of homomorphisms
$\lambda\colon H\to\mathbb F_p^\times$ with $\lambda(h_i)=1$ for all $i>s$, and let $V$ be the direct sum, over all $p\le x$ and all non-trivial
$\lambda\in X_p$, of $d-1$ copies of the $\mathbb F_pH$-module of order $p$ given by $\lambda$. Let
$G=G(d,r,s;x)=V\rtimes H$. Then $G$ is supersoluble, $d(G)=d$, $d(G/G')=r$, $s(G)=s$, and
\begin{equation}\tag{5}
P_G(k)=\prod_{p\le x}\left(\prod_{i=0}^{r-1}\left(1-p^{\,i-k}\right)\prod_{j=1}^{d-1}\left(1-p^{\,j-k}\right)^{(p-1)^s-1}\right)\qquad(k\ge 0).
\end{equation}
\end{lemma}

\begin{proof}
Let $p\le x$. Since $p-1$ divides $m$, the images of $h_1,\dots,h_s$ under $\lambda\in X_p$ can be
prescribed freely, and $|X_p|=(p-1)^s$. Take a chief series of $G$ that passes through $V$ and through partial sums of the given
summands of $V$. All its factors have prime order, so $G$ is supersoluble. A
factor in $V$ is complemented by the product of $H$ with the later summands. It is
non-central, and its type is given by the corresponding $\lambda$. So for $p\le x$ there are $(p-1)^s-1$ non-central
types of order $p$, each of multiplicity $d-1$, and there are none for $p>x$.

No non-zero element of a summand of $V$ is fixed by $H$, so $[V,H]=V$ and $G'=V$. Thus
$G/G'\cong H$. Every prime $p\le x$ divides $m$, and no other prime does. So
$d(G/G')=r$, and by Lemma~\ref{lem:types}(c) the central type of order
$p$ has multiplicity $r$ if $p\le x$ and does not occur otherwise. Now (5) is (2).

If $s\ge 1$ then $X_3$ contains a non-trivial $\lambda$, whose type has multiplicity
$d-1$, and Lemma~\ref{lem:d} gives $d(G)=\max(r,d)=d$. If $s=0$ then $V=0$ and $d(G)=r=d$.

By the proof of Lemma~\ref{lem:types}(a), $F(G)$ is the intersection of the centralizers of the chief factors, so $G/F(G)\cong H/R$, where $R$ is the intersection of the
kernels of all $\lambda\in X_p$, $p\le x$. As
$h_{s+1},\dots,h_r$ lie in $R$, $d(H/R)\le s$. The
intersection $R_3$ of the kernels of the $2^s$ elements of $X_3$ contains $R$, and $H/R_3\cong C_2^s$. So $d(H/R)\ge s$,
and $s(G)=s$.
\end{proof}

\begin{theorem}\label{thm:main}
Let $G\ne 1$ be a finite supersoluble group, $d=d(G)$ and $s=s(G)$. Then
\[e(G)<M(d,s).\]
For every admissible pair $(d,s)$ the number $M(d,s)$ is the supremum of $e(G)$ over the finite supersoluble groups
$G$ with $d(G)=d$ and $s(G)=s$. It is not attained.
\end{theorem}

\begin{proof}
\emph{Upper bound.} Let $k\ge d+s+1$. By (2), $P_G(k)$ is a product over the finitely many primes dividing $|G|$. By
Lemma~\ref{lem:types} the contribution of $p$ is at least
\[\prod_{i=0}^{d-1}\left(1-p^{\,i-k}\right)\prod_{j=1}^{d-1}\left(1-p^{\,j-k}\right)^{(p-1)^s-1}.\]
Put $t=k-i$ in the first product and $t=k-j$ in the second. The result is the factor of (3) for $p$. The infinitely many primes not dividing $|G|$ contribute $1$ to $P_G(k)$ and less than
$1$ to (3). Hence $P_G(k)>B_{d,s}(k)$. The $d+s+1$ terms of (1)
with $k\le d+s$ are at most $1$, and $e(G)<M(d,s)$ follows.

\emph{Sharpness.} Let $G_x=G(d,d,s;x)$ be the group of Lemma~\ref{lem:family} with $r=d$. By (5),
$P_{G_x}(k)$ does not increase with $x$, at least for $k\ge d$, and it is $0$ for $k<d$. For
$k\ge d+s+1$ it tends to $B_{d,s}(k)$. We claim that it tends to $0$ for $k\le d+s$. Since $P_G(k)$ increases with $k$ it is enough to
take $k=d+s$. If $s=0$ the factors with $i=d-1$ in (5) are $1-1/p$, and their product over $p\le x$ tends to $0$. Let
$s\ge 1$. Then $d\ge 2$, and the factors with $j=d-1$ give
\[P_{G_x}(d+s)\le\prod_{3\le p\le x}\left(1-p^{-s-1}\right)^{(p-1)^s-1}\le\exp\left(-\sum_{3\le p\le x}\frac{(p-1)^s-1}{p^{s+1}}\right).\]
For $p\ge 3$ we have $(p-1)^s-1\ge\tfrac12(p-1)^s$ and $(p-1)/p\ge\tfrac23$, so the sum is at least
$\tfrac12(\tfrac23)^s\sum_{3\le p\le x}1/p$, which tends to infinity. This proves the claim. By Lemma~\ref{lem:lim},
$e(G_x)\to M(d,s)$ as $x\to\infty$.
\end{proof}

Table~\ref{tab:3} gives $M(d,s)$ for $d\le 5$. The last row anticipates Theorem~\ref{thm:const}.

\begin{table}[ht]
\caption{Supremum $M(d,s)$ of $e(G)$ over finite supersoluble groups with $d(G)=d$ and $d(G/F(G))=s$.
The last row is $\kappa_s$, the limit of $M(d,s)-d$ as $d\to\infty$.}\label{tab:3}
\begin{tabular}{lllllll}
\toprule
$d$ & $s=0$ & $s=1$ & $s=2$ & $s=3$ & $s=4$ & $s=5$ \\
\midrule
1 & 2.705211 & & & & & \\
2 & 3.936158 & 4.543397 & 5.324898 & & & \\
3 & 5.032946 & 5.619387 & 6.377767 & 7.238939 & & \\
4 & 6.077199 & 6.650890 & 7.398173 & 8.251693 & 9.166499 & \\
5 & 7.098256 & 7.665088 & 8.406942 & 9.256912 & 10.169580 & 11.117780 \\
\midrule
$\kappa_s$ & 2.118457 & 2.678046 & 3.414562 & 4.261217 & 5.171978 & 6.119118 \\
\bottomrule
\end{tabular}
\end{table}

\subsection{The constants}

For $s\ge 0$ let
\begin{equation}\tag{6}
\kappa_s=s+1+\sum_{u\ge 1}\left(1-\prod_p\ \prod_{t\ge u+1}\left(1-p^{-(s+t)}\right)^{(p-1)^s}\right).
\end{equation}
Then $\kappa_0=\sigma$. We write $\kappa$ for $\kappa_1$. Shifting $u$ and $t$ by one gives
\[\kappa=2+\sum_{u\ge 2}\left(1-\prod_p\ \prod_{t\ge u+1}\left(1-p^{-t}\right)^{p-1}\right)=2.678045\ldots\]

\begin{theorem}\label{thm:const}
Let $G\ne 1$ be a finite supersoluble group.
\begin{enumerate}
\item[(a)] $e(G)<d(G)+\kappa_s$, where $s=s(G)$. For each $s\ge 0$ the constant $\kappa_s$ is best possible for
the supersoluble groups with $s(G)=s$. In particular $e(G)<d(G)+\kappa$ if $G/F(G)$ is cyclic, and $\kappa$ is best possible
for this class.
\item[(b)] $e(G)<d(G)+s(G)+\sigma$, and if $G$ is not nilpotent then $e(G)<d(G)+s(G)+\kappa-1$. Here
$\kappa-1=1.678045\ldots$, and neither constant can be replaced by a smaller one.
\item[(c)] $e(G)<2d(G)+\mu$, where $\mu=M(2,2)-4=1.324897\ldots$, and $\mu$ cannot be replaced by a smaller number. For given
$d\ge 2$ the supremum of $e(G)$ over all supersoluble groups with $d(G)=d$ is $M(d,d)$, and
$M(d,d)-2d\to 1$ as $d\to\infty$.
\end{enumerate}
None of these bounds is attained.
\end{theorem}

\begin{proof}
(a) Fix $s$ and $u\ge 1$. By (3),
\[B_{d,s}(d+s+u)=\prod_p\left(\left(1-p^{-(d+s+u)}\right)\prod_{t=u+1}^{u+d-1}\left(1-p^{-(s+t)}\right)^{(p-1)^s}\right).\]
When $d$ is replaced by $d+1$, the factor for $p$ is multiplied by
\[\left(1-p^{-(d+s+u)}\right)^{(p-1)^s-1}\left(1-p^{-(d+s+u+1)}\right)<1.\]
So $B_{d,s}(d+s+u)$ decreases strictly as $d$ increases. Its limit is the product in (6), since
$\prod_p(1-p^{-(d+s+u)})\to 1$. By Lemma~\ref{lem:lim}, $M(d,s)-d$ increases strictly to $\kappa_s$ as $d\to\infty$. By Theorem~\ref{thm:main},
$e(G)<M(d,s)<d+\kappa_s$, and $\kappa_s$ is best possible. The group $G/F(G)$ is cyclic when $s$ is $0$ or
$1$, and $\kappa_0<\kappa_1$ by the numerical values.

(b) We show that $\kappa_s-s$ decreases strictly as $s$ increases. Let $y=p^{-(s+t)}$. Then
\[\left(1-p^{-(s+1+t)}\right)^{(p-1)^{s+1}}\ge\left(1-\tfrac{p-1}{p}\,y\right)^{(p-1)^s}>(1-y)^{(p-1)^s}.\]
So each product in (6) increases strictly when $s$ is replaced by $s+1$, and the sum over $u$ decreases. Now (b) follows from (a): $\kappa_s\le s+\kappa_0$ for all $s$,
$\kappa_s\le s+\kappa_1-1$ for $s\ge 1$, and by (a) the constants are best possible already for $s=0$ and for $s=1$ respectively.

(c) Let $d\ge 2$ and $0\le s<d$. For $k\ge d+s+2$ we have $B_{d,s}(k)\ge B_{d,s+1}(k)$ by (3), and $1-B_{d,s}(d+s+1)<1$. So
\[M(d,s)<d+s+2+\sum_{k\ge d+s+2}\left(1-B_{d,s+1}(k)\right)=M(d,s+1).\]
Hence the supremum for given $d\ge 2$ is $M(d,d)$. For $d\ge 3$ we have, by (a) and the monotonicity in (b),
\[M(d,d)-2d<\kappa_d-d\le\kappa_3-3=1.261217\ldots<\mu .\]
For $d=1$ the group is cyclic and $e(G)-2<\sigma_1-2<\mu$. This proves the bound, and
$\mu$ is best possible because $M(2,2)$ is a supremum. Finally, as in the proof of Lemma~\ref{lem:conv},
$M(d,d)-2d$ lies between $1$ and $\kappa_d-d$, and
\[\kappa_d-d\le 1+\sum_{u\ge 1}\sum_p 2\left(1-\frac1p\right)^{d}p^{-u-1}=1+2\sum_p\left(1-\frac1p\right)^{d}\frac{1}{p(p-1)} .\]
The last sum tends to $0$ as $d\to\infty$, since each term does and the terms are at most $1/(p(p-1))$.
\end{proof}

\begin{remark}\label{rem:suff}
A bound on $s(G)$ is sufficient for a bound of the form $d(G)+c$, but it is not
necessary. Let $n\ge 2$, let $q_1,\dots,q_n$ be distinct odd primes and
$G=D_{q_1}\times\cdots\times D_{q_n}$. Then $d(G)=s(G)=n$, and for $k\ge n+1$
\[P_G(k)=\prod_{i=0}^{n-1}\left(1-2^{\,i-k}\right)\prod_{i=1}^{n}\left(1-q_i^{\,1-k}\right)>\prod_{p}\prod_{i=0}^{n-1}\left(1-p^{\,i-k}\right),\]
so that $e(G)<d(G)+\sigma$ by the proof of Theorem~\ref{thm:nil}. What Theorem~\ref{thm:main} says is that $d(G)$ and
$s(G)$ alone permit nothing better than $M(d,s)$.
\end{remark}

\subsection{How many elements generate with positive probability}

\begin{theorem}\label{thm:prob}
\begin{enumerate}
\item[(a)] Let $G\ne 1$ be a finite supersoluble group. Then $d(G)+s(G)+1$ random elements
generate $G$ with probability greater than
\[\prod_{j\ge 2}\zeta(j)^{-1}=0.435757\ldots,\]
and if $G$ is not nilpotent, with probability greater than
\[\prod_p\prod_{t\ge 3}\left(1-p^{-t}\right)^{p-1}=0.627994\ldots\]
\item[(b)] Let $(d,s)$ be admissible. For every $\varepsilon>0$ there is a finite supersoluble group $G$
with $d(G)=d$ and $s(G)=s$ which is generated by $d+s$ random elements with probability less than $\varepsilon$.
\end{enumerate}
\end{theorem}

\begin{proof}
(a) Let $d=d(G)$ and $s=s(G)$. By the proof of Theorem~\ref{thm:main},
$P_G(d+s+1)>B_{d,s}(d+s+1)$. By the proof of Theorem~\ref{thm:const}(a) this is greater than the product in (6) for
$u=1$, and by the proof of (b) that product increases with $s$. Its value for $s=0$ is
$\prod_{j\ge 2}\zeta(j)^{-1}$ and its value for $s=1$ is $\prod_p\prod_{t\ge 3}(1-p^{-t})^{p-1}$.

(b) This was shown in the proof of Theorem~\ref{thm:main}: $P_{G_x}(d+s)\to 0$ as $x\to\infty$.
\end{proof}

So $d(G)+s(G)+1$ is the least number of random elements that generates every supersoluble group with probability
bounded away from zero, for each pair of values of $d(G)$ and $s(G)$. For nilpotent groups it is $d(G)+1$. When
$G/F(G)$ is cyclic and $G$ is not nilpotent it is $d(G)+2$, and $d(G)+1$ is not enough. In terms of $d=d(G)$ alone, the number
is $2d+1$ for $d\ge 2$ and $2$ for $d=1$.

\subsection{Bounds in terms of the derived quotient}

One may prefer $d(G/G')$ to $d(G/F(G))$ as the second invariant. It is easier to find but less

… (the rest is in the original file)
```
