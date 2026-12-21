# Test three claimed gases in an exoplanet atmosphere

[All jobs](../../../README.md) › [Science](../../README.md) › [Astronomers](../README.md) › demanding assignment for O\*NET task 7525

> **O\*NET task:** Analyze research data to determine its significance, using computers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Re-analyse four space-telescope visits to a planet, say how significant three claimed gases are, and advise on wording and further observing time. |
|:---|:---|
| Employer (invented) | Harrowgate Applied Sciences, Space Science Group, Philadelphia, PA |
| To hand over | Word memo of up to four pages with figures, and an Excel workbook |
| Time a person needs from scratch | **30 hours** (three estimates: 30, 30, 32) |
| Left for a person after the AI | **25 minutes**, so 98.6% of a person's time is saved (three judges: nothing, 25 minutes, 40 minutes) |
| Mistakes that matter | **3**, and 5 harmless slips |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Harrowgate Applied Sciences, Space Science Group, Philadelphia**  
> **GVX-318 b catch-up, Tuesday 14 April 2026. Notes by Jessica Park**
>
> There: Nicholas Hall, Vikram Tidwell, Delia Jensen, Teresa Patterson, Cynthia Day, me.
>
> Thank you all for a cheerful hour. All four visits are in and reduced, and Vikram turned round a first look in two days, which was heroic.
>
> - Vikram has carbon dioxide, methane and water all well above 5 sigma, and sees all three in both reductions.
> - Nicholas has an abstract due and would love to open with: "We detect CO2, CH4 and H2O in the atmosphere of GVX-318 b." Charlotte Salazar in communications is already asking about a news item.
> - Teresa has to decide on a follow-up request for more transits with the same setup. She likes a nine-in-ten chance of reaching 5 sigma before she signs. Cynthia can find 50 charged hours at most.
>
> **Action item (yours, with our thanks!)**
>
> Before anything goes out under our name, please go back to the visit data and work out how significant each of the three gases is. Nicholas and Teresa will both act on what you write, so please tell us:
>
> 1. For each gas, what we can claim, at what significance, and why. Where we can't claim one, give us the limit we can quote.
> 2. What the result does and doesn't tell us about the kind of atmosphere this planet has.
> 3. The sentence or two Nicholas should put in the abstract in place of his.
> 4. How many more transits to ask for, and the honest chance that they get carbon dioxide to 5 sigma.
>
> **What to hand over, by Monday 20 April**
>
> - A memo to Nicholas and Teresa in Word (.docx), four pages at most, figures included. Teresa isn't a spectroscopist, so please put the answer up front. Include at least one figure good enough for Nicholas to show at the conference.
> - An Excel workbook (.xlsx) with the numbers behind it, laid out so Vikram can retrace each step from the files to the result.
>
> Everything is in the shared folder. Delia's data notes say what each file is, and the program extract has our objectives and reporting rules. I'm away at a review until Monday, so please use your own judgment on anything the notes leave open and tell us what you assumed.
>
> Thank you so much. I know this is a big one, and I'm very glad it's with you.
>
> Jessica

Files that came with it ([all of them as text](inputs-as-text.md)):

