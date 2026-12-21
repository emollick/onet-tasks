# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## one\_page\_for\_Omar\_and\_Lorraine.docx

[Open the file](output/one_page_for_Omar_and_Lorraine.docx) · Word document, 38 KB

To Omar Bell and Lorraine Banks, Thread Creek Controls. From Piotr Jimenez, Kearsley Research Institute. 12 December 2026.

**No. The rule in section 3.5 gives wrong shares on all eight systems.** By my estimate from the fitted life models, the September plan and 2025 claim costs, about \$21.1 million of claims would be split, and about \$3.9 million of it would land on the wrong part. The right shares are ready: load column D, “Caused share”, from the Table tab of the workbook.

#### Why it fails

- **Cover stops at 6,000 hours.** The rule shares out every failure a system will ever have. You pay only for the early ones. This alone breaks TC-11, TC-12 and TC-17.

- **Parts wear out.** A part that rarely fails early should carry little of the early cost. This hits TC-13, TC-14 and TC-18.

- **Parts affect each other.** Pulling a motor on TC-15 overloads the other one. On TC-16 a surge can take both boards.

The bench missed this because it ran with no hour limit, and three of its five setups used identical parts. Identical parts get equal shares under almost any rule. Adding to 100% proves nothing either: TC-15 adds to 100% and is out by 31 points.

| **System**             | **Part furthest out**  | **Rule in 3.5** | **Right share** | **Money on wrong part** |
|------------------------|------------------------|-----------------|-----------------|-------------------------|
| TC-11 Steering sensing | Controller             | 18.4%           | 27.3%           | \$0.46 M                |
| TC-12 Brake manifold   | Secondary outlet valve | 27.8%           | 34.2%           | \$0.18 M                |
| TC-13 Fan drive        | Fan, high side         | 28.3%           | 12.1%           | \$0.06 M                |
| TC-14 Belt drive       | Electronic clutch      | 49.4%           | 96.4%           | \$0.87 M                |
| TC-15 Coolant motors   | Coolant motor B        | 51.7%           | 20.6%           | \$0.86 M                |
| TC-16 Control boards   | Control board B        | 28.7%           | 36.1%           | \$0.23 M                |
| TC-17 Hydraulic assist | Assist pump            | 35.9%           | 49.7%           | \$0.27 M                |
| TC-18 Seal pack        | Backup seal            | 64.9%           | 36.0%           | \$0.96 M                |

#### Why no other shortcut will do

Say part 1 always lasts 4,000 hours and the system needs both parts. Part 2 might last 2,000 or 10,000 hours, half the time each. Then it causes half the failures. Or it might last 1,000 hours a third of the time and 8,500 hours otherwise. Then it causes a third. The mean lives are the same in both cases: 4,000 and 6,000 on the rig, 3,000 intact, 0 pulled. So no rule built only on those mean lives (3.4) can give the fraction caused (3.1) on every system (3.3). I would give up 3.4.

#### What section 3 should say

> 3.1 A part’s share is the fraction of covered system failures, those in the first 6,000 operating hours, that the part caused.
>
> 3.2 Shares for a system add to 100%.
>
> 3.3 The same rule is used for every system on the schedule.
>
> 3.4 The rule uses the system layout, how its parts affect each other, and the fitted life model of each part, all as held by Thread Creek reliability. Suppliers will not be asked for anything else.
>
> 3.5 Share = (chance that the part takes the system down within 6,000 hours) / (sum of those chances over all parts of the system). The shares for 2027 are the “Caused share” column of the systems workbook.
>
> 3.6 If one event takes out two parts together and that brings the system down, it is booked to each of them before the shares are scaled to 100%.
>
> 3.7 Shares are worked out again if a layout, a life model or the cover period changes.

#### Two things for Lorraine to check

- **TC-16.** Booking a double-board surge to both boards and then scaling also shrinks the connector, from 34.4% to 25.8%. I followed your instruction. Splitting each surge half and half would give connector 34.4%, board A 34.1%, board B 31.5%.

- **Appendix A.** The finance split is not a safe cross-check. On TC-11, TC-12 and TC-17 it gives the same wrong shares as the rule. I would take it out of the schedule.

## paper/critical\_hours.pdf

[Open the file](output/paper/critical_hours.pdf) · PDF, 204 KB

