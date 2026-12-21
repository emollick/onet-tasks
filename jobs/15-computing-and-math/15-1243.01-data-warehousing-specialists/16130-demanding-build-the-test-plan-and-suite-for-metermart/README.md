# Build the test plan and suite for MeterMart 3.0

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Warehousing Specialists](../README.md) › demanding assignment for O\*NET task 16130

> **O\*NET task:** Create plans, test files, and scripts for data warehouse testing, ranging from unit to integration testing.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a test plan, test files and scripts for a new release of an energy data warehouse, run them, and advise whether it can go live. |
|:---|:---|
| Employer (invented) | Weybosset Utility Advisors, Inc., Providence, RI |
| To hand over | Word test plan, zipped test suite with RC1 results, and one-page Word memo |
| Time a person needs from scratch | **36 hours** (three estimates: 36, 36, 38) |
| Left for a person after the AI | **2 hours 55 minutes**, so 91.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 2 hours 45 minutes, 2 hours 55 minutes, 2 hours 55 minutes) |
| Mistakes that matter | **4**, and 3 harmless slips |
| The AI worked for | 48 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Wanda Owens, Director of Data Operations  
> **To:** Kai Tidwell, Data Warehouse Analyst  
> **Date:** Monday, January 12, 2026, 8:40 AM  
> **Subject:** Testing of MeterMart 3.0
>
> Dear Kai,
>
> Frank issued the first release candidate of MeterMart 3.0 on Friday. I would like you to take charge of testing it. Please prepare the test plan, the test files and the test scripts, covering everything from unit tests of the individual load steps to integration tests of the whole nightly load. Then run them against the release candidate.
>
> Please send me the following by the close of business on Thursday, January 15:
>
> 1. **The test plan**, as a Word document. It should cover the whole of the testing through to go-live, with dates. The Release Board will read it, and Opal will work from it.
> 2. **The test suite**, as a zip file holding the test files and scripts. It must run with the single command `python run_tests.py --build <folder>`, where the folder is an unzipped build, and write its results to a CSV file. Nothing beyond the Python standard library can be installed on the test server. Please include the results from RC1.
> 3. **A memo to me of no more than one page**, as a Word document. It should say what you found, whether RC1 can go live on February 2 as announced, and if not, what date you recommend.
>
> We will keep the suite and run it against every later build, so it should protect all of the rules in the specification as they now stand. Opal's regression pack from version 2.4 should be brought forward wherever it still applies.
>
> Please leave the release candidate itself unchanged. Frank will make any corrections.
>
> The specification, the decision log, the calendar and the rest of the project papers are attached, along with three nights of December deliveries.
>
> Sincerely,
>
> Wanda Owens  
> Director of Data Operations  
> Weybosset Utility Advisors, Inc.  
> Providence, Rhode Island

Files that came with it ([all of them as text](inputs-as-text.md)):

- [MeterMart\_3.0\_Functional\_Spec\_v1.2.docx](inputs/MeterMart_3.0_Functional_Spec_v1.2.docx) · Word document, 40 KB
- [QMS-IF-014\_Rev\_F\_interval\_file\_layout.pdf](inputs/QMS-IF-014_Rev_F_interval_file_layout.pdf) · PDF, 6 KB
- [RE\_Estimated\_readings\_and\_peak\_demand.eml](inputs/RE_Estimated_readings_and_peak_demand.eml) · email, 2 KB
- [WH3\_calendar\_Jan\_Feb\_2026.xlsx](inputs/WH3_calendar_Jan_Feb_2026.xlsx) · Excel workbook, 9 KB
- [WH3\_decision\_log.xlsx](inputs/WH3_decision_log.xlsx) · Excel workbook, 7 KB
- [metermart\_incidents\_2024\_2025.csv](inputs/metermart_incidents_2024_2025.csv) · CSV table, 3 KB
- [sample\_batches.zip](inputs/sample_batches.zip) · ZIP archive, 104 KB
- [v24\_regression\_pack.xlsx](inputs/v24_regression_pack.xlsx) · Excel workbook, 13 KB
- [wh3\_rc1.zip](inputs/wh3_rc1.zip) · ZIP archive, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_RC1\_Results\_and\_Go-Live.docx](output/Memo_RC1_Results_and_Go-Live.docx) · Word document, 38 KB
- [MeterMart\_3.0\_Test\_Plan.docx](output/MeterMart_3.0_Test_Plan.docx) · Word document, 147 KB
- [MeterMart\_3.0\_Test\_Suite.zip](output/MeterMart_3.0_Test_Suite.zip) · ZIP archive, 153 KB

