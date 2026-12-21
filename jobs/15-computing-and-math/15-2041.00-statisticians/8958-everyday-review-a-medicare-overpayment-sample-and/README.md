# Review a Medicare overpayment sample and extrapolation

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Statisticians](../README.md) › everyday assignment for O\*NET task 8958

> **O\*NET task:** Evaluate the statistical methods and procedures used to obtain data to ensure validity, applicability, efficiency, and accuracy.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check how a Medicare contractor sampled 90 home health claims and projected an overpayment, then report what holds up and the corrected amount. |
|:---|:---|
| Employer (invented) | Rio Norte Statistical Consulting, El Paso, TX |
| To hand over | Word report and supporting Excel workbook |
| Time a person needs from scratch | **26 hours** (three estimates: 24, 26, 27) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Judith Howard  
> **To:** Ann Ryan  
> **Date:** Wednesday, January 14, 2026, 11:52 AM  
> **Subject:** Valle Alto extrapolation review, need by Tuesday
>
> Ann,
>
> Between calls so this is quick. Dwight Goldberg at Castner Health Law has a home health client, Valle Alto, looking at a \$1,278,308 extrapolated demand. Trinity Basin (TBIP) did the sampling and the math. We're doing the statistical review and you have it.
>
> Dwight's email is in the folder with TBIP's whole production: methodology, universe, sampling frame, sample findings, program output. His email has the three questions he wants answered, so work from that.
>
> Usual job. Check the universe, the frame, the strata and the draw, rerun their estimate from the claim data, and tell him what holds up and what doesn't. Where something is wrong, give him the dollar effect and our corrected number.
>
> I need two things:
>
> 1. The report to Dwight, in Word. It goes out under my signature as an exhibit, so write it finished, not as notes to me. Six to eight pages should do it, tables included.
> 2. The supporting workbook, in Excel. Live formulas in the estimate please, he'll want it rerun when claims get reversed.
>
> Remember the MAC people will read this, and TBIP's statistician will too. Don't oversell anything. If a point is small, say it's small.
>
> I'd like both by end of day Tuesday the 20th so I can read them that night and get them to Dwight Wednesday. I'm in Las Cruces all day tomorrow and mostly unreachable.
>
> Thanks,  
> Judith
>
> Judith Howard  
> Principal, Rio Norte Statistical Consulting  
> El Paso, TX

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Goldberg\_email\_2026-01-12.eml](inputs/Goldberg_email_2026-01-12.eml) · email, 2 KB
- [HH-25-0417\_extrapolation\_listing.txt](inputs/HH-25-0417_extrapolation_listing.txt) · text, 2 KB
- [HH-25-0417\_sample\_findings.xlsx](inputs/HH-25-0417_sample_findings.xlsx) · Excel workbook, 17 KB
- [HH-25-0417\_sampling\_frame.xlsx](inputs/HH-25-0417_sampling_frame.xlsx) · Excel workbook, 193 KB
- [HH-25-0417\_sampling\_methodology.pdf](inputs/HH-25-0417_sampling_methodology.pdf) · PDF, 8 KB
- [HH-25-0417\_universe.csv](inputs/HH-25-0417_universe.csv) · CSV table, 231 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Valle\_Alto\_HH-25-0417\_statistical\_review.docx](output/Valle_Alto_HH-25-0417_statistical_review.docx) · Word document, 46 KB
- [Valle\_Alto\_HH-25-0417\_workbook.xlsx](output/Valle_Alto_HH-25-0417_workbook.xlsx) · Excel workbook, 653 KB

