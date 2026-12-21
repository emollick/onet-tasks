# Process a spectral gamma log from raw counts

[All jobs](../../../README.md) › [Science](../../README.md) › [Physicists](../README.md) › everyday assignment for O\*NET task 10903

> **O\*NET task:** Perform complex calculations as part of the analysis and evaluation of data, using computers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn raw gamma-ray window counts from an Oklahoma well into a calibrated potassium, uranium and thorium log with zone averages, uncertainties and a core check. |
|:---|:---|
| Employer (invented) | Deep Fork Wireline Services, Oklahoma City, OK |
| To hand over | Processed LAS file, PDF log print and Excel workbook, with a short cover email |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Brittany Garza, Keokuk Falls Energy  
> **To:** Ngozi Phillips, Staff Physicist, Deep Fork Wireline Services (ngozi.phillips@deepforkwireline.com)  
> **Cc:** dylan.brooks@deepforkwireline.com  
> **Date:** Thursday, December 10, 2026, 11:52 AM  
> **Subject:** Harjo Trust 1-22 spectral gamma, need processed log before Monday
>
> Ngozi,
>
> Between meetings so this is quick. Dylan's crew ran your spectral tool on the Harjo Trust 1-22 Saturday and all I have is raw window counts. I need the processed K, U, Th log. Partners meet Monday at 9 and we pick the landing zone in the Woodford off this.
>
> Please send back:
>
> - LAS with the processed curves over the whole logged interval
> - PDF log print, with my tops and the core points on it
> - Excel workbook with the zone averages: K, U, Th, total and uranium-free gamma, Th/U and Th/K. Put a ± on the K, U and Th. Kenneth Silva on the partner side always asks. Calibration and QC can go in the same file.
>
> The spectral pass looks a couple of feet off the Redbud triple combo. Everything we have is on triple combo depth, so put yours there too.
>
> Core ICP came in Tuesday. Same file as the tops. The lab gives potassium as K2O. Core depths are already on log depth, don't shift them again.
>
> When you send it, tell me in a few lines in the email which Woodford zone has the most uranium and by how much, and whether your log agrees with the core. If uranium is off from core I want to know before I stand up in front of people, not after.
>
> Dylan says the job ticket, the shop calibration on that tool and your processing procedure are in the folder with the raw files. He also said the calibration counts were taken in November but nobody has worked them up yet, so that's on your end.
>
> Back-to-back until 5. Thanks, owe you one.
>
> Brittany

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DFW-26-1188\_job\_ticket.pdf](inputs/DFW-26-1188_job_ticket.pdf) · PDF, 45 KB
- [HarjoTrust\_1-22\_SGS\_main\_raw.las](inputs/HarjoTrust_1-22_SGS_main_raw.las) · LAS file, 105 KB
- [HarjoTrust\_1-22\_SGS\_repeat\_raw.las](inputs/HarjoTrust_1-22_SGS_repeat_raw.las) · LAS file, 30 KB
- [HarjoTrust\_1-22\_tops\_and\_core\_ICP.xlsx](inputs/HarjoTrust_1-22_tops_and_core_ICP.xlsx) · Excel workbook, 7 KB
- [HarjoTrust\_1-22\_triple\_combo.las](inputs/HarjoTrust_1-22_triple_combo.las) · LAS file, 85 KB
- [SGS-0417\_shop\_calibration\_2026-11-18.xlsx](inputs/SGS-0417_shop_calibration_2026-11-18.xlsx) · Excel workbook, 9 KB
- [WP-NUC-07\_Rev\_D\_spectral\_gamma\_processing.pdf](inputs/WP-NUC-07_Rev_D_spectral_gamma_processing.pdf) · PDF, 47 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HarjoTrust\_1-22\_SGS\_log\_print.pdf](output/HarjoTrust_1-22_SGS_log_print.pdf) · PDF, 180 KB
- [HarjoTrust\_1-22\_SGS\_processed.las](output/HarjoTrust_1-22_SGS_processed.las) · LAS file, 132 KB
- [HarjoTrust\_1-22\_SGS\_zone\_averages\_cal\_QC.xlsx](output/HarjoTrust_1-22_SGS_zone_averages_cal_QC.xlsx) · Excel workbook, 117 KB

HarjoTrust\_1-22\_SGS\_log\_print.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="HarjoTrust_1-22_SGS_log_print.pdf, page 1" width="300"></a>

Covering note. The graders had it too.

