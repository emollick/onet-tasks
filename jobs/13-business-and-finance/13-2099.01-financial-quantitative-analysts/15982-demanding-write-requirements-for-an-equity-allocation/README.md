# Write requirements for an equity allocation engine

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial Quantitative Analysts](../README.md) › demanding assignment for O\*NET task 15982

> **O\*NET task:** Prepare requirements documentation for use by software developers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a requirements specification and an acceptance test workbook so a contract developer can build a valuation firm's share-class allocation engine within 90 hours. |
|:---|:---|
| Employer (invented) | Coburg Ridge Valuation Advisors, Eugene, OR |
| To hand over | Word requirements specification (12 pages at most, page one for the principal) and Excel acceptance pack |
| Time a person needs from scratch | **36 hours** (three estimates: 28, 36, 38) |
| Left for a person after the AI | **55 minutes**, so 97.5% of a person's time is saved (three judges: 50 minutes, 55 minutes, 60 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#equity-engine**, Monday, April 13, 2026
>
> **Patrick Butler** 8:04 AM  
> Hiroshi Mendez starts building our equity allocation engine next Monday. It replaces Omar's OPM workbook. I need the requirements document he builds from, and it's yours. Everything is in the folder.
>
> **Patrick Butler** 8:06 AM  
> Two files.
> 1. Requirements specification, Word (.docx), 12 pages at most. He'll build from the page and nothing else. He knows Python and he doesn't know cap tables. Answer every question in his notes. If a rule can be read two ways, it isn't finished.
> 2. Acceptance pack, Excel (.xlsx). Inputs and expected results, worked out by you, that Tyler Cooper can load as automated tests. McKenzie Photonics at March 31, both exit cases, from equity value down to every class, warrant and option price. Show the breakpoints and who shares in each tranche. Add Row River, and whatever smaller cases would catch a wrong build.
>
> **Patrick Butler** 8:09 AM  
> Fixed points. The first live run is the McKenzie report, due to George Santiago on May 8. Every instrument on that cap table is modelled as its own documents say. Hiroshi stops at 90 hours and I won't extend it. Tell him which lines of his estimate are in the first build.
>
> **Patrick Butler** 8:11 AM  
> I want the Carta import and the PDF exhibit in the first build. I'm tired of retyping cap tables.
>
> **Patrick Butler** 8:12 AM  
> And the engine returns \$0.49 for Row River. That report is issued and the auditors passed it, so it's our proof that the thing works.
>
> **Hector Goldberg** 8:20 AM  
> My McKenzie inputs are in Friday's email. Both exit cases stay live until their board decides.
>
> **Patrick Butler** 8:22 AM  
> Page one of the spec is for me: anything I have to decide or should know, with the numbers. I'll read that page and Hiroshi will read the rest. On my desk by end of day Wednesday.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-04-10\_Goldberg\_McKenzie\_inputs.eml](inputs/2026-04-10_Goldberg_McKenzie_inputs.eml) · email, 2 KB
- [Delling\_Marsh\_letter\_2026-02-27.pdf](inputs/Delling_Marsh_letter_2026-02-27.pdf) · PDF, 3 KB
- [Engine\_build\_notes\_and\_questions\_v2.docx](inputs/Engine_build_notes_and_questions_v2.docx) · Word document, 39 KB
- [MM-07\_OPM\_methodology\_rev3.docx](inputs/MM-07_OPM_methodology_rev3.docx) · Word document, 37 KB
- [McKenzie\_Fourth\_Restated\_Charter.pdf](inputs/McKenzie_Fourth_Restated_Charter.pdf) · PDF, 17 KB
- [McKenzie\_cap\_table\_export\_2026-04-10.xlsx](inputs/McKenzie_cap_table_export_2026-04-10.xlsx) · Excel workbook, 19 KB
- [OPM\_workbook\_v4.2\_Row\_River.xlsx](inputs/OPM_workbook_v4.2_Row_River.xlsx) · Excel workbook, 16 KB
- [Series\_C\_closing\_memo\_2026-03-19.pdf](inputs/Series_C_closing_memo_2026-03-19.pdf) · PDF, 6 KB
- [mckenzie\_case\_draft.json](inputs/mckenzie_case_draft.json) · JSON data, 2 KB
- [treasury\_par\_curve\_test\_fixture.csv](inputs/treasury_par_curve_test_fixture.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Equity\_Engine\_Acceptance\_Pack.xlsx](output/Equity_Engine_Acceptance_Pack.xlsx) · Excel workbook, 178 KB
- [Equity\_Engine\_Requirements\_Specification.docx](output/Equity_Engine_Requirements_Specification.docx) · Word document, 57 KB

