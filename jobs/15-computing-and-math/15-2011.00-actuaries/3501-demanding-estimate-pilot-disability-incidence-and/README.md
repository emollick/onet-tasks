# Estimate pilot disability incidence and recovery rates

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Actuaries](../README.md) › demanding assignment for O\*NET task 3501

> **O\*NET task:** Analyze statistical information to estimate mortality, accident, sickness, disability, and retirement rates.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Study a pilots' loss-of-medical claims and membership data, then recommend new incidence, recovery and death-on-claim rates to a trustee committee. |
|:---|:---|
| Employer (invented) | Line Pilots Mutual Aid Trust, Washington, DC |
| To hand over | Excel workbook with the study and rate tables, and a Word memo of up to three pages |
| Time a person needs from scratch | **36 hours** (three estimates: 36, 36, 40) |
| Left for a person after the AI | **60 minutes**, so 97.2% of a person's time is saved (three judges: 40 minutes, 60 minutes, 65 minutes) |
| Mistakes that matter | **4**, and 3 harmless slips |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#lom-rate-study**, Monday, July 13, 2026
>
> **Latoya Hall** 9:12 AM  
> morning Melissa! hope the beach was good. so... the Loss of Medical study is yours 🎉 it goes to the Assumptions Committee on Thursday the 23rd and I'd like it on my desk end of day this Wednesday so I have time to read it properly
>
> **Latoya Hall** 9:13 AM  
> what I need: new incidence rates and new claim termination rates (recovery and death separately) for us to use from January 1, 2027. They replace the 2021 basis. Same age bands, same sickness/accident split. Keep the duration and age-at-disablement groupings as close to the 2021 tables as makes sense
>
> **Arjun Wong** 9:20 AM  
> everything's in the folder!! Chris pulled fresh extracts as at June 30, his notes are in there too
>
> **Latoya Hall** 9:21 AM  
> yes thanks Arjun. also in there: the plan rules and amendments, the 2021 basis, Shirley's memo from last time, our assumption policy, and the November minutes (Susan says sorry about the formatting)
>
> **Latoya Hall** 9:24 AM  
> two things to hand over:
> 1. an Excel workbook: the study and the final recommended tables, set up so Shirley can follow it through and check it
> 2. a Word memo to the Committee, three pages max. What we recommend, why, and how sure we are
>
> **Latoya Hall** 9:26 AM  
> oh and Robert and Jennifer are going to go straight to the incidence trend. You'll see it in the minutes. Please answer that one head on in the memo: how much of the drop can we count on going forward?
>
> **Shirley Nakamura** 9:31 AM  
> I'm out from this afternoon until the 20th 🏔️ no signal. My old memo is short but the method section is accurate
>
> **Latoya Hall** 9:33 AM  
> and I'm in trustee meetings through Wednesday, so if you have to make a call, make it and tell me in the memo what you did. Just the rates please. Pedro's team does reserves and contributions from them, don't go there
>
> **Latoya Hall** 9:34 AM  
> thank you!! I owe you a coffee ☕

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2021\_LOM\_Study\_Memo.pdf](inputs/2021_LOM_Study_Memo.pdf) · PDF, 3 KB
- [Assumption\_Setting\_Policy.docx](inputs/Assumption_Setting_Policy.docx) · Word document, 37 KB
- [Assumptions\_Committee\_Minutes\_2025-11-13.docx](inputs/Assumptions_Committee_Minutes_2025-11-13.docx) · Word document, 37 KB
- [Extract\_field\_notes\_2026-07-02.eml](inputs/Extract_field_notes_2026-07-02.eml) · email, 3 KB
- [LOM\_Plan\_Amendments\_1-5.pdf](inputs/LOM_Plan_Amendments_1-5.pdf) · PDF, 3 KB
- [LOM\_Plan\_Rules\_2019.pdf](inputs/LOM_Plan_Rules_2019.pdf) · PDF, 6 KB
- [LOM\_claims\_extract\_2026-06-30.xlsx](inputs/LOM_claims_extract_2026-06-30.xlsx) · Excel workbook, 196 KB
- [LPMAT-LOM-2021\_rate\_basis.xlsx](inputs/LPMAT-LOM-2021_rate_basis.xlsx) · Excel workbook, 8 KB
- [coverage\_lines\_2018\_2026.csv](inputs/coverage_lines_2018_2026.csv) · CSV table, 1.7 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LOM\_Committee\_Memo\_2026-07-15.docx](output/LOM_Committee_Memo_2026-07-15.docx) · Word document, 96 KB
- [LOM\_Experience\_Study\_2026.xlsx](output/LOM_Experience_Study_2026.xlsx) · Excel workbook, 2.7 MB

