# Derive what five cost-sharing principle packages imply

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Mathematicians](../README.md) › everyday assignment for O\*NET task 7372

> **O\*NET task:** Assemble sets of assumptions, and explore the consequences of each set.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Formalize five towns' packages of cost-sharing principles, prove which can be met and by what rule, and compute each town's charges for a joint wastewater system. |
|:---|:---|
| Employer (invented) | Millyard Allocation Research, LLC, Manchester, NH |
| To hand over | Technical note with proofs (PDF) and supporting calculation workbook (Excel) |
| Time a person needs from scratch | **48 hours** (three estimates: 45, 48, 48) |
| Left for a person after the AI | **40 minutes**, so 98.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 35 minutes, 40 minutes, 60 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Delia Collins, Chair, Sanborn Valley Regional Wastewater Committee  
> **To:** Dr. Nadia Howard, Millyard Allocation Research, LLC, Manchester, NH <nhoward@millyardallocation.com>  
> **Date:** Monday, September 14, 2026  
> **Subject:** Principles for dividing the regional system cost: technical note requested
>
> Dear Dr. Howard:
>
> Thank you for agreeing to assist the Committee. Our five towns are drafting the agreement for a joint wastewater system and must settle the rule by which its cost will be divided. The delegates have put forward five packages of principles. We ask you to determine what each package leads to.
>
> I enclose three documents:
>
> - Working Paper No. 4, which states the principles, the packages and, in Section 4, the questions we ask you to answer
> - the Engineer's Table 6, Revision C, with the cost of every grouping of the towns
> - the Engineer's letter of July 24, which explains the table
>
> Please provide:
>
> 1. A technical note (PDF) that puts each principle in exact mathematical form and answers the questions in Section 4 for all five packages, with proofs.
> 2. The workbook (Excel) behind the charges in the note, so that Mr. Abernathy can check them against his table.
>
> The delegates will read the results, and Attorney Adam Fisher will draft from them, so kindly state each result in plain terms before its proof. Penhallow has engaged a mathematician of its own to review the note, so the proofs should be complete. You may cite published theorems. Where a package cannot be met, however, please show the conflict by figures that a reader can check by hand.
>
> The Committee has not chosen among the packages and does not ask you to do so.
>
> We should be grateful to have both documents by Friday, September 25, for circulation before our meeting on Thursday, October 1.
>
> Respectfully,
>
> Delia Collins  
> Chair, Sanborn Valley Regional Wastewater Committee

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Table6\_Scheme\_Costs\_RevC.xlsx](inputs/Table6_Scheme_Costs_RevC.xlsx) · Excel workbook, 12 KB
- [Tarrant\_Lisle\_Letter\_2026-07-24.pdf](inputs/Tarrant_Lisle_Letter_2026-07-24.pdf) · PDF, 59 KB
- [Working\_Paper\_4\_Principles.docx](inputs/Working_Paper_4_Principles.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Charges\_Workbook\_Table6\_RevC.xlsx](output/Charges_Workbook_Table6_RevC.xlsx) · Excel workbook, 318 KB
- [Technical\_Note\_Five\_Packages.pdf](output/Technical_Note_Five_Packages.pdf) · PDF, 779 KB