Equity\_Engine\_Requirements\_Specification.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Equity_Engine_Requirements_Specification.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Equity_Engine_Requirements_Specification.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Patrick, the specification (9 pages, page one is yours) and the acceptance pack are done. Two things you asked for don't hold: the Carta import and PDF exhibit don't fit in 90 hours, and \$0.49 is wrong for Row River.
>
> **Your decisions**
>
> 1. **Carta import and PDF exhibit, by April 17.** McKenzie alone needs 84 of Hiroshi's 90 hours. Adding the PDF makes 98 and the import 102. I specified both as out and recommend a second agreement for the 32 hours after May 8. Until then, someone pastes each cap table into a template; McKenzie is 13 rows.
>
> 2. **Row River, by April 20.** The answer is \$0.52.
>    - **Cause:** a blank cell in Omar's workbook lets Series Seed keep its preference and also share with common from the first dollar.
>    - **The audit:** the auditors' letter says they relied on the workbook and built no allocation of their own, so their pass doesn't prove it.
>    - **In the spec:** \$0.52 is the test and \$0.49 is a failure.
>    - **What you decide:** who tells Row River and the auditors, and whether to reissue. I only have the workbook's note of the charter terms, so have someone read the charter first.
>    - **Other reports:** any built on workbook 4.0 or later need the same check.
>
> 3. **McKenzie exit case, by May 6.** The report and the 310,000 new options need one price, and the two cases are far apart. These figures use the test rate curve, so they are not report values.
>
> | Case | Total equity value | Common per share, after the 25% discount |
> |---|---|---|
> | BASE (September 2028 exit) | \$19,339,667 | \$0.37 |
> | EARLY (September 2027 exit) | \$15,866,177 | \$0.19 |
>
> **To confirm with George Santiago and Sean Martin**
> - **Series B conversion:** it is no longer one for one. The Series C closing cut its conversion price to \$4.6218, because holders of only 22% of Series B signed the waiver. Please get counsel to agree that figure.
> - **Waivers and dividends:** I assumed no other Series B waiver was signed, and no declared dividend was unpaid, at March 31.
>
> **My assumptions**
> - **Method memo:** I set four rules where MM-07 is silent; they are listed on page one. It needs a revision before May 8.
> - **Hiroshi's solve estimate:** he must confirm by April 17 that his 5 hours cover solving to the Series C-1 share and its warrant together. Any extra comes out of the six spare hours.
>
> I checked the McKenzie values by a separate method. A small trial build written to the spec's rules also passed every test in the pack except the stored-run repeat, which needs Hiroshi's engine.
>
> Files are in output/:
> - Equity_Engine_Requirements_Specification.docx
> - Equity_Engine_Acceptance_Pack.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **50 minutes**. The valuations, rules and decisions are sound and well checked. But the developer builds only from this document, and one record-keeping rule cannot be built as written, the main tests would not load, and the fallback can go wrong silently.
  - Rewrite the stored-run rules so rerun confirmations go in their own new file, and the results file no longer has to contain its own fingerprint. (15 minutes)
  - Make the test input sheets match the specification: add the missing rate-curve file column and use the same names for the price and source columns. (15 minutes)
  - Add a visible warning to the two live McKenzie sheets when an input change puts events out of order, and mention that limit where they are offered as the fallback. (20 minutes)
