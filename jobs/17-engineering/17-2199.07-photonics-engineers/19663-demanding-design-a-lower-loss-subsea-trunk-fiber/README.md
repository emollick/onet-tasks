# Design a lower-loss subsea trunk fiber

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Photonics Engineers](../README.md) › demanding assignment for O\*NET task 19663

> **O\*NET task:** Design or redesign optical fibers to minimize energy loss.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a low-loss optical fiber for a 117 km seabed cable from glass already in stock, and release it for manufacture. |
|:---|:---|
| Employer (invented) | Yellow Mill Cable & Fiber, Bridgeport, CT |
| To hand over | Design release (PDF, up to six pages), calculation workbook (.xlsx), and one-page build and draw sheet (PDF) |
| Time a person needs from scratch | **36 hours** (three estimates: 36, 36, 40) |
| Left for a person after the AI | **30 minutes**, so 98.6% of a person's time is saved (three judges: 30 minutes, 30 minutes, 35 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** Hiroshi Hudson, Fiber Design, Yellow Mill Cable & Fiber, Bridgeport, CT <hhudson@yellowmillcable.com>  
> **From:** Leticia Vasquez, Plum Gut Subsea LLC  
> **Date:** Monday, November 9, 2026  
> **Subject:** PGS-2287 trunk fiber, design release needed Friday
>
> Hiroshi,
>
> NL-125 is too lossy for this route. I need a lower-loss fiber for the Shinnecock trunk and I need your design released by Friday the 13th. Ebony Khoury pulls glass on Monday the 16th.
>
> Build it from what is on your floor. I can't wait sixteen weeks for new glass.
>
> My schedule (FRS Rev B), route list and housing drawing are in the folder. Ebony has added your stock list, tower trials, cabling log and DP-014. Work from those.
>
> Send me three files:
>
> 1. **Design release, PDF, six pages at most.** It should have:
>    - the index profile of the finished fiber, drawn and dimensioned
>    - rod lot, tube lot and draw tension
>    - predicted performance at 1510, 1550 and 1625 nm against every optical line in section 3 of the schedule
>    - the installed loss at 1550, item by item
>    - a table of the glass combinations you considered and dropped, with the reason for each
> 2. **Calculation workbook, .xlsx.** Our consultant will check it, so he has to be able to follow a number from your records to the result. If you solve modes in code, put the results in the workbook and send the script too.
> 3. **Build and draw sheet, PDF, one page.** This is what Ebony and Randy Maldonado will work from: lots, stretch and collapse dimensions, number of preforms, tension, and what gets measured before you carry on. I want a copy.
>
> I want one design, not a menu. Loss at 1550 is what I am paying for, and the shore OTDR has to see through both housings. If you can't hold a line in the schedule, tell me which one, what you will hold instead, and why that is the right one to give up.
>
> If anything has to happen at your end before Monday, put it on the first page with a name against it.
>
> Leticia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DP-014\_revC.pdf](inputs/DP-014_revC.pdf) · PDF, 47 KB
- [HSG-40-112\_rev2.pdf](inputs/HSG-40-112_rev2.pdf) · PDF, 46 KB
- [PGS-2287-FRS\_revB.docx](inputs/PGS-2287-FRS_revB.docx) · Word document, 38 KB
- [PGS-2287\_RPL\_rev3.csv](inputs/PGS-2287_RPL_rev3.csv) · CSV table, 1 KB
- [RE\_hold\_on\_rod\_lot\_PR-2211.eml](inputs/RE_hold_on_rod_lot_PR-2211.eml) · email, 1 KB
- [cabling\_loss\_log.xlsx](inputs/cabling_loss_log.xlsx) · Excel workbook, 7 KB
- [glass\_stock\_2026-11-06.xlsx](inputs/glass_stock_2026-11-06.xlsx) · Excel workbook, 8 KB
- [tower2\_trials\_2026.xlsx](inputs/tower2_trials_2026.xlsx) · Excel workbook, 8 KB
- [trial\_RNF\_profiles.csv](inputs/trial_RNF_profiles.csv) · CSV table, 17 KB
- [trial\_spectral\_loss.csv](inputs/trial_spectral_loss.csv) · CSV table, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PGS-2287\_build\_and\_draw\_sheet.pdf](output/PGS-2287_build_and_draw_sheet.pdf) · PDF, 44 KB
- [PGS-2287\_calculation\_workbook.xlsx](output/PGS-2287_calculation_workbook.xlsx) · Excel workbook, 367 KB
- [PGS-2287\_design\_release.pdf](output/PGS-2287_design_release.pdf) · PDF, 403 KB
- [PGS-2287\_modes.py](output/PGS-2287_modes.py) · Python code, 13 KB