> Brittany,
>
> The processed log for the Harjo Trust 1-22 is attached: LAS, log print and workbook. The Woodford Middle, your proposed landing zone, has the most uranium, and the log agrees with core on uranium.
>
> **Uranium by zone** (± is about 95 % confidence)
>
> | Woodford zone | U (ppm) |
> |---|---|
> | Upper | 28.3 ± 1.5 |
> | **Middle** | **46.0 ± 2.4** |
> | Lower | 24.3 ± 1.3 |
>
> The Middle is 17.7 ppm above the Upper (1.6 times) and 21.8 ppm above the Lower (1.9 times). Those gaps are far larger than the error.
>
> **Log against core, 20 samples at the same depths**
>
> | Element | Log / core | ± |
> |---|---|---|
> | U | 1.00 | 0.06 |
> | K (lab K2O converted to K) | 1.03 | 0.06 |
> | Th | 0.95 | 0.09 |
>
> Uranium also matches within about 1 % in each Woodford zone.
>
> **Two things that could come up Monday**
> - **Core average and zone average differ in the Middle.** The eight core samples there average 49.9 ppm U, and the log reads 50.0 at those same depths. The full-zone average is 46.0 because it includes leaner beds between the samples. This is not a mismatch.
> - **Thorium is looser than uranium.** Against core, the log reads 14 % low in the Middle and 12 % high in the Upper, both just outside the error. This doesn't change the uranium ranking, but I wouldn't lean on small Th/U differences.
>
> **Depth and quality**
> - I moved the spectral pass 2.5 ft deeper to match the Redbud gamma. Your tops and core depths are unchanged.
> - The November calibration is now worked up. It passes its checks, and so do the field verifier and the repeat pass.
> - Potassium in the Middle averages 0.20 % higher on the main pass than on the repeat, slightly more than its ± of 0.17. That is in the workbook in case Kenneth asks.
> - The tool dragged briefly near 4,750 ft in the Caney, well above the Woodford. It is marked on the print.
> - The first and last 2.5 ft of the pass are blank because of the filter.
>
> The log print is one continuous page, 8.5 in. wide by about 40 in. long, so view it on screen or print it on a plotter. The "Processed by / date" line in the header is still blank and needs filling in before it goes to partners.
>
> Files are in output/:
> - HarjoTrust_1-22_SGS_processed.las
> - HarjoTrust_1-22_SGS_log_print.pdf
> - HarjoTrust_1-22_SGS_zone_averages_cal_QC.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | 11 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **8 minutes**. The log, print and workbook are sound; recalculating from the raw counts gave the same numbers. But the few lines she asked for, naming the richest zone and confirming the core match, were not written.
  - Write the short cover email she asked for: Woodford Middle has the most uranium, by how much over the other two zones, and that uranium matches the core. (6 minutes)
  - Fill in the empty 'Processed by / date' box at the top of the printed log. (2 minutes)
- **11 minutes** (counts). The log, data file and workbook are sound, on the right depth, and back their uranium figures against core. Only the few lines the client asked for in the email, and a name and date on the print, are missing.
  - Write the short covering email: Woodford Middle has the most uranium, 46.0 ppm, about 18 above Upper and 22 above Lower, and uranium agrees with the core. (8 minutes)
  - Fill in the blank 'Processed by / date' box at the top of the printed log. (3 minutes)
