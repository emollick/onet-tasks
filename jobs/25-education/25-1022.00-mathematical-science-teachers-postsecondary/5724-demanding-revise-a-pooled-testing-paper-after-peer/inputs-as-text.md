# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## JQS-26-0417\_decision\_and\_reports.pdf

[Open the file](inputs/JQS-26-0417_decision_and_reports.pdf) · PDF, 56 KB

```
--- page 1 of 3 ---
Journal of Quantitative Screening
Published quarterly by the Hudson Statistical Society, New York
2 December 2026
Professor Carolyn Duncan
Department of Mathematics and Statistics
Corlears Hook College of Health Sciences
New York, NY 10002
Manuscript JQS-26-0417: “Ordered pools for two-stage testing under dilution”
Decision: major revision. Revision due Friday 18 December 2026.
Dear Professor Duncan,
Two referees have now reported on your paper and their reports are below. I have also read it myself, with
pleasure. Both referees recommend publication once their points are dealt with, and I hope to have a
revision I can accept for the spring issue. That issue closes on 18 December, so I am afraid the time is
short.
Some guidance on what matters most to me.
E1. Referee 2’s first comment must be answered conclusively. If Theorem 1 is false the paper needs a
different foundation. If it is true, I need to see why the referee’s example does not sink it.
E2. Both referees single out the finding that dilution reduces the cost of testing. So do I. It is what will get
the paper read, and I would like it in the title. Referee 2’s suggestion, “When dilution helps”, seems to me
a good one.
E3. The revised paper must keep to our limits (see the Instructions for Authors): 2,800 words of main text,
five tables and figures in all, an abstract of 150 words, and no appendix or supplement. Proofs belong in
the main text. I know the referees are asking for additions. Please find the room.
E4. Every number in the paper should be reproducible from the data and code you send with it.
Please return the paper with a letter that takes each comment in turn. I will send the revision back to
Referee 2, and to Referee 1 if I need to.
With good wishes,
Lorraine Jensen
Editor

--- page 2 of 3 ---
Referee 1
This is a clear and useful paper on a practical problem. The combination of unequal risks and dilution is
natural, the algorithm is simple, and the application is well chosen. The finding that dilution lowers the
number of tests is unexpected and will interest laboratories. I recommend publication after revision.
R1.1 The abstract says “we show for the first time” that an optimal plan is ordered. Ordered plans for
Dorfman testing with unequal risks are not new. The case of a perfect test was settled in the 1970s, and
there has been work since on risk-based pooling with imperfect tests. The authors should cite what is
known and say exactly what they add.
R1.2 In the proof of Theorem 1, the appeal to the rearrangement inequality is too quick for me when the
pools have different sizes. Please write the argument out in full.
R1.3 It is a standard result, going back to Ungar (1960), that a person whose risk is above 0.307 should
never be put in a pool. The plan in Table 3 at λ = 1 puts 19 such people in pools of ten, which cannot be
right. Please state the cut-off as a corollary and build it into Algorithm 1. It will also shrink the problem.
R1.4 Residents live in suites of four, and a respiratory virus will go round a suite. The factor Q in equation
(1) assumes independence. How much of Table 3 depends on this? A sentence in the Discussion is not
enough.
R1.5 The choice λ = 1 is stated but not explained. Please justify it.
R1.6 The whole application rests on the risk scores, and the authors have the reference results for the same
residents. Are the scores calibrated? A short comparison of expected and observed infections across the
range of risk would reassure readers.
R1.7 Minor. (a) Section 1 dates Dorfman’s paper 1934; the reference list has 1943. (b) Section 5.1 should
say whether 312 is everyone screened or everyone who agreed to take part.

--- page 3 of 3 ---
Referee 2
I enjoyed this paper. My main concern is with Theorem 1, which I believe is false as it stands.
R2.1 Take a perfect test (Sn = 1 for every n) and λ = 0, which the paper’s assumptions allow. Take six
people with risks 0.02, 0.20, 0.30, 0.55, 0.60 and 0.65, numbered 1 to 6, and pools of sizes 4 and 2. The
proof of Theorem 1 says that the best arrangement is the ordered one, {1,2,3,4} and {5,6}. Its expected
number of tests is 6.73. But {2,4,5,6} and {1,3}, which is not ordered, has expected number of tests 6.43. I
have checked this several times. An unordered plan beats the ordered plan, so the theorem cannot be true.
The authors should either restrict Theorem 1 to pools of equal size, where I believe the argument, or
withdraw it. Since Algorithm 1 searches only ordered plans, the results in Section 5 would then need to be
qualified.
R2.2 Theorem 2 and the algorithm read well, and once Theorem 1 is put right I have nothing to add on
either. The remark that a laboratory “never needs to step back up” is a nice practical touch and could be
given more prominence.
R2.3 The dilution result is the best thing in the paper. At present it is buried in Section 5.3. I would move it
to the front, and I would call the paper “When dilution helps”. The advice to health services in the last
section could be firmer.
R2.4 I would like to see a simulation that confirms the expected values in Table 3. It need not be long, and
it need not have its own table.
R2.5 Minor. (a) The vertical axis of Figure 1 is the size of the pool, but the caption should say that
residents are sorted by risk score. (b) Tables 3 and 4 report an “objective” that the reader has to look up;
please say in the captions what it is. (c) In Section 2, please say in one sentence why the retest of a pool
member has sensitivity S1.
```

## JQS-26-0417\_manuscript.docx

[Open the file](inputs/JQS-26-0417_manuscript.docx) · Word document, 57 KB

Department of Mathematics and Statistics, Corlears Hook College of Health Sciences, New York, NY 10002. Correspondence: cduncan@corlearshook.edu

Manuscript JQS-26-0417, submitted to the *Journal of Quantitative Screening*, 24 June 2026

##### Abstract

Two-stage pooled testing saves tests when infection is rare, but two facts complicate its use: people differ in risk, and a large pool dilutes a positive specimen and makes the assay less sensitive. We show for the first time that when both are present an optimal pooling plan is ordered, so that pools are consecutive blocks of the list sorted by risk, and that pool sizes fall as risk rises. The result gives a fast exact algorithm. Applied to 312 residents of two college halls, with sensitivity measured for pools of one to ten, the optimal plan needs 144.1 expected tests in place of 312, a saving of 54%. Surprisingly, dilution helps: the same assay without dilution would need 161.3. The optimal plan is also simple, with 31 pools of ten and two specimens tested singly. Dilution is not an obstacle to pooling but an advantage.

##### 1. Introduction

Dorfman (1934) proposed testing blood specimens in pools. One test is run on the pool. If it is negative, everyone in it is cleared; if it is positive, everyone in it is tested again separately. When infection is rare most pools are negative, and far fewer tests are needed than there are people.

Two assumptions in the original scheme rarely hold in practice. The first is that everyone carries the same risk. A college health service knows a good deal about its residents before a swab is taken: recent contacts, symptoms, vaccination, the hall they live in. A risk model turns this into a probability for each person, and it would be wasteful to ignore it when deciding who shares a pool with whom. Work on this problem includes the halving procedures of Black, Bilder and Tebbs (2012) and the informative Dorfman schemes of McMahan, Tebbs and Bilder (2012). The second assumption is that the assay is as good on a pool as on a single specimen. It usually is not. One infected specimen mixed with nine clean ones is present at a tenth of its original concentration, and some such pools read negative. Hwang (1976) was an early treatment of this effect, and Kim et al. (2007) compare several pooling algorithms when tests can err.

The two complications are usually treated one at a time. Here we take them together. We ask how to divide a list of people with known, unequal risks into pools when the sensitivity of the assay falls with the size of the pool. The number of ways to divide even 20 people into pools is above fifty million million, so some structure is needed before the problem can be solved exactly.

We make three contributions. First, we show that some optimal plan is ordered: sort the people by risk, and every pool is a block of neighbors in the sorted list (Theorem 1). Second, we show that pool sizes can be taken to fall, or stay level, as risk rises (Theorem 2). Third, we use both facts to build an algorithm that finds an optimal plan for several hundred people in under a second, and we apply it to a winter respiratory screening round at our own college.

The application has a surprise in it. Dilution is generally regarded as the price one pays for pooling, and laboratories limit pool sizes because of it. We find that, once the plan is chosen optimally, dilution reduces the expected number of tests. It also leads to a plan so simple that a laboratory bench could follow it without a computer: pools of ten throughout.

Section 2 sets out the model. Section 3 gives the structural results and Section 4 the algorithm. Section 5 is the application, and Section 6 discusses what the findings mean for laboratories.

##### 2. Model

There are \$N\$ people. Person \$i\$ is infected with probability \$p_{i}\$, where \$0 < p_{i} < 1\$, and \$q_{i} = 1 - p_{i}\$. Infections are independent. The people are numbered so that \$p_{1} \leq p_{2} \leq \ldots \leq p_{N}\$.