```
--- page 1 of 10 ---
Critical Hours: When Rate Times Drop Equals Caused Share
Piotr Jimenez
Mathematical Sciences, Kearsley Research Institute, Flint, Michigan
December 2026
Abstract
A system fails when one of its parts fails at a moment when it is needed. Four percentages are in use for
the part’s share of the blame: the fraction of failures it causes, its failure rate times the drop in mean sys‐
tem life when it is pulled, a split used in finance, and the sensitivity of mean life to its rate. On a test
bench they agreed. I show that one fact lies underneath: the drop in mean life is exactly the mean time
during which the part is critical. Rate times drop therefore equals caused share in every system if the
part has an exponential life independent of the others. Among independent lives no other distribution
will do, before or after rescaling. For a fixed set of parts, dependent or not, I give conditions that are
necessary and sufficient for the first three numbers to agree in every system. Load sharing, common
shocks and a limited warranty period each need a different formula, which is given. The fourth number
is the caused share weighted by system life, and agrees with the first for all rates only in series systems.
Every separation is shown by an example that can be checked by hand.
1. The question and the answer
Engineers at a controls manufacturer found that four ways of putting a percentage on each part of a sys‐
tem gave the same answer on five bench setups. They asked whether one principle explains it. Write 𝑇 for
the life of the system and 𝑟𝑖 for the reported failure rate of part 𝑖, which is one over its mean life when
tested alone. The four numbers are
the caused share 𝐶𝑖, the probability that the failure of part 𝑖 is the event that takes the system down;
rate times drop 𝐷𝑖, which is 𝑟𝑖 times the fall in mean system life when part 𝑖 is dead from the start;
the finance split 𝐹𝑖, defined in Section 2, which shares credit across groups of parts in proportion to
the 𝑟𝑖;
the sensitivity 𝑠𝑖, the percentage fall in mean system life for a one percent rise in the failure rate of
part 𝑖.
There is one principle, and it is about time. Call part 𝑖 critical while it is up, the system is up, and the sys‐
tem would go down if part 𝑖 failed now. The caused share is the failure rate of the part added up over its
critical hours. The drop on the bench is the mean number of critical hours. So 𝐶𝑖= 𝐷𝑖 exactly when the
rate that acts during critical hours averages out to the reported rate. Three claims had been made on the
strength of the bench results (an earlier version is manuscript GLJ-2281). Table 1 settles them.
Table 1. The three claims. “Steady” means an exponential life.
Claim
Verdict
Exactly when it holds
Otherwise
Claim 1: 𝐶= 𝐷 for every
system, with load sharing,
and after rescaling for parts
that wear out
False as
stated
For independent lives, exactly when the part
is steady (Theorem 6). With load sharing,
true for every system only if there is no load
effect (Theorem 12).
𝐶𝑖 is the hazard added up
over critical hours: (6),
(12), (14)
Claim 2: 𝐶= 𝐹 for
every system
False as
stated
For given parts: exactly when failure orders fol‐
low the reported rates, condition (10). This holds
for independent steady parts.
𝐶𝑖 is the same split with
P(𝑋𝑖= min𝐴𝑋) in place
of 𝑟𝑖/𝑟(𝐴)
Claim 3: 𝐶= 𝑠 for every
system with steady rates
False
When the mean life is the same whichever
part is the cause. For all rates, only in series
systems (Theorem 16).
𝑠𝑖 is the life-weighted
caused share (15)
1

--- page 2 of 10 ---
What is known. 𝐶𝑖 is the importance measure of Barlow and Proschan [1], who gave the integral form of
(5) for independent parts. It integrates the importance of Birnbaum [2] against the life distribution.
Dependent versions are in Iyer [6] and Marichal and Mathonet [10]. Measures built on the loss of system
life go back to Natvig [12]. The finance split is the weighted Shapley value of Kalai and Samet [7], with
the reported rates as weights. With equal weights it is the value of Shapley [13], and the “credits” are
Harsanyi’s dividends [4]. Condition (10) is Luce’s choice axiom [9] read as a law for failure orders. Load
sharing between two exponential parts is Freund’s model [3], and common shocks are those of Marshall
and Olkin [11]. Differentiating a simulated life along its path, as in the proof of Theorem 16, is standard in
perturbation analysis [5]. Independence of the time and the cause of failure, which is sufficient for 𝐶= 𝑠,
was studied by Kochar and Proschan [8]. Corollary 3 is a short step from the formula in [1], and I claim
no priority for it.
What I believe is new. The converse, that only the exponential law will do and that rescaling does not
help (Theorem 6); the exact conditions for a fixed set of parts with any dependence (Theorem 8) and for
identical parts (Proposition 11); the exact conditions under load sharing (Theorem 12); the characteriza‐
tion of series systems by 𝐶= 𝑠 (Theorem 16(c)); and the impossibility result for rules based on mean
lives (Proposition 19).
2. Setting
Structures. The parts are 𝑁= {1, …, 𝑛}. A system is a function 𝜑 from subsets of 𝑁 to {0, 1}, with
𝜑(𝑈) = 1 if the system is up when exactly the parts in 𝑈 are up. It is monotone (𝑈⊆𝑉 implies
𝜑(𝑈) ≤𝜑(𝑉)), with 𝜑(⌀) = 0 and 𝜑(𝑁) = 1. A part is relevant if it matters for some 𝑈. Systems may
have irrelevant parts, so “every system on 𝑁” means every system built from some or all of the parts. The
series system on 𝐴 is up when all of 𝐴 is up. The credits 𝑑(𝐴) are defined by
𝜑(𝑈) =
∑
𝐴⊆𝑈
𝑑(𝐴),
𝑑(𝐴) =
∑
𝐵⊆𝐴
( −1)|𝐴\𝐵|𝜑(𝐵).
(1)
Lives. Part 𝑖 has life 𝑋𝑖> 0 with finite mean 𝜇𝑖, and 𝑟𝑖= 1/𝜇𝑖 is its reported rate. Write
𝑟(𝐴) = ∑𝑗∈𝐴𝑟𝑗. Except where a section says otherwise, two assumptions are in force:
(A1) no two parts fail at the same instant, that is P(𝑋𝑖= 𝑋𝑗) = 0 for 𝑖≠𝑗;
(A2) pulling a part does not change the lives of the others.
Independence is not assumed unless stated. Failed parts stay failed. Let 𝑈𝑡= {𝑖: 𝑋𝑖> 𝑡}, and let 𝑇 be the
time at which 𝜑(𝑈𝑡) drops to 0. Let 𝑇(𝑖) ≤𝑇 be the same time with part 𝑖 dead at time 0.
The numbers. Let 𝜏∈(0, ∞] be a cover period, with 𝜏= ∞ for whole life, and write 𝑥∧𝑦 for the smaller
of 𝑥 and 𝑦. Define
𝐶𝑖(𝜏) = P(𝑇= 𝑋𝑖≤𝜏),
𝐷𝑖(𝜏) = 𝑟𝑖E[𝑇∧𝜏−𝑇(𝑖) ∧𝜏],
(2)
with 𝐶𝑖= 𝐶𝑖(∞) and 𝐷𝑖= 𝐷𝑖(∞). By (A1) exactly one part causes each failure, so ∑𝑖𝐶𝑖(𝜏) = P(𝑇≤𝜏).
The share of covered failures is 𝐶𝑖(𝜏)/P(𝑇≤𝜏). The finance split is
𝐹𝑖=
∑
𝐴∋𝑖
𝑑(𝐴)
𝑟𝑖
𝑟(𝐴).
(3)
The sensitivity 𝑠𝑖 is −𝜕log E𝑇/𝜕log (rate of part 𝑖).
2

--- page 3 of 10 ---
3. The principle: critical hours
Part 𝑖 is critical at time 𝑡 if 𝑖∈𝑈𝑡, 𝜑(𝑈𝑡) = 1 and 𝜑(𝑈𝑡\𝑖) = 0. Let 𝐾𝑖(𝜏) be the total time before 𝜏 during
which it is critical. Fix the lives of the other parts. Let 𝑎𝑖= 𝑇(𝑖) be the life the system would have with
part 𝑖 pulled, and let 𝑏𝑖∈(0, ∞] be the life it would have if part 𝑖 never failed. Both depend only on the
other lives, and 𝑎𝑖≤𝑏𝑖. Figure 1 shows one run.
Figure 1. A system that needs part 1 and either of parts 2 and 3. Left: one run. Part 2 becomes critical when part 3 fails
and stays so until the system goes down. Pulling part 2 costs exactly those hours. Right: over the same critical hours, the
caused share adds up the true hazard and rate times drop adds up the flat reported rate.
Lemma 1. Part 𝑖 is critical exactly when 𝑎𝑖≤ 𝑡< min (𝑋𝑖, 𝑏𝑖). It causes the failure exactly when
𝑎𝑖< 𝑋𝑖< 𝑏𝑖. With no assumption of independence, 𝐾𝑖(𝜏) = 𝑇∧𝜏−𝑇(𝑖) ∧𝜏, so
𝐷𝑖(𝜏) = 𝑟𝑖E𝐾𝑖(𝜏).
(4)
Proof. Suppose part 𝑖 is up at 𝑡. The system is up if and only if 𝑡< 𝑏𝑖, and it would be up without part 𝑖 if
and only if 𝑡< 𝑎𝑖. This gives the first statement. If 𝑋𝑖≤𝑎𝑖 then 𝑇= 𝑎𝑖. If 𝑎𝑖< 𝑋𝑖< 𝑏𝑖 then the system
goes down at 𝑋𝑖. If 𝑋𝑖≥𝑏𝑖 then 𝑇= 𝑏𝑖. A life equal to 𝑎𝑖 or 𝑏𝑖 is a tie, and has probability 0 by (A1). In
all three cases 𝑇∧𝜏−𝑎𝑖∧𝜏 is the length of [𝑎𝑖, min (𝑋𝑖, 𝑏𝑖)) before 𝜏. ◻
Theorem 2. Let 𝑋𝑖 be independent of the other lives, with distribution function 𝐺𝑖 and survival
function 𝑆𝑖= 1 −𝐺𝑖. The other lives may depend on one another in any way. For every system and
every 𝜏∈(0, ∞],
𝐶𝑖(𝜏) = E ∫𝑎𝑖
𝑏𝑖𝟏{𝑡≤𝜏} 𝑑𝐺𝑖(𝑡),
E𝐾𝑖(𝜏) = E ∫𝑎𝑖
𝑏𝑖𝟏{𝑡≤𝜏} 𝑆𝑖(𝑡) 𝑑𝑡.
(5)
If 𝑋𝑖 has hazard rate ℎ𝑖 and cumulative hazard 𝐻𝑖= −log 𝑆𝑖, then
𝐶𝑖(𝜏) = E ∫{𝑡≤𝜏: 𝑖critical} ℎ𝑖(𝑡) 𝑑𝑡= E[𝐻𝑖(𝑇∧𝜏) −𝐻𝑖(𝑇(𝑖) ∧𝜏)].
(6)
Proof. Condition on the other lives. By Lemma 1, part 𝑖 causes a failure by 𝜏 if and only if 𝑎𝑖< 𝑋𝑖< 𝑏𝑖
and 𝑋𝑖≤𝜏, which gives the first formula. It is critical at 𝑡 if and only if 𝑎𝑖≤𝑡< 𝑏𝑖 and 𝑋𝑖> 𝑡, which has
conditional probability 𝑆𝑖(𝑡) on [𝑎𝑖, 𝑏𝑖). Integrating over 𝑡 gives the second. If 𝑑𝐺𝑖= ℎ𝑖𝑆𝑖𝑑𝑡, Fubini’s
theorem turns the first formula into the mean of ∫ℎ𝑖 over the critical period, which runs from 𝑇(𝑖) ∧𝜏
to 𝑇∧𝜏. ◻
Equation (6) is the general formula. It says 𝐶𝑖 is cumulative hazard times drop, with the drop read on the
clock 𝐻𝑖 in place of the hour meter. When 𝐻𝑖(𝑡) = 𝑟𝑖𝑡 the two clocks agree up to the factor 𝑟𝑖, and (6) be‐
comes rate times drop.
3

--- page 4 of 10 ---
Corollary 3. If part 𝑖 is steady and independent of the other lives, then 𝐶𝑖(𝜏) = 𝐷𝑖(𝜏) in every system and
for every 𝜏. If all parts are steady and independent, then ∑𝑖𝐷𝑖(𝜏) = P(𝑇≤𝜏), which is 1 when 𝜏= ∞.
Proof. Here 𝑑𝐺𝑖= 𝑟𝑖𝑆𝑖𝑑𝑡 in (5). Sum over 𝑖 for the second statement. ◻
Example 4 (Parts that wear out). Let 𝑋1 be uniform on (0, 1) and 𝑋2 uniform on (0, 2), independent, in
series. Then 𝐶1 = P(𝑋1 < 𝑋2) = 3/4 and 𝐶2 = 1/4. The mean life is ∫0
1 (1 −𝑡)(1 −𝑡/2) 𝑑𝑡= 5/12, pulling
either part leaves 0, and 𝑟1 = 2, 𝑟2 = 1. So 𝐷= (5/6, 5/12). These add to 5/4, and rescaled they are
(2/3, 1/3), not (3/4, 1/4). The finance split is also (2/3, 1/3). Claims 1 and 2 both fail.
Example 5 (Rescaling can spoil a correct number). Let 𝑋1 be steady with rate 1 and 𝑋2 uniform on
(0, 1), independent, in series. The mean life is ∫0
1 (1 −𝑡)𝑒−𝑡𝑑𝑡= 𝑒−1. So 𝐷1 = 𝑒−1 ≈0.368, which is 𝐶1,
as Corollary 3 promises. But 𝐷2 = 2𝑒−1, and rescaling turns the correct 0.368 into 1/3.
4. Nothing but a steady rate will do
“Every system” has two ingredients: the structure, and the lives of the other parts. The converse needs
only the simplest structure, two parts in series, and the simplest partner, a steady one whose rate can
be varied.
Theorem 6. Let 𝑋 be a life with finite mean 𝜇 and survival function 𝑆, let 𝑟= 1/𝜇, and let 𝜏∈(0, ∞]. Let
𝑌𝜃 be steady with rate 𝜃, independent of 𝑋. The following are equivalent.
(i)
𝑆(𝑡) = 𝑒−𝑟𝑡 for 0 ≤𝑡≤𝜏.
(ii)
𝐶𝑋(𝜏) = 𝐷𝑋(𝜏) in every system in which the other lives are independent of 𝑋.
(iii) 𝐶𝑋(𝜏) = 𝐷𝑋(𝜏) for 𝑋 in series with 𝑌𝜃, for every 𝜃 in some open interval.
(iv) As (iii), but with the two values 𝐶 and the two values 𝐷 each rescaled to add to 1.
When 𝜏= ∞ these are also equivalent to
(v)
𝐶𝑋= 𝐹𝑋 for 𝑋 in series with 𝑌𝜃, for every 𝜃 in some open interval.
Proof. (i) implies (ii) by (5), since 𝑑𝐺= 𝑟𝑆𝑑𝑡 on [0, 𝜏], and (ii) implies (iii) trivially. Now take the series
pair and put
𝐿(𝜃) = ∫[0, 𝜏] 𝑒−𝜃𝑡𝑑𝐺(𝑡),
𝐽(𝜃) = ∫0
𝜏𝑒−𝜃𝑡𝑆(𝑡) 𝑑𝑡.
(7)
Then 𝐶𝑋(𝜏) = 𝐿 and, since pulling either part leaves 0, E[𝑇∧𝜏] = 𝐽, 𝐷𝑋(𝜏) = 𝑟𝐽 and 𝐷𝑌(𝜏) = 𝜃𝐽. By
Corollary  3, 𝐶𝑌(𝜏) = 𝜃𝐽. So (iii) says 𝐿= 𝑟𝐽, and (iv) says 𝐿/(𝐿+ 𝜃𝐽) = 𝑟/(𝑟+ 𝜃), which is again
𝐿= 𝑟𝐽. When 𝜏= ∞, 𝐿+ 𝜃𝐽= 1 and 𝐹𝑋= 𝑟/(𝑟+ 𝜃), so (v) is the same equation.
Suppose 𝐿= 𝑟𝐽 for 𝜃 in an open interval. Both sides are Laplace transforms of finite measures on [0, 𝜏],
namely 𝑑𝐺 and 𝑟𝑆𝑑𝑡 (the second is finite because ∫𝑆𝑑𝑡= 𝜇). They are analytic for Re 𝜃> 0, so they
agree there, and by uniqueness [14] the measures agree. Hence 𝐺 has no atoms on [0, 𝜏] and 𝑆(𝑡) =
1 −𝑟∫0
𝑡𝑆(𝑢) 𝑑𝑢 for 𝑡≤𝜏. The only solution is 𝑆(𝑡) = 𝑒−𝑟𝑡. ◻
So for independent lives, Claim 1 (with or without rescaling) and Claim 2 hold in every system for expo‐
nential lives and for no others. The agreement in (ii) is one part at a time. A steady part in a system whose
other parts wear out still has 𝐶𝑖= 𝐷𝑖, as in Example 5.
5. A fixed set of parts
A manufacturer has particular parts and not a family of them. Then the right question is which joint laws
make the numbers agree in every structure. Independence is not needed for the answer. For 𝐴⊆𝑁 and
4

--- page 5 of 10 ---
𝑖∈𝐴 put
𝑐𝑖(𝐴) = P(𝑋𝑖= min
𝑗∈𝐴𝑋𝑗),
𝑚(𝐴) = E min
𝑗∈𝐴𝑋𝑗.
(8)
Lemma 7. Under (A1) and (A2), for any joint law of the lives,
𝐶𝑖=
∑
𝐴∋𝑖
𝑑(𝐴) 𝑐𝑖(𝐴),
𝐷𝑖=
∑
𝐴∋𝑖
𝑑(𝐴) 𝑟𝑖𝑚(𝐴),
𝐹𝑖=
∑
𝐴∋𝑖
𝑑(𝐴)
𝑟𝑖
𝑟(𝐴).
(9)
Proof. By (1), 𝜑(𝑈𝑡) = ∑𝐴𝑑(𝐴)𝟏{ min𝐴𝑋> 𝑡}. Integrating over 𝑡 gives 𝑇= ∑𝐴𝑑(𝐴) min𝐴𝑋. Pulling
part 𝑖 removes the terms with 𝑖∈𝐴, which gives 𝐷𝑖. The indicator of 𝑇= 𝑋𝑖 is the drop of 𝜑(𝑈𝑡) at
𝑡= 𝑋𝑖, and only the terms with min𝐴𝑋= 𝑋𝑖 change there, each by 𝑑(𝐴). Take means. ◻
Theorem 8. Fix the joint law of 𝑋1, …, 𝑋𝑛 under (A1) and (A2).
(a)
𝐶= 𝐹 in every system on 𝑁 if and only if
𝑐𝑖(𝐴) =
𝑟𝑖
𝑟(𝐴)
for all 𝑖∈𝐴⊆𝑁.
(10)
(b)
𝐶= 𝐷 in every system on 𝑁 if and only if 𝑐𝑖(𝐴) = 𝑟𝑖𝑚(𝐴) for all 𝑖∈𝐴⊆𝑁. In that case
𝑚(𝐴) = 1/𝑟(𝐴), condition (10) holds, and 𝐶= 𝐷= 𝐹 in every system.
(c)
𝐷= 𝐹 in every system on 𝑁 if and only if 𝑚(𝐴) = 1/𝑟(𝐴) for all non-empty 𝐴⊆𝑁.
Proof. “If” is Lemma 7. For “only if”, apply the equality to the series system on 𝐴, for which 𝑑(𝐴) = 1
and all other credits are 0. In (b), sum 𝑐𝑖(𝐴) = 𝑟𝑖𝑚(𝐴) over 𝑖∈𝐴. The left side adds to 1, so
𝑚(𝐴) = 1/𝑟(𝐴), and then (10) follows. ◻
So 𝐶= 𝐷 for every system carries 𝐶= 𝐹 with it. Even 𝐶= 𝐷 after rescaling does, because rescaled 𝐷 in
the series system on 𝐴 is 𝑟𝑖/𝑟(𝐴). The converse fails (Proposition 11). Independent steady parts satisfy ev‐
ery condition. They are not the only ones.
Corollary 9 (Shared environment). Let 𝑋𝑖= 𝐸𝑖/(𝜆𝑖𝑍), where the 𝐸𝑖 are independent, exponential
with mean 1, and independent of 𝑍> 0, with E[1/𝑍] < ∞. Then 𝐶= 𝐷= 𝐹 in every system over the
whole life.
Proof. Given 𝑍 the parts are steady and independent with rates 𝜆𝑖𝑍, so 𝑐𝑖(𝐴) = 𝜆𝑖/𝜆(𝐴) whatever 𝑍 is.
Also 𝑟𝑖= 𝜆𝑖/E[1/𝑍] and 𝑚(𝐴) = E[1/𝑍]/𝜆(𝐴) = 1/𝑟(𝐴). Both conditions in Theorem 8 hold. ◻
Here 𝑍 is, for example, how hard a vehicle is used. If 𝑍 varies, the parts are dependent and none has an
exponential life across the fleet, yet the three numbers agree. This needs the single-part rig to see the same
mix of 𝑍. If the rig runs at 𝑍= 1, every 𝐷𝑖 is off by the factor E[1/𝑍], and rescaling repairs it. It also
needs the whole life. With cover 𝜏 the true value is 𝐶𝑖(𝜏) = 𝜆𝑖E[𝑍𝐾𝑖(𝜏)], and 𝑍 is correlated with 𝐾𝑖(𝜏).
Example 10. One part, 𝜆= 1, 𝑍= 1 or 1/2 with equal chance, and 𝜏= log 4. Then 𝐶(𝜏) = 1
2 ⋅3
4 + 1
2 ⋅1
2 =
5
8. Also E[1/𝑍] = 3
2 and E[𝑋∧𝜏] = 1
2 ⋅3
4 + 1
2 ⋅1 = 7
8, so 𝐷(𝜏) = 2
3 ⋅7
8 = 7
12.
Which weights does the finance split need? If independent parts have hazards in fixed proportion,
𝑆𝑖(𝑡) = 𝑒−𝑤𝑖𝐻(𝑡), the change of clock 𝐻 makes them steady with rates 𝑤𝑖. Failure order does not depend
on the clock, so 𝑐𝑖(𝐴) = 𝑤𝑖/𝑤(𝐴). Then 𝐶𝑖 is the finance split with weights 𝑤𝑖. One over the mean life is
the wrong weight unless 𝑤𝑖∝𝑟𝑖. For Weibull lives with a common shape 𝛽, 𝑤𝑖∝𝑟𝑖
𝛽. For instance, let
𝑆1 = 𝑒−𝑡2, 𝑆2 = 𝑒−4𝑡2 and let either part keep the system up. The mean lives are in ratio 2: 1, so the split
on reported rates gives 𝐹1 = 1 −1
3 = 2
3, but 𝐶1 = 1 −1
5 = 4
5.
5

--- page 6 of 10 ---
Proposition 11 (Identical parts). Let the parts be independent copies of 𝑋, with no ties. Then 𝐶= 𝐹 in ev‐
ery system, whatever the law of 𝑋. But if, for every 𝑛 and every system on 𝑛 copies, 𝐶 equals 𝐷 after
rescaling, then 𝑋 is steady.
Proof. By symmetry 𝑐𝑖(𝐴) = 1/|𝐴| = 𝑟𝑖/𝑟(𝐴), so 𝐶= 𝐹. Let 𝑚𝑘 be the mean of the smallest of 𝑘 copies.
The values 𝐶 do not depend on the law of 𝑋, so they equal the values 𝐷 for a steady law, where
𝑚𝑘∝1/𝑘. For 𝑘≥2 take the system that needs parts 1, …, 𝑘−1 and either of parts 𝑘, 𝑘+ 1. By (9),
with 𝜌= 𝑚𝑘+ 1/𝑚𝑘,
𝐷1
𝐷𝑘
= 2𝑚𝑘−𝑚𝑘+ 1
𝑚𝑘−𝑚𝑘+ 1
= 1 +
1
1 −𝜌,
(11)
which is strictly increasing in 𝜌. It must equal its steady value, so 𝜌= 𝑘/(𝑘+ 1). For the system that needs
part 1 or both of parts 2 and 3, 𝐷1/𝐷2 = (𝑚1 −𝑚3)/(𝑚2 −𝑚3) must equal its steady value. With
𝑚3 = 2
3𝑚2 this gives 𝑚2 = 1
2𝑚1. So ∫0
∞𝑆(𝑡)𝑘𝑑𝑡= 𝑚𝑘= 𝜇/𝑘 for all 𝑘≥1. Let 𝜈 be the image on (0, 1] of
Lebesgue measure on {𝑆> 0} under 𝑆. The finite measure 𝑢𝜈(𝑑𝑢) has the moments of 𝜇𝑑𝑢 on (0, 1], so
𝜈(𝑑𝑢) = 𝜇𝑑𝑢/𝑢 by uniqueness in the moment problem on [0, 1]. Hence {𝑡: 𝑆(𝑡) > 𝑢} has length
𝜇log (1/𝑢), and as 𝑆 is non-increasing, 𝑆(𝑡) = 𝑒−𝑡/𝜇. ◻
6. Parts that share load
Now drop (A2). Suppose that when the set 𝐴 is up, part 𝑖∈𝐴 fails at rate 𝑟𝑖(𝐴) > 0, one failure at a time,
whatever happened before. Let 𝑀(𝐴) be the mean time to system failure from state 𝐴, let 𝐶𝑖(𝐴) be the
caused share from state 𝐴, and 𝐷𝑖(𝐴) = 𝑟𝑖(𝐴)[𝑀(𝐴) −𝑀(𝐴\𝑖)]. This is what the bench measures if the
reported rate is taken at the load of state 𝐴 and the survivors of a pulled part carry its load from hour zero.
There is no load effect if 𝑟𝑗(𝐴\𝑖) = 𝑟𝑗(𝐴) whenever 𝑖≠𝑗 are both in 𝐴.
Theorem 12. In this model:
(a)
(Hughes) ∑𝑖∈𝐴𝐷𝑖(𝐴) = 1 in every system and every up state 𝐴, with or without load effects.
(b)
For every system and state 𝐴,
𝐶𝑖(𝐴) = ∑
𝐵
𝑟𝑖(𝐵) E𝐴[hours spent in state 𝐵],
(12)
the sum running over the states 𝐵 in which part 𝑖 is critical.
(c)
𝐶𝑖(𝐴) = 𝐷𝑖(𝐴) for every system on 𝑁, every state 𝐴 and every 𝑖∈𝐴 if and only if there is no
load effect.
(d)
Let either of two parts keep the system up, with rates 𝑎, 𝑏 while both run and 𝑎′, 𝑏′ for a part left
alone. Then
𝐷1 −𝐶1 =
𝑎𝑏
𝑎+ 𝑏[(1
𝑏−1
𝑏′) −(1
𝑎−1
𝑎′)].
(13)
So 𝐶= 𝐷 for this system if and only if both parts lose the same amount of mean life when left alone.
Proof. 
(a) 
Let 
𝑅(𝐴) = 
∑𝑖∈𝐴𝑟𝑖(𝐴). 
Conditioning 
on 
the 
next 
failure, 
𝑅(𝐴)𝑀(𝐴) =
1 + ∑𝑖∈𝐴𝑟𝑖(𝐴)𝑀(𝐴\𝑖). Move the sum to the left.
(b) Each state is visited at most once, and the chance of leaving 𝐵 through the failure of part 𝑖 is 𝑟𝑖(𝐵)
times the mean time spent in 𝐵. Part 𝑖 is the cause exactly when this happens from a state in which it
is critical.
(c) With no load effect 𝑟𝑖(𝐴) is a constant 𝑟𝑖, the lives are independent and steady, and Corollary 3 applies
from any state. Conversely, fix 𝑖≠𝑗 in 𝐴 and take the system that is up exactly when part 𝑗 is up. Part 𝑖
6

--- page 7 of 10 ---
never causes a failure, so 0 = 𝐶𝑖(𝐴) = 𝐷𝑖(𝐴) and 𝑀(𝐴) = 𝑀(𝐴\𝑖). Part 𝑗 always does, so 1 = 𝐷𝑗(𝐴) =
𝑟𝑗(𝐴)𝑀(𝐴), and likewise 1 = 𝑟𝑗(𝐴\𝑖)𝑀(𝐴\𝑖). Hence 𝑟𝑗(𝐴) = 𝑟𝑗(𝐴\𝑖).
(d) Here 𝑀= 
1
𝑎+ 𝑏(1 + 𝑏
𝑎′ + 𝑎
𝑏′), pulling part 1 leaves 1/𝑏′, and 𝐶1 =
𝑏
𝑎+ 𝑏, since part 1 is the cause when
part 2 fails first. Subtract 𝐶1 from 𝐷1 = 𝑎(𝑀−1/𝑏′). ◻
The system used in (c) has an irrelevant part that still carries load. If only systems with every part relevant
are allowed, load effects can pass unseen. By (d), two identical parts sharing load always satisfy 𝐶= 𝐷.
Example 13. Let 𝑎= 𝑏= 1, 𝑎′ = 1 and 𝑏′ = 2. Each part is last to fail half the time, so 𝐶= (1
2, 1
2). The
mean life is 1
2 + 1
2 ⋅1 + 1
2 ⋅1
2 = 5
4. Pulling part 1 leaves 1
2 and pulling part 2 leaves 1. So 𝐷= (3
4, 1
4). The
values add to 1 and are wrong by 25 points.
7. Shocks that take out several parts at once
Now drop (A1). Let independent sources 𝑒 arrive at constant rates 𝜆𝑒, and let source 𝑒 kill every part in a
set 𝑆𝑒. An ordinary failure is a source with one part. The reported rate of part 𝑖 is 𝑟𝑖= ∑𝑒: 𝑖∈𝑆𝑒𝜆𝑒.
Proposition 14. The probability that source 𝑒 takes the system down is
𝐶𝑒= 𝜆𝑒(E𝑇−E𝑇(𝑆𝑒)),
(14)
where 𝑇(𝑆𝑒) is the life with all parts of 𝑆𝑒 pulled together. These values add to 1.
Proof. Treat the sources as the parts. The system is up or down according to which sources have not yet
arrived, and this is a monotone structure. Arrival times are independent, steady and free of ties, so
Corollary 3 applies. Pulling source 𝑒 pulls 𝑆𝑒. ◻
The identity survives for causes and group pulls. It fails for parts. If a shock kills two parts while either
would have been enough alone, neither was critical, so one-part pulls miss the event. What a part is
charged is then a matter of booking.
Example 15. A connector is needed together with either of two boards. Connector and boards fail on their
own at rate 1 each, and a surge at rate 1 kills both boards. The mean time with everything up is 1
4, the
mean life is 1
4 + 2
4 ⋅1
3 = 5
12, and with one board pulled it is 1
3. The reported rates are 1, 2, 2, so 𝐷=
( 5
12, 1
6, 1
6). These add to 3
4. The missing 1
4 is the chance that a surge takes both boards out of a complete
system. If that event is booked to both boards, each part is booked 5
12 and the rescaled shares are 1
3 each.
Rescaled 𝐷 is (5
9, 2
9, 2
9).
8. Sensitivity is a different number
Return to (A1) and (A2). Raising the rate of a steady part by a factor 1 + 𝜀 divides its life by 1 + 𝜀. Use
this as the definition of 𝑠𝑖 for any law: 𝑠𝑖 is minus the derivative of log E𝑇 at 𝜀= 0 when 𝑋𝑖
becomes 𝑋𝑖/(1 + 𝜀).
Theorem 16. Assume (A1) and (A2).
(a)
For any joint law of the lives,
𝑠𝑖= E[𝑇𝟏{𝑇= 𝑋𝑖}]
E𝑇
= 𝐶𝑖
E[𝑇∣𝑖is the cause]
E𝑇
(if 𝐶𝑖> 0),
∑
𝑖
𝑠𝑖= 1.
(15)
(b)
So 𝐶= 𝑠 if and only if the mean system life is the same whichever part is the cause.
7

--- page 8 of 10 ---
(c)
For independent steady parts, 𝐶= 𝑠 for every choice of rates if and only if the relevant parts are
in series.
Proof. (a) As a function of the lives, 𝑇 is built from minima and maxima. If 𝑇= 𝑋𝑖 with no ties, then for
small 𝜀 the new life is 𝑋𝑖/(1 + 𝜀), with derivative −𝑋𝑖= −𝑇. If 𝑇≠𝑋𝑖, small changes in 𝑋𝑖 do nothing.
The change in 𝑇 is never more than the change in 𝑋𝑖, so the difference quotients are bounded by 𝑋𝑖,
which has finite mean. By dominated convergence 𝜕E𝑇/𝜕𝜀= −E[𝑇𝟏{𝑇= 𝑋𝑖}]. Exactly one part is the
cause, so the 𝑠𝑖 add to 1. (b) is immediate.
(c) In a series system of steady parts, 𝑇 and the cause are independent, so 𝐶= 𝑠. Suppose the relevant
parts are not in series. Then some minimal cut set 𝑄 (a minimal set whose failure brings the system down)
has at least two parts. Pick 𝑖, 𝑗∈𝑄 with rates 𝛼≠𝛽. Let the rates of the other parts of 𝑄 tend to infinity
and the rates outside 𝑄 tend to 0. Then 𝑇→max (𝑋𝑖, 𝑋𝑗) with probability 1. Since 𝑇≤max𝑄𝑋, the
means and the cause probabilities converge as well. In the limit part 𝑖 is the cause when it fails last, and
the mean life is then 
1
𝛼+ 𝛽+ 1𝛼. For part 𝑗 it is 
1
𝛼+ 𝛽+ 1
𝛽. These differ, so 𝐶≠𝑠 in the limit and hence for
some finite rates. ◻
With load sharing, let the rate of part 𝑖 be raised by the same factor in every state. A change in the rates
out of a state acts only while the system is in it, so in the notation of Section  6 𝑠𝑖=
∑𝐵E[hours in 𝐵] 𝐷𝑖(𝐵)/𝑀(𝑁), the average of 𝐷𝑖 over the life of the system. For two identical pumps
this is 1
2, again by symmetry.
Example 17. Steady rates 1 and 2, and either part keeps the system up. The mean life is 1 + 1
2 −1
3 = 7
6.
Part 1 is the cause with probability 𝐶1 = 2
3, and then the mean life is 1
3 + 1 = 4
3. So 𝑠1 = 2
3 ⋅4
3 ÷ 7
6 = 16
21 ≈
0.76, against 𝐶1 = 14
21.
9. Limited cover, and what mean lives cannot tell
If failures count only up to 𝜏, whole-life shares are the wrong target even for independent steady parts.
The right rule, by Corollary 3, is rate times the drop in mean hours within cover.
Example 18. In Example 17 let 𝜏= log 2. Then P(𝑇≤𝜏) = 1
2 ⋅3
4 = 3
8 and 𝐶1(𝜏) = ∫0
𝜏𝑒−𝑡(1 −𝑒−2𝑡) 𝑑𝑡=
1
2 −7
24 = 5
24. Part 1 causes 5
9 of the covered failures, against 2
3 over the whole life.
Can some cleverer rule recover the caused share from mean lives alone? It cannot.
Proposition 19. No function of the mean life E𝑇, the pulled mean lives E𝑇(𝑖) and the single-part mean
lives 𝜇𝑖 gives the caused shares in every system. This is so even for two independent parts in series, with
or without a cover period.
Proof. Let part 1 always last 4 hours. In system I, part 2 lasts 2 or 10 hours with equal chance. In system II
it lasts 1 hour with chance 1
3 and 81
2 hours with chance 2
3. In both, 𝜇1 = 4, 𝜇2 = 6, E𝑇= 3 and the pulled
lives are 0. But 𝐶2 = 1
2 in I and 𝐶2 = 1
3 in II. Every failure happens by hour 4, so any cover 𝜏≥4 changes
nothing. Spreading each value evenly over a short interval around itself gives the same example with con‐
tinuous laws. ◻
A correct rule must therefore use more than mean lives. By (5), the life distributions and the layout are
enough when the parts are independent.
8

--- page 9 of 10 ---
10. The bench and the earlier draft
The bench ran ten batches of 2,000 systems on each of five setups. Table 2 asks of each setup whether it
could have shown a failure of the claims. In three of them the parts are identical and play the same role.
Then any rule that treats equal parts equally and adds to 100% gives every part the same share, whether
the rule is right or wrong. Only setup 3 tested 𝐶= 𝐷 on unequal parts in a layout that is not plain series.
The results there fit steady, independent parts, for which Corollary 3 says they must agree. The sensitivity
runs on that setup were dropped when the bench slot ran out. With the measured rates, equations (9) and
(15) predict 𝑠= 26.5% against 𝐶= 29.0% for one outlet valve, a gap of about eight standard errors of 𝐶.
Table 2. Bench results, in percent. 𝐷 is rescaled to add to 100; on setup 5 it added to 54 before that.
Setup
𝐶
𝐷 rescaled
What agreement shows
Setup 1: Three different parts in series
31.8, 47.9, 20.3
32.0, 48.1, 19.9
Steady rates; 𝐶= 𝑠 is special
to series
Setup 2: Two of three identical sensors
33.2, 33.1, 33.7
33.8, 32.9, 33.3
Nothing: symmetry
Setup 3: Cross-fed manifold, five differ‐
ent valves
17.6, 14.6, 3.7,
35.3, 28.9
17.5, 14.2, 4.0,
35.4, 28.9
A real test of 𝐶= 𝐷; 𝑠 not run
Setup 4: Two identical pumps
sharing load
49.8, 50.2
49.5, 50.5
Nothing: symmetry
Setup 5: Two identical bearings that
wear out
49.8, 50.2
49.5, 50.5
Nothing: symmetry
The earlier proof is draft 3 of J. Hughes (11 November 2026). Table 3 goes through it. Its central recursion
is correct for constant rates and gives a neat second proof of Corollary 3 at 𝜏= ∞ when all parts are
steady. I replaced it because it cannot reach parts that wear out, dependent partners or a cover period.
Equation numbers in the table are those of the draft.
Table 3. The earlier draft, line by line.
Passage
Finding
What was done
Setup
Sound. “One at a time” rules out common shocks, and “rates read in the
current state” makes each 𝑟𝑖 a function 𝑟𝑖(𝐴). The later steps forget this.
Kept, with the assumptions
named (A1), (A2)
Prop. 1 and (1),
sum rule
Correct, including load sharing. But it holds whether or not 𝐶= 𝐷, so a
sum of 100% is no evidence for 𝐶= 𝐷 (Example 13).
Kept as Theorem 12(a)
(2), (3)
Correct with 𝑟𝑖= 𝑟𝑖(𝐴), 𝑅= 𝑅(𝐴).
Kept
(4)
The break. It is (3) for state 𝐴\𝑖, so its rates must be 𝑟𝑗(𝐴\𝑖). The draft
keeps 𝑟𝑗(𝐴). These agree only if there is no load effect.
Corrected; with load effects
the conclusion is false
(5)
Follows from (4), so needs the same assumption.
As above
(6)
Needs it again: 𝐷𝑖(𝐴\𝑗) contains 𝑟𝑖(𝐴\𝑗), not 𝑟𝑖(𝐴).
As above
Induction,
Prop. 2
Valid for constant rates: same recursion, same zero start in down states.
True case is Corollary 3
Remark, “cov‐
ers load
sharing”
False (Example 13). The pumps agreed because they are identical.
Replaced by Theorem 12
Cor. 3, wear-out False (Example 4). What matters is the average hazard over critical
hours, not over the life. Rescaling applies one factor to all parts; the er‐
ror differs by part.
Replaced by Theorems 2
and 6
Prop. 4, 𝑠= 𝐶
Euler’s theorem, the signs, the irrelevant parts and the series case are
right. The last step is not. 𝐶 adds up over series blocks (Lemma 7), and
so does 𝑠𝑖E𝑇, but 𝑠𝑖 does not, because E𝑇 changes with the system.
Replaced by Theorem 16;
the block idea is kept
in Lemma 7
“Still to write”
The finance split equals 𝐶 exactly under (10). Surges need group pulls.
Theorem 8, Proposition 14
9

--- page 10 of 10 ---
Acknowledgments. Aaron Cox noticed that the numbers agree and asked why. Jason Hughes found the
sum rule and the recursion discussed above. Lorraine Banks supplied the finance split. Elizabeth Rios ran
the bench and recorded how the pull tests were set up. Priya Dominguez brought the problem to me.
References
[1]
 R. E. Barlow and F. Proschan, Importance of system components and fault tree events, Stochastic Process.
Appl. 3 (1975), 153–173.
[2]
 Z. W. Birnbaum, On the importance of different components in a multicomponent system, in Multivariate
Analysis II (P. R. Krishnaiah, ed.), Academic Press, New York, 1969, 581–592.
[3]
 J. E. Freund, A bivariate extension of the exponential distribution, J. Amer. Statist. Assoc. 56 (1961), 971–977.
[4]
 J. C. Harsanyi, A simplified bargaining model for the 𝑛-person cooperative game, Internat. Econom. Rev. 4
(1963), 194–220.
[5]
 Y. C. Ho and X. R. Cao, Perturbation Analysis of Discrete Event Dynamic Systems, Kluwer, Boston, 1991.
[6]
 S. Iyer, The Barlow–Proschan importance and its generalizations with dependent components, Stochastic
Process. Appl. 42 (1992), 353–359.
[7]
 E. Kalai and D. Samet, On weighted Shapley values, Internat. J. Game Theory 16 (1987), 205–222.
[8]
 S. C. Kochar and F. Proschan, Independence of time and cause of failure in the multiple dependent competing
risks model, Statist. Sinica 1 (1991), 295–299.
[9]
 R. D. Luce, Individual Choice Behavior, Wiley, New York, 1959.
[10] J.-L. Marichal and P. Mathonet, On the extensions of Barlow–Proschan importance index and system signature
to dependent lifetimes, J. Multivariate Anal. 115 (2013), 48–56.
[11] A. W. Marshall and I. Olkin, A multivariate exponential distribution, J. Amer. Statist. Assoc. 62 (1967), 30–44.
[12] B. Natvig, A suggestion of a new measure of importance of system components, Stochastic Process. Appl. 9
(1979), 319–330.
[13] L. S. Shapley, A value for 𝑛-person games, in Contributions to the Theory of Games II (H. W. Kuhn and A. W.
Tucker, eds.), Princeton Univ. Press, Princeton, 1953, 307–317.
[14] D. V. Widder, The Laplace Transform, Princeton Univ. Press, Princeton, 1941.
10
```

