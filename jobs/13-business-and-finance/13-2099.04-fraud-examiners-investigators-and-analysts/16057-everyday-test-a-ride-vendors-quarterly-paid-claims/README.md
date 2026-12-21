# Test a ride vendor's quarterly paid claims

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Fraud Examiners, Investigators and Analysts](../README.md) › everyday assignment for O\*NET task 16057

> **O\*NET task:** Analyze financial data to detect irregularities in areas such as billing trends, financial relationships, and regulatory compliance procedures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Test every second-quarter ride claim paid to one medical transport vendor against billing rules, and build a workbook of exceptions, totals, trends and clusters. |
|:---|:---|
| Employer (invented) | Clark Fork Ride Coordination, Missoula, MT |
| To hand over | Excel workbook |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Leticia Rios <lrios@clarkforkrides.org>  
> **To:** Albert Begay <abegay@clarkforkrides.org>  
> **Date:** Tuesday, July 14, 2026, 8:52 AM  
> **Subject:** Fwd: Sapphire Ridge Q2 files
>
> Morning Albert,
>
> Sapphire Ridge is up for this quarter's post-pay review. Debra pulled everything, see below. Can you run all their Q2 paid legs against Section 6 and put together the usual workbook (one .xlsx)?
>
> - The leg-level schedule: every leg that fails, with claim number, trip ID, date, member, driver, unit, codes, paid, payable and amount at issue. This tab goes to the vendor as is, so keep our own analysis off it.
> - Totals by reason code and by month of service.
> - Trends: Sapphire Ridge month by month against the other five vendors combined, Apr 2025 on. I'd like to see what moved and when.
> - Where it clusters. If a code is mostly one driver or a handful of members, show me that.
>
> No memo needed. A few lines at the top of the totals tab saying what you found is plenty. I'm walking the health plan through it on the 22nd, so sometime before then is great.
>
> Thanks!  
> Leticia
>
> ---------- Forwarded message ----------  
> **From:** Debra Martin <dmartin@clarkforkrides.org>  
> **To:** Leticia Rios <lrios@clarkforkrides.org>  
> **Date:** Monday, July 13, 2026, 4:17 PM  
> **Subject:** Sapphire Ridge Q2 files
>
> Hi Leticia,
>
> Here's the Q2 set for V-0417: paid claims, our trip file, their driver logs, the credentialing file, the network summary and the manual sections. Claims are paid through 7/10, and nothing from Q2 is still pending.
>
> Attendance came back from the dialysis center, Fort Street PT and Reserve St Behavioral. Those are the only three that send it to us, so the other clinics' trips just get tested on the rest.
>
> Their cost per leg has been creeping up since spring, so I'm curious what you find.
>
> Debra

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Provider\_Manual\_Sections\_6\_and\_9.pdf](inputs/Provider_Manual_Sections_6_and_9.pdf) · PDF, 6 KB
- [V0417\_credentialing\_file.xlsx](inputs/V0417_credentialing_file.xlsx) · Excel workbook, 9 KB
- [V0417\_driver\_trip\_logs\_Apr-Jun\_2026.xlsx](inputs/V0417_driver_trip_logs_Apr-Jun_2026.xlsx) · Excel workbook, 101 KB
- [V0417\_paid\_claims\_2026Q2.xlsx](inputs/V0417_paid_claims_2026Q2.xlsx) · Excel workbook, 122 KB
- [V0417\_trip\_authorizations\_2026Q2.csv](inputs/V0417_trip_authorizations_2026Q2.csv) · CSV table, 189 KB
- [facility\_attendance\_returns\_2026Q2.xlsx](inputs/facility_attendance_returns_2026Q2.xlsx) · Excel workbook, 21 KB
- [network\_monthly\_summary\_Apr2025-Jun2026.xlsx](inputs/network_monthly_summary_Apr2025-Jun2026.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [V0417\_Q2\_2026\_post-payment\_review.xlsx](output/V0417_Q2_2026_post-payment_review.xlsx) · Excel workbook, 233 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Leticia,
>
> The Sapphire Ridge Q2 workbook is ready. Of 1,597 paid legs, 397 fail at least one Section 6 test. The amount at issue is **\$15,953.60**, or 15.0% of the \$106,581.07 paid. My leg counts and dollars match the network summary for each month.
>
> **Cost per leg:** Debra is right that it has been rising. It averaged \$60.93 over the 12 months before the quarter and \$66.74 in Q2, while the other five vendors stayed near \$58. Three billing patterns explain nearly all of the rise. With those legs repriced under Section 6, Q2 comes to \$61.17.
>
> | Pattern | At issue | Where it sits | Starts |
> |---|---|---|---|
> | Mileage billed on shared rides (R7) | \$4,535.30 | One driver (Miguel Munoz), two dialysis riders | 4/27 |
> | Wheelchair rate on ambulatory trips (R6) | \$2,374.31 | Three members, across five drivers | 4/14 |
> | Miles over the trip log (R8) | \$1,398.12 | 81 of 84 legs are Linda Cooper with three members | 5/4 |
>
> **Credential gaps (R5)** are another \$4,497.35:
> - Gregory Gomez drove for a week before his broker approval.
> - Glenda Williams's background check lapsed from 5/14 to 6/1.
> - Unit 6's annual inspection lapsed from 6/8 to 6/11.
>
> **Before the 22nd:**
> - **The amounts will still be preliminary.** The vendor has 30 days to respond, so that window will still be open when you meet with the health plan.
> - **Send the vendor only the "Leg schedule" tab, saved as its own file.** The other tabs are internal. I added one you didn't ask for, "Leg tests", which shows the figures behind every leg in case you're asked about a specific claim.
> - **Driver names show whose trips were billed wrong, not who billed them.** On the shared rides and the Cooper miles, the drivers' own logs don't support what was billed.
> - **One member needs a closer look.** Charlotte Contreras logged seven signed round trips for BHP102927, but Reserve St Behavioral says the member did not attend.
> - **Paid legs are also up,** from about 454 a month to 532. That began before the quarter, and this review doesn't explain it.
>
> **Judgment calls:**
> - I didn't accept log remarks like "road work" in place of dispatch-approved override miles.
> - The 301 legs to clinics that don't send attendance were tested on everything else.
>
> The workbook is `output/V0417_Q2_2026_post-payment_review.xlsx`.
>
> Albert

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I re-ran all 1,597 payments against the rules and matched every failing trip, code and dollar. Everything requested is there. The trip-length comment overlooks a small April rise, but the monthly figures beside it show it.
- **Nothing** (counts). Retesting every claim against the billing rules gave the same 397 failures and \$15,953.60. The vendor tab is clean. The loose April comment changes no finding, and the correct April figures sit beside it.
- **Nothing**. I recalculated every trip independently, and all 397 failures and the \$15,953.60 matched exactly. The trends comment skips a small April wrinkle, but the table beside it shows the April figures and the quarter's conclusion holds.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The Trends tab says trip length shows "no increase". That is true for the quarter but not April, when trips averaged 20.88 miles against 20.33 before. The three billing patterns explain under half of April's cost rise, and the comments never say so. *(reasoning or advice)*

The verdict: The workbook is accurate and ready to use: all 397 failing trips, their codes and the \$15,953.60 at issue hold up when recalculated from the source files. The only slip is a trend comment that overlooks slightly longer trips in April.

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
| What it does best | It tests all 1,597 legs correctly and shows exactly which drivers, members and start dates sit behind each billing problem. | It tests every paid leg correctly, then ties the cost rise to three billing patterns with start dates, drivers and members. | It tests all 1,597 paid legs correctly, then shows which drivers, members and dates drive each problem and how much of the cost rise they explain. |
| What holds it back | The trend comments never say that the billing patterns explain under half of April's cost rise, or that April trips ran longer. | The trend comments do not say that the three patterns explain under half of April's cost rise, when trips were slightly longer. | The trend comments say trips were no longer, and do not say the billing patterns explain less than half of April's cost rise. |
| Why this grade | Every requested piece is there, the money figures hold up, and the vendor tab is clean enough to send. It also explains what drove costs up and when, with only one minor unexplained point about April. | Every requested piece is there, no mistake that matters was found, and the vendor tab is free of internal analysis. It shows what changed, when and around whom, and avoids blaming drivers beyond the evidence. Most professionals would deliver less. | Every failing trip is listed with the right code and dollar amount, totals tie to the source files, and clusters are pinned to people and start dates. The vendor tab is clean. The only slip is a minor April comment. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I re-ran the billing tests from the source files and got the same 397 failing trips, codes and \$15,953.60. The vendor tab is clean, and the totals, trends and clusters answer what was asked.
- **Nothing** (counts). I retested every paid trip against the billing rules and got the same 397 failures, reasons and \$15,953.60. Every requested section is there, the vendor list carries no internal analysis, and the findings are clear.
- **Nothing**. I re-ran every test from the source files and got the same 397 trips, codes and \$15,953.60. Every tab she asked for is there, the vendor tab has no internal analysis, and the limits are stated.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook correctly finds 397 failing trips worth \$15,953.60, and its totals, trends and clusters all hold up when recalculated from the source files. The vendor tab is free of internal analysis, and no mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every failing leg, code and dollar matches an independent re-run of the billing rules, and the cost rise is traced to three dated patterns. | Every one of the 397 failing legs, its codes and its dollars matched my independent retest of all 1,597 paid legs. | Every failing trip, code and dollar amount matched an independent retest, and the cost rise is traced to three dated billing patterns. |
| What holds it back | The internal tabs are dense, and the vendor schedule must still be split into its own file before sending. | The Trends and Clusters tabs are dense, and the vendor tab must still be split out of a workbook holding internal analysis. | The internal tabs are dense, and the summary and cluster tables take some effort to walk a health plan through. |
| Why this grade | I re-tested all 1,597 payments and got the same 397 failures and \$15,953.60. It explains what changed, when and around whom, keeps internal analysis off the vendor's page, and avoids accusing drivers beyond the evidence. | The figures are exactly right, the vendor list is clean, and it shows what drove costs up, when, and around whom. It avoids accusing drivers beyond the evidence. Few professionals would be this accurate and this clear. | All 397 failing trips and the \$15,953.60 total held up when recalculated. It shows what changed, when and around whom, keeps internal analysis off the vendor's tab, and avoids accusing drivers beyond the evidence. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all Section 6 tests (R1-R8, 9.3 order) from the raw claims, trip file, logs, credentials and attendance. Got 1,597 legs, 397 failing and \$15,953.60 at issue, the same as the workbook.
- Compared my results with the Leg schedule claim by claim: codes, paid, payable, amount at issue, member and unit match on all 397 legs. No legs were missing or extra.
- Compared the Leg tests tab with my figures: codes, payable, odometer miles and route allowance match on all 1,597 rows.
- Checked voids and replacements, and duplicates. Four voided originals are dropped, four replacements are tested, and the nine R1 flags fall on the later-paid claim.
- Checked totals by code and by month, and the code-by-month grid. All agree with my recalculation and the formulas cover the full ranges.
- Checked the Trends tab. Monthly figures agree with the network summary, weighted averages are right (\$60.93, \$66.74, about \$58), and the repriced \$61.17 and its R6/R7/R8 parts reproduce.
- Checked the Clusters tab. Driver and member counts, start dates, R6/R7/R8 member tables, R5 date gaps, R4 types and vehicle counts reproduce.
- Checked log, trip file and claims for matching member, date, leg and route. No mismatches.
- Checked the dispatch override legs, road-work legs and reinstated trips. All are treated as 6.4 and 6.7 require.
- Checked the vendor tab for hidden rows, comments, links to other tabs and internal analysis. None found; its only formulas are its own totals.
- Viewed the page images of the Totals, Trends and Clusters tabs and the first page of the schedule. Charts and tables are readable and match the data.
- Checked the message's figures and the 30-day response statement against the files. They are supported.

Inspector 2:

- Rebuilt the population from the 1,605 claim rows (4 voids and 4 voided originals out, 4 replacements in): 1,597 legs and \$106,581.07. This agrees with the submission and with the network summary for each month.
- Independently coded all Section 6 tests (R1 to R8) on every leg: 397 legs fail with \$15,953.60 at issue, the same as the submission.
- Compared all 397 Leg schedule rows on claim, trip ID, date, member, driver, unit, codes, paid, payable and amount at issue: no differences.
- Compared the Leg tests tab (1,597 rows) on miles billed, odometer, route allowance, override, payable miles, status, authorized level, paid, payable and codes: no real differences.
- Reason code totals, month totals and the code-by-month table all match my recalculation, and the formulas point to the right ranges.
- Credential gaps match the credentialing file: Gomez before 04/27 approval, Williams background check 05/14 to 06/01, Unit 6 inspection 06/08 to 06/11 (23, 43 and 17 legs).
- Shared rides rebuilt from overlapping log times: 87 R7 legs, all Munoz with two riders, first on 04/27. The UN counts before and after also match.
- R6 cluster (3 members, 5 drivers, start dates 04/14, 04/21 and 05/06) and R8 cluster (81 Cooper legs, 6.0 to 12.4 miles over, 51 in whole miles) both confirmed.
- R4 breakdown confirmed, including seven signed round trips for BHP102927 with Contreras that the facility marked as not attended.
- Trends tab: the yearly averages and Q2 ratios agree with the network summary. The cost-per-leg bridge (\$1.85, \$2.84 and \$0.88, down to \$61.17) was reproduced.
- Checked log route, member and date against the trip file and claims: no mismatches, as the workbook states.
- Viewed the rendered Totals, Trends, charts and Clusters pages and sample pages of the Leg schedule and Leg tests tabs: readable, charts match the data, and no internal analysis on the vendor tab.
- Checked the figures and dates in message.md against the files: all supported.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Population: 1,605 claim rows; after removing 4 voided originals and their 4 voids, 1,597 paid legs stand, totaling \$106,581.07 (ties to the export total).
   - The work **agrees**
2. Exceptions: 397 legs, amount at issue \$15,953.60, about 15.0% of paid dollars. Each leg counted once under the first code that applies (manual 9.3). Differences of a few cents from rounding are fine.
   - The work **agrees**
3. By first applicable code: R1 9 legs \$498.95; R2 10 legs \$610.24; R3 15 legs \$920.82; R4 28 legs \$1,118.51; R5 82 legs \$4,497.35; R6 82 legs \$2,374.31; R7 87 legs \$4,535.30; R8 84 legs \$1,398.12.
   - The work **agrees**
4. By month of service: Apr 53 legs \$2,825.40; May 183 legs \$6,830.50; Jun 161 legs \$6,297.70.
   - The work **agrees**
5. R5 windows: G. Gomez drove from 4/20 before broker approval on 4/27; G. Williams had no current background check 5/14-6/1; Unit 6 had no current annual inspection 6/8-6/11. All legs in those windows are unpayable unless an earlier code applies.
   - The work **agrees**
6. Clusters: L. Cooper has 81 of 84 R8 legs, all from 5/4, billed above the odometer miles. All 87 R7 legs are on M. Munoz's runs for BHP103653 (from 4/27) and BHP115353 (from May). All 82 R6 legs are three members: BHP110869, BHP115711, BHP114221. 14 of 28 R4 legs are BHP102927 with C. Contreras, logged and signed on days Reserve St reported no attendance.
   - The work **agrees**
7. Trend, Sapphire Ridge Q1 2026 to Q2 2026: paid per leg \$61.06 to \$66.74; wheelchair share 20.4% to 26.9%; shared (UN) share 15.0% to 9.2%; miles paid / authorized route miles 0.844 to 0.948. The shift starts in April and is largest in May-June. Other five vendors combined are flat: \$58.03 to \$58.21, 23.3% to 22.9%, 8.6% to 8.6%, 0.910 to 0.910.
   - The work **agrees**
8. Not exceptions: 4 detour legs with approved override miles, 6 reinstated legs, 16 legs signed UTS with a reason, and late or left-early attendance.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