A *plan* \$\mathcal{P}\$ is a partition of \$\{ 1,\ldots,N\}\$ into pools \$B_{1},\ldots,B_{K}\$. A pool of size one is an individual test. No pool may be larger than \$M\$, the largest size for which the assay has been validated.

Each pool of size \$n \geq 2\$ is tested once. If it reads positive, each of its members is retested separately, and a member is reported infected if that second test is also positive. If it reads negative, all its members are reported clear. A pool of size one is tested once and the result is reported.

A pool of size \$n\$ that contains at least one infected specimen reads positive with probability \$S_{n}\$, the *sensitivity* at size \$n\$. Dilution means that \$S_{1} \geq S_{2} \geq \ldots \geq S_{M} > 0\$. We assume that \$nS_{n}\$ increases with \$n\$, which holds for our assay and for any assay whose sensitivity does not collapse. The assay does not give false positives. Given infection status, the results of the pooled test and the retest are independent.

For a pool \$B\$ of size \$n\$ write \$Q_{B} = \prod_{i \in B}^{}q_{i}\$ for the chance that nobody in it is infected, and \$P_{B} = \sum_{i \in B}^{}p_{i}\$ for the expected number infected. The expected number of tests used by the pool is

\$\$T(B) = 1 + nS_{n}\left( 1 - Q_{B} \right)\quad(n \geq 2),\quad\quad T(B) = 1\quad(n = 1).\quad\quad\quad\quad(1)\$\$

An infected member of a pool of size \$n \geq 2\$ is found only if the pool and then the retest both read positive. The expected number of infected people missed is therefore

\$\$F(B) = \left( 1 - S_{n}S_{1} \right)\, P_{B}\quad(n \geq 2),\quad\quad F(B) = \left( 1 - S_{1} \right)\, P_{B}\quad(n = 1).\quad\quad\quad\quad(2)\$\$

We combine the two by giving a missed case the weight \$\lambda \geq 0\$, measured in tests. The cost of a plan is

\$\$C\left( \mathcal{P} \right) = \sum_{B \in \mathcal{P}}^{}\{ T(B) + \lambda F(B)\}.\quad\quad\quad\quad(3)\$\$

An *optimal* plan is one that minimizes (3) over all partitions of the \$N\$ people into pools of size at most \$M\$. With \$\lambda = 0\$ only the number of tests matters. In the application we take \$\lambda = 1\$, so that a missed case and a test count equally, and vary \$\lambda\$ from 0 to 2.

A plan is *ordered* if each of its pools is a set of consecutive integers, so that for any two pools everyone in one has risk no greater than anyone in the other.

##### 3. Structure of optimal plans

**Theorem 1.** *For every* \$\lambda \geq 0\$ *and every sensitivity sequence satisfying the assumptions of Section 2, there is an optimal plan that is ordered.*

*Proof.* Fix the pool sizes \$n_{1} \geq n_{2} \geq \ldots \geq n_{K}\$. Only the assignment of people to pools is then free. From (1), the expected number of tests is

\$\$\sum_{k}^{}T\left( B_{k} \right) = \text{constant} - \sum_{k}^{}n_{k}S_{n_{k}}Q_{B_{k}}.\quad\quad\quad\quad(4)\$\$

The coefficients \$n_{k}S_{n_{k}}\$ are decreasing in \$k\$, because \$nS_{n}\$ increases with \$n\$. By the rearrangement inequality the sum on the right of (4) is largest when the largest coefficient is paired with the largest product, the second largest with the second largest, and so on. The largest possible product for the first pool is obtained by filling it with the \$n_{1}\$ people of lowest risk, the next by filling the second pool with the \$n_{2}\$ people of next lowest risk, and so on. The expected number of tests is therefore smallest under this arrangement. For the second term of (3), sensitivity is lowest in the largest pools, so the sum \$\sum_{k}^{}\left( 1 - S_{n_{k}}S_{1} \right)P_{B_{k}}\$ is likewise smallest when the largest pools hold the people of lowest risk. Both terms are minimized by the same arrangement, which is ordered. Since this is true for every choice of sizes, it is true for the best choice. \$▫\$

Theorem 1 cuts the search from all partitions of \$N\$ people to the ways of cutting a sorted list into consecutive blocks. The proof gives more than the statement: it identifies which block goes with which size.

**Theorem 2.** *Under the assumptions of Theorem 1 there is an optimal ordered plan whose pool sizes do not increase along the list: if pool* \$B\$ *has lower risks than pool* \$B\prime\$*, then* \$|B| \geq |B\prime|\$*.*

*Proof.* Let \$n_{1} \geq \ldots \geq n_{K}\$ be the sizes in an optimal plan. By the proof of Theorem 1, for these sizes the cost is smallest when the first \$n_{1}\$ people form the first pool, the next \$n_{2}\$ the second, and so on. This plan is ordered, its sizes do not increase, and it costs no more than the plan we began with. \$▫\$

Theorem 2 agrees with intuition. People at low risk can safely share a large pool, because the pool will probably be negative. People at high risk belong in small pools or on their own. It also has practical value. A laboratory can work down the sorted list, beginning with its largest rack size and stepping down, and never needs to step back up.

The last result of this section concerns the effect of dilution on the number of tests.

**Proposition 3.** *For a fixed plan, the expected number of tests is an increasing function of* \$S_{n}\$ *for each* \$n \geq 2\$*. Consequently, if* \$C_{0}^{*}\$ *and* \$C_{0}^{**}\$ *are the minimum costs at* \$\lambda = 0\$ *with and without dilution, then* \$C_{0}^{*} \leq C_{0}^{**}\$*.*

*Proof.* The first statement is immediate from (1), since \$1 - Q_{B} \geq 0\$. For the second, take the plan that is optimal without dilution. Under dilution each \$S_{n}\$ is no larger, so this plan needs no more tests than before, and the best plan under dilution needs no more than that. \$▫\$

Proposition 3 says that dilution works in the laboratory’s favor as far as the number of tests is concerned. Section 5 shows that the advantage is not small, and that it persists when missed cases are charged for.

##### 4. Algorithm

By Theorem 1 we need only consider plans that cut the sorted list into blocks. Write \$c(i,n)\$ for the cost \$T(B) + \lambda F(B)\$ of the block \$B = \{ i,\ldots,i + n - 1\}\$. By Theorem 2 we may further require that each block be no longer than the one before it. Let \$V(i,m)\$ be the least cost of dealing with people \$i,\ldots,N\$ when the block just before \$i\$ had size \$m\$. Then \$V(N + 1,m) = 0\$ and

\$\$V(i,m) = \min_{1 \leq n \leq \min(m,\, N - i + 1)}\{ c(i,n) + V(i + n,n)\}.\quad\quad\quad\quad(5)\$\$

The minimum cost is \$V(1,M)\$, and an optimal plan is read off by following the minimizing \$n\$ from the start of the list.

**Algorithm 1.** (i) Sort the people by risk. (ii) Compute \$c(i,n)\$ for every \$i\$ and every \$n \leq M\$, using running sums of \$p_{i}\$ and \$\log q_{i}\$. (iii) Fill in \$V\$ from \$i = N\$ down to \$i = 1\$ using (5). (iv) Trace the plan from \$V(1,M)\$.

Step (ii) takes of order \$NM\$ operations and step (iii) of order \$NM^{2}\$. With \$N = 312\$ and \$M = 10\$ the whole calculation takes well under a second on an office computer. The monotone sizes guaranteed by Theorem 2 are built into (5), so every plan the algorithm returns can be run by a laboratory working down the list with rack sizes that never go back up.

##### 5. Application to residence-hall screening

###### 5.1 Data

In February 2026 the college’s Student Health Service screened residents of its two halls, Pike and Market, for a respiratory virus. The residents live in suites of four. Each of 312 residents gave a saliva specimen. Before collection, a risk score was calculated for each person from a logistic model fitted to the previous winter’s data, using recent contacts, symptoms, vaccination and the attack rate on the floor. We take the score as \$p_{i}\$. Every specimen was also tested separately by a reference method, and 35 residents were found to be infected. The scores add up to 33.6. Table 2 summarizes them.

The sensitivity of the pooled assay was measured in our teaching laboratory. At each pool size from one to ten, 200 pools were made up with one known positive specimen and \$n - 1\$ known negatives. The proportion that read positive falls steadily with \$n\$, and a straight line describes it well. After rounding we use

\$\$S_{n} = 1 - 0.03\, n,\quad\quad n = 1,\ldots,10,\quad\quad\quad\quad(6)\$\$

so that sensitivity is 0.97 for a single specimen and 0.70 for a pool of ten (Table 1). None of 400 negative pools and single specimens read positive. The assumptions of Section 2 hold: \$S_{n}\$ decreases and \$nS_{n}\$ increases up to \$n = 10\$. No pool larger than ten was validated, and we set \$M = 10\$.