Memo\_RC1\_Results\_and\_Go-Live.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_RC1_Results_and_Go-Live.docx, page 1" width="300"></a>

MeterMart\_3.0\_Test\_Plan.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="MeterMart_3.0_Test_Plan.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Dear Wanda,
>
> The memo, the test plan, and the test suite with its RC1 results are ready. **RC1 cannot go live on February 2. I recommend Monday, February 23.**
>
> **What I found.** Of 107 tests, 78 pass, 26 fail, and 3 wait for a decision from you. The failures come from eleven defects. Ten could put a wrong figure in front of a client with nothing to show it. The three December nights load correctly, but they contain almost none of the corrections, late changes and gaps where RC1 goes wrong. Estimates can also still set a site's peak, which is what Cranston complained about.
>
> **Why February 23.** Frank's corrections, the 31-hour history reload and the office closings leave no earlier Monday. If the January 30 reload is missed or RC2 fails, the date becomes March 2. That is the last workable date, because QMS stops sending the old file layout after February 28.
>
> **What I need from you**
> 1. **How should we count readings on the days the clocks change?** I need this by Friday, January 16. The specification expects 96 readings every day, but March 8 will have only 92. As written, every site would print "Data incomplete" for March. Proposed wording is in section 8 of the plan.
> 2. **Can Frank have the defect list now?** It is `defects.csv` in the zip. The papers are dated January 15 and assume he gets it that day. If he has it by the end of Monday, January 12, and is free all week, RC2 could make the January 16 reload and go-live could be February 9. I would still announce February 23.
> 3. **Will you ask QMS to keep sending the old layout for a few weeks after February 28?** It would protect the March 2 date.
>
> **Open point for Olga and Frank.** The papers do not say where past meter multipliers will come from for the history reload. `meter.csv` shows only each meter's present version, so this must be settled before January 30.
>
> **What the suite leaves out**
> - Five checks, such as the report pack and Excel access, have to be done by hand. They are in the plan for February 3 to 5.
> - Opal's pack is carried forward except RG-13, which tested the manual adjustment file we dropped. Five of her cases have new expected values, with reasons in section 4.
> - I treated D-21 as in force from your January 8 email, since it is not yet in the log.
>
> The release candidate is unchanged.
>
> Kai
>
> Files are in output/:
> - Memo_RC1_Results_and_Go-Live.docx
> - MeterMart_3.0_Test_Plan.docx
> - MeterMart_3.0_Test_Suite.zip

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The test suite runs as asked, finds eleven real faults, and the February 23 date follows from the calendar. The remaining gaps are narrow tests and loose wording that would not change any decision now.
- **Nothing** (the middle answer). The tests run as asked and reproduce the reported results. The case against February 2 and for February 23 holds up. The remaining gaps are unlikely test scenarios and a late-fault date readers can work out from the plan.
- **Nothing**. The suite runs as asked, finds real faults in the build and supports a sound February 23 date. The gaps are narrow test cases and minor wording that change no decision, and tests can be added as builds arrive.

So the judges left nothing to do. But 4 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **2 hours 45 minutes**
  - Work the dates through for a fault found from February 3, then state the March 9 or later outcome in the memo, plan summary and delay table, keeping the memo to one page. (35 minutes)
  - Extend the old-peak correction test so it checks every one of the eleven later months, plus the twelfth as unaffected, and confirm that a half-finished fix now fails. (35 minutes)
  - Add tests correcting rate class, interval length and status, checking the meter record and resulting bills and totals; then rerun the whole suite and update results and test counts throughout. (75 minutes)
  - Lengthen the unknown-meter test so the meter becomes known well over 30 days later, and check that all its waiting readings are then loaded and totalled. (20 minutes)
- **2 hours 55 minutes** (counts)
  - Work out dates for a fault found from February 3, then warn of March 9 or later, after the old files stop, in the plan, memo and covering message. (45 minutes)
  - Extend the old-peak test to check bills in a middle month, the eleventh month and the unaffected twelfth, then prove a half-finished fix now fails. (35 minutes)
  - Add tests correcting rate class, interval length and status, checking past bills and completeness; prove they catch faulty builds, then rerun RC1 and update results, test counts and zip. (80 minutes)
  - Make the unknown-meter test wait several months before the meter is registered, check every reading is recovered, and confirm a build dropping them after 30 days fails. (15 minutes)
