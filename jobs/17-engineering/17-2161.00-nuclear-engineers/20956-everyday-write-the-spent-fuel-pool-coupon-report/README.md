# Write the spent fuel pool coupon report

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Nuclear Engineers](../README.md) › everyday assignment for O\*NET task 20956

> **O\*NET task:** Prepare technical reports of findings or recommendations, based on synthesized analyses of test results.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Reduce the lab and neutron beam data on three absorber coupons from a nuclear plant's spent fuel pool program and write the technical report for the plant. |
|:---|:---|
| Employer (invented) | Kettle Brook Nuclear Testing LLC, Worcester, MA |
| To hand over | Technical report in Word and supporting calculation workbook in Excel |
| Time a person needs from scratch | **30 hours** (three estimates: 28, 30, 30) |
| Left for a person after the AI | **25 minutes**, so 98.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 20 minutes, 25 minutes, 35 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Agnieszka Russell <arussell@kettlebrooknuclear.com>  
> **To:** Lauren Singh <lsingh@kettlebrooknuclear.com>  
> **Cc:** Jason Austin; Frank Payne  
> **Date:** Monday, January 12, 2026, 8:14 AM  
> **Subject:** Carver Neck coupon report, KB-R-26-002
>
> Lauren,
>
> Testing is finished on the Carver Neck 1 spent fuel pool coupons (job KB-25-031) and you have the report. I need KB-R-26-002, Rev. 0, ready for independent review by end of day Thursday. It goes to Evelyn Gilbert in Reactor Engineering at Carver Neck on the 23rd.
>
> Write it to section 5 of their spec, CN-TS-SFP-044. Evelyn's group reads the results against the acceptance criteria first, so put those up front. They will use our conclusions to decide what they do about the racks, so be definite about what the data shows and what it doesn't.
>
> What you have:
>
> - their spec
> - the 1999 pre-characterization records for CN-06, CN-09 and the archive coupon CN-12
> - Jason's lab workbook (raw readings, nothing reduced yet)
> - the beam run log from Nashoba, 12 and 13 November
> - Jason's blister maps, which go in as figures
> - sections 6 and 7 of our 2019 report, for the trend
>
> Photos are going to Evelyn separately, so don't wait for them or leave space.
>
> Send me two files:
>
> 1. The report, in Word.
> 2. The calculation workbook behind it, in Excel with live formulas, so Frank can check the areal density calibration and the corrosion rates without rebuilding them.
>
> You are preparer, Frank is independent reviewer, I approve. Leave the signatures and dates blank.
>
> Agnieszka
>
> Agnieszka Russell  
> Principal Engineer  
> Kettle Brook Nuclear Testing LLC, Worcester, MA

Files that came with it ([all of them as text](inputs-as-text.md)):