**Table 1.** Sensitivity of the assay by pool size: proportion of 200 known positives detected, and the value used.

| **Pool size** \$n\$ | **1** | **2** | **3** | **4** | **5** | **6** | **7** | **8** | **9** | **10** |
|-------------------|-------|-------|-------|-------|-------|-------|-------|-------|-------|--------|
| Detected, of 200  | 194   | 188   | 183   | 175   | 171   | 163   | 159   | 152   | 145   | 141    |
| Proportion        | 0.970 | 0.940 | 0.915 | 0.875 | 0.855 | 0.815 | 0.795 | 0.760 | 0.725 | 0.705  |
| \$S_{n}\$ used      | 0.97  | 0.94  | 0.91  | 0.88  | 0.85  | 0.82  | 0.79  | 0.76  | 0.73  | 0.70   |

**Table 2.** Risk scores of the 312 residents.

| **Risk score** | **Residents** | **Mean score** | **Expected infections** |
|----------------|---------------|----------------|-------------------------|
| up to 0.020    | 67            | 0.008          | 0.6                     |
| 0.021–0.050    | 62            | 0.035          | 2.2                     |
| 0.051–0.100    | 66            | 0.076          | 5.0                     |
| 0.101–0.200    | 64            | 0.147          | 9.4                     |
| 0.201–0.307    | 32            | 0.248          | 7.9                     |
| above 0.307    | 21            | 0.406          | 8.5                     |

###### 5.2 Optimal plans

Table 3 gives the optimal plan for four values of \$\lambda\$. For comparison it also gives the plan that would be optimal if there were no dilution, with \$S_{n} = S_{1} = 0.97\$ at every size.

**Table 3.** Optimal plans for 312 residents. Pool sizes run from lowest risk to highest; 10×31 means 31 pools of ten.

| \$\lambda\$ | **Dilution** | **Expected tests** | **Objective (3)** | **Pool sizes**                                  |
|-----------|--------------|--------------------|-------------------|-------------------------------------------------|
| 0         | none         | 161.3              | 161.3             | 10×5, 9×1, 8×2, 7×2, 6×4, 5×8, 4×17, 3×24, 1×19 |
| 0         | as measured  | 144.1              | 144.1             | 10×31, 1×2                                      |
| 0.5       | none         | 161.3              | 162.2             | 10×5, 9×1, 8×2, 7×2, 6×4, 5×8, 4×17, 3×24, 1×19 |
| 0.5       | as measured  | 144.1              | 149.3             | 10×31, 1×2                                      |
| 1         | none         | 161.3              | 163.1             | 10×5, 9×1, 8×1, 7×3, 6×4, 5×8, 4×17, 3×24, 1×20 |
| 1         | as measured  | 144.1              | 154.6             | 10×31, 1×2                                      |
| 2         | none         | 161.3              | 164.8             | 10×5, 9×1, 8×1, 7×3, 6×4, 5×8, 4×16, 3×25, 1×21 |
| 2         | as measured  | 151.8              | 160.1             | 10×9, 9×1, 8×1, 7×3, 6×3, 5×9, 4×13, 3×16, 1×21 |

At \$\lambda = 1\$ the optimal plan uses 144.1 expected tests. Testing everyone separately would take 312, so the saving is 54%. The plan consists of 31 pools of ten and, for the two residents of highest risk, two individual tests. The same plan is optimal at \$\lambda = 0\$ and \$\lambda = 0.5\$, so it does not depend on how a missed case is valued within this range. At \$\lambda = 2\$ the plan becomes more graduated, with 21 people tested individually, and the number of tests rises to 151.8.

###### 5.3 The effect of dilution

The striking feature of Table 3 is the comparison between its rows. At every value of \$\lambda\$, fewer tests are needed with dilution than without it. At \$\lambda = 1\$ the difference is 17.2 tests, or 11%. The objective, which charges for missed cases as well, is also lower with dilution: 154.6 against 163.1. A laboratory that replaced this assay with one that had no dilution would do more tests and have a higher total cost.

Figure 1 shows where the advantage comes from. Without dilution, the best pool size falls steadily along the list, from ten for those at lowest risk to one for those at highest. With dilution, pools of ten remain best almost to the end. Because a large pool is less likely to trigger a round of retests, it pays to use large pools even for people at moderate risk. Dilution makes large pools cheaper, and an optimal plan takes advantage of this.

**Figure 1.** Size of the pool to which each resident is assigned in the optimal plan at \$\lambda = 1\$, with and without dilution.

(picture)

###### 5.4 Comparison with equal pools

Many laboratories use a single pool size and fill the pools in order of arrival. Table 4 compares this with equal pools filled in order of risk. Sorting by risk helps at every size, and helps most when pools are large. Equal pools of ten filled in order of risk come within one test of the optimal plan.

**Table 4.** Equal pools filled in order of arrival and in order of risk, \$\lambda = 1\$, 312 residents.

| **Pool size** | **Tests, arrival order** | **Objective, arrival order** | **Tests, risk order** | **Objective, risk order** |
|---------------|--------------------------|------------------------------|-----------------------|---------------------------|
| 3             | 186.6                    | 190.5                        | 177.4                 | 181.4                     |
| 4             | 177.9                    | 182.8                        | 164.2                 | 169.1                     |
| 5             | 177.3                    | 183.2                        | 158.5                 | 164.3                     |
| 6             | 178.8                    | 185.7                        | 154.4                 | 161.3                     |
| 8             | 180.2                    | 189.1                        | 149.2                 | 158.0                     |
| 10            | 180.9                    | 191.6                        | 144.7                 | 155.2                     |

##### 6. Discussion

We have shown that two-stage pooling with unequal risks and dilution has a simple exact solution. An optimal plan is a set of consecutive blocks of the sorted list, with block sizes that never increase, and a short dynamic program finds it.

The practical message is encouraging. The optimal plan for our two halls is, to all intents and purposes, pools of ten in order of risk. It needs less than half the tests that individual testing would need. It requires only a sorted list, and it can be prepared by a technician with one rack size. We consider it suitable for immediate use by the Student Health Service in its next screening round.

The theoretical message is that dilution has been misunderstood. It is usually presented as a limit on pooling, and laboratories spend effort to reduce it. Our results show that when plans are chosen optimally, dilution lowers both the number of tests and the total cost. Health services that have avoided large pools because of dilution may wish to think again.

The results have limits. The risk scores are treated as known, although they are estimates. Infections are treated as independent, although people who live together may infect one another. Sensitivity is taken to depend on the size of the pool and not on how many infected specimens it holds. We have considered two stages only; schemes with three or more stages, or with overlapping pools, may do better. Finally, the assay we studied gives no false positives, and an assay that does would need an extra term in (1). These questions are left for future work.

##### Data and code


… (the rest is in the original file)

## JQS-26-0417\_manuscript.pdf

[Open the file](inputs/JQS-26-0417_manuscript.pdf) · PDF, 364 KB

