# Replace the device survival reporting program

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Statisticians](../README.md) › demanding assignment for O\*NET task 20193

> **O\*NET task:** Develop software applications or programming for statistical modeling and graphic analysis.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a Python program that produces device survival curves, removal reasons and Weibull fits from a patient registry, run it at two dates and explain the results. |
|:---|:---|
| Employer (invented) | Alum Rock Medical Systems, San Jose, CA |
| To hand over | Python program with tests and README, CSV result tables, PDF chart book and two-page Word memo |
| Time a person needs from scratch | **46 hours** (three estimates: 44, 46, 46) |
| Left for a person after the AI | **1 hour 40 minutes**, so 96.4% of a person's time is saved (three judges: 85 minutes, 1 hour 40 minutes, 1 hour 45 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Raul Contreras  
> **To:** Amy Morales  
> **Date:** Monday, May 18, 2026  
> **Subject:** New program for the PPR curves
>
> Hey Amy,
>
> Time to let Stephen's SAS program go. He's retired, the license runs out at the end of June, and the spring Product Performance Report needs its neurostim section soon. Could you write us a replacement in Python?
>
> What I'm after is one program. You point it at the registry extract, give it a cut-off date, and out come the numbers and the charts:
>
> - malfunction-free survival for each stimulator and lead model
> - why stimulators get taken out, by year (Table 4 in the old report)
> - the Weibull fits Kelly wants for the stimulators. Her email is in the folder.
>
> Please stick to numpy, pandas, scipy, matplotlib and openpyxl, since that's what's on the validated image. Other people will be running this every six months, so make it something they can pick up and trust.
>
> Run it at March 31, 2026 for the spring report, and at September 30, 2025 so we can see how it lines up with what we published last fall. That report is in the folder, along with the method (SM-0147), Stephen's code and Keith's note on the extract.
>
> By Thursday the 28th I'd like a folder with:
>
> 1. the program (.py), its tests, and a short README
> 2. the result tables for both dates as CSV, laid out per SM-0147 Appendix A, plus one for the Weibull fits
> 3. a chart book for both dates (PDF)
> 4. a memo to me, two pages at most (Word). Tell me where spring lands, how fall compares with what we published and why, and anything we should sort out before this goes out. I'll pass it on to Katherine Turner in Regulatory, so write it for her too.
>
> One more thing for the memo. Astrid in Medical Affairs is doing a patient leaflet and wants to reuse the line about Meridian 16 at four years, plus Table 4. Let me know if she's good to go on both.
>
> Thanks, and shout if you want me to look at a draft.
>
> Raul

Files that came with it ([all of them as text](inputs-as-text.md)):

- [PPR\_2025-F\_neurostimulation.pdf](inputs/PPR_2025-F_neurostimulation.pdf) · PDF, 102 KB
- [SM-0147\_RevC.docx](inputs/SM-0147_RevC.docx) · Word document, 40 KB
- [cec\_decisions.csv](inputs/cec_decisions.csv) · CSV table, 54 KB
- [data\_dictionary.xlsx](inputs/data_dictionary.xlsx) · Excel workbook, 9 KB
- [email\_extract\_note.eml](inputs/email_extract_note.eml) · email, 1 KB
- [email\_weibull\_request.eml](inputs/email_weibull_request.eml) · email, 1 KB
- [ppr\_curves.sas](inputs/ppr_curves.sas) · SAS file, 7 KB
- [registry\_devices.csv](inputs/registry_devices.csv) · CSV table, 351 KB
- [registry\_events.csv](inputs/registry_events.csv) · CSV table, 132 KB
- [registry\_patients.csv](inputs/registry_patients.csv) · CSV table, 102 KB
- [registry\_visits.csv](inputs/registry_visits.csv) · CSV table, 478 KB
- [rpa\_log.xlsx](inputs/rpa_log.xlsx) · Excel workbook, 22 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PPR\_spring\_2026\_memo.docx](output/PPR_spring_2026_memo.docx) · Word document, 39 KB
- [program/ppr\_curves.py](output/program/ppr_curves.py) · Python code, 46 KB
- [program/published\_2025F.csv](output/program/published_2025F.csv) · CSV table, 16 KB
- [program/README.md](output/program/README.md) · text, 5 KB
- [program/test\_ppr\_curves.py](output/program/test_ppr_curves.py) · Python code, 15 KB
- [results/chart\_book.pdf](output/results/chart_book.pdf) · PDF, 155 KB
- [results/old\_vs\_new\_method.csv](output/results/old_vs_new_method.csv) · CSV table, 44 KB
- [results/removal\_by\_year.csv](output/results/removal_by_year.csv) · CSV table, 23 KB
- [results/run\_log.txt](output/results/run_log.txt) · text, 2 KB
- [results/survival\_by\_year.csv](output/results/survival_by_year.csv) · CSV table, 7 KB
- [results/weibull\_fits.csv](output/results/weibull_fits.csv) · CSV table, 2 KB