## paper/critical\_hours.tex

[Open the file](output/paper/critical_hours.tex) · LaTeX, 37 KB

```
\documentclass[11pt]{article}
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage{mathptmx}
\usepackage{amsmath,amssymb,amsthm}
\usepackage{graphicx,array}
\usepackage[letterpaper,margin=1in]{geometry}

\newtheorem{theorem}{Theorem}
\newtheorem{lemma}[theorem]{Lemma}
\newtheorem{corollary}[theorem]{Corollary}
\newtheorem{proposition}[theorem]{Proposition}
\theoremstyle{definition}
\newtheorem{example}[theorem]{Example}

\newcommand{\Ex}{\mathrm{E}}
\newcommand{\Pb}{\mathrm{P}}
\newcommand{\one}{\mathbf{1}}

\title{Critical Hours: When Rate Times Drop Equals Caused Share}
\author{Piotr Jimenez\\ Mathematical Sciences, Kearsley Research Institute, Flint, Michigan}
\date{December 2026}

\begin{document}
\maketitle

\begin{abstract}
A system fails when one of its parts fails at a moment when it is needed. Four percentages are in use for the part's share of the blame: the fraction of failures it causes, its failure rate times the drop in mean system life when it is pulled, a split used in finance, and the sensitivity of mean life to its rate. On a test bench they agreed. I show that one fact lies underneath: the drop in mean life is exactly the mean time during which the part is critical. Rate times drop therefore equals caused share in every system if the part has an exponential life independent of the others. Among independent lives no other distribution will do, before or after rescaling. For a fixed set of parts, dependent or not, I give conditions that are necessary and sufficient for the first three numbers to agree in every system. Load sharing, common shocks and a limited warranty period each need a different formula, which is given. The fourth number is the caused share weighted by system life, and agrees with the first for all rates only in series systems. Every separation is shown by an example that can be checked by hand.
\end{abstract}

\section{The question and the answer}\label{sec:intro}

Engineers at a controls manufacturer found that four ways of putting a percentage on each part of a system gave the same answer on five bench setups. They asked whether one principle explains it. Write $T$ for the life of the system and $r_i$ for the reported failure rate of part $i$, which is one over its mean life when tested alone. The four numbers are
\begin{itemize}
\item the \emph{caused share} $C_i$, the probability that the failure of part $i$ is the event that takes the system down;
\item \emph{rate times drop} $D_i$, which is $r_i$ times the fall in mean system life when part $i$ is dead from the start;
\item the \emph{finance split} $F_i$, defined in Section~\ref{sec:setting}, which shares credit across groups of parts in proportion to the $r_i$;
\item the \emph{sensitivity} $s_i$, the percentage fall in mean system life for a one percent rise in the failure rate of part $i$.
\end{itemize}

There is one principle, and it is about time. Call part $i$ \emph{critical} while it is up, the system is up, and the system would go down if part $i$ failed now. The caused share is the failure rate of the part added up over its critical hours. The drop on the bench is the mean number of critical hours. So $C_i=D_i$ exactly when the rate that acts during critical hours averages out to the reported rate. Three claims had been made on the strength of the bench results (an earlier version is manuscript GLJ-2281). Table~\ref{tab:claims} settles them.

\begin{table}[htbp]
\small
\caption{The three claims. ``Steady'' means an exponential life.}\label{tab:claims}
\begin{tabular}{>{\raggedright\arraybackslash}p{0.17\textwidth}>{\raggedright\arraybackslash}p{0.10\textwidth}>{\raggedright\arraybackslash}p{0.35\textwidth}>{\raggedright\arraybackslash}p{0.26\textwidth}}
\hline
Claim & Verdict & Exactly when it holds & Otherwise \\
\hline
Claim 1: $C=D$ for every system, with load sharing, and after rescaling for parts that wear out & False as stated & For independent lives, exactly when the part is steady (Theorem~\ref{thm:only}). With load sharing, true for every system only if there is no load effect (Theorem~\ref{thm:load}). & $C_i$ is the hazard added up over critical hours: \eqref{eq:hazard}, \eqref{eq:loadC}, \eqref{eq:shock} \\
Claim 2: $C=F$ for every system & False as stated & For given parts: exactly when failure orders follow the reported rates, condition \eqref{eq:luce}. This holds for independent steady parts. & $C_i$ is the same split with $\Pb(X_i=\min_A X)$ in place of $r_i/r(A)$ \\
Claim 3: $C=s$ for every system with steady rates & False & When the mean life is the same whichever part is the cause. For all rates, only in series systems (Theorem~\ref{thm:sens}). & $s_i$ is the life-weighted caused share \eqref{eq:sens} \\
\hline
\end{tabular}
\end{table}

\textbf{What is known.} $C_i$ is the importance measure of Barlow and Proschan \cite{bp75}, who gave the integral form of \eqref{eq:CK} for independent parts. It integrates the importance of Birnbaum \cite{bir69} against the life distribution. Dependent versions are in Iyer \cite{iyer92} and Marichal and Mathonet \cite{mm13}. Measures built on the loss of system life go back to Natvig \cite{nat79}. The finance split is the weighted Shapley value of Kalai and Samet \cite{ks87}, with the reported rates as weights. With equal weights it is the value of Shapley \cite{sh53}, and the ``credits'' are Harsanyi's dividends \cite{har63}. Condition \eqref{eq:luce} is Luce's choice axiom \cite{luce59} read as a law for failure orders. Load sharing between two exponential parts is Freund's model \cite{fr61}, and common shocks are those of Marshall and Olkin \cite{mo67}. Differentiating a simulated life along its path, as in the proof of Theorem~\ref{thm:sens}, is standard in perturbation analysis \cite{hc91}. Independence of the time and the cause of failure, which is sufficient for $C=s$, was studied by Kochar and Proschan \cite{kp91}. Corollary~\ref{cor:steady} is a short step from the formula in \cite{bp75}, and I claim no priority for it.

\textbf{What I believe is new.} The converse, that only the exponential law will do and that rescaling does not help (Theorem~\ref{thm:only}); the exact conditions for a fixed set of parts with any dependence (Theorem~\ref{thm:fixed}) and for identical parts (Proposition~\ref{prop:iid}); the exact conditions under load sharing (Theorem~\ref{thm:load}); the characterization of series systems by $C=s$ (Theorem~\ref{thm:sens}(c)); and the impossibility result for rules based on mean lives (Proposition~\ref{prop:impossible}).

\section{Setting}\label{sec:setting}

\textbf{Structures.} The parts are $N=\{1,\dots,n\}$. A \emph{system} is a function $\varphi$ from subsets of $N$ to $\{0,1\}$, with $\varphi(U)=1$ if the system is up when exactly the parts in $U$ are up. It is monotone ($U\subseteq V$ implies $\varphi(U)\le\varphi(V)$), with $\varphi(\varnothing)=0$ and $\varphi(N)=1$. A part is \emph{relevant} if it matters for some $U$. Systems may have irrelevant parts, so ``every system on $N$'' means every system built from some or all of the parts. The \emph{series system on} $A$ is up when all of $A$ is up. The \emph{credits} $d(A)$ are defined by
\begin{equation}\label{eq:mobius}
\varphi(U)=\sum_{A\subseteq U} d(A),\qquad d(A)=\sum_{B\subseteq A}(-1)^{|A\setminus B|}\varphi(B).
\end{equation}

\textbf{Lives.} Part $i$ has life $X_i>0$ with finite mean $\mu_i$, and $r_i=1/\mu_i$ is its reported rate. Write $r(A)=\sum_{j\in A}r_j$. Except where a section says otherwise, two assumptions are in force:
\begin{itemize}
\item[(A1)] no two parts fail at the same instant, that is $\Pb(X_i=X_j)=0$ for $i\ne j$;
\item[(A2)] pulling a part does not change the lives of the others.
\end{itemize}
Independence is \emph{not} assumed unless stated. Failed parts stay failed. Let $U_t=\{i:X_i>t\}$, and let $T$ be the time at which $\varphi(U_t)$ drops to 0. Let $T_{(i)}\le T$ be the same time with part $i$ dead at time 0.

\textbf{The numbers.} Let $\tau\in(0,\infty]$ be a cover period, with $\tau=\infty$ for whole life, and write $x\wedge y$ for the smaller of $x$ and $y$. Define
\begin{equation}\label{eq:CD}
C_i(\tau)=\Pb(T=X_i\le\tau),\qquad D_i(\tau)=r_i\,\Ex\bigl[T\wedge\tau-T_{(i)}\wedge\tau\bigr],
\end{equation}
with $C_i=C_i(\infty)$ and $D_i=D_i(\infty)$. By (A1) exactly one part causes each failure, so $\sum_iC_i(\tau)=\Pb(T\le\tau)$. The share of covered failures is $C_i(\tau)/\Pb(T\le\tau)$. The finance split is
\begin{equation}\label{eq:F}
F_i=\sum_{A\ni i} d(A)\,\frac{r_i}{r(A)} .
\end{equation}
The sensitivity $s_i$ is $-\partial\log\Ex T/\partial\log(\text{rate of part }i)$.

\section{The principle: critical hours}\label{sec:principle}

Part $i$ is \emph{critical} at time $t$ if $i\in U_t$, $\varphi(U_t)=1$ and $\varphi(U_t\setminus i)=0$. Let $K_i(\tau)$ be the total time before $\tau$ during which it is critical. Fix the lives of the other parts. Let $a_i=T_{(i)}$ be the life the system would have with part $i$ pulled, and let $b_i\in(0,\infty]$ be the life it would have if part $i$ never failed. Both depend only on the other lives, and $a_i\le b_i$. Figure~\ref{fig:critical} shows one run.

\begin{figure}[htbp]
\centering
\includegraphics[width=0.95\textwidth]{fig1.pdf}
\caption{A system that needs part 1 and either of parts 2 and 3. Left: one run. Part 2 becomes critical when part 3 fails and stays so until the system goes down. Pulling part 2 costs exactly those hours. Right: over the same critical hours, the caused share adds up the true hazard and rate times drop adds up the flat reported rate.}\label{fig:critical}
\end{figure}

\begin{lemma}\label{lem:window}
Part $i$ is critical exactly when $a_i\le t<\min(X_i,b_i)$. It causes the failure exactly when $a_i<X_i<b_i$. With no assumption of independence, $K_i(\tau)=T\wedge\tau-T_{(i)}\wedge\tau$, so
\begin{equation}\label{eq:DK}
D_i(\tau)=r_i\,\Ex K_i(\tau).
\end{equation}
\end{lemma}
\begin{proof}
Suppose part $i$ is up at $t$. The system is up if and only if $t<b_i$, and it would be up without part $i$ if and only if $t<a_i$. This gives the first statement. If $X_i\le a_i$ then $T=a_i$. If $a_i<X_i<b_i$ then the system goes down at $X_i$. If $X_i\ge b_i$ then $T=b_i$. A life equal to $a_i$ or $b_i$ is a tie, and has probability 0 by (A1). In all three cases $T\wedge\tau-a_i\wedge\tau$ is the length of $[a_i,\min(X_i,b_i))$ before $\tau$.
\end{proof}

\begin{theorem}\label{thm:principle}
Let $X_i$ be independent of the other lives, with distribution function $G_i$ and survival function $S_i=1-G_i$. The other lives may depend on one another in any way. For every system and every $\tau\in(0,\infty]$,
\begin{equation}\label{eq:CK}
C_i(\tau)=\Ex\int_{a_i}^{b_i}\one\{t\le\tau\}\,dG_i(t),\qquad
\Ex K_i(\tau)=\Ex\int_{a_i}^{b_i}\one\{t\le\tau\}\,S_i(t)\,dt .
\end{equation}
If $X_i$ has hazard rate $h_i$ and cumulative hazard $H_i=-\log S_i$, then
\begin{equation}\label{eq:hazard}
C_i(\tau)=\Ex\int_{\{t\le\tau:\ i\ \mathrm{critical}\}} h_i(t)\,dt=\Ex\bigl[H_i(T\wedge\tau)-H_i(T_{(i)}\wedge\tau)\bigr].
\end{equation}
\end{theorem}
\begin{proof}
Condition on the other lives. By Lemma~\ref{lem:window}, part $i$ causes a failure by $\tau$ if and only if $a_i<X_i<b_i$ and $X_i\le\tau$, which gives the first formula. It is critical at $t$ if and only if $a_i\le t<b_i$ and $X_i>t$, which has conditional probability $S_i(t)$ on $[a_i,b_i)$. Integrating over $t$ gives the second. If $dG_i=h_iS_i\,dt$, Fubini's theorem turns the first formula into the mean of $\int h_i$ over the critical period, which runs from $T_{(i)}\wedge\tau$ to $T\wedge\tau$.
\end{proof}

Equation \eqref{eq:hazard} is the general formula. It says $C_i$ is cumulative hazard times drop, with the drop read on the clock $H_i$ in place of the hour meter. When $H_i(t)=r_it$ the two clocks agree up to the factor $r_i$, and \eqref{eq:hazard} becomes rate times drop.

\begin{corollary}\label{cor:steady}
If part $i$ is steady and independent of the other lives, then $C_i(\tau)=D_i(\tau)$ in every system and for every $\tau$. If all parts are steady and independent, then $\sum_iD_i(\tau)=\Pb(T\le\tau)$, which is $1$ when $\tau=\infty$.
\end{corollary}
\begin{proof}
Here $dG_i=r_iS_i\,dt$ in \eqref{eq:CK}. Sum over $i$ for the second statement.
\end{proof}

\begin{example}[Parts that wear out]\label{ex:unif}
Let $X_1$ be uniform on $(0,1)$ and $X_2$ uniform on $(0,2)$, independent, in series. Then $C_1=\Pb(X_1<X_2)=3/4$ and $C_2=1/4$. The mean life is $\int_0^1(1-t)(1-t/2)\,dt=5/12$, pulling either part leaves 0, and $r_1=2$, $r_2=1$. So $D=(5/6,\,5/12)$. These add to $5/4$, and rescaled they are $(2/3,\,1/3)$, not $(3/4,\,1/4)$. The finance split is also $(2/3,\,1/3)$. Claims 1 and 2 both fail.
\end{example}

\begin{example}[Rescaling can spoil a correct number]\label{ex:rescale}
Let $X_1$ be steady with rate 1 and $X_2$ uniform on $(0,1)$, independent, in series. The mean life is $\int_0^1(1-t)e^{-t}dt=e^{-1}$. So $D_1=e^{-1}\approx0.368$, which is $C_1$, as Corollary~\ref{cor:steady} promises. But $D_2=2e^{-1}$, and rescaling turns the correct $0.368$ into $1/3$.
\end{example}

\section{Nothing but a steady rate will do}\label{sec:only}

``Every system'' has two ingredients: the structure, and the lives of the other parts. The converse needs only the simplest structure, two parts in series, and the simplest partner, a steady one whose rate can be varied.

\begin{theorem}\label{thm:only}
Let $X$ be a life with finite mean $\mu$ and survival function $S$, let $r=1/\mu$, and let $\tau\in(0,\infty]$. Let $Y_\theta$ be steady with rate $\theta$, independent of $X$. The following are equivalent.
\begin{itemize}
\item[(i)] $S(t)=e^{-rt}$ for $0\le t\le\tau$.
\item[(ii)] $C_X(\tau)=D_X(\tau)$ in every system in which the other lives are independent of $X$.
\item[(iii)] $C_X(\tau)=D_X(\tau)$ for $X$ in series with $Y_\theta$, for every $\theta$ in some open interval.
\item[(iv)] As (iii), but with the two values $C$ and the two values $D$ each rescaled to add to $1$.
\end{itemize}
When $\tau=\infty$ these are also equivalent to
\begin{itemize}
\item[(v)] $C_X=F_X$ for $X$ in series with $Y_\theta$, for every $\theta$ in some open interval.
\end{itemize}
\end{theorem}
\begin{proof}
(i) implies (ii) by \eqref{eq:CK}, since $dG=rS\,dt$ on $[0,\tau]$, and (ii) implies (iii) trivially. Now take the series pair and put
\begin{equation}\label{eq:LG}
L(\theta)=\int_{[0,\tau]}e^{-\theta t}\,dG(t),\qquad J(\theta)=\int_0^\tau e^{-\theta t}S(t)\,dt .
\end{equation}
Then $C_X(\tau)=L$ and, since pulling either part leaves 0, $\Ex[T\wedge\tau]=J$, $D_X(\tau)=rJ$ and $D_Y(\tau)=\theta J$. By Corollary~\ref{cor:steady}, $C_Y(\tau)=\theta J$. So (iii) says $L=rJ$, and (iv) says $L/(L+\theta J)=r/(r+\theta)$, which is again $L=rJ$. When $\tau=\infty$, $L+\theta J=1$ and $F_X=r/(r+\theta)$, so (v) is the same equation.

Suppose $L=rJ$ for $\theta$ in an open interval. Both sides are Laplace transforms of finite measures on $[0,\tau]$, namely $dG$ and $rS\,dt$ (the second is finite because $\int S\,dt=\mu$). They are analytic for $\mathrm{Re}\,\theta>0$, so they agree there, and by uniqueness \cite{wid41} the measures agree. Hence $G$ has no atoms on $[0,\tau]$ and $S(t)=1-r\int_0^tS(u)\,du$ for $t\le\tau$. The only solution is $S(t)=e^{-rt}$.
\end{proof}

So for independent lives, Claim 1 (with or without rescaling) and Claim 2 hold in every system for exponential lives and for no others. The agreement in (ii) is one part at a time. A steady part in a system whose other parts wear out still has $C_i=D_i$, as in Example~\ref{ex:rescale}.

\section{A fixed set of parts}\label{sec:fixed}

A manufacturer has particular parts and not a family of them. Then the right question is which joint laws make the numbers agree in every structure. Independence is not needed for the answer. For $A\subseteq N$ and $i\in A$ put
\begin{equation}\label{eq:cm}
c_i(A)=\Pb\bigl(X_i=\min_{j\in A}X_j\bigr),\qquad m(A)=\Ex\min_{j\in A}X_j .
\end{equation}

\begin{lemma}\label{lem:linear}
Under (A1) and (A2), for any joint law of the lives,
\begin{equation}\label{eq:linear}
C_i=\sum_{A\ni i}d(A)\,c_i(A),\qquad D_i=\sum_{A\ni i}d(A)\,r_i\,m(A),\qquad F_i=\sum_{A\ni i}d(A)\,\frac{r_i}{r(A)} .
\end{equation}
\end{lemma}
\begin{proof}
By \eqref{eq:mobius}, $\varphi(U_t)=\sum_Ad(A)\one\{\min_AX>t\}$. Integrating over $t$ gives $T=\sum_Ad(A)\min_AX$. Pulling part $i$ removes the terms with $i\in A$, which gives $D_i$. The indicator of $T=X_i$ is the drop of $\varphi(U_t)$ at $t=X_i$, and only the terms with $\min_AX=X_i$ change there, each by $d(A)$. Take means.
\end{proof}

\begin{theorem}\label{thm:fixed}
Fix the joint law of $X_1,\dots,X_n$ under (A1) and (A2).
\begin{itemize}
\item[(a)] $C=F$ in every system on $N$ if and only if
\begin{equation}\label{eq:luce}
c_i(A)=\frac{r_i}{r(A)}\qquad\text{for all } i\in A\subseteq N.
\end{equation}
\item[(b)] $C=D$ in every system on $N$ if and only if $c_i(A)=r_i\,m(A)$ for all $i\in A\subseteq N$. In that case $m(A)=1/r(A)$, condition \eqref{eq:luce} holds, and $C=D=F$ in every system.
\item[(c)] $D=F$ in every system on $N$ if and only if $m(A)=1/r(A)$ for all non-empty $A\subseteq N$.
\end{itemize}
\end{theorem}
\begin{proof}
``If'' is Lemma~\ref{lem:linear}. For ``only if'', apply the equality to the series system on $A$, for which $d(A)=1$ and all other credits are 0. In (b), sum $c_i(A)=r_im(A)$ over $i\in A$. The left side adds to 1, so $m(A)=1/r(A)$, and then \eqref{eq:luce} follows.
\end{proof}

So $C=D$ for every system carries $C=F$ with it. Even $C=D$ after rescaling does, because rescaled $D$ in the series system on $A$ is $r_i/r(A)$. The converse fails (Proposition~\ref{prop:iid}). Independent steady parts satisfy every condition. They are not the only ones.

\begin{corollary}[Shared environment]\label{cor:env}
Let $X_i=E_i/(\lambda_iZ)$, where the $E_i$ are independent, exponential with mean $1$, and independent of $Z>0$, with $\Ex[1/Z]<\infty$. Then $C=D=F$ in every system over the whole life.
\end{corollary}
\begin{proof}
Given $Z$ the parts are steady and independent with rates $\lambda_iZ$, so $c_i(A)=\lambda_i/\lambda(A)$ whatever $Z$ is. Also $r_i=\lambda_i/\Ex[1/Z]$ and $m(A)=\Ex[1/Z]/\lambda(A)=1/r(A)$. Both conditions in Theorem~\ref{thm:fixed} hold.
\end{proof}

Here $Z$ is, for example, how hard a vehicle is used. If $Z$ varies, the parts are dependent and none has an exponential life across the fleet, yet the three numbers agree. This needs the single-part rig to see the same mix of $Z$. If the rig runs at $Z=1$, every $D_i$ is off by the factor $\Ex[1/Z]$, and rescaling repairs it. It also needs the whole life. With cover $\tau$ the true value is $C_i(\tau)=\lambda_i\Ex[Z\,K_i(\tau)]$, and $Z$ is correlated with $K_i(\tau)$.

\begin{example}\label{ex:env}
One part, $\lambda=1$, $Z=1$ or $1/2$ with equal chance, and $\tau=\log 4$. Then $C(\tau)=\frac12\cdot\frac34+\frac12\cdot\frac12=\frac58$. Also $\Ex[1/Z]=\frac32$ and $\Ex[X\wedge\tau]=\frac12\cdot\frac34+\frac12\cdot1=\frac78$, so $D(\tau)=\frac23\cdot\frac78=\frac7{12}$.
\end{example}

\textbf{Which weights does the finance split need?} If independent parts have hazards in fixed proportion, $S_i(t)=e^{-w_iH(t)}$, the change of clock $H$ makes them steady with rates $w_i$. Failure order does not depend on the clock, so $c_i(A)=w_i/w(A)$. Then $C_i$ is the finance split with weights $w_i$. One over the mean life is the wrong weight unless $w_i\propto r_i$. For Weibull lives with a common shape $\beta$, $w_i\propto r_i^{\beta}$. For instance, let $S_1=e^{-t^2}$, $S_2=e^{-4t^2}$ and let either part keep the system up. The mean lives are in ratio $2:1$, so the split on reported rates gives $F_1=1-\frac13=\frac23$, but $C_1=1-\frac15=\frac45$.

\begin{proposition}[Identical parts]\label{prop:iid}
Let the parts be independent copies of $X$, with no ties. Then $C=F$ in every system, whatever the law of $X$. But if, for every $n$ and every system on $n$ copies, $C$ equals $D$ after rescaling, then $X$ is steady.
\end{proposition}
\begin{proof}
By symmetry $c_i(A)=1/|A|=r_i/r(A)$, so $C=F$. Let $m_k$ be the mean of the smallest of $k$ copies. The values $C$ do not depend on the law of $X$, so they equal the values $D$ for a steady law, where $m_k\propto1/k$. For $k\ge2$ take the system that needs parts $1,\dots,k-1$ and either of parts $k$, $k+1$. By \eqref{eq:linear}, with $\rho=m_{k+1}/m_k$,
\begin{equation}\label{eq:ratio}
\frac{D_1}{D_k}=\frac{2m_k-m_{k+1}}{m_k-m_{k+1}}=1+\frac{1}{1-\rho},
\end{equation}
which is strictly increasing in $\rho$. It must equal its steady value, so $\rho=k/(k+1)$. For the system that needs part 1 or both of parts 2 and 3, $D_1/D_2=(m_1-m_3)/(m_2-m_3)$ must equal its steady value. With $m_3=\frac23m_2$ this gives $m_2=\frac12m_1$. So $\int_0^\infty S(t)^k\,dt=m_k=\mu/k$ for all $k\ge1$. Let $\nu$ be the image on $(0,1]$ of Lebesgue measure on $\{S>0\}$ under $S$. The finite measure $u\,\nu(du)$ has the moments of $\mu\,du$ on $(0,1]$, so $\nu(du)=\mu\,du/u$ by uniqueness in the moment problem on $[0,1]$. Hence $\{t:S(t)>u\}$ has length $\mu\log(1/u)$, and as $S$ is non-increasing, $S(t)=e^{-t/\mu}$.
\end{proof}

\section{Parts that share load}\label{sec:load}

Now drop (A2). Suppose that when the set $A$ is up, part $i\in A$ fails at rate $r_i(A)>0$, one failure at a time, whatever happened before. Let $M(A)$ be the mean time to system failure from state $A$, let $C_i(A)$ be the caused share from state $A$, and $D_i(A)=r_i(A)[M(A)-M(A\setminus i)]$. This is what the bench measures if the reported rate is taken at the load of state $A$ and the survivors of a pulled part carry its load from hour zero. There is \emph{no load effect} if $r_j(A\setminus i)=r_j(A)$ whenever $i\ne j$ are both in $A$.

\begin{theorem}\label{thm:load}
In this model:
\begin{itemize}
\item[(a)] (Hughes) $\sum_{i\in A}D_i(A)=1$ in every system and every up state $A$, with or without load effects.
\item[(b)] For every system and state $A$,
\begin{equation}\label{eq:loadC}
C_i(A)=\sum_{B}r_i(B)\,\Ex_A[\text{hours spent in state }B],
\end{equation}
the sum running over the states $B$ in which part $i$ is critical.
\item[(c)] $C_i(A)=D_i(A)$ for every system on $N$, every state $A$ and every $i\in A$ if and only if there is no load effect.
\item[(d)] Let either of two parts keep the system up, with rates $a,b$ while both run and $a',b'$ for a part left alone. Then
\begin{equation}\label{eq:pair}
D_1-C_1=\frac{ab}{a+b}\left[\left(\frac1b-\frac1{b'}\right)-\left(\frac1a-\frac1{a'}\right)\right].
\end{equation}
So $C=D$ for this system if and only if both parts lose the same amount of mean life when left alone.
\end{itemize}
\end{theorem}
\begin{proof}
(a) Let $R(A)=\sum_{i\in A}r_i(A)$. Conditioning on the next failure, $R(A)M(A)=1+\sum_{i\in A}r_i(A)M(A\setminus i)$. Move the sum to the left.

(b) Each state is visited at most once, and the chance of leaving $B$ through the failure of part $i$ is $r_i(B)$ times the mean time spent in $B$. Part $i$ is the cause exactly when this happens from a state in which it is critical.

(c) With no load effect $r_i(A)$ is a constant $r_i$, the lives are independent and steady, and Corollary~\ref{cor:steady} applies from any state. Conversely, fix $i\ne j$ in $A$ and take the system that is up exactly when part $j$ is up. Part $i$ never causes a failure, so $0=C_i(A)=D_i(A)$ and $M(A)=M(A\setminus i)$. Part $j$ always does, so $1=D_j(A)=r_j(A)M(A)$, and likewise $1=r_j(A\setminus i)M(A\setminus i)$. Hence $r_j(A)=r_j(A\setminus i)$.

(d) Here $M=\frac{1}{a+b}\bigl(1+\frac{b}{a'}+\frac{a}{b'}\bigr)$, pulling part 1 leaves $1/b'$, and $C_1=\frac{b}{a+b}$, since part 1 is the cause when part 2 fails first. Subtract $C_1$ from $D_1=a(M-1/b')$.
\end{proof}

The system used in (c) has an irrelevant part that still carries load. If only systems with every part relevant are allowed, load effects can pass unseen. By (d), two \emph{identical} parts sharing load always satisfy $C=D$.

\begin{example}\label{ex:load}
Let $a=b=1$, $a'=1$ and $b'=2$. Each part is last to fail half the time, so $C=(\frac12,\frac12)$. The mean life is $\frac12+\frac12\cdot1+\frac12\cdot\frac12=\frac54$. Pulling part 1 leaves $\frac12$ and pulling part 2 leaves $1$. So $D=(\frac34,\frac14)$. The values add to 1 and are wrong by 25 points.
\end{example}

\section{Shocks that take out several parts at once}\label{sec:shock}

Now drop (A1). Let independent sources $e$ arrive at constant rates $\lambda_e$, and let source $e$ kill every part in a set $S_e$. An ordinary failure is a source with one part. The reported rate of part $i$ is $r_i=\sum_{e:\,i\in S_e}\lambda_e$.

\begin{proposition}\label{prop:shock}
The probability that source $e$ takes the system down is
\begin{equation}\label{eq:shock}
C_e=\lambda_e\bigl(\Ex T-\Ex T_{(S_e)}\bigr),
\end{equation}
where $T_{(S_e)}$ is the life with all parts of $S_e$ pulled together. These values add to $1$.
\end{proposition}
\begin{proof}
Treat the sources as the parts. The system is up or down according to which sources have not yet arrived, and this is a monotone structure. Arrival times are independent, steady and free of ties, so Corollary~\ref{cor:steady} applies. Pulling source $e$ pulls $S_e$.
\end{proof}

The identity survives for \emph{causes} and group pulls. It fails for parts. If a shock kills two parts while either would have been enough alone, neither was critical, so one-part pulls miss the event. What a part is charged is then a matter of booking.

\begin{example}\label{ex:shock}
A connector is needed together with either of two boards. Connector and boards fail on their own at rate 1 each, and a surge at rate 1 kills both boards. The mean time with everything up is $\frac14$, the mean life is $\frac14+\frac24\cdot\frac13=\frac5{12}$, and with one board pulled it is $\frac13$. The reported rates are $1,2,2$, so $D=(\frac5{12},\frac16,\frac16)$. These add to $\frac34$. The missing $\frac14$ is the chance that a surge takes both boards out of a complete system. If that event is booked to both boards, each part is booked $\frac5{12}$ and the rescaled shares are $\frac13$ each. Rescaled $D$ is $(\frac59,\frac29,\frac29)$.
\end{example}

\section{Sensitivity is a different number}\label{sec:sens}

Return to (A1) and (A2). Raising the rate of a steady part by a factor $1+\varepsilon$ divides its life by $1+\varepsilon$. Use this as the definition of $s_i$ for any law: $s_i$ is minus the derivative of $\log\Ex T$ at $\varepsilon=0$ when $X_i$ becomes $X_i/(1+\varepsilon)$.

\begin{theorem}\label{thm:sens}
Assume (A1) and (A2).
\begin{itemize}
\item[(a)] For any joint law of the lives,
\begin{equation}\label{eq:sens}
s_i=\frac{\Ex\bigl[T\,\one\{T=X_i\}\bigr]}{\Ex T}=C_i\,\frac{\Ex[T\mid i\text{ is the cause}]}{\Ex T}\quad(\text{if }C_i>0),\qquad \sum_is_i=1 .
\end{equation}
\item[(b)] So $C=s$ if and only if the mean system life is the same whichever part is the cause.
\item[(c)] For independent steady parts, $C=s$ for every choice of rates if and only if the relevant parts are in series.
\end{itemize}
\end{theorem}
\begin{proof}
(a) As a function of the lives, $T$ is built from minima and maxima. If $T=X_i$ with no ties, then for small $\varepsilon$ the new life is $X_i/(1+\varepsilon)$, with derivative $-X_i=-T$. If $T\ne X_i$, small changes in $X_i$ do nothing. The change in $T$ is never more than the change in $X_i$, so the difference quotients are bounded by $X_i$, which has finite mean. By dominated convergence $\partial\Ex T/\partial\varepsilon=-\Ex[T\one\{T=X_i\}]$. Exactly one part is the cause, so the $s_i$ add to 1. (b) is immediate.

(c) In a series system of steady parts, $T$ and the cause are independent, so $C=s$. Suppose the relevant parts are not in series. Then some minimal cut set $Q$ (a minimal set whose failure brings the system down) has at least two parts. Pick $i,j\in Q$ with rates $\alpha\ne\beta$. Let the rates of the other parts of $Q$ tend to infinity and the rates outside $Q$ tend to 0. Then $T\to\max(X_i,X_j)$ with probability 1. Since $T\le\max_QX$, the means and the cause probabilities converge as well. In the limit part $i$ is the cause when it fails last, and the mean life is then $\frac1{\alpha+\beta}+\frac1\alpha$. For part $j$ it is $\frac1{\alpha+\beta}+\frac1\beta$. These differ, so $C\ne s$ in the limit and hence for some finite rates.
\end{proof}

With load sharing, let the rate of part $i$ be raised by the same factor in every state. A change in the rates out of a state acts only while the system is in it, so in the notation of Section~\ref{sec:load} $s_i=\sum_B\Ex[\text{hours in }B]\,D_i(B)/M(N)$, the average of $D_i$ over the life of the system. For two identical pumps this is $\frac12$, again by symmetry.

\begin{example}\label{ex:sens}
Steady rates 1 and 2, and either part keeps the system up. The mean life is $1+\frac12-\frac13=\frac76$. Part 1 is the cause with probability $C_1=\frac23$, and then the mean life is $\frac13+1=\frac43$. So $s_1=\frac23\cdot\frac43\div\frac76=\frac{16}{21}\approx0.76$, against $C_1=\frac{14}{21}$.
\end{example}

\section{Limited cover, and what mean lives cannot tell}\label{sec:cover}

If failures count only up to $\tau$, whole-life shares are the wrong target even for independent steady parts. The right rule, by Corollary~\ref{cor:steady}, is rate times the drop in mean hours \emph{within cover}.

\begin{example}\label{ex:cover}
In Example~\ref{ex:sens} let $\tau=\log2$. Then $\Pb(T\le\tau)=\frac12\cdot\frac34=\frac38$ and $C_1(\tau)=\int_0^\tau e^{-t}(1-e^{-2t})\,dt=\frac12-\frac7{24}=\frac5{24}$. Part 1 causes $\frac59$ of the covered failures, against $\frac23$ over the whole life.
\end{example}

Can some cleverer rule recover the caused share from mean lives alone? It cannot.

\begin{proposition}\label{prop:impossible}
No function of the mean life $\Ex T$, the pulled mean lives $\Ex T_{(i)}$ and the single-part mean lives $\mu_i$ gives the caused shares in every system. This is so even for two independent parts in series, with or without a cover period.
\end{proposition}
\begin{proof}
Let part 1 always last 4 hours. In system I, part 2 lasts 2 or 10 hours with equal chance. In system II it lasts 1 hour with chance $\frac13$ and $8\frac12$ hours with chance $\frac23$. In both, $\mu_1=4$, $\mu_2=6$, $\Ex T=3$ and the pulled lives are 0. But $C_2=\frac12$ in I and $C_2=\frac13$ in II. Every failure happens by hour 4, so any cover $\tau\ge4$ changes nothing. Spreading each value evenly over a short interval around itself gives the same example with continuous laws.
\end{proof}

A correct rule must therefore use more than mean lives. By \eqref{eq:CK}, the life distributions and the layout are enough when the parts are independent.

\section{The bench and the earlier draft}\label{sec:draft}

The bench ran ten batches of 2,000 systems on each of five setups. Table~\ref{tab:bench} asks of each setup whether it could have shown a failure of the claims. In three of them the parts are identical and play the same role. Then any rule that treats equal parts equally and adds to 100\% gives every part the same share, whether the rule is right or wrong. Only setup 3 tested $C=D$ on unequal parts in a layout that is not plain series. The results there fit steady, independent parts, for which Corollary~\ref{cor:steady} says they must agree. The sensitivity runs on that setup were dropped when the bench slot ran out. With the measured rates, equations \eqref{eq:linear} and \eqref{eq:sens} predict $s=26.5\%$ against $C=29.0\%$ for one outlet valve, a gap of about eight standard errors of $C$.

\begin{table}[htbp]
\small
\caption{Bench results, in percent. $D$ is rescaled to add to 100; on setup 5 it added to 54 before that.}\label{tab:bench}
\begin{tabular}{>{\raggedright\arraybackslash}p{0.27\textwidth}>{\raggedright\arraybackslash}p{0.19\textwidth}>{\raggedright\arraybackslash}p{0.19\textwidth}>{\raggedright\arraybackslash}p{0.24\textwidth}}
\hline
Setup & $C$ & $D$ rescaled & What agreement shows \\
\hline
Setup 1: Three different parts in series & {}31.8, 47.9, 20.3 & {}32.0, 48.1, 19.9 & Steady rates; $C=s$ is special to series \\
Setup 2: Two of three identical sensors & {}33.2, 33.1, 33.7 & {}33.8, 32.9, 33.3 & Nothing: symmetry \\
Setup 3: Cross-fed manifold, five different valves & {}17.6, 14.6, 3.7, 35.3, 28.9 & {}17.5, 14.2, 4.0, 35.4, 28.9 & A real test of $C=D$; $s$ not run \\
Setup 4: Two identical pumps sharing load & {}49.8, 50.2 & {}49.5, 50.5 & Nothing: symmetry \\
Setup 5: Two identical bearings that wear out & {}49.8, 50.2 & {}49.5, 50.5 & Nothing: symmetry \\
\hline
\end{tabular}
\end{table}

The earlier proof is draft 3 of J.~Hughes (11 November 2026). Table~\ref{tab:draft} goes through it. Its central recursion is correct for constant rates and gives a neat second proof of Corollary~\ref{cor:steady} at $\tau=\infty$ when all parts are steady. I replaced it because it cannot reach parts that wear out, dependent partners or a cover period. Equation numbers in the table are those of the draft.

\begin{table}[htbp]
\small
\caption{The earlier draft, line by line.}\label{tab:draft}
\begin{tabular}{>{\raggedright\arraybackslash}p{0.17\textwidth}>{\raggedright\arraybackslash}p{0.49\textwidth}>{\raggedright\arraybackslash}p{0.24\textwidth}}
\hline
Passage & Finding & What was done \\
\hline
Setup & Sound. ``One at a time'' rules out common shocks, and ``rates read in the current state'' makes each $r_i$ a function $r_i(A)$. The later steps forget this. & Kept, with the assumptions named (A1), (A2) \\
Prop.~1 and (1), sum rule & Correct, including load sharing. But it holds whether or not $C=D$, so a sum of 100\% is no evidence for $C=D$ (Example~\ref{ex:load}). & Kept as Theorem~\ref{thm:load}(a) \\
(2), (3) & Correct with $r_i=r_i(A)$, $R=R(A)$. & Kept \\
(4) & \emph{The break.} It is (3) for state $A\setminus i$, so its rates must be $r_j(A\setminus i)$. The draft keeps $r_j(A)$. These agree only if there is no load effect. & Corrected; with load effects the conclusion is false \\
(5) & Follows from (4), so needs the same assumption. & As above \\
(6) & Needs it again: $D_i(A\setminus j)$ contains $r_i(A\setminus j)$, not $r_i(A)$. & As above \\
Induction, Prop.~2 & Valid for constant rates: same recursion, same zero start in down states. & True case is Corollary~\ref{cor:steady} \\
Remark, ``covers load sharing'' & False (Example~\ref{ex:load}). The pumps agreed because they are identical. & Replaced by Theorem~\ref{thm:load} \\
Cor.~3, wear-out & False (Example~\ref{ex:unif}). What matters is the average hazard over \emph{critical} hours, not over the life. Rescaling applies one factor to all parts; the error differs by part. & Replaced by Theorems~\ref{thm:principle} and \ref{thm:only} \\
Prop.~4, $s=C$ & Euler's theorem, the signs, the irrelevant parts and the series case are right. The last step is not. $C$ adds up over series blocks (Lemma~\ref{lem:linear}), and so does $s_i\Ex T$, but $s_i$ does not, because $\Ex T$ changes with the system. & Replaced by Theorem~\ref{thm:sens}; the block idea is kept in Lemma~\ref{lem:linear} \\
``Still to write'' & The finance split equals $C$ exactly under \eqref{eq:luce}. Surges need group pulls. & Theorem~\ref{thm:fixed}, Proposition~\ref{prop:shock} \\
\hline
\end{tabular}
\end{table}

\textbf{Acknowledgments.} Aaron Cox noticed that the numbers agree and asked why. Jason Hughes found the sum rule and the recursion discussed above. Lorraine Banks supplied the finance split. Elizabeth Rios ran the bench and recorded how the pull tests were set up. Priya Dominguez brought the problem to me.

\begin{thebibliography}{99}
\bibitem{bp75} R. E. Barlow and F. Proschan, Importance of system components and fault tree events, \emph{Stochastic Process. Appl.} 3 (1975), 153--173.
\bibitem{bir69} Z. W. Birnbaum, On the importance of different components in a multicomponent system, in \emph{Multivariate Analysis II} (P. R. Krishnaiah, ed.), Academic Press, New York, 1969, 581--592.
\bibitem{fr61} J. E. Freund, A bivariate extension of the exponential distribution, \emph{J. Amer. Statist. Assoc.} 56 (1961), 971--977.
\bibitem{har63} J. C. Harsanyi, A simplified bargaining model for the $n$-person cooperative game, \emph{Internat. Econom. Rev.} 4 (1963), 194--220.
\bibitem{hc91} Y. C. Ho and X. R. Cao, \emph{Perturbation Analysis of Discrete Event Dynamic Systems}, Kluwer, Boston, 1991.
\bibitem{iyer92} S. Iyer, The Barlow--Proschan importance and its generalizations with dependent components, \emph{Stochastic Process. Appl.} 42 (1992), 353--359.
\bibitem{ks87} E. Kalai and D. Samet, On weighted Shapley values, \emph{Internat. J. Game Theory} 16 (1987), 205--222.
\bibitem{kp91} S. C. Kochar and F. Proschan, Independence of time and cause of failure in the multiple dependent competing risks model, \emph{Statist. Sinica} 1 (1991), 295--299.
\bibitem{luce59} R. D. Luce, \emph{Individual Choice Behavior}, Wiley, New York, 1959.
\bibitem{mm13} J.-L. Marichal and P. Mathonet, On the extensions of Barlow--Proschan importance index and system signature to dependent lifetimes, \emph{J. Multivariate Anal.} 115 (2013), 48--56.
\bibitem{mo67} A. W. Marshall and I. Olkin, A multivariate exponential distribution, \emph{J. Amer. Statist. Assoc.} 62 (1967), 30--44.
\bibitem{nat79} B. Natvig, A suggestion of a new measure of importance of system components, \emph{Stochastic Process. Appl.} 9 (1979), 319--330.
\bibitem{sh53} L. S. Shapley, A value for $n$-person games, in \emph{Contributions to the Theory of Games II} (H. W. Kuhn and A. W. Tucker, eds.), Princeton Univ. Press, Princeton, 1953, 307--317.
\bibitem{wid41} D. V. Widder, \emph{The Laplace Transform}, Princeton Univ. Press, Princeton, 1941.
\end{thebibliography}

\end{document}
```