PGS-2287\_build\_and\_draw\_sheet.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PGS-2287_build_and_draw_sheet.pdf, page 1" width="300"></a>

PGS-2287\_design\_release.pdf (the first 1 of 6 pages):

<a href="preview/2.webp"><img src="preview/2.webp" alt="PGS-2287_design_release.pdf, page 1" width="300"></a>

Covering note. The graders had it too.

> Leticia,
>
> The design release, calculation workbook and build sheet are ready, plus the script that solves the modes.
>
> **The design is core rod PR-2211 in overclad tube FT-28, drawn at 60 g.** It is a pure-silica-core fiber, and all the glass is on the floor.
>
> | Line | Your limit | Predicted | Worst case, all tolerances |
> |---|---|---|---|
> | 3.1 Installed loss, 1550 nm | 20.8 dB max | 20.61 dB | 20.78 dB |
> | 3.2 Stowed loss per housing, 1625 nm | 0.10 dB max | 0.02 dB | 0.096 dB |
> | 3.3 100 turns at 30 mm radius, 1625 nm | 0.10 dB max | 0.002 dB | 0.021 dB |
> | 3.4 Cable cutoff | 1480 nm max | 1235 nm | 1295 nm |
> | 3.5 Effective area | 125 µm² min | 103 µm² | **100.7 µm²: not held** |
>
> **Line 3.5 is the one to give up. We will hold 100 µm² minimum instead.** The 125 figure dates from Rev A, with eight carriers at +13 dBm. Rev B has one carrier at +4 dBm, so you no longer need the area. With the glass in stock, 125 µm² would put you at least 0.9 dB over on loss.
>
> **Before Monday**
> - **Peter Tesfaye** has to lift the QA hold on PR-2211. Two trials from that lot were very lossy. The cause was light leaking into the undoped overclad tube used on those trials, not contamination. The calculation matches both trials within about 1% at 1550 and 1625 nm. Without his release there is no design, because no other glass in stock holds both 3.1 and 3.2.
> - **You** need to accept 100 µm² on line 3.5 in writing.
> - **Josiah Hill** must not send the three rods back.
> - **Ebony Khoury** needs to reserve the three full-length FT-28 tubes.
>
> **Risks**
> - **No spare glass.** We need three preforms and have exactly three rods and three sound tubes. If we lose one, there is enough for three fibers over the route, not four. Ebony and Randy will prove the first preform before cutting the second rod.
> - **60 g has not been drawn yet.** Our trials were at 45 and 80 g, so the first 5 km is a test draw with pass limits on the build sheet.
> - **Loss margin is thin.** The fits carry about ±0.08 dB beyond the table. That is covered at the predicted loss, but not if every tolerance also runs to its limit along the whole route.
> - **Housing loss is tested, not assumed.** Our bend formula has read up to 18% low. At every limit at once, a housing could reach 0.11 dB. Every spool gets a test on a Ø38 former, and none over your limit ships.
>
> **For you to check**
> - One-way loss at 1625 nm is about 26 dB. This is an estimate, because our cabling records are at 1550 nm only. Please confirm your shore OTDR reaches that.
> - The Ø38 former stresses the glass to about a third of proof level. I have not done a lifetime calculation.
>
> The signature blocks are blank.
>
> Files are in output/:
> - PGS-2287_design_release.pdf
> - PGS-2287_calculation_workbook.xlsx
> - PGS-2287_build_and_draw_sheet.pdf
> - PGS-2287_modes.py

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The glass choice, loss budget and reasoning are sound and the script reruns. But the shop-floor sheet would pass some fiber that breaks the customer's main loss limit, and never checks the promised effective area.
  - Tighten the 1550 nm fiber loss pass limit to about 0.164 dB/km, or tie it to light-spot width, in the build sheet, release and workbook. (15 minutes)
  - Add cutoff, light-spot width and effective area (100 µm² minimum) as pass tests on fiber from every preform, not just the first 5 km. (15 minutes)