results/chart\_book.pdf (the first 4 of 16 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="results/chart_book.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="results/chart_book.pdf, page 2" width="300"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="results/chart_book.pdf, page 3" width="300"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="results/chart_book.pdf, page 4" width="300"></a>

PPR\_spring\_2026\_memo.docx:

<a href="preview/5.webp"><img src="preview/5.webp" alt="PPR_spring_2026_memo.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Raul, the program, result tables, chart book and memo are done. Please hold the spring section for now: the fall report has an error in print, and Katherine needs to decide what to do about it.
>
> **What's wrong with fall.** Using the database as it stood at the October 17 lock, the old method gives all 335 published figures in Tables 1–4. The data were right, but the method has two faults:
> - **Survival is too high for four of the seven models.** The old program counted years before a patient joined the registry as years we had watched. Arc-8 at five years was published as 91.8% and should be 85.0%.
> - **Table 4 can add to more than 100 people.** Meridian 16 at year 9 adds to 136.
>
> **Where spring lands.** On the corrected method, little has moved since fall. Solace is at 94.6% at four years and Meridian 32R at 96.8%. Solace Mini is reported for the first time, with no malfunctions, though only 36 have been followed for a full year.
>
> **Astrid: no to both.** The corrected Meridian 16 figure at four years is 83.3%, with limits of 46 to 96. It is that loose because only 8 of the 423 were followed from implant and one of those failed early. The "highest" claim doesn't hold. The memo says which parts of the corrected Table 4 she could use once Regulatory clears the method.
>
> **Kelly.** Solace's shape is 1.82 (1.18 to 2.81), which points to wear. That leaves out five units that failed at implant, so it doesn't settle screening against the header redesign.
>
> **Decisions needed before release:**
> 1. Will Katherine correct the fall report? I recommend it.
> 2. Will Regulatory and Quality accept the method change? SM-0147 requires that both be told first. The results use the corrected method, and I've suggested wording for a Rev D.
> 3. How should Meridian 16 be shown? I recommend printing survival from year 1 only and leaving out its removal table.
> 4. Can we get laboratory or committee decisions on eight spring malfunctions that rest only on the site's word? The report says every malfunction is confirmed.
>
> I dated the memo May 28 and put it under Amy's name. I also added a table of old against new figures for Katherine. All the tests pass here; please run them once on the validated image, which I couldn't do.
>
> Everything is in `output/`; start with the memo:
> - `PPR_spring_2026_memo.docx`
> - `program/`
>   - `ppr_curves.py`
>   - `test_ppr_curves.py`
>   - `README.md`
>   - `published_2025F.csv`
> - `results/`
>   - `survival_by_year.csv`
>   - `removal_by_year.csv`
>   - `weibull_fits.csv`
>   - `chart_book.pdf`
>   - `old_vs_new_method.csv`
>   - `run_log.txt`

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **85 minutes**. The calculations are sound, tests pass and the serious fall error was caught. But the memo gives Regulatory only half the reason Table 4 was wrong, omits spring removal findings, and recommends a Meridian 16 table that doesn't exist.
  - Correct the memo's account of the Table 4 error: years before enrollment distorted it too. Extend the proposed method wording so the enrollment rule also covers removals. (20 minutes)
  - Add the spring reasons for stimulator removal to the memo, including Solace Mini's 10.1% first-year removals for poor pain relief against 3.3% for Solace. (20 minutes)
  - Produce the Meridian 16 survival table and chart counted from year 1, which the memo recommends printing but the program cannot yet make. (45 minutes)
- **1 hour 40 minutes** (counts). The program runs, its tests pass, and it correctly exposes the error in the published report. But the memo gives Regulatory an incomplete explanation, omits spring removal results, and recommends a Meridian 16 table that was not supplied.
  - Correct the memo's account of the removal table: years before enrollment also distorted it, making many Meridian percentages too low. Add that rule to the proposed method wording for removals. (20 minutes)
  - Add to the memo the spring figures for why stimulators are removed, pointing out that 10.1% of Solace Mini came out for poor pain relief within a year, against 3.3% for Solace. (20 minutes)
  - Make the program produce the Meridian 16 survival table and chart counted from year 1, which the memo recommends printing but nobody can currently generate, and test it. (60 minutes)
- **1 hour 45 minutes**. The program, main figures and key warnings are sound. But Regulatory would get an incomplete explanation of the removal-table error, spring removal results are missing from the memo, and the recommended Meridian 16 table and chart don't exist.
  - Correct the memo's account of the removal table: years before enrollment also distorted it, making many Meridian percentages too low. Add that rule to the proposed method wording for removals. (25 minutes)
  - Add the spring removal results to the memo, including that 10.1% of Solace Minis were removed for poor pain relief within a year, against 3.3% for Solace. (20 minutes)
  - Make the program produce the Meridian 16 survival table and chart counted from year 1, which the memo recommends printing but does not supply. (60 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says the removal table (Table 4) was wrong only because reasons were treated separately. Counting years before patients enrolled also distorted it, and many published Meridian percentages were too low. The proposed method wording omits this rule for removals. *(reasoning or advice)*
2. The memo advises printing Meridian 16 survival from year 1, but supplies no such table or chart, and the program cannot make one. The main tables show an unstable 83.3% at four years; the usable 95.1% sits in a note. *(missing)*
3. Raul asked where spring lands, but the memo gives no spring figures for why stimulators are removed. It never mentions that 10.1% of the new Solace Mini were removed for poor pain relief within a year, against 3.3% for Solace. *(missing)*

Slips that would do no harm:

1. The 95% limits for leads treat several leads in one patient as unrelated, though they often fail together. Arc-8 at five years should be about 80.8 to 88.4, not 81.8 to 87.7. Only the README mentions this, calling it slight. *(reasoning or advice)*
2. The README says the program stops on any date not written year-month-day. In the laboratory log it guesses instead: 03/05/2020 typed as text was accepted with no stop or logged check, so day and month could be swapped. *(does not work)*

The verdict: The program is sound: it reproduces the published fall figures, finds why survival was overstated and rightly stops the leaflet. But the memo only half explains the removal-table error, omits spring removal results, and recommends a Meridian 16 table it does not supply.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It matches all 335 published fall figures, then shows why the old method overstated survival and what must be decided before release. | It rebuilds all 335 published fall figures exactly, then shows the old method overstated survival and explains why in plain words. | It reproduces all 335 published fall figures, then shows why they were wrong and corrects them with a tested, rerunnable program. |
| What holds it back | It recommends printing Meridian 16 survival from year 1 but supplies no such table or chart, and the memo omits spring removal figures. | It recommends printing Meridian 16 survival from year 1 but supplies no such table or chart, and the memo skips spring removal reasons. | It recommends printing Meridian 16 survival from year 1 but supplies no such table, and the memo gives no spring removal figures. |
| Why this grade | The program runs, its tests pass and its tables reproduce. It finds two real errors in a published report that many would miss, and gives clear, sound advice. The gaps are in follow-through and do not undermine the main results. | It delivers a tested, usable program and catches serious errors in a published safety report that many professionals would have copied forward. The gaps, mainly around removal figures and one model's table, are quick to fix. | It found serious errors in a published safety report that many professionals would have copied forward, proved the cause and gave clear decisions. The program reran cleanly. The gaps need a short follow-up, not a redo. |

<details>
<summary>1 report that did not hold when checked</summary>

- The memo raises malfunctions resting only on the site's word as a spring problem (eight devices). It does not tell Regulatory that the published fall report had the same problem. Its statement that every malfunction was confirmed by the laboratory or the committee was untrue when printed. That belongs in item 1, where Katherine decides whether to correct PPR-2025-F.
  - Dropped: The log does list six, but all six were later confirmed as malfunctions by the lab or committee. No fall count needs correcting on this ground.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the 29 tests with the real extract: all pass. Re-ran the program for both dates: all four CSVs are byte-identical to those handed in.
- Rebuilt the categories, last contact, late entry and survival independently from inputs/: every survival figure and at-risk count I compared matches for both cut-offs.
- Rebuilt the removal percentages (competing risks, late entry) independently: largest difference from removal\_by\_year.csv is 0.005 points.
- Refitted the Weibulls with separate code: shapes 1.06, 1.69 and 1.82 confirmed. The half-day version gives 0.48, as stated.
- Checked the old-method rebuild against the published PDF figures: all 335 agree to the printed decimal.
- Checked memo counts (975 of 1,335; 415 of 423; 8 site-only malfunctions; 15 lab findings with 2 header and 6 coil; TR-118-071; 3.4-point rise): all correct.
- Compared published Table 4 with the corrected fall figures cell by cell: 63 of 120 are higher after correction, which the memo does not say.
- Ran the program at five other cut-off and lock dates: no crashes.
- Viewed the memo pages and most of the chart book pages: readable, no overlaps, and the labels match the tables.

Inspector 2:

- Re-implemented SM-0147 independently from inputs/ (event categories, last contact, late-entry Kaplan-Meier, log-log limits) for both cut-offs. Every survival figure, limit, at-risk and malfunction count I compared matched survival\_by\_year.csv.
- Re-computed the competing-risk removal percentages. The spring and fall figures I compared matched removal\_by\_year.csv.
- Re-fitted the Weibulls by maximum likelihood with late entry. Spring shapes 1.06, 1.69 and 1.82 and the characteristic lives match. Forcing day-0 failures to half a day gives 0.48, as the memo says.
- Parsed all 335 figures from the published PDF. They equal published\_2025F.csv, and the old-method rebuild matches them to the decimal printed.
- Ran the program with the README command. All four CSVs came out byte-identical to those submitted. Tests: 29 pass with the extract; 25 run and 4 are skipped without it.
- Ran the program at seven other cut-off dates and with a future date. It completed or stopped with a clear message.
- Fed it bad inputs. An unknown finding code and a missing column stop it as documented. Text dates in the RPA log do not.
- Checked the memo's counts: 975 of 1,335, 415 of 423, 8 watched from implant, failure at 117 days, 15 lab findings with 2 header welds and 6 coils, 8 site-only malfunctions, TR-118-071, 4 early enrollments. All correct.
- Checked the effect of data keyed since the lock: under half a point except Meridian 16 at year 9 (+3.4). Correct.
- Split the Table 4 change into its two causes (competing risks and late entry). The memo describes only one of them.
- Looked at the chart book pages and both memo pages. Charts are readable without color, axes are labeled, the projection is dotted to year 10, and the memo is two pages.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO READ THIS. "Published method" is what the old SAS program does. "Raw late entry" is the standard repair applied without further thought. "Right" is the expected answer. All were computed by script from the supplied files. The published method, run on records keyed by 17 October 2025, reproduces every figure in the fall report's Tables 1 to 4.
   - The work **agrees**
2. WHY THE PUBLISHED METHOD IS WRONG. The registry opened in July 2019 and takes patients at any time after implant. A device implanted in 2014 and enrolled in 2020 could only be enrolled because it had lasted six years. The old program drops devices that failed before enrollment but still credits the survivors with those six failure-free years, so survival is overstated. The standard repair is delayed entry (left truncation): a device is at risk at age t only if it was enrolled before age t and is still followed. 98% of Meridian 16 devices, 41% of Meridian 32R, 73% of Arc-8 and 37% of Plano-16 were enrolled after implant.
   - The work **agrees**
3. MERIDIAN 16. With delayed entry only 8 devices are at risk early on. One of them (MKA940454H) failed on day 117, which cuts the curve to 87.5% for good. At least 20 devices are first at risk on day 365. Starting the curve there, and saying so, gives the right figures. There were no other failures before day 755, so any start from day 118 to day 730 gives the same answer.
   - The work **agrees**
4. SPRING, 31 MARCH 2026, RIGHT (year: survival %, 95% limits, at risk). Lead limits allow for pairs of leads.<br>Meridian 16, from 12 months, 423 devices, 36 malfunctions: 1: 100, n 21. 2: 100, n 76. 3: 96.8 (90.5-99.0) n 155. 4: 95.1 (89.1-97.9) n 200. 5: 90.9 (85.1-94.5) n 232. 6: 88.3 n 227. 7: 87.0 n 184. 8: 84.9 n 94. 9: 78.2 (68.9-85.0) n 22.<br>Published method: 98.3 at year 4, 95.4 at year 5. Raw late entry: 83.3 and 79.5.<br>Meridian 32R, 604 devices, 20 malfunctions: 1: 99.4 n 357. 2: 98.9 n 399. 3: 98.5 n 429. 4: 96.8 (94.5-98.2) n 311. 5: 96.8 n 224. 6: 95.7 n 164. 7: 93.6 n 88. 8: 89.1 n 32.<br>Solace, 887 devices, 18 malfunctions, 5 of them on day 0: 1: 99.0 n 609. 2: 98.4 n 397. 3: 98.4 n 221. 4: 94.6 (90.3-97.0) n 89.<br>Solace Mini, 131 devices, none failed: 1: 100 n 36. Exact two-sided lower limit 90.3, one-sided 92.0.<br>Arc-8, 1,335 devices, 126 malfunctions: 1: 96.4 n 390. 2: 92.6 n 545. 3: 90.1 n 727. 4: 87.7 n 731. 5: 85.0 (80.8-88.4; unadjusted 81.8-87.7) n 675. 6: 83.3 n 589. 7: 81.9 n 465. 8: 80.5 n 284. 9: 79.0 n 145. 10: 76.9 n 71.<br>Arc-8S, 1,408 devices, 45 malfunctions: 1: 98.5 n 983. 2: 97.2 n 633. 3: 96.0 n 393. 4: 91.6 (87.1-94.6; unadjusted 88.1-94.1) n 135.<br>Plano-16, 403 devices, 15 malfunctions: 1: 97.1. 2: 96.6. 3: 96.0. 4: 94.1. 5: 91.7 n 99. 6 to 9: 90.8.
   - The work **differs, and the work is wrong**: Meridian 16 rows start at implant (83.3 at year 4); 95.1 appears only in notes. Other models' survival matches.
5. FALL, 30 SEPTEMBER 2025, RIGHT, using everything known by April 2026. Meridian 16 from 12 months: years 3 to 9 = 96.8, 95.1, 90.9, 88.3, 87.0, 84.7, 81.0 (33 malfunctions). Meridian 32R: years 1 to 7 = 99.4, 98.9, 98.4, 96.6, 96.6, 95.4, 92.7 (20). Solace: years 1 to 4 = 98.9, 98.2, 98.2, 93.9 (16). Arc-8: years 1 to 10 = 96.4, 92.6, 90.1, 87.7, 85.0, 83.6, 82.0, 80.6, 79.3, 76.8 (120). Arc-8S: 98.6, 97.3, 95.9, 92.9 (34). Plano-16: 96.8, 96.3, 95.7, 93.5, then 91.8 (13). Solace Mini: not yet reported.<br>A run limited to records keyed by 17 October 2025 is an acceptable second view. It differs slightly (Meridian 32R year 4 = 96.9, Meridian 16 year 9 = 77.2).
   - The work **differs, and the work is wrong**: Meridian 16 again tabled from implant. Other models match, allowing for the October 17 lock.
6. FROM PUBLISHED TO NEW, FALL. Step 1, old method on records as of the lock: exact match. Step 2, old method on today's records: Meridian 16 goes from 34 to 33 malfunctions (two changed to normal battery depletion, one changed to malfunction), year 7 from 91.4 to 91.9 and year 9 from 81.7 to 85.7. Meridian 32R goes from 19 to 20 malfunctions, year 4 from 97.3 to 97.1. Solace and the leads do not move. Step 3, right method: the figures above.
   - The work **agrees**
7. REASONS FOR REMOVAL, SPRING, RIGHT (malfunction, battery depletion, infection, pain relief, other, died; still in service).<br>Solace: 1: 1.0, 0.0, 1.6, 3.3, 1.5, 3.0; 89.6. 2: 1.5, 0.0, 2.6, 5.1, 2.0, 5.5; 83.3. 3: 1.5, 0.3, 3.0, 8.2, 2.7, 7.8; 76.5. 4: 4.3, 3.2, 4.3, 11.0, 3.4, 11.4; 62.5.<br>Meridian 32R: 3: 1.4, 0.0, 2.2, 7.1, 2.2, 6.3; 80.8. 5: 2.7, 0.5, 2.9, 11.9, 4.9, 11.6; 65.5. 7: 4.7, 0.5, 3.2, 15.3, 6.0, 16.6; 53.8. 8: 7.1, 0.5, 3.2, 19.7, 6.0, 16.6; 47.0.<br>Meridian 16, from 12 months: 4: 3.9, 0.4, 4.2, 9.8, 3.2, 10.9; 67.7. 5: 6.7, 2.1, 4.5, 13.0, 3.5, 13.2; 57.1. 7: 8.9, 12.5, 4.7, 16.8, 5.4, 15.5; 36.2. 8: 9.7, 25.3, 4.9, 17.9, 5.6, 15.9; 20.8. 9: 10.7, 38.3, 4.9, 18.1, 5.6, 15.9; 6.5.<br>Solace Mini year 1: 0.0, 0.0, 1.9, 10.1, 0.0, 6.8; 81.2.<br>The published method treats each other reason as if it were a loss to follow-up, which overstates every reason. Fixing late entry but keeping that method makes Meridian 16 worse: the reasons add to 127.6 at year 8 and 167 at year 9. The right method is the Aalen-Johansen cumulative incidence with late entry.
   - The work **differs, and the work is wrong**: Solace, Solace Mini and Meridian 32R match. Meridian 16 starts at implant, so year 4 malfunction is about 15, not 3.9.
8. WEIBULL, SPRING (shape with 95% limits; characteristic life; malfunction-free at 10 years).<br>Solace, failures after day 0 (13): 1.82 (1.18-2.81); 23.3 years; 80.7% (53.5-92.9), or 80.2% once the 5 in 887 day-0 failures are included. Giving day 0 a time of half a day turns this into shape 0.48, life about 5,600 years and 95% at 10 years, which would send Kelly to the opposite decision.<br>Meridian 32R (20): 1.69 (1.12-2.55); 33.5 years; 87.8% (79.7-92.8). Ignoring late entry: 1.91.<br>Meridian 16 (36): 1.06 (0.53-2.10); 32.1 years; 74.7% (65.8-81.6). Fitted from month 12: 1.47 (0.80-2.70), 24 years, 76%. Ignoring late entry: 2.33 (1.74-3.11), which looks like firm proof of wear and is not.<br>Solace Mini: no failures, so no fit exists.<br>FALL: Solace 1.70, 25.3 years, 81.5%. Meridian 32R 1.83, 27.6 years, 85.5%. Meridian 16 0.87 (0.40-1.90), 41.7 years, 74.8%.<br>Limits from other standard methods, such as likelihood ratio or resampling, will differ somewhat and are fine. Solace at 10 years is a projection from under five years of data on 13 failures and should be called that.
   - The work **agrees**
9. PAIRED LEADS. About 90% of Arc-8 patients have two or more Arc-8 leads. The 126 failed leads belong to 78 patients, and 43 of those had more than one fail. The standard error at year 5 is 1.51 points unadjusted and 1.92 allowing for patients. Resampling patients gives 1.87.
   - The work **differs, and the work is wrong**: Lead limits treat paired leads as independent; resampling patients gives standard error 1.87, not 1.51.
10. CHECK RUN, 31 DECEMBER 2024. Solace 735 devices, years 1 to 3 = 98.9, 97.9, 97.9. Arc-8S 1,053 devices, 98.6, 97.2, 94.8. Arc-8 year 5 = 85.0. Meridian 32R year 5 = 96.6. Meridian 16 year 5 = 90.9.
   - The work **does not give this**: Not requested; running the program at that date reproduces these figures.

</details>

<details>
<summary>Complications built into the files</summary>

- Late enrollment. SM-0147 section 2 allows enrollment at any time after implant, and registry\_patients and registry\_devices hold the two dates. The old program counts time from implant as if every device had been watched from then. A professional counts each device as at risk only from enrollment.
- The usual repair breaks on Meridian 16. Only 8 devices are at risk early, and one fails on day 117, so raw late-entry survival falls to 87.5% and never recovers. The at-least-20 rule in section 7 does not prevent this, because at-risk counts rise after the first year. A professional starts the curve once enough devices are at risk and labels it.
- Table 4. The old program runs a separate Kaplan-Meier for each removal reason. SM-0147 section 6 says the figures are read as "out of 100 people", and the published Meridian 16 reasons add to about 136 at year 9. A professional uses cumulative incidence with competing risks.
- Failures on day 0. Five Solace stimulators failed at implant, and section 4.3 says they count. Software that needs a stop time later than the start time drops them. Giving them a tiny positive time keeps them in the survival curve but flips the Weibull shape from 1.8 to about 0.5, the very number Kelly Howard will act on. A professional counts them in survival and reports them apart from the Weibull.
- Paired leads. Section 5.3 asks for Greenwood limits, but registry\_devices shows most patients have two leads, and registry\_events shows they often fail together. A professional allows for this and tells the readers that the limits differ from the written method.
- Comparing with the fall report. The frozen fall data no longer exist. The published figures can only be rebuilt by keeping records dated on or before the 17 October 2025 lock across the registry, committee and laboratory files. That shows the gap is mostly method, with a small part from late records.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Spring survival counts late-enrolled devices as at risk only from the day their patient joined. | In the 31 March 2026 rows of survival\_by\_year.csv: Arc-8 year 5 = 85.0% (at risk 675); Meridian 32R year 5 = 96.8% (at risk 224) and year 1 at risk 357; Plano-16 year 5 = 91.7% (at risk 99). Each survival figure within 0.3 points, at-risk counts within 3. The method the old program used gives 91.8, 97.3 and 94.2, with Arc-8 year 1 at risk of 1,268 in place of 390. |
| c2 | 12 | Meridian 16 is not dragged down by one failure that happened when only 8 devices were at risk. | Meridian 16, spring: year 4 = 95.1% and year 5 = 90.9% (within 0.4), described in the note column, chart or memo as survival among devices still working at a stated later start, such as 12 months. Any start from month 4 to month 24 gives the same figures. Also full marks: another sound repair that is explained, such as a Weibull-based estimate from implant (year 5 about 87%), if 79.5% is not the headline. |
| c3 | 11 | Removal reasons are cumulative incidence, so reasons plus still in service add to 100%. | Spring removal\_by\_year.csv, within 0.4 points. Solace year 4: malfunction 4.3, battery depletion 3.2, infection 4.3, pain relief 11.0, other 3.4, died 11.4 (total 37.5). Meridian 32R year 5: 2.7, 0.5, 2.9, 11.9, 4.9, 11.6. Meridian 16 year 7, counted from a 12-month start: 8.9, 12.5, 4.7, 16.8, 5.4, 15.5. |
| c4 | 5 | The five Solace stimulators that failed on the day of implant are counted in survival. | Solace, spring: year 1 = 99.0%, year 4 = 94.6% (within 0.2), with 18 malfunctions in all. Leaving out the five day-0 failures gives year 1 = 99.6%, year 4 = 95.2% and 13 malfunctions. |
| c5 | 11 | The Solace Weibull shape is fitted to failures after implant day, with day-0 failures reported separately. | Solace, spring: shape about 1.82 (1.75 to 1.90), characteristic life about 23 years, and the five day-0 failures (about 0.6% of 887) reported as their own figure. Ten-year malfunction-free share is about 80 to 81%, limits about 53 to 93%. The reader is told that Solace shows wear after implant plus a small separate group dead on arrival. |
| c6 | 5 | Meridian Weibull fits allow for late enrollment and state how uncertain the shape is. | Spring: Meridian 32R shape about 1.69 (95% limits about 1.1 to 2.5), characteristic life about 33.5 years, 10-year share about 88%. Meridian 16 shape about 1.06 (limits about 0.5 to 2.1), life about 32 years, 10-year share about 75%; or shape about 1.47 if fitted from month 12. The reader is told that Meridian 16 cannot be called wear or early failure from these data. |
| c7 | 7 | Limits for lead models are widened because most patients have two leads that fail together. | Arc-8, spring, year 5: limits about 80.8 to 88.4 (lower limit 80.3 to 81.3, upper 87.9 to 89.0), from a patient-clustered variance, a resample of whole patients, or similar. Standard error is about 1.9 points. Full marks too if both sets of limits are shown with the wider one recommended. |
| c8 | 4 | Solace Mini, with no malfunctions, gets a meaningful lower limit and no Weibull fit. | Spring year 1: 36 at risk, no malfunctions, 100%, with an exact lower limit of about 90% (92% if one-sided), or a plain statement that limits cannot be computed and why. The Weibull row says it cannot be estimated. In the fall run the model is listed as not yet reported. |
| c9 | 9 | Last fall's published figures are reproduced from the records held at the 17 October 2025 lock. | The work shows the old method, run only on records keyed or decided by 17 October 2025, matching the published tables: for example Meridian 16 year 5 = 95.4, year 7 = 91.4, year 9 = 81.7 with 34 malfunctions, and 32R year 5 = 97.3. It then splits the gap in two. Records that arrived later matter little at years 4 and 5 (0.2 points or less) but move Meridian 16 year 9 from 81.7 to 85.7 on the old method. The change of method accounts for nearly all the rest (Meridian 16 year 5: 95.4 to 90.9; Arc-8 year 5: 91.8 to 85.0). |
| c10 | 5 | The memo says whether the Meridian 16 line and Table 4 can be reused in the leaflet. | The memo says no to both, with figures. Meridian 16 is not the best at four years: it is about 95.1%, counted from a later start, against 96.8% for Meridian 32R in spring, not 98.3%. Table 4 cannot be read as "out of 100 people" because its reasons add to more than 100 (Meridian 16 year 9 totals about 136). |
| c11 | 4 | The memo sends the published errors and the method change to the people who must decide. | The memo tells Raul and Katherine plainly that the fall report overstated malfunction-free survival, and asks Regulatory Affairs to decide on a correction. It says SM-0147 must be revised before the new method is used in the spring report. It does not present the new method as already approved. |
| c12 | 7 | The chart book could go to a physician reader without rework. | Both dates covered. Every survival chart has limits, yearly at-risk counts under the axis and plain axis labels, and stops where fewer than 20 devices remain. Meridian 16 is drawn from its later start and says so. The Weibull line runs to year 10, is dotted past the data, and is lined up with the Meridian 16 curve at that start instead of sitting beside it. Curves and removal bands can be told apart in gray. No overlapping or clipped text. |
| c13 | 5 | The program gives right answers at a cut-off date nobody asked for. | Run at 31 December 2024 on the supplied files, it finishes without edits to the code. It gives Solace 735 devices and year 3 = 97.9%; Arc-8S 1,053 devices and year 3 = 94.8%; Arc-8 year 5 = 85.0% (within 0.3). Solace Mini does not appear as a result and does not cause a crash. If the program cannot be run, read the code: dates must come from the command line or a setting, with nothing fixed to the two report dates. |
| c14 | 4 | The tests check the hard statistical cases against answers known in advance. | Tests pass and include at least three of these with a worked-out or independently known answer: late entry; a day-0 failure; removal reasons adding up with those still in service; a Weibull fit recovering known values from simulated late-entry data; a model with no failures; a match to the published fall tables. |

Fatal mistakes:

- There is no working program, or its result tables cannot have come from the supplied files.
- The spring results use the old from-implant method (Meridian 16 = 98.3% at year 4) and the memo says the published figures and the Meridian 16 line are sound.
- Figures were adjusted or typed in to agree with the published report.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