## paper/fig1.pdf

[Open the file](output/paper/fig1.pdf) · PDF, 15 KB

```
T(2)
T
part 1
part 2
part 3
system, intact
system, 2 pulled
part 2 critical
T(2)
T
true hazard h2(t);
area gives caused share
reported rate r2;
area gives rate × drop
```

## schedule\_systems\_revC\_shares.xlsx

[Open the file](output/schedule_systems_revC_shares.xlsx) · Excel workbook, 30 KB

**Sheet: Read me**

| Item | Note |
|---|---|
| File | Schedule systems for the 2027 supplier chargeback |
| Prepared by | Aaron Cox, reliability group, Thread Creek Controls |
| Revision | C, 2 December 2026 |
| Systems | One row per system. A system is up while every part in at least one listed path is up. |
| Parts | One row per part, with the fitted life model. Rates are failures per 100,000 operating hours. Weibull survival is exp(-(t/scale)^shape), t in hours. |
| Rig mean life | Mean life of the part tested on its own on the single-part rig, in hours. The failure rate we report for a part is one over this number. |
| Table | One row per part for the schedule. Filled in December 2026 by Kearsley Research Institute. Columns I to L were added. Shares are fractions to four places. Column D adds to 1.0000 for each system. Columns E and F can be 0.0001 off from rounding. |
| Part lives | Failed parts are never repaired. All parts start new at hour zero. |
| LOAD THIS COLUMN | Table, column D (Caused share). It is the share of covered failures, that is system failures in the first 6,000 operating hours, caused by the part. This follows sections 2.1 and 3.1 of FN-2027-08 draft 5. |
| Rate x drop | Table, column E. The rule drafted in section 3.5, on whole-life mean lives, scaled to add to 1. Column K has it before scaling. For comparison only. |
| Finance split | Table, column F. The rule in Appendix A of FN-2027-08, using one over rig mean life. For comparison only. |
| Whole life | Table, column J. Caused share with no cover limit, as counted on the bench. It answers the question in RM-117, not the one in the schedule. |
| Surges on TC-16 | A surge that takes both boards out together and brings the system down is booked to both boards, then the system is scaled to add to 1. A surge that finds one board already dead is booked to the other board only. |
| Pulled, TC-15 | The motor that is left runs at its alone rate from hour zero, as the bench did on TC-04. This affects columns E and K only. |
| How column D was found | Calculated from the life models on the Parts tab and the layouts on the Systems tab. The Workings tab shows the steps and an independent simulation of 20 million units for each system. |
| Early wear-out | Very few TC-13 units fail in cover (about 2.7%), so those shares lean on the early end of the fitted Weibull curves. TC-14 does too for the tensioner and bearing. Check those fits against field data when there is some. |