```
--- page 1 of 7 ---
Ordered pools for two-stage testing under dilution
Carolyn Duncan, Winona Rahman and Jose Mendez
Department of Mathematics and Statistics, Corlears Hook College of Health Sciences, New York, NY 10002.
Correspondence: cduncan@corlearshook.edu
Manuscript JQS-26-0417, submitted to the Journal of Quantitative Screening, 24 June 2026
Abstract
Two-stage pooled testing saves tests when infection is rare, but two facts complicate its use: people differ
in risk, and a large pool dilutes a positive specimen and makes the assay less sensitive. We show for the
first time that when both are present an optimal pooling plan is ordered, so that pools are consecutive
blocks of the list sorted by risk, and that pool sizes fall as risk rises. The result gives a fast exact algorithm.
Applied to 312 residents of two college halls, with sensitivity measured for pools of one to ten, the optimal
plan needs 144.1 expected tests in place of 312, a saving of 54%. Surprisingly, dilution helps: the same
assay without dilution would need 161.3. The optimal plan is also simple, with 31 pools of ten and two
specimens tested singly. Dilution is not an obstacle to pooling but an advantage.
1. Introduction
Dorfman (1934) proposed testing blood specimens in pools. One test is run on the pool. If it is negative,
everyone in it is cleared; if it is positive, everyone in it is tested again separately. When infection is rare
most pools are negative, and far fewer tests are needed than there are people.
Two assumptions in the original scheme rarely hold in practice. The first is that everyone carries the same
risk. A college health service knows a good deal about its residents before a swab is taken: recent contacts,
symptoms, vaccination, the hall they live in. A risk model turns this into a probability for each person, and
it would be wasteful to ignore it when deciding who shares a pool with whom. Work on this problem
includes the halving procedures of Black, Bilder and Tebbs (2012) and the informative Dorfman schemes
of McMahan, Tebbs and Bilder (2012). The second assumption is that the assay is as good on a pool as on
a single specimen. It usually is not. One infected specimen mixed with nine clean ones is present at a tenth
of its original concentration, and some such pools read negative. Hwang (1976) was an early treatment of
this effect, and Kim et al. (2007) compare several pooling algorithms when tests can err.
The two complications are usually treated one at a time. Here we take them together. We ask how to divide
a list of people with known, unequal risks into pools when the sensitivity of the assay falls with the size of
the pool. The number of ways to divide even 20 people into pools is above fifty million million, so some
structure is needed before the problem can be solved exactly.
We make three contributions. First, we show that some optimal plan is ordered: sort the people by risk, and
every pool is a block of neighbors in the sorted list (Theorem 1). Second, we show that pool sizes can be
taken to fall, or stay level, as risk rises (Theorem 2). Third, we use both facts to build an algorithm that
finds an optimal plan for several hundred people in under a second, and we apply it to a winter respiratory
screening round at our own college.

--- page 2 of 7 ---
The application has a surprise in it. Dilution is generally regarded as the price one pays for pooling, and
laboratories limit pool sizes because of it. We find that, once the plan is chosen optimally, dilution reduces
the expected number of tests. It also leads to a plan so simple that a laboratory bench could follow it
without a computer: pools of ten throughout.
Section 2 sets out the model. Section 3 gives the structural results and Section 4 the algorithm. Section 5 is
the application, and Section 6 discusses what the findings mean for laboratories.
2. Model
There are 𝑁 people. Person 𝑖 is infected with probability 𝑝𝑖, where 0 < 𝑝𝑖< 1, and 𝑞𝑖= 1 −𝑝𝑖.
Infections are independent. The people are numbered so that 𝑝1 ≤𝑝2 ≤… ≤𝑝𝑁.
A plan 𝒫 is a partition of {1, …, 𝑁} into pools 𝐵1, …, 𝐵𝐾. A pool of size one is an individual test. No
pool may be larger than 𝑀, the largest size for which the assay has been validated.
Each pool of size 𝑛≥2 is tested once. If it reads positive, each of its members is retested separately, and a
member is reported infected if that second test is also positive. If it reads negative, all its members are
reported clear. A pool of size one is tested once and the result is reported.
A pool of size 𝑛 that contains at least one infected specimen reads positive with probability 𝑆𝑛, the
sensitivity at size 𝑛. Dilution means that 𝑆1 ≥𝑆2 ≥… ≥𝑆𝑀> 0. We assume that 𝑛𝑆𝑛 increases with
𝑛, which holds for our assay and for any assay whose sensitivity does not collapse. The assay does not
give false positives. Given infection status, the results of the pooled test and the retest are independent.
For a pool 𝐵 of size 𝑛 write 𝑄𝐵= ∏𝑖∈𝐵𝑞𝑖 for the chance that nobody in it is infected, and
𝑃𝐵= ∑𝑖∈𝐵𝑝𝑖 for the expected number infected. The expected number of tests used by the pool is
𝑇(𝐵) = 1 + 𝑛𝑆𝑛(1 −𝑄𝐵)
(𝑛≥2),
𝑇(𝐵) = 1
(𝑛= 1).
(1)
An infected member of a pool of size 𝑛≥2 is found only if the pool and then the retest both read positive.
The expected number of infected people missed is therefore
𝐹(𝐵) = (1 −𝑆𝑛𝑆1) 𝑃𝐵
(𝑛≥2),
𝐹(𝐵) = (1 −𝑆1) 𝑃𝐵
(𝑛= 1).
(2)
We combine the two by giving a missed case the weight 𝜆≥0, measured in tests. The cost of a plan is
𝐶(𝒫) =
∑
𝐵∈𝒫
{𝑇(𝐵) + 𝜆𝐹(𝐵)}.
(3)
An optimal plan is one that minimizes (3) over all partitions of the 𝑁 people into pools of size at most 𝑀.
With 𝜆= 0 only the number of tests matters. In the application we take 𝜆= 1, so that a missed case and
a test count equally, and vary 𝜆 from 0 to 2.
A plan is ordered if each of its pools is a set of consecutive integers, so that for any two pools everyone in
one has risk no greater than anyone in the other.
3. Structure of optimal plans
Theorem 1. For every 𝜆≥0 and every sensitivity sequence satisfying the assumptions of Section 2, there
is an optimal plan that is ordered.

--- page 3 of 7 ---
Proof. Fix the pool sizes 𝑛1 ≥𝑛2 ≥… ≥𝑛𝐾. Only the assignment of people to pools is then free. From
(1), the expected number of tests is
∑
𝑘
𝑇(𝐵𝑘) = constant −∑
𝑘
𝑛𝑘𝑆𝑛𝑘𝑄𝐵𝑘.
(4)
The coefficients 𝑛𝑘𝑆𝑛𝑘 are decreasing in 𝑘, because 𝑛𝑆𝑛 increases with 𝑛. By the rearrangement
inequality the sum on the right of (4) is largest when the largest coefficient is paired with the largest
product, the second largest with the second largest, and so on. The largest possible product for the first
pool is obtained by filling it with the 𝑛1 people of lowest risk, the next by filling the second pool with the
𝑛2 people of next lowest risk, and so on. The expected number of tests is therefore smallest under this
arrangement. For the second term of (3), sensitivity is lowest in the largest pools, so the sum
∑𝑘(1 −𝑆𝑛𝑘𝑆1)𝑃𝐵𝑘 is likewise smallest when the largest pools hold the people of lowest risk. Both
terms are minimized by the same arrangement, which is ordered. Since this is true for every choice of
sizes, it is true for the best choice. ▫
Theorem 1 cuts the search from all partitions of 𝑁 people to the ways of cutting a sorted list into
consecutive blocks. The proof gives more than the statement: it identifies which block goes with which
size.
Theorem 2. Under the assumptions of Theorem 1 there is an optimal ordered plan whose pool sizes do not
increase along the list: if pool 𝐵 has lower risks than pool 𝐵′, then |𝐵| ≥|𝐵′|.
Proof. Let 𝑛1 ≥… ≥𝑛𝐾 be the sizes in an optimal plan. By the proof of Theorem 1, for these sizes the
cost is smallest when the first 𝑛1 people form the first pool, the next 𝑛2 the second, and so on. This plan is
ordered, its sizes do not increase, and it costs no more than the plan we began with. ▫
Theorem 2 agrees with intuition. People at low risk can safely share a large pool, because the pool will
probably be negative. People at high risk belong in small pools or on their own. It also has practical value.
A laboratory can work down the sorted list, beginning with its largest rack size and stepping down, and
never needs to step back up.
The last result of this section concerns the effect of dilution on the number of tests.
Proposition 3. For a fixed plan, the expected number of tests is an increasing function of 𝑆𝑛 for each
𝑛≥2. Consequently, if 𝐶0
* and 𝐶0
* * are the minimum costs at 𝜆= 0 with and without dilution, then
𝐶0
* ≤𝐶0
* * .
Proof. The first statement is immediate from (1), since 1 −𝑄𝐵≥0. For the second, take the plan that is
optimal without dilution. Under dilution each 𝑆𝑛 is no larger, so this plan needs no more tests than before,
and the best plan under dilution needs no more than that. ▫
Proposition 3 says that dilution works in the laboratory’s favor as far as the number of tests is concerned.
Section 5 shows that the advantage is not small, and that it persists when missed cases are charged for.
4. Algorithm
By Theorem 1 we need only consider plans that cut the sorted list into blocks. Write 𝑐(𝑖, 𝑛) for the cost
𝑇(𝐵) + 𝜆𝐹(𝐵) of the block 𝐵= {𝑖, …, 𝑖+ 𝑛−1}. By Theorem 2 we may further require that each

--- page 4 of 7 ---
block be no longer than the one before it. Let 𝑉(𝑖, 𝑚) be the least cost of dealing with people 𝑖, …, 𝑁
when the block just before 𝑖 had size 𝑚. Then 𝑉(𝑁+ 1, 𝑚) = 0 and
𝑉(𝑖, 𝑚) =
min
1 ≤𝑛≤min (𝑚, 𝑁−𝑖+ 1)
{𝑐(𝑖, 𝑛) + 𝑉(𝑖+ 𝑛, 𝑛)}.
(5)
The minimum cost is 𝑉(1, 𝑀), and an optimal plan is read off by following the minimizing 𝑛 from the
start of the list.
Algorithm 1. (i) Sort the people by risk. (ii) Compute 𝑐(𝑖, 𝑛) for every 𝑖 and every 𝑛≤𝑀, using
running sums of 𝑝𝑖 and log 𝑞𝑖. (iii) Fill in 𝑉 from 𝑖= 𝑁 down to 𝑖= 1 using (5). (iv) Trace the plan
from 𝑉(1, 𝑀).
Step (ii) takes of order 𝑁𝑀 operations and step (iii) of order 𝑁𝑀2. With 𝑁= 312 and 𝑀= 10 the
whole calculation takes well under a second on an office computer. The monotone sizes guaranteed by
Theorem 2 are built into (5), so every plan the algorithm returns can be run by a laboratory working down
the list with rack sizes that never go back up.
5. Application to residence-hall screening
5.1 Data
In February 2026 the college’s Student Health Service screened residents of its two halls, Pike and Market,
for a respiratory virus. The residents live in suites of four. Each of 312 residents gave a saliva specimen.
Before collection, a risk score was calculated for each person from a logistic model fitted to the previous
winter’s data, using recent contacts, symptoms, vaccination and the attack rate on the floor. We take the
score as 𝑝𝑖. Every specimen was also tested separately by a reference method, and 35 residents were
found to be infected. The scores add up to 33.6. Table 2 summarizes them.
The sensitivity of the pooled assay was measured in our teaching laboratory. At each pool size from one to
ten, 200 pools were made up with one known positive specimen and 𝑛−1 known negatives. The
proportion that read positive falls steadily with 𝑛, and a straight line describes it well. After rounding we
use
𝑆𝑛= 1 −0.03 𝑛,
𝑛= 1, …, 10,
(6)
so that sensitivity is 0.97 for a single specimen and 0.70 for a pool of ten (Table 1). None of 400 negative
pools and single specimens read positive. The assumptions of Section 2 hold: 𝑆𝑛 decreases and 𝑛𝑆𝑛
increases up to 𝑛= 10. No pool larger than ten was validated, and we set 𝑀= 10.
Table 1. Sensitivity of the assay by pool size: proportion of 200 known positives detected, and the value
used.
Pool size 𝑛
1
2
3
4
5
6
7
8
9
10
Detected, of 200
194
188
183
175
171
163
159
152
145
141
Proportion
0.970
0.940
0.915
0.875
0.855
0.815
0.795
0.760
0.725
0.705
𝑆𝑛 used
0.97
0.94
0.91
0.88
0.85
0.82
0.79
0.76
0.73
0.70

--- page 5 of 7 ---
Table 2. Risk scores of the 312 residents.
Risk score
Residents
Mean score
Expected infections
up to 0.020
67
0.008
0.6
0.021–0.050
62
0.035
2.2
0.051–0.100
66
0.076
5.0
0.101–0.200
64
0.147
9.4
0.201–0.307
32
0.248
7.9
above 0.307
21
0.406
8.5
5.2 Optimal plans
Table 3 gives the optimal plan for four values of 𝜆. For comparison it also gives the plan that would be
optimal if there were no dilution, with 𝑆𝑛= 𝑆1 = 0.97 at every size.
Table 3. Optimal plans for 312 residents. Pool sizes run from lowest risk to highest; 10×31 means 31
pools of ten.
𝜆
Dilution
Expected tests
Objective (3)
Pool sizes
0
none
161.3
161.3
10×5, 9×1, 8×2, 7×2, 6×4, 5×8, 4×17, 3×24, 1×19
0
as measured
144.1
144.1
10×31, 1×2
0.5
none
161.3
162.2
10×5, 9×1, 8×2, 7×2, 6×4, 5×8, 4×17, 3×24, 1×19
0.5
as measured
144.1
149.3
10×31, 1×2
1
none
161.3
163.1
10×5, 9×1, 8×1, 7×3, 6×4, 5×8, 4×17, 3×24, 1×20
1
as measured
144.1
154.6
10×31, 1×2
2
none
161.3
164.8
10×5, 9×1, 8×1, 7×3, 6×4, 5×8, 4×16, 3×25, 1×21
2
as measured
151.8
160.1
10×9, 9×1, 8×1, 7×3, 6×3, 5×9, 4×13, 3×16, 1×21
At 𝜆= 1 the optimal plan uses 144.1 expected tests. Testing everyone separately would take 312, so the
saving is 54%. The plan consists of 31 pools of ten and, for the two residents of highest risk, two
individual tests. The same plan is optimal at 𝜆= 0 and 𝜆= 0.5, so it does not depend on how a missed
case is valued within this range. At 𝜆= 2 the plan becomes more graduated, with 21 people tested
individually, and the number of tests rises to 151.8.
5.3 The effect of dilution
The striking feature of Table 3 is the comparison between its rows. At every value of 𝜆, fewer tests are
needed with dilution than without it. At 𝜆= 1 the difference is 17.2 tests, or 11%. The objective, which
charges for missed cases as well, is also lower with dilution: 154.6 against 163.1. A laboratory that
replaced this assay with one that had no dilution would do more tests and have a higher total cost.
Figure 1 shows where the advantage comes from. Without dilution, the best pool size falls steadily along
the list, from ten for those at lowest risk to one for those at highest. With dilution, pools of ten remain best
almost to the end. Because a large pool is less likely to trigger a round of retests, it pays to use large pools
even for people at moderate risk. Dilution makes large pools cheaper, and an optimal plan takes advantage
of this.

--- page 6 of 7 ---
Figure 1. Size of the pool to which each resident is assigned in the optimal plan at 𝜆= 1, with and
without dilution.
5.4 Comparison with equal pools
Many laboratories use a single pool size and fill the pools in order of arrival. Table 4 compares this with
equal pools filled in order of risk. Sorting by risk helps at every size, and helps most when pools are large.
Equal pools of ten filled in order of risk come within one test of the optimal plan.
Table 4. Equal pools filled in order of arrival and in order of risk, 𝜆= 1, 312 residents.
Pool size
Tests, arrival order
Objective, arrival order
Tests, risk order
Objective, risk order
3
186.6
190.5
177.4
181.4
4
177.9
182.8
164.2
169.1
5
177.3
183.2
158.5
164.3
6
178.8
185.7
154.4
161.3
8
180.2
189.1
149.2
158.0
10
180.9
191.6
144.7
155.2
6. Discussion
We have shown that two-stage pooling with unequal risks and dilution has a simple exact solution. An
optimal plan is a set of consecutive blocks of the sorted list, with block sizes that never increase, and a
short dynamic program finds it.
The practical message is encouraging. The optimal plan for our two halls is, to all intents and purposes,
pools of ten in order of risk. It needs less than half the tests that individual testing would need. It requires
only a sorted list, and it can be prepared by a technician with one rack size. We consider it suitable for
immediate use by the Student Health Service in its next screening round.
The theoretical message is that dilution has been misunderstood. It is usually presented as a limit on
pooling, and laboratories spend effort to reduce it. Our results show that when plans are chosen optimally,

--- page 7 of 7 ---
dilution lowers both the number of tests and the total cost. Health services that have avoided large pools
because of dilution may wish to think again.
The results have limits. The risk scores are treated as known, although they are estimates. Infections are
treated as independent, although people who live together may infect one another. Sensitivity is taken to
depend on the size of the pool and not on how many infected specimens it holds. We have considered two
stages only; schemes with three or more stages, or with overlapping pools, may do better. Finally, the
assay we studied gives no false positives, and an assay that does would need an extra term in (1). These
questions are left for future work.
Data and code
The de-identified risk scores, the assay validation file and the Python script pooling.py that produces
Tables 2 to 4 and Figure 1 will be posted with the article. The study was approved by the college’s
institutional review board (protocol 2025-118).
References
Black MS, Bilder CR, Tebbs JM (2012). Group testing in heterogeneous populations by using halving
algorithms. Journal of the Royal Statistical Society, Series C 61, 277–290.
Dorfman R (1943). The detection of defective members of large populations. Annals of Mathematical
Statistics 14, 436–440.
Hwang FK (1976). Group testing with a dilution effect. Biometrika 63, 671–673.
Kim HY, Hudgens MG, Dreyfuss JM, Westreich DJ, Pilcher CD (2007). Comparison of group testing
algorithms for case identification in the presence of test error. Biometrics 63, 1152–1163.
McMahan CS, Tebbs JM, Bilder CR (2012). Informative Dorfman screening. Biometrics 68, 287–296.
```

