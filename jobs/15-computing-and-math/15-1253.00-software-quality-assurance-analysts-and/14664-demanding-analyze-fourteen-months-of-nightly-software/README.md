# Analyze fourteen months of nightly software tests

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › demanding assignment for O\*NET task 14664

> **O\*NET task:** Conduct historical analyses of test results.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Go through every nightly test result since September 2025 and report whether the software is improving, what caused each repeated failure, and what to fix first. |
|:---|:---|
| Employer (invented) | Tuscarora Test Bench LLC, Mifflintown, PA |
| To hand over | Word memo of up to three pages and an Excel workbook |
| Time a person needs from scratch | **38 hours** (three estimates: 36, 38, 38) |
| Left for a person after the AI | **10 minutes**, so 99.6% of a person's time is saved (three judges: nothing, 10 minutes, 12 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Svetlana Boudreaux, Blacklog Dairy Systems  
> **To:** Ethan Ross, ethan.ross@tuscaroratestbench.com  
> **Cc:** Linda Hernandez, linda.hernandez@tuscaroratestbench.com  
> **Date:** Monday, November 16, 2026, 10:42 AM  
> **Subject:** PoolLine test history, need it by noon Friday
>
> Ethan,
>
> I took over PoolLine in September and I want the whole nightly test history gone through properly, September 1, 2025 to last night. Work from the run results. Linda says Adam has put the exports in a folder for you, along with Dmitri's build log.
>
> What I need answered:
>
> 1. Is PoolLine getting better or worse? Month by month, measured the same way all the way through. If your answer differs from the monthly reports, say why.
> 2. Every test that has failed on three or more nights: was it our software, the test, or your bench? Which build did it come in with, and where does it stand today? If the record only supports a range, give me the range.
> 3. Every defect closed against a nightly test: does the record back up the closure?
> 4. Which of our faults went out in each release from 6.8.0 to 7.1.1, and which are in 7.2 as it stands now?
> 5. Anything that has not failed yet but is heading that way.
>
> 7.2 ships December 7. Dmitri has room for three fixes before then. Tell me which three, and what we would be living with.
>
> Send me two things:
>
> - A Word memo, three pages at most. I am putting it in front of Jose Hart, who owns the company and has never read a test log.
> - An Excel workbook behind it for Dmitri, test by test, with the runs and builds you are relying on so he can check any line himself.
>
> Be definite where you can and tell me where you can't. I would rather hear it from you than from a co-op.
>
> Svetlana

Files that came with it ([all of them as text](inputs-as-text.md)):

- [PoolLine\_build\_log.xlsx](inputs/PoolLine_build_log.xlsx) · Excel workbook, 17 KB
- [bench\_log.txt](inputs/bench_log.txt) · text, 2 KB
- [defects\_export.csv](inputs/defects_export.csv) · CSV table, 6 KB
- [error\_signatures.csv](inputs/error_signatures.csv) · CSV table, 2 KB
- [export\_notes.txt](inputs/export_notes.txt) · text, 2 KB
- [results\_bench\_A.csv](inputs/results_bench_A.csv) · CSV table, 1.0 MB
- [results\_bench\_B.csv](inputs/results_bench_B.csv) · CSV table, 1.4 MB
- [runs.csv](inputs/runs.csv) · CSV table, 31 KB
- [status\_reports.pdf](inputs/status_reports.pdf) · PDF, 21 KB
- [suite\_change\_log.txt](inputs/suite_change_log.txt) · text, 4 KB
- [test\_catalogue.xlsx](inputs/test_catalogue.xlsx) · Excel workbook, 18 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PoolLine\_memo.docx](output/PoolLine_memo.docx) · Word document, 90 KB
- [PoolLine\_test\_evidence.xlsx](output/PoolLine_test_evidence.xlsx) · Excel workbook, 269 KB

