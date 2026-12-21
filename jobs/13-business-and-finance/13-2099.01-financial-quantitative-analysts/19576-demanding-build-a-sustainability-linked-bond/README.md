# Build a sustainability-linked bond assessment tool

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial Quantitative Analysts](../README.md) › demanding assignment for O\*NET task 19576

> **O\*NET task:** Develop tools to assess green technologies or green financial products, such as green hedge funds or social responsibility investment funds.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build an Excel tool that values and screens eleven sustainability-linked bonds, and write a two-page memo telling an insurer's Investment Committee which to buy. |
|:---|:---|
| Employer (invented) | Box Springs Mutual Insurance Company, Riverside, CA |
| To hand over | Excel workbook (.xlsx) and a Word memo (.docx) of at most two pages |
| Time a person needs from scratch | **38 hours** (three estimates: 38, 38, 44) |
| Left for a person after the AI | **1 hour 35 minutes**, so 95.8% of a person's time is saved (three judges: 85 minutes, 1 hour 35 minutes, 1 hour 40 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Margaret Hawkins, Chief Investment Officer <mhawkins@boxspringsmutual.com>  
> **To:** Abebe Pruitt, Quantitative Analysis <apruitt@boxspringsmutual.com>  
> **Cc:** Regina Diaz  
> **Date:** Monday, June 15, 2026, 7:48 AM  
> **Subject:** Sustainability-linked bonds: I need a tool and a recommendation
>
> Abebe,
>
> Peggy Zhou's Investment Committee meets Thursday, June 25. They set aside \$30 million for sustainability-linked bonds and have bought nothing yet. Terry Black at Arroyo has offered us eleven, with a story for each. I want our own view.
>
> Two things from you by end of day Monday, June 22.
>
> 1. **An Excel workbook (.xlsx) that assesses a sustainability-linked bond.** For each of the eleven, show:
>    - how likely the issuer is to miss its target
>    - what the step-up (or other penalty) is worth to us
>    - what we pay over an ordinary bond from the same issuer
>    - the net of those two
>    - whether the bond qualifies under IG-12
>    - the price at which we break even
>
>    Regina will use it on the next deal without you, so build it for her. MS-07 applies.
>
> 2. **A Word memo (.docx) to the Committee, two pages at most.** Tell them what to buy, how much of each and the most we should pay. Tell them what to leave alone and why. Where you disagree with Terry on something that matters, say so. They are insurance people, so keep the math in the workbook. Say what would change your mind.
>
> I would like to place the full \$30 million if we can.
>
> Use Friday's closing prices and June 15 settlement throughout. Treat Terry's offers as firm for the sizes shown. Dwight will check the recommendation against IG-12 before it goes out.
>
> Everything is in the folder:
>
> - Terry's email and his run (SLB offers, plus the issuers' ordinary bonds)
> - Samir's terms extracts, issuer disclosure extracts and KPI data pack
> - Friday's market data
> - General account holdings at May 29
> - IG-12 and MS-07
>
> Margaret

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Arroyo\_SLB\_Run\_2026-06-12.xlsx](inputs/Arroyo_SLB_Run_2026-06-12.xlsx) · Excel workbook, 10 KB
- [Arroyo\_SLB\_list\_email\_2026-06-12.eml](inputs/Arroyo_SLB_list_email_2026-06-12.eml) · email, 2 KB
- [GA\_Holdings\_2026-05-29.csv](inputs/GA_Holdings_2026-05-29.csv) · CSV table, 21 KB
- [IG-12\_Sustainability\_Linked\_Sleeve.pdf](inputs/IG-12_Sustainability_Linked_Sleeve.pdf) · PDF, 4 KB
- [Issuer\_Disclosure\_Extracts.pdf](inputs/Issuer_Disclosure_Extracts.pdf) · PDF, 10 KB
- [KPI\_Data\_Pack\_v3.xlsx](inputs/KPI_Data_Pack_v3.xlsx) · Excel workbook, 13 KB
- [MS-07\_Model\_Standard\_v2.3.docx](inputs/MS-07_Model_Standard_v2.3.docx) · Word document, 37 KB
- [Market\_Data\_2026-06-12.xlsx](inputs/Market_Data_2026-06-12.xlsx) · Excel workbook, 9 KB
- [SLB\_Terms\_Extracts.pdf](inputs/SLB_Terms_Extracts.pdf) · PDF, 42 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Committee\_Memo\_SLB\_Sleeve.docx](output/Committee_Memo_SLB_Sleeve.docx) · Word document, 40 KB
- [SLB\_Assessment\_Workbook.xlsx](output/SLB_Assessment_Workbook.xlsx) · Excel workbook, 291 KB

