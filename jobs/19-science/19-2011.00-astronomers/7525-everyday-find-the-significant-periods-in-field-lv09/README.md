# Find the significant periods in field LV09

[All jobs](../../../README.md) › [Science](../../README.md) › [Astronomers](../README.md) › everyday assignment for O\*NET task 7525

> **O\*NET task:** Analyze research data to determine its significance, using computers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Analyse a season of telescope brightness measurements for 27 candidate stars, decide which vary significantly, measure their periods, classify them, and deliver a results table and plots. |
|:---|:---|
| Employer (invented) | Pumpkin Creek Observing Services, Bridgeport, NE |
| To hand over | Excel results workbook and PDF of light-curve plots |
| Time a person needs from scratch | **24 hours** (three estimates: 22, 24, 26) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | GPT-6.1 Terra: nothing; Muse Ember: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 45 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Martha Oliver <moliver@pumpkincreekobserving.com>  
> **To:** Tyler Bailey <tbailey@pumpkincreekobserving.com>  
> **Date:** Monday, November 16, 2026, 8:40 AM  
> **Subject:** LV09 period analysis for Janice Friedman, due Friday
>
> Tyler,
>
> The last LV09 night was November 8 and Mary has finished the photometry. Please run the variability analysis on the 27 candidates and put together the results set for Janice Friedman at Medicine Bow State. She is picking her spectroscopy targets for January from it, so she needs to know which of these stars really vary, which have a period she can rely on, and what kind of star each one is.
>
> I need two files, named and laid out the way Attachment B of the work order says:
>
> - LV09_results.xlsx, with the results and method sheets
> - LV09_plots.pdf, with the plots for all 27 stars
>
> Attached:
>
> - LV09_photometry.csv and LV09_frames.csv, the light curves and the frame data
> - LV09_candidates.xlsx, the candidate list, plus eight constant stars from the same frames so you can see what the systematics look like
> - LV09_reduction_notes.txt, Mary's notes
> - LV09_night_log.xlsx
> - WO_2026-031_Attachment_B.pdf
>
> Every candidate gets a row, including the ones that turn out to be nothing. Her students read the results sheet with a script, so keep the column names exactly as they are in the attachment.
>
> Please have both files to me by noon Friday, November 20. I'll send them on to her that afternoon.
>
> Thanks,  
> Martha
>
> Martha Oliver  
> Director of Science Operations  
> Pumpkin Creek Observing Services  
> Bridgeport, Nebraska

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LV09\_candidates.xlsx](inputs/LV09_candidates.xlsx) · Excel workbook, 10 KB
- [LV09\_frames.csv](inputs/LV09_frames.csv) · CSV table, 75 KB
- [LV09\_night\_log.xlsx](inputs/LV09_night_log.xlsx) · Excel workbook, 8 KB
- [LV09\_photometry.csv](inputs/LV09_photometry.csv) · CSV table, 1.6 MB
- [LV09\_reduction\_notes.txt](inputs/LV09_reduction_notes.txt) · text, 2 KB
- [WO\_2026-031\_Attachment\_B.pdf](inputs/WO_2026-031_Attachment_B.pdf) · PDF, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LV09\_plots.pdf](output/LV09_plots.pdf) · PDF, 1.3 MB
- [LV09\_results.xlsx](output/LV09_results.xlsx) · Excel workbook, 11 KB