**Sheet: Systems**

| System | Name | What it needs | Paths | How the parts behave together |
|---|---|---|---|---|
| TC-11 | Steering assist sensing | Controller and any two of three sensors | (K + S1 + S2) or (K + S1 + S3) or (K + S2 + S3) | Parts fail independently. Steady rates. |
| TC-12 | Cross-fed brake manifold | Two lines with a cross-over valve that passes flow either way | (V1 + V3) or (V2 + V4) or (V1 + X + V4) or (V2 + X + V3) | Parts fail independently. Steady rates. |
| TC-13 | Fan drive | Motor and either fan | (M + F1) or (M + F2) | Parts fail independently. All three wear out. |
| TC-14 | Accessory belt drive | Clutch, then either the tensioner path or the bearing path | (EC + TN) or (EC + BR) | Parts fail independently. Clutch is steady, the other two wear out. |
| TC-15 | Dual coolant motors | Valve and either motor | (V + MA) or (V + MB) | Motors share load. When one motor is down the other runs at its alone rate from that moment. Valve rate never changes. |
| TC-16 | Dual control boards | Connector and either board | (C + BA) or (C + BB) | Each board and the connector fail on their own at the rates shown. On top of that a supply surge arrives at 1.2 per 100,000 h and kills both boards at once. It does not touch the connector. |
| TC-17 | Off-road hydraulic assist | Pump and either hose | (P + H1) or (P + H2) | Each vehicle has one duty factor Z that multiplies all three rates for life. Z is gamma with shape 3 and mean 1 across the fleet. Given Z the parts fail independently. |
| TC-18 | Transfer case seal pack | Housing and either the timed seal or the backup | (HG + SL) or (HG + BU) | Parts fail independently. The timed seal is consumed at a time spread evenly between 0 and 9,000 h. None last past 9,000 h. |