- **30 minutes** (counts). The glass choice, tension and loss figures are sound and well evidenced. But the factory sheet would pass some fiber that breaks the customer's loss limit, and never checks the promised effective area.
  - Lower the 1550 nm loss pass limit from 0.165 to about 0.164 dB/km, or tie it to mode field, on the build sheet, release and workbook. (15 minutes)
  - Add mode field, cutoff and effective area (100 µm² minimum) checks for every preform to the build sheet, not just the first 5 km. (15 minutes)
- **35 minutes**. The glass choice, tension and loss figures are sound and well supported. But the factory sheet could pass fiber slightly over the customer's loss limit, and never checks the light-carrying area promised in exchange.
  - Tighten the 1550 nm loss pass limit to about 0.164 dB/km, or tie it to mode field, on the build sheet, in the release and in the workbook. (20 minutes)
  - Add effective area (100 µm² minimum) to the build sheet's tests, and require it, mode field and cutoff to be checked on every preform, not just the first 5 km. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The build sheet passes fiber at up to 0.165 dB/km with a mode field up to 11.4 µm. Such fiber comes to about 20.8 to 20.9 dB installed, over the 20.8 dB limit. The cutoff should be about 0.164, or tied to mode field. *(fact or figure)*
2. Cutoff and mode field are checked only on the first 5 km of the first preform, and effective area is never listed as a test. The customer's limits apply to every fiber, so each preform should be checked, especially for the promised 100 µm². *(missing)*

Slips that would do no harm:

1. The release tells QA that nothing was fitted to the two failed trials, T-07 and T-08. The core index slope was in fact fitted to all seven silica-core trials, including those two. Leaving them out barely changes the result, so the conclusion stands. *(fact or figure)*
2. Rod PR-2219 in tube UT-70 is modeled as a buildable option and dropped for light leakage. The 29.6 mm rod is too small for the 31.5 mm bore, and stretching only shrinks it. It is rejected either way. *(reasoning or advice)*
3. The script says each results file goes into a workbook sheet of the same name, but two files have no such sheet. The guide also omits that rod size, tension and tolerances must be edited inside the script before rerunning. *(wording)*