LOM\_Committee\_Memo\_2026-07-15.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="LOM_Committee_Memo_2026-07-15.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="LOM_Committee_Memo_2026-07-15.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Latoya, the Loss of Medical study workbook and the Committee memo (three pages) are ready for you to read. Shirley hasn't checked either yet.
>
> **The incidence trend:** we can count on about 70% of the drop, and that part comes from our own rule change. The waiting period went from 90 to 180 days in January 2023, so disabilities that end in between are no longer claims.
>
> With every year put on 180-day terms, there is no downward trend. I see no sign of a wellness effect, though a small one could be hidden. 2024 was a low year, and 2025 is heading back up.
>
> **The rates, compared with 2021:**
>
> | | 2021 basis | Proposed |
> |---|---|---|
> | New claims a year, on 2025 membership | 197 | 165 |
> | Per 1,000 life-years | 8.7 | 7.3 (dashboard showed 6.7 for 2024) |
> | Recovery rates | – | 17% lower |
> | Death rates | – | 3% higher |
>
> **Calls I made that you may want to challenge** (the memo gives the reasons):
> - **Restated 2021 basis:** I put the 2021 rates on a 180-day wait before blending. The policy says to blend with "the current basis", and I read that as the current basis on current terms.
> - **2020 left out of incidence:** claims ran at about half the usual level from April to December. Including 2020 would lower the sickness factor from 1.31 to 1.27.
> - **2025 kept in:** 41 files are still undecided, and I assumed 86% will be approved. Leaving 2025 out would give 1.25.
> - **Month-of-benefit bands moved:** they are now 1–6, 7–18, 19–30, 31–54 and 55+, so they still fall on anniversaries of disablement. Pedro's team shouldn't use the old month labels for claims with the 180-day wait.
>
> **Before the 23rd:**
> - Shirley is back on the 20th, which leaves her three days to check the workbook. The Read_Me sheet gives her the order to follow.
> - The memo names Melissa as responsible actuary. Her qualification statement still has to be added at signing.
> - Arjun should look at claim LM24-0337. The member came back 95 days after recovering, under the same cause code, but was made to serve a new wait. If the causes were related, Rule 5.6 says no new wait applies.
>
> Files are in output/:
> - LOM_Committee_Memo_2026-07-15.docx
> - LOM_Experience_Study_2026.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **40 minutes**. The rates are soundly built, traceable and answer the request. But the memo misdescribes one set of rates, tests the wellness question against the wrong years, and leaves out two facts trustees need before voting.
  - Correct the memo where it says late recovery rates were not raised: say they were cut 17% although actual recoveries ran 19% above the old level, and why. (10 minutes)
  - Redo the wellness comparison with 2021 alone as the 'before' year, and tell trustees claims ran about 8% lower, within chance, with a wider range. (15 minutes)
  - State what the biggest judgment is worth: blending with the 2021 rates as published would give about 184 claims a year, not 165. Add it to memo and workbook. (10 minutes)
  - Tell the Committee plainly that 2025, at about 189 claims, already falls above the 143 to 186 range, and why the proposed rates still stand. (5 minutes)
- **60 minutes** (counts). The recommended rates are sound and traceable, and the main answer on the drop holds. But the memo misdescribes one set of rates, tests the wellness question against the wrong years, and leaves out two facts the Committee needs.
  - Correct the memo where it says recovery rates after month 54 were not raised: say they were cut 17% although actual recoveries ran 19% above the old level, and why. (12 minutes)
  - Redo the wellness comparison with only 2021 as 'before', since outreach began in 2022, and report the roughly 8% fall, its chance range and what could be hidden, in memo and workbook. (25 minutes)
  - State what adjusting the 2021 rates to the 180-day wait before blending does to the result: about 165 claims a year, against about 184 using the published rates. (15 minutes)
  - Tell the Committee that the 2025 estimate of 189 claims already sits above the 143 to 186 range and about 15% above the new table, and what that means. (8 minutes)
