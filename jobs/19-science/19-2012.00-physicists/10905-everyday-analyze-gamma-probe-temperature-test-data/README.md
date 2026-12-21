# Analyze gamma probe temperature test data

[All jobs](../../../README.md) › [Science](../../README.md) › [Physicists](../README.md) › everyday assignment for O\*NET task 10905

> **O\*NET task:** Analyze data from research conducted to detect and measure physical phenomena.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Analyze gamma-ray spectra from three detector probes tested from -30 to +50 °C, then deliver a test report, analysis workbook and gain correction table. |
|:---|:---|
| Employer (invented) | Platteview Radiation Instruments, Inc., Omaha, NE |
| To hand over | Test report (PDF), analysis workbook (Excel) and gain correction table (CSV) |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 24) |
| Left for a person after the AI | **30 minutes**, so 97.7% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 30 minutes, 30 minutes, 35 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Debra Nakamura <d.nakamura@platteviewinstruments.com>  
> **To:** Austin Cooper <a.cooper@platteviewinstruments.com>  
> **Cc:** Kenneth Howard; Adaeze Wagner  
> **Date:** Monday, July 13, 2026, 8:12 AM  
> **Subject:** PR-220 temperature test, analysis and report by Thursday noon
>
> Austin,
>
> Tyler finished the PR-220 chamber run on Thursday. The spectra for all three probes, the chamber log, his run sheet and the test plan are attached. Please analyze the data and write it up as TR-26-018.
>
> I need three files by noon Thursday, July 16:
>
> 1. The test report, PDF. It goes to the design review that afternoon and then into the product file.
> 2. The analysis workbook behind it, .xlsx, with the results for every run and every unit.
> 3. The gain table, .csv, in the format in section 8 of the plan. Kenneth loads it into the 4.2 build on Friday, so it has to go in without editing.
>
> Work to Rev B of the plan. Report every requirement in section 7 unit by unit, with the measured value and the margin. "Pass" on its own is not a result.
>
> Kenneth's question is whether he can ship one common table or has to store one per probe. Answer that on the first page. If the common table only holds over part of the range, say which part, and say how far out each unit is where it fails.
>
> Every reported value carries an uncertainty, and the report must say what went into it. The counting error on these peaks is tiny. If that is all you quote, I will send it back. Show the peak fits at the temperature extremes as well as at 20 °C, so the reviewers can judge them for themselves.
>
> If a unit misses a limit, say so plainly and tell me what you think the data do and do not show about the cause. We have three probes, so keep the conclusions to what three probes can support.
>
> Keep the report to about six pages including figures.
>
> Debra
>
> Debra Nakamura  
> Director of Detector Physics  
> Platteview Radiation Instruments, Inc., Omaha, NE

Files that came with it ([all of them as text](inputs-as-text.md)):

- [TP-26-018\_RevB\_PR-220\_temperature\_test.docx](inputs/TP-26-018_RevB_PR-220_temperature_test.docx) · Word document, 93 KB
- [chamber\_log\_TP-26-018.csv](inputs/chamber_log_TP-26-018.csv) · CSV table, 24 KB
- [gain\_table\_blank.csv](inputs/gain_table_blank.csv) · CSV table, 1 KB
- [run\_sheet\_TP-26-018.xlsx](inputs/run_sheet_TP-26-018.xlsx) · Excel workbook, 7 KB
- [spectra\_PR220\_SN0114.csv](inputs/spectra_PR220_SN0114.csv) · CSV table, 61 KB
- [spectra\_PR220\_SN0116.csv](inputs/spectra_PR220_SN0116.csv) · CSV table, 61 KB
- [spectra\_PR220\_SN0121.csv](inputs/spectra_PR220_SN0121.csv) · CSV table, 61 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [gain\_table.csv](output/gain_table.csv) · CSV table, 1 KB
- [TR-26-018\_analysis.xlsx](output/TR-26-018_analysis.xlsx) · Excel workbook, 2.6 MB
- [TR-26-018\_PR-220\_temperature\_test.pdf](output/TR-26-018_PR-220_temperature_test.pdf) · PDF, 1.0 MB