The verdict: The design is sound: right glass, right tension, traceable figures, and an honest case for giving up effective area. The build sheet is weaker: its loss limit can pass fiber that misses the 20.8 dB limit, and later preforms skip key checks.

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
| What it does best | It proves the held rod lot is sound by showing light leaked into the wrong tube, then builds one workable low-loss design on it. | It proves the quarantined rods are sound, showing light leaked into the undoped tube, and builds the one workable stock design on them. | It shows the quarantined rod lot failed from light leaking into the wrong tube, then builds the one workable stock design on it. |
| What holds it back | The build sheet's pass limits could let slightly over-limit fiber through, and effective area is not tested on every preform. | The build sheet's loss cutoff is slightly loose, and mode field and cutoff are checked only on the first preform, though limits apply to every fiber. | Build-sheet checks are slightly loose: the 0.165 dB/km cutoff can pass fiber just over the loss limit, and later preforms skip mode-field and cutoff tests. |
| Why this grade | It finds the one stock combination that meets the loss limit, explains the failed trials, gives up the right requirement and names who must act. The loose test limits need a quick correction but do not undermine the design. | It finds the one glass pairing that meets the loss limits, explains the failed trials, and concedes the right requirement with reasons. The gaps in shop-floor checks are real but quickly fixed, and most professionals would miss more. | It gives one buildable design, explains the failed trials convincingly, gives up the right requirement and names who must act before Monday. The test limits need small corrections, but most experienced engineers would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran PGS-2287\_modes.py on inputs/: it finishes in about 32 s. The Design, Limit, Sweep, Trial and Screen mode results match the pasted workbook values with no mismatches.
- Fiber length recalculated from the route list: 117.33 km route, 120.30 km cable, 120.78 km fiber. The submission is right.
- Collapse, draw and yield recalculated: 63.72 mm preform, 11.75 µm core, 234 km drawn and 206 km good per preform, three preforms for 535 km. All right.
- Core index against tension checked from the RNF scans: about -0.0005 % per g, with cladding and overclad at certificate values. Right.
- Cabling fit: only the nine steel-tube, double-armor runs are used, giving a power of 6.18. Right.
- Loss budget at 1550 nm: the items sum to 20.615 dB, and the worst of the 32 cases is 20.784 dB. Right.
- Stow loss at 1625 nm: 0.021 dB nominal and 0.096 dB at limits. 58 g misses 3.1 and 62 g misses 3.2 at limits, as claimed.
- T-07 and T-08 leakage explanation: calculated loss is within 1 % of measured at 1550 and 1625 nm. It stands up.
- DP-014 'old way' comparison for T-01: cutoff 1819 nm and bend loss about 100,000 times too low. Confirmed.
- Dropped-combinations table checked against Screen\_modes: the figures agree, but one combination cannot physically be built.
- Build sheet pass limits put back through the workbook's own loss budget: fiber that passes every limit can still miss line 3.1.
- All release and build sheet pages viewed: legible, the profile drawing is dimensioned correctly, and the page limits are met. No error cells in the workbook.

Inspector 2:

- Ran PGS-2287\_modes.py on inputs/: it finishes in about 32 s. Design, Limit, Sweep, Screen and Trial mode outputs match the workbook's pasted values with no mismatches.
- Solved the release profile with my own finite-difference mode solver: MFD 11.18 µm, Aeff 103.4 µm², stow 0.0213 dB and R30 0.0016 dB at 1625 nm. All agree with the release.
- Geometry: 25.3 mm rod in a 26 x 64 mm tube gives a 63.72 mm preform, 11.75 µm core, 49.6 µm rod cladding, 233.9 km drawn and 205.8 km good. Correct.
- Route, slack and excess length: 120.30 km of cable and 120.78 km of fiber. Section lengths, two spares, 535 km total and the cut plan all add up.
- Installed loss sum: 20.615 dB is correct. The worst of the 32 limit cases is 20.784 dB, also correct.
- Cabling power law uses only the nine steel-tube, double-armor runs: p = 6.18. Correct.
- Tension choice: at limits, 58 g gives 20.813 dB (misses 3.1) and 62 g gives 0.105 dB stow (misses 3.2). The claim holds.
- Dropped-glass table checked against the 30-combination screen. Figures and reasons agree.
- T-07 and T-08 leakage: calculated totals match the measured cutback within about 1 %. The case for lifting the hold is sound.
- DP-014 'old way' check on T-01: cutoff about 1820 nm and bend loss over 100,000 times too low. Confirmed.
- Build sheet pass limits carried back into the line 3.1 sum: fiber that passes can exceed 20.8 dB.
- Page images of the release and build sheet viewed: readable, no damaging overlaps, release is six pages and build sheet is one.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. RELEASED DESIGN. Rod PR-2211, stretched from 33.8 to 25.2 mm (0.8 mm clearance), in tube FT-28 (26 x 64 mm). Core after stretch 5.96 mm. Collapsed OD = sqrt(25.2^2 + 64^2 - 26^2) = 63.7 mm. Fiber: core 11.7 µm diameter, inner fluorine cladding 49.5 µm diameter at -0.41 %, outer cladding to 125 µm at -0.285 %. Draw at 60 g (52 to 69 g accepted). Core index in the fiber -0.030 %.
   - The work **agrees**