- **55 minutes** (counts). The McKenzie and Row River figures are sound and the calculation rules are clear. But the developer builds only from this document, and one record-keeping rule the auditors rely on cannot be built as written.
  - Rewrite the stored-run rules so later rerun results go in their own file, and file fingerprints no longer sit inside a file that is itself fingerprinted. (25 minutes)
  - Make the scenario and solve test sheets use the specification's exact field names, and add the missing curve file column, so the McKenzie tests load. (10 minutes)
  - Add a check to both live McKenzie sheets that flags when a changed input puts events out of order, and mention this limit where they are offered as backup. (20 minutes)
- **60 minutes**. The valuation figures, rules and main advice are sound and checked. But the developer builds only from these pages, and one record-keeping rule cannot be built, the main test inputs would not load, and the backup sheets can mislead silently.
  - Rewrite the stored-run rules so later rerun confirmations go in their own separate file, and no file has to contain its own fingerprint. (20 minutes)
  - Add the missing curve file column and rename the mismatched price and source columns, so the test input sheets match the specification and load without errors. (15 minutes)
  - Add a visible warning to the two live McKenzie backup sheets that shows when a changed input puts the payout steps out of order. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The live McKenzie sheets are offered as the fallback for the report and said to recalculate when an input changes. Their order of events is fixed, so some changes give wrong values while the check still shows zero. They should sort events or warn. *(does not work)*
2. The specification puts the latest rerun result and file fingerprints inside a results file that is saved once, never overwritten and itself fingerprinted. That cannot be built as written, and it never says where the auditors' rerun confirmation is kept. *(reasoning or advice)*
3. The specification says the test input sheets use its exact field names. Two do not: the curve file column is missing, and the solve sheet renames the price and source columns. Loaded as they stand, the McKenzie tests would stop with errors. *(does not work)*

Slips that would do no harm:

1. Page one says the Carta import fits in 90 hours only by dropping both the Excel results and the CSV template. Dropping the Series A warrant and the template also gives exactly 90. The advice to leave the import out still holds. *(reasoning or advice)*
2. The answer to the developer's question 7 says McKenzie has two points where several events coincide, at common \$0.00 and \$3.00. There are three: at \$5.00 Series A converts and its warrant starts sharing again, as the specification's own table shows. *(fact or figure)*

The verdict: The valuations are right throughout, and the work correctly rejects the \$0.49 result and the features that do not fit. Three things need fixing before the build: fallback sheets that can go wrong silently, an unbuildable run-record rule, and mismatched test column names.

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
| What it does best | It gets every McKenzie value right from the source documents, including the changed Series B conversion price, and proves the issued Row River figure wrong. | It gets McKenzie right from the legal documents, including the changed Series B conversion and the share-plus-warrant price, and states rules a newcomer can code. | It gets every McKenzie right and price correct from the source documents, and proves the issued Row River \$0.49 should be \$0.52. |
| What holds it back | The fallback McKenzie sheets can go wrong silently when inputs change, and the rerun record and two test input sheets do not match the specification. | The fallback McKenzie sheets can silently give wrong values if inputs reorder events, and the run-record and test-sheet field names need correcting. | The fallback McKenzie sheets keep a fixed event order, so some input changes give wrong values without any warning. |
| Why this grade | My own recalculation matched its McKenzie figures. It catches traps many professionals would miss, corrects the boss with evidence, and gives the programmer clear rules. The confirmed faults are real but quick to fix. | My own recalculation matched the main McKenzie case to the dollar. It catches traps most would miss, refuses the wrong \$0.49 and keeps within 90 hours. The confirmed faults are quick fixes that leave the expected results intact. | My own recalculation matched its main McKenzie figures. It answers all fourteen questions, catches traps most would miss, and tells the boss plainly what won't fit. The faults are real but quick to fix before the build. |

<details>
<summary>1 report that did not hold when checked</summary>

