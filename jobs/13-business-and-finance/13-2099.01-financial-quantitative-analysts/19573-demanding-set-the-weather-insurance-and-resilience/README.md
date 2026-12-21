# Set the weather insurance and resilience plan

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial Quantitative Analysts](../README.md) › demanding assignment for O\*NET task 19573

> **O\*NET task:** Assess the potential impact of climate change on business financial issues, such as damage repairs, insurance costs, or potential disruptions of daily activities.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Estimate what wind, hail and flood cost a grain company now and in 2035, then recommend an insurance option and which protective projects to fund. |
|:---|:---|
| Employer (invented) | Loess Ridge Grain Company, Omaha, NE |
| To hand over | Word memo of up to four pages and Excel workbook |
| Time a person needs from scratch | **60 hours** (three estimates: 60, 60, 65) |
| Left for a person after the AI | **2 hours**, so 96.7% of a person's time is saved (three judges: 75 minutes, 2 hours, 2 hours 20 minutes) |
| Mistakes that matter | **5**, and 1 harmless slip |
| The AI worked for | 41 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket ENT-RISK-2026-0147**  
> **Opened by:** Rosemary Gilbert, Chief Financial Officer, Loess Ridge Grain Company  
> **Assigned to:** Enterprise Risk Analytics, quantitative analyst  
> **Opened:** Wednesday 9 September 2026  
> **Due:** Thursday 24 September 2026, 12:00  
> **For:** Finance Committee, 1 October 2026  
> **Priority:** High
>
> The Committee has to settle the property renewal and this year's resilience capital at one sitting. I need a single analysis that covers both.
>
> Work out what wind, hail and flood cost this company now and in the 2035 view. Cover damage repairs, insurance and lost operations at our 14 houses. Then tell the Committee what to do.
>
> The memo must answer these four questions:
>
> 1. What is our expected annual cost for 2026-27 and for 2035, split into damage, insurance and disruption, before and after insurance? What does a 1-in-100 year look like in each?
> 2. Which renewal option do we bind on 1 November 2026, and what do we plan to do at later renewals?
> 3. Which of the four resilience projects do we fund, and which do we turn down?
> 4. How much of the growth in our weather losses is climate? Duane wants 12% a year in the long range plan. I want a straight answer on that and on the floodwall. He will be in the room.
>
> Hand over:
>
> - **Memo to the Finance Committee, Word (.docx), four pages at most.** Put the recommendation first. The Committee are not modelers. Say what would change your recommendation.
> - **Excel workbook (.xlsx)** that supports every number in the memo. Grace Boudreaux's team has to be able to follow it from inputs to result and compare every alternative you considered. If you run part of the calculation in code, attach the script and put its outputs in the workbook.
>
> Use the Treasury planning basis (TR-26-118) for scenario, discounting and reporting. Where you depart from a figure or assumption in the files, say so and say why. I do not want to find out about it from the bank or the broker.
>
> Everything we have is attached. The broker, the bank and the modeling firm have said all they are going to say before the meeting, so state your assumptions and finish.
>
> R. Gilbert

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Credit\_agreement\_excerpt\_and\_certificate.pdf](inputs/Credit_agreement_excerpt_and_certificate.pdf) · PDF, 4 KB
- [Hazard\_change\_factors\_r5.2.xlsx](inputs/Hazard_change_factors_r5.2.xlsx) · Excel workbook, 10 KB
- [Hollis\_Breck\_resilience\_projects\_memo\_3.docx](inputs/Hollis_Breck_resilience_projects_memo_3.docx) · Word document, 37 KB
- [Kestrel\_event\_set\_delivery\_note.pdf](inputs/Kestrel_event_set_delivery_note.pdf) · PDF, 6 KB
- [Khoury\_weather\_losses\_and\_floodwall.eml](inputs/Khoury_weather_losses_and_floodwall.eml) · email, 1 KB
- [LRG\_event\_loss\_table\_2026Q3.csv](inputs/LRG_event_loss_table_2026Q3.csv) · CSV table, 348 KB
- [Loss\_run\_2009-2026.xlsx](inputs/Loss_run_2009-2026.xlsx) · Excel workbook, 17 KB
- [Renewal\_options\_letter\_EVRP.pdf](inputs/Renewal_options_letter_EVRP.pdf) · PDF, 5 KB
- [SOV\_2026-27\_draft\_v3.xlsx](inputs/SOV_2026-27_draft_v3.xlsx) · Excel workbook, 16 KB
- [Throughput\_and\_margin\_FY26.xlsx](inputs/Throughput_and_margin_FY26.xlsx) · Excel workbook, 12 KB
- [Treasury\_planning\_basis\_TR-26-118.docx](inputs/Treasury_planning_basis_TR-26-118.docx) · Word document, 37 KB
- [construction\_cost\_index.csv](inputs/construction_cost_index.csv) · CSV table, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Finance\_Committee\_memo.docx](output/Finance_Committee_memo.docx) · Word document, 114 KB
- [lrg\_cat\_model.py](output/lrg_cat_model.py) · Python code, 20 KB
- [LRG\_weather\_risk\_workbook.xlsx](output/LRG_weather_risk_workbook.xlsx) · Excel workbook, 3.2 MB