Valle\_Alto\_HH-25-0417\_statistical\_review.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Valle_Alto_HH-25-0417_statistical_review.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Valle_Alto_HH-25-0417_statistical_review.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Judith,
>
> The report to Dwight (seven pages, Word) and the supporting workbook (Excel) are ready for you to read. **Our corrected figure is \$1,202,369, which is \$75,940 (5.9 percent) below the demand.** The sample itself holds up, and the report says so.
>
> **Dwight's three questions**
> 1. **Sample:** It is a proper probability sample. The universe, frame and strata all check. I regenerated TBIP's random numbers from its seed, and they reproduce every selection.
> 2. **Calculation:** I reproduced the \$1,278,308.41 to the cent, then corrected two things:
>
> | Correction | Effect on demand |
> |---|---|
> | TBIP multiplied by 2,890 claims, but the frame has 2,787. The extra 103 are the claims it had removed as already reviewed by the MAC. | -\$44,531 |
> | Three underpaid claims were entered as zero instead of negative. | -\$31,409 |
>
> 3. **Other points:** Precision and documentation are small points, and the report says that.
>
> **Your call before it goes out: the two cancelled claims.** Valle Alto cancelled and refunded sampled claims 2-09 and 2-22 after records were requested, and TBIP substituted the next two in random order.
> - **If the cancellations were routine:** the figure drops to \$1,138,889.
> - **If they were cancelled because they were sampled:** it rises to \$1,274,415, before credit for the \$3,091 refunded.
> - **What I did:** the file doesn't say why they were cancelled, so I kept TBIP's treatment and showed both outcomes. The higher number would be in an exhibit the MAC reads, so you may prefer to raise it with Dwight privately first.
> - **What would settle it:** Maria Simpson's list of all frame claims cancelled since March 3, 2025, with dates and reasons.
>
> **Please check before signing**
> - **Manual citations:** I had no access to the Program Integrity Manual. The report paraphrases chapter 8, section 8.4, from memory. Check three points against the current text: underpayments counted as negatives (cited to 8.4.5), missing records treated as overpayments, and the one-sided 90 percent lower limit.
> - **Date and signature:** I dated the report Wednesday, January 21, and left the signature line blank. No CV is attached.
> - **Demand letter:** It wasn't in the folder. The amount and date come from Dwight's email.
>
> **Reruns:** Dwight changes the yellow column on the Claims sheet and the result updates; I tested this with sample reversals. Reversing one full denial in stratum 2 lowers the figure by \$59,000 to \$77,000, about as much as both corrections together, so his clinical appeals may matter more than our points.
>
> Ann
>
> Files are in output/:
> - Valle_Alto_HH-25-0417_statistical_review.docx
> - Valle_Alto_HH-25-0417_workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Recalculating from the original claim files gave the same figures throughout. The report answers all three of the lawyer's questions plainly and fairly, and the spreadsheet updates correctly when a claim is changed. It is ready to sign.
- **Nothing** (counts). All three of the lawyer's questions are answered plainly, with a corrected figure and the dollar effect of each error. The spreadsheet updated properly when I reversed a claim. The report is finished and only needs signing.
- **Nothing**. The corrected figure holds up when recalculated, all three of the lawyer's questions are answered plainly and fairly, and the spreadsheet updates correctly when claims are reversed. The report is finished and ready to sign.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The report answers all three questions plainly, corrects the demand to \$1,202,369 with each error priced, and is candid about the unresolved cancelled claims. Its figures match the source files, the workbook updates correctly when claims are reversed, and no real mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It finds both real errors, prices each one, reproduces the demand and the random draw exactly, and plainly says what the contractor did right. | It reproduces the contractor's draw and estimate to the cent, then prices two real errors separately and gives a corrected figure of \$1,202,369. | It finds both real errors in the demand, prices each one, reproduces the random draw exactly, and gives a corrected figure that reruns live. |
| What holds it back | The cancelled-claims discussion stays unresolved and puts a higher alternative figure into a client exhibit without first flagging that choice to Judith. | The cancelled-claims question stays open, and the client's own report volunteers a higher alternative figure that the other side could quote. | The cancelled-claims discussion is dense for lay readers, and it volunteers a higher alternative figure in an exhibit filed for the provider. |
| Why this grade | The corrected figure is right and traceable, all three of the lawyer's questions are answered up front in plain language, small points are called small, and the spreadsheet updates correctly when a claim is reversed. | All three of the lawyer's questions get plain, correct answers with dollar effects and honest weights. The workbook updated properly when I reversed a claim. Few professionals would check this thoroughly and still write it this clearly. | It answers all three of the lawyer's questions with correct numbers, credits what the contractor did properly and ranks points by weight. The spreadsheet updated correctly when I reversed a claim. Few professionals would be this complete. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Rerunning the figures from the original claim data gave the same corrected amount, dollar effects and random selection. The workbook updates when a claim changes, and the report is clear, balanced and ready to sign.
- **Nothing** (counts). Rerunning the sample selection and estimate from the claim data gave the same figures. The report answers all three questions plainly and fairly, and the spreadsheet updates correctly when claims are reversed. It is ready to sign.
- **Nothing**. The demand, both corrections and the random draw recompute correctly from the claim data. The spreadsheet updates properly when a claim is reversed. The report answers all three questions plainly and is ready to sign.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The report answers all three questions correctly and plainly. It confirms the sample, corrects the demand to \$1,202,369 with each error priced, and is open about the unsettled cancelled claims. The workbook reruns properly when a claim changes, and I found nothing wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It reproduces the contractor's sample and demand to the cent, then isolates two real errors with a correct dollar effect for each. | It reproduces the contractor's draw and demand to the cent, then isolates two real errors with separate dollar effects and a corrected \$1,202,369. | It reproduces the contractor's figure to the cent, finds both real errors, prices each one, and plainly credits what was done properly. |
| What holds it back | Medicare manual points are paraphrased from memory, so Judith must check those citations before signing. | Manual citations were paraphrased from memory and need checking before signature, and the exhibit openly prints a less favorable \$1,274,415 scenario. | Manual citations come from memory and need checking, and the client's exhibit volunteers a higher alternative figure, though the cover message flags both. |
| Why this grade | My recalculation matched its main figures, and the spreadsheet updates correctly when a claim is reversed. The report answers all three questions plainly, credits what was done properly, and handles the cancelled claims honestly. | It answers all three of the lawyer's questions with correct, checkable numbers, credits what the contractor did right, keeps small points small, and supplies a spreadsheet that updates when claims are reversed. Only the manual citations need checking. | All three of the lawyer's questions are answered with correct, traceable numbers in plain language. The spreadsheet updates when claims are reversed, small points are called small, and the open issue is raised honestly before signing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Universe to frame rebuilt from the CSV: 2,960 less 70 zero-paid less 103 TPE = 2,787 claims, \$4,311,008.36. Same claims and order as TBIP's frame, no duplicates, no dates out of period. Matches the report.
- Strata: every frame claim is in the right stratum, and the cumulative root-frequency rule gives \$1,300 and \$2,000. Matches.
- RANUNI sequence regenerated from seed 81425: all 2,787 random numbers match to nine decimals, and the 90 selections plus alternates 2-31 and 2-32 are reproduced.
- TBIP's estimate recomputed: \$1,580,696.67 point, \$235,945.90 standard error, \$1,278,308.41 lower limit. Matches.
- Claim-count correction: stratum excess 34/50/19 equals the paid TPE claims, effect -\$44,531. Matches.
- Underpayment correction (2-06, 2-21, 3-24): -\$31,409 after the count fix, -\$32,516 alone; corrected lower limit \$1,202,368.83. Matches.
- Cancelled-claim alternatives recomputed: \$1,138,889 at \$0 and \$1,274,415 as overpaid in full. Matches.
- Side figures recomputed: 25.3% precision, 56.6 degrees of freedom, Student t effect -\$3,481, optimal allocation about 7%, stratum 2 variance share two thirds. All match.
- Coverage simulation rerun independently with 50,000 samples: 90.6% against the reported 90.7%.
- Single-claim reversal effects recomputed for all 39 overpaid claims: they match column N of the Claims sheet and the ranges quoted in section 6 and the message.
- Workbook recalculated in LibreOffice with one reversal, three changes together, a reversal of 2-31, and 92 cancelled claims entered: the results agree with independent code in each case.
- Workbook formulas traced from Claims to Basis to Estimate to Summary: ranges are correct, no error values, and the as-issued sheets stay fixed when claims change.
- Report pages viewed: seven pages, tables legible, no overlaps, all three of Goldberg's questions answered, names, dates and amounts agree with the inputs.
- Message checked against the files: its figures agree, and it discloses that the Manual citations are unverified, the demand letter was not seen, and the signature line is blank.