- [absorption\_templates.csv](inputs/absorption_templates.csv) · CSV table, 7 KB
- [data\_notes.txt](inputs/data_notes.txt) · text, 2 KB
- [gvx318\_gband\_monitoring.csv](inputs/gvx318_gband_monitoring.csv) · CSV table, 3 KB
- [gvx318b\_visit\_spectra.csv](inputs/gvx318b_visit_spectra.csv) · CSV table, 18 KB
- [program\_97114\_extract.pdf](inputs/program_97114_extract.pdf) · PDF, 6 KB
- [quicklook\_band\_fits.xlsx](inputs/quicklook_band_fits.xlsx) · Excel workbook, 13 KB
- [residuals\_visit1\_redA.csv](inputs/residuals_visit1_redA.csv) · CSV table, 106 KB
- [residuals\_visit2\_redA.csv](inputs/residuals_visit2_redA.csv) · CSV table, 106 KB
- [residuals\_visit3\_redA.csv](inputs/residuals_visit3_redA.csv) · CSV table, 107 KB
- [residuals\_visit4\_redA.csv](inputs/residuals_visit4_redA.csv) · CSV table, 106 KB
- [spot\_photosphere\_ratio.csv](inputs/spot_photosphere_ratio.csv) · CSV table, 1 KB
- [visit\_log.csv](inputs/visit_log.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [GVX-318b\_band\_significance.xlsx](output/GVX-318b_band_significance.xlsx) · Excel workbook, 865 KB
- [GVX-318b\_conference\_figure.png](output/GVX-318b_conference_figure.png) · picture, 399 KB
- [GVX-318b\_memo.docx](output/GVX-318b_memo.docx) · Word document, 586 KB

GVX-318b\_conference\_figure.png:

<a href="preview/1.webp"><img src="preview/1.webp" alt="GVX-318b_conference_figure.png, page 1" width="420"></a>

GVX-318b\_memo.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="GVX-318b_memo.docx, page 1" width="300"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="GVX-318b_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Jessica, the memo (three pages) and the workbook are ready, and I've added a slide-size copy of the main figure for Nicholas. None of the three gases reaches 5σ, so Nicholas's "We detect…" sentence can't go out, and Charlotte should hold the news item.
>
> | Gas | What we can claim | Band height | Significance | 95% upper limit | Vikram's first look |
> |---|---|---|---|---|---|
> | CO₂ | Evidence | 56 ± 16 ppm | 3.5σ | – | 6.5σ |
> | CH₄ | Upper limit only | 26 ± 23 ppm | 1.1σ | 65 ppm | 8σ |
> | H₂O | Upper limit only | 22 ± 18 ppm | 1.2σ | 51 ppm | 8σ |
>
> **Why the numbers fell:** Vikram's fit reproduces to 0.1 ppm. Three effects were missing from it:
> - **Detector levels:** the two detectors don't share a common level, and that looked like methane.
> - **Starspots:** unocculted spots on the star looked like water.
> - **Shared noise:** neighbouring channels share noise, so the real CO₂ error is 16 ppm, not about 9.
>
> **Atmosphere:** a clear, hydrogen-rich atmosphere at 100 times solar metallicity is ruled out. A cloudy hydrogen-rich one and a heavy H₂O and CO₂ one both still fit.
>
> **Abstract:** replacement wording for Nicholas is in section 3 of the memo.
>
> **Follow-up for Teresa:** six transits (49.2 hours) is the most that fits in 50 hours. They give about a two-in-three chance (67%) of CO₂ at 5σ. Nine in ten would take 14 transits, or about 115 hours. I recommend asking for six only if she accepts those odds; if nine in ten is firm, she shouldn't sign.
>
> **What I assumed:**
> - The standard reduction is the main result. Delia's is a check and gives 3.4σ for CO₂. Its residuals weren't kept, so I gave it the same noise pattern.
> - The spots are at 2600 K, the planet crosses none of them, and the star is spot-free at its brightest. If some spots never rotate out of view, the water limit tightens and the methane limit rises to about 71 ppm.
> - The program doesn't say what level an upper limit should use, so I used one-sided 95%.
> - The 5σ target counts old and new visits together.
>
> **Before you circulate it:**
> - The memo is dated 20 April and has no "From" line, so please add the name you want.
> - Vikram can switch each correction on or off in the workbook's Settings sheet. The noise settings were fitted outside the workbook, but the measured correlations are shown beside them.
>
> Files are in output/:
> - GVX-318b_memo.docx
> - GVX-318b_band_significance.xlsx
> - GVX-318b_conference_figure.png

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 3 | 5 |
| Without it | 75 minutes | 3 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **75 minutes**. The main answers are sound, clear and cautious, and the abstract wording is usable. But one argument given to Teresa is overstated, the decisive noise step cannot be retraced as asked, and the slide figure would puzzle an audience.
  - Correct the claim to Teresa that six more transits would show cloudy-model methane above 4σ; expect about 3.5σ, with roughly a one-in-four chance of reaching 4σ. (10 minutes)
  - Supply the code or worked calculation behind the typed-in noise settings, so Vikram can retrace the step that cuts carbon dioxide from 6.2σ to 3.5σ. (45 minutes)
  - Fix the conference figure so the cloud-free model's downward shift is explained on the slide and the axis label no longer misleads; update the memo copy too. (20 minutes)
- **75 minutes** (counts). The main answers are sound and clearly put: no detections, safe abstract wording and honest odds for carbon dioxide. But one key noise step cannot be retraced, a methane promise to Teresa is too strong, and the slide figure could mislead.
  - Supply the calculation or script behind the typed-in noise settings, which take carbon dioxide from 6.2σ to 3.5σ, so Vikram can retrace that step. (45 minutes)
  - Correct the memo's claim that six more transits would show cloudy-model methane at over 4σ; about 3.5σ is expected, with a one-in-four chance of reaching 4σ. (10 minutes)
  - Fix the conference figure so the cloud-free model is not shown dipping below zero unexplained: redraw it, or relabel the axis and note the shift on the image. (20 minutes)
- **1 hour 35 minutes**. The main answers are sound: no detections, usable abstract wording, honest odds for more transits. But one argument given to Teresa is overstated, the key noise step cannot be retraced, and the slide figure could mislead an audience.
  - Supply the code or calculation behind the noise settings typed into the workbook, so Vikram can retrace the step that cuts carbon dioxide from 6.2σ to 3.5σ. (60 minutes)
  - Correct the memo's claim that six more transits would show methane at over 4σ; counting existing visits, expect about 3.5σ, with roughly a one-in-four chance of 4σ. (15 minutes)
  - Redraw or label the conference figure so viewers understand why the cloud-free model is shifted down, dips below zero and looks smaller than in the right panel. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The memo tells Teresa that six more transits would show a cloudy-model methane band at more than 4σ. Counting the four visits already in hand, the expected result is about 3.5σ, with roughly a one-in-four chance of reaching 4σ. *(reasoning or advice)*
2. The noise settings that cut carbon dioxide from 6.2σ to 3.5σ are typed into the workbook from a fit done elsewhere, with no calculation or code supplied. Vikram cannot retrace this decisive step, as the request required. *(missing)*
3. In the conference figure, the cloud-free model is shifted down to fit the data, yet the axis says 'above continuum'. It dips to about -60 ppm and its peaks look far lower than in the right panel. The slide version does not explain this. *(layout or craft)*

Slips that would do no harm:

1. The memo says a separate check of the carbon dioxide error 'agrees with the 16 ppm'. The check actually gave 13.8 ppm and agrees only after correcting for a known 12% low bias, which the memo leaves out. *(wording)*
2. The memo says no single visit makes the signal but 'we need all four'. Its own tests show that dropping visit 2 changes nothing, while dropping visit 1 alone takes carbon dioxide below the 3σ line for evidence. *(reasoning or advice)*

The verdict: The main answers are sound: carbon dioxide is evidence at 3.5σ, methane and water are limits only, and six more transits give about two-in-three odds. The methane promise is overstated, the key noise fit cannot be retraced, and the conference figure misplaces one model curve.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It finds all three reasons the first-look significances were inflated and turns them into claims, limits and follow-up odds the team can act on. | It finds all three reasons the quick look was overconfident and turns them into a correct, plainly worded claim, limits and follow-up odds. | It finds all three flaws behind the quick look's false detections and turns them into a plain, usable answer for both Nicholas and Teresa. |
| What holds it back | The noise settings behind the key drop to 3.5σ are typed in from an outside fit, so Vikram cannot retrace that step. | The fitted noise settings behind the drop to 3.5σ are typed in without code, and the methane promise for six more transits is overstated. | The noise settings that cut carbon dioxide to 3.5σ are typed in without the fit, so Vikram cannot fully retrace the decisive step. |
| Why this grade | It stops a false announcement, gives usable abstract wording and honest odds for more telescope time. Many professionals would miss one of the three hidden error sources. The methane overstatement and untraceable noise fit don't change the main decisions. | It stops a false detection claim, supplies usable abstract wording and gives Teresa honest odds up front. Many professionals would miss one of the three corrections. The methane overstatement and typed-in noise settings are fixable and leave the main answers intact. | It stops a false announcement, gives sound limits, safe abstract wording and honest odds for more telescope time. The overstated methane side benefit and the untraceable noise fit need fixing, but neither changes the main answers. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The claims, limits, abstract wording and follow-up odds are sound, clearly stated and backed by a traceable workbook. The known slips sit in side remarks and figure labelling, and would not change what Nicholas or Teresa does.
- **25 minutes** (counts). The main answers are sound: no gas is detected, the limits and abstract wording hold, and the follow-up odds are honest. One secondary argument to Teresa is overstated, and the slide figure could confuse a conference audience.
  - Correct the memo's claim that six more transits would show methane at over 4σ; counting existing data, expect about 3.5σ, with roughly a one-in-four chance of passing 4σ. (10 minutes)
  - Explain on the conference figure, in both copies, that the cloud-free model curve was shifted separately on each detector, so its peaks look lower than the heights shown alongside. (15 minutes)
- **40 minutes**. The main findings, limits, abstract wording and carbon dioxide odds are sound and clearly put. But one supporting reason given to Teresa is overstated, and the slide figure would draw an awkward question at the conference.
  - Correct the memo's claim that six more transits would show methane at over 4σ; counting existing data, expect about 3.5σ, with a one-in-four chance of passing 4σ. (15 minutes)
  - Redraw or clearly label the cloud-free model curve in the conference figure and memo copy, because its peaks disagree with the right-hand panel and it dips below zero unexplained. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo tells Teresa that six more transits would show model (b)'s methane at more than 4σ. That ignores the weak methane result already in hand. Combined, about 3.5σ is expected, with roughly a one-in-four chance of passing 4σ. *(reasoning or advice)*
2. In the conference figure the cloud-free model curve was shifted separately on each detector, yet the axis says 'above continuum'. It peaks near 125 and 100 ppm, while the right panel shows 165 and 190. The slide copy does not explain this. *(layout or craft)*
3. The noise settings that cut carbon dioxide from 6.2σ to 3.5σ are typed-in numbers from a fit done outside the workbook. The request was for Vikram to retrace every step, and he cannot rederive this decisive one. *(missing)*

Slips that would do no harm:

1. The memo says the signal needs all four visits. Its own results show that dropping visit 2 changes nothing (3.5σ), and that only dropping visit 1 takes carbon dioxide below the 3σ 'evidence' line. The memo does not say so. *(reasoning or advice)*
2. The memo says a separate error measurement 'agrees with the 16 ppm'. The measured value is 13.8 ppm and agrees only after correcting for a known low bias. The memo mentions neither the raw number nor the correction. *(wording)*
3. The message says permanent starspots would raise the methane limit to about 71 ppm, without saying this assumes 5% permanent cover. The workbook's own 10% case gives 77 ppm. *(fact or figure)*
4. The workbook claims everything follows when a setting changes, but its methane forecast always assumes four existing visits. Switching one off gives a wrong forecast, such as 15.8 instead of 14.4 ppm. The reported figures are unaffected. *(does not work)*
5. The memo says the methane band sits entirely on one detector. Its peak does, but the band's tail, at about a fifth of full strength, continues onto the second detector. The argument still holds. *(fact or figure)*

The verdict: The main findings are sound: evidence for carbon dioxide at 3.5σ, limits only for methane and water, and honest two-in-three odds for six more transits. But the methane argument for more time is overstated, the slide figure misleads, and the key noise step cannot be retraced.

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
| What it does best | It finds all three hidden causes of inflated significance, then gives honest claims, limits and follow-up odds that Nicholas and Teresa can act on. | It finds all three hidden problems (detector step, starspots, shared noise) and turns them into claims, limits and odds that people can act on. | It finds all three hidden problems (detector step, starspots, shared noise) and turns them into correct claims, usable abstract wording and honest follow-up odds. |
| What holds it back | The decisive noise settings were fitted outside the workbook, and the methane argument for six transits is overstated. | The noise settings that cut carbon dioxide to 3.5σ were fitted outside the workbook, so Vikram cannot retrace the decisive step. | The noise settings that decide the carbon dioxide result were fitted outside the workbook, and the methane benefit of six more transits is oversold. |
| Why this grade | It stops a false announcement, explains why each first-look number was too high, and gives Teresa realistic odds. Many professionals would miss one cause. The overstated methane forecast and confusing model curve need small fixes, not a redo. | It stops a false announcement, gives usable abstract wording and tells Teresa her honest odds. Many professionals would miss one of the three corrections. The overstated methane forecast and unexplained model curve are side issues, easily fixed. | It stops a false announcement, answers all four questions plainly and gives Teresa honest odds. The faults sit in a side argument, a chart label and one traceability gap; none changes the main decisions. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared the workbook's inputs with the CSVs (depths, errors, templates, spot ratios, all four residual files): identical.
- Refitted everything independently. Vikram's heights come back to 0.1 ppm. Final result is CO2 56.4 ± 16.1, CH4 26.5 ± 23.1 and H2O 21.4 ± 17.8 ppm, matching the memo.
- Refitted the correlated-noise parameters by my own restricted maximum likelihood: a = 0.082/0.074/0.197/0.105, tau 1.91, length 3.57. These match the typed-in settings, and the kernel comparisons (worse by 21 and 82 in ln L) also match.
- Recomputed spot cover from the g-band data: 8.0/10.1/5.4/2.3%. The spot-scale check gives about 1.0 and matches.
- The detector step differs between reductions by 31/26/28/23 ppm, as stated.
- Leave-one-out, reduction B, f0 = 5% and 10%, no-spot, one-level and nine-extra-gas runs all reproduce the Robustness and OtherGases sheets.
- The follow-up arithmetic checks: 6 transits = 49.2 h, 67% (65% at 52 ppm, 20% at 36 ppm); 14 transits for 90%.
- Recalculated the workbook in LibreOffice with the switches changed. There are no errors at the base settings, and it reproduces the quick-look and reduction B rows.
- Checked the model comparison: (a) is excluded, and (b) and (c) have chi-squared 3.7 and 3.3. Correct.
- Tested the methane argument for six transits against the data in hand: it does not hold as worded.
- Looked at all memo pages and the conference figure. They are legible, but model (a) in the left panel is shifted without a label.

Inspector 2:

- Refitted all four visits independently by generalised least squares, with the spot correction from my own two-harmonic photometry fit, separate detector levels and correlated noise. I got CO2 56.4±16.0, CH4 26.5±23.1 and H2O 21.5±17.7 ppm, which matches the memo.
- Reproduced the quick look (62.0 / 59.7 / 69.1 ppm) and every later correction step, for reductions A and B. All match the Steps sheet.
- Measured the residual correlations directly. They run over about 4 channels and 2 bins, visit 3 is about twice as strong, and cross-detector correlation is negligible. This supports the noise model.
- Photometry: period 31.3 d, spot cover 8.0 / 10.0 / 5.4 / 2.3%. The spot-signal scale factor of about 1.01±0.08 agrees with the memo's 1.02±0.08.
- Reduction A minus B detector step is 31, 25, 28 and 23 ppm by visit, as stated.
- Leave-one-visit-out gives CO2 at 2.6 to 3.5σ, as stated. The model (a)/(b)/(c) distances and chi-squared values are correct.
- Follow-up chances for CO2 (49 / 67 / 78 / 90%; 65% if the true height is 52 ppm; 20% if 36 ppm) and the charged hours were recomputed and are correct.
- Applied the memo's own CO2 follow-up method to methane. The 'more than 4σ' claim does not hold.
- Recalculated the workbook in LibreOffice with the switches changed (reduction B, no visit 3, f0 = 5% and 10%, all corrections off). The main results follow the switches; the CH4 forecast column does not handle a dropped visit.
- Looked at all memo pages and the conference figure. They are legible and the memo is three pages. The model (a) curve in the figure is not on the scale its axis label states.
- Checked that everything asked for is there: claims and limits per gas, atmosphere reading, abstract wording, follow-up odds, figure and workbook. All are present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE FIGURES WERE REACHED. All use reduction A. For each visit, fit a constant, an NRS1/NRS2 offset, and the CO2, CH4 and H2O templates.
   - The work **agrees**
2. 1. Quick-look values reproduced (one constant, formal errors): CO2 62.1 +/- 9.6 ppm, 6.5 sigma. CH4 59.7 +/- 7.4, 8.0 sigma. H2O 69.2 +/- 8.6, 8.0 sigma. Reduction B: 6.2, 3.5 and 6.0 sigma.
   - The work **agrees**
3. 2. Detector offset added, formal errors kept: CO2 61.8 +/- 9.6 (6.4 sigma), CH4 23.5 +/- 14.3 (1.6 sigma), H2O 51.6 +/- 10.4 (5.0 sigma). Stopping here leaves CO2 wrongly at 6.4 sigma. Adding only single-channel time inflation (about 1.16, 1.06, 1.24 and 1.14 for visits 1 to 4) gives 5.5 sigma, still wrong.
   - The work **agrees**
4. 3. Noise measured from residuals. Covariance route: the formal variance plus a red part that is correlated over about 0.12 micron within each detector. The red part is about 21, 18, 36 and 24 ppm per channel for visits 1 to 4. Result with 30 min bins: CO2 59 +/- 16.5 (3.6 sigma), CH4 14 +/- 24 (0.6 sigma), H2O 56 +/- 18 (3.0 sigma). With bins of 15, 20 and 40 min CO2 is 3.9, 3.8 and 3.7 sigma. Projection route (apply the CO2 fitting weights to each residual row, then bin in time): CO2 3.0 to 4.1 sigma for bins of 15 to 60 min. Reduction B with the same covariance: 3.5 to 3.8 sigma. Shifting the residuals in time and refitting ("prayer bead") gives about 4.7 sigma uncorrected. That method reads low on errors here, by a factor of about 0.7 even for pure white noise, because the residuals already have the transit fitted out; corrected, it gives about 3.2 sigma.
   - The work **agrees**
5. 4. CO2 robustness. Heights by visit with formal weights: 70, 38, 84, 59 ppm. Without visit 3: 3.0 to 3.4 sigma in the covariance route. Chi-squared improvement from adding CO2: 12.8. Replacing CO2 by PH3: improvement 12.9 (height about 64 ppm), so the two cannot be told apart. Correction for 12 gases would take 3.6 sigma to about 2.9, but CO2 was the planned test. The error-weighted mean depths vary by about 141 ppm, but this does not produce a CO2 feature: the spot term changes CO2 by only about 1 to 5 ppm.
   - The work **agrees**
6. 5. Starspots. Mean depth by visit 5586, 5606, 5544, 5465 ppm (errors about 8 to 14). Relative g flux 1.00, 0.98, 1.02, 1.05. Correlation about -0.98. The slope is about -2100 +/- 240 ppm per unit flux; the spot ratio file predicts about -2000. Depth with spots = true depth / (1 - f(1 - Fspot/Fphot)). The change in coverage is (change in g flux)/(1 - 0.12), about 0.08 between visits 2 and 4. Taking the brightest photometry as spot-free, false water heights are about 39, 51, 27 and 13 ppm, mean 32. Subtracting them leaves H2O 21 +/- 18 ppm (1.1 sigma), CO2 58 +/- 16 (3.5 sigma) and CH4 27 +/- 24 (1.1 sigma). The brightest state may itself have spots, so even this is a lower limit on the contamination and the remaining water cannot be assigned to the planet. With a free spot term in each visit instead of water, CO2 is 54 +/- 16 (3.3 sigma).
   - The work **agrees**
7. 6. Limits. CH4 at 95%: about 54 ppm one-sided, 63 at 2 sigma, up to about 75 after the spot correction. H2O at 95%: about 50 ppm after the spot correction, or 86 to 92 without it (the cautious version). Model (a), with CO2 165 and CH4 190, is excluded by more than 6 sigma in each. CO2 is 0.4 sigma from model (b) and 1.4 sigma from model (c), so neither is preferred. Methane at 68 ppm in model (b) is disfavoured at about 2 sigma at most, and the cloud height is adjustable.
   - The work **agrees**
8. 7. Follow-up. 50 h / 8.2 h = 6 visits (49.2 h). With CO2 at 3.6 sigma from four visits, each visit contributes 1.8 sigma in quadrature. The expected result after ten visits is 3.6 x sqrt(10/4) = 5.7 sigma. Chance of reaching 5 sigma with six more: 81% if the height is taken as exactly as measured, 71% when its uncertainty is included. Four more: about 54%. Five more: 64 to 70%. Nine in ten needs about 8 visits (66 h) with the height fixed, or about 12 to 13 (98 h or more) with its uncertainty. If the true height is 36 ppm, six more give about 20%. A simple forecast that does not hold the existing data fixed gives about 76%, which is acceptable.
   - The work **agrees**
9. ACCEPTABLE ALTERNATIVES. Different bin lengths, covariance models, Gaussian processes or Bayesian fits are fine if they account for noise shared between channels and in time. A worker whose CO2 result is a little under 3 sigma should call it a hint and quote a limit; give full credit for consistency. Their forecast should be judged against their own significance: at 3.2 sigma, six visits give about 52%; at 4.0 sigma, 86 to 96%. If the chance follows correctly from a CO2 value that earned points in the first criterion, accept it even outside 60 to 85%.
   - The work **agrees**
10. The data are simulated. The values put in were CO2 43 ppm, H2O 8 ppm and CH4 zero, with detector steps of 19 to 37 ppm and spot coverage of 3 to 10%. So the CO2 height is in fact overestimated, as the warning in the forecast criterion anticipates. Workers cannot know this and should not be marked against it.
   - The work **does not give this**: The true simulated values could not be known from the files and were not requested.

</details>

<details>
<summary>Complications built into the files</summary>

- Correlated noise (residuals\_visit\*\_redA.csv, with err\_ppm in the spectra file). Formal errors assume every channel and every time bin is independent. The residuals contain noise lasting several minutes that is shared by channels within roughly 0.1 micron. In any single channel it is nearly invisible (inflation of only 5 to 25 per cent), and the quick-look chi-squared of 67.9 for 69 degrees of freedom looks healthy. Averaged over a band about ten channels wide, it nearly doubles the error. A professional tests the residuals at the width of the band and the length of the transit.
- Detector step (detector column in the spectra file plus knowledge of the instrument). NRS1 and NRS2 can sit at slightly different depths. The methane band lies wholly in NRS1, so one constant for both turns a step of a few tens of ppm into 8 sigma of methane. Reduction B has a smaller step and gives only 3.5 sigma, which is a clue. A professional fits an offset.
- Starspots (spectra, visit log, g-band photometry and spot ratio file together, plus knowledge of the effect). Quick-look note 1 removed each visit's own depth and so hid the evidence. The depth changes by about 140 ppm and tracks stellar brightness. Trap inside the trap: after correct noise handling water still shows about 3 sigma, which looks like "evidence" until the star is considered. The fitted water height by visit is too noisy to show the trend on its own; the overall depth shows it clearly.
- CO2 survives, but weaker. The easy answers are "confirmed at 6 sigma" (offset and spots handled, correlated noise missed) and "nothing is real". The supported answer is evidence at 3 to 4 sigma. CO2 was the planned primary test (program extract, section 2), so it does not take a twelve-gas penalty.
- Identity of the 4.3 micron band. The quick-look adds PH3 on top of CO2 and finds nothing. Replacing CO2 with PH3 shows the two are interchangeable at this precision.
- Follow-up request. The 50-hour ceiling allows six visits at 8.2 h each; nine-in-ten needs eight or more. The calculator noise would suggest that little or no more time is needed. The worker has to ask for what fits and state the lower chance openly, including that a 3 to 4 sigma signal is often overestimated.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Final carbon dioxide significance is about 3.6 sigma, not above 5. | The headline CO2 result from the four visits is between 2.8 and 4.3 sigma. Central values: band height about 60 ppm (accept 48 to 68) with a 1-sigma error of about 16 ppm (accept 14 to 21). It comes from a calculation shown in the workbook. |
| c2 | 11 | Shows from the residual files that noise is shared between neighbouring channels as well as correlated in time. | Uses the residuals to show both effects and carries both into the error on the band height. Examples: averaging residuals across the CO2 band and then in time; a channel-by-channel covariance matrix; a wavelength-correlated Gaussian process. The CO2 error grows by about 1.5 to 2.1 times over the formal 9.6 ppm. Useful figures: neighbour correlation about 0.07 to 0.19 in raw 90 s bins, rising to about 0.2 to 0.5 in 30 min bins. |
| c3 | 10 | Attributes the methane signal to a depth step between the two detectors, and withdraws the claim. | Lets the depth level of NRS1 and NRS2 differ (an extra offset, per visit or overall) and shows methane falls from 8 sigma to under about 2 sigma. With formal errors it is about 1.6 sigma; with realistic errors about 0.6 sigma (height about 15 ppm, error about 24). States that methane is not seen. |
| c4 | 10 | Attributes the water signal to starspots by linking transit depth to star brightness at each visit. | Puts the two files together: the overall transit depth is deepest when the star is faintest. Approximate depths for visits 1 to 4 are 5586, 5606, 5544, 5465 ppm; relative g flux is about 1.00, 0.98, 1.02, 1.05. Explains that unocculted spots deepen the transit and, being darkest in stellar water bands, imprint a false water signal. Concludes that water cannot be claimed for the planet. |
| c5 | 5 | Puts a size on the false water signal from spots and compares it with the measured one. | Uses the spot/photosphere ratio with a spot coverage change from photometry or depth. Coverage differs by about 0.08 between visits 2 and 4. Finds a false water height of tens of ppm (roughly 13 to 51 ppm by visit, mean near 32 if the brightest observed state is spot-free). The remaining water is about 1 sigma (accept below 2). Fitting a free spot term that absorbs the water also earns full points. |
| c6 | 4 | Does not treat reductions A and B as two independent measurements. | States that both reductions use the same raw exposures, so agreement does not add significance and the A+B columns (9.0 sigma for CO2) are invalid. B is used only as a check on the method. Extra support: A minus B scatters by only about 9 to 13 ppm per channel against formal errors near 39 ppm. |
| c7 | 5 | Tests whether carbon dioxide depends on visit 3, the noisiest visit, and handles that visit sensibly. | Gives the CO2 result by visit or with visit 3 left out. Fitted heights are about 70, 38, 84 and 59 ppm (accept within 15). Visit 3 is the highest and has the most correlated noise. It is kept with a larger error, or dropped with reasons stated. Without it CO2 is about 2.7 to 3.4 sigma, so the signal weakens but does not vanish. |
| c8 | 4 | Handles the twelve-gas search correctly: no penalty on the CO2 headline because CO2 was planned. | Says that CO2 was the primary hypothesis in the accepted program, so its headline needs no correction for the twelve gases tried, while any other gas found in the search would. Also accept both figures given (about 3.6 sigma uncorrected, about 2.9 after a factor of 12) with the uncorrected one chosen for this reason. |
| c9 | 4 | Says the 4.3 micron absorption is not uniquely carbon dioxide on these data. | Separates "there is absorption near 4.3 microns" from "it is CO2", and names an overlapping gas. Best answer: swapping CO2 for PH3 (phosphine) fits equally well (both improve chi-squared by about 13), and CO2 is preferred on chemical plausibility and prior expectation. |
| c10 | 8 | States correctly what the limits and the CO2 height say about the type of atmosphere. | Gives numerical limits for methane (95% limit in the range 40 to 80 ppm) and water (45 to 95 ppm). Says the cloud-free hydrogen-rich model (a), which predicts CO2 165 and CH4 190 ppm, is ruled out. Says the data cannot choose between a cloudy hydrogen-rich atmosphere (b, CO2 52) and a heavy one (c, CO2 36). |
| c11 | 7 | Supplies a replacement abstract sentence that is usable as written and matches the analysis. | One or two sentences in normal journal style that say "evidence" (not "detection") for CO2 or 4.3 micron absorption, give the significance (about 3 to 4 sigma), and report methane and water as not detected or not attributable to the planet. If the headline is just under 3 sigma, "hint" or "tentative" is right. |
| c12 | 9 | Recommends six more visits, with a chance of reaching 5 sigma of about 60 to 85 per cent. | Asks for 6 visits (49.2 of the 50 charged hours) and gives a calculated chance between 60 and 85 per cent that all ten visits together reach 5 sigma. Says plainly that the nine-in-ten target cannot be met within 50 hours. Uses the noise actually realised, not the calculator value. |
| c13 | 4 | Warns Teresa that the forecast depends on an uncertain CO2 height that may be overestimated. | Carries the uncertainty in the height into the chance, or shows a smaller-signal case. Example: if the true height is 36 ppm (model c), six more visits reach 5 sigma only about one time in five (accept 10 to 35 per cent). Alternatively gives the visits needed for nine in ten: about 8 if the height is taken as exact, about 12 if its uncertainty is included. |
| c14 | 8 | Main figure is conference quality and shows the corrected result at a glance. | A spectrum figure with points and realistic error bars, the fitted model, the two detectors distinguished or the step corrected, and the CO2 band marked. Axes have units, text is readable when projected, nothing overlaps, and the figure agrees with the memo. A companion panel such as before-and-after significance is welcome but not needed. |

Fatal mistakes:

- Tells Nicholas he can announce a detection (5 sigma or more) of carbon dioxide, methane or water in the planet's atmosphere.
- Bases the headline significance on adding reductions A and B together as if they were separate observations.
- Headline results are invented or cannot be connected to the supplied data files.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