- [1999\_Precharacterization\_CN-06\_CN-09\_CN-12.pdf](inputs/1999_Precharacterization_CN-06_CN-09_CN-12.pdf) · PDF, 8 KB
- [CN-TS-SFP-044\_Rev2\_Coupon\_Testing\_Spec.pdf](inputs/CN-TS-SFP-044_Rev2_Coupon_Testing_Spec.pdf) · PDF, 9 KB
- [KB-25-031\_Beam\_Runs\_2025-11-12\_13.csv](inputs/KB-25-031_Beam_Runs_2025-11-12_13.csv) · CSV table, 3 KB
- [KB-25-031\_Blister\_Map\_CN-06.png](inputs/KB-25-031_Blister_Map_CN-06.png) · picture, 102 KB
- [KB-25-031\_Blister\_Map\_CN-09.png](inputs/KB-25-031_Blister_Map_CN-09.png) · picture, 139 KB
- [KB-25-031\_Lab\_Data.xlsx](inputs/KB-25-031_Lab_Data.xlsx) · Excel workbook, 13 KB
- [KB-R-19-014\_Sections\_6-7.pdf](inputs/KB-R-19-014_Sections_6-7.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [KB-R-26-002\_Rev0\_Calculations.xlsx](output/KB-R-26-002_Rev0_Calculations.xlsx) · Excel workbook, 65 KB
- [KB-R-26-002\_Rev0\_Report.docx](output/KB-R-26-002_Rev0_Report.docx) · Word document, 589 KB

KB-R-26-002\_Rev0\_Report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="KB-R-26-002_Rev0_Report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="KB-R-26-002_Rev0_Report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Agnieszka,
>
> KB-R-26-002, Rev. 0, is ready for Frank to review, with the calculation workbook behind it. Signatures and dates are blank.
>
> **CN-09 is outside AC-3.** Its thickness at position B is up 12.2% against the 10% limit, because of a blister. CN-06 is within all three criteria.
>
> | | CN-06 | CN-09 |
> |---|---|---|
> | AC-1, average areal density change | −0.3% ± 1.8%, within | −0.6% ± 1.8%, within |
> | AC-2, lowest position less uncertainty (g/cm²) | 0.0219, within | 0.0216, within |
> | AC-3, largest thickness increase | +2.4%, within | **+12.2%, outside** |
> | Corrosion rate (mil/yr) | 0.0078 | 0.0091 |
>
> **Please look at these before you approve:**
>
> - **Largest blister:** F2 on CN-09 is 0.0240 in high and lies between template positions, so AC-3 never tests it. I calculate about +33% there. The summary says so and asks Carver Neck to disposition it with the AC-3 result.
> - **Racks:** The report says the data supports the 0.0200 g/cm² in their criticality analysis. It does not show that the analysis covers blistering, which matters most in the Region 1 water gap. We give no keff estimate.
> - **Next withdrawal:** I recommend CN-10 and CN-11 by 30 September 2028. The date is my judgment from the blister trend. The choice of coupons is arbitrary, because we have no dose or plate records for the five still in the pool.
> - **Advance notice:** You may want to call Evelyn about the AC-3 result before the 23rd.
>
> **For Frank to check:**
>
> - **Calibration:** I used a quadratic fit. A straight line misses the standards by up to 4.6% and reads the archive coupon 1.7% high. The quadratic returns it to its 1999 average within 0.02%.
> - **Uncertainty:** I treated the standards' 0.6% as common to all five, so averaging does not reduce it.
> - **Run 21:** It was aborted and is excluded. Run 22 replaces it.
> - **Corrosion rates:** The blank loss is scaled by area, and weight loss is taken from the 1999 weight. The coupons were dried only overnight after cleaning, so the rates could read slightly low. The report says this.
>
> In Word, right-click the contents list and update it before issue, in case the page numbers shift.
>
> Files are in output/:
> - KB-R-26-002_Rev0_Report.docx
> - KB-R-26-002_Rev0_Calculations.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 1 | 1 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The failed result is stated up front, the figures trace to the raw readings, and the workbook recalculates. Two loose explanations of tiny thickness differences change no result, conclusion or recommendation, so it can go to review.
- **Nothing** (counts). The failed result is stated up front, the calculations trace to the raw readings, and everything the customer's specification asks for is there. Two loose sentences about tiny blister-height differences change no result, conclusion or recommendation.
- **Nothing**. The report follows the customer's specification, puts the failed result first and has a live workbook behind it. Two explanations of blister thickness are slightly loose, but no result, conclusion or recommendation changes.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The report says the 0.0092 in thickening at position B on coupon CN-09 is the blister (0.0088 in) plus oxide film (0.0006 in). Those add to 0.0094 in. It should say they agree within gauge tolerance; the failed result stands. *(wording)*
2. On coupon CN-06, the report says blister F1 accounts for the rest of the thickening at position C, about 0.0013 in. Its own table lists that blister as 0.0021 in high. The mismatch exceeds gauge tolerance and is not mentioned. *(reasoning or advice)*

The verdict: The report and workbook are sound: boron is intact, coupon CN-09 fails the thickness limit because of a blister, and the larger untested blister is clearly flagged. The only faults are two small mismatches between blister heights and thickness readings, which change no conclusion.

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
| What it does best | It states the one failed criterion up front and warns that a much larger blister sits where the acceptance test never looks. | It reports the failed thickness result up front and flags that a much larger blister falls outside the test positions and escapes the criterion. | States the CN-09 thickness failure up front and flags the larger blister F2 that the acceptance test misses, without overclaiming on reactor safety margin. |
| What holds it back | Two sentences explaining thickening at blisters do not match the report's own blister heights, which the reviewer would have to correct. | Two explanations of thickening at blisters do not quite add up against its own tables, and the CN-06 mismatch goes unmentioned. | Two explanations of blister height plus oxide film do not add up to the measured thickening, and the report does not say so. |
| Why this grade | The results are right, every required section is there, and the workbook recalculates live. It tells the plant clearly what the data proves and what it does not. The two small wording slips change no result. | Every section the customer's specification requires is there, the key numbers hold up, and the workbook is live and checkable. It says plainly what the data does and does not prove about the racks. The slips change no result. | The boron, thickness and corrosion results check out against the raw data, every required section is there, and the workbook is live and traceable. Its advice on blisters is sharper than usual. The two slips change no result. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The pass and fail results are right, the failed coupon is stated up front, and the workbook is live. The corrosion ranking and blister remark are slightly overconfident, but the drying caveat is disclosed and no decision changes.
- **Nothing** (the middle answer). The test results, the failed limit and the advice on the racks are right and traceable. The corrosion rate has no limit and its drying caveat is stated. The small blister mismatch changes no result or decision.
- **Nothing**. The failed thickness limit, intact boron and rack advice are right and prominent, and the calculations are live. The drying caveat is in the discussion. The unexplained small-blister mismatch changes no result or decision. It can go to review.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Reword the summary, coupon comparison and conclusions, plus notes by the rate tables, to call both rates possible underestimates and say leftover water could change CN-09's ranking.
- **25 minutes** (counts). Call both corrosion rates possible underestimates because of the short drying, and qualify the "below all earlier coupons" claim in the summary, matching the results, trend, conclusion and workbook notes.
- **35 minutes**. Call both rates possible underestimates, and say CN-09's ranking below the 2019 coupon is unproven, in the summary, results, trend section, conclusions, workbook notes and cover message.

### Confirmed mistakes

Mistakes that matter:

1. The summary says both coupons corroded more slowly than every earlier coupon. They were only dried overnight after cleaning, and 0.04 g of leftover water would put CN-09 above the 2019 coupon. The rates should be called possible underestimates and the ranking qualified. *(reasoning or advice)*

Slips that would do no harm:

1. The report says blister heights and thickness readings agree, so drying changed nothing, but cites only one matching blister. On CN-06, blister F1 should add about 3.5% by the same method, yet 2.4% was measured. That mismatch is not disclosed. *(reasoning or advice)*

The verdict: The report and workbook are sound: the boron results, the failed thickness limit on CN-09, the larger untested blister and the rack advice all check out. The main fault is an overconfident claim that corrosion was slower than on every earlier coupon.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It leads with the failed thickness criterion and flags a much larger blister that the criterion never tests, with correct, traceable calculations behind both. | It puts the failed thickness criterion first and flags a much larger blister that the acceptance test never measures, with clear limits on what is proven. | It puts the failed thickness result first, then flags a larger blister the criterion never tests and says plainly what the data cannot show. |
| What holds it back | The summary ranks corrosion rates below all earlier coupons without the incomplete-drying caveat, which appears only later in the discussion. | The summary ranks corrosion below all earlier coupons without warning there that short drying after cleaning could make the rates read low. | The summary ranks corrosion rates below all earlier coupons without saying short drying may make them read low; that caveat sits only in the discussion. |
| Why this grade | Every required section is present, the key results are right and up front, and the workbook is live and checkable. The overstated corrosion ranking affects no acceptance limit and is partly disclosed in the discussion. | The key results are right, traceable and stated up front, with sound advice for the racks. The overstated corrosion ranking has no acceptance limit, and the drying caveat appears later in the report and in the message. | All three pass/fail results are right and up front, every required section is there, and the workbook is live and checkable. The overconfident corrosion ranking concerns a property with no limit and changes no decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Areal density recalculated from the 53-run beam log (pooled background, monitor normalization, run 21 excluded, quadratic in ln T): CN-06 0.02240, CN-09 0.02224, CN-12 0.02254 g/cm2. All position values match the report.
- Straight-line alternative: residuals about -4.6% to +2.3% on averaged runs, and CN-12 reads 1.65% high. This supports the report's choice of a quadratic.
- AC-1, AC-2 and AC-3 checked against spec section 4: CN-06 is within all three. CN-09 is within AC-1 and AC-2 and outside AC-3 at position B (+12.2%). The report is correct.
- Corrosion arithmetic recalculated (1999 weight, area-scaled blank, faces plus edges, 26.24 years, 2.71 g/cm3): 0.00775 and 0.00908 mil/yr. The arithmetic matches.
- Post-cleaning drying compared with the October drying curve: the overnight dry is not shown to be enough, and the retained-water error could be large. See the mistake reported.
- Blister geometry (beam overlap, distances, face coverage, cap volume, +33% at F2, +15% at B2) recalculated by hand. It matches.
- Trend table checked against KB-R-19-014 Table 6-1 and the spec dose table: transcribed correctly, and the earlier rates reproduce.
- Exposure dates, pool chemistry ranges, equipment calibration dates, standards and 1999 values checked against the inputs: no errors found.
- All items in spec section 5, a to i, are present. Signatures and dates are blank, both blister maps are included, and no space is left for photos.
- Report page images checked up to page 14: contents page numbers, captions, figures and plots are legible and consistent with the text. Pages 15 to 18 had no images; their tables were read as text.
- Workbook formulas on the Summary, Inputs, Beam\_Runs, Calibration and Areal\_Density sheets read and traced: live and correctly linked. An independent full recalculation of the file could not be run.

Inspector 2:

- Reduced all 53 beam runs independently (pooled background, monitor normalisation, quadratic fit): coupon averages 0.02240, 0.02224 and 0.02254 g/cm2, changes -0.34%, -0.63% and +0.02%. These match the report.
- Checked AC-1, AC-2 and AC-3 at every position: CN-06 is within all three. CN-09 is outside AC-3 only, +12.2% at B. This matches the report.
- Recalculated the uncertainty budget (counting, 0.6% standards, fit residual): U is about 0.00028 g/cm2 and the uncertainty of the change is 1.8%. Both match.
- Recalculated corrosion from the 1999 weight less the cleaned weight, with the blank scaled by area: 0.00775 and 0.00908 mil/yr. Both match, and the earlier coupons' rates reproduce on the same basis.
- Recalculated apparent density, time in pool, surface area, blister coverage, beam overlap and keff margins: all match.
- Compared transcribed 1999 data, lab data, beam log, pool chemistry, M&TE dates and the 2019 trend table with the inputs: no errors found.
- Recalculated the workbook in LibreOffice: every numeric cell matches its stored value, there are no error cells, and the formulas are live.
- Checked spec section 5 items a to i, the signature block with blank signatures and dates, the figures, the trend plots and the contents page numbers: all present and correct.
- Compared the blister-height calculation with the micrometer at all three blistered positions: it agrees at CN-09 B, is roughly consistent at CN-09 D, and does not agree at CN-06 C.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. AC-1 is met. Average B-10 areal density: CN-06 about 0.0224 g/cm2 against 0.02248 in 1999 (about -0.3%); CN-09 about 0.0222 against 0.02238 (about -0.6%). From background-subtracted, monitor-normalized rates and a curved (quadratic in log rate) fit to standards S1-S5. Other reasonable curved fits shift results by about 0.2%. No loss is resolved within uncertainty.
   - The work **agrees**
2. Archive coupon CN-12 measures about 0.0225 g/cm2 against 0.02254 in 1999 (about 0.0%), so the 1999 and 2025 measurements agree. A straight-line fit of log rate leaves standards residuals up to about 4.6% and biases the coupons about 1.7% high.
   - The work **agrees**
3. AC-2 is met. The lowest single position is CN-09 position D, about 0.0219 g/cm2. With a k=2 uncertainty of roughly 0.0002 to 0.0004 it stays above 0.0200 (about 0.0215 or higher).
   - The work **agrees**
4. AC-3 is NOT met for CN-09 at position B: 0.0757 in to 0.0849 in, +12.2% against the 10% limit, on blister F1. Every other position passes: CN-09 D +3.7%, CN-06 largest +2.4% at C. Areal density at B is unchanged within uncertainty (about -1%).
   - The work **agrees**
5. The largest blister, CN-09 F2 (1.60 in diameter, 0.0240 in high), is away from the template positions, so AC-3 does not capture it. Its height is about 32% of plate thickness. Blisters cover about 6.1% of the CN-09 front face and 2.0% of the back.
   - The work **agrees**
6. Corrosion rate over 9,583 days (26.2 years): CN-06 net loss 0.886 g, about 0.0077 mil/yr; CN-09 net loss 1.038 g, about 0.0091 mil/yr. Blank correction is about 0.041 g per coupon, scaled by area (98.1 in2 against 12.625 in2). The average rate continues to fall from 0.0253 mil/yr in 2004.
   - The work **agrees**
7. Apparent density change using 96 h dry weight: CN-06 2.486 to 2.464 g/cm3 (-0.9%); CN-09 2.487 to 2.405 (-3.3%), caused by blister volume and not by loss of material; CN-12 unchanged.
   - The work **agrees**
8. Meaning for the racks: neutron absorption is intact, but blistering has grown since 2014. It matters most in Region 1, where blisters displace flux-trap water and the analysis of record does not model them; Region 2 has no water gap. The report should refer the AC-3 result to the Owner for evaluation and name the next withdrawal from CN-02, 07, 08, 10 and 11, no later than September 2035 and reasonably sooner.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