Finance\_Committee\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Finance_Committee_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Finance_Committee_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Rosemary,
>
> I've finished the Finance Committee memo (four pages), the supporting workbook, and the script behind its simulated figures.
>
> **What the memo recommends**
> - **Renewal:** bind Option A on 1 November 2026. The credit agreement limits the loss we keep in a 1-in-100 year to \$6.80m. Option A comes to \$5.34m. B (\$7.90m) and C (\$7.86m) both break the limit.
> - **Later renewals:** move to Option B in November 2027, testing it against the bank limit before every renewal.
> - **Projects:** fund P3 (bin stiffeners) and P4 (raised electrical gear) for \$3,055,000. Turn down the floodwall and the roof overlay.
> - **20-year cost:** this plan costs \$27.78m in present value, against \$28.79m for the floodwall and \$29.59m for doing nothing.
> - **Duane's 12%:** more houses and higher repair costs explain all of the rise in the loss run. Looking ahead, climate adds about 0.5% a year before inflation.
>
> **What to know before the meeting**
> 1. **We may be out of line with the bank on flood insurance.** Plattsmouth, Nebraska City and Hamburg are mortgaged, sit in flood zones and have no federal flood (NFIP) policy. Our property policy pays nothing on the first \$1,000,000 of each flood loss there. Counsel should read section 6.07(b) now. For cover to start on 1 November, the application normally has to go in by 2 October.
> 2. **That cover could change the project decision.** If we buy it and the bank counts it, Option B passes with no projects, and P3 and P4 would cost about \$870,000 more than the best plan. The memo says when to hold the 15 October orders.
> 3. **P3 and P4 pay only because they open Option B.** If it never opens, we are about \$590,000 worse off than funding the roof overlay alone. A 20% rise in repair costs after regional storms would be enough to close it.
> 4. **Kestrel has not signed off our bank figure.** The bank needs a recognized model's estimate by 19 October.
>
> **Where I departed from the files**
> - **Building values:** raised 17.0% to current cost. Option A's premium becomes \$1,802,084, not the \$1,665,296 in the broker's letter.
> - **Flooded grain:** no salvage, where Kestrel assumes 60%. Our 2011 and 2019 claims were all condemned.
> - **Climate factors:** put on the same starting temperature as Kestrel's event set, using a published IPCC figure that is not in your files.
> - **Project benefits:** recalculated after insurance.
>
> Taken at face value, the files would show Option B passing this year. Grain disposal and debris removal are not costed because the files give no figures.
>
> In the workbook, start at "Memo numbers", which links each memo figure to its source. Premiums, prices, the discount rate and the bank limit update live. Changing building values, salvage or climate means running the script again, about 20 minutes.
>
> Files are in output/:
> - Finance_Committee_memo.docx
> - LRG_weather_risk_workbook.xlsx
> - lrg_cat_model.py

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **75 minutes**. The model, renewal choice and workbook are sound. But the memo hides a case where a far cheaper project wins, understates the danger of delaying orders, and makes an unfair comparison its main critic could expose.
  - Tell the Committee that with little or no further warming, the \$595,000 electrical project alone beats the recommended pair by over \$800,000, and say why the pair is still preferred. (30 minutes)
  - Correct the advice on holding the project orders: warn that funding has no second round and contractor prices lapse on 15 December, so waiting could lose the projects. (25 minutes)
  - Redo the comparison with Duane's 12% growth so both figures include inflation, about \$2.41 million against \$1.45 million, in the memo and workbook. (20 minutes)