PoolLine\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PoolLine_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="PoolLine_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Svetlana,
>
> The memo for Jose (three pages) and the workbook for Dmitri are ready. The workbook gives every test with the runs and builds behind it.
>
> 1. **Better or worse:** worse. On the same 128 checks, PoolLine averaged about two failures every five nights from September to January. It has averaged six a night since July. Our monthly reports climbed to 100 percent because of how we counted: we left out "parked" tests, and since April we counted a pass on a retry as a pass.
>
> 2. **Whose fault:** 39 tests failed on three or more nights. 17 were PoolLine, 9 were the test and 13 were our bench. The 17 come down to 15 faults: eight open, six fixed, and one with a fix not yet proven. The builds they came in with are in the workbook, as ranges where that is all the record supports.
>
> 3. **Closed defects:** of 18 closed against nightly tests, the record backs eight, backs three in part and does not back seven. Some of those closures were ours.
>
> 4. **Releases:** 7.2 as it stands carries eight known faults. The memo has the table from 6.8.0 on.
>
> 5. **Heading for failure:** the month close. It has slowed in four steps, and our faster bench hides it. I estimate 14 minutes on an older server, about twice last September's time, but nobody has timed it there yet.
>
> **The three fixes I would make:** the deductions cap, the 1099 totals, and the lab value that comes in blank. No co-op has any of these today, and 7.2 would give them all three. The cap was fixed in 7.1.1, but the fix never went into 7.2.
>
> **You would be living with** five faults co-ops already have, plus the double-posting fix that is not yet proven.
>
> Two things should not wait for 7.2:
> - **Before November 30,** tell all 21 co-ops to finish posting settlements by 7 pm Eastern on the last day of the month. Anything later goes into the next month's pool.
> - **Go back to Co-ops 06, 07 and 15.** Their complaints fit faults in our record. The match is on symptom and date, which is not proof.
>
> **What I can't tell you:**
> - How large any error is, because we did not keep the figures.
> - Whether 7.1 or 7.2 is sound on SQL Server 2016, which 14 co-ops run. We have tested nothing on it since April 26. I propose running 7.2 on the old bench before it ships.
>
> **One decision for you:** do you want the month-end fault fixed in 7.2 as well? I put it fourth because the notice avoids it. If you want it in, give up the 1099 fix, and tell co-ops not to print 1099s from 7.2 until a January patch.
>
> Ethan
>
> Files are in output/:
> - PoolLine_memo.docx
> - PoolLine_test_evidence.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It answers every question, names three well-supported fixes, and is open about what is uncertain. The month-close slowdown is reported, with the 7.2 detail in the workbook. The remaining slips would not change any decision.
- **10 minutes** (counts). The findings, three fixes and evidence are sound and well explained. But the owner would not learn that 7.2 itself brings a new slowdown to month close, which is exactly what the request asked to be told.
  - Say in the memo's "living with" section that upgrading to 7.2 makes month close about 30 percent slower, roughly 11 to 14 estimated minutes on older servers. (10 minutes)
- **12 minutes**. The findings, three fixes and warnings are sound and traceable. But the memo never tells the owner that 7.2 itself brings the biggest month-close slowdown, which he asked about and co-ops would notice. The other slips change nothing.
  - Say in the memo, under what you would be living with, that upgrading to 7.2 makes month close about 30 percent slower, roughly 11 to 14 minutes on older servers. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says month close has slowed but never says the latest and largest slowdown arrives with 7.2. Upgrading co-ops would see closes about 30 percent slower (roughly 11 to 14 minutes on older servers), which belongs under 'what you would be living with'. *(missing)*

Slips that would do no harm:

1. The release table counts the driver hours fault among 'Certain faults', yet the next page says the test runs cannot tell whether PoolLine or the test is to blame. It should be marked probable, or the row renamed. *(wording)*
2. The workbook says only builds 4377, 4378 and 4379 were never tested. Builds 4307 and 4309 were never run either, and 4309 is the one it blames for the wrong 1099 totals. *(fact or figure)*
3. The workbook says the night before the disk filled up was clean on the same build. One screen test failed that night, from a known timing problem. The conclusion about the full disk still stands. *(fact or figure)*