LV09\_plots.pdf (the first 2 of 9 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="LV09_plots.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="LV09_plots.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Martha,
>
> LV09_results.xlsx and LV09_plots.pdf are ready for Janice, named and laid out as Attachment B asks. Every candidate has a row and a plot.
>
> | Code | Stars | Which |
> |---|---|---|
> | PER | 17 | See the next table |
> | VAR | 3 | LV09-1133 and LV09-2248 (slow red giants), LV09-2111 (flare star) |
> | BLD | 1 | LV09-1450, which picks up light from LV09-1447 |
> | NON | 6 | LV09-0205, -0471, -0948, -1718, -1754, -1949 |
>
> | Kind of periodic star | Stars (LV09-) |
> |---|---|
> | Eclipsing binaries | 1005, 2345 |
> | Contact binaries | 0576 (type uncertain), 0819, 1073 |
> | RR Lyrae | 0598, 1447 |
> | Delta Scuti | 0448 (two periods), 0953, 2320 |
> | Spotted rotating stars | 0313, 0315, 0832, 0869, 1137, 1976 |
> | Semiregular red giant | 1533 |
>
> **What Janice should know when choosing targets**
> - **Periods:** All 17 have a false-alarm probability below 0.0001. The binaries, RR Lyrae and Delta Scuti periods are precise. The spotted stars' periods are sound, but their spots change, so predicted phases will drift by January. LV09-1533's 37.1 d is an average over about three cycles.
> - **Types:** They come from the light curves and Gaia data only. A colon marks the uncertain ones, including all six spotted stars.
> - **LV09-0869:** It could instead be a binary at twice the listed period. Velocities would settle that.
>
> **What to check before you send it**
> - **LV09-0205:** I coded it NON because its only change is a 31 mmag drop exactly at the September camera break. The constant stars shifted by 5 mmag or less. Mary may want to check that star's flat-fielding.
> - **Corrections I added:** The delivered photometry has no colour term, which gave LV09-0948 and LV09-1754 false one-day periods. I corrected for that, for small nightly zero-point shifts and for a moonlight effect on faint stars, all measured from the eight constant stars. LV07 and LV08 may need the same if they were reduced the same way.
> - **Her students' script:** Where the `fap` column shows "&lt;0.0001", the cell holds the number 0.0001, so it still reads as numeric. LV09-1133 and LV09-2248 also show a tiny `fap` but have no reliable period, so the script should select on `code`, not on `fap` alone.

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

- **Nothing**. All 27 stars have a verdict, plots and the agreed columns, and false signals were caught. The one confirmed slip is an incomplete explanation for a star correctly marked as not varying, so no target choice changes.
- **Nothing** (counts). All 27 stars have a row and plots in the agreed layout, with sound verdicts, periods and types. The one known slip is an incomplete explanation for a star correctly marked as not varying, which changes no target choice.
- **Nothing**. All 27 stars have a verdict, plots and the agreed columns, and false signals were caught. The one slip is an incomplete explanation for a star correctly marked as not varying, which changes no target choice.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The note on LV09-1718 blames its extra scatter on moonlight and nightly offsets only. An 8 mmag jump when the camera was refitted also contributes, and the quoted 10.2 mmag is reached only after removing it. The "not variable" verdict still stands. *(missing)*

The verdict: All 27 stars are sorted correctly, and the periods, amplitudes and star types hold up when recalculated from the raw measurements. The only flaw found is one star's note, which leaves out a camera-related cause of its scatter without affecting its result.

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
| What it does best | It separates real variables from instrument effects for all 27 stars, doubles binary periods correctly, and tests significance against real night-to-night scatter. | It separates real variables from instrument faults, neighbour light and false one-day periods, and gives binaries their true orbital periods. | It separates real variables from camera, colour, saturation and neighbour-light artefacts, and gives true orbital periods with honest errors and cautions. |
| What holds it back | The remark on LV09-1718 leaves out an 8 mmag camera-break jump as one cause of its extra scatter. | The note on LV09-1718 omits the small camera-refit jump as a cause of scatter, though the verdict is unaffected. | The remark on LV09-1718 leaves out a small camera-break jump that contributed to its scatter, though the verdict is unaffected. |
| Why this grade | Every star has a sound verdict, believable period and useful caution, in exactly the agreed layout. It avoids traps many professionals would hit, such as false one-day periods and half-length binary periods. The only slip is harmless. | All 27 stars are sorted correctly, in the exact layout required, with honest uncertainties and useful warnings about which periods to trust. Many professionals would miss at least one trap here; the only slip is harmless. | All 27 stars are sorted with no mistake that matters, in the exact agreed layout. It catches traps many professionals would miss, such as half-periods, false one-day signals and a contaminated neighbour, and says plainly what remains uncertain. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Both files follow the agreed layout and cover all 27 stars. My own rerun of the period search matched the reported periods, and false signals are correctly explained. The uncertain cases are clearly marked, so it can go to the client.
- **Nothing** (counts). All 27 stars have a row and a plot in the agreed layout. False signals from the camera, colour and a neighbouring star are caught, periods match the plots, and doubtful types are marked. It can go to the client.
- **Nothing**. All 27 stars have a row and a plot in the agreed layout. False signals are traced to their causes, the periods fit the plotted data, and doubtful star types are marked. It can go to the client as it is.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 27 stars are sorted correctly, and the periods, amplitudes and reference times hold up when recomputed from the raw measurements. False signals are traced to their causes, uncertain types are marked, and both files follow the agreed layout. No mistakes were found.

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
| What it does best | It separates real variables from instrument effects, neighbour light and false one-day periods, and explains the cause for every star. | It separates real variables from instrument effects star by star, using corrections measured from the constant stars and a significance test that respects night-to-night scatter. | It separates real variation from instrument effects star by star, correcting colour, nightly and camera-break errors, and says how far each period can be trusted. |
| What holds it back | Upper limits sit in the fap column as plain 0.0001, so a script cannot tell a limit from a measured value. | Upper limits in the false-alarm column are stored as plain 0.0001, so a script cannot tell them from a measured value without reading the method sheet. | Upper-limit false-alarm values are stored as a plain 0.0001, so a script cannot tell a limit from the one measured value. |
| Why this grade | All 27 stars are sorted, dated and explained to the agreed layout. It catches traps many would miss, such as doubled binary periods, colour effects and a camera shift, and says plainly which periods to trust. | All 27 stars are coded, plotted and explained to the agreed layout. It avoids the common traps: half-periods for binaries, false one-day periods, neighbour light and camera jumps. It also says plainly which periods to trust. | All 27 stars are sorted, explained and plotted to the contract's layout. It avoids the usual traps of half-periods, false one-day periods and a neighbour's light, and the client could choose targets from it directly. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Attachment B layout: file names, sheet names, the 11 column names and their order, 27 rows in star\_id order, header in row 1. All correct.
- n\_obs: recounted unflagged points for all 27 stars. All match.
- Corrections: refitted the colour-extinction and moonlight terms to the eight constant stars. I got 0.0187-0.0188 and -0.0087, against 0.0188 and -0.0086 stated.
- Period search: ran my own weighted Lomb-Scargle with a free mean for each half, 0.03 to 61.2 d, on all candidates and constants. The same strongest peaks came out for every star.
- Periods, epochs and amplitudes of the 17 PER stars: refitted with Fourier series. All agree within the stated errors, and binary epochs fall on the deeper minimum.
- Period errors: compared the two halves of the season for the spotted stars. The half-differences match the listed errors where that term dominates (0313, 0315, 0832, 0869).
- Binaries: measured both minima for 0576, 0819, 1005, 1073 and 2345. The depths differ as stated, so doubling the strongest-peak period is justified.
- LV09-0448 second period: residual peak at 0.05663 d with 0.083 mag amplitude. This confirms the double-mode result.
- False-alarm probability: ran 120 night-shuffle trials each on seven stars. 1005, 1450, 1976 and 2345 were never reached; 1718, 0471 and 2111 gave 0.58, 0.80 and 0.27, in line with the sheet.
- LV09-1450 blend: regressed its flux on LV09-1447 with seeing. A few per cent leaks in and the residual is 7.3 mmag, as stated.
- NON stars: checked the 31 mmag step in 0205, 206 saturated points in 0471, 39 bad-pixel points in 1949, airmass slopes in 0948 and 1754, and the rms of 1718. All hold.
- VAR stars: nightly means give a 0.19 mag fade for 1133 and a 0.44 mag range with about 1.4 cycles for 2248. The three flares of 2111 are on the stated dates with the stated sizes.
- Classes: recomputed absolute magnitudes from the Gaia parallaxes and compared them with colour, period and curve shape. The types are reasonable and the uncertain ones are marked.
- Plots PDF: viewed all nine pages. It is letter size with three blocks per page, every block is labelled, periodograms are present, and PER stars have two-cycle folds that match the sheet.
- Cover message: counts by code (17, 3, 1, 6), star lists and the note on how fap cells are stored all match the workbook.

Inspector 2:

- Attachment B layout: sheet names, the 11 column names and order, header in row 1, 27 rows in star\_id order, blank cells where a column does not apply, letter-size PDF with 3 blocks per page, two-cycle folds for all PER stars. All as asked.
- n\_obs for all 27 stars recounted from flag = 0 rows. Every count matches (e.g. 0205 1199, 0471 1012, 1949 1180).
- Systematics refitted on the eight constant stars: colour term 0.0188 mag/airmass/mag, moonlight term -0.0086, nightly zero point 2.4 mmag rms. All match the method sheet.
- Independent Lomb-Scargle search (0.03 to 61.2 d, free mean per half) of all 27 candidates and 8 constants. Strongest peaks match those reported, including the aliases near 1 d for 1133 and 2248.
- All 17 PER periods refined with Fourier fits. Each agrees with the reported period within its error, and the half-season differences support the quoted errors for the spotted stars.
- Epochs and amplitudes recomputed. They agree within the precision given. For 1005 the depths were checked from binned eclipses instead (0.48 and 0.13 to 0.14 mag).
- Binaries: the minima differ in depth by 0.013 mag (0576), 0.044 (0819) and 0.026 (1073). Eclipse depths, durations and secondary phase for 1005 and 2345 are confirmed.
- 0448 second period recovered at 0.0566341 d, ratio 0.7715, amplitude 0.084 mag. No second mode above about 2 mmag in 0953 or 2320.
- 0598 folded at twice the period gives no real improvement, so RRC rather than a contact binary is supported.
- 1450 blend: leakage from 1447 rises from about 1.6 to 5 per cent with seeing, and the residual after subtraction is about 7.7 mmag. BLD is right.
- NON stars: 0205 step of 31 mmag, 0471 saturation with a 7 mmag step, 0948 and 1754 airmass slopes of 27 and 31 mmag, 1949 39 bad-pixel points about 0.2 mag bright. All confirmed.
- 2111 flares found on 17 Jul, 21 Aug and 8 Oct with the stated sizes. 1133 range 0.19 mag and 2248 range 0.44 mag confirmed.
- Night-shuffle false-alarm test, 120 trials each: 0205 gave 0.53 (reported 0.42), 1718 gave 0.49 (reported 0.51), 1450 had no trial reach the peak. Consistent. The run timed out before the other stars.
- Absolute magnitudes checked from G and parallax for most stars. The classes are reasonable, and uncertain ones carry a colon.
- Message counts and star lists (17 PER, 3 VAR, 1 BLD, 6 NON) match the workbook and the plots. All nine plot pages are readable and agree with the sheet.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **GPT-6.1 Terra (OpenAI): nothing**. The results and plots cover all 27 candidates, with methods, classifications and period limitations explained for the target-selection task.
- **Muse Ember (Meta): nothing**. All 27 stars are present in the required order and format, periods and codes check against the data, and the plots support the classifications. Minor display rounding does not affect the values or target choices.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Code counts: 17 PER, 3 VAR, 1 BLD, 6 NON (27 rows). Found by removing flagged points, frame common mode from the 8 constants, an airmass term and a 14-16 Sep offset, then a period search from 0.03 to about 61 d with a night-block resampled false-alarm probability. The weakest real period (LV09-1976) has periodogram power about 0.59 against a null maximum of about 0.34; no constant or NON star exceeds about 0.10.
   - The work **agrees**
2. Eclipsing and contact binaries, orbital period is twice the strongest sinusoid peak because the two minima differ in depth: LV09-1005 EA 2.87316 d (depths about 0.47 and 0.13); LV09-2345 EA 1.31928 d (0.34 and 0.24); LV09-0819 EW 0.338267 d; LV09-1073 EW 0.284915 d; LV09-0576 EW 0.417851 d (low amplitude, 0.13).
   - The work **agrees**
3. Pulsators: LV09-1447 RRAB 0.561340 d, amplitude 0.74; LV09-0598 RRC 0.308720 d, amplitude 0.39; LV09-0448 HADS (double mode) 0.073412 d with second period 0.056634 d, ratio 0.771; LV09-2320 DSCT 0.089376 d, amplitude 0.037; LV09-0953 DSCT 0.041527 d, amplitude 0.018.
   - The work **agrees**
4. Rotational variables (BY unless noted), longer periods uncertain by about 1 percent because spots evolve: LV09-0313 0.6115 d; LV09-0832 3.415 d; LV09-1976 5.23 d, amplitude 0.013; LV09-1137 7.90 d; LV09-0315 12.8 d; LV09-0869 17.8 d, amplitude 0.15, RS CVn type (parallax puts it above the main sequence). One-day aliases such as 1.41 d for LV09-0832 are clearly weaker. LV09-1533 is a semiregular red giant at about 37 to 38 d, covered for about 3.2 cycles, so PER.
   - The work **agrees**
5. VAR: LV09-2248, red giant, range about 0.45 mag on a timescale of about 85 to 95 d, under two cycles of the 122 d season, so no period may be reported; LV09-1133, red giant, slow fade of about 0.2 mag over the season; LV09-2111, nearby M dwarf with three flares (17 Jul about 0.18, 21 Aug about 0.12, 8 Oct about 0.27 mag), type UV, no period. Peaks near 0.99 or 1.01 d in the two giants are aliases of the slow trend.
   - The work **agrees**
6. BLD: LV09-1450 shows the 0.56134 d period and phase of LV09-1447, which is 11.0 arcsec away and 1.63 mag brighter (7 arcsec aperture). The leaked fraction grows with seeing, from about 1.6 to 4 percent of the neighbour's light.
   - The work **agrees**
7. NON: LV09-0205 is a step of 0.029 mag across the 14-16 Sep camera break; LV09-0471 is 206 near-saturated points (flag 1), scatter falls from 25 to 5 mmag without them; LV09-1949 is 39 hit points (flag 2), scatter falls from 44 to 6 mmag; LV09-0948 and LV09-1754 are very red stars following airmass (about 0.026 and 0.029 mag per airmass, no colour extinction term applied); LV09-1718 is a faint star with scatter tied to moonlit sky.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