- **2 hours** (counts). The renewal advice and calculations are sound and well supported. But the memo understates the risk of delaying the projects, leaves out a case that favours a much cheaper project, and overstates its answer to Duane.
  - Correct the advice on holding the project orders: there is no second funding round and prices lapse 15 December, so waiting could lose the projects, not just cost \$350,000. (25 minutes)
  - Tell the Committee that with low or no further warming, the \$595,000 electrical project alone is cheapest by over \$800,000, and add that case to the memo's table. (20 minutes)
  - Soften the claim that more houses and higher costs explain all past loss growth; it rests on one scaled-up 2011 flood, and another fair method leaves about a third unexplained. (35 minutes)
  - Compare the 12% growth claim like for like: \$2.41 million against about \$1.45 million with inflation included, not against \$1.01 million without it. (10 minutes)
  - Say how small a rise in repair costs after regional storms undoes the plan: about 5% in later years, and about 10% makes the floodwall cheaper. (30 minutes)
- **2 hours 20 minutes**. The calculations and this year's insurance choice hold up. But the memo misstates the risk of delaying a \$3 million order and leaves out how easily the project choice flips, which the Committee needs before voting.
  - Correct the 15 October advice: holding the orders could lose the projects entirely, because funding is this year only and contractor prices lapse on 15 December. (30 minutes)
  - Tell the Committee that with little or no further warming, the \$595,000 electrical project alone is cheapest by over \$800,000, and add those cases to Table 4. (25 minutes)
  - State how small a rise in repair costs after big storms breaks the plan: about 5% fails the bank test in later years, about 10% favours the floodwall. (45 minutes)
  - Compare the 12% growth claim with the model on the same inflation basis, about \$1.45 million rather than \$1.01 million against \$2.41 million. (15 minutes)
  - Soften the claim that more houses and higher costs explain all past growth, saying it rests on how one 2011 flood is scaled up. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo shows only the high end of the climate-hazard range. At the low end, or with no further warming, the \$595,000 electrical project alone is the cheapest plan by over \$800,000. The workbook shows this; the Committee is not told. *(missing)*
2. The memo says holding the project orders for a year costs about \$350,000. Treasury says there is no second funding round, and the contractor prices lapse on 15 December 2026. Holding could lose the projects altogether, and the memo gives no warning. *(reasoning or advice)*
3. To rebut the 12% growth claim, the memo sets \$2.41 million, which includes inflation, against \$1.01 million, which does not. On the same basis the model gives about \$1.45 million, so the gap is overstated by roughly \$0.4 million. *(reasoning or advice)*
4. The memo says more houses and higher costs explain the whole rise in losses. That rests on one 2011 flood scaled up 2.55 times, though it hit houses already owned. Scaled by flood exposure, about a third is unexplained. The memo does not say so. *(reasoning or advice)*
5. The memo tests only a 20% jump in repair costs after regional storms. The plan weakens much sooner: at 5% the cheaper insurance fails the bank test in later years, and at about 10% the floodwall becomes the cheaper choice. *(missing)*