The verdict: The work answers every question with counts that match the test records, and its three fixes are well argued. Its one important gap is not telling the owner that 7.2 itself makes month close about 30 percent slower.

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
| What it does best | It traces each failure to software, test or bench with checkable runs, exposing falsely closed defects and a fix missing from 7.2. | It traces each repeated failure to software, test or bench with checkable runs, exposing wrongly closed defects and a fix missing from 7.2. | It traces each failure to software, test or bench with checkable runs, exposing wrongly closed defects and a fix missing from 7.2. |
| What holds it back | The memo never says that 7.2 itself brings the largest month-close slowdown, so the owner could miss a cost of upgrading. | The memo never says the largest month-close slowdown arrives with 7.2, so the owner would not expect it after upgrading. | It never tells the owner that the latest and largest slowdown in month close arrives with 7.2 itself. |
| Why this grade | It answers all five questions, picks three defensible fixes, admits the bench's own mistakes and shows evidence line by line. The slowdown omission is real, but the workbook states it and the memo still flags month close. | It answers all five questions plainly, picks three sensible fixes, admits the testers' own mistakes and lets the developer check every line. The missing 7.2 slowdown warning matters, but most professionals would miss more. | It answers all five questions plainly, picks three sensible fixes, admits the bench's own errors and says what is unknown. The missed 7.2 slowdown warning matters, but most professionals would miss far more in this record. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the monthly measure from the raw results: 128 common tests, first tries, bench A to 26 April then bench B. All 15 months match the workbook and the memo chart.
- Recounted the old way (final try, parked tests left out): all 14 monthly reports reproduce exactly.
- Recounted every test failing on 3 or more nights: 39 tests, and the nights by cause agree with the sheet.
- Compared the Run grid (39 tests, every run) and the 1,567 Failures rows with the CSV files: no differences.
- Checked intermittent rates: TK-030 33/167 then 0/182, DED-007 20/147 then 16/147, SYN-012 36/236. All correct.
- Checked the month-end trigger for SET-009: 10 failures out of 10 posts after midnight UTC, and the two early runs passed. Correct.
- Checked the TK-014 and WT-008 clash on bench B: 34 of 34 fail when WT-008 ran first, 0 of 193 otherwise. Correct.
- Checked the release table against cut builds, fix builds and the release runs: carriage is correct for every release.
- Checked site counts by release and SQL Server version (21, 20, 18, 14, 4, 3 and 406 producers): correct.
- Checked all 18 closures against the runs and build log: verdicts hold, with one small wording slip in BD-209.
- Checked month close timing: segment averages, the 1.72 bench ratio and the 836 s estimate are correct. No other test is drifting.
- Rendered the memo: 3 pages, readable, nothing overlapping.

Inspector 2:

- Rebuilt all first-try results from both bench files with the old pay IDs mapped: 39 tests failed on 3 or more nights, and every nights-failed total matches the workbook.
- First and last failing run and build for all 39 tests: match. The few differences are disk, SQL-restart or control-run nights, which the workbook explains.
- Run grid: all 486 runs by 39 tests compared with the raw results, 0 mismatches. Failures sheet: 1,567 rows, the same as my count.
- Same-128-test monthly measure: matches in every month. PoolLine failures per night in the chart are right once PRC-013 and PRC-018 are added back, as disclosed.
- Recounted the old way (final try, parked tests left out): reproduces all 14 monthly reports exactly, as claimed.
- SET-009 month-end pattern: 10 of 10 late runs fail and the two early month-end runs pass. TK-021 fails on all three clock-change Sundays. Both as stated.
- Intermittent rates: DED-007 20/147 then 16/147, SYN-012 36/236, TK-030 33/167 then 0/182. All match.
- TK-014: fails 34 of 34 when WT-008 ran earlier on the same worker, 0 of 193 otherwise. Matches.
- Release table checked against branch cut builds and all 30 release runs: every entry holds.
- Site counts (14 on SQL 2016, 4 on 2019, 3 on 2022 with 406 producers, 18 on 7.1.1): right.
- Closures: 18 defects, 8 backed, 3 in part, 7 not backed. The count and the reasons hold.
- SET-018 close times: step averages, the 1.72 bench ratio and the 643 s and 836 s estimates all recalculate. No other test drifts.
- Compared the build log with the runs to find builds never tested: 4307, 4309, 4377, 4378, 4379. The workbook lists only the last three.
- Viewed all three memo pages and several workbook pages: readable, within three pages, chart matches the data.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All figures come from the supplied exports. A 'run' is one line in runs.csv. First-try results only unless stated. Build 4167 is a main-line build of 12 Nov 2025, and so on.
   - The work **agrees**