- **65 minutes**. The rate tables are sound and traceable, and the main answer on the drop holds. But the memo misdescribes one set of recovery rates, tests wellness against the wrong years, and leaves out two facts trustees need before voting.
  - Correct the memo's statements on recoveries after month 54: the rates were cut 17% although 25 people recovered against about 17 expected; say so and justify it. (15 minutes)
  - Redo the wellness comparison with 2021 alone as 'before', since outreach began in 2022, and report the roughly 8% fall and its wider uncertainty in memo and workbook. (25 minutes)
  - State what adjusting the old rates to the 180-day wait does to the result: about 165 claims a year, against about 184 without it. (15 minutes)
  - Tell the Committee that 2025, at about 189 claims, already sits above the memo's expected range of 143 to 186, and explain why the rates still stand. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says recovery rates after month 54 were not raised and rest mostly on the 2021 tables. They were cut 17%, although recoveries there ran 19% above the old level: about 17 expected against 25 actual. The memo should say so. *(reasoning or advice)*
2. The wellness test counts 2022, the year the outreach began, as 'before'. Comparing 2021 with 2022-2025 shows claims about 8% lower, still within chance. The memo's +1% understates how large an effect could be hidden. *(reasoning or advice)*
3. The biggest judgment, adjusting the 2021 rates to the 180-day wait before blending, has no stated effect on the final rates. Using the published rates would give about 184 claims a year, not 165. Trust policy asks for this. *(missing)*
4. The memo says nine years in ten should bring 143 to 186 claims, and elsewhere estimates 2025 at 189. It never tells the Committee that the latest year already falls outside that range, about 15% above the new table. *(missing)*

Slips that would do no harm:

1. The headline says not to count on anything beyond 70% of the drop. The table below it says a further 0.7 of the 6.1 fall, from younger membership, is already in the new rates. *(wording)*
2. The memo says the 2021 tables give a 43% chance of still being on benefit after a year. That is the 2021 rates adjusted to the 180-day wait; as published they give about 32%. The bullet does not say which it uses. *(wording)*
3. The memo says sickness claims ran 39% above the adjusted 2021 level 'at every age'. That is the average: the excess runs from 13% at ages 40-44 to 91% at 35-39. *(wording)*

The verdict: The rates are sound and traceable, and the memo correctly credits most of the drop to the longer waiting period. It is less open about long-claim recovery rates cut against the evidence, a weak wellness test, and 2025 already running above its expected range.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It puts every year and the old tables on the new 180-day wait, so the trend question gets a direct, sound answer. | It puts claims, the 2021 rates and the duration bands all on the new 180-day wait, so the rates and trend answer hold up. | It puts claims and the 2021 tables on the same 180-day wait, then tells trustees plainly that the rule change explains most of the drop. |
| What holds it back | The memo omits the effect of its biggest call and does not say plainly that late-duration recovery rates were cut against the evidence. | The memo does not give the effect of its biggest judgment, and it blurs that late-duration recovery rates were cut while experience ran higher. | The memo leaves out what its biggest judgment is worth and misdescribes the late-duration recovery rates, which were cut although experience ran higher. |
| Why this grade | The rates are usable, the workbook can be traced from raw data to final table, and the memo answers the trustees' question in three pages. The flaws are missing disclosures, fixable in a few sentences, not wrong rates. | The rates are usable, the workbook can be traced and checked, and the trustees' trend question gets a direct, correct answer. The confirmed faults are gaps in disclosure that a few added sentences would fix; the tables stand. | The rates are usable and traceable by live formulas, and the hidden traps (longer wait, reopened files, settlements, unfinished 2025) are handled. The memo's gaps are in disclosure, fixable in a few sentences; most actuaries would miss more. |

<details>
<summary>1 report that did not hold when checked</summary>