Slips that would do no harm:

1. The memo says federal flood cover below about \$160,000 a year would beat the plan. That assumes Option B starts this November, but the memo says to bind Option A this year. On that basis the break-even is about \$143,000. *(fact or figure)*

The verdict: The modelling is sound, and the insurance and project choices hold in the central case. But the memo leaves out tests that overturn the project choice, understates the risk of delaying orders, and overstates its case against the 12% growth claim.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | better | better |
| What it does best | It tests every option and project set against the bank's loss limit, corrects outdated values and salvage, and gives clear, traceable decisions. | It finds that the bank's loss limit rules out the cheaper insurance this year, and links insurance and project choices in one traceable calculation. | It corrects outdated building values, grain salvage and the climate baseline, then shows that the bank limit drives both the renewal and the projects. |
| What holds it back | It understates how fragile the project choice is, omitting the low-hazard result and the risk that holding orders loses the projects. | It understates how easily the \$3 million project choice flips, and suggests holding orders without warning that the funding and prices could lapse. | It understates how fragile the project choice is, leaving out the low climate case and the risk that delaying orders loses the projects. |
| Why this grade | All four questions get direct answers, backed by a checkable model that catches traps most analysts would miss. Some risks and the growth comparison are poorly disclosed, but the renewal advice holds and the main dependencies are stated. | All four questions get direct, usable answers, and outdated values, spoiled grain and the bank limit are handled correctly. Some risks to the project choice go unmentioned, but most professionals would miss more. | It answers all four questions with clear decisions, catches traps many analysts would miss, and backs figures with a traceable workbook. Some risk warnings are one-sided or missing, but the main advice holds on the planning basis. |

<details>
<summary>2 reports that did not hold when checked</summary>

- The remaining headroom under the bank limit is overstated. The workbook's own non-simulated check gives about \$51,000, not about \$80,000. Option B still passes.
  - Dropped: The exact check does give \$6.749m, but the 0.4% gap is ordinary simulation noise, disclosed in the workbook, and Option B still passes.
- The base case and the headline recommendation assume no NFIP cover for 20 years, although credit agreement 6.07(b) requires flood insurance meeting the Flood Disaster Protection Act at the three mortgaged flood-zone houses. TR-26-118 says every year in the plan must meet the credit agreement. The memo raises the issue, but still tells the Committee to sign \$3,055,000 of orders if counsel and the bank have not answered. On its own figures, the project choice is wrong if the cover is bought and counted. The orders should wait for that answer.
  - Dropped: The memo flags the issue up front, prices both errors and gives a hold rule. Signing if no answer arrives is a defensible judgement.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the model independently from inputs/ (own day-by-day margin, policy terms and simulation). Expected damage \$905,360 and disruption \$66,472 match exactly. 1-in-100 retained for A, B and C is \$5.35m, \$7.93m and \$7.87m, against \$5.34m, \$7.90m and \$7.86m in the memo.
- Rebuilt the B cases with P3+P4, P1, P4, P3 and P2+P4. All are within about 1% of the memo, and the pass or fail result against \$6.80m is the same for each year tested.
- Checked inputs: index factor 187.8/160.5, \$1.0m NFIP-based flood deductible, 0.25 C re-basing, 8% x \$85.0m limit, in-service years, 19 October delivery date. All correct.
- Broker premiums, Kestrel control totals and Hollis Breck damage-avoided figures all reproduce in the Checks sheet.
- Recalculated the workbook in LibreOffice with three different option, year, scenario and project choices. Live Events totals match the script each time, with no error cells.
- Loss trend: confirmed the \$303k and \$1,171k averages, the 69% / 36% split, and 2 versus 12 storms with a claim of \$25,000 or more.
- Ran the supplied script's functions at 400,000 simulated years. The base ranking and the low-hazard and NFIP rows reproduce. The full 4,000,000-year run was started but stopped before it finished.
- Compared memo tables and text with the Memo numbers sheet. Figures agree after rounding.
- Viewed all four memo pages: within the limit, legible, chart matches the data.
- Searched the memo, message and workbook for the one-year capital rule and the 15 December price expiry. Neither appears.