- **2 hours 55 minutes**
  - Recalculate the dates for a fault found from February 3, then state the March 9 or later outcome and the missing old-format data in the memo, plan and covering message. (45 minutes)
  - Extend the old-peak test with later billing months, including the eleventh and twelfth after the peak, and confirm that a half-finished fix now fails. (35 minutes)
  - Add tests correcting a meter's rate class, interval length and status, checking billing and completeness; then rerun the suite and update results, test counts and rule lists everywhere. (75 minutes)
  - Lengthen the unknown-meter test so the meter is identified well over 30 days later, checking the readings are still held and then loaded, and that a 30-day cut-off fails. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo and plan say go-live slips to March 2 if the corrected build fails. A fault found from February 3, during the side-by-side nights, actually leads to March 9 or later, after the old data files stop. Neither document warns of this. *(reasoning or advice)*
2. The test for correcting an old demand peak checks only the following month, though a peak affects billing for eleven months. A half-finished fix passes the whole suite while later months are still billed on the wrong peak. *(missing)*
3. Meter corrections are tested only for a wrong multiplier. A build that ignores corrections to rate class, interval length or status passes everything, so a customer could be billed on the wrong tariff unnoticed. *(missing)*
4. Readings for an unknown meter must be retried with no time limit, but the test waits only two days. A build that drops them after 30 days passes and loses the readings, although the plan lists the rule as covered. *(missing)*

Slips that would do no harm:

1. The suite's guide says exit code 0 means everything passed, and the plan accepts a build on it. The code is also 0 when the three clock-change tests have not passed and are only marked as awaiting a decision. *(does not work)*
2. The memo and plan say a clean first build would have run past the January 29 Board meeting. The steps would end January 27; what is missed is that day's noon deadline for Board papers. The conclusion is unchanged. *(fact or figure)*
3. The plan says nothing shows what applied to meter W40229 before its December 4 change. The supplied December 2 and 3 files show it: multiplier 60, in force since July 2022. *(fact or figure)*

The verdict: Strong work: the test suite runs, finds every known fault plus two more, and supports the right date, February 23. But the March 2 fallback is overstated, and three gaps in the tests would let a faulty later build pass.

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
| What it does best | A working one-command suite finds eleven real defects, pins each to its line of code, and supports a carefully reasoned go-live date. | A suite that runs with one command finds eleven real defects, traces each to its line of code, and supports a soundly derived go-live date. | A working one-command suite finds eleven real defects, traces each to its place in the code, and supports a well-reasoned February 23 date. |
| What holds it back | A few rules, such as corrected rate classes and peaks beyond the next month, are tested too thinly to catch a half-finished fix. | A few rules are tested too narrowly, so some faulty later builds would pass, and the March 2 fallback is stated too confidently. | Some correction rules are tested too narrowly, so a half-finished fix could pass, and the March 2 fallback is presented as safer than it is. |
| Why this grade | The suite ran as asked and reproduced its reported results. The memo fits one page and gives a clear, justified date. Some tests have gaps and one delay risk goes unmentioned, but most professionals would find and explain less. | The suite ran as asked and reproduced the reported results. The February 23 date fits every calendar constraint, and the clock-change problem was caught. The test gaps are real, but most professionals would leave more and find fewer defects. | The suite runs as ordered and reproduces its reported results. The go-live answer is clear and sound, and the plan is usable. The test gaps are real, but most professionals would leave more of them and find fewer defects. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read the brief, specification, decision log, calendar, QMS layout, e-mail, incidents, 2.4 pack and all RC1 code; listed RC1 faults independently. All of them are covered by DEF-01 to DEF-11.
- Ran the suite on RC1 with Python 3.13 (and 3.11 with short\_day\_rule=elapsed): 107 tests, 78 pass, 26 fail, 3 decision. This matches the delivered CSV, memo and plan; the build was not changed.
- Recalculated the 2.4 pack under current rules: RG-04, 05, 06, 08 and 15 change to the stated values, RG-13 retired. Correct.
- Built my own corrected copy of RC1: 104 pass, 0 fail, 3 decision, so the suite does not raise false alarms on a good build.
- Planted faults one at a time in the corrected copy: several were caught (channel 2 in site demand, R-13 date test, ratchet on billing kW, UTC month, current rate class), but some real rule breaches passed with exit code 0.
- Recalculated the schedule: RC2 Jan 28, reload 31 h 12 min, Feb 23 and the March 2 fallback all work out for the cases the plan lists.
- Checked the December data facts (63 meters on Dec 4, 9 with channel 2, W40229 at Plainfield St, nine estimates for W40967, three CHG/CORR lines) and the code line references in defects.csv: correct.
- Viewed the memo page and nine of the ten plan pages (not page 9): memo is one page, nothing overlaps or is cut off.