**Sheet: Parts**

| System | Part | Description | Supplier | Part number | Life model | Rate per 100,000 h | Weibull shape | Weibull scale (h) | Rig mean life (h) | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| TC-11 | K | Controller | Tri-City Electronics | TE-40117-B | Steady rate | 1.6 |   |   | 62500 |   |
| TC-11 | S1 | Torque sensor | Owosso Sensing | OS-2207 | Steady rate | 4 |   |   | 25000 |   |
| TC-11 | S2 | Angle sensor | Owosso Sensing | OS-2219-A | Steady rate | 6.5 |   |   | 15385 |   |
| TC-11 | S3 | Rack position sensor | Lapeer Instrument | LI-883 | Steady rate | 9 |   |   | 11111 |   |
| TC-12 | V1 | Primary inlet valve | Montrose Valve | MV-310 | Steady rate | 3.1 |   |   | 32258 |   |
| TC-12 | V2 | Secondary inlet valve | Montrose Valve | MV-312 | Steady rate | 4.7 |   |   | 21277 |   |
| TC-12 | X | Cross-over valve | Durand Fluid Parts | DF-0905 | Steady rate | 2.2 |   |   | 45455 |   |
| TC-12 | V3 | Primary outlet valve | Montrose Valve | MV-330 | Steady rate | 5.6 |   |   | 17857 |   |
| TC-12 | V4 | Secondary outlet valve | Durand Fluid Parts | DF-0921-R2 | Steady rate | 8 |   |   | 12500 |   |
| TC-13 | M | Drive motor | Lapeer Motor Products | LM-6120 | Weibull |   | 2.4 | 30000 | 26594 |   |
| TC-13 | F1 | Fan, low side | Clio Air Moving | CA-14 | Weibull |   | 2.4 | 14000 | 12411 |   |
| TC-13 | F2 | Fan, high side | Clio Air Moving | CA-20 | Weibull |   | 2.4 | 20000 | 17730 |   |
| TC-14 | EC | Electronic clutch | Tri-City Electronics | TE-51180 | Steady rate | 2.5 |   |   | 40000 |   |
| TC-14 | TN | Belt tensioner | Byron Spring | BS-771 | Weibull |   | 3.5 | 15000 | 13496 |   |
| TC-14 | BR | Idler bearing | Fenton Bearing | FB-6203-X | Weibull |   | 1.6 | 19000 | 17035 |   |
| TC-15 | V | Mixing valve | Montrose Valve | MV-455 | Steady rate | 1.5 |   |   | 66667 |   |
| TC-15 | MA | Coolant motor A | Lapeer Motor Products | LM-2240 | Steady rate | 4 |   |   | 25000 | Rate while both motors run. Alone rate is 11.0. Rig holds the motor at shared load. |
| TC-15 | MB | Coolant motor B | Corunna Drives | CD-118 | Steady rate | 7 |   |   | 14286 | Rate while both motors run. Alone rate is 9.5. Rig holds the motor at shared load. |
| TC-16 | C | Connector | Linden Harness | LH-9P | Steady rate | 1 |   |   | 100000 |   |
| TC-16 | BA | Control board A | Tri-City Electronics | TE-60031 | Steady rate | 3 |   |   | 23810 | Own rate only. Rig supply sees the same surges, so the rig life includes them. |
| TC-16 | BB | Control board B | Davison Circuit | DC-442 | Steady rate | 5 |   |   | 16129 | Own rate only. Rig supply sees the same surges, so the rig life includes them. |
| TC-17 | P | Assist pump | Durand Fluid Parts | DF-3300 | Steady rate | 2.5 |   |   | 60000 | Rate at duty factor 1. Rig parts ran at duty factors drawn from the fleet mix. |
| TC-17 | H1 | Hose, left | Owosso Elastomer | OE-58L | Steady rate | 6 |   |   | 25000 | Rate at duty factor 1. Rig parts ran at duty factors drawn from the fleet mix. |
| TC-17 | H2 | Hose, right | Byron Hose | BH-58R | Steady rate | 10 |   |   | 15000 | Rate at duty factor 1. Rig parts ran at duty factors drawn from the fleet mix. |
| TC-18 | HG | Housing | Argentine Castings | AC-1902 | Steady rate | 1.2 |   |   | 83333 |   |
| TC-18 | SL | Timed seal | Owosso Elastomer | OE-T9 | Even spread, 0 to 9,000 h |   |   |   | 4500 |   |
| TC-18 | BU | Backup seal | Fenton Bearing | FB-SK40 | Steady rate | 7 |   |   | 14286 |   |