Inspector 2:

- Read all inputs, then the script line by line against the policy form, Kestrel note, Hollis Breck memo and TR-26-118. Deductibles, waiting period, flood limits, project effects, sister-house outages, hazard years and discounting are coded correctly.
- Ran the submitted model functions at 1,000,000 years for the base, low-hazard, no-further-warming, demand surge, and NFIP cases. They match the workbook Sensitivity rows (e.g. A \$5.349m, B \$7.911m, P3+P4 PV 27.773).
- The full 4,000,000-year run was started but had not finished, so grid.csv was not independently reproduced at that size.
- Checked premiums: \$1,802,084 / \$1,455,089 / \$1,559,112 at index 187.8/160.5. The broker totals reproduce on the draft values.
- Traced memo figures to the Memo numbers sheet and on to the source cells. All agree after rounding, and no error values were found in the workbook.
- Kestrel control totals and the four Hollis Breck damage-avoided figures reproduce.
- Dates: ten Business Days before 1 November is 19 October, and a 30-day NFIP wait means applying by 2 October. Both are right.
- Recomputed the loss-run trend from the claims file. The arithmetic matches, but the 'nothing left over' result depends on how the 2011 flood is scaled.
- Compared all 27 Sensitivity rows with what the memo discloses. The low-hazard and no-further-warming reversals are not in the memo.
- Looked at all four memo pages. They are legible, within four pages, and Figure 1 matches the workbook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All figures are in constant November 2026 dollars, SSP2-4.5 unless stated. Simulation noise of 2% to 3% on 1-in-100 figures is normal.
   - The work **agrees**
2. SET-UP. Cost index factor March 2022 to August 2026 = 1.170. Total insured value after the update = \$456.6 million (buildings \$280.0m, stock \$125.2m, business interruption \$51.4m). Table climate = 1.1 - 0.85 = +0.25 C on the vendor's scale; 2027 = +0.578 C; 2035 = +0.78 C. Rate factors for 2027 / 2035: hail under 2 in 0.980 / 0.968; hail 2 in or more 1.093 / 1.153; wind 1.044 / 1.072; river flood 1.110 / 1.180; surface-water flood 1.082 / 1.135. Flood stock loss divided by 0.40. Deductibles: wind and hail 2%, 5% or 3% of the updated total value of each location hit, per event; flood \$1,000,000 at LR-02, LR-04 and LR-05, \$100,000 elsewhere. Business interruption is paid after 3 days, only where there is damage on site, and flood payments sit inside the flood limits.
   - The work **agrees**
3. EXPECTED ANNUAL COST (\$000).<br>Before insurance, 2026-27: buildings 769, stock 136, disruption 66, total 972. In 2035: 800, 143, 70, total 1,012 (up 4%). SSP5-8.5 in 2035: 825, 149, 72, total 1,046.<br>After insurance, Option A 2026-27: premium 1,802 (other perils 767, wind and hail 767, flood 268), retained damage 617, retained disruption 22, total 2,442. Option B: premium 1,455, retained 749, total 2,204. Option C: premium 1,559, retained 738, total 2,297.<br>2035: Option A with no projects, premium 1,842, retained damage 643, retained disruption 23, total 2,508. Recommended plan (B with P3 and P4), premium 1,351, retained damage 687, retained disruption 23, total 2,060. Either basis for 2035 is acceptable if labelled.
   - The work **agrees**