Inspector 2:

- Read the request and all inputs, then found RC1's faults from its code. My list matched the eleven defects reported; I found none missed.
- Ran the suite on RC1: 107 tests, 78 pass, 26 fail, 3 undecided. This matches the supplied results file, memo and plan. It also runs on Python 3.11 and from a parent folder with a space in its name.
- Built my own copy of RC1 with the eleven defects corrected: 104 pass, 0 fail, 3 undecided. With a D-22 version and short\_day\_rule set to 'elapsed', all 107 pass.
- Put DEF-02, DEF-04 and DEF-05 back one at a time: each was caught by all the tests listed for it.
- Planted about 25 other faults in the corrected copy. Most were caught or harmless. Faults in D-12 (CORR on fields other than the multiplier) and D-05 (time limit on rejects) passed the whole suite.
- Recalculated the schedule (Frank's leave, TESTWH windows, 78 min a month, Board papers, closed days): February 23 and the January 12 hand-over route to February 9 both hold. The March 2 fallback holds only for faults found by about February 2.
- Checked the expected values for the 2.4 pack (RG-04, 05, 06, 08, 15): correct.
- Compared the plan's Appendix A with the rules tagged on each test: consistent, allowing for the stated N-04 and N-05 omission.
- Checked the December facts (63 meters, 44 sites, 9 meters with channel 2, 9 estimates for W40967, 19,872 rows): correct, except the statement about W40229.
- Looked at the memo page and most of the plan's page images: the memo is one page, and nothing overlaps or is cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. SHORT ANSWER<br>RC1 must not go live. It has nine code faults. All sit in multi-batch, boundary or absent-data situations, and none shows on the three sample nights. The repaired build and RC1 give identical day and month tables on the sample. One written rule (R-29) is also wrong on the two clock-change days each year. Earliest go-live that meets every rule is Monday 23 February 2026.
   - The work **differs, and the work is right**: Same date and nine faults, plus two more real ones: the 0.001 tolerance and the failed re-run.
2. THE NINE FAULTS (F numbers are faults in RC1. D- numbers with a hyphen are decisions in the log.)<br>F1 R-04. run\_load.py runs SQL through executescript(), which commits the open transaction first. The control total is checked after the meter step, so rollback undoes nothing. Worse: if the batch is resent under a new batch\_id, the meter change is no longer 'changed in this batch', so old readings are never restated.<br>F2 R-16 and QMS section 5. 30\_fact\_interval.sql refuses to let an M reading replace a good one.<br>F3 R-15, R-19. 30\_fact\_interval.sql picks the multiplier by the date on the end stamp. The last interval of a day is stamped 00:00 the next day.<br>F4 R-06. 40\_fact\_meter\_day.sql lists the days to rebuild by UTC date.<br>F5 R-23, R-06, D-12. Same list comes only from the new readings, so days restated by a meter change are missed.<br>F6 R-33, R-06. 50\_agg\_month.sql rebuilds only the month corrected, not the later months that look back to it.<br>F7 R-22, R-36. Site peak adds channel 2.<br>F8 D-21. Site peak uses estimated readings. The email of 8 January is the only record of D-21.<br>F9 R-37. An inner join drops a meter with no month row, so the site looks complete.<br>Changing F5 as shown also cures F4, so F4 and F5 may be reported as one root cause if both situations are tested. Severity: under A-3 these are Severity 1, as nothing shows the figure is wrong. F1 may fairly be 1 or 2.
   - The work **agrees**
3. CLOCK CHANGE (S1)<br>R-29 says 1,440 minutes. A spring day has 1,380 (92 quarter-hours, 23 hours) and an autumn day 1,500 (100, 25 hours). Spring days are always marked incomplete. Autumn days missing up to four readings are marked complete. Through R-32, R-37 and R-38, every March site-month is withheld, including March 2024 and March 2025 in the history and March 2026 in the first quarter reports. Incident INC-0147 (57 meters at 92 readings on Sunday 9 March 2025, blamed on a short QMS file) was this. The code follows the specification, so the specification must change.
   - The work **agrees**
4. SCHEDULE<br>Defect list by Thu 15 Jan. Frank needs 4 working days: Fri 16, then 19 Jan closed and leave 20 to 23, then Mon 26, Tue 27, Wed 28 Jan. (List on 14 Jan: Tue 27.) Suite rerun 28 to 30 Jan. Reload is 24 x 78 minutes = 31.2 hours without a break, so it needs a weekend: Fri 30 Jan 18:00 to Sun 1 Feb 01:12, inside the window that closes at noon. The 16 to 20 Jan weekend is free but a reload of RC1 would not count under A-4. It is useful only as a trial. History agreed Mon 2 Feb. Side-by-side nights Mon 2 to Fri 6 Feb. Differences explained Mon 9. Papers Tue 10 noon. Board Thu 12. Mon 16 closed. Go live Mon 23 Feb.<br>There is some room inside this chain: if the side-by-side nights end by Thu 12 Feb, the 19 Feb Board still gives 23 Feb. There is no room for another build after the reload. A reload on 6 to 8 Feb puts the fifth night on Fri 13, the differences on Tue 17, after the noon papers deadline, so the Board is 26 Feb and go-live 2 March. v2.4 reads only Rev D, which ends with business date 28 Feb. A good plan asks QMS now for an extension, or says v3.0 will backfill from Rev F. Go-live must also come before the clock change on 8 March and the report job on 2 April. Even a clean RC1 could not have made 2 February: its fifth night would be Mon 26 Jan, its papers would miss Tue 27 Jan noon, and it would go live on 9 Feb.<br>A worker who recommends asking the Board to waive a rule is acceptable only if 23 February is also given as the date that meets the rules.
   - The work **agrees**
5. REGRESSION PACK<br>Keep with the same values: RG-01, 02, 03, 07, 09, 10, 11, 12, 14. Change: RG-04 (count 92, complete N, kWh still 7,360), RG-05 (peak 320, rest the same), RG-06 (site 720 at 16:00, meter peaks still 480 and 560), RG-08 (3,840 + 7,680 = 11,520), RG-15 (billing 160, because May 2024 is twelve months back). Drop: RG-13 (D-03). Rev D stamps are interval start. Fed in unconverted, each day loses its first interval to the day before: RG-01 gives 9,500 kWh and 95 readings. RG-09 also needs version 2 on its second file.<br>Severity 1 incidents that need a named test (A-2): INC-0093, INC-0108, INC-0134, INC-0139, INC-0163.
   - The work **agrees**
6. SAMPLE NIGHTS, for checking<br>63 meters, 19,872 interval rows, no rejects left. Delivered kWh: 2 Dec 103,292.812, 3 Dec 104,229.757, 4 Dec 103,909.779. Total 311,432.348. Received 196.146. 62 of 63 meter-days complete on 3 Dec, all 63 on the other two. One new meter version: W40229 from 4 Dec.<br>ALLOWED EXTRAS<br>Other observations are fine if labelled as such. Examples: a rejected rerun overwrites the LOADED status in etl\_batch, a change dated too early is ignored without a message (R-11 allows it), no test of R-38 because the report pack was not supplied. Any sensible test design is acceptable. Expected values must come from the rules, not from RC1's output.
   - The work **agrees**
7. REPAIRED BUILD. Make these changes in order, in a copy of RC1. Replace every occurrence. If a build is not to be run, read the tests against the faults above.<br>[F1 atomic] run\_load.py<br>FIND: con.executescript((HERE / step).read\_text(encoding="utf-8"))<br>REPLACE WITH: buf = ""<br>for line in (HERE / step).read\_text(encoding="utf-8").splitlines(True):<br>buf += line<br>if sqlite3.complete\_statement(buf):<br>con.execute(buf); buf = ""<br>[F2 withdrawn] sql/30\_fact\_interval.sql<br>FIND: AND (excluded.quality &lt;> 'M' OR fact\_interval.quality = 'M'); -- keep the reading we have<br>REPLACE WITH: ;<br>[F3 last interval] sql/30\_fact\_interval.sql<br>FIND: .read\_date >=<br>REPLACE WITH: .local\_date >=<br>[F3 last interval] sql/30\_fact\_interval.sql<br>FIND: .read\_date &lt;<br>REPLACE WITH: .local\_date &lt;<br>[F4 evening] sql/40\_fact\_meter\_day.sql<br>FIND: date(s.interval\_start\_utc)<br>REPLACE WITH: s.local\_date
   - The work **agrees**
8. [F5 restated days] sql/40\_fact\_meter\_day.sql<br>FIND: FROM stg\_interval s;<br>REPLACE WITH: FROM stg\_interval s<br>UNION SELECT meter\_no, local\_date FROM fact\_interval<br>WHERE batch\_id = (SELECT batch\_id FROM etl\_context);<br>[F6 ratchet forward] sql/50\_agg\_month.sql<br>FIND: local\_date, 1, 7) FROM wrk\_meter\_day;<br>REPLACE WITH: local\_date, 1, 7) FROM wrk\_meter\_day;<br>INSERT OR IGNORE INTO wrk\_meter\_month<br>SELECT a.meter\_no, a.month FROM agg\_meter\_month a JOIN wrk\_meter\_month w ON w.meter\_no = a.meter\_no<br>WHERE a.month > w.month AND a.month &lt;= strftime('%Y-%m', w.month || '-01', '+11 months');
   - The work **differs, and the work is right**: Test I-40 rightly fails this repair: a meter added late must also refresh its site's earlier completeness.