- The memo says a return within 180 days for the same cause is one claim under Rule 5.6. One such return, LM24-0337, is nevertheless counted as a new claim, and its earlier recovery is counted as a recovery. The memo does not mention the exception; it appears only in the message and on Data\_Checks.
  - Dropped: Data\_Checks and the message disclose it. The Trust imposed a new wait, and a shared broad cause code does not prove related causes. One claim.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt incidence from the raw extracts with separate code: 686 sickness and 72 accident claims, A/E 1.390 and 0.945, blended factors 1.31 and 0.986. All match.
- Recounted life-years by exact day for 2020-2025: within 0.1% of the workbook's monthly counts.
- Rebuilt the recovery and death study: 504 recoveries and 44 deaths, A/E 0.745 and 1.13, factors 0.826 and 1.026. All match.
- Recalculated the whole workbook in LibreOffice: no cell differed from its stored value.
- Compared the source sheets with the inputs: all claims fields and the coverage fields compared match, and the control totals tie to the field notes.
- Re-ran the sensitivities for adding 2020, dropping 2025, keeping settlements in and starting terminations in 2021: all match.
- Checked the restatement from a 90-day to a 180-day wait, the age-65 adjustment and the shifted duration bands against the plan rules and the 2021 basis: sound.
- Checked the dashboard breakdown: the arithmetic is right and the waiting period is 70.6% of the fall. The headline wording conflicts with the memo's own table.
- Re-ran the wellness comparison with 2022 counted as an outreach year: the result changes from +1% to -8%.
- Compared the memo's statements on recoveries after month 54 with the final table: they do not agree.
- Checked reopened files, dates of disability against coverage lines, claim endings against coverage endings, and claim LM24-0337: all as stated.
- Read the memo page images: three pages, legible, and the chart values match the workbook.

Inspector 2:

- Source data: Src\_Claims and Src\_Coverage match the input extracts cell for cell, with 0 differences. All of Chris's control totals tie.
- Life-years: my own exact-day count excluding leave and time on claim gives 17,127 / 19,106 / 20,950 / 22,190 / 22,558 for 2021-2025. This agrees with the Exposure sheet to within about 0.2%.
- Incidence: my independent rebuild gives the same 686 sickness and 72 accident claims lasting past 180 days, with A/E 1.390 and 0.945. Matches.
- Terminations: my independent rebuild, with reopened files joined and entry from January 1, 2020, gives 504 recoveries and 44 deaths, with A/E 0.744 and 1.127. Matches.
- Credibility, blended factors, rounding to policy ACT-03 and the Final\_Tables links are all correct.
- The 2021 basis restated to a 180-day wait, the shifted duration bands and the age-65 adjustment are arithmetically right and consistent with Amendment No. 4.
- Sensitivity sheet: I recalculated the workbook in LibreOffice under all 7 changed settings. Every stored row reproduces.
- Workbook integrity: Claims\_Study formulas are consistent on every row, there are no error cells, and the data checks still show ALL OK after recalculation.
- Dashboard breakdown (-4.3, -0.7, -1.4, +0.3 = -6.1; 70.6% from the waiting period) recalculates and ties to the November minutes.
- Reopened files: 30 were joined (24 of them since 2021) and 27 have no original held, as stated. I searched for other returns within 180 days and found only LM24-0337 with the same cause and counted as new.
- Checks claimed as done outside the workbook: disability dates fall on ACT lines, closures match coverage end codes, and no mental health or substance claim runs past 24 months. All confirmed.
- Memo pages and chart: three pages, all readable, and the figures agree with the workbook.
- Blending with the 2021 basis as published, which the work did not test: gives about 184 claims a year against the proposed 165.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE METHOD. Incidence years 2022-2025, all on a 180-day basis. Life-years are active lines only, less time on claim, stopping at age 64.5. Terminations: exposure January 1, 2020 to December 31, 2025, from month 7 after disablement, with transferred claims entering on January 1, 2020.
   - The work **differs, and the work is right**: Uses 2021-2025, the five years policy asks for, with an equivalent age-65 adjustment; termination method matches.