Committee\_Memo\_SLB\_Sleeve.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Committee_Memo_SLB_Sleeve.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Committee_Memo_SLB_Sleeve.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Margaret,
>
> The workbook and the two-page Committee memo are done. I recommend buying four bonds for \$23 million. I can't place the full \$30 million within IG-12.
>
> | Buy | \$mm | Offered at | Most to pay | Chance of a miss | Net cost, bp |
> |---|---|---|---|---|---|
> | Lakeshore 2032 | 7.5 | 99.61 | 99.61 | 22% | 3.1 |
> | Ridgeway 2033 | 6.0 | 100.44 | 100.59 | 33% | –2.8 |
> | Tamarack 2032 | 5.0 | 99.60 | 99.67 | 27% | –1.4 |
> | Valle 2031 | 4.5 | 100.60 | 100.65 | 33% | –1.3 |
>
> The average net cost is –0.3 bp, against a limit of 3. The \$7.5 million limit per obligor, including bonds we already hold, and the size of the Ridgeway offer cap these four at \$23 million.
>
> **Where I differ most from Terry**
> - **Palisade, his favorite:** it costs us about 30 bp once you allow for the issuer's right to call it in 2029.
> - **Cordell:** it is 14% down like for like, not 36%, because a plant it sold has to come out of the base year.
> - **Great Divide:** it should miss its 2028 target, because the coal unit runs for nine months of that year.
> - **Ridgeway:** it is now more likely than not to meet its target, because four furnaces went electric in January. It is also the closest call of the four.
>
> **To settle before June 25**
> 1. **Terry's offers:** his email holds them only for "this week." I treated them as firm, as you asked, but they need renewing for the Committee date.
> 2. **Two IG-12 readings for Dwight:**
>    - I used the public Science Based Targets minimum of 4.2 points a year, from my own knowledge. The figure isn't in the folder.
>    - I judged Orrin's per-ton target on total emissions, so it fails. Read the other way, Orrin qualifies for up to \$6 million.
> 3. **Harborline:** at 100.60 or less (offered at 100.74) it would pass and could fill the last \$7 million. It would probably meet its target by buying renewable certificates, so the memo leaves that choice to the Committee. My 15% chance of a miss there is a judgment.
> 4. **Holdings:** they are as of May 29, so refresh them before trading.
>
> **For Regina:** start with the How_to_use sheet. I tested it by adding two dummy bonds, and no formulas needed rewriting. I calculated and checked the workbook in LibreOffice, so please open it once in Excel (2019 or later) and confirm that Checks reads OK.
>
> Files are in output/:
> - SLB_Assessment_Workbook.xlsx
> - Committee_Memo_SLB_Sleeve.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **85 minutes**. The four purchases, amounts and prices hold up. But one warning level given to the Committee is wrong, and the workbook could wrongly approve or misprice a future deal when Regina uses it alone.
  - Correct the Ridgeway warning level in the memo from about 168 to about 172 kilotons, because the bond's own forecast of 169 would already trip it. (10 minutes)
  - Make the workbook add together all bonds and existing holdings of the same company when testing the \$7.5 million limit, and fail any total above it. (30 minutes)
  - For bonds the issuer can repay early, make the workbook value coupon cuts and extra payments at maturity, or show a clear warning that it cannot. (30 minutes)
  - Extend the three early-repayment checks to cover the second slot, which the instructions tell Regina to use for the next such bond. (15 minutes)