TR-26-018\_PR-220\_temperature\_test.pdf (the first 2 of 6 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="TR-26-018_PR-220_temperature_test.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TR-26-018_PR-220_temperature_test.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> The TR-26-018 report (six pages), the analysis workbook and the gain table are done. The table keeps the blank's format and needs no editing to load. There is one firmware question to settle with Kenneth before Friday, below.
>
> **Kenneth's question: store one table per probe.** The common table keeps all three units within ±1.0 % only from −10 to +50 °C. Below that it fails:
>
> | Crystal temperature | SN 0114 | SN 0116 | SN 0121 |
> |---|---|---|---|
> | −20 °C | +0.57 % | +0.81 % | **−1.62 %** |
> | −30 °C | **+1.20 %** | **+1.57 %** | **−2.97 %** |
>
> - **Uncertainty (k = 2):** about ±0.4 % for SN 0114 and 0116, and ±0.6 % for SN 0121. At −10 °C, SN 0121 is inside the limit by less than that.
> - **Own tables:** every unit stays within ±0.3 %.
>
> **SN 0121 misses the resolution limit at −30 °C.** It measures 8.47 ± 0.06 % against 8.0 %. The broadening is abrupt, reversible and similar at all energies, with no loss of peak counts. The data do not identify the cause. It is the only unit from its PMT lot, so lot and unit cannot be separated. The report proposes a tube swap and more units from that lot.
>
> Requirements 7.2, 7.4 and 7.5 are met by all three units.
>
> **Question for Kenneth**
> - What does firmware 4.2 do outside −30 to +50 °C? The crystals reached −30.9 and +50.8 °C, just past the table ends. I assumed it extends the last segment. If it holds the end value instead, SN 0121 is −1.01 % out at −30.9 °C, a marginal miss even with its own table.
>
> **Points reviewers may raise**
> - **R06 is excluded.** It had 1 h of soak and the crystals were still cooling. R07 replaces it.
> - **Gain drift:** all three units drifted down over the week, SN 0121 by 0.5 %. This meets 7.4, but it is the largest part of the uncertainty. Counting error is under 0.01 %.
> - **Cold end of SN 0121's table:** it rests on a single accepted run.
>
> The prepared-by and approved-by lines are blank for signature. Don't open and re-save the CSV in Excel, because it will strip the leading zeros from the serial numbers.
>
> Files are in output/:
> - TR-26-018_PR-220_temperature_test.pdf
> - TR-26-018_analysis.xlsx
> - gain_table.csv

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 30 minutes | 1 | 1 |
| Without it | 65 minutes | 2 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The report answers the main question on page one, states the failures plainly with uncertainties, and the table file matches the required format. The known slips change neither the advice nor any number being loaded.
- **Nothing** (the middle answer). It answers the main question on page one, reports every limit for every probe, admits the one failure plainly, and the table file matches the required format. The known slips change no decision; the firmware question is already flagged.
- **Nothing**. I refitted the main peaks from the raw data and got the same correction table. The file matches the required format, and the one-table-per-probe answer is sound. The known faults are wording and small caveats that change no decision.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **45 minutes**
  - Say on page 1, in the results tables and in section 7 that shared-table errors at −30 °C also depend on firmware behaviour, giving the workbook's hold-last-row figures; add them to its summary. (20 minutes)
  - Add the probe-to-probe spread to the shared table's uncertainty at every temperature, or state that ±0.54 % covers only the three-probe average, in the report's tables and workbook notes. (25 minutes)
- **65 minutes** (counts)
  - Say on page 1, beside Table 2 and in section 7 that the shared-table −30 °C results also depend on firmware behaviour, quoting the workbook's held-row figures and adding them to its summary. (25 minutes)
  - Add the probe-to-probe spread to the shared table's uncertainty at every temperature, then correct Tables 5 and 6, their wording and the workbook; label ±0.54 % as the average's uncertainty only. (40 minutes)
- **65 minutes**
  - Say on page 1, under the results tables and in section 7 that the shared-table −30 °C results also depend on the firmware, giving the held-row figures already in the workbook. (25 minutes)
  - Add probe-to-probe spread to the shared table's uncertainty at every temperature in the workbook, then correct Table 5, the Table 6 note and the 'in service' wording. (40 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. Page 1 says only the own-table results depend on how the firmware treats temperatures beyond the table. The shared-table errors at −30 °C do too: if the last row is held, two probes pass (+0.49, +0.99 %) and SN 0121 worsens to −3.78 %. *(missing)*
2. The shared table's factor at −30 °C is given ±0.54 % uncertainty 'for a probe in service'. That leaves out the differences between probes, which are far larger: the three tested units sit +1.2, +1.6 and −2.8 % from the average. *(reasoning or advice)*

Slips that would do no harm:

1. Section 4 compares the three probes' gains as if all were at −30.9 °C. The 0.833 and 0.837 figures were measured at −30.8 and −30.6 °C; at −30.9 °C they would be about 0.832 and 0.835. *(fact or figure)*
2. The sentence 'Between the ends, gain falls from a maximum near +13 °C' is garbled. Gain peaks near +13 °C and falls towards both the cold and hot ends. *(wording)*

The verdict: The peak fits, correction table and pass/fail results hold up, and the advice to store one table per probe is sound. However, the shared-table errors at −30 °C omit a firmware condition that changes two verdicts, and that table's stated uncertainty is too small.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Page one tells Kenneth to store one table per probe, with the range where a common table works and each unit's error where it fails. | It answers Kenneth's table question at the top of page one, with every unit's error, margin and uncertainty against every requirement. | Answers the one-table-or-many question on page one with each probe's error, margin and uncertainty, and flags how firmware behaviour beyond the table changes the result. |
| What holds it back | It warns that firmware handling beyond the table affects own-table results, but misses that the common-table failures at −30 °C depend on it too. | Page one wrongly implies the shared-table errors at −30 °C do not depend on how the firmware handles temperatures beyond the table. | Page one says only own-table results depend on firmware behaviour past the table ends, though the shared-table errors at −30 °C shift too. |
| Why this grade | It answers the main question correctly, gives every result with margin and honest uncertainty, and supplies a ready-to-load table. It catches drift and firmware risks many would miss. The confirmed mistakes do not change the decision. | All three files are complete and usable, the main answer is right, and uncertainty and cause are handled with unusual care. The confirmed mistakes do not change the advice to store one table per probe. | All three files are usable as delivered, misses are stated plainly, uncertainty is properly built up, and conclusions respect the three-probe limit. The confirmed errors do not change the advice to store one table per probe. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It answers the one-table question on page one, and my own refit of the raw data gave essentially the same peak results. The gain table matches the required format. The two wording slips change no result or decision.
- **Nothing** (the middle answer). Recalculating from the raw data reproduced the main results and the gain table, which matches the required format. The report answers Kenneth's question on page one. The two loose statements change no result or decision.
- **Nothing**. It answers the table question on page one, reports every limit with margins and uncertainties, and the gain file matches the required format. The two wording slips change no result or decision, because the probe differences are shown prominently elsewhere.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **30 minutes**. Relabel 0.54 % as the uncertainty of the three-probe average, and add the much larger probe-to-probe spread for single probes, in the report's tables and the workbook.
- **30 minutes** (counts). Relabel the shared table's uncertainty as the three-probe average's only, and add the larger single-probe figure, including probe-to-probe spread, in the report and workbook for every temperature.
- **35 minutes**. Label the shared table's 0.54 % as the three-probe average only, and add a probe-to-probe uncertainty for single probes at every temperature, in the report and workbook.

### Confirmed mistakes

Mistakes that matter:

1. The shared table's uncertainty at −30 °C is given as 0.54 % "for a probe in service". That leaves out differences between probes: the three tested were 1.2 to 3.0 % off. The figure describes only the three-probe average. *(reasoning or advice)*

Slips that would do no harm:

1. The report says no spectral line shifts by more than 0.07 % relative to the main peak. The 1173 keV cobalt line, also fitted, shifts by up to 0.14 %. The claim holds only for the two lines tested; the pass result stands. *(fact or figure)*

The verdict: The report correctly answers the main question, one table per probe, with sound measurements, honest limits and a gain table in the required format. Its one significant flaw is an uncertainty for the shared table that is far too small for a probe in use.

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
| What it does best | Answers the one-table question on page one, with every unit's value, uncertainty and margin, and flags the firmware behaviour beyond the table ends. | Answers the one-table-or-three question on page one, with each probe's measured error, margin and uncertainty, and flags a real firmware risk. | Answers the one-table-or-three question on page one, with each unit's error, margin and uncertainty, backed by fits I could reproduce. |
| What holds it back | The common table's −30 °C uncertainty is labelled for a probe in service but leaves out the much larger differences between probes. | The common table's quoted uncertainty at −30 °C leaves out probe-to-probe differences, so it looks far more trustworthy for a single probe than it is. | The shared table's 0.54 % uncertainty at −30 °C is labelled for a probe in service but ignores probe-to-probe differences of up to 3 %. |
| Why this grade | My own refit of the main peak matched its numbers. It answers the question first, reports misses plainly and limits its claims. The mislabelled uncertainty matters little, because the report rejects the common table at that temperature. | The main results hold when refitted from the raw data, every requirement is reported probe by probe, and conclusions stay within three probes. The mislabelled uncertainty sits on a table the report already advises against using. | My own refit gave nearly identical results. The gain file matches the required format, and the report flags a firmware risk and gain drift many would miss. The mislabelled uncertainty is offset by unit errors on page one. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Refitted all 36 source-run 661.7 keV peaks from the raw MCA exports with my own code (background scaled to live time and stretched to gain). Positions agree within about 0.02 ch and resolutions within 0.01 %.
- Rebuilt crystal temperatures, drift and soak times from the chamber log. They match. R06 is correctly rejected (drift over 0.2 °C, 1 h soak) and all other runs pass.
- Rebuilt the cubic G(T) and the common table (reciprocal of mean G). 65 of 68 factors are identical and the other 3 differ by 0.0001.
- Recomputed the 7.1 residuals for every run. Common table gives +1.20, +1.57 and -2.97 % at -30 °C and -1.62 % for SN 0121 at -20 °C. It holds from -10 to +50 °C. Own tables stay within 0.3 %. All as reported.
- Recomputed the case where firmware holds the end row. SN 0121 comes out at -1.02 %, against -1.01 % reported.
- Recomputed 7.3, 7.4 and 7.5. SN 0121 misses at 8.47 %, repeatability is worst at 0.32 %, and net rates are within 0.6 % of the mean. All as reported.
- Fitted the 59.5 and 1332.5 keV peaks independently. Relative shifts are at or below 0.1 %, so 7.2 is met as reported.
- Checked the leave-one-out, quartic, linear-drift, interpolation-error, 1 % crossing and 0114/0116 agreement claims. All reproduce.
- Checked the SN 0121 energy-scaling argument (36, 20.1 and 17.3 % against 18.3 % measured at 59.5 keV). The arithmetic is right and the cause is not over-claimed.
- Compared gain\_table.csv with the blank. Header, order, temperatures, leading zeros and four decimals match, and it agrees with Table 6 and the workbook.
- Recalculated the workbook in LibreOffice. No formula errors and no changed values. Summary margins agree with the report.
- Viewed all six report pages. Figures and tables are readable, fits at the cold end, 20 °C and the hot end are shown, and the first page answers the common-table question.
- Checked message.md against the report and data. The figures agree.

Inspector 2:

- Refitted all 36 source-run 661.7 keV peaks from the raw spectra with my own Gaussian + linear fit: positions and resolutions agree with the report to about 0.1 ch and 0.03 % FWHM
- Averaged crystal temperatures and in-run drift from the chamber log: match; R06 drifts 0.55 to 0.64 °C and has 1 h soak, so excluding it is right; the other soaks are 4 h to within the log's resolution
- Refitted the cubic G(T) and rebuilt all 68 table factors: agree with gain\_table.csv to 0.0001; the common table is the reciprocal of the mean G as the plan defines
- Compared the CSV with the blank: same header, order, serials and temperatures; four decimals
- Recomputed the 7.1 residuals with own and common tables: match, including −2.97 %, −1.62 %, +1.57 % and +1.20 %; common range −10 to +50 °C confirmed
- Recomputed 7.3 and 7.4: SN 0121 8.47 % at −30 °C and the repeatability figures confirmed
- Checked 7.2 from the workbook peak positions: the 59.5 and 1332.5 keV figures are right; the 1173.2 keV line moves more than the report's blanket statement allows
- Checked leave-one-out, drift-term, crossing-temperature, 5 °C interpolation and fourth-unit prediction claims: all reproduce
- Checked the uncertainty budget arithmetic: sums are right; the stated scope of the common-table value is not
- Read the workbook formulas and cached values: no errors found; the fit plots for every run are present
- Looked at all six report pages: figures legible and consistent with the tables

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Common table does not meet ±1.0 % over the full range. From fits to the 661.7 keV peaks in accepted runs, residuals with the common table are about +0.5 % (0114), +0.8 % (0116) and -1.65 % (0121) at the -20 °C run, and +1.3 %, +1.7 % and -2.8 % at the -30 °C run. It holds from the -10 °C run (worst -0.7 %, 0121) up to +50 °C; on the fitted curves 0121 crosses 1 % near -15 °C. Per-probe tables are needed for the full range.
   - The work **agrees**
2. Each unit's own table meets 7.1 at every accepted run: worst residual about 0.15 % (0114), 0.1 % (0116) and 0.3 % (0121) with a cubic in (T-20).
   - The work **agrees**
3. Correction factors (1/G, cubic fit, offset subtracted, T from crystal thermistors) at -30 / -20 / 0 / +50 °C: 0114 1.192 / 1.102 / 1.011 / 1.108; 0116 1.187 / 1.099 / 1.010 / 1.112; 0121 1.241 / 1.124 / 1.014 / 1.106; common 1.206 / 1.108 / 1.012 / 1.109. All are 1.000 at 20 °C. Choice of fit moves them by roughly 0.002, a little more at the ends. The file has 68 rows.
   - The work **agrees**
4. Resolution at 661.7 keV: 0114 is 6.8-7.6 % and 0116 is 7.0-7.6 %, both within 8.0 % everywhere. 0121 is 7.2-7.6 % from -20 to +50 °C but about 8.4-8.5 % at -30 °C (run R07), so it fails 7.3 there by about 0.5 points.
   - The work **agrees**
5. Repeatability of the three 20 °C runs (R01, R08, R12) passes ±0.5 %: largest deviation from the mean about 0.14 % (0114), 0.11 % (0116), 0.32 % (0121). All three units drift downward, by about 0.26 %, 0.22 % and 0.54 % from R01 to R12.
   - The work **agrees**
6. One multiplicative factor serves 59.5 to 1332.5 keV: peak position ratios to 661.7 keV change by less than about 0.35 % at 59.5 keV and less than about 0.1 % at 1332.5 keV from R01, within the ±1.0 % limit.
   - The work **agrees**
7. Net 661.7 keV peak rate is about 295-300 counts/s in every accepted run and stays within about ±1.5 % of each unit's mean, inside ±5 %. The exact level depends on the continuum model.
   - The work **agrees**
8. Run R06 is excluded (crystals moved about 0.6 °C during acquisition, limit 0.2 °C) and R07 is used. 0121 is the only unit with a PMT from lot 25-203, which is consistent with a tube-lot effect, but one unit cannot separate tube, crystal and coupling.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