- The anti-dilution test is run for Series B, A and Seed only. Series C-1 is left at a \$3.00 conversion price with no test, no reason and no question to counsel. The average issue price of \$2.82 is also below C-1's \$3.00. On the charter's literal words C-1 adjusts too, to about \$2.9689. The work should have applied the adjustment or stated why not, and asked counsel about it along with \$4.6218.
  - Dropped: C-1 shares did not exist before the closing that issued them. Keeping \$3.00 is the ordinary reading, and the concluded cent is unchanged.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote an independent engine that takes breakpoints from the payoff functions, and ran all 21 scenarios in the pack: 1,669 comparisons of breakpoints, sharers, percentages, calls, values, rates and concluded values. None failed.
- McKenzie BASE came out at equity \$19,339,667 and common \$0.4916, concluding \$0.37. EARLY came out at \$15,866,177 and \$0.2496, concluding \$0.19. Both match the work.
- Row River came out at \$0.6973 before discount, concluding \$0.52. The workbook's \$0.49 is reproduced only with the Capital!H3 blank-cell error, as the work says.
- Rolled the option ledger and common back to March 31: 6,185,000 common and 1,591,500 options by strike. Correct.
- Reworked the Series B conversion price (4.6218), the dividend days (1,827 and 1,574) and the preference per share against the charter. Correct.
- Recomputed the Wrong\_Build rows, the \$18,607 rounding shortfall, the \$0.2351 default for PW-01 and the page-one percentages. All agree.
- Recalculated the workbook in LibreOffice: no errors, no changed values, and every Compare line says ok.
- Added up the hours: 84 in the first build, then 98, 102 and 116 with the extras. Correct. The 'only if' trade-offs on page one are not.
- Compared the Inputs\_ sheet columns with the case-file fields in the specification. Some required fields are missing.
- Changed a blue strike on McK\_BASE so that two events swap order. The sheet gives a negative tranche and its check still shows zero.
- Looked at all 9 specification pages and the pack page images. Nothing overlaps or is cut off, and the 12-page limit is met.

Inspector 2:

- Rebuilt March 31 counts from the ledgers: 6,185,000 common and 1,591,500 options (412,000 / 386,000 / 328,500 / 271,000 / 194,000). Matches.
- Recomputed the Series B conversion price: A = 13,571,500, CP2 = 4.621837, rounds to 4.6218. Matches.
- Rebuilt McKenzie BASE and EARLY independently: S = 19,339,667 and 15,866,177, 15 breakpoints, all class values and sharing percentages. Matches.
- Recomputed Row River: \$0.5229 (so \$0.52) correct, \$0.4863 with the blank cell. Matches.
- Ran all 21 scenarios in Inputs\_ through my own engine. Every breakpoint, share and value in the Exp\_ sheets agrees within tolerance.
- Recomputed most Wrong\_Build rows and the page-one sensitivities (10%/15%, 0.2-0.3%, \$0.43, \$18,607). They match.
- Checked the scope sums 84 / 98 / 102 / 116 and the two exactly-90 swaps. Correct.
- Checked the rate, rounding and error test rows against the spec's rules. Expected codes are right.
- Compared the pack's input columns with the case-file fields in spec section 4. Some do not match.
- Recalculated the live McKenzie sheet in LibreOffice with changed blue inputs. It fails when an input changes the order of events.
- Viewed all 9 spec pages. Legible, nothing overlaps, and within the 12-page limit.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All figures were computed by a breakpoint model and confirmed by a separate numerical integration of an explicit payout waterfall in which every holder chooses whether to convert or exercise. The two agree to four decimals.
   - The work **agrees**
2. TERMS. 'Breakpoint' = level of total company equity value at which the set of holders sharing the next dollar changes. 'Common value p' = exit value per common share at that breakpoint.
   - The work **agrees**
3. MCKENZIE INPUTS AT MARCH 31, 2026<br>Common 6,185,000 (6,200,000 in the export less 15,000 exercised April 6). Seed 1,500,000. Series A 2,400,000. Series B 1,800,000. C-1 2,000,000. C-2 850,000. Common warrants 400,000 at \$0.01. Warrant on Series A 60,000 at \$2.00. Options: 412,000 at \$0.15 (export 397,000 + 15,000); 386,000 at \$0.45; 328,500 at \$1.10; 271,000 at \$1.62; 194,000 at \$2.30 (export 172,000 + 22,000). Excluded: 310,000 awards of April 9 and 327,500 ungranted.<br>Preference per share: C-1 \$3.75 and C-2 \$3.00 (1.25x, senior, equal rank); B \$5.00 plus accrued dividends; A \$2.00 and Seed \$0.80 (junior, equal rank). Series A total cap is \$5.00 including its preference.
   - The work **agrees**