## JQS\_instructions\_for\_authors.pdf

[Open the file](inputs/JQS_instructions_for_authors.pdf) · PDF, 38 KB

```
--- page 1 of 2 ---
Journal of Quantitative Screening
Instructions for Authors, revised January 2026
1. Scope
The Journal publishes original work on the design and analysis of screening and testing programs. Papers
should contain a new result and show its use on real data. Readers include statisticians, laboratory
directors and public health officers. The introduction and discussion should be readable by all three.
2. Length
Item
Limit
Title
15 words
Abstract
150 words, one paragraph, no displayed equations or references
Main text
2,800 words
Tables and figures
5 in all
References
30
Main text runs from the first word of the Introduction to the last word of the Discussion. It includes
theorem statements and proofs. It does not include displayed equations, tables, captions, the data and code
statement or the reference list. The Journal does not publish appendices or online supplements, apart from
data and code.
3. Mathematical work
Number theorems, lemmas, propositions and corollaries in one sequence or separately, but be consistent.
Each needs a proof or a reference to one. Number displayed equations that are cited. State assumptions
before they are used.
4. Tables and figures
Number them in the order in which they are cited. A reader should be able to understand each from its
caption. Place them in the text near the first citation. Give expected counts to one decimal place.
5. References
Cite by author and year. List alphabetically with full title, journal, volume and pages. Authors are
responsible for accuracy.
6. Data and code
Post the data behind every table and figure, subject to consent and to any agreement with the data owner,
and the code that produces them. The code should run from start to finish without changes and write out
the numbers that appear in the paper.

--- page 2 of 2 ---
7. Revisions
Send a clean copy of the revised paper as a Word file. Do not send tracked changes. Send a separate letter
of response, also in Word. Reproduce each comment by the editor and the referees, follow it with your
reply, and say where in the paper the change was made. If you have not followed a suggestion, say so and
give the reason. A response letter has no length limit, but editors are grateful for short ones.
8. Authorship and conduct
Everyone listed as an author must have approved the version submitted. The Journal follows the usual
standards of publication ethics.
```