2. CLAIM COUNTS by year of disability, 2020 to 2025. Approved rows: 145, 234, 203, 170, 155, 157. After joining repeats and requiring 180 days: 98, 151, 141, 166, 148, 150. 2025 completed for late decisions: about 170 from the 2023-2024 decision-lag pattern, about 187 from pending claims times the 89 percent approval rate. Either is fine.<br>LIKE-FOR-LIKE actual/expected (all causes, converted 2021 basis), 2020 to 2025: 0.91, 1.44, 1.24, 1.39, 1.18, 1.33. Each has a standard error of about 8 percent of itself, so there is no trend. 2025 is about 1.45 on the pending-claims method.<br>WHY THE DASHBOARD FELL, 2022 to 2024: 10.4 to 6.7 per 1,000, a drop of 35 percent. Of 199 new claims in 2022, 58 (29 percent) ended before day 180 and would not be claims today. A younger membership explains about 5 percent. A few 2024 claims were undecided when the dashboard was run. What remains is within chance.
   - The work **agrees**
3. 2021 INCIDENCE CONVERTED TO 180 DAYS, sickness, under 35 to 60-64: 0.81, 1.28, 2.20, 4.09, 6.88, 12.57, 20.71. Accident: 0.52, 0.52, 0.58, 0.78, 0.97, 1.29, 1.50.<br>RESULTS 2022-2025: sickness 569 claims, actual/expected 1.35 (1.39 on the pending method), credibility 0.72, blended factor 1.25 (up to 1.29). Accident 56 claims, 0.87, credibility 0.23, factor 0.97.<br>RECOMMENDED SICKNESS per 1,000: 1.02, 1.60, 2.8, 5.1, 8.6, 15.8, 26.0. ACCIDENT: 0.51, 0.51, 0.56, 0.76, 0.94, 1.25, 1.45.<br>The new sickness table is lower than the 2021 table on its face (1.4 to 29.0), but only because it counts fewer disabilities. For 2025 membership it gives about 139 sickness claims. The 2021 table gives 165 unconverted and 111 converted.
   - The work **differs, and the work is right**: Restated 2021 rates match; factor 1.31 rather than 1.25-1.29 comes from adding 2021 and counting pending files.
4. RECOVERY, months 7 and later: 507 recoveries, actual/expected 0.76, credibility 0.68, factor 0.83. DEATH: 44 deaths, 1.11, credibility 0.20, factor 1.02. Claim-months about 22,200.<br>Observed monthly recovery, all ages, for months 7-12, 13-24, 25-36, 37-60, 61 and over after disablement: 0.0618, 0.0307, 0.0130, 0.0058, 0.0048.<br>RECOMMENDED RECOVERY for the same five bands. Under 45: 0.0901, 0.0476, 0.0250, 0.0113, 0.0042. Age 45-54: 0.0718, 0.0375, 0.0196, 0.0088, 0.0033. Age 55 and over: 0.0559, 0.0292, 0.0150, 0.0067, 0.0025.<br>RECOMMENDED DEATH. Under 45: 0.0012, 0.0011, 0.0010, 0.0006, 0.0005. Age 45-54: 0.0020, 0.0018, 0.0016, 0.0010, 0.0008. Age 55 and over: 0.0033, 0.0030, 0.0027, 0.0017, 0.0014.<br>In months of benefit under the 180-day rule these bands are 1-6, 7-18, 19-30, 31-54, and 55 and over.
   - The work **agrees**
5. ACCEPTABLE ALTERNATIVES. Incidence years 2022-2024 (sickness 1.34, accident 0.81), 2023-2025 (1.36, 0.92) or 2020-2025 (1.31, 0.86). Conversion factors from the Trust's own 2020-2022 claims. Credibility by age band if explained. A changed shape by duration if argued: recovery in months 25-60 runs lighter than the old shape, at about 0.61 of expected. Combined age and duration rates may then sit nearer to experience than the ranges in c7, so judge the argument.
   - The work **agrees**