Inspector 2:

- Rebuilt the frame from the universe: 2,960 less 70 less 103 = 2,787 claims, \$4,311,008.36. Same claims, same order, no duplicates, no dates outside the period. Matches the report.
- Regenerated all 2,787 RANUNI numbers from seed 81425. All agree to nine decimals, and every sample ID, including alternates 2-31 and 2-32, matches its rank in the stratum.
- Rebuilt the Dalenius-Hodges boundaries: \$1,300 and \$2,000, as reported.
- Recomputed TBIP's estimate: \$1,580,696.67 point estimate, \$235,945.90 standard error, \$1,278,308.41 lower limit. All match.
- Recomputed both corrections: -\$44,531 for claim counts and -\$31,409 for underpayments, giving \$1,202,368.83. The stand-alone underpayment effect is -\$32,516. All match.
- Checked the overcount by stratum (34, 50, 19) against the paid TPE claims in the universe. It matches.
- Recomputed the cancelled-claim alternatives: \$1,138,889 at \$0 and \$1,274,415 as overpaid in full. Both match.
- Recomputed the side points: Student t -\$3,481 (56.6 df), precision 25.3%, stratum 2 variance share 66.6%, optimal allocation about 7% better. All match.
- Re-ran the 200,000-sample simulation independently: 90.6% coverage against 90.7% reported. Consistent.
- Recomputed the effect of reversing each claim alone. The quoted ranges for strata 1, 2 and 3, and for claim 1-25, are right.
- Changed three allowed amounts and entered 40 cancelled claims in the workbook, then recalculated. Summary gave \$998,418.60, equal to my independent figure, with no formula errors.
- Compared the Manual references with the current CMS chapter 8. Section 8.4.5 supports negative overpayments, missing records as overpayments, and the one-sided 90 percent lower limit.
- Viewed all seven report pages and the first 12 workbook page images. All are readable, nothing overlaps, and the tables agree with the text.
- Checked the brief: Word report of seven pages, live-formula workbook, all three of Dwight's questions answered, dollar effects given. Nothing missing.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The frame is sound: 2,960 universe claims less 70 with zero payment less 103 paid claims with prior TPE review = 2,787 claims, \$4,311,008.36. Records match the frame file exactly, no duplicates, and all claims fall in the right stratum (859 / 1,373 / 555 at boundaries \$1,300 and \$2,000).
   - The work **agrees**