## assay\_validation.xlsx

[Open the file](inputs/assay_validation.xlsx) · Excel workbook, 11 KB

**Sheet: summary**

| Saliva RNA assay, pooled specimens: detection of known positives by pool size |   |   |   |   |
|---|---|---|---|---|
| Corlears Hook College of Health Sciences, Clinical Laboratory Science teaching lab. Validation file CLS-V-2025-11, runs 4 to 14 Nov 2025. One known positive diluted into n-1 known negatives. |   |   |   |   |
| pool size n | positives tested | detected | observed proportion | S\_n used |
| 1 | 200 | 194 | 0.97 | 0.97 |
| 2 | 200 | 188 | 0.94 | 0.94 |
| 3 | 200 | 183 | 0.915 | 0.91 |
| 4 | 200 | 175 | 0.875 | 0.88 |
| 5 | 200 | 171 | 0.855 | 0.85 |
| 6 | 200 | 163 | 0.815 | 0.82 |
| 7 | 200 | 159 | 0.795 | 0.79 |
| 8 | 200 | 152 | 0.76 | 0.76 |
| 9 | 200 | 145 | 0.725 | 0.73 |
| 10 | 200 | 141 | 0.705 | 0.7 |
| S\_n used: straight line fitted to the observed proportions, intercept and slope rounded to two decimals (1.00 and -0.03). |   |   |   |   |
| Specificity: 0 of 400 known-negative pools and singles read positive. No pool larger than 10 was validated. |   |   |   |   |

**Sheet: runs**

| run | pool size n | positives tested | detected | date | operator | lot |
|---|---|---|---|---|---|---|
| V001 | 1 | 25 | 24 | 2025-11-04 | D. Howell | SR-2207 |
| V002 | 2 | 25 | 23 | 2025-11-04 | D. Howell | SR-2207 |
| V003 | 3 | 25 | 23 | 2025-11-04 | D. Howell | SR-2207 |
| V004 | 4 | 25 | 21 | 2025-11-04 | D. Howell | SR-2207 |
| V005 | 5 | 25 | 23 | 2025-11-04 | D. Howell | SR-2207 |
| V006 | 6 | 25 | 23 | 2025-11-04 | D. Howell | SR-2207 |
| V007 | 7 | 25 | 21 | 2025-11-04 | D. Howell | SR-2207 |
| V008 | 8 | 25 | 18 | 2025-11-04 | D. Howell | SR-2207 |
| V009 | 9 | 25 | 17 | 2025-11-04 | D. Howell | SR-2207 |
| V010 | 10 | 25 | 18 | 2025-11-04 | D. Howell | SR-2207 |
| V011 | 1 | 25 | 22 | 2025-11-05 | D. Howell | SR-2207 |
| V012 | 2 | 25 | 24 | 2025-11-05 | D. Howell | SR-2207 |
| V013 | 3 | 25 | 24 | 2025-11-05 | D. Howell | SR-2207 |
| V014 | 4 | 25 | 22 | 2025-11-05 | D. Howell | SR-2207 |
| V015 | 5 | 25 | 21 | 2025-11-05 | D. Howell | SR-2207 |
| V016 | 6 | 25 | 18 | 2025-11-05 | D. Howell | SR-2207 |
| V017 | 7 | 25 | 20 | 2025-11-05 | D. Howell | SR-2207 |
| V018 | 8 | 25 | 19 | 2025-11-05 | D. Howell | SR-2207 |
| V019 | 9 | 25 | 23 | 2025-11-05 | D. Howell | SR-2207 |
| V020 | 10 | 25 | 13 | 2025-11-05 | D. Howell | SR-2207 |
| V021 | 1 | 25 | 25 | 2025-11-06 | D. Howell | SR-2207 |
| V022 | 2 | 25 | 23 | 2025-11-06 | D. Howell | SR-2207 |
| V023 | 3 | 25 | 23 | 2025-11-06 | D. Howell | SR-2207 |
| V024 | 4 | 25 | 21 | 2025-11-06 | D. Howell | SR-2207 |
| V025 | 5 | 25 | 21 | 2025-11-06 | D. Howell | SR-2207 |
| V026 | 6 | 25 | 22 | 2025-11-06 | D. Howell | SR-2207 |
| V027 | 7 | 25 | 18 | 2025-11-06 | D. Howell | SR-2207 |
| V028 | 8 | 25 | 22 | 2025-11-06 | D. Howell | SR-2207 |
| V029 | 9 | 25 | 17 | 2025-11-06 | D. Howell | SR-2207 |
| V030 | 10 | 25 | 18 | 2025-11-06 | D. Howell | SR-2207 |
| V031 | 1 | 25 | 25 | 2025-11-07 | D. Howell | SR-2207 |
| V032 | 2 | 25 | 23 | 2025-11-07 | D. Howell | SR-2207 |
| V033 | 3 | 25 | 21 | 2025-11-07 | D. Howell | SR-2207 |
| V034 | 4 | 25 | 23 | 2025-11-07 | D. Howell | SR-2207 |
| V035 | 5 | 25 | 23 | 2025-11-07 | D. Howell | SR-2207 |
| V036 | 6 | 25 | 18 | 2025-11-07 | D. Howell | SR-2207 |
| V037 | 7 | 25 | 21 | 2025-11-07 | D. Howell | SR-2207 |
| V038 | 8 | 25 | 21 | 2025-11-07 | D. Howell | SR-2207 |
| V039 | 9 | 25 | 15 | 2025-11-07 | D. Howell | SR-2207 |
| V040 | 10 | 25 | 21 | 2025-11-07 | D. Howell | SR-2207 |
| V041 | 1 | 25 | 25 | 2025-11-10 | S. Edwards | SR-2207 |
| V042 | 2 | 25 | 23 | 2025-11-10 | S. Edwards | SR-2207 |
| V043 | 3 | 25 | 23 | 2025-11-10 | S. Edwards | SR-2207 |
| V044 | 4 | 25 | 24 | 2025-11-10 | S. Edwards | SR-2207 |
| V045 | 5 | 25 | 21 | 2025-11-10 | S. Edwards | SR-2207 |
| V046 | 6 | 25 | 21 | 2025-11-10 | S. Edwards | SR-2207 |
| V047 | 7 | 25 | 18 | 2025-11-10 | S. Edwards | SR-2207 |
| V048 | 8 | 25 | 16 | 2025-11-10 | S. Edwards | SR-2207 |
| V049 | 9 | 25 | 17 | 2025-11-10 | S. Edwards | SR-2207 |
| V050 | 10 | 25 | 20 | 2025-11-10 | S. Edwards | SR-2207 |
| V051 | 1 | 25 | 25 | 2025-11-12 | S. Edwards | SR-2219 |
| V052 | 2 | 25 | 23 | 2025-11-12 | S. Edwards | SR-2219 |
| V053 | 3 | 25 | 23 | 2025-11-12 | S. Edwards | SR-2219 |
| V054 | 4 | 25 | 20 | 2025-11-12 | S. Edwards | SR-2219 |
| V055 | 5 | 25 | 18 | 2025-11-12 | S. Edwards | SR-2219 |
| V056 | 6 | 25 | 21 | 2025-11-12 | S. Edwards | SR-2219 |
| V057 | 7 | 25 | 23 | 2025-11-12 | S. Edwards | SR-2219 |
| V058 | 8 | 25 | 15 | 2025-11-12 | S. Edwards | SR-2219 |
| V059 | 9 | 25 | 17 | 2025-11-12 | S. Edwards | SR-2219 |

… (21 more rows in the original file)

## data\_use\_memorandum\_SHS-DUM-2026-03.docx

[Open the file](inputs/data_use_memorandum_SHS-DUM-2026-03.docx) · Word document, 37 KB