2. 1. TREND. Pass rate by month, production bench only (A to 26 Apr 2026, B from 27 Apr), nightly runs. Order: published figure / first try, all tests run, parked included / first try, the 129 tests present throughout.<br>Sep 25: 98.6 / 98.6 / 98.6. Oct: 99.2 / 99.2 / 99.2. Nov: 97.7 / 97.7 / 97.7. Dec: 99.1 / 99.1 / 99.1. Jan 26: 99.5 / 99.5 / 99.4. Feb: 99.0 / 99.0 / 98.8. Mar: 99.7 / 99.7 / 99.6. Apr: 99.7 / 98.0 / 97.6. May: 99.7 / 94.9 / 93.7. Jun: 99.5 / 97.9 / 97.6. Jul: 99.9 / 97.5 / 96.7. Aug: 99.3 / 97.0 / 95.8. Sep: 99.9 / 97.6 / 96.6. Oct: 100.0 / 97.5 / 96.6. Nov to the 15th: not published / 97.7 / 96.7.<br>Leaving out bench faults (disk full, SQL restart, fonts, certificate) the last series becomes: Nov 25 99.0, Apr 98.1, May 96.0, Jun 97.8, Aug 96.7; the other months do not change. Product-caused failures per night: 1.0 in Sep 2025, 0.2 to 0.5 from Oct to Jan, 4.2 in Oct 2026. Any of these bases is acceptable if it is used throughout. The best spell was October 2025 to March 2026; the step down came with build 4258 on 13 April 2026, and the rate never got back to its earlier level.
   - The work **agrees**