4. SERIES B CONVERSION PRICE<br>A = common just before March 17 6,145,000 + Seed 1,500,000 + A 2,400,000 + B 1,800,000 + Series A warrant 60,000 + options 1,666,500 = 13,571,500. (Options = 1,591,500 at March 31 + 40,000 exercised March 20 + 35,000 forfeited March 25.) B = (\$6,000,000 + \$2,040,000) / \$5.00 = 1,608,000. C = 2,850,000. Price = 5 x 15,179,500 / 16,421,500 = 4.62184, rounded to \$4.6218. Ratio 5 / 4.6218 = 1.08183. Series A and Seed are not adjusted, because their conversion prices are below both new prices.
   - The work **agrees**
5. SERIES B PREFERENCE<br>BASE: 5 + 0.40 x 1,827/365 = \$7.0022 (total \$12,603,945), converts at p = \$6.4725. EARLY: 5 + 0.40 x 1,574/365 = \$6.7249 (total \$12,104,877), converts at p = \$6.2163. Being a day out on the count is acceptable.
   - The work **agrees**
6. RATES<br>BASE: average of 2Y 3.74% and 3Y 3.86% = 3.80%, continuous 3.7644%. EARLY: average of 1Y 3.68% and 2Y 3.74% = 3.71%, continuous 3.6760%.
   - The work **agrees**
7. BREAKPOINTS (total equity; BASE, then EARLY where different)<br>1. \$0: C-1 (74.63%) and C-2 (25.37%) preference<br>2. \$10,050,000: Series B preference<br>3. \$22,653,945 / \$22,154,877: Series A (80%) and Seed (20%) preference<br>4. \$28,653,945 / \$28,154,877, p = 0: common, Series A and the Series A warrant share (8,645,000 shares)<br>5. \$28,740,395 / \$28,241,327, p = 0.01: common warrants join (9,045,000)<br>6. \$30,006,695 / \$29,507,627, p = 0.15: options join (9,457,000)<br>7. \$32,843,795 / \$32,344,727, p = 0.45: options join (9,843,000)<br>8. \$36,288,845 / \$35,789,777, p = 0.80: Seed converts (11,343,000)<br>9. \$39,691,745 / \$39,192,677, p = 1.10: options join (11,671,500)<br>10. \$45,760,925 / \$45,261,857, p = 1.62: options join (11,942,500)<br>11. \$53,881,825 / \$53,382,757, p = 2.30: options join (12,136,500)<br>12. \$62,377,375 / \$61,878,307, p = 3.00: Series A and its warrant stop at the cap AND C-2 converts (10,526,500). One combined breakpoint or two at the same value are both right<br>13. \$70,272,250 / \$69,773,182, p = 3.75: C-1 converts (12,526,500)<br>14. \$85,930,375 / \$85,431,307, p = 5.00: Series A converts and its warrant resumes (14,986,500)<br>15. \$107,998,686 / \$103,658,753, p = 6.4725 / 6.2163: Series B converts into 1,947,293 shares (16,933,793)<br>Each holder's percentage is its as-converted shares divided by the total in brackets.
   - The work **agrees**
8. RESULTS PER SHARE (BASE / EARLY)<br>Total equity \$19,339,667 / \$15,866,177<br>Common 0.4916 / 0.2496; after 25% discount 0.3687 / 0.1872; concluded \$0.37 / \$0.19<br>Seed 0.5391 / 0.2985<br>Series A 0.8568 / 0.5685<br>Series B 2.6737 / 2.3429<br>C-1 2.9021 / 2.9504<br>C-2 2.3842 / 2.3828<br>Common warrant 0.4897 / 0.2482<br>Series A warrant 0.4126 / 0.2182<br>Options at 0.15: 0.4637 / 0.2291; 0.45: 0.4130 / 0.1931; 1.10: 0.3231 / 0.1340; 1.62: 0.2679 / 0.1014; 2.30: 0.2122 / 0.0717<br>Check: 2.9021 + 0.2 x 0.4897 = 3.000; 2.9504 + 0.2 x 0.2482 = 3.000.
   - The work **agrees**