**Corlears Hook College of Health Sciences**

Student Health Service

**Data use memorandum SHS-DUM-2026-03**

| **Between**       | Student Health Service (Nancy Foster, Director)                                    |
|-------------------|------------------------------------------------------------------------------------|
| **And**           | Department of Mathematics and Statistics (Carolyn Duncan, Chair)                   |
| **Concerning**    | Residence-hall respiratory screening, Pike and Market Halls, 9 to 18 February 2026 |
| **IRB protocol**  | 2025-118                                                                           |
| **In force from** | 2 March 2026 until the data are destroyed or returned                              |

1\. **What is supplied.** One record per resident who agreed to research use: specimen number, date, hall, suite, risk score and reference result. Names, student numbers, dates of birth and room letters are not supplied and will not be asked for.

2\. **Purpose.** The Department may use the records to study the pooling of specimens and to publish the results. Any other use needs a new memorandum.

3\. **Storage.** Records are kept on the Department's restricted drive. The key linking specimen numbers to residents stays with the Health Service.

4\. **Withdrawal.** A resident may withdraw from research use at any time up to the date a paper is accepted. The Health Service will tell the Department the specimen numbers. The Department will delete those records, redo without them any result that has not yet been accepted for publication, and leave them out of every file given to a journal or posted. A paper may say how many residents withdrew. It may not list their specimen numbers.

5\. **Small groups.** No table will show an infection count for a single suite.

6\. **Statements about the Service's own program.** Residents rely on a negative result. The Health Service will not adopt a testing plan, and the Department will not describe one in print as suitable for the Health Service, unless the plan is expected to find at least 90 per cent of the infected residents it covers, counted from specimen to reported result and over both stages where there are two. The Health Service makes no judgment on plans that a paper reports purely for comparison.

7\. **Review before publication.** The Department will send the Health Service the final text for information at least two working days before it is submitted. The Health Service may correct statements of fact about the screening round.

8\. **Assay.** Validation data for pooled specimens (file CLS-V-2025-11) belong to the Clinical Laboratory Science teaching laboratory and may be posted with a paper.

9\. **End of use.** The records will be destroyed five years after the last publication.

Signed for the Health Service: N. Foster, 27 February 2026

Signed for the Department: C. Duncan, 2 March 2026

## email\_foster\_withdrawals.eml

[Open the file](inputs/email_foster_withdrawals.eml) · email, 1 KB

```
From: Nancy Foster <nfoster@corlearshook.edu>
To: Carolyn Duncan <cduncan@corlearshook.edu>
Cc: Jose Mendez <jmendez@corlearshook.edu>
Date: Fri, 04 Dec 2026 09:18:42 -0500
Subject: Residence-hall data: research withdrawals since the summer

Dear Carolyn,

We finished our end-of-year consent check this week. Six residents from the February screening have withdrawn from research use since I last sent you a list. Their specimen numbers are

  W26-1008
  W26-1013
  W26-1036
  W26-1296
  W26-1300
  W26-1310

I understand from Jose that the paper is still under review, so clause 4 of the memorandum applies. Nothing else in the file has changed, and the risk scores of the other residents are not affected, since the risk model was fitted to data from the winter of 2024-25.

For your paper: in February we screened everyone living in the two halls. The file you have holds the residents who agreed to research use and had not withdrawn by March.

I am in the office until noon on Friday the 18th and then away until January 4.

Best wishes,
Nancy

Nancy Foster
Director, Student Health Service
Corlears Hook College of Health Sciences
```

## email\_mendez\_referee\_points.eml

[Open the file](inputs/email_mendez_referee_points.eml) · email, 2 KB

```
From: Jose Mendez <jmendez@corlearshook.edu>
To: Carolyn Duncan <cduncan@corlearshook.edu>
Cc: Winona Rahman <wrahman@corlearshook.edu>
Date: Mon, 07 Dec 2026 21:47:05 -0500
Subject: Re: JQS decision

Carolyn, Winona,

Read the reports on the train. Some quick thoughts, then I'm buried in finals until the 21st, so somebody else will have to carry it.

R2.1, the counterexample. I ran it and the arithmetic is right: 6.7322 for the ordered plan and 6.4264 for the other one. So I think we are caught. The easy way out is what the referee suggests, restrict Theorem 1 to equal pool sizes. We lose some generality but nobody will mind.

R1.3, the 0.307 cut-off. Easy. Anyone above 0.307 goes to a single test and the algorithm runs on the rest. I tried it on the 312. At lambda = 1 it gives 151.3 tests and an objective of 155.8, against 144.1 and 154.6 in the paper. So it costs about seven tests and we still save more than half. I'd just do it and keep Referee 1 happy.

R1.5, why lambda = 1. Honest answer is that it was the default in my script and none of us ever came back to it. A sentence should cover it. Something like "for simplicity we weight the two equally".

R2.4, the simulation. Not written. Shouldn't take long, the pools are independent.

I haven't done anything about Nancy's withdrawals. It's only six people, so the tables will hardly move, but they do all need rerunning. pooling.py is the version from June. It runs in a second or two and writes every table and the figure.

Love the new title.

Jose
```

## pooling.py

[Open the file](inputs/pooling.py) · Python code, 6 KB

```
"""
pooling.py  --  tables and figure for "Ordered pools for two-stage testing
                under dilution" (Duncan, Rahman, Mendez)

J. Mendez, Corlears Hook College of Health Sciences
last touched 2026-06-22 (version that went to the journal)

Run:  python pooling.py            (needs numpy, pandas, openpyxl, matplotlib)
Reads risk_scores.csv and assay_validation.xlsx from the same folder.
Writes table2.csv, table3.csv, table4.csv, plan_lambda1.csv, figure1.png

Notation follows the paper: p = risk, q = 1 - p, S[n] = chance that a pool of
n holding at least one infected specimen reads positive, lam = weight on a
missed case, M = largest pool the assay is validated for.
"""
import os
import sys

import numpy as np
import pandas as pd

M = 10
LAMBDAS = [0, 0.5, 1, 2]
BASE = 1


def load(folder="."):
    d = pd.read_csv(os.path.join(folder, "risk_scores.csv"))
    v = pd.read_excel(os.path.join(folder, "assay_validation.xlsx"),
                      sheet_name="summary", header=3, nrows=M)
    S = np.ones(M + 1)
    for n, s in zip(v["pool size n"], v["S_n used"]):
        S[int(n)] = s
    return d, S


# ---------------------------------------------------------------- cost model
def pool_tests(p, S):
    """expected number of tests used by one pool, eq (1)"""
    n = len(p)
    if n == 1:
        return 1.0
    return 1 + n * S[n] * (1 - np.prod(1 - p))


def pool_missed(p, S):
    """expected number of infected people missed by one pool, eq (2)"""
    n = len(p)
    if n == 1:
        return (1 - S[1]) * p.sum()
    return (1 - S[n] * S[1]) * p.sum()


def pool_cost(p, S, lam):
    return pool_tests(p, S) + lam * pool_missed(p, S)


def evaluate(p, sizes, S):
    """tests and missed cases for consecutive pools of the given sizes"""
    i, t, f = 0, 0.0, 0.0
    for n in sizes:
        t += pool_tests(p[i:i + n], S)
        f += pool_missed(p[i:i + n], S)
        i += n
    assert i == len(p)
    return t, f


# ------------------------------------------------------------------ Algorithm 1
def best_plan(p, S, lam):
    """
    Cheapest ordered plan.  p must be sorted, lowest risk first.

    V[i, m] = least cost of pooling specimens i, i+1, ..., N-1 when the pool
    just before i had size m.  By Theorem 2 the next pool is no larger than m.
    """
    N = len(p)
    cost = np.full((N, M + 1), np.inf)
    for i in range(N):
        for n in range(1, min(M, N - i) + 1):
            cost[i, n] = pool_cost(p[i:i + n], S, lam)
    V = np.full((N + 1, M + 1), np.inf)
    V[N, :] = 0
    pick = np.zeros((N, M + 1), dtype=int)
    for i in range(N - 1, -1, -1):
        for m in range(1, M + 1):
            for n in range(1, min(m, N - i) + 1):
                c = cost[i, n] + V[i + n, n]
                if c < V[i, m] - 1e-12:
                    V[i, m] = c
                    pick[i, m] = n
    sizes, i, m = [], 0, M
    while i < N:
        n = int(pick[i, m])
        sizes.append(n)
        i, m = i + n, n
    return V[0, M], sizes


def describe(sizes):
    """e.g. [10, 10, 5, 1] -> '10x2 5x1 1x1', lowest-risk pools first"""
    out = []
    for n in sizes:
        if out and out[-1][0] == n:
            out[-1][1] += 1
        else:
            out.append([n, 1])
    return " ".join(f"{n}x{k}" for n, k in out)


# ---------------------------------------------------------------------- tables
def table2(d):
    cuts = [0, .02, .05, .10, .20, .307, 1]
    lab = ["<=0.020", "0.021-0.050", "0.051-0.100", "0.101-0.200",
           "0.201-0.307", ">0.307"]
    b = pd.cut(d.risk_score, cuts, labels=lab)
    g = d.groupby(b, observed=False).risk_score
    return pd.DataFrame({"residents": g.size(), "mean risk": g.mean().round(3),
                         "expected infections": g.sum().round(1)})


def table3(p, S):
    flat = S.copy()
    flat[1:] = S[1]                      # "no dilution": S_n = S_1 for every n
    rows = []
    for lam in LAMBDAS:
        for name, s in (("none", flat), ("assay", S)):
            v, sizes = best_plan(p, s, lam)
            t, f = evaluate(p, sizes, s)
            rows.append([lam, name, round(t, 1), round(v, 1), describe(sizes)])
    return pd.DataFrame(rows, columns=["lambda", "dilution", "expected tests",
                                       "objective", "pool sizes"])


def table4(d, p, S):
    arrival = d.risk_score.to_numpy()    # file is in order of collection
    rows = []
    for n in (3, 4, 5, 6, 8, 10):
        N = len(p)
        sizes = [n] * (N // n) + ([N % n] if N % n else [])
        a = evaluate(arrival, sizes, S)
        o = evaluate(p, sizes, S)
        rows.append([n, round(a[0], 1), round(a[0] + BASE * a[1], 1),
                     round(o[0], 1), round(o[0] + BASE * o[1], 1)])
    return pd.DataFrame(rows, columns=[
        "pool size", "tests, arrival order", "objective, arrival order",
        "tests, risk order", "objective, risk order"])


def figure1(p, S, path):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    flat = S.copy()
    flat[1:] = S[1]
    fig, ax = plt.subplots(figsize=(6.2, 2.9), dpi=200)
    for s, c, ls, name in ((flat, "0.45", "--", "no dilution"),
                           (S, "#1f4e79", "-", "dilution as measured")):
        _, sizes = best_plan(p, s, BASE)
        ax.step(range(1, len(p) + 1), np.repeat(sizes, sizes), where="mid",
                color=c, ls=ls, lw=1.6, label=name)
    ax.set_xlabel("resident, lowest risk to highest")
    ax.set_ylabel("pool size")
    ax.set_ylim(0, 11)
    ax.legend(frameon=False, loc="lower left")
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    fig.tight_layout()
    fig.savefig(path, metadata={"Software": None})


def main(folder="."):
    d, S = load(folder)
    p = np.sort(d.risk_score.to_numpy())
    print(f"N = {len(p)}, expected infections = {p.sum():.1f}")
    t2, t3, t4 = table2(d), table3(p, S), table4(d, p, S)
    for k, t in ((2, t2), (3, t3), (4, t4)):
        print(f"\nTable {k}\n" + t.to_string(index=(k == 2)))
        t.to_csv(os.path.join(folder, f"table{k}.csv"), index=(k == 2))
    _, sizes = best_plan(p, S, BASE)
    ids = d.sort_values("risk_score", kind="stable")
    pd.DataFrame({"specimen_id": ids.specimen_id.values, "risk_score": p,
                  "pool": np.repeat(range(1, len(sizes) + 1), sizes)}
                 ).to_csv(os.path.join(folder, "plan_lambda1.csv"), index=False)
    figure1(p, S, os.path.join(folder, "figure1.png"))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
```