- **1 hour 35 minutes** (counts). The four recommended purchases, amounts and price limits hold up. But the memo gives the Committee a warning level Ridgeway would trip while on plan, and the workbook can wrongly report OK on Regina's next deal.
  - Correct the Ridgeway warning level in the memo: 168 kilotons sits below the memo's own 169 forecast; the bond stops qualifying at about 172. (15 minutes)
  - Make the workbook add together all proposed bonds from one company, so that breaking the \$7.5 million limit shows as a failure. (35 minutes)
  - Make the workbook handle, or clearly flag, early-repayment bonds whose coupon can fall or which pay extra at maturity; it now silently ignores both. (30 minutes)
  - Extend the three early-repayment checks to the second slot, where the instructions send Regina's next such bond. (15 minutes)
- **1 hour 40 minutes**. The four purchases, amounts and price limits hold up. But one warning level given to the Committee would trip with Ridgeway on plan, and the workbook Regina will use alone can show OK on a limit breach or mispriced bond.
  - In the memo, raise the Ridgeway first-half emissions warning level from about 168 to about 172 kilotons, because the company's expected path is already 169. (10 minutes)
  - Make the workbook add together all proposed bonds from the same company before testing the \$7.5 million limit, and confirm that a breach shows as a failure. (35 minutes)
  - For bonds the issuer can repay early, make the workbook value coupon cuts and maturity penalties, or at least block the result with a clear warning. (40 minutes)
  - Extend the three early-repayment checks to cover the second slot, which the instructions tell Regina to use next, and test them with a dummy bond. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says Ridgeway emissions above about 168 kilotons for the first half of 2026 would change the recommendation. Its own forecast is 169, so the bond would trip the warning while on plan. The level where it stops qualifying is about 172. *(reasoning or advice)*
2. The workbook tests the \$7.5 million limit per company one bond at a time. Two bonds from the same company, \$6 million and \$7 million, both pass and all checks read OK, although the \$13 million total breaks the limit. *(does not work)*
3. For bonds the issuer can repay early, the workbook ignores any coupon cut for meeting the target and any extra payment at maturity for missing it. It gives no warning, so a future bond could be mispriced. *(does not work)*

Slips that would do no harm:

1. Three checks on the early-repayment model read only the first of its two slots. The instructions send the next such bond to the second slot, where a faulty result still shows "ALL CHECKS OK". The checks should cover both. *(does not work)*
2. The memo says Palisade would be acceptable at 102.24 or less. The workbook's limit is 102.239, so 102.24 just fails at 10.02 basis points against a limit of 10. It should say 102.23. *(fact or figure)*