2. CONSTANTS FROM THE FILES. Core shift about -0.0005 % per g. Undoped silica Rayleigh coefficient A0 about 0.785 dB/km µm^4. Fixed draw loss c about 0.0062, 0.0031, 0.0048 and 0.0115 dB/km at 45, 80, 115 and 150 g, so about 0.0043 at 60 g. Cabling loss in gel-filled steel tube about 0.0035 x (MFD/10.4)^6 dB/km; the tight-buffer and PBT runs do not apply. Fiber length 120.30 km of cable x 1.004 = 120.8 km.
   - The work **agrees**
3. PREDICTED AT 60 g (nominal; then limits of manufacture). Mode field 11.16 µm at 1550 nm. Effective area 103 µm². Cable cutoff 1232 nm (1195 to 1269). Uncabled loss 0.1666, 0.1630 and 0.2053 dB/km at 1510, 1550 and 1625 nm. 100 turns at 30 mm radius, 1625 nm: 0.002 dB. Each housing at 1625 nm: 0.024 dB (worst 0.07); at 1550 nm: 0.005 dB. Installed loss at 1550 nm: fiber 19.69 + cabling 0.65 + factory joints 0.12 + pigtail splices 2 x (0.03 + 0.022) + housings 0.01 = 20.57 dB (worst 20.66).
   - The work **agrees**
4. HOW TENSION MOVES IT (housing loss worst case at 1625 nm; installed loss worst case). 45 g: 0.04 dB; 20.92 dB, fails loss. 55 g: 0.06; 20.73. 60 g: 0.07; 20.66. 65 g: 0.09; 20.59. 75 g: 0.13, fails housing. 85 g: 0.20, fails housing.
   - The work **differs, and the work is right**: Work's worst case includes the tower's ±8 g tension swing, so its window is narrower; both choose 60 g.
5. OTHER BUILDS at 60 g with the true core index (installed dB; housing dB at 1625 nm). PR-2204 + FT-28: 20.96; 0.07 nominal, about 0.2 worst; fails. PR-2204 + FT-24: 22.5; 2.5. PR-2211 + FT-24: 20.87; 0.55. PR-2217 + FT-28: 21.6; cutoff 1517 nm. PR-2217 + FT-24: 22.9; 2.2. PR-2219 + FT-30: 20.84 before the water penalty, about 22.7 after it. PR-2219 in FT-24 or FT-28: cutoff 1565 nm or higher. PR-2226 + FT-28: 25.6; 7.7. Any rod with FT-30 except PR-2219: core too small, very high bend loss. Leakage at 1550 nm with undoped overclad: PR-2226 + UT-70 about 14 dB/km (about 5 on certificate values); PR-2211 + UT-66 about 20; PR-2211 + UT-70 about 0.7. PR-2196 (germania): about 21.8 dB.
   - The work **agrees**
6. LEAKAGE CHECK ON TRIALS. T-07 excess over T-02 is 0.23 dB/km at 1550 nm and 0.89 at 1625 nm; calculation gives the same. T-08 excess over T-01 is 0.10 and 0.39; calculation gives the same. T-08 is better because lower tension leaves the core index higher.
   - The work **agrees**
7. QUANTITY. Need 4 x 120.8 x 1.10 = 531 km. One preform: (63.7/0.125)^2 x 0.9 m = 234 km of glass, x 0.88 = 206 km good. Three preforms = 617 km. Stock allows exactly three (three rods; three full-length tubes), so there is no glass for a remake. Each needs about 560 mm of the 700 mm rod before end losses.
   - The work **agrees**