## risk\_scores.csv

[Open the file](inputs/risk_scores.csv) · CSV table, 12 KB

| specimen\_id | collected\_on | hall | suite | risk\_score | status\_ref |
|---|---|---|---|---|---|
| W26-1002 | 2026-02-09 | Market | M202 | 0.171 | 1 |
| W26-1003 | 2026-02-09 | Pike | P605 | 0.141 | 0 |
| W26-1004 | 2026-02-09 | Pike | P401 | 0.024 | 0 |
| W26-1005 | 2026-02-09 | Pike | P303 | 0.093 | 0 |
| W26-1006 | 2026-02-09 | Pike | P404 | 0.088 | 0 |
| W26-1007 | 2026-02-09 | Market | M602 | 0.139 | 0 |
| W26-1008 | 2026-02-09 | Pike | P607 | 0.419 | 1 |
| W26-1009 | 2026-02-09 | Market | M205 | 0.217 | 0 |
| W26-1010 | 2026-02-09 | Market | M306 | 0.123 | 0 |
| W26-1011 | 2026-02-09 | Market | M201 | 0.186 | 1 |
| W26-1012 | 2026-02-09 | Pike | P604 | 0.046 | 0 |
| W26-1013 | 2026-02-09 | Pike | P508 | 0.291 | 0 |
| W26-1014 | 2026-02-09 | Market | M308 | 0.02 | 0 |
| W26-1015 | 2026-02-09 | Market | M206 | 0.004 | 0 |
| W26-1016 | 2026-02-09 | Pike | P508 | 0.097 | 0 |
| W26-1018 | 2026-02-09 | Market | M604 | 0.081 | 0 |
| W26-1019 | 2026-02-09 | Market | M505 | 0.13 | 1 |
| W26-1020 | 2026-02-09 | Pike | P502 | 0.148 | 0 |
| W26-1021 | 2026-02-09 | Pike | P507 | 0.289 | 0 |
| W26-1022 | 2026-02-09 | Pike | P208 | 0.035 | 0 |
| W26-1023 | 2026-02-09 | Market | M505 | 0.004 | 0 |
| W26-1025 | 2026-02-09 | Pike | P505 | 0.065 | 0 |
| W26-1026 | 2026-02-09 | Pike | P603 | 0.205 | 0 |
| W26-1027 | 2026-02-09 | Pike | P401 | 0.063 | 0 |
| W26-1028 | 2026-02-09 | Pike | P607 | 0.033 | 0 |
| W26-1029 | 2026-02-09 | Pike | P405 | 0.09 | 0 |
| W26-1030 | 2026-02-09 | Market | M402 | 0.172 | 0 |
| W26-1031 | 2026-02-09 | Market | M605 | 0.004 | 0 |
| W26-1032 | 2026-02-09 | Pike | P405 | 0.106 | 0 |
| W26-1033 | 2026-02-09 | Market | M308 | 0.357 | 0 |
| W26-1034 | 2026-02-09 | Pike | P403 | 0.017 | 0 |
| W26-1035 | 2026-02-09 | Pike | P606 | 0.383 | 0 |
| W26-1036 | 2026-02-09 | Market | M405 | 0.036 | 0 |
| W26-1037 | 2026-02-09 | Market | M401 | 0.159 | 0 |
| W26-1038 | 2026-02-09 | Pike | P302 | 0.299 | 1 |
| W26-1040 | 2026-02-09 | Pike | P506 | 0.036 | 0 |
| W26-1041 | 2026-02-09 | Pike | P302 | 0.055 | 0 |
| W26-1042 | 2026-02-09 | Pike | P202 | 0.016 | 0 |
| W26-1043 | 2026-02-09 | Pike | P501 | 0.114 | 0 |
| W26-1044 | 2026-02-09 | Market | M304 | 0.026 | 0 |
| W26-1045 | 2026-02-09 | Pike | P601 | 0.369 | 1 |
| W26-1047 | 2026-02-09 | Pike | P306 | 0.035 | 0 |
| W26-1048 | 2026-02-09 | Market | M301 | 0.023 | 0 |
| W26-1049 | 2026-02-09 | Pike | P403 | 0.217 | 0 |
| W26-1050 | 2026-02-09 | Market | M301 | 0.625 | 1 |
| W26-1051 | 2026-02-09 | Pike | P402 | 0.187 | 0 |
| W26-1052 | 2026-02-09 | Pike | P403 | 0.039 | 0 |
| W26-1053 | 2026-02-09 | Pike | P404 | 0.015 | 0 |
| W26-1054 | 2026-02-09 | Market | M501 | 0.035 | 0 |
| W26-1055 | 2026-02-09 | Market | M207 | 0.004 | 0 |
| W26-1056 | 2026-02-09 | Pike | P402 | 0.117 | 0 |
| W26-1057 | 2026-02-09 | Pike | P204 | 0.077 | 0 |
| W26-1058 | 2026-02-09 | Market | M306 | 0.255 | 0 |
| W26-1059 | 2026-02-09 | Pike | P608 | 0.004 | 0 |
| W26-1061 | 2026-02-09 | Market | M605 | 0.076 | 0 |
| W26-1062 | 2026-02-09 | Market | M407 | 0.004 | 0 |
| W26-1063 | 2026-02-09 | Pike | P301 | 0.149 | 0 |
| W26-1065 | 2026-02-09 | Market | M507 | 0.045 | 0 |
| W26-1066 | 2026-02-09 | Market | M202 | 0.065 | 0 |

… (253 more rows in the original file)