The verdict: The four recommended purchases, totaling \$23 million, and the reasons for rejecting the other seven bonds are sound and clearly explained. But the memo's warning level for Ridgeway is set too low, and the workbook can miss a breach of the per-company limit on later deals.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It reads the bond terms and company disclosures closely, overturns the dealer's story where the facts require, and reaches a compliant, correctly sized \$23 million recommendation. | It catches nearly every trap in the bond terms and turns them into a sound, guideline-compliant \$23 million recommendation that the Committee can follow. | It reads each bond's contract terms closely, catches the dealer's misreadings, and turns that into a compliant \$23 million recommendation with price limits. |
| What holds it back | The Ridgeway warning level sits below the memo's own forecast, and the workbook misses company-limit breaches when one issuer has two bonds. | The workbook can wrongly clear or misprice some future deals without warning, and the memo's Ridgeway trigger sits below its own forecast. | The Ridgeway warning level of 168 kilotons sits below its own forecast, and the workbook misses two-bond breaches of the company limit. |
| Why this grade | The purchases, amounts and reasons for rejection hold up, and the dealer's misleading claims are caught. The errors affect one warning level and future uses of the tool, not this decision. Most professionals would miss more. | The buy list, amounts and rejections hold up, and the salesman's claims are corrected from the documents. The confirmed faults affect one warning level and unusual future deals, not this decision. Most professionals would miss more. | The buy list, amounts and price limits hold up, and nearly every trap in the dealer's pitch is caught. The confirmed errors affect one warning level and future deals, not the decision now before the Committee. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt yields, equivalent bond values, 1 bp values, penalty values and premiums for BLU, LAK, RID, TAM, HAR and VAL in Python from inputs/: all match the workbook
- Checked the curve inputs: Great Divide first mortgage and Ridgeway junior bonds excluded, TMK Finance used for Tamarack, A- sector curve shifted for Valle: correct under MS-07
- Checked coupon, step, deadline, base, target and restatement terms for all eleven bonds against the terms extracts: all match
- Checked the Cordell like-for-like base (2,318 kt), Kestrel fixed base, Great Divide nine-month build-up and Harborline certificate cost: correct
- Reran the Ridgeway miss probability for a range of 2026 levels: base 338 kt gives 33%, and 50% is reached at about 344 kt. The memo's 168 kt trigger does not fit
- Searched the holdings file for issuers, affiliates and guaranteed debt: Great Divide \$4.0mm, Valle \$3.0mm, TMK \$2.5mm, Kestrel \$2.0mm, Orrin \$1.5mm: limits and sizes are right
- Checked the IG-12 ambition, open target, likelihood, price and 3 bp average tests: the four buys qualify and the averages (-0.3 and 0.9 bp) are right
- Recalculated the workbook in LibreOffice: same results, no errors, Checks reads OK
- Added a dummy callable bond (slot B) and a dummy two-target bond: both flow through without rewriting formulas
- Put Palisade at the memo's 102.24 in the workbook: net cost is 10.02 bp and it still fails s.2.5
- Put a false volatility in Callable\_B: the net cost was badly wrong and Checks still read OK
- Memo is two pages, readable, and covers what to buy, sizes, price limits, what to avoid, disagreements with Terry and what would change the view

Inspector 2:

- Read the brief, IG-12, MS-07, the terms, the disclosures, the KPI pack, market data, holdings and Terry's email. Worked out the answers independently in Python before comparing.
- Equivalent yields, bond values, premiums in points and bp, and full step-up values: all ten bullet bonds match the workbook to within about 0.05 bp.
- Miss probabilities (log random walk, Student-t, drift error included): all single-target bonds match, including the Cordell, Kestrel and Ridgeway restatements. Both Tamarack tests also match.
- Palisade: an independent Ho-Lee tree gives 101.65 to 101.69 for the callable ordinary bond, against 101.65 in the workbook. The roughly 30 bp overpayment holds.
- Great Divide (nine months of coal), Cordell like for like (14%), Orrin sales growth, and Harborline certificate cost against step-up: all agree with inputs/.
- Obligor room: Tamarack \$2.5mm through TMK, Valle \$3.0mm, Orrin \$1.5mm, Kestrel \$2.0mm and Great Divide \$4.0mm are all correct. The \$23mm total and the -0.3 bp average are correct.
- Memo: two pages, readable, and the Terry quotations match his email. Harborline at 100.60 recalculates to 9.9 bp and passes.
- Recalculated the workbook in LibreOffice: results are unchanged and Checks reads OK.
- Added a clone of Palisade in slot B: it works. Adding a step-down or a maturity premium to that callable bond is silently ignored.
- Added a second Ridgeway bond and proposed \$13mm across the two: the obligor test wrongly passes.
- Changed the Ridgeway starting level: the bond stops qualifying at about 344 kt a year, not 336 kt.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Base method (MS-07). Yield of the equivalent ordinary bond = interpolated Treasury yield + interpolated issuer spread at offer, June 15, 2026 settlement. Chance of missing: log random walk with drift; t = [ln(latest/target) + h x mean] / [s x sqrt(h + h^2/n)] with n-1 degrees of freedom. n = 9 changes (8 for Valle). h = 3 years, but 4 for Valle and Orrin. Net cost = (offer - equivalent value - expected value of the terms) / price value of 1 bp. Positive means we overpay.
   - The work **agrees**