2. It is a valid probability sample and the selection can be reproduced: RANDNO follows RANUNI (multiplier 397204094, modulus 2^31-1) from seed 81425 in DCN order, and the sample is the 30 lowest random numbers in each stratum, except that 2-09 and 2-22 were replaced by 2-31 and 2-32.
   - The work **agrees**
3. TBIP's arithmetic reproduces from its own inputs: point estimate \$1,580,696.67, SE \$235,945.90, one-sided 90% lower limit \$1,278,308.41. The estimator, the finite population correction and the choice of lower limit are standard.
   - The work **agrees**
4. The wrong stratum counts were used in the estimate. The listing has N = 893 / 1,423 / 574 (2,890, all paid claims, including the 103 removed for prior TPE review) instead of 859 / 1,373 / 555 (2,787). Using the frame counts gives point \$1,525,447.61 and lower limit \$1,233,777.62, a reduction of \$44,530.79.
   - The work **agrees**
5. Three underpaid claims were entered as zero: 2-06 (-\$198.26), 2-21 (-\$75.56), 3-24 (-\$800.18). CMS manual ch. 8 calls for underpayments to be counted as negative overpayments. After the count correction, this gives point \$1,498,112.45 and lower limit \$1,202,368.83, a further \$31,408.79.
   - The work **agrees**
6. The two selected claims that were cancelled and repaid should stay in the sample at zero overpayment, not be replaced (alternate 2-31 was a full denial of \$1,435.71; 2-32 had no finding). With all three corrections: point \$1,432,404.79, SE \$229,023.03, lower limit \$1,138,888.87. This step is \$63,479.96; total reduction is \$139,419.54 (10.9%). This is the most arguable of the three, so showing \$1,202,368.83 without it is also useful. Step sizes depend on the order applied.
   - The work **differs, and the work is right**: Cancellation reason is not in the file; it keeps \$1,202,369 and shows \$1,138,889 as an alternative.
7. Precision is modest but does not invalidate the sample: 90% two-sided relative precision is 24.55% as reported and about 26.3% as corrected. The lower limit already allows for it. No precision target or sample size calculation is documented, which is a documentation gap of limited weight.
   - The work **agrees**
8. Minor points: t with 87 df in place of z lowers the corrected limit only to about \$1,136,654; equal allocation is less efficient than Neyman (about 17 / 45 / 28, SE about \$212,900 against \$229,000) and gives almost no gain over a simple random sample (SE about \$228,400); sampled claims resemble the frame on paid amount (projected paid \$4,260,992 against actual \$4,311,008).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