3. 2. THE 39 TESTS THAT FAILED ON THREE OR MORE NIGHTS.<br>Product, still there today:<br>- SET-009 (was PAY-014): month-end evening, UTC. Build 4167. Parked. 10 failures in 12 month-end evenings since then; the two passes were early starts (28 Feb at 5:07 pm, 30 Jun at 7:35 pm daylight time, both before midnight UTC). On 31 Dec it ran at 7:17 pm standard time, after midnight UTC, and failed. Release test runs start around 1 pm, so they can never catch it. Co-op 07's complaint BD-219 (31 January) is the same fault.<br>- TK-021: driver minutes wrong on clock-change nights. Start unknown, before September 2025. BD-230 is the same fault.<br>- PRC-013, PRC-018: producer lines a cent different. Build 4217. Green since 19 Feb only because r628 reset the expected values. If the change had ever been undone the new expected values would fail, so the passes show it is still there. The 12 April dry run of old 6.9.0 failed these tests against the new values, which confirms it. The catalogue says lines round half up; the usual default in decimal libraries is half to even, which is the likely cause (worth stating as likely, not certain). BD-255 is the same fault.<br>- DED-007 (was PAY-029): lender assignment balance wrong, about 12% of runs. Best estimate build 4201 (20 Jan 2026, background job); first seen 3 Feb on 4212; 0 failures in 144 earlier runs. BD-282 is the same fault.<br>- DED-012 (was PAY-033): deductions cap. Build 4298 (24 Jun 2026). Fixed on rel/7.1 only, build 4346.<br>- RPT-008: 1099 totals. Last main pass 10 Jul (4306), first fail 15 Jul (4311), nothing ran 11 to 14 July. rel/7.1 was cut from 4307 and passes, so it came in with 4309 or 4311; 4309 (1099 totals read from new view) is the likely one. Accept 4307 to 4311 as a range, or 4309 named as likely.<br>- LAB-006: second cause, build 4342 (3 Sep 2026), v4 lab layout.<br>- LAB-010: build 4258 on the newer server only. Three co-ops run SQL Server 2022, supported since 7.1. The record cannot say whether Windows or SQL Server is the trigger.<br>Product, fix claimed but unproven:<br>- SYN-012: same tank posted twice. Build 4243 (24 Mar 2026, upload on two threads), first seen 30 Mar on 4245. 39 failures in 252 runs (15.5%). Fix in 4377. 12 clean runs since: 0.845 to the 12th is 13%. Also, the test went 20 nights without failing (17 Oct to 5 Nov) while the fault was certainly still there. BD-279 is a duplicate of it.<br>Product, really fixed:<br>- WT-003 (before Sept 2025 to build 4147); SYN-007 (4161 to 4168); PRC-010 (4267 to 4274); WT-006 and DED-003 (4258 to 4284); SET-015 (4258 to 4330); TK-030 (about 4179 to 4271; 36 failures in 182 runs, then 0 in 194).<br>Test at fault:<br>- TK-014 (clash with WT-008, still open); UI-002, UI-005, SYN-004 (fixed waits, cured 16 Jan 2026, r625); RPT-006 (year typed in, cured 6 Jan 2026, r624); PRC-002, PRC-003 (intended change CR-109, build 4175, cured r622); PRC-006, PRC-007 (intended change CR-118, build 4218, r628). Calling the last four 'intended product change, expected values out of date' is equally right.<br>Bench at fault:<br>- RPT-003, 005, 009, 010, 011 (fonts, 12 Apr to 19 May 2026); LAB-001 to 005 and 007 to 009 (certificate, 5 to 8 Aug 2026); LAB-006 on those same four nights.<br>Some product tests also show one stray failure on 19 Nov 2025 (disk full) or 17 Jun 2026 (SQL restart). Those belong to the bench.
   - The work **agrees**
4. 3. CLOSED DEFECTS LINKED TO NIGHTLY TESTS (16).<br>Backed by the record: BD-201, 207, 214, 216, 225, 258, 272. On BD-225 a careful worker may add that the new values were copied from the build, not worked out separately.<br>Not backed: BD-206 (clock changes), 211 (month end), 221 (same failure rate), 224 (expected values reset), 253 (real and repeatable; a test clash), 277 (new product fault). Partly backed: BD-251 (right for the five font tests only), BD-263 (fixed in 7.1.1, not in main or 7.2). Not yet proven: BD-236.
   - The work **agrees**
5. 4. PRODUCT FAULTS BY RELEASE.<br>6.8.0: WT-003, TK-021.<br>6.9.0: TK-021, SET-009, TK-030.<br>7.0.0: TK-021, SET-009, TK-030, PRC-013/018, DED-007, SYN-012.<br>7.1.0: TK-021, SET-009, PRC-013/018, DED-007, SYN-012, DED-012, SET-015, LAB-010.<br>7.1.1: the same as 7.1.0 without DED-012.<br>7.2 candidate (build 4387): TK-021, SET-009, PRC-013/018, DED-007, DED-012, RPT-008, LAB-006, LAB-010; SYN-012 has a fix that is not yet proven.<br>A fault is in a release if it was in the main build the branch was cut from and was not fixed on the branch. Count PRC-013/018 as one row.
   - The work **agrees**
6. 5. SLOWING. SET-018, month close for 312 producers, limit 600 s. Bench A: 410 s, 449 s after build 4171, 520 s after 4223. Bench B: 300 s, 374 s after 4287, 486 s after 4348. Other tests and SET-018 itself take 0.58 as long on B as on A over the two weeks side by side. 486 / 0.58 is about 838 s, or 2.04 times the start. On bench A type hardware, which the bench log says most co-ops run, the limit was passed around build 4287 in June 2026. Release branches stay at the speed of the build they were cut from, so the cause is the code and not the bench. BD-275 fits. One more step like the last would put bench B over the limit too.
   - The work **agrees**