**Sheet: Table**

| System | Part | Description | Caused share | Rate x drop | Finance split | OK to use rate x drop? | Comment | Supplier | Caused share over whole life | Rate x drop before scaling | Rate x drop minus caused share |
|---|---|---|---|---|---|---|---|---|---|---|---|
| TC-11 | K | Controller | 0.2731 | 0.1837 | 0.1837 | No | Rule is exact over the whole life but not over 6,000 h of cover. The controller has no spare, so it causes more of the early failures. | Tri-City Electronics | 0.1837 | 0.1837 | -0.0894 |
| TC-11 | S1 | Torque sensor | 0.1909 | 0.2254 | 0.2254 | No | Rule is exact over the whole life but not over 6,000 h of cover. Two sensors must fail first, which tends to come late. | Owosso Sensing | 0.2254 | 0.2254 | 0.0345 |
| TC-11 | S2 | Angle sensor | 0.258 | 0.3012 | 0.3012 | No | Rule is exact over the whole life but not over 6,000 h of cover. Two sensors must fail first, which tends to come late. | Owosso Sensing | 0.3012 | 0.3012 | 0.0432 |
| TC-11 | S3 | Rack position sensor | 0.278 | 0.2897 | 0.2897 | No | Rule is exact over the whole life but not over 6,000 h of cover. Two sensors must fail first, which tends to come late. | Lapeer Instrument | 0.2897 | 0.2897 | 0.0117 |
| TC-12 | V1 | Primary inlet valve | 0.1389 | 0.1723 | 0.1723 | No | Rule is exact over the whole life but not over 6,000 h of cover. | Montrose Valve | 0.1723 | 0.1723 | 0.0334 |
| TC-12 | V2 | Secondary inlet valve | 0.1342 | 0.1331 | 0.1331 | No | Rule is exact over the whole life but not over 6,000 h of cover. This line is close by chance. | Montrose Valve | 0.1331 | 0.1331 | -0.0011 |
| TC-12 | X | Cross-over valve | 0.0237 | 0.0409 | 0.0409 | No | Rule is exact over the whole life but not over 6,000 h of cover. | Durand Fluid Parts | 0.0409 | 0.0409 | 0.0172 |
| TC-12 | V3 | Primary outlet valve | 0.361 | 0.3761 | 0.3761 | No | Rule is exact over the whole life but not over 6,000 h of cover. | Montrose Valve | 0.3761 | 0.3761 | 0.0151 |
| TC-12 | V4 | Secondary outlet valve | 0.3422 | 0.2776 | 0.2776 | No | Rule is exact over the whole life but not over 6,000 h of cover. This is the weakest part, so it figures in more early failures. | Durand Fluid Parts | 0.2776 | 0.2776 | -0.0646 |
| TC-13 | M | Drive motor | 0.7602 | 0.6073 | 0.5028 | No | Parts wear out. The motor has no spare, so it causes most failures in cover. | Lapeer Motor Products | 0.3113 | 0.6368 | -0.1529 |
| TC-13 | F1 | Fan, low side | 0.1184 | 0.1092 | 0.2203 | No | Parts wear out. Both fans must fail, which is rare in the first 6,000 h. | Clio Air Moving | 0.2309 | 0.1146 | -0.0092 |
| TC-13 | F2 | Fan, high side | 0.1214 | 0.2835 | 0.2769 | No | Parts wear out. Both fans must fail, which is rare in the first 6,000 h. | Clio Air Moving | 0.4578 | 0.2973 | 0.1621 |
| TC-14 | EC | Electronic clutch | 0.9645 | 0.4944 | 0.3925 | No | The clutch fails steadily from new and has no spare. The other two parts rarely both wear out by 6,000 h, so nearly every covered failure is the clutch. | Tri-City Electronics | 0.3785 | 0.3785 | -0.4701 |
| TC-14 | TN | Belt tensioner | 0.0247 | 0.2105 | 0.2782 | No | Part wears out. It matters only after the other path has failed, which is rare in the first 6,000 h. | Byron Spring | 0.2982 | 0.1612 | 0.1858 |
| TC-14 | BR | Idler bearing | 0.0108 | 0.2951 | 0.3293 | No | Part wears out. It matters only after the other path has failed, which is rare in the first 6,000 h. | Fenton Bearing | 0.3232 | 0.2259 | 0.2843 |
| TC-15 | V | Mixing valve | 0.3885 | 0.2308 | 0.3292 | No | Motors share load, so the bench pull overloads the motor that is left. Cover limit also matters. | Montrose Valve | 0.2308 | 0.2308 | -0.1577 |
| TC-15 | MA | Coolant motor A | 0.4056 | 0.2519 | 0.4073 | No | Motors share load. Motor A alone jumps from 4.0 to 11.0. The rule uses 4.0 and overlooks this. | Lapeer Motor Products | 0.4928 | 0.2519 | -0.1537 |
| TC-15 | MB | Coolant motor B | 0.2059 | 0.5172 | 0.2635 | No | Motors share load. Pulling B leaves A overloaded from hour zero, which makes B look worse than it is. | Corunna Drives | 0.2764 | 0.5172 | 0.3113 |
| TC-16 | C | Connector | 0.2577 | 0.2642 | 0.2435 | No | Surge that takes both boards is booked to both and the system is scaled to 100%, as Lorraine asked. The rule is close here by chance. Without the double booking the connector's share would be 34.4%. | Linden Harness | 0.2086 | 0.2332 | 0.0065 |
| TC-16 | BA | Control board A | 0.3808 | 0.4487 | 0.4393 | No | Surge that takes both boards is booked to both and the system is scaled to 100%, as Lorraine asked. The rule misses that surge completely. If the surge were split half and half instead: 34.1%. | Tri-City Electronics | 0.4595 | 0.3959 | 0.0679 |
| TC-16 | BB | Control board B | 0.3615 | 0.287 | 0.3173 | No | Surge that takes both boards is booked to both and the system is scaled to 100%, as Lorraine asked. The rule misses that surge completely. If the surge were split half and half instead: 31.5%. | Davison Circuit | 0.3319 | 0.2533 | -0.0745 |
| TC-17 | P | Assist pump | 0.497 | 0.359 | 0.359 | No | Rule is exact over the whole life, even with duty factor. It is wrong here because cover stops at 6,000 h, and hard-used vehicles fail first. | Durand Fluid Parts | 0.359 | 0.359 | -0.138 |
| TC-17 | H1 | Hose, left | 0.2651 | 0.3816 | 0.3816 | No | Rule is exact over the whole life, even with duty factor. It is wrong here because cover stops at 6,000 h, and hard-used vehicles fail first. | Owosso Elastomer | 0.3816 | 0.3816 | 0.1165 |
| TC-17 | H2 | Hose, right | 0.2379 | 0.2595 | 0.2595 | No | Rule is exact over the whole life, even with duty factor. It is wrong here because cover stops at 6,000 h, and hard-used vehicles fail first. | Byron Hose | 0.2595 | 0.2595 | 0.0216 |
| TC-18 | HG | Housing | 0.2268 | 0.1672 | 0.1581 | No | Rate x drop before scaling is right over the whole life. Scaling spoils it, and cover stops at 6,000 h. | Argentine Castings | 0.1556 | 0.1556 | -0.0596 |
| TC-18 | SL | Timed seal | 0.4134 | 0.1843 | 0.2183 | No | Part wears out. The seal is used up at an even rate, so it figures in more early failures than its mean life suggests. | Owosso Elastomer | 0.2407 | 0.1715 | -0.2291 |
| TC-18 | BU | Backup seal | 0.3598 | 0.6486 | 0.6236 | No | Rate x drop before scaling is right over the whole life. Scaling spoils it, and cover stops at 6,000 h. | Fenton Bearing | 0.6037 | 0.6037 | 0.2888 |