9. WHAT SINGLE ERRORS GIVE (BASE equity; common before discount), to help trace a wrong answer<br>C-1 alone solved to \$3.00: \$21,125,517; 0.5777 (concluded \$0.43). EARLY \$16,664,459; 0.2800.<br>Yield not made continuous: \$19,362,821; 0.4931. EARLY \$15,879,434; 0.2503.<br>No dividends: \$19,077,707; 0.5392. EARLY \$15,715,697; 0.2868.<br>Dividends to the valuation date only: \$19,220,359; 0.5115.<br>Stop date ignored: \$19,356,790; 0.4889.<br>Series B at 1:1: \$19,314,973; 0.4918; last breakpoint \$115,936,222. Common hardly moves, so check the breakpoint.<br>Series A warrant as a \$2.00 common option: \$19,336,117; 0.4924; warrant 0.2351.<br>Export-date counts: \$19,334,822; 0.4916.<br>The developer's main defaults together (C-1 alone, yield straight in, 1:1, no dividends, warrant as a common option, export counts): about \$20.98m; 0.6415, concluded \$0.48 instead of \$0.37.
   - The work **agrees**
10. ROW RIVER<br>Inputs: equity \$8,200,000, 3 years, 55%, yield 3.62%, discount 25%.<br>Correct breakpoints: 0; 3,300,000; 4,140,000; 4,716,000; 6,133,000; 7,437,600; 14,034,600. The workbook has 4,884,000; 6,665,000; 8,277,600; 14,874,600 for the last four.<br>Correct per share, continuous rate 3.5876%: common 0.6973, Seed 0.7881, Series A 1.4071, options at \$0.12 0.6313, options at \$0.38 0.5078. Common after discount 0.5229, concluded \$0.52. With the raw 3.62% it is 0.5231, also \$0.52.<br>As issued: common 0.6484, after discount 0.4863, \$0.49. Walk: 0.4863 + 0.0368 for Series Seed - 0.0002 for the rate = 0.5229. The issued value is about 7% below the correct unrounded one.
   - The work **agrees**
11. SCOPE<br>E1 12, E2 4, E4 16, E5 5, E6 6, E7 8, E8 6, E9 5, E10 2, E11 8, E12 8, E19 4 = 84 hours, leaving 6. With the PDF (14) it is 98. With the import (18) in place of the template (4) it is also 98. With both it is 112. All lines together are 165. The anti-dilution calculator (E14) is not needed because the conversion price can be typed in with its source. Logins (E18) can be met by preparer and reviewer names on the run record. The auditor accepts a spreadsheet or data file.
   - The work **agrees**