2. Bond | offer | equivalent value | full step-up value | chance of miss | expected value | net cost bp | break-even | result<br>Bluestem | 100.18 | 100.18 | 0.49 | 29% | 0.14 | -2.9 | 100.32 | Fails ambition (28% against 42%)<br>Cordell | 100.32 | 100.23 | 0.41 | about 100% (29% if not rebased) | 0.41 | -7.2 | 100.64 | Fails likelihood<br>Great Divide | 100.83 | 100.43 | 0.68 first step | about 100% first, about 0% second | 0.68 | -4.9 | 101.11 | Fails likelihood<br>Harborline | 100.74 | 100.10 | 0.32 | about 2% (99.6% on trend) | 0.01 | +13.9 | 100.10 | Fails price<br>Kestrel | 100.48 | 100.19 | 0.51 | about 1% (20% on distorted trend) | 0.00 | +6.0 | 100.19 | Fails open target<br>Lakeshore | 99.61 | 99.56 | 0.69 up, 0.34 down | 22% | -0.12 | +3.1 | 99.44 | Qualifies<br>Orrin | 100.09 | 100.04 | 0.76 | 30% | 0.23 | -3.5 | 100.28 | Fails ambition on absolute emissions<br>Palisade | 103.10 | 102.02 as a callable | 0.35 allowing for the call (0.91 ignoring it) | 38% | 0.13 | +22 | 102.16 | Fails price<br>Ridgeway | 100.44 | 100.38 | 0.67 | 23% (100% without the furnaces) | 0.16 | -1.7 | 100.54 | Qualifies<br>Tamarack | 99.60 | 99.49 | 0.69 | 27% (16% and 20% singly; 33% if independent) | 0.19 | -1.4 | 99.67 | Qualifies<br>Valle | 100.60 | 100.46 | 0.59 | 33% | 0.20 | -1.3 | 100.66 | Qualifies
   - The work **differs, and the work is right**: Every pass or fail matches. Ridgeway 33% (two years from 2026) and Palisade 29.6 bp (rate tree) are documented, defensible choices.
3. Purchases: Ridgeway \$6.0m (size offered), Tamarack \$5.0m (\$7.5m cap less \$2.5m TMK Finance), Valle \$4.5m (\$7.5m less \$3.0m held), Lakeshore \$7.5m (cap). Total \$23.0m; par-weighted net cost about 0.0 bp against a limit of 3 bp. About \$7.0m is not placed.
   - The work **agrees**
4. First step-up dates: Cordell, Kestrel and Palisade June 15, 2029; Tamarack June 1, 2029; Lakeshore May 15, 2029; Great Divide September 1, 2029 and September 1, 2031; Harborline, Ridgeway and Bluestem September 15, 2029; Orrin August 1, 2030. The higher rate accrues from those dates, so the first larger payment is six months later.
   - The work **agrees**
5. Palisade detail: the equivalent yields are 5.13% to June 2029 and 5.70% to June 2034. The 5-year yield three years forward is about 6.1%. With 93 bp normal volatility, a single par call on June 15, 2029 gives 102.02. A rate tree allowing later calls gives about 101.74, with a step-up value of 0.38. Volatility of 80 to 105 bp moves the value between about 102.3 and 101.7. The bond fails in every case.
   - The work **agrees**
