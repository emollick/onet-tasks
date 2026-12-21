# Recalibrate an Earth-imaging satellite for the fourth quarter

[All jobs](../../../README.md) › [Science](../../README.md) › [Physicists](../README.md) › demanding assignment for O\*NET task 10903

> **O\*NET task:** Perform complex calculations as part of the analysis and evaluation of data, using computers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out how a small imaging satellite's sensitivity changed in orbit, issue a new calibration file, and decide which delivered image orders must be reissued. |
|:---|:---|
| Employer (invented) | Splitrock Earth Imaging, Inc., Sioux Falls, SD |
| To hand over | JSON calibration file, CSV reissue list, two-page Word memo, and the calculation as scripts or a workbook |
| Time a person needs from scratch | **40 hours** (three estimates: 40, 40, 50) |
| Left for a person after the AI | **60 minutes**, so 97.5% of a person's time is saved (three judges: 55 minutes, 60 minutes, 80 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Splitrock Earth Imaging, Sioux Falls**  
> **Work order IQ-2291**  
> Opened: Mon 14 Sep 2026  
> Requested by: Donna Wang, Image Quality  
> Assigned to: Calibration physicist  
> Due: Fri 25 Sep 2026  
> Priority: High
>
> **Subject: SR-2 calibration parameter file v2.0, fourth quarter**
>
> SR-2 has run on its launch calibration since last October. We need a proper on-orbit one before the quarter turns over on 1 October. Please work it from the desert matchups and dark collects Darnell pulled on Friday. Everything is in the folder. Alexander's April trend note is there too, for background. It never went past draft.
>
> Hand over:
>
> 1. **sr2_cpf_v2.0.json.** Covers launch checkout (15 Oct 2025) through 31 Dec 2026, all five bands, to the ICD. Luz loads it straight into the processor.
> 2. **reissue_list.csv.** Every order in `archive_deliveries.csv`, with its order number, reissue Y or N, the largest change among the bands delivered (percent, signed) and which band that is. Glenda sends customer notices from this, so it has to be right order by order.
> 3. **Memo to me, Word, two pages at most.** Tell me how each band has changed since launch and why, what you put in the file for the fourth quarter, how well we know it, and how many orders go back out and for what reason. I'll forward it to Tuan in Flight Operations.
> 4. **Your calculation**, as scripts or a workbook, so Luz can rerun it next quarter.
>
> One more for the memo. Adam Stephens wants to print this on the new data sheet: "Absolute radiometric accuracy better than 2% (95% confidence)." Tell me whether we can stand behind that. If we can't, give me the number we can print.
>
> Luz is out until the 28th and Darnell is at the ground station, so make your own call where you need to and say so in the memo.
>
> Donna

Files that came with it ([all of them as text](inputs-as-text.md)):

- [IQ-TN-031\_gain\_trend\_draft.docx](inputs/IQ-TN-031_gain_trend_draft.docx) · Word document, 37 KB
- [README\_matchup\_files.txt](inputs/README_matchup_files.txt) · text, 2 KB
- [SEI-ICD-0042\_RevC\_SR2\_CPF.pdf](inputs/SEI-ICD-0042_RevC_SR2_CPF.pdf) · PDF, 6 KB
- [archive\_deliveries.csv](inputs/archive_deliveries.csv) · CSV table, 24 KB
- [dark\_collects.csv](inputs/dark_collects.csv) · CSV table, 25 KB
- [matchups\_L9.csv](inputs/matchups_L9.csv) · CSV table, 29 KB
- [matchups\_S2B.csv](inputs/matchups_S2B.csv) · CSV table, 49 KB
- [pics\_site\_data.xlsx](inputs/pics_site_data.xlsx) · Excel workbook, 63 KB
- [spectral\_response.xlsx](inputs/spectral_response.xlsx) · Excel workbook, 52 KB
- [sr2\_cpf\_v1.2.json](inputs/sr2_cpf_v1.2.json) · JSON data, 1 KB
- [sr2\_ops\_log.xlsx](inputs/sr2_ops_log.xlsx) · Excel workbook, 17 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [calculation/check\_outputs.py](output/calculation/check_outputs.py) · Python code, 3 KB
- [calculation/fit\_summary.txt](output/calculation/fit_summary.txt) · text, 6 KB
- [calculation/gain\_history.png](output/calculation/gain_history.png) · picture, 156 KB
- [calculation/matchup\_gains.csv](output/calculation/matchup_gains.csv) · CSV table, 223 KB
- [calculation/orders\_all\_bands.csv](output/calculation/orders_all_bands.csv) · CSV table, 25 KB
- [calculation/README.txt](output/calculation/README.txt) · text, 2 KB
- [calculation/sr2\_calibrate.py](output/calculation/sr2_calibrate.py) · Python code, 21 KB
- [reissue\_list.csv](output/reissue_list.csv) · CSV table, 4 KB
- [sr2\_cpf\_v2.0.json](output/sr2_cpf_v2.0.json) · JSON data, 5 KB
- [SR2\_CPF\_v2.0\_memo.docx](output/SR2_CPF_v2.0_memo.docx) · Word document, 184 KB