**Sheet: Workings**

| System | Part | Rig mean life (h) | Mean life, intact (h) | Mean life, part pulled (h) | Rate x drop | Rate x drop, scaled | Chance system fails by 6,000 h | Chance part is booked with a failure by 6,000 h | Caused share | Simulated caused share | Calculated minus simulated | Table column D matches | Table column E matches |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TC-11 | K | 62500 | 11483.1 | 0 | 0.1837 | 0.1837 | 0.3052 | 0.0833 | 0.2731 | 0.2732 | -0.0001 | yes | yes |
| TC-11 | S1 | 25000 | 11483.1 | 5847.95 | 0.2254 | 0.2254 | 0.3052 | 0.0583 | 0.1909 | 0.1906 | 0.0003 | yes | yes |
| TC-11 | S2 | 15384.6 | 11483.1 | 6849.32 | 0.3012 | 0.3012 | 0.3052 | 0.0787 | 0.258 | 0.2583 | -0.0003 | yes | yes |
| TC-11 | S3 | 11111.1 | 11483.1 | 8264.46 | 0.2897 | 0.2897 | 0.3052 | 0.0848 | 0.278 | 0.2779 | 0.0001 | yes | yes |
| TC-12 | V1 | 32258.1 | 16553.9 | 10996 | 0.1723 | 0.1723 | 0.1547 | 0.0215 | 0.1389 | 0.1386 | 0.0003 | yes | yes |
| TC-12 | V2 | 21276.6 | 16553.9 | 13722 | 0.1331 | 0.1331 | 0.1547 | 0.0208 | 0.1342 | 0.1346 | -0.0004 | yes | yes |
| TC-12 | X | 45454.5 | 16553.9 | 14695.4 | 0.0409 | 0.0409 | 0.1547 | 0.0037 | 0.0237 | 0.0238 | -0.0001 | yes | yes |
| TC-12 | V3 | 17857.1 | 16553.9 | 9837.26 | 0.3761 | 0.3761 | 0.1547 | 0.0559 | 0.361 | 0.3609 | 0.0001 | yes | yes |
| TC-12 | V4 | 12500 | 16553.9 | 13084 | 0.2776 | 0.2776 | 0.1547 | 0.053 | 0.3422 | 0.3421 | 0.0001 | yes | yes |
| TC-13 | M | 26594.5 | 16934.5 | 0 | 0.6368 | 0.6073 | 0.0273 | 0.0207 | 0.7602 | 0.7599 | 0.0003 | yes | yes |
| TC-13 | F1 | 12410.7 | 16934.5 | 15512.9 | 0.1146 | 0.1092 | 0.0273 | 0.0032 | 0.1184 | 0.1185 | -0.0001 | yes | yes |
| TC-13 | F2 | 17729.6 | 16934.5 | 11664.2 | 0.2973 | 0.2835 | 0.0273 | 0.0033 | 0.1214 | 0.1216 | -0.0002 | yes | yes |
| TC-14 | EC | 40000 | 15140.9 | 0 | 0.3785 | 0.4944 | 0.1443 | 0.1392 | 0.9645 | 0.9644 | 0.0001 | yes | yes |
| TC-14 | TN | 13496.2 | 15140.9 | 12965.3 | 0.1612 | 0.2105 | 0.1443 | 0.0036 | 0.0247 | 0.0249 | -0.0002 | yes | yes |
| TC-14 | BR | 17034.9 | 15140.9 | 11292.2 | 0.2259 | 0.2951 | 0.1443 | 0.0016 | 0.0108 | 0.0107 | 0.0001 | yes | yes |
| TC-15 | V | 66666.7 | 15389.1 | 0 | 0.2308 | 0.2308 | 0.2106 | 0.0818 | 0.3885 | 0.3885 | -0 | yes | yes |
| TC-15 | MA | 25000 | 15389.1 | 9090.91 | 0.2519 | 0.2519 | 0.2106 | 0.0854 | 0.4056 | 0.4056 | 0 | yes | yes |
| TC-15 | MB | 14285.7 | 15389.1 | 8000 | 0.5172 | 0.5172 | 0.2106 | 0.0434 | 0.2059 | 0.2059 | 0 | yes | yes |
| TC-16 | C | 100000 | 23315.7 | 0 | 0.2332 | 0.2642 | 0.1611 | 0.0554 | 0.2577 | 0.2577 | 0 | yes | yes |
| TC-16 | BA | 23809.5 | 23315.7 | 13888.9 | 0.3959 | 0.4487 | 0.1611 | 0.0818 | 0.3808 | 0.381 | -0.0002 | yes | yes |
| TC-16 | BB | 16129 | 23315.7 | 19230.8 | 0.2533 | 0.287 | 0.1611 | 0.0777 | 0.3615 | 0.3613 | 0.0002 | yes | yes |
| TC-17 | P | 60000 | 21539 | 0 | 0.359 | 0.359 | 0.2525 | 0.1255 | 0.497 | 0.4969 | 0.0001 | yes | yes |
| TC-17 | H1 | 25000 | 21539 | 12000 | 0.3816 | 0.3816 | 0.2525 | 0.067 | 0.2651 | 0.2653 | -0.0002 | yes | yes |
| TC-17 | H2 | 15000 | 21539 | 17647.1 | 0.2595 | 0.2595 | 0.2525 | 0.0601 | 0.2379 | 0.2378 | 0.0001 | yes | yes |
| TC-18 | HG | 83333.3 | 12967 | 0 | 0.1556 | 0.1672 | 0.2822 | 0.064 | 0.2268 | 0.2268 | -0 | yes | yes |
| TC-18 | SL | 4500 | 12967 | 12195.1 | 0.1715 | 0.1843 | 0.2822 | 0.1167 | 0.4134 | 0.4134 | 0 | yes | yes |
| TC-18 | BU | 14285.7 | 12967 | 4342.28 | 0.6037 | 0.6486 | 0.2822 | 0.1015 | 0.3598 | 0.3598 | 0 | yes | yes |
| System |   | Sum of Table D | Sum of Table E | Sum of Table F | Column D adds to 1? |   |   |   |   |   |   |   |   |
| TC-11 |   | 1 | 1 | 1 | yes |   |   |   |   |   |   |   |   |
| TC-12 |   | 1 | 1 | 1 | yes |   |   |   |   |   |   |   |   |
| TC-13 |   | 1 | 1 | 1 | yes |   |   |   |   |   |   |   |   |
| TC-14 |   | 1 | 1 | 1 | yes |   |   |   |   |   |   |   |   |
| TC-15 |   | 1 | 0.9999 | 1 | yes |   |   |   |   |   |   |   |   |
| TC-16 |   | 1 | 0.9999 | 1.0001 | yes |   |   |   |   |   |   |   |   |
| TC-17 |   | 1 | 1.0001 | 1.0001 | yes |   |   |   |   |   |   |   |   |
| TC-18 |   | 1 | 1.0001 | 1 | yes |   |   |   |   |   |   |   |   |
| Caused share = chance the part is booked with a covered failure, divided by the sum over the parts of the system. On TC-16 that sum is above the chance of failure because a double-board surge is booked twice. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mean lives use exact rig mean lives from the life models. The Parts tab shows them rounded to the hour. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Independent parts: chance = integral from 0 to 6,000 h of (failure density of the part) x (chance the system is up with the part and down without it). TC-15, TC-16 and TC-17 use exact formulas for load sharing, surges and the duty factor. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Cost effect**

| What the choice of rule does to the 2027 money. Estimate only, not for loading. |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Expected pool = units shipping x chance of failure within 6,000 h x average claim. Units and claims are from section 4 of FN-2027-08 draft 5. It assumes every unit runs the full 6,000 h. |   |   |   |   |   |   |   |   |   |
| System | Part | Supplier | Units in 2027 | Average claim (\$) | Chance of failure in cover | Expected pool for system (\$) | Caused share (\$) | Draft rule (\$) | Draft rule minus caused share (\$) |
| TC-11 | K | Tri-City Electronics | 41200 | 412 | 0.3052 | 5,180,428.93 | 1,414,775.14 | 951645 | -463130 |
| TC-11 | S1 | Owosso Sensing | 41200 | 412 | 0.3052 | 5,180,428.93 | 988944 | 1,167,668.68 | 178725 |
| TC-11 | S2 | Owosso Sensing | 41200 | 412 | 0.3052 | 5,180,428.93 | 1,336,550.67 | 1,560,345.20 | 223795 |
| TC-11 | S3 | Lapeer Instrument | 41200 | 412 | 0.3052 | 5,180,428.93 | 1,440,159.24 | 1,500,770.26 | 60611 |
| TC-12 | V1 | Montrose Valve | 18600 | 935 | 0.1547 | 2,690,861.42 | 373761 | 463635 | 89874.8 |
| TC-12 | V2 | Montrose Valve | 18600 | 935 | 0.1547 | 2,690,861.42 | 361114 | 358154 | -2959.95 |
| TC-12 | X | Durand Fluid Parts | 18600 | 935 | 0.1547 | 2,690,861.42 | 63773.4 | 110056 | 46282.8 |
| TC-12 | V3 | Montrose Valve | 18600 | 935 | 0.1547 | 2,690,861.42 | 971401 | 1,012,032.98 | 40632 |
| TC-12 | V4 | Durand Fluid Parts | 18600 | 935 | 0.1547 | 2,690,861.42 | 920813 | 746983 | -173830 |
| TC-13 | M | Lapeer Motor Products | 52750 | 268 | 0.0273 | 385795 | 293281 | 234293 | -58988 |
| TC-13 | F1 | Clio Air Moving | 52750 | 268 | 0.0273 | 385795 | 45678.1 | 42128.8 | -3549.31 |
| TC-13 | F2 | Clio Air Moving | 52750 | 268 | 0.0273 | 385795 | 46835.5 | 109373 | 62537.3 |
| TC-14 | EC | Tri-City Electronics | 36400 | 351 | 0.1443 | 1,843,456.96 | 1,778,014.24 | 911405 | -866609 |
| TC-14 | TN | Byron Spring | 36400 | 351 | 0.1443 | 1,843,456.96 | 45533.4 | 388048 | 342514 |
| TC-14 | BR | Fenton Bearing | 36400 | 351 | 0.1443 | 1,843,456.96 | 19909.3 | 544004 | 524095 |
| TC-15 | V | Montrose Valve | 22900 | 574 | 0.2106 | 2,768,429.03 | 1,075,534.68 | 638953 | -436581 |
| TC-15 | MA | Lapeer Motor Products | 22900 | 574 | 0.2106 | 2,768,429.03 | 1,122,874.82 | 697367 | -425508 |
| TC-15 | MB | Corunna Drives | 22900 | 574 | 0.2106 | 2,768,429.03 | 570020 | 1,431,831.50 | 861812 |
| TC-16 | C | Linden Harness | 27300 | 688 | 0.1611 | 3,025,362.84 | 779636 | 799301 | 19664.9 |
| TC-16 | BA | Tri-City Electronics | 27300 | 688 | 0.1611 | 3,025,362.84 | 1,152,058.17 | 1,357,480.31 | 205422 |
| TC-16 | BB | Davison Circuit | 27300 | 688 | 0.1611 | 3,025,362.84 | 1,093,668.67 | 868279 | -225390 |
| TC-17 | P | Durand Fluid Parts | 6150 | 1240 | 0.2525 | 1,925,791.96 | 957119 | 691359 | -265759 |
| TC-17 | H1 | Owosso Elastomer | 6150 | 1240 | 0.2525 | 1,925,791.96 | 510527 | 734882 | 224355 |
| TC-17 | H2 | Byron Hose | 6150 | 1240 | 0.2525 | 1,925,791.96 | 458146 | 499743 | 41597.1 |
| TC-18 | HG | Argentine Castings | 14800 | 797 | 0.2822 | 3,328,971.42 | 755011 | 556604 | -198407 |
| TC-18 | SL | Owosso Elastomer | 14800 | 797 | 0.2822 | 3,328,971.42 | 1,376,196.79 | 613529 | -762667 |
| TC-18 | BU | Fenton Bearing | 14800 | 797 | 0.2822 | 3,328,971.42 | 1,197,763.92 | 2,159,170.87 | 961407 |
| Total |   |   |   |   |   |   | 21,149,097.41 | 21,149,043.50 |   |
| Money on the wrong part (sum of the overcharges) |   |   |   |   |   |   |   |   | 3,883,324.17 |
| Supplier |   |   |   |   |   |   | Caused share (\$) | Draft rule (\$) | Draft rule minus caused share (\$) |
| Argentine Castings |   |   |   |   |   |   | 755011 | 556604 | -198407 |
| Byron Hose |   |   |   |   |   |   | 458146 | 499743 | 41597.1 |
| Byron Spring |   |   |   |   |   |   | 45533.4 | 388048 | 342514 |
| Clio Air Moving |   |   |   |   |   |   | 92513.6 | 151502 | 58988 |
| Corunna Drives |   |   |   |   |   |   | 570020 | 1,431,831.50 | 861812 |
| Davison Circuit |   |   |   |   |   |   | 1,093,668.67 | 868279 | -225390 |
| Durand Fluid Parts |   |   |   |   |   |   | 1,941,704.80 | 1,548,398.68 | -393306 |
| Fenton Bearing |   |   |   |   |   |   | 1,217,673.25 | 2,703,175.01 | 1,485,501.76 |
| Lapeer Instrument |   |   |   |   |   |   | 1,440,159.24 | 1,500,770.26 | 60611 |
| Lapeer Motor Products |   |   |   |   |   |   | 1,416,156.04 | 931660 | -484496 |
| Linden Harness |   |   |   |   |   |   | 779636 | 799301 | 19664.9 |
| Montrose Valve |   |   |   |   |   |   | 2,781,809.91 | 2,472,775.48 | -309034 |
| Owosso Elastomer |   |   |   |   |   |   | 1,886,724.24 | 1,348,411.65 | -538313 |
| Owosso Sensing |   |   |   |   |   |   | 2,325,494.55 | 2,728,013.88 | 402519 |
| Tri-City Electronics |   |   |   |   |   |   | 4,344,847.55 | 3,220,530.22 | -1,124,317.33 |
| Total |   |   |   |   |   |   | 21,149,097.41 | 21,149,043.50 |   |
| Money on the wrong supplier (sum of the overcharges) |   |   |   |   |   |   |   |   | 3,273,208.36 |