Technical\_Note\_Five\_Packages.pdf (the first 2 of 15 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="Technical_Note_Five_Packages.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Technical_Note_Five_Packages.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Dear Ms. Collins:
>
> The technical note (15 pages, results and charges on the first two) and the workbook behind its charges are ready for circulation.
>
> **What each package leads to**
> - **Package 1 (Tilsbury):** One rule meets it for every table, and only one: the uniform rate, \$13.534 per gallon per day of design flow.
> - **Package 2 (Carrick):** One rule meets it for every table, and only one. Each town pays its average added cost over all orders of joining (the Shapley value).
> - **Package 3 (Penhallow):** It can be met only when the five-town cost is at or under a ceiling set by the other 30 figures. Revision C is under it. Several rules qualify, and the note works one out in full, which we call Equal Margin.
> - **Package 4 (Wexham):** No rule meets it. The only candidate, the Package 2 rule, would charge Penhallow, Wexham, Dunmere and Tilsbury together \$1,159,333 more than their own scheme costs in Revision C.
> - **Package 5 (Dunmere):** No rule meets it. The note gives two tables within 3 percent of Revision C. Between them only groups containing Dunmere become dearer, yet the group test forces Dunmere's charge down.
>
> **What could be given up:** To have a rule for every table, only the group test (P5) can be given up in Packages 3, 4 and 5. If the promise covers only tables under the ceiling, giving up P4 rescues Package 4, and giving up P7 rescues Package 5.
>
> **Room for overruns:** The five-town cost can rise by \$1,185,000 (1.65 percent), to \$72,915,000, before no division passes the group test.
>
> **Charges under Revision C (\$ thousands)**
>
> | Rule | Penhallow | Carrick | Wexham | Dunmere | Tilsbury |
> |---|---|---|---|---|---|
> | Package 1 | 32,481.51 | 14,887.36 | 11,503.87 | 8,120.38 | 4,736.89 |
> | Package 2 | 25,654.83 | 14,650.67 | 13,005.67 | 10,518.17 | 7,900.67 |
> | Package 3, Equal Margin | 26,434.67 | 16,758.00 | 11,924.67 | 9,034.67 | 7,578.00 |
>
> Of these three, only the Equal Margin charges pass the group test. The lowest and highest charges for each town are in Schedule 3 of the note.
>
> **Points to know before circulating**
> - **Reading of P2:** We read it as including what each town costs alone. The Working Paper's definition of "group" leaves this open, and without it Package 2 would have no rule.
> - **Wording of P7:** As written, it speaks of the cost of groups, not of what a town adds to them. Attorney Fisher should confirm which the delegates mean.
> - **A later revision:** Mr. Abernathy can type new costs into the workbook. The ceiling and the charges for Packages 1 and 2 update by themselves. The Equal Margin charges hold only where the check on that sheet says "Yes"; otherwise they must be worked out again.
> - **References:** The citations were written without access to the original papers, so please have the details checked before Penhallow's reviewer relies on them. The proofs do not depend on them, apart from one standard step that the note identifies.
>
> The note makes no recommendation among the packages.
>
> Files are in output/:
> - Technical_Note_Five_Packages.pdf
> - Charges_Workbook_Table6_RevC.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 40 minutes | 1 | 3 |
| Without it | 10 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every question is answered with proofs, and the main figures I recalculated match. The two known slips, a fraction in a side remark and a secondary workbook row for future tables, change no answer or charge.
- **Nothing** (the middle answer). Every question is answered with proofs, and the charges, limits and ceiling I recomputed match. The two known faults are a slip in a side remark and a spreadsheet row affecting only possible later tables; neither changes any answer.
- **Nothing**. It answers every question for all five packages, with full proofs, conflicts shown in hand-checkable figures, and a workbook that matches. The two known slips, one in a side remark and one affecting only later tables, change no result.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **10 minutes**. Change the five Scaled Ceiling formulas on the EqualMargin sheet to use the Equal Margin charges when the five-town cost exceeds the ceiling, then test with a higher cost.
- **10 minutes** (counts). Make the five Scaled Ceiling charges switch to the Equal Margin charges when the five-town cost exceeds the ceiling, label the switch, and test with a cost above 72,915.
- **10 minutes**. Make the five Scaled Ceiling formulas use the Equal Margin charges whenever the five-town cost exceeds the ceiling, then test with a cost above 72,915 and confirm Revision C is unchanged.

**Confirmed mistakes**

Mistakes that matter:

1. The workbook's Scaled Ceiling row always scales by five-town cost over ceiling. The note says to switch to Equal Margin above the ceiling. If a later table has a five-town cost above 72,915, the row shows wrong charges without warning. Revision C figures are unaffected. *(does not work)*

Slips that would do no harm:

1. Remark 2 in Section 5 says Average Added Cost charges Carrick 1/5 more than Penhallow in a small example. The right difference is 1/4 (0.65 against 0.40). The remark's conclusion still holds. *(fact or figure)*

The verdict: The note answers every question for all five packages correctly, with sound proofs and conflicts a reader can check by hand. Its faults are small: one workbook formula goes wrong if costs rise above the ceiling, and one side remark has a wrong fraction.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It answers every question for all five packages, with complete proofs and conflicts shown by figures close to the Engineer's own that anyone can check. | It answers every question for all five packages with complete proofs, and shows each conflict through small tables a delegate can check by hand. | Answers every question with complete proofs and shows each conflict through small sums, built on realistic cost tables, that a delegate can check by hand. |
| What holds it back | The workbook's Scaled Ceiling row would give wrong charges, without warning, if a later table's five-town cost exceeded the ceiling. | The workbook's Scaled Ceiling row would give wrong charges without warning if a later five-town cost went above the ceiling. | The workbook's Scaled Ceiling row would give wrong charges without warning if a later table's five-town cost exceeded the ceiling. |
| Why this grade | Every question is answered plainly, then proved, and the Revision C charges stand. It proves uniqueness within the Engineer's own kind of tables, which most would skip. The two errors touch a secondary rule and a side remark. | My recalculation confirmed the ceiling, the charge limits and the Dunmere conflict. The proofs cover the Engineer's restricted tables, which many experts would miss. The two known errors leave every Revision C charge and conclusion intact. | My recalculation matched the ceiling, the group-test charge limits and the Package 5 conflict. Plain answers come first, with full proofs after. The two confirmed errors leave every Revision C charge and every conclusion intact. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every question is answered, with sound proofs and correct charges for the current cost table. The slips sit in side remarks or affect only future cost revisions, where the workbook's own checks help flag trouble. No conclusion changes.
- **Nothing** (the middle answer). It answers every question asked, and the charges, ceiling and conflicts hold for the current cost table. The slips are in side remarks or affect only later revisions, where the workbook's own check on the limits turns to "No".
- **Nothing**. It answers every question for all five packages. I recomputed the group-test limits and the ceiling, and they match. The slips change no Revision C charge or conclusion, and the workbook's own check turns to "No" when its limits stop holding.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **35 minutes**. Make the lowest and highest charges show "work out again" whenever revised costs fail the workbook's own check, test it at 70,500, and add the warning to workbook and message.
- **40 minutes** (counts). Make the lowest and highest charges show "rework" instead of a number whenever costs differ from Revision C, test it with revised costs, and add the warning to workbook and message.
- **60 minutes**. Rebuild the workbook's five "highest" formulas to take the tightest limit from every group at any costs entered, test them on revised costs, and correct the labels and message.

### Confirmed mistakes

Mistakes that matter:

1. The workbook invites users to type in revised costs, but its "highest that passes the group test" figures are right only near Revision C. At a five-town cost of 70,500 it allows Carrick 19,410, above its own stand-alone cost of 18,680. The message gives no warning. *(does not work)*

Slips that would do no harm:

1. The note says the Scaled Ceiling rule switches to Equal Margin once the five-town cost passes the 72,915 ceiling. The workbook formula never switches, so its charges for that rule are wrong above the ceiling. Revision C is unaffected. *(does not work)*
2. The note says the Engineer could issue a five-town cost as high as 74,420. The Engineer's letter applies the same limit to each phase separately, which makes the highest possible figure 74,350. The conclusion drawn from it still holds. *(fact or figure)*
3. In a small side example explaining the equal-treatment principle, the note says Carrick pays 1/5 more than Penhallow. The right difference is 1/4 (0.65 against 0.40). The argument only needs the charges to differ, so it stands. *(fact or figure)*

The verdict: The note answers every question correctly for all five packages, with sound proofs, hand-checkable conflicts and correct Revision C charges. The main fault is in the workbook: it invites revised costs, but then can show wrong highest allowable charges.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It answers every question for all five packages with complete proofs and conflicts a delegate can check by hand, using only tables the Engineer could issue. | It proves every answer within the Engineer's own kind of cost table and shows each conflict with figures a delegate can check by hand. | It answers every question for all five packages, with complete proofs and conflicts shown in small tables anyone can check by hand. |
| What holds it back | The workbook invites revised costs, but its highest-charge limits go wrong away from Revision C, and only a check cell turning to "No" signals it. | The workbook invites revised costs, but its highest-charge limits use formulas fixed to Revision C, and the message does not warn of this. | The workbook's highest-charge limits are wrong when costs move well away from Revision C, and the covering message does not say so. |
| Why this grade | Every Revision C limit and the overrun ceiling I recomputed was right. The proofs are careful, the answers come first in plain words, and unclear wording is flagged. The workbook flaw affects only later revisions. | All six questions are answered correctly for the current cost table, in plain words first and then with full proofs. The faults affect later cost revisions or side remarks, not the results the Committee will use. | Every question is answered correctly for the current cost table, in plain words first and then proved. It also catches wording problems the lawyer needs to settle. The workbook flaw affects only later cost revisions, and a check there flags it. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Table 6 inputs in the workbook against the Engineer's file, all 31 schemes, both phases: all match
- Shapley charges recomputed for Phase 1, Phase 2 and the total: match Schedules 2, 5 and 6; the only group overcharged is PWDT, by 1,159.33
- Ceiling solved by linear program: 72,915, a rise of 1,185 or 1.65 percent: matches
- Lowest and highest charges for the group test and for all of Package 3 solved by linear program under Revision C: all 20 limits match
- Equal Margin solved independently by iterated linear programs for the combined table, Phase 1 and Phase 2: matches
- Appendix A, every figure and overcharge mark recomputed: no errors
- Exhibits 1, 2 and 3: features, bounds (10,410 and 10,290), passing divisions and the 3 percent claim hold
- Proofs of Lemmas 1 and 2 and Theorems 1 to 5, and Schedule 9: no gap found; the cited references look correct from memory
- Page images of the note that I viewed (pages 1 to 14) are legible, and Figure 1 agrees with Schedule 3
- Workbook recalculated in LibreOffice with the five-town cost set to 70,500, 72,500 and 73,000: ceiling, Package 1, Package 2 and Equal Margin update correctly; the lowest and highest charges do not
- Upper limit on the five-town cost under feature (b) recomputed by phase: 74,350, not 74,420

Inspector 2:

- Compared all Table 6 costs and flows in the workbook with the Engineer's file and letter: they match.
- Recomputed the uniform rate, Shapley value (combined and by phase), per-capita prenucleolus (combined and by phase) and Scaled Ceiling independently: all of Schedules 2, 5 and 6 agree.
- Solved linear programs for the ceiling (72,915) and for both pairs of lowest and highest charges in Schedule 3: all 20 limits agree.
- Checked features (a) and (b) for Revision C by phase and in total, and for Exhibits 3a and 3b: they hold. The Exhibit 3 bounds of 10,410 and 10,290 are right and both tables are passable.
- Worked through Exhibit 2 and Theorems 1 to 5: the arguments hold. Remark 2 contains a wrong figure.
- Recomputed every row of Appendices A and B: no differences.
- Checked the 1,291 rows on sheet Ceiling: all distinct, all weights positive and adding to 1 for every town.
- Recalculated the workbook with changed costs (five-town cost 73,500, and two four-town costs changed): the ceiling, the Package 1 and 2 charges and the Equal Margin check behave as stated. Scaled Ceiling does not follow the note once the cost is above the ceiling.
- Checked the bound that feature (b) puts on the five-town cost, by phase and in total: the note's 74,420 ignores the Phase 2 limit.
- Read the note's page images for legibility and checked the references from knowledge: no faults found.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Figures are in \$ thousands, order Penhallow, Carrick, Wexham, Dunmere, Tilsbury; c(N)=71,730. Package 1 {P1,P8}: always satisfiable, unique rule x\_i=c(N)\*q\_i/5.30, i.e. about \$13.53 per gpd: 32,481.5 / 14,887.4 / 11,503.9 / 8,120.4 / 4,736.9. It fails the group test on Table 6: Penhallow alone is charged 4,031.5 above its stand-alone 28,450 (six other groups also fail).
   - The work **agrees**
2. Package 2 {P1,P2,P3,P4}: always satisfiable, unique rule, the Shapley value: 25,654.8 / 14,650.7 / 13,005.7 / 10,518.2 / 7,900.7 (exact 153929/6, 43952/3, 39017/3, 63109/6, 23702/3). Uniqueness must hold on the class of tables allowed (monotone, subadditive), e.g. via the cost games c\_T(S)=1 if S meets T, which lie in the class. It fails P5 on Table 6 for one group only: Penhallow+Wexham+Dunmere+Tilsbury pay 57,079.3 against 55,920 (S-29), an excess of 1,159.3.
   - The work **agrees**
3. Package 3 {P1,P2,P5,P6}: can be met exactly for tables with a nonempty core (Bondareva-Shapley balancedness); features (a) and (b) alone do not guarantee this. Table 6 qualifies. The rule is not unique. Group-test ranges: Penhallow 24,720-28,450; Carrick 15,810-18,180; Wexham 10,440-14,830; Dunmere 7,610-11,940; Tilsbury 6,630-9,000. A rule that meets the whole package for every such table is the per-capita (pre)nucleolus: 26,434.7 / 16,758.0 / 11,924.7 / 9,034.7 / 7,578.0 (exact 79304/3, 16758, 35774/3, 27104/3, 7578); an overrun d adds d/5 to each charge. Another provably valid rule is acceptable. The ordinary nucleolus is known to fail the overrun principle in general (Megiddo), so it needs justification if used.
   - The work **agrees**
4. Package 4 {P1-P5}: impossible. Table 6 itself is the hand check: P1-P4 force the Shapley value, which breaks P5 for S-29 although the core is nonempty. Giving up P4 works (per-capita nucleolus) and giving up P5 works (Shapley value). Giving up P3 does not help, because P1+P5 imply P3: x\_i&lt;=c(i) and x\_i>=c(N)-c(N-i)=c(i).
   - The work **agrees**
5. Package 4, giving up P2 does not help either: P1+P4+P5 already conflict for five towns. One proof: four allowed tables, each with a single core point, where table A + table B = table C + table D but the core points sum to (20,20,20,20,20) and (21,19,20,20,20). Writing s for cost above an additive table, s(N)=0: A has s=1 on {1,3,4,5}, 0 on other groups of 3 or 4, and on groups of 1-2 s=2 if it contains 1 not 2, else 1, over 10 per town; B has s=1 on 3-groups containing 1 not 2, 0 on other groups of 3 or 4, 1 on groups of 1-2, over 10 per town; C is A with towns 1 and 2 swapped in s, over (11,9,10,10,10); D is B with 1 and 2 swapped in s, over 10 per town. Verified by linear programming.
   - The work **agrees**
6. Package 5 {P1,P2,P5,P7}: impossible for five towns, even restricted to tables that pass the group test (Young 1985). Example as costs c(S)=12|S|-v(S), v the monotone cover of v(35)=3, v(123)=3, v(134)=v(245)=v(1245)=9, v(12345)=11: unique core point (12,11,10,5,11). With v(1245)=v(12345)=12 instead, the unique core point is (9,12,12,6,9). Going from the second table to the first, only the costs of groups 1245 (36 to 39) and 12345 (48 to 49) rise, both containing towns 2 and 4, yet their charges fall 12 to 11 and 6 to 5. Giving up P5 works (Shapley value); giving up P7 works (per-capita nucleolus); giving up P2 does not help, since the example never uses it.
   - The work **agrees**
7. Rules against principles. Uniform rate: meets P1, P4, P6, P7, P8; fails P2, P3, P5. Shapley value: meets P1, P2, P3, P4, P6, P7; fails P5, P8. Per-capita nucleolus (on tables with a nonempty core): meets P1, P2, P3, P5, P6; fails P4, P7, P8. P4 failure is visible on Table 6: charges computed by phase sum to 26,627 / 16,452 / 12,077 / 9,302 / 7,272, not the charges on the total.
   - The work **agrees**
8. Headroom: the five-town cost can rise by 1,185 (about \$1.19 million, 1.65%) to 72,915 before no division passes the group test. Certificate with weights 1/2: (S-26 + S-12 + S-29)/2 = (65,100+24,810+55,920)/2 = 72,915. At that cost a passing division exists, e.g. the per-capita nucleolus plus 237 each.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