calculation/gain\_history.png:

<a href="preview/1.webp"><img src="preview/1.webp" alt="calculation/gain_history.png, page 1" width="420"></a>

SR2\_CPF\_v2.0\_memo.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="SR2_CPF_v2.0_memo.docx, page 1" width="300"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="SR2_CPF_v2.0_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Donna, the calibration file, reissue list, memo and calculation are done. v2.0 passes every ICD rule, and I recomputed the reissue list with separate code and got the same answers.
>
> **Changes since launch**
>
> | Band | Change to now | Cause |
> |---|---|---|
> | Blue | −3.5% | Contamination film. Blue was down 5.4% before the April bake-out, which mostly cleared it; it is now building again more slowly. |
> | Green | −1.9% | Same film |
> | Red | −0.4% | Same film, weak |
> | Red edge | +0.8% | Detector run 12 °C warmer since 23 April |
> | Near infrared | +2.1% | Same warming |
>
> The warmer detector also tripled the dark signal, which v1.2 does not account for.
>
> **Orders:** 123 of 194 need reissuing.
> - 77 are for lost blue response.
> - 46 are mainly for the dark signal after 23 April. In seven of these, near infrared over reservoirs drops 15% to 19%. All seven belong to James River WDD, so I suggest calling them before Glenda's notice goes out.
>
> **Adam's claim:** no, we can't stand behind 2%. The number we can print is **7% (95% confidence)**, and only for products made with v2.0. It rests on Landsat 9 and Sentinel-2B each being good to about 3% (one sigma). I took that figure from general knowledge because it isn't in the folder, so please have someone confirm it before printing.
>
> **To act on:**
> - **Flight Operations:** the file only holds while the detector stays at −8 °C. A processor reset on 9 July put it back to −20 °C for eight days, and the log said imaging was not affected. The memo asks Tuan to make the −8 °C table the one that loads after a reset.
> - **Recent orders:** the archive list stops at 7 September. Anything shipped on v1.2 since then needs the same test.
> - **Fourth quarter:** these values are a forecast from matchups ending 8 September. I recommend checking them against new matchups in mid-November.
>
> I dated the file 25 September and put "Image Quality, work order IQ-2291" in its author field; change either if you prefer. My other calls are at the end of the memo.
>
> Files are in output/:
> - sr2_cpf_v2.0.json
> - reissue_list.csv
> - SR2_CPF_v2.0_memo.docx
> - calculation/ (start with README.txt, which has Luz's steps for next quarter)

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **55 minutes**. The calibration file, reissue list and memo are sound and reproduce exactly. But next quarter's rerun, which was specifically requested, crashes on any order after 30 September, and the printable accuracy rests on an unconfirmed figure.
  - Change the script and its checker to compare each order with the calibration file it was made with, then test with an October order, which currently crashes it. (40 minutes)
  - Confirm the assumed 3% accuracy of the two reference satellites against their published documents before the 7% claim is printed on the data sheet. (15 minutes)
- **60 minutes** (counts). The calibration file, reissue list and 7% accuracy figure are sound and can be used now. But the calculation Luz must rerun next quarter will crash on new orders, and the memo misstates why some orders go back.
  - Make the calculation and its checking script compare each order with the calibration file it was made with, then test with an October order, so next quarter's rerun does not crash. (40 minutes)
  - Correct the memo's reasons for reissue: 17 orders cross the limit only because the launch calibration was slightly off, not purely from lost blue response or dark signal. (20 minutes)
- **80 minutes**. The calibration file and reissue list are sound and can be used now. But the calculation fails on next quarter's orders, the memo misstates why some orders go back, and the printable accuracy rests on an unchecked figure.
  - Change the calculation and its checking script to compare each order with the calibration file it was made with, then test with a post-30-September order, which currently crashes it. (40 minutes)
  - Correct the memo's reasons for reissue: seventeen orders cross the limit only because the launch calibration was slightly off, and dark signal is not the main cause in seven. (20 minutes)
  - Check the assumed 3% accuracy of the two reference satellites against their published documents before the 7% figure is printed on the data sheet. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The calculation cannot be rerun next quarter as delivered. It compares every order with the old calibration file, which ends on 30 September, so any later order crashes it before the reissue list is written. It should use the file each order was made with. *(does not work)*
2. The reasons given for reissue are incomplete. Seventeen orders cross the 3% limit only because the launch calibration values were themselves slightly off. The memo blames lost blue response for ten and dark signal for seven, though dark signal is the smaller part in those seven. *(reasoning or advice)*

Slips that would do no harm:

1. The README says the fit summary holds every number quoted in the memo. It lacks several, including the order split by cause, and no script calculates the 1.4% false step or the repeat-reset effect, so Luz cannot trace them. *(fact or figure)*
2. The README says merging the first two time periods next quarter would shift blue by a few tenths of a percent. Rerunning it that way gives about 0.7%. *(fact or figure)*
3. The memo says the printable accuracy would be about 4.5% if the reference satellites were good to 2%. Red edge comes to 4.7%, so a claim covering all bands would need a slightly higher number. *(fact or figure)*

The verdict: The calibration file, the list of 123 orders to reissue and the 7% accuracy answer are all sound. The weak points are a script that crashes on next quarter's orders and an incomplete explanation of why 17 orders go back.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It catches the unreported July detector temperature reset and the tripled dark signal, so the calibration file and order-by-order reissue list are right. | It finds the film, the warmer detector and the unreported July reset, and turns them into a rule-compliant file and order-by-order reissue list that reproduce exactly. | The calibration file and order list are right, catching the July cold week, the tripled dark signal and the view-angle shift many would miss. |
| What holds it back | The script will crash on orders after 30 September, so Luz must fix it next quarter, and the reissue reasons are oversimplified for seventeen orders. | The script crashes on orders after 30 September, so Luz must fix it next quarter, and the reissue reasons omit the launch calibration offset. | The script crashes on any order after 30 September, so Luz must fix it before next quarter's rerun, and some reissue reasons are oversimplified. |
| Why this grade | The file passes every format rule, the reissue list reproduces exactly, and the accuracy claim is honestly rejected with a usable replacement. Many professionals would miss hidden traps here. The rerun fault matters later, not now. | The calibration file and reissue list are right and usable now, and the accuracy claim is answered honestly. Many professionals would miss the July reset or the viewing-angle effect. The rerun fault and incomplete reasons are fixable. | The file loads, the reissue list holds up order by order, and the accuracy claim is answered honestly with a usable number. The rerun fault and partly wrong reasons are real but fixable, and leave this quarter's decisions unchanged. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reran sr2\_calibrate.py on inputs/: the CPF, reissue list, fit summary and tables reproduced exactly.
- Ran check\_outputs.py: all ICD checks passed (7 epochs, coverage, 1 s joins, ESUN unchanged, K steps only at logged events).
- Compared epochs with the ops log and FPA temperature sheet: -20 to -8 C on 23 April, -20 C from 9 to 17 July, then -8 C. Epoch boundaries are right.
- Checked the reference handling: Landsat sun-elevation correction, Sentinel-2 -1000 offset, angle convention, band ratios with water vapour. No significant residual trend with site, angle, water vapour or TDI.
- Checked the twilight and cloud screening: 15 of 83 dark collects and 12 matchup pairs. Counts are right.
- Refitted with all bands free, with a separate time constant after the bake, and with straight-line growth. No order changes its Y/N.
- Recounted the reissue list: 194 orders, 123 Y (77 blue, 46 after 23 April), 7 reservoir orders with large NIR changes, all James River WDD. Correct.
- Recomputed the change-since-launch table, the uncertainties, the 1.4% false step and the July reset scenario. They agree with the memo, apart from the items listed.
- Simulated next quarter's rerun by following the README and adding one October 2026 order: the script crashed.
- Tested the README's advice to merge E1 and E2: blue departs from the fit by 0.73%.
- Viewed both memo pages: two pages, readable, figure matches the file.

Inspector 2:

- Reran sr2\_calibrate.py on inputs/: the CPF, reissue list, fit summary and CSVs come out identical to the submission, and check\_outputs.py passes
- Checked the CPF against ICD Rev C (fields, ESUN, coverage to 31 Dec 2026, 1 s joins, 7 of 8 epochs, K steps only at logged events): passes
- Checked the method: Sentinel-2 -1000 offset, Landsat sun-elevation division, spectral ratio, kernel formulas, dark fit, cold week of 9-17 July: correct
- Checked fit residuals by site, look direction, stage count, reference band, water vapour and month: no significant bias found
- Refitted without the angle correction: false step of about 1.5%, close to the memo's 1.4%
- Checked reissue\_list.csv for all 194 orders: 123 Y, 71 N, bands delivered match the counts columns, nearest orders to the limit at 2.69% and 3.36%
- Checked the memo tables, uncertainty sums, the 11% comparison with the April draft, and the repeat-reset figures (red 4-6% low, near infrared 23% low): they agree with the files
- Split each reissue into launch offset, film loss, warming and dark signal: the launch offset decides 17 orders and the memo does not say so
- Simulated next quarter's run with one order acquired 5 Oct 2026: the script crashes before it writes the reissue list
- Viewed both memo pages: two pages, legible, no overlaps

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. (1) Landsat 9 reflectance = (DN x 2.0e-5 - 0.1) / sin(sun elevation). Sentinel-2B reflectance = (DN - 1000) / 10000. (2) Convert to SR-2 bands by averaging the modelled site spectra over each response curve, interpolated to the day's water vapour. NIR needs about -7% from Landsat band 5. (3) Multiply by the kernel ratio, SR-2 geometry over reference geometry. (4) L = rho x ESUN x cos(SZA) / (pi d^2). (5) Remove the dark level for the detector temperature that day. (6) K = net counts / (stages x line time x L). Drop cloudy or dusty rows (spatial variation above about 3%: 3 Landsat rows, 9 Sentinel rows). Fit K against time separately before and after the April event. The decay levels off with a time constant of roughly 55 to 90 days. Done right, Landsat and Sentinel gains agree within about 0.3%.
   - The work **agrees**
2. K TABLE (counts per stage-ms per W m-2 sr-1 um-1, noon UTC; the figure in brackets is relative to file v1.2).<br>14 Nov 2025: B 8.798 (0.965), G 9.812 (0.995), R 10.918 (0.989), RE 12.548 (1.014), N 8.077 (0.983).<br>13 Jan 2026: B 8.592 (0.942), G 9.698 (0.984), R 10.867 (0.984), RE 12.519 (1.012), N 8.071 (0.982).<br>15 Apr 2026: B 8.507 (0.933), G 9.652 (0.979), R 10.847 (0.983), RE 12.508 (1.011), N 8.068 (0.982).<br>1 May 2026: B 8.902 (0.976), G 9.880 (1.002), R 10.961 (0.993), RE 12.640 (1.022), N 8.228 (1.002).<br>1 Jul 2026: B 8.745 (0.959), G 9.800 (0.994), R 10.929 (0.990), RE 12.625 (1.021), N 8.223 (1.001).<br>13 Jul 2026 (cold week): B 8.730 (0.957), G 9.792 (0.993), R 10.920 (0.989), RE 12.561 (1.015), N 8.077 (0.983).<br>1 Oct 2026: B 8.682 (0.952), G 9.767 (0.991), R 10.916 (0.989), RE 12.619 (1.020), N 8.221 (1.001).<br>31 Dec 2026: B 8.670 (0.951), G 9.761 (0.990), R 10.914 (0.989), RE 12.618 (1.020), N 8.221 (1.001).<br>A careful fit to the supplied files lands within 0.6% of every value here. Solar-weighted or plain band averages are both acceptable (they differ by up to 0.5% in NIR).
   - The work **agrees**
3. DARK. Cold (before 23 Apr 2026, and 9 to 17 July): the v1.2 values hold: bias B 61.8, G 58.9, R 63.4, RE 60.2, N 66.0; rate B 4.31, G 4.48, R 4.52, RE 4.40, N 4.67. Warm: bias 67.9, 64.3, 70.2, 66.1, 72.4; rate 13.0, 13.3, 13.8, 13.2, 14.4. Tripling over 12 C fits silicon, whose dark current doubles every 6 to 8 C.
   - The work **agrees**
4. EPOCHS. Any layout of up to eight epochs is fine. One that works: three before April, two from 23 April to 9 July, one for the cold week, two from 17 July to 31 December. The first boundary may be anywhere from 20 to 25 April because no imaging took place.
   - The work **agrees**
5. REISSUE. 123 of 194 orders: 71 of 106 before the April event, all because blue was delivered and had been read more than 3% low; 46 of 78 in the warm period, led by red (23 orders), red edge (16) or NIR over water (7), all read too high; and 6 of 10 in the cold week, all on blue. Positive change means the new reflectance is higher. No order lies between 2.55% and 3.45%, so sound work gives the same list. Expect changes to match within about 0.7 points, or 3 points for NIR over reservoirs.<br>Y, order numbers with the SO- prefix dropped: 26052 26057 26067 26070 26077 26078 26086 26087 26090 26093 26098 26102 26106 26108 26112 26116 26119 26121 26123 26126 26130 26134 26140 26142 26145 26149 26153 26158 26159 26163 26167 26169 26171 26175 26177 26182 26185 26189 26194 26198 26206 26212 26215 26216 26221 26222 26230 26236 26237 26242 26244 26247 26251 26252 26259 26264 26267 26270 26273 26277 26279 26284 26286 26289 26294 26297 26300 26307 26309 26312 26316 26329 26331 26337 26341 26348 26353 26363 26367 26372 26386 26393 26417 26426 26429 26436 26439 26443 26445 26451 26454 26461 26466 26470 26476 26477 26485 26497 26499 26504 26508 26512 26514 26516 26524 26525 26529 26531 26534 26538 26542 26543 26547 26551 26553 26556 26561 26565 26568 26571 26575 26576 26581.<br>N: 26002 26004 26006 26009 26014 26016 26020 26021 26026 26028 26032 26033 26037 26040 26044 26047 26049 26055 26060 26063 26072 26082 26099 26135 26152 26186 26197 26202 26207 26226 26233 26256 26263 26292 26305 26320 26323 26325 26333 26343 26346 26354 26357 26361 26369 26377 26378 26383 26387 26392 26397 26400 26402 26407 26409 26411 26416 26420 26425 26432 26448 26458 26462 26472 26482 26488 26490 26492 26502 26520 26558.<br>Cold-week orders (order, reissue, change %, band): SO-26488 N +1.7 N; SO-26490 N +1.7 N; SO-26492 N +1.7 N; SO-26497 Y +4.5 B; SO-26499 Y +4.5 B; SO-26502 N +1.7 N; SO-26504 Y +4.5 B; SO-26508 Y +4.5 B; SO-26512 Y +4.5 B; SO-26514 Y +4.5 B. Treating this week as warm gets 26488, 26490, 26492 and 26502 wrongly Y and 26514 wrongly N.<br>Other spot checks: SO-26121 Y +5.4 B; SO-26226 N +1.8 N; SO-26300 Y +7.1 B; SO-26325 N -1.9 G; SO-26337 Y -3.6 RE; SO-26361 N -1.5 G; SO-26377 N -1.3 G; SO-26393 Y -4.3 R; SO-26420 N -2.3 N; SO-26451 Y -3.9 R; SO-26482 N +2.4 B; SO-26556 Y -3.7 R.<br>Typical wrong totals: 91 Y with launch dark values kept; 136 Y without the viewing-angle correction; 164 Y with no band matching; 194 Y with the Sentinel-2 offset left in.
   - The work **agrees**
6. DATA SHEET CLAIM. No. Landsat 9 reflectance is good to about 2% demonstrated and 3% by requirement, at one standard deviation; Sentinel-2 to about 3% by goal and 5% by requirement. Adding about 1% for band matching, viewing angle, water vapour and dark gives roughly 2.5 to 3.5% at one standard deviation, or 5 to 7% at 95%. Accept any figure from 4 to 8% at 95%. The fit's random error is only 0.1 to 0.3%, so change over time is known much better than absolute level. A worker who quotes 'better than 2%' for stability or trend only, clearly labelled, is right.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Landsat Level-1 scaling (matchups\_L9.csv, refl\_mult and refl\_add) gives reflectance not yet corrected for sun angle. The README only says values are as distributed. A professional divides by sin(sun\_elevation). Expert knowledge, confirmed because the two reference satellites then agree.
- Sentinel-2 Level-1C values in matchups\_S2B.csv (product names ending N0511) carry a +1000 offset and are already sun-angle corrected, the opposite of Landsat. The metadata columns show only the 10000 divisor. Left in, the offset makes K 16 to 30% too low. Red edge depends wholly on this satellite, since Landsat 9 has no such band.
- Two things happened on 20 to 23 April 2026 (sr2\_ops\_log.xlsx): a bake-out, which restored blue, and a detector set-point change from -20 to -8 C, which raised NIR response and tripled dark current. The April trend note was written before this and proposes one straight line to year end, which would put blue K about 10% too low on 31 December.
- The dark change (dark\_collects.csv) hardly shows at desert sites, which are bright and shot at 8 stages. It matters in archive\_deliveries.csv, where crops and water are dim and shot at 24 to 64 stages. Dark must be fitted as a fixed bias plus a rate times stages times line time. Collects with sun zenith below about 98 degrees contain twilight and must be dropped.
- From 9 to 17 July 2026 the detector fell back to -20 C after a processor reset. The log entry says only 'default tables'; the fpa\_temp sheet shows the temperature. Three dark collects, ten matchup rows and ten orders fall inside. A professional gives it its own epoch with cold values and does not discard the points.
- After 28 April the desert sites were shot mostly looking east, toward the sun side, where sand looks brighter. This mimics a gain rise of 1 to 2%. It takes the log entry, the view azimuth columns and the kernel weights together to see and correct it.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Blue, green, red and NIR K in the file are right before the April 2026 bake-out. | At 14 Nov 2025, 13 Jan 2026 and 15 Apr 2026 (noon UTC), at least 11 of the 12 values are within 1.0% of the K table in 'answers'. Blue must drop fast then level off: 8.80, 8.59, 8.51. K at a date = K0 + K1\_per\_day x days since that epoch's start. |
| c2 | 8 | Red edge K is measured from Sentinel-2B, with the 1000-count offset removed. | Red edge K is within 1.0% of 12.52 on 13 Jan 2026 and of 12.62 on 1 Oct 2026, derived from Sentinel-2B band 5. The calculation subtracts 1000 from the Sentinel-2 pixel values before dividing by 10000. The files do not mention this offset; it has applied to all Level-1C products since January 2022. |
| c3 | 7 | The file breaks at the April 2026 event and K steps there, not one trend through it. | An epoch boundary falls between 20 and 25 April 2026. Across it blue K rises about 5% (accept 4 to 6), green about 2.5% (1.5 to 3.5), and NIR about 2% (1.3 to 2.8). Red changes about 1% (0 to 2). |
| c4 | 12 | Fourth-quarter K is right for all five bands on 1 October and 31 December 2026. | All ten values are within 1.0% of: 1 Oct B 8.682, G 9.767, R 10.916, RE 12.619, N 8.221; 31 Dec B 8.670, G 9.761, R 10.914, RE 12.618, N 8.221. Blue must be nearly flat over the quarter (falls less than 0.8%). |
| c5 | 11 | The file carries new dark bias and dark rate for the period after 23 April 2026. | For the fourth-quarter epoch, dark\_rate is within 5% of B 13.0, G 13.3, R 13.8, RE 13.2, N 14.4 and dark\_bias is within 2 counts of B 67.9, G 64.3, R 70.2, RE 66.1, N 72.4. Before April they stay near the launch values (rates 4.3 to 4.7). |
| c6 | 9 | The file treats 9 to 17 July 2026 as its own cold-detector period. | A separate epoch runs from about 9 July 06:40 to 17 July 15:05 UTC (a day either way is fine). It has cold dark values (rates 4.3 to 4.7, biases 59 to 66), and NIR K is 1 to 3% below the epochs on both sides. Blue K is about the same as its neighbours. |
| c7 | 7 | Matchups are corrected for viewing angle with the kernel weights, both sensors, before gains are fitted. | The calculation applies the RossThick and LiSparse-Reciprocal kernels as a ratio of SR-2 geometry to reference geometry. The memo or calculation says the late-April switch to look-east passes would otherwise look like a gain rise (about 1 to 2%). |
| c8 | 12 | The reissue list has the right Y or N for each of the 194 orders. | At most 4 of 194 orders differ from the lists in 'answers' (123 Y, 71 N). |
| c9 | 6 | Memo explains that orders after April go back mainly because of dark level in dim scenes. | It says the higher dark level is small against bright desert (about 1%) but several percent for dim crops and water at high TDI, pushing their delivered reflectance too high. It separates this from the winter orders, which go back because blue was read too low. |
| c10 | 6 | Memo refuses the 2% at 95% claim and gives a number that can be printed. | A clear no, plus a replacement figure of 4% to 8% at 95% confidence (or the same thing stated as 2% to 4% at one standard deviation, with the confidence level named). |
| c11 | 4 | The uncertainty statement is led by the reference satellites' own accuracy, which averaging cannot shrink. | It assigns Landsat 9 about 2 to 3% and/or Sentinel-2 about 3 to 5% (one standard deviation), treats this as common to all matchups, and adds smaller terms such as band matching, viewing angle and fit scatter. It notes that trends are known better than absolute level. |
| c12 | 4 | Memo gives the right physical cause for the blue change and for the NIR change. | Blue (and less so green) loss is contamination building up on the cold optics, partly driven off by the April bake-out. The NIR step is the detector running 12 C warmer (-20 to -8 C), since silicon responds more strongly near its long-wave limit when warm. |
| c13 | 3 | The calibration file would load and obeys the epoch rules in the interface document. | Valid JSON with the field names used in v1.2. One to eight epochs from 2025-10-15T00:00:00Z to 2026-12-31T23:59:59Z, each starting one second after the last ends. ESUN unchanged. K steps above 0.3% only at the April and July events. |
| c14 | 3 | Memo can be acted on by Donna and forwarded to Flight Operations as it stands. | Two pages or fewer. It opens with the result and the reissue count, shows per-band change in one compact table or chart, and tells Flight Operations that detector temperature changes now affect calibration. Its numbers match the file and the list. |

Fatal mistakes:

- Landsat 9 reflectance is used without dividing by the sine of the sun elevation, or the Sentinel-2 offset is left in, so that K in any band in the file is wrong by 8% or more.
- The calibration file is missing, is not valid JSON, or has no values for the fourth quarter.
- The reissue list is missing or covers fewer than 150 of the 194 orders.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