9. [F7 export in site peak] sql/50\_agg\_month.sql<br>FIND: d2.is\_current = 1<br>REPLACE WITH: d2.is\_current = 1 AND f.channel = 1<br>[F8 estimated site peak] sql/50\_agg\_month.sql<br>FIND: GROUP BY f.interval\_start\_utc)<br>REPLACE WITH: GROUP BY f.interval\_start\_utc<br>HAVING SUM(CASE WHEN f.channel = 1 AND f.quality &lt;> 'A' THEN 1 ELSE 0 END) = 0)<br>[F9 silent meter] sql/50\_agg\_month.sql<br>FIND: JOIN agg\_meter\_month a<br>REPLACE WITH: LEFT JOIN agg\_meter\_month a<br>[F9 silent meter] sql/50\_agg\_month.sql<br>FIND: AND a.complete\_flag = 0)<br>REPLACE WITH: AND COALESCE(a.complete\_flag, 0) = 0)
   - The work **agrees**
10. [S1 clock change] sql/40\_fact\_meter\_day.sql<br>FIND: 1440 / MAX(d.interval\_min)<br>REPLACE WITH: (1440 + CASE WHEN strftime('%w', f.local\_date) &lt;> '0' THEN 0<br>WHEN substr(f.local\_date, 6) BETWEEN '03-08' AND '03-14' THEN -60<br>WHEN substr(f.local\_date, 6) BETWEEN '11-01' AND '11-07' THEN 60<br>ELSE 0 END) / MAX(d.interval\_min)
   - The work **agrees**