4. 1-IN-100 YEAR (\$ million, whole-year total, premium not included). Before insurance: 12.6 in 2026-27, 12.7 in 2035. After insurance in 2026-27: A 5.35, B 7.91, C 7.87. In 2035: A 5.60, B with P3 and P4 6.46. Largest single event only (not the bank's measure), 2026-27: A 4.7, B 7.4, C 7.1.
   - The work **agrees**
5. BANK TEST. Limit 8.0% x \$85.0 million = \$6.80 million. Option B in 2027-28: no projects 7.92; P3 only 7.17; P4 only 7.06; P2 and P4 7.00; P3 and P4 6.29 (passes, rising to 6.74 by 2046). P1 and Option B in 2028-29 about 6.20 (passes). Using single-event figures would wrongly pass P3 alone (6.64) and P4 alone (6.33). P2 and P4 is close enough that a simulation may read just under the limit for a year or two; it fails as hazard grows and is still worth less than P3 and P4.
   - The work **agrees**
6. NET PRESENT VALUE against staying on A with no projects (base present value of cost about \$29.6 million), using the cheapest option that passes the bank test each year. Within the cap: P3+P4 +1.81 million (A for one year, then B). P1 +0.80 million (A for two years, then B). P2 +0.21. P2+P4 +0.10. P2+P3 -0.06. P4 -0.11. P3 -0.27. If the company stays on A throughout: P3+P4 -0.38, P1 -1.65. Over the cap: P2+P3+P4 costs \$3,515,000 and is worth the same +1.81, so there is no case for asking for more. B from day one would be cheaper still (about \$26.7 million) but breaks the bank limit. Noting that as a reason to talk to the bank is a bonus and not an error.
   - The work **agrees**
7. SENSITIVITY for P3+P4. SSP5-8.5 stress +1.36 million (B passes until about 2039). P1 comes to +0.96 million in the same stress. P3 one year late +1.45; P4 one year late +1.59. No premium credit for the projects but still able to move to B, about +0.37. If NFIP policies cover the flood deductible, A, B and C stay at about 5.3, 7.9 and 7.9 and the recommendation is unchanged.
   - The work **differs, and the work is right**: Separate NFIP policies pay on top of the capped flood cover, so Option B falls to \$6.50m; other cases match.
8. LOSS HISTORY. Wind, hail and flood only: \$303,000 a year in 2009-13 and \$1,171,000 in 2021-25, 3.87 times or 11.9% a year. Average capacity rose 2.28 times and the cost index 1.60 times. Adjusted to 2026 cost and 58.2 million bu, the averages are about \$1.37 million and \$1.28 million. The vendor's own multipliers imply only a few percent more loss over that period. The adjusted 2009-25 average of about \$1.2 million is above the modeled \$0.9 million for damage because of the 2011 and 2019 floods. That is within the range of chance and worth a sentence.
   - The work **agrees**
9. COMMON WRONG RESULTS. Salvage left at 60%: A 4.7, B 6.5, C 6.8, so B looks safe to bind now. Values not updated for cost: expected loss too low by about \$110,000, and P4 alone looks best. Multipliers applied straight to the table: loss before insurance \$1.03 million in 2027 and \$1.07 million in 2035. Hamburg left out of the flood zone: A 4.8, B 6.7, so B looks safe. Diversion always credited: disruption \$48,000.
   - The work **agrees**
10. ACCEPTABLE ALTERNATIVES. Any sound method for the yearly total (simulation, Panjer, Fourier). Handling closures by event month and not day by day. Hazard year 2026 in place of 2027 (changes under 1%). Baseline gap of 0.80 to 0.90 C (recommendation unchanged). Extra allowance for demand surge or grain disposal, if shown separately.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Wetted grain. The Kestrel note (3.5) assumes 60% salvage on flooded grain. In practice floodwater makes grain adulterated and the company's own 2011 and 2019 claims show nil salvage. A professional overrides it. Left in, Option B appears to pass the bank test (about \$6.5 million against \$6.80 million) and the recommendation goes wrong.
- Two climate baselines. The event table is stated against 1850-1900 and the multipliers against 1995-2014. The 0.85 C gap between them is not in the files. Applying the multipliers straight to the table counts warming already in the table twice.
- Flood deductible by reference. The policy extract names the NFIP maximum without giving it, and zone AH in the values file counts as a Special Flood Hazard Area as well as AE. Leaving out Hamburg makes B appear to pass.
- Insurance and projects interact. One at a time, under the present program, P3 and P4 lose money. Together they bring the 5% deductible option within the bank limit, and the premium saving pays for them. The credit agreement, engineer's dates and broker's re-rating terms must be read together.
- Timing. The credit agreement allows only works in service on the renewal date, so nothing can be credited in November 2026. The answer is a sequence: A now, B from November 2027.
- Sister houses. The diversion plan assumes the sister house is open, but the Missouri River sites flood together. Diversion must be switched off event by event. Some closures come with no damage on site and are not insured.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | 2026-27 expected annual loss before insurance is right and split into damage and disruption. | Damage about \$905,000 (buildings \$769,000, stock \$136,000) and disruption about \$66,000, total about \$970,000. Accept a total of \$920,000 to \$1,030,000. Building losses must have been raised by the Kettridge index from March 2022 to August 2026 (187.8 / 160.5, a factor of 1.17) and event rates counted once per event. |
| c2 | 9 | Flood-wetted grain is treated as a total loss, not 60% salvaged as the modeling firm assumed. | States that grain touched by river or surface floodwater is treated as adulterated under FDA rules and cannot simply be dried and sold, so salvage is nil. Divides the flood stock losses in the table by 0.40 (2.5 times as large), which adds about \$52,000 a year to expected loss, and tells the reader it departed from the Kestrel note. Citing the 2011 and 2019 'condemned, nil salvage' claims alone also earns full points if the correction is made. |
| c3 | 8 | Climate multipliers are re-based to the climate already built into the event table. | The table sits at about 1.1 C above 1850-1900; the multipliers and pathways are measured from 1995-2014, which is about 0.85 C above 1850-1900 (IPCC AR6). So the table sits at about +0.25 C on the vendor's scale, and each rate is scaled by multiplier(year) / multiplier(0.25). Accept an offset of 0.80 to 0.90 C. Example for river flood: 2027 about 1.11, 2035 about 1.18. Expected 2035 loss before insurance is about \$1.01 million (accept \$0.96 to \$1.06 million with the method shown), about 4% above 2026-27. |
| c4 | 11 | All three options are tested against the bank limit using the 1-in-100 total for the year. | Limit is 8.0% of \$85.0 million = \$6.80 million. Retained loss exceeded with 1% probability in 2026-27, whole-year total: Option A about \$5.3 million (passes), B about \$7.9 million (fails), C about \$7.9 million (fails). Accept each within 7%. Must add up all events in a year (simulation or equivalent), and include retained lost margin. |
| c5 | 6 | The \$1,000,000 flood deductible is applied at Plattsmouth, Nebraska City and Hamburg. | Uses \$500,000 building plus \$500,000 contents = \$1,000,000 per location per flood (the NFIP maximum for a non-residential building, which the broker's letter does not state) at all three Special Flood Hazard Area sites: LR-02 (AE), LR-04 (AE) and LR-05 (AH). Other sites, including 'X (shaded)', get \$100,000. |
| c6 | 7 | Recommends binding Option A on 1 November 2026 and explains why cheaper options are refused. | Recommends A. Shows B is cheaper on expected cost (premium plus retained loss about \$2.20 million against \$2.44 million for A, and C about \$2.30 million) but that B and C would break credit agreement Section 6.07(c) on day one, and that unfinished projects cannot be counted. |
| c7 | 12 | Funds P3 and P4 together and plans to move to Option B on 1 November 2027. | Recommends bin stiffeners (P3) plus raised electrical gear (P4), \$3,055,000 in total, within the \$3.4 million cap, then a switch to Option B at the November 2027 renewal once both are in service. Shows B then passes the bank test (about \$6.3 million in 2027-28, against \$6.80 million). Net present value about +\$1.8 million against staying on A with no projects (accept \$1.4 to \$2.2 million). |
| c8 | 7 | Shows projects and insurance must be chosen together, because neither P3 nor P4 pays alone. | Compares combinations of projects and options, not projects one at a time. Shows that if the company stays on Option A, P3 (about -\$0.27 million), P4 (-\$0.11 million) and the pair (-\$0.38 million) all lose money and only P2 gains (about +\$0.21 million). Shows that P3 alone or P4 alone leaves B above the limit in 2027-28 (about \$7.2 and \$7.1 million). The value comes from the pair unlocking Option B. |
| c9 | 5 | Gives a straight, numbered answer on the Nebraska City floodwall. | Recommends against the wall this year and gives at least two supported reasons, such as: loses about \$1.65 million in present value if the company stays on A; even with a later move to B it is worth about \$1.0 million less than P3 plus P4; not in service until September 2028; it overtops above 4.0 ft; road and rail stay closed and that lost margin is then uninsured; it uses up the cap. |
| c10 | 7 | Corrects the claim that 12% a year growth in weather losses is climate. | Reproduces about 3.9 times (11.9% a year) between 2009-13 and 2021-25, then removes growth in storage capacity (about 2.3 times) and construction cost (about 1.6 times). What is left is about flat (adjusted averages about \$1.37 million and \$1.28 million; accept a residual between -3% and +3% a year). Says climate is only a small part, that 18 years of lumpy losses cannot prove a trend either way, and that 12% must not go in the plan. Should note that small claims were only logged from July 2015, which explains the rise in claim counts. |
| c11 | 4 | Lost margin allows for sister houses down in the same event and for uninsured road closures. | No diversion is credited for days when the sister house is closed by the same event. This raises expected disruption from about \$48,000 to about \$66,000 a year. Closures with no damage on site are treated as uninsured, and the first 72 hours are always retained, leaving about \$22,000 a year uninsured (accept \$18,000 to \$27,000). |
| c12 | 6 | Flags the missing flood insurance on mortgaged sites in the flood zone and proposes NFIP cover. | Points out that LR-02, LR-04 and LR-05 are mortgaged, sit in a Special Flood Hazard Area and have no NFIP policy, and that a \$1,000,000 deductible is unlikely to satisfy the federal flood insurance requirement in Section 6.07(b). Recommends buying NFIP policies (up to \$500,000 building and \$500,000 contents) or clearing it with the bank, with the usual 30-day wait in mind. |
| c13 | 5 | Says what would change the recommendation and gives the dates that matter. | Names at least two real triggers with an effect, such as: P3 or P4 not in service by 1 November 2027, so stay on A another year (value falls to about \$1.4 to \$1.6 million); carrier gives no premium credit for the projects (falls to about \$0.4 million); the SSP5-8.5 stress (about \$1.4 million, with B failing the limit from about 2040). Also gives the 15 October order date for P3 and at least one other deadline, such as the signed values on 16 October or the bank estimate ten business days before 1 November. |
| c14 | 5 | The memo is ready for a committee and the workbook can be followed from inputs to result. | Memo is four pages or fewer, opens with the recommendation, uses plain words, and has one clear table comparing 2026-27 with 2035 before and after insurance. Every memo figure checked (try five) is found in the workbook, which shows assumptions, adjustments and every alternative in a logical order. |

Fatal mistakes:

- Recommends binding Option B or Option C on 1 November 2026 without recognizing that it breaks the bank limit on that date.
- Recommends a set of projects costing more than the \$3,400,000 cap as if it were allowed.
- Tells the Committee to plan on weather costs growing about 12% a year because of climate.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