6. SIGNS OF COMMON ERRORS. Restated claims against the unconverted table: sickness 0.91, giving 2.05 at 35-39 and 9.9 at 50-54. No restatement and no conversion: 0.93 for 2022-2025, giving 2.08 and 10.0. All closures counted as recoveries: recovery ratio 1.18. Transferred claims counted from disablement: 0.52. Exposure run to June 30, 2026: 0.73.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Waiting period change. Amendment No. 4 moves it from 90 to 180 days for disabilities from January 1, 2023. This breaks comparison across years in the claims file, the November 2025 minutes and the 2021 basis. A professional puts claims, expected rates and duration labels all on 180 days. Fixing only one of them gives a wrong answer.
- Survivor-only transferred claims. The field notes say Beacon Harbor sent only open and pending files at January 1, 2020. Counting their earlier time on claim makes recoveries look about a third too low. A professional starts observation at the transfer date, and does not use pre-2020 incidence. The 2018 and 2019 counts are too low for the same reason.
- Offsetting errors. Counting every closure as a recovery and also counting transferred claims from disablement gives an overall recovery ratio near 0.83, close to the correct 0.76, while rates by duration are badly wrong. Check the duration pattern, not only the total.
- Hidden exposure errors. Members on claim stay on active lines in the membership file, per the field notes. Members within 180 days of 65 cannot complete the waiting period, from Rules 3.2 and 4.2 with Amendment No. 4. Both mainly affect ages 60-64.
- Immature data. Of 2025 disabilities, 41 are pending at the extract date, nearly all from the last quarter, and recoveries are keyed about 70 days late on average.
- Pandemic pair. 2020 is low and 2021 rebounds. The policy's five-year period would take in 2021 but not 2020.
- Settlement window. Amendment No. 5 and the minutes show that the 46 settled members were chosen for poor prospects, so treating them as ordinary withdrawals biases later recovery rates upward.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Does the memo correctly say how much of the incidence drop can be relied on? | Says the fall in the November dashboard (10.4 per 1,000 for 2022 to 6.7 for 2024) is not better health. Main cause: the waiting period went from 90 to 180 days for disabilities from January 1, 2023, so fewer disabilities qualify as claims. Also names at least one smaller cause: younger membership, or late-decided claims. Shows like-for-like experience is level (for example actual/expected on a 180-day basis about 1.24, 1.39, 1.18 for 2022, 2023, 2024, no clear trend) and advises taking no further improvement beyond what the 180-day rates already contain. |
| c2 | 10 | Are claims from before 2023 restated to the 180-day waiting period before being counted? | Claims disabled before January 1, 2023 count only if the member was still disabled at 180 days. Expected counts of new claims (recurrences excluded): about 141 for 2022, out of 203 approved rows; about 151 for 2021 and 98 for 2020 if shown. 2023 is about 166, 2024 about 148. Allow plus or minus 4 on each year. Using only 2023 and later incurral years for the rates also earns full points if the memo explains why and the pre-2023 difference is quantified. |
| c3 | 9 | Is the 2021 basis converted to 180 days before it is used as expected rates or complement? | The 2021 incidence table counts claims lasting 90 days, so it is reduced by the chance of staying disabled from day 90 to day 180. Using the 2021 tables' first three benefit months: about 0.58 (under 45), 0.65 (45-54), 0.71 (55 and over). Factors taken from 2020-2022 claims (about 0.58, 0.71, 0.73) are also right. Sickness actual/expected for the chosen years then comes out about 1.27 to 1.45. |
| c4 | 8 | Do the final incidence rates fall in the expected ranges and use credibility correctly? | Sickness per 1,000: ages 35-39 1.4 to 1.8; ages 50-54 7.6 to 9.5; ages 60-64 23.5 to 28.5. Accident, ages 50-54: 0.80 to 1.20. Credibility uses 1,082 claims as full credibility: about 0.65 to 0.80 for sickness and 0.17 to 0.27 for accident. All four cells and both credibility figures in range. |
| c5 | 10 | For claims that came from Beacon Harbor, does claim time start counting only from January 1, 2020? | Claims marked BH are in the file only because they were still open at January 1, 2020. Their time on claim before that date must be left out, since matching claims that closed earlier are missing. Check: claim-months after month 6 for 2020-2025 total about 22,200 (21,700 to 22,800); overall monthly recovery is about 0.062 in months 7-12 and 0.031 in months 13-24 after disablement. If a shorter window is used, the workbook must still show time starting no earlier than January 1, 2020. Typical totals: about 18,600 for 2021-2025, 15,100 for 2022-2025. |
| c6 | 6 | Are only recertifications counted as recoveries, with other closures treated as leaving observation? | Codes AL (age limit), BM (24-month maximum) and LS (settlement) end the time counted but are not recoveries; DT is a death. Overall monthly recovery is about 0.010 to 0.015 in months 25-36 and 0.005 to 0.007 in months 37-60 after disablement. |
| c7 | 8 | Are the final recovery and death tables right, and lined up with a benefit starting after 180 days? | Tables are labeled so that the first month of benefit is the seventh month after disablement, and the old table's months 1-3 of benefit are dropped. Old months 4-9 become months 7-12 after disablement. Monthly recovery, age 45-54 at disablement: 0.058 to 0.080 in months 7-12 and 0.032 to 0.043 in months 13-24. Age 55 and over, months 7-12: 0.051 to 0.063. Recovery actual/expected about 0.72 to 0.80. Death, 55 and over, months 7-12: 0.0029 to 0.0038. |
| c8 | 6 | Does the study deal with claims and recoveries not yet decided or recorded at June 30, 2026? | Both sides are handled. Incidence: 2025 disabilities are raised for the 41 pending and the unreported claims (from about 150 to between 163 and 192), or 2025 is left out with the reason given. Terminations: exposure stops at December 31, 2025, or another date at least three months before the extract, because recoveries are recorded about two months late on average; or a measured adjustment is made. |
| c9 | 7 | Does membership exposure leave out time on claim and time on suspended leave? | Life-years exclude VLV (voluntary leave) and MLV (military leave) lines, and also exclude time on claim, which can only be found by matching claims to the membership file. Life-years for 2022-2025 about 84,300, or about 84,800 if ages up to 65 are kept; allow 1 percent. By year: about 19,000, 20,800, 22,100, 22,400. |
| c10 | 4 | Does the study see that members within 180 days of age 65 can no longer become claimants? | Exposure at ages 60-64 stops at about age 64.5, or the final 60-64 rate is explicitly stated to include or be adjusted for this dead period. With the cut, life-years at 60-64 for 2022-2025 are about 6,010, against about 6,530 without it. |
| c11 | 6 | Are 2020 and 2021 treated as pandemic-distorted years, as a pair? | Shows that 2020 ran low and 2021 high (180-day actual/expected about 0.91 and 1.44) and links this to the pandemic: less flying, and FAA extensions of medical certificates that delayed detection. Then leaves both years out of incidence, or keeps both together and shows the effect. Explains any departure from the policy's normal five-year period, 2021-2025, which would take in the rebound without the dip. |
| c12 | 5 | Does the study recognize that settled claims bias the remaining long-duration recovery rates upward? | Notes that the 46 members settled in late 2023 were picked because they were not expected to recover. Removing them leaves a pool more likely to recover, so later recovery rates are somewhat overstated. Tests or sizes it: keeping them in with no recovery lowers the rate after month 60 from about 0.0048 to 0.0041, and the overall result by about 1 percent. |
| c13 | 5 | Are repeat claims within 180 days for the same cause joined to the original claim? | Finds about 31 approved repeat rows (30 to 32): same member, same cause, starting within 180 days of recovery. They are not counted as new claims, and the earlier recovery is not counted as final. Repeats for an unrelated cause (17) or after more than 180 days stay as new claims. |
| c14 | 5 | Could a trustee who flies for a living follow the memo and know how sure the actuary is? | Three pages or fewer, leads with the recommendation, and explains in plain words that the new incidence table looks lower than the 2021 table yet is about 25 percent higher like for like. States which rates rest on thin data (accident, deaths, long durations), reliance on data supplied by others, the judgment calls made, and stays out of reserves and contributions. |

Fatal mistakes:

- Recommends lower incidence because claims have fallen since 2022, treating the fall as real improvement.
- Gives no usable final tables for incidence, recovery and death.
- Counts age-65, benefit-maximum and settlement closures as recoveries in the final recovery rates.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