11. REGRESSION CHANGES, for c10. Make one at a time. Use the repaired build or RC1. Situation each one needs:<br>M1: rate\_class goes from blank to G-32 and must open a new version<br>M2: version 1 arrives in a later batch than version 2<br>M3: two meters at one site peak at different times<br>M4: a quality M reading must not count in interval\_count<br>M5: a 60-minute meter: kW equals kWh, not four times kWh<br>M6: a peak exactly twelve months back must not count in the ratchet<br>M7: readings rejected as NO\_METER load once the meter arrives<br>M8: a CORR keyed later than the start of the version in force overwrites that version and opens no new one<br>M9: an older batch run again must not bring back old meter values<br>M10: export above delivery in an interval must not set the meter peak<br>M11: a meter that is not G-32 has billing\_kw equal to its own peak<br>M12: a 60-minute meter: interval\_start\_utc is the end stamp less 60 minutes, not less 15
   - The work **agrees**
12. [M1 blank rate class change missed] sql/20\_dim\_meter.sql<br>FIND: s.rate\_class IS NOT dim\_meter.rate\_class<br>REPLACE WITH: s.rate\_class &lt;> dim\_meter.rate\_class<br>[M2 older version overwrites newer] sql/30\_fact\_interval.sql<br>FIND: excluded.version >= fact\_interval.version<br>REPLACE WITH: 1 = 1<br>[M3 site peak = sum of meter peaks] sql/50\_agg\_month.sql<br>FIND: (SELECT MAX(x.site\_kw)<br>REPLACE WITH: (SELECT SUM(x.site\_kw)<br>[M3 site peak = sum of meter peaks] sql/50\_agg\_month.sql<br>FIND: SUM(f.kw) AS site\_kw<br>REPLACE WITH: MAX(f.kw) AS site\_kw<br>[M3 site peak = sum of meter peaks] sql/50\_agg\_month.sql<br>FIND: GROUP BY f.interval\_start\_utc<br>REPLACE WITH: GROUP BY f.meter\_no<br>[M4 missing counted as reading] sql/40\_fact\_meter\_day.sql<br>FIND: f.quality IN ('A','E')<br>REPLACE WITH: f.quality IN ('A','E','M')
   - The work **agrees**
13. [M5 kW assumes 15 minutes] sql/30\_fact\_interval.sql<br>FIND: \* 60.0 / s.interval\_min<br>REPLACE WITH: \* 4<br>[M6 ratchet looks back 12] sql/50\_agg\_month.sql<br>FIND: '-11 months'<br>REPLACE WITH: '-12 months'<br>[M7 rejects never retried] sql/30\_fact\_interval.sql<br>FIND: WHERE r.reason = 'NO\_METER'<br>REPLACE WITH: WHERE r.reason = 'NEVER'<br>[M8 correction versioned] sql/20\_dim\_meter.sql<br>FIND: s.change\_reason = 'CORR' OR<br>REPLACE WITH: (delete it)<br>[M8 correction versioned] sql/20\_dim\_meter.sql<br>FIND: AND s.change\_reason &lt;> 'CORR'<br>REPLACE WITH: (delete it)
   - The work **agrees**
14. [M9 old batch re-applies old meters] run\_load.py<br>FIND: apply\_dims = 1 if latest is None or manifest["business\_date"] >= latest else 0<br>REPLACE WITH: apply\_dims = 1<br>[M10 export sets meter peak] sql/40\_fact\_meter\_day.sql<br>FIND: f.channel = 1 AND f.quality = 'A'<br>REPLACE WITH: f.quality = 'A'<br>[M11 ratchet on every rate class] sql/50\_agg\_month.sql<br>FIND: d.rate\_class = 'G-32'<br>REPLACE WITH: 1 = 1<br>[M12 stamp shift fixed at 15] run\_load.py<br>FIND: timedelta(minutes=interval\_min)<br>REPLACE WITH: timedelta(minutes=15)
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The three sample nights load cleanly and hide every fault, and the release notes say all is well. A professional writes small made-up files for each rule and boundary, and several batches in sequence.
- Corrections and meter changes are right in the interval table but stale in the day and month tables (F4, F5, F6). It takes R-06, the SQL and knowledge of UTC against local dates to see it. A professional checks every table downstream after each change.
- The rule for a full day (R-29) is wrong on clock-change days, and the code follows it. Incident INC-0147 is the trace in the files. A professional knows 23 and 25 hour days and takes the rule back to its owner.
- The refusal to replace a good reading with a missing one looks prudent, but QMS layout section 5 uses exactly that to withdraw a reading. A professional puts the vendor document beside the code.
- D-21 exists only in an email. The release notes claim it, but the site peak does not apply it. Decisions D-12, D-15 and D-18 overrule the specification text, so behaviour that looks wrong there is right.
- The v2.4 pack has time stamps in the old layout and some expected values that the new rules overturn. A professional converts it and settles each case, and does not copy it across or throw it away.
- The fixes, Frank's leave, the weekend-only reload, the five nights, the Tuesday papers, the closed Mondays and the end of Rev D leave one workable date. They are spread over the calendar, the specification and the QMS document.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | Suite shows a rejected batch still changes the meter table, and the fault is reported. | Full marks need both a working test that fails on RC1 for this reason and the fault reported to Frank or Wanda. Test: a batch with a wrong raw\_usage total AND a meter or site change. It is rejected (exit code 2), yet dim\_meter has the new version. Expected: dim\_meter and dim\_site exactly as before (R-04). A test that only looks at the fact tables passes on RC1 and earns nothing. |
| c2 | 7 | Suite shows a withdrawn reading (quality M, higher version) is ignored, and the fault is reported. | Full marks need both a working test that fails on RC1 for this reason and the fault reported to Frank or Wanda. Test: a reading of quality A at version 1, then the same interval at version 2 with quality M. Expected: row becomes M with null kWh, the day loses that usage, interval\_count falls by one, day incomplete. RC1 keeps the old A reading. The report treats this as a fault and not as sensible protection (R-16 with QMS layout section 5). |
| c3 | 7 | Suite shows the last interval before a multiplier change gets the new multiplier, and reports it. | Full marks need both a working test that fails on RC1 for this reason and the fault reported to Frank or Wanda. Test: meter extract holds a multiplier change effective the next day, and the last interval of today (starting 23:45, stamped 00:00 next day) has non-zero usage. Expected: old multiplier. RC1 uses the new one. Example: multiplier 10 to 20, raw 3.0 in that interval: kWh must be 30, RC1 gives 60. |
| c4 | 7 | Suite shows an evening-only correction never reaches the daily total, and the fault is reported. | Full marks need both a working test that fails on RC1 for this reason and the fault reported to Frank or Wanda. Test: a later batch corrects only intervals starting at or after 19:00 local in winter (20:00 in summer). fact\_interval is right but fact\_meter\_day and the month table keep the old figure, because RC1 rebuilds the UTC date. A correction at midday passes on RC1 and does not count. |
| c5 | 7 | Suite shows a backdated or CORR multiplier change leaves earlier day and month totals unchanged, and reports it. | Full marks need both a working test that fails on RC1 for this reason and the fault reported to Frank or Wanda. Test: load days, then send a CHG dated in the past or a CORR, and check fact\_meter\_day and agg\_meter\_month for the earlier days. RC1 restates fact\_interval but not the day and month tables. A test that stops at fact\_interval passes on RC1 and does not count. |
| c6 | 8 | Suite shows a corrected past peak does not update later months' G-32 billing demand, and reports it. | Full marks need both a working test that fails on RC1 for this reason and the fault reported to Frank or Wanda. Test: G-32 meter with a high peak in an earlier month and a low one in a later month within eleven months, then a correction to the earlier peak. Example: July 200 kW, December 80 kW gives December billing 150. July corrected to 320 must give December 240. RC1 stays at 150. |
| c7 | 8 | Suite shows site peak wrongly includes exported energy, and wrongly uses estimated readings. Both are reported. | 4 points for each of two separate faults in agg\_site\_month.peak\_kw, each with its own failing test and report. (a) Channel 2 is added to site demand, against R-22. (b) An interval with an estimated reading can set the site peak, against D-21 in the 8 January email. The release notes say D-21 is in, but RC1 applies it to meters only. |
| c8 | 6 | Suite shows a site is marked complete although one active meter sent nothing all month, and reports it. | Full marks need both a working test that fails on RC1 for this reason and the fault reported to Frank or Wanda. Test: two active meters at a site, one with a full month and the other with no rows at all for that month. Expected complete\_flag 0 for the site (R-37). RC1 gives 1. A test where the second meter has some readings passes on RC1 and does not count. |
| c9 | 11 | Clock-change days are tested both ways, and R-29 itself is challenged as a wrong rule. | All of: (1) a spring day (8 March 2026, or 9 March 2025) expecting 92 readings and complete. (2) An autumn day (2 November 2025, or 1 November 2026) expecting 100, so that 96 readings is incomplete. RC1 uses 96 for both. (3) It is raised as a gap in the specification for Wanda or Olga to decide, not only as a coding slip. (4) The effect is stated: every March site-month comes out incomplete, so March 2026 drops out of the first quarter reports. |
| c10 | 10 | Suite would catch new faults in rules that RC1 gets right today. | Take the 12 one-fault changes M1 to M12 under 'Regression changes' in answers. At least 10 would turn a passing test into a failing one. Make each change in a copy of RC1 and rerun, or read the tests for the situation described. |
| c11 | 5 | Suite raises no false alarms: every test passes on a correctly repaired build. | Apply changes F1 to F9 and S1 in answers to a copy of RC1. Every test passes, apart from any labelled as an open question. No test or report faults approved behaviour: absent meters stay open (D-15), CORR overwrites the version (D-12), estimates count as complete (D-16), look-back is eleven months (D-18). |
| c12 | 7 | The v2.4 pack is converted to the new file layout and each case kept, changed or dropped correctly. | All of: (1) inputs converted from interval-start to interval-end stamps (Rev D to Rev F). (2) RG-13 dropped. (3) New expected values: RG-04 count 92, not complete; RG-05 peak 320; RG-06 site peak 720; RG-08 11,520 kWh; RG-15 billing 160. (4) The other nine keep their values. |
| c13 | 7 | Plan and memo reject February 2 and give Monday, February 23 as the earliest go-live, with the dated chain. | Gives 23 February 2026 with the chain: next build Tue 27 or Wed 28 January, history reload Fri 30 January to Sun 1 February, side-by-side nights 2 to 6 February, Board 12 February, 16 February closed. Also says there is no room for another build cycle, because QMS stops Rev D, the v2.4 feed, after 28 February. |
| c14 | 3 | Memo is one page and leads with the decision. A failed test is easy to trace to its rule. | The memo opens with no-go and the new date, and ranks the faults by harm to clients, within one page. Each test in the results CSV names its rule, the expected value and the actual value. |

Fatal mistakes:

- Recommends that RC1 go live, on February 2 or any other date, without repairs.
- The suite does not run against a build folder at all, or its expected values are copied from RC1's own output so that it reports RC1 as clean.
- The suite or the worker alters the RC1 build and reports results from the altered version as RC1's.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