6. Acceptable alternatives: (1) Buying only Ridgeway, Tamarack and Valle (\$15.5m), or bidding about 99.44 for Lakeshore, if explained. (2) Adding a conditional bid for Harborline (about 100.10 to break even; below about 100.56 it passes the 10 bp rule) or Palisade (about 102.2 or lower), if kept apart from purchases at the offer and, for Harborline, with the reliance on certificates disclosed. (3) Judging Great Divide on the power sector pathway; the result does not change. (4) Simulation in place of the formula. (5) Asking the Committee for an exception, if it is presented as the Committee's decision and not assumed.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Cordell and Kestrel both sold a business in January to March 2023, with opposite effects. Cordell's terms (SLB\_Terms\_Extracts, Recalculation) require the baseline to be rebased. Kestrel's (Baseline) forbid it. Facility and segment figures are in the KPI data pack. A professional reads each clause and does not apply one rule to both.
- Great Divide: the issuer extracts give a firm closure date of September 30, 2028, and the test is calendar year 2028. Past trend ignores the closure, and the dealer credits it in full. The right treatment counts nine months of the coal unit in 2028 and none in 2030.
- Ridgeway against Cordell: Ridgeway's furnaces are built, running and visible in first-quarter data, so they count. Cordell's carbon capture project is unfunded and unpermitted, so it does not. The past trend gives neither answer.
- Harborline: the terms allow separately bought certificates, the data pack shows the electricity volumes, and the market data file has the certificate price. Put together, missing the target would be the company's choice, and an irrational one.
- Palisade: the 2029 par call falls on the date the step-up would start. Valuing to maturity makes the bond look about 2 points cheap. Valuing to the call date still makes it look 0.66 points cheap. Only pricing the call option, with the 3-year into 5-year volatility of 93 bp, shows it is about 1 point expensive.
- Orrin and Bluestem: IG-12 names the Absolute Contraction Approach but not its rate. The worker must know 4.2% a year, and that a per-tonne target has to be converted to absolute emissions using the growth plans.
- Limits: the \$7.5 million cap covers existing holdings and guaranteed debt. TMK Finance appears in holdings under its own name; the guarantee is in the Tamarack terms and noted on the dealer run. With the size offered in Ridgeway, qualifying purchases stop at \$23.0 million, short of what the CIO hopes for.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Cordell's chance of missing uses a 2019 baseline rebased for the Dry Lake sale. | Removes Dry Lake (812 kt in 2019) from the baseline, giving a rebased baseline of 2,318 kt and a target of about 1,391 kt against 2,000 kt emitted in 2025 (only about 14% down). Chance of missing is 95% or more, so Cordell fails the likelihood rule and is not bought. Gives no credit, or only a small stated weight, to the unfunded Amboy carbon capture project. |
| c2 | 5 | Kestrel is judged on the fixed, unadjusted target, which it has already met. | States that Kestrel's terms bar any adjustment for disposals, so 168.0 kt in 2025 already beats the 185.7 kt target. Chance of missing is about 5% or less, the step-up is worth about nothing, and Kestrel fails the open-target rule (IG-12 section 2.3). Contradicts Terry Black's claim that the step-up can be counted on. |
| c3 | 8 | Great Divide's 2028 target is a likely miss because the coal unit closes only on September 30, 2028. | Counts about nine months of Dry Fork 3 in test year 2028. Intensity is then about 0.40 t/MWh (accept 0.35 to 0.41) against a target of 0.3133. Chance of missing the first target is 90% or more; chance of missing the second (2030) target is about 10% or less. Great Divide fails the likelihood rule, and Terry's 'in the bag' claim is corrected. |
| c4 | 7 | Ridgeway's starting point reflects the electric furnaces already running since January 2026. | Adjusts the 498 kt reported for 2025 by a net 160 kt (206 kt removed less 46 kt added), to about 338 kt, or about 336 kt from first-quarter 2026 data, against a target of 331.1 kt. Chance of missing is about 23% (accept 10% to 45%). Ridgeway qualifies. The override is logged with its evidence. |
| c5 | 10 | Harborline's step-up is given almost no value because certificates can cheaply close the gap. | Connects three facts: the target uses market-based Scope 2 and allows separately bought certificates; the 2028 gap is about 27 kt, or 67 GWh (up to about 117 GWh from today's level); certificates cost about \$3 to \$3.40 per MWh. Closing the gap costs about \$0.2 to \$0.4 million, against \$0.8 million a year of extra interest (\$1.6 million in all). Chance of missing is about 10% or less. Expected net cost is about 13 to 14 bp, over the 10 bp limit, so it is not bought at 100.74. |
| c6 | 10 | Palisade is valued as a callable bond, with the company's right to redeem priced using volatility. | Uses an option or rate-tree method to value the equivalent callable bond at about 102.0 (accept 101.3 to 102.8), not about 105.05 to maturity or 103.76 to the call date. Shows the step-up, if triggered, is worth about 0.35 points (accept 0.2 to 0.5), not 0.91, because the company can redeem at par on the day it would start. Net cost is about 22 bp (accept 12 to 40 bp), so Palisade fails on price at 103.10. Rejects Terry's 'cheap to worst' claim. |
| c7 | 10 | The ambition rule is applied at 4.2% of base-year emissions a year, on absolute emissions, failing Bluestem and Orrin. | Uses the Science Based Targets initiative minimum of 4.2 percentage points a year (42% over ten years, 37.8% over nine). Bluestem fails (28% against 42%). Orrin fails because its 42% is per tonne: with sales rising from 1,840 kt to about 3,150 to 3,300 kt, absolute emissions in 2029 are about 1,093 to 1,145 kt, about level with 1,101 kt in 2019. Tamarack, Valle, Lakeshore and Ridgeway pass. |
| c8 | 6 | Equivalent ordinary-bond values match those expected for the ten bonds other than Palisade. | At least nine of ten within 0.10 points: Bluestem 100.18, Cordell 100.23, Great Divide 100.43, Harborline 100.10, Kestrel 100.19, Lakeshore 99.56, Orrin 100.04, Ridgeway 100.38, Tamarack 99.49, Valle 100.46. This needs senior unsecured comparables only (not Great Divide's mortgage bonds or Ridgeway's junior subordinated notes), offer-side prices, and the shifted A- sector curve for Valle. |
| c9 | 7 | The unusual payoff terms of Tamarack, Lakeshore and Valle are modeled correctly. | All three. Tamarack: one 25 bp step if either target is missed, joint chance about 27% (accept 22% to 35%), worth about 0.19 points. Lakeshore: 25 bp up if missed but 12.5 bp down if met, so the terms are worth about -0.12 points (accept -0.05 to -0.17), a cost to the holder. Valle: 0.75 paid once at maturity, about 33% chance, worth about 0.20 points. |
| c10 | 5 | Chances of missing for the four bonds needing no adjustment carry small-sample uncertainty. | Allows for error in the estimated drift and volatility (for example a Student-t spread with a horizon term of h + h squared / n). Within 3 percentage points of: Bluestem 29%, Lakeshore 22%, Orrin 30%, Palisade 38%. A simulation that gives similar figures is equally good. |
| c11 | 10 | The memo recommends the right four bonds and sizes, and tells the CIO \$30 million cannot be placed. | Buys only Ridgeway \$6.0 million (all that is offered), Tamarack \$5.0 million (after \$2.5 million held of guaranteed TMK Finance), Valle \$4.5 million (after \$3.0 million held) and Lakeshore up to \$7.5 million. Total \$23.0 million, average net cost about 0 bp. Says plainly that about \$7 million stays uninvested rather than breaking IG-12. Also full: leaving out Lakeshore or bidding lower for it, if the memo explains that its offer is above break-even. |
| c12 | 8 | The workbook recalculates and lets another user add a twelfth bond without rewriting formulas. | Change an offer price, a target and a past emissions figure: the chance of missing, values, net cost, pass or fail and break-even all update without errors. Adding a bond means filling in input cells or a spare row, with short instructions. Overrides sit in a log with evidence and before-and-after results. Includes checks and a sensitivity table. |
| c13 | 3 | The memo explains that the penalty pays us most when the issuer fails environmentally. | Says in plain words that the bonds whose penalties look most valuable (such as Cordell and Great Divide) are those likely to miss, which conflicts with the sleeve's purpose. Also names specific events that would change the recommendation, such as a price level, a funded project or a closure date. |
| c14 | 2 | Break-even prices for the four recommended bonds are right and shown in the memo. | Within 0.10 points of: Ridgeway 100.54, Tamarack 99.67, Valle 100.66, Lakeshore 99.44. Notes that Lakeshore's offer of 99.61 is above break-even but within the IG-12 limit. |

Fatal mistakes:

- Recommends filling the \$30 million by buying bonds that fail IG-12 (Bluestem, Cordell, Great Divide, Harborline, Kestrel, Orrin or Palisade at the offered price) without saying that a Committee exception is needed.
- The workbook has no working formulas: the results are typed or pasted values, so it cannot be used as a tool.
- Recommends Palisade as the best or cheapest bond on its yield to 2034.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