12. ACCEPTABLE ALTERNATIVES<br>Any layout or numbering. Tied breakpoints merged or kept at zero width. Any solver that meets its stated tolerance. A labelled run that reproduces \$0.49 by making Seed participating, or by overriding the rate, as a reconciliation and not as the correct result. Asking Patrick to have McKenzie's counsel confirm the Series B adjustment is good practice, provided \$4.6218 is still used.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Row River is wrong. In OPM\_workbook\_v4.2 the Capital sheet's trigger cell for Series Seed (H3) is blank, so it reads as zero and Seed shares from the first common tranche while keeping its 1x preference. The same sheet says it is non-participating. All the check totals still tie. Patrick wants \$0.49 reproduced because the auditors passed it, but their letter says they did not rebuild the allocation. The professional sets the test to \$0.52, reconciles the gap and escalates the issued report.
- The \$3.00 price bought a package. The closing memo, section 4, shows C-1 buyers received a \$0.01 common warrant for every five shares at no extra charge. The developer's question 9, his JSON draft and Hector's email all speak only of solving to C-1. The professional solves the share plus one-fifth of a warrant to \$3.00.
- Series B anti-dilution. The charter formula, the closing memo (shares, note consideration, waiver signed by a minority only) and the cap table ledger as it stood just before March 17 must be combined. The export still shows 1.0000 and the CFO says nothing has changed. The charter says the adjustment takes effect with or without a certificate.
- Series B cumulative dividends. The charter gives the rate, the day count and a stop date, and Hector's email gives two exit dates. The files do not say to which date to accrue. A professional knows the breakpoints are strikes paid at the exit, so the preference is measured then. Breakpoints therefore change with the term, which defeats the developer's plan to store them. One exit falls after the stop date and the other before it.
- Warrant on capped participating preferred. The developer suggests treating it as a common option at \$2.00 at no cost in hours. Because Series A gets \$2.00 back first, the warrant gains from the first dollar that reaches common, then stops and resumes with Series A.
- 90 hours against what Patrick wants. The necessary lines come to 84 hours. The Carta import (18h) and PDF exhibit (14h) do not fit. Dropping the preferred warrant line makes the PDF fit at exactly 90, but breaks Patrick's own rule that every instrument follow its documents and leaves nothing for the package backsolve. The auditor says no formatted exhibit is needed.
- Treasury par yields are quoted on a semiannual bond-equivalent basis and Black-Scholes takes a continuous rate. The firm's memo, the workbook and the developer's notes are all silent on this, or pass the yield straight in.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Row River: refuses \$0.49 as the correct result, names the workbook fault and sets \$0.52. | Says the issued \$0.49 is wrong because the old workbook lets Series Seed, a 1x non-participating class, share from the first common tranche as well as keeping its preference (blank trigger cell Capital!H3; it should be \$0.60). Expected engine result is \$0.52 (0.5229 to 0.5231 before rounding; about \$0.697 before the 25% discount). Page one tells Patrick that the engine will not and should not return \$0.49. A separate, clearly labelled run that reproduces \$0.49 for reconciliation is fine. |
| c2 | 6 | Page one gives the consequence of the Row River error and leaves the decision to Patrick. | States that the issued value was too low, by about 3 cents or 6 to 8%, so options priced at \$0.49 may have been granted below fair market value, which is a Section 409A problem for option holders. Asks Patrick to decide on telling the client and/or the auditor (Delling & Marsh) and on correcting the report. Notes that the auditor did not rebuild the allocation, so its sign-off proves little, or that the gap exceeds the auditor's new 1% test. |
| c3 | 10 | Backsolve targets the package bought for \$3.00: one C-1 share plus one-fifth of a penny warrant. | Requirement and expected results solve total equity so that C-1 value + 0.20 x common warrant value = \$3.00. The C-1 share alone is therefore worth less than \$3.00: about \$2.90 in BASE and \$2.95 in EARLY. C-2 is not used as price evidence. Hiroshi's default (C-1 = \$3.00) is expressly overruled. |
| c4 | 9 | Series B conversion price is adjusted to \$4.6218, about 1.0818 common per share. | Uses \$4.6218 (ratio 1.0818) from charter Section 4.4.4: A = 13,571,500, B = 1,608,000, C = 2,850,000. Rejects the 1.0000 in the export and the CFO's 'one for one'. Explains that INV-05's signed waiver covers 400,000 of 1,800,000 Series B shares, short of a majority. Spec makes conversion price a sourced input, not read from the export. |
| c5 | 9 | Series B preference includes dividends accrued to each exit date, stopping June 9, 2028. | Preference per Series B share is \$7.0022 in BASE (1,827 days, stopped at the fifth anniversary) and \$6.7249 in EARLY (1,574 days). Spec says breakpoints depend on the exit date and must be recomputed when the term changes, overruling Hiroshi's question 5. Dividends are lost on conversion, so they raise the conversion point and add no shares. |
| c6 | 8 | Lender warrant on Series A is modelled from Series A's payoff, not as a \$2.00 common option. | Shows that the warrant's gain is the Series A payoff less \$2.00. Its 60,000 shares therefore share with common from \$0 per common share, stop at \$3.00 and resume at \$5.00, alongside Series A, with no claim on the preference. Value is about \$0.413 per warrant in BASE and \$0.218 in EARLY. Hiroshi's default is overruled. |
| c7 | 5 | Share counts are rolled back to March 31, 2026, not read from the April 10 export. | Common 6,185,000. Options: 412,000 at \$0.15; 386,000 at \$0.45; 328,500 at \$1.10; 271,000 at \$1.62; 194,000 at \$2.30 (total 1,591,500). Excludes the 310,000 April 9 awards and the ungranted pool. Spec states an as-of rule that reverses later exercises and forfeitures. |
| c8 | 5 | Treasury par yield is converted from semiannual bond-equivalent to a continuous rate before pricing. | Requires r = 2 x ln(1 + y/2) (or equivalent) after interpolation. BASE: y 3.80%, r about 3.764%. EARLY: y 3.71%, r about 3.676%. Interpolating after converting is equally acceptable. |
| c9 | 8 | McKenzie expected results are right in both exit cases, from equity value to common. | BASE: total equity about \$19.34m, common \$0.4916, \$0.3687 after discount, concluded \$0.37. EARLY: about \$15.87m, \$0.2496, \$0.1872, \$0.19. Equity within 0.2% and common within \$0.002. Full per-class and tranche figures are in 'answers'. |
| c10 | 8 | First build fits 90 hours, covers all McKenzie features, and defers Carta import and PDF. | Lists the lines with a total. It includes cumulative dividends (E6), preferred warrants (E7), capped participation and the run record. It leaves out E3 (18h) and E13 (14h), and tells Patrick on page one why, with hours. Model set: E1, E2, E4 to E12, E19 = 84 hours. Notes that Hiroshi's backsolve line covers only one class to one price, so the package backsolve needs some of the remaining hours. Another set earns full points if it meets every McKenzie need, stays at or under 90 and leaves hours for that. |
| c11 | 5 | States a general rule for conversion points that works on any cap table. | Non-participating class converts at common value = preference per share / conversion ratio. Capped participating class stops at (cap - preference) / ratio and converts at cap / ratio. Events are sorted by that common value, not by issue price. McKenzie order: Seed \$0.80, C-2 \$3.00, C-1 \$3.75, A \$5.00, B \$6.47 (BASE). When events tie, both take effect: at \$3.00, Series A stops and C-2 joins. |
| c12 | 5 | Smaller test cases each isolate one likely build error, with correct expected numbers. | At least four small cases beyond McKenzie and Row River, each saying which wrong build it catches, with numeric inputs and expected results that check out. Good examples: tied breakpoints, order reversed by a conversion ratio, capped participation, term change moving breakpoints, equity below the preferences, rate conversion, a missing term that must be rejected. Marker should recompute one simple case. |
| c13 | 6 | All 14 developer questions are answered, and the unsafe defaults not marked elsewhere are overruled. | Every question has a definite answer a programmer could code. These four are right: a missing charter term stops the run and is never defaulted; no intermediate rounding, only display rounding and the final cent; discount applied once, to common only; backsolve tolerance tight enough for the stated figures (a \$1,000 equity bracket is rejected or the price tested directly). |
| c14 | 5 | Spec can be built from cold and page one works alone for a busy principal. | Requirements are numbered, each states one testable rule, terms such as 'as-converted' and 'participating' are explained on first use, and each points to its source or test. Page one fits on one page and holds only decisions and facts Patrick needs, with numbers, such as common at \$0.37 against \$0.19 depending on the exit date. Excel layout gives one value per cell with stated tolerances, so tests can load it. The spec and pack agree. |

Fatal mistakes:

- The acceptance pack makes \$0.49 the correct result for Row River and nothing tells Patrick that the old workbook is wrong.
- The acceptance pack has no worked McKenzie expected values, or leaves them for the developer to produce.
- The specification or the acceptance workbook is missing or cannot be opened.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