- **11 minutes**. The processed log, print and workbook are complete and sound, and testing found no wrong numbers. But the client expressly asked for a few lines answering her main questions before Monday's meeting, and those are missing.
  - Write the short cover email: Woodford Middle has most uranium (46.0 ppm, about 18 above Upper, 22 above Lower), and the log's uranium agrees with core. (8 minutes)
  - Fill in the blank "Processed by / date" box at the top of the printed log with the name and date. (3 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The short email the client asked for is missing. It should say Woodford Middle has the most uranium, 46.0 ppm, about 18 ppm above Upper and 22 above Lower, and that uranium agrees with core. She must dig this out of the workbook. *(missing)*

Slips that would do no harm:

1. The 'Processed by / date' box in the log print header is blank. It should name who processed the log and when. *(missing)*

The verdict: The processed log, print and workbook are sound: recalculating from the raw counts reproduces the curves and zone averages, and uranium matches core. The requested email summary of the uranium result is missing, and the print's processed-by box is blank.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **3** | 3 |
| Accuracy | better | better | better |
| Coverage | worse | worse | worse |
| Judgment | better | about the same | about the same |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | better | better |
| What it does best | The processing is sound: calibration, depth shift, uncertainties and core comparison are all worked properly and can be traced in the workbook. | The processing is right: an independent rework from raw counts reproduced the zone averages I checked, and errors, depth shift and core comparison are handled carefully. | The processing is sound and checked: calibration, depth shift, hole correction, realistic uncertainties and core comparison all hold up and are traceable in the workbook. |
| What holds it back | The short email she asked for, naming the richest Woodford zone and confirming core agreement, is missing, so she must find it herself. | The short email she asked for, naming the richest Woodford zone, the margin and core agreement, was not supplied. | The few-line email she asked for, naming the richest Woodford zone and saying whether uranium matches core, was not written. |
| Why this grade | All three files are correct and ready for Monday's meeting. The requested summary email is missing, a real gap, but the workbook's first sheet highlights the answer and the core sheet plainly says uranium agrees. | The log, print and workbook are accurate and ready for Monday's meeting. But a busy client asked for the key answer in a few lines of email and must instead find it in the workbook herself. | All three files are correct, complete and ready for Monday's meeting. But the short summary she explicitly requested is missing, so a busy client must find the uranium answer and core agreement herself in the workbook. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All three files are complete and follow the company procedure. My recalculation from the raw counts matched the log and the Woodford averages. Uranium ranking and core agreement are clearly stated. The blank "processed by" line affects no decision.
- **Nothing** (counts). I reprocessed the raw counts independently and got the same results. All three files are complete, on the right depths, and answer the uranium and core questions plainly. The blank "processed by" line doesn't affect Monday's decision.
- **Nothing**. I reprocessed the raw counts and got the same curves and Woodford averages. Depths, core comparison and error ranges are sound, and the email answers her questions. The blank "Processed by" line changes nothing for Monday's decision.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The log, print and workbook are sound: recalculating from the raw counts gives the same curves, zone averages and checks. The email correctly names the Woodford Middle as richest in uranium, confirms agreement with core, and openly flags the weaker thorium match.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | better | better | better |
| What it does best | The processed log is correct: an independent rework from the raw counts matches its potassium, uranium and thorium curves to rounding. | It turns raw counts into a calibrated, depth-matched log whose uranium agrees with core, backed by a full, traceable error budget. | The calibration, depth shift and processing are right, and the email gives the uranium ranking, the margins and the core agreement straight away. |
| What holds it back | The email runs well past the few lines she asked for, and the "Processed by / date" line on the print is left blank. | The email runs longer than the few lines asked for, and the log header's "Processed by / date" line is left blank. | The email runs longer than the few lines requested, and the "Processed by / date" line on the print is left blank. |
| Why this grade | All three files are complete and the numbers check out from raw data. The email answers the uranium and core questions directly, with honest error margins, and flags weak spots before the partner meeting. | All three files are complete and follow the company procedure. The email answers the uranium and core questions directly and warns about likely partner questions. No mistake that matters was found, and most professionals would deliver less error analysis. | I reran the calculation from the raw counts and got the same curves and depth shift. All three files are complete and usable, errors are properly worked out, and the client is warned about likely partner questions before Monday. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Calibration: refit the tank and CB-1 to CB-4 by weighted least squares with 14 µs dead time. B and all S values match the workbook. CB-5 came back K -1.0 %, U -0.2 %, Th -0.9 %, as stated.
- LAS: reprocessed the main pass from raw counts (dead time, +2.5 ft shift, filter, five-window solve, filtered caliper and 9.2 lb/gal hole factor). All 10 curves at all 1,197 depths match to rounding, and the nulls match.
- Depth shift: correlation with the Redbud GR peaks at +2.5 ft on both main (0.9994) and repeat (0.9984). The sign is right.
- Zone averages: K, U, Th, sample counts, SGR, CGR, Th/U, Th/K and mean hole factor all reproduce for the seven zones.
- Uncertainties: an independent counting, calibration Monte Carlo and 2 % hole-factor budget gave k=2 values close to those quoted, for example U Middle 2.38 against 2.37. The contrast ± values (1.1 and 1.3 ppm) also reproduce.
- Core comparison: K2O is converted with 0.8302 and depths are not shifted. Log/core ratios of K 1.03, U 1.00 and Th 0.95 reproduce, as do the Upper, Middle and Lower splits and their ± values.
- Repeat pass: RMS of 1.02, 1.02 and 1.07 over 321 samples reproduces. The 0.20 % K difference in the Middle and its trace to window 3 are confirmed.
- Field verifier: all windows are within 5 % of shop. The largest departure is 3.7 % (window 5, after survey), as stated.
- Log print: header values match the job ticket. The scale measures 5 in. per 100 ft. Tops, core points, error bands and the tool-drag flag are in the right places and legible.
- Workbook: no formula errors, and the Log data sheet matches the LAS cell for cell.
- Message: the uranium ranking, differences, ratios, core statements and caveats all agree with the files. Every requested item is present, and the blank 'Processed by / date' line is disclosed.

Inspector 2:

- Redid the shop calibration from raw counts (dead time, weighted fit on tank and CB-1 to CB-4). B and S match the workbook. CB-5 comes back K -1.0 %, U -0.2 %, Th -0.9 %, and sensitivity changes are -0.2, +1.8 and +1.0 %. All pass.
- Re-derived the depth shift by correlation with the Redbud GR. The peak is +2.5 ft on main, on repeat, and in every 50 ft window including the tool drag.
- Reprocessed the whole main pass (filter, five-window solve, hole factor, SGR/CGR, errors). All 1,197 LAS rows agree to rounding, nulls fall in the right places, and negative thorium is not clipped.
- Compared the workbook log data with the LAS. They are identical.
- Recalculated zone averages, sample counts, SGR, CGR, Th/U and Th/K for all 7 zones. All match, and the zone limits follow top &lt;= depth &lt; base.
- Ran an independent Monte Carlo of the k=2 uncertainties (counting, calibration, 2 % hole factor). It agrees with the quoted ± values to within a few percent, e.g. Woodford Middle U 2.38 against 2.37.
- Checked the uranium contrast. Middle minus Upper is 17.7 ppm (1.63x) and Middle minus Lower is 21.8 ppm (1.90x), as stated in the message.
- Redid the core comparison with K2O converted at 0.830 and core depths unshifted. Ratios are K 1.03, U 1.00, Th 0.95, and the per-zone ratios and ± values agree with the workbook.
- Checked the repeat pass. RMS is 1.02, 1.02 and 1.07. The 0.20 wt % K difference in the Middle is confirmed and does trace to window 3.
- Checked field verifier values against the job ticket. The largest departure is 3.7 %, within 5 %.
- Measured and viewed the log print. Scale is 5 in. per 100 ft, tops and 20 core points are posted correctly, one-sigma bands are drawn (U band is thin but present), and header data match the job ticket.
- Checked the delivery set against the brief and WP-NUC-07 section 6. LAS curves and parameters, print and workbook contents are all present. The blank 'Processed by' line is disclosed in the message.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Calibration: live-time-corrected weighted fit of tank and CB-1 to CB-4 gives main sensitivities C3 8.37 cps per % K, C4 0.951 cps per ppm U, C5 0.341 cps per ppm Th, and backgrounds of about 27.5, 15.8, 5.00, 2.44 and 1.20 cps. All are within 5 % of CAL-0417-26-03.
   - The work **agrees**
2. Block CB-5 solved as an unknown: K 3.09 %, U 18.4 ppm, Th 21.5 ppm, which is 1.0 % low, 0.2 % low and 0.9 % low against certificate. Passes the 3 % and 5 % limits.
   - The work **agrees**
3. Depth shift: spectral pass must move down 2.5 ft (add 2.5 ft) to match the triple combo gamma ray, correlation 0.999. Same shift for the repeat. Valid processed output runs 4,645.0 to 5,238.0 ft.
   - The work **agrees**
4. Zone averages K % / U ppm / Th ppm, with approximate k=2 uncertainty: Caney 2.07±0.11 / 7.4±0.5 / 9.4±0.7; Mayes 0.97±0.06 / 2.7±0.2 / 3.5±0.4; Woodford Upper 1.88±0.14 / 28.3±1.5 / 6.7±0.9; Middle 2.65±0.17 / 46.0±2.4 / 8.7±0.9; Lower 3.38±0.20 / 24.3±1.3 / 10.6±1.0; Hunton 0.34±0.04 / 1.3±0.2 / 1.1±0.3; Sylvan 3.38±0.19 / 2.6±0.4 / 10.7±1.0. The ± come from propagating grade, calibration-count, log-count and 2 % hole-factor errors.
   - The work **agrees**
5. SGR / CGR (gAPI), Th/U and Th/K: Caney 130/71, 1.27, 4.5; Mayes 51/29, 1.29, 3.6; Woodford Upper 283/57, 0.24, 3.5; Middle 445/77, 0.19, 3.3; Lower 291/97, 0.44, 3.1; Hunton 20/10, 0.83, 3.2; Sylvan 118/97, 4.1, 3.2.
   - The work **agrees**
6. Woodford Middle has the most uranium: 46.0 ppm, about 18 ppm (1.6 times) above the Upper and 22 ppm (1.9 times) above the Lower, far outside the uncertainties.
   - The work **agrees**
7. Core check after converting K2O to K (x 0.830), mean log / mean core over all 20 samples: K 1.03, U 1.00, Th 0.95. The 18 Woodford samples give the same. Uranium agrees with core; Th is about 5 % low, within its uncertainty.
   - The work **agrees**
8. QC: verifier windows are all within 4 % of shop before and after. Repeat 4,930 to 5,090 ft gives RMS normalized differences of about 1.02 (K), 1.02 (U) and 1.07 (Th). Passes the 1.3 limit.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