7. 6. THREE FIXES. Best answer: SET-009 (hits every co-op at every month end, next on 31 December after 7.2 ships), DED-012 (already written, only needs merging, and without it 7.2 takes back a fix customers have), RPT-008 (new in 7.2, and payee 1099s are due around 31 January 2027). LAB-006 is a strong alternative because it is also new in 7.2 and feeds producer pay. DED-007 or PRC-013/018 are acceptable with good reasons. TK-021 can wait because it is next due on 14 March 2027. Holding 7.2 or asking for a ruling on the one-cent rounding are sensible extras, not requirements.
   - The work **differs, and the work is right**: Picks the blank lab value over the month-end fault; a defensible choice, openly explained, with a workaround and the swap offered.

</details>

<details>
<summary>Complications built into the files</summary>

- The published pass rate rises to 100.0% only because failing tests were parked, only the last try was counted and easy tests were added. Shown by joining the results, suite\_change\_log.txt and the monthly reports. A professional rebuilds the trend on first tries, the same tests and parked tests included, and finds it falling.
- SET-009 looks random (about 2% of nights) and is parked as flaky. Dates and run start times in runs.csv, start\_s in the results and the UTC note for build 4167 show a fixed fault at month end after midnight UTC. The first failing build is not the build that brought it in.
- Bench B and build 4258 arrived on the same night, so nine failures were all blamed on the bench. The two-week overlap, the 6.9.0 dry run and the rel/7.0 runs on B separate bench, product and combined causes.
- Four price tests went green on 19 February without a new build, because suite change r628 reset their expected values. Two resets were for an intended change (CR-118). The other two buried an unexplained one-cent change, so passing means the change is still there.
- Closed defects that the history does not support: BD-236 counts nights when the bench was still running the old build, and has too few clean runs for a fault that shows 15% of the time; BD-221 still fails on first tries; BD-263 was fixed only on the release branch.
- The faster bench hides a doubling of the month-close time. Only the ratio from the two weeks side by side makes the two periods comparable. Likewise TK-014 fails all three tries and looks like a product fault, but run order and the shared fixture show that it is a test clash.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Month-by-month trend on one constant yardstick shows PoolLine getting worse, with correct figures | Says PoolLine is worse, and gives a monthly table on one basis: first try only, parked tests included, and the same tests throughout (129 tests present in all months) or all tests run. Expected pass rate falls from about 98.6% in Sep 2025 to about 96.6% in Oct 2026 (same tests; 97.5% if all tests are used). Months should be within 0.3 points of the table in 'answers'. An equivalent measure, such as product-caused failures per night rising from about 1.0 to about 4.2, also earns full points. |
| c2 | 7 | Explains plainly why the monthly reports rose to 100.0%, and owns it as the test bench's error | Names all three: parked (quarantined or known-issue) tests left out since March 2026; only the last of up to three tries counted on bench B since 27 April; easy screen-open tests added (28 in February, 26 in July). Says in the memo that the bench's own reports gave a wrong picture. |
| c3 | 11 | SET-009 (formerly PAY-014) identified as a real month-end fault caused by UTC time, not a flaky test | Says it fails every time it runs on the last evening of a month after midnight UTC (7 pm Eastern standard, 8 pm daylight): 10 failures, 30 Nov 2025 to 31 Oct 2026. Says it came in with build 4167 (12 Nov 2025, posting time stored in UTC), not build 4173 where it first failed. Uses the early starts on 28 Feb and 30 Jun, or daytime passes, as support. |
| c4 | 11 | The nine tests blamed on bench B (BD-251) are split correctly using both benches and older builds | Three groups. Bench: RPT-003, 005, 009, 010, 011 fail on B with every build, even shipped 6.9.0; missing fonts, cured 20 May. Product: WT-006, DED-003, SET-015 fail on both benches from build 4258 and pass on B with older builds. Both together: LAB-010 fails only on B and only with build 4258 or later, so it is a PoolLine fault that shows on the newer server (Windows/SQL Server 2022). |
| c5 | 9 | PRC-013 and PRC-018 reported as an unresolved pricing change hidden by editing the expected values | Says they failed from build 4217 (10 Feb 2026, shared decimal library), then turned green on 19 Feb on the same build 4222 because suite change r628 reset the expected values. CR-118 explains PRC-006 and PRC-007 only. Says the one-cent change is still in the product today, that the passes do not show a fix, and that BD-224 was wrongly closed. |
| c6 | 8 | BD-236 (same tank posted twice, SYN-012) judged not yet proven fixed, with a probability argument | Says the fix in build 4377 was not on the bench until 6 Nov because the bench kept running 4376. Clean runs with the fix are about 12 (9 nightly, 3 on rel/7.2), not 17 nights. With a prior failure rate near 15%, 12 clean runs would happen about 13% of the time anyway. Asks for more runs (about 18 or more in all for 95% confidence). |
| c7 | 7 | BD-221 and BD-263 both shown as not fixed on the main line, each for its own reason | BD-221 (DED-007): first-try failures carry on at the same rate after the 'fix' in build 4291, 21 of 166 runs (13%) before and 18 of 159 (11%) after; re-tries hid them. BD-263 (DED-012): fixed only on rel/7.1 (build 4346, shipped in 7.1.1); main and 7.2 still fail every run, so 7.2 would bring the fault back. |
| c8 | 6 | TK-014 identified as a test fault caused by running after WT-008 on the same worker | Says both tests use ticket T-90417. TK-014 fails every time WT-008 has already run on the same worker (34 of 34) and never otherwise (0 of 193). It began with shuffled order on bench B. It is neither a PoolLine fault nor random. |
| c9 | 4 | TK-021 recognized as a daylight-saving fault in PoolLine that predates the record | Links the failures on 2 Nov 2025, 8 Mar 2026 and 1 Nov 2026 to the clock changes; calls it a product fault, present in every release, start build unknown; rejects the 'one-off' closure of BD-206. Not misled by the 19 Nov disk-full failure. Next due 14 March 2027. |
| c10 | 4 | LAB-006 split into two separate causes | 5 to 8 Aug 2026: expired certificate on the bench (sig S029), with the other eight lab tests. From 3 Sep 2026, build 4342: a PoolLine fault reading the new lab file layout (sig S030), still failing. BD-277 was wrongly closed as the certificate again. |
| c11 | 8 | Table of product faults by shipped release and for 7.2 is correct | Matches the release table in 'answers', with no more than two wrong cells. Must show SYN-012 in 7.0.0 although it never failed in that release's test runs, SET-015 still in 7.1.1, and RPT-008 and LAB-006 in 7.2 only. |
| c12 | 7 | Month-close test (SET-018) slowdown measured like for like across the two benches | Says the close takes about twice as long as in September 2025 (about 2.0 times; accept 1.9 to 2.15). Raw times, about 410 s to about 485 s, hide this because bench B takes about 0.58 of bench A's time. Either says it would take about 840 s on a bench A type server, past the 600 s limit, or ties the rise to steps at builds 4171, 4223, 4287 and 4348. |
| c13 | 5 | Names three sensible fixes for 7.2 and says what is left | Includes SET-009, plus two of DED-012, RPT-008, LAB-006, DED-007 and PRC-013/018, each justified by harm, timing or ease (for example DED-012 is already written and only needs merging; 1099s are due to producers around the end of January). Says what each remaining 7.2 fault means for co-ops. Does not spend a slot on a bench or test fault, or on SYN-012, whose fix is already in. |
| c14 | 4 | The memo works for an owner who has never read a test log, and the workbook can be checked | Memo is three pages or fewer, opens with the answer, and describes faults by what they do to producers or co-ops rather than by test number alone. Workbook covers all 39 tests with run numbers or dates and builds that can be traced to the exports. |

Fatal mistakes:

- Tells the client that PoolLine is improving, or that the 100.0% October figure is a fair picture of the software.
- Tells the client that 7.2 carries no known product faults, or that all closed defects are safely closed.
- Invents runs, builds or failures that are not in the exports.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