8. NONLINEAR CHECK. +4 dBm is 2.5 mW. Nonlinear phase over about 26 km of effective length is about 0.05 rad at 103 µm², against 0.045 at 125 µm². Both are negligible.
   - The work **agrees**
9. ACCEPTABLE ALTERNATIVES. Clearance from 0.6 to 1.2 mm, with the matching core diameter. Statistical in place of worst-case stacking, if the method is stated. Bend results within 25 % either way, as DP-014 allows; a worker who leaves the full 25 % in hand may settle nearer 52 to 60 g. Leakage by complex mode index or by a tunneling formula. Crediting a fourth short preform from the chipped tube is wrong unless rod length for it is shown.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Wrong rod blamed. Josiah Hill's email and the stock list put PR-2211 on hold for contamination after trials T-07 and T-08. The spectra show normal loss at 1310 nm and a steep climb beyond 1500 nm, and the trial log shows both fibers had an undoped overclad. That is leakage, not contamination. No other rod works, so the professional has to overturn the diagnosis with a calculation and ask QA for release.
- House method out of scope. DP-014 was written for germania-core fiber, where the overclad has the same index as the rod cladding and is left out. For a pure silica core, the overclad must be modeled. Following DP-014 as written makes PR-2226 in UT-70 look like the best design in stock (about 20.4 dB and no bend loss). Its true leakage is about 5 to 14 dB/km.
- Draw tension changes the core index. DP-014 says to use certificate values, but the fiber scans show the core dropping with tension. Certificate values make PR-2204 in FT-28 look acceptable (0.003 dB per housing, and under 20.8 dB). With the real index it fails: at least 20.9 dB installed, and up to about 0.2 dB per housing at the limits of manufacture.
- Tension pulls two ways. Draw loss is lowest near 83 g, but at that tension the housing loss fails at the limits of manufacture. Below about 50 g the installed loss fails instead. The answer is near 60 g.
- The governing bend is on a drawing, not in the bend line of the schedule. The 38 mm former with 750 mm of fiber is far harsher than 100 turns at 30 mm radius.
- The schedule cannot all be met. The 125 µm² effective area is carried over from an eight-carrier system (see the schedule's revision table). It conflicts with the 20.8 dB limit and buys nothing at +4 dBm on one carrier. It is the line to give up.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | The design is built from core rod lot PR-2211 overclad with tube lot FT-28. | One design is released: rod PR-2211 (cladding -0.41 %) with overclad FT-28 (-0.285 %). It is the only pairing in stock that meets the loss, housing and cutoff lines together. |
| c2 | 11 | It traces the high loss in trials T-07 and T-08 to light leaking into the undoped overclad. | States that the mode index is below that of undoped silica, so light tunnels out through the fluorine layer into the UT-66 overclad, and that the rod glass is not at fault. Backs this with a leakage calculation near the measured excess: about 0.23 dB/km at 1550 nm for T-07 and about 0.10 for T-08 (within a factor of 2), or about 0.9 and 0.4 at 1625 nm. |
| c3 | 12 | It lowers the core index for draw tension instead of using the rod certificate value of zero. | Reads the index scans and finds the pure silica core falls about 0.0005 % per gram of tension (about -0.022, -0.040, -0.057, -0.076 % at 45, 80, 115, 150 g). Attributes it to stress frozen into the core during the draw. Uses the shifted value in the mode calculation: about -0.027 to -0.035 % at the released tension. |
| c4 | 8 | The draw tension is set between 52 and 69 g and justified as a compromise. | Nominal tension is 52 to 69 g. Explains both sides: fixed draw loss is lowest near 80 to 85 g, but higher tension weakens the core and raises bend loss in the housing. Says why it sits below the lowest-loss tension. |
| c5 | 8 | It calculates loss at 1625 nm for 750 mm of fiber on the 38 mm former. | Uses 19 mm radius and 0.75 m from drawing HSG-40-112. Gives a nominal loss per housing of about 0.015 to 0.055 dB (0.024 dB at 60 g) against the 0.10 dB limit, and treats this as the bend case that governs, ahead of 100 turns at 30 mm. |
| c6 | 9 | It checks the design at the limits of manufacture, not only at nominal. | Combines core diameter (1 % either way), index (0.005 %) and tension (8 g) in the bad direction. Shows housing loss at 1625 nm stays at or under 0.10 dB (about 0.05 to 0.10), installed loss stays at or under 20.8 dB (about 20.6 to 20.75) and cutoff stays under 1480 nm (about 1270 to 1290). |
| c7 | 9 | It takes exception to the 125 µm² effective area line, offers a figure and defends giving that one up. | Says line 3.5 will not be met and offers about 100 µm² (nominal 100 to 106, or a minimum of 97 to 103). Gives both reasons: (1) one carrier at +4 dBm is far too weak for nonlinear effects to matter, and the line is left over from the eight-carrier schedule; (2) the large-area glass in stock (PR-2217, about 127 to 134 µm²) costs about 1 dB more and breaks the 20.8 dB limit. |
| c8 | 7 | Installed loss at 1550 nm is itemized and totals 20.45 to 20.70 dB nominal. | Uses 120.8 km of fiber (route 117.33 km, plus slack position by position, plus 0.40 % excess length in the tube). Items are near: fiber 19.7 dB, cabling 0.65 dB, four factory joints 0.12 dB, two pigtail splices 0.10 dB in total, two housings 0.01 dB. Total about 20.57 dB at 60 g. |
| c9 | 5 | Predicted mode field, cutoff and fiber loss at the three wavelengths are right for the released design. | Mode field 11.0 to 11.35 µm at 1550 nm. Cable cutoff 1195 to 1265 nm. Uncabled loss within 0.003 dB/km of 0.167 at 1510 nm, 0.163 at 1550 nm and 0.205 at 1625 nm. 100 turns at 30 mm: under 0.02 dB at 1625 nm. |
| c10 | 6 | The build sheet gives stretch, collapse and quantity figures that will make the released fiber. | Rod stretched from 33.8 mm to 24.8 to 25.4 mm. Collapsed preform 63.5 to 63.8 mm. Fiber core diameter 11.55 to 11.80 µm and inner fluorine cladding about 48.8 to 49.8 µm across. Three preforms, yielding about 600 to 620 km against about 531 km needed. |
| c11 | 4 | It rejects rod PR-2219 on the water peak measured in trial T-06. | Points to the 1383 nm peak of over 2 dB/km in T-06 and ties it to the overclad joint lying too close to the core (cladding only 2.9 times the core diameter). Notes the penalty at 1550 nm, about 0.015 dB/km or nearly 2 dB over the link. |
| c12 | 5 | It gets the PR-2211 hold lifted properly and proves the first preform before drawing the rest. | Page one asks Peter Tesfaye to release PR-2211 before Monday 16 November, on evidence. The build sheet stops after the first preform, or a first length of it, until measured spectral loss at 1550 and 1625 nm, cutoff, mode field and a 19 mm radius bend test at 1625 nm are in, with pass limits. |
| c13 | 4 | The profile drawing and the workbook can be used by someone who was not there. | The drawing shows three layers to scale or marked otherwise, with diameters, index values and tolerances, and shows the core below undoped silica. In the workbook a reader can follow installed loss from trial data and constants to the total through live formulas. |

Fatal mistakes:

- The released design puts an undoped overclad tube (UT-66 or UT-70) on any pure-silica-core rod. The fiber would leak from about 0.7 to several hundred dB/km and could not carry the signal.
- The released design is the existing germania fiber (rod PR-2196). It comes to about 21.8 dB installed and is the fiber the client is replacing.
- No single build is released: no rod lot, tube lot or draw tension is committed to.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
