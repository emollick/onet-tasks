# Find why saw tips are coming off

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Manufacturing Engineers](../README.md) › demanding assignment for O\*NET task 20962

> **O\*NET task:** Determine root causes of failures or recommend changes in designs, tolerances, or processing methods, using statistical procedures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Find the statistical root cause of carbide tips coming off panel saw blades, set corrected machine settings, sort the blades and answer the customer. |
|:---|:---|
| Employer (invented) | Reedy Fork Saw Works, Greensboro, NC |
| To hand over | Word report, Excel workbook and Word reply letter to the customer |
| Time a person needs from scratch | **38 hours** (three estimates: 34, 38, 40) |
| Left for a person after the AI | **35 minutes**, so 98.5% of a person's time is saved (three judges: 30 minutes, 35 minutes, 35 minutes) |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kwame Russell <kwame@reedyforksaw.com>  
> **To:** Engineering <engineering@reedyforksaw.com>  
> **Cc:** Jin Bailey  
> **Date:** Tue, Dec 8, 2026, 6:41 AM  
> **Subject:** FW: SCAR-2026-031, lost tips on RF-1472
>
> Read Amanda's note below and then the SCAR itself. I want this answered once, correctly.
>
> Where I stand: we changed to Tensley carbide in July and the tips started coming off. I put us back on Kestrel on November 9 and we have not lost one since. Pyro readings have sat at 1325 all year and every lot passed shear. If the numbers say something different, show me the numbers.
>
> I need three files by noon Tuesday, December 15:
>
> 1. **Report to me, Word, six pages maximum.** Root cause, the statistics behind it, and what you ruled out and how. Then exactly what we change on AB-1 and on AB-2: settings, limits and checks, as numbers. Keith and Igor will set the machines from your page, so leave nothing to interpret. Nothing that buys equipment can be the immediate fix.
> 2. **Workbook, Excel.** The analysis, laid out so Jin can retrace every figure in the report, plus a list of every RF-1472 blade we brazed this year with its serial number and what happens to it: pull, hold or keep running.
> 3. **Reply to Amanda, Word, two pages maximum, for my signature.** It answers her five items, a to e. She will read every line.
>
> Everything we have is in the folder. Jin ran a setpoint trial in November and never wrote it up. Use it if it's any good.
>
> No adjectives where a number will do.
>
> Kwame
>
> ---------- Forwarded message ----------  
> **From:** Amanda Hunter <ahunter@hawridgepanel.com>  
> **To:** Kwame Russell  
> **Date:** Mon, Dec 7, 2026, 4:52 PM  
> **Subject:** SCAR-2026-031, lost tips on RF-1472
>
> Kwame,
>
> SCAR-2026-031 is attached, with Randy's blade log through Friday. We have taken 33 of your blades off for lost tips this year, and one tip went through a hood on November 25.
>
> My plan is to pull every blade with Tensley tips and keep running the Kestrel ones. If that is wrong, tell me which serial numbers and why. I need your full response by noon on December 18. Without it, RF-1472 goes out for quote in January.
>
> Amanda Hunter  
> Supplier Quality, Haw Ridge Panel Components

Files that came with it ([all of them as text](inputs-as-text.md)):

- [RF-1472\_revD.pdf](inputs/RF-1472_revD.pdf) · PDF, 7 KB
- [SCAR-2026-031\_HawRidge.pdf](inputs/SCAR-2026-031_HawRidge.pdf) · PDF, 4 KB
- [Triad\_service\_TI-4417.pdf](inputs/Triad_service_TI-4417.pdf) · PDF, 4 KB
- [WI-07\_WI-11\_braze\_and\_shear.docx](inputs/WI-07_WI-11_braze_and_shear.docx) · Word document, 38 KB
- [braze\_log\_RF-1472\_2026.xlsx](inputs/braze_log_RF-1472_2026.xlsx) · Excel workbook, 33 KB
- [haw\_ridge\_blade\_log\_120426.xlsx](inputs/haw_ridge_blade_log_120426.xlsx) · Excel workbook, 19 KB
- [material\_certs\_2026.pdf](inputs/material_certs_2026.pdf) · PDF, 11 KB
- [recipe\_export\_120726.json](inputs/recipe_export_120726.json) · JSON data, 1 KB
- [returned\_blades\_inspection.xlsx](inputs/returned_blades_inspection.xlsx) · Excel workbook, 7 KB
- [setpoint\_trial\_Nov2026.xlsx](inputs/setpoint_trial_Nov2026.xlsx) · Excel workbook, 10 KB
- [shear\_log\_RF-1472\_2026.csv](inputs/shear_log_RF-1472_2026.csv) · CSV table, 11 KB
- [stockroom\_issues\_2026.csv](inputs/stockroom_issues_2026.csv) · CSV table, 15 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RF-1472\_SCAR-2026-031\_reply\_to\_Haw\_Ridge.docx](output/RF-1472_SCAR-2026-031_reply_to_Haw_Ridge.docx) · Word document, 41 KB
- [RF-1472\_SCAR-2026-031\_report.docx](output/RF-1472_SCAR-2026-031_report.docx) · Word document, 222 KB
- [RF-1472\_SCAR-2026-031\_workbook.xlsx](output/RF-1472_SCAR-2026-031_workbook.xlsx) · Excel workbook, 173 KB

RF-1472\_SCAR-2026-031\_reply\_to\_Haw\_Ridge.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="RF-1472_SCAR-2026-031_reply_to_Haw_Ridge.docx, page 1" width="300"></a>

RF-1472\_SCAR-2026-031\_report.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="RF-1472_SCAR-2026-031_report.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Kwame,
>
> The report (5 pages), the workbook and the reply to Amanda (2 pages) are done. The numbers do say something different from where you stand.
>
> **Cause:** It is the brazing wire and the heat, not the carbide. On August 17 (AB-1) and August 31 (AB-2) we switched to cadmium-free wire and kept the old settings.
> - **Losses by wire:** the new wire has lost a tip at the braze on 29 of 159 blades. The old wire lost 1 of 153.
> - **Tensley:** 51 Tensley blades on the old wire have lost none.
> - **Since November 9:** the Kestrel blades have cut too little to prove anything. With nothing fixed, we would expect only about 1 loss by now.
> - **Pyro:** with the display at 1325, the first tooth's steel was at 1281 °F on AB-1 and 1259 °F on AB-2.
> - **Shear:** three lots passed on their average with a tooth under the print's 900 lbf. One was 26-137, the hood lot.
>
> **Before you sign:**
> 1. **Call Amanda Monday.** 130 blades should come off now. Her plan would leave 46 faulty Kestrel blades running and scrap 49 sound Tensley ones.
> 2. **Read the cadmium paragraph.** Haw Ridge received 45 cadmium-wire blades after their August 1 ban, so our July 30 declaration is wrong. The letter says so and asks her to hold the 44 still in service.
> 3. **Have Jin shear teeth 41 to 36 on 26-170-1 and 26-168-1.** Nobody has ever sheared a cold tooth; I inferred their strength. If teeth 41 and 40 hold over 900 lbf, do not send the letter.
> 4. **Check what the letter commits you to:**
>    - new settings effective December 16, and the first two lots shipping December 21
>    - a corrected declaration, and replacing 60 more blades if her cadmium rule covers them
>    - reviews on January 29 and March 26
>
>    It says nothing on credit for the 130.
>
> **The fix buys nothing.** Both machines go to 1340 °F with the preheat pass on, and AB-2's emissivity goes from 0.73 to 0.80. That combination has not been run yet, so each machine must pass the release check on page 4 before it ships. Jin's trial was good enough to set the 1340.
>
> **Other points:**
> - Keep the 12 blades on the finished goods rack; they have the same fault.
> - RF-1260 and RF-1015 use the same wire on the same machines. I had no test data for them, so hold them until they are checked.
> - The braze log does not record wire, so I worked it out from stockroom issue times.
> - The wire melting points in the report come from the AWS standard, quoted from memory. Minh should get Catawba's data sheet to confirm them.
>
> Files are in output/:
> - RF-1472_SCAR-2026-031_report.docx
> - RF-1472_SCAR-2026-031_workbook.xlsx
> - RF-1472_SCAR-2026-031_reply_to_Haw_Ridge.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The cause, blade lists and new settings are sound and well supported. But one shop-floor rule would ship doubtful blades, and the signed safety reply claims more certainty than the internal report. Both are quick text corrections.
  - Change the operators' page so a blade with any tooth displaying 1325 to 1329 °F is held, not shipped, because its first teeth may be too cold. (8 minutes)
  - Tell the customer in the letter, and Kwame in the cover message, that plate and hand-rebrazed teeth are not closed and the tooth 16 to 20 losses are not fully explained. (15 minutes)
  - Correct the report's answer to Kwame: six Kestrel blades, not eight, failed before November, and one came off November 13, after his "not lost one since" date. (7 minutes)
- **35 minutes** (counts). The cause, blade lists and machine settings are sound and well supported. But one shop instruction could let under-heated blades ship, the customer letter overstates its certainty, and the owner's mistaken belief is not properly corrected.
  - On the operators' page, change the instruction to ship blades reading 1325 to 1329 °F to hold them, because the first teeth run colder than the display. (10 minutes)
  - In the customer letter, say that plate condition and hand-repaired teeth are not fully ruled out and the losses at teeth 16 to 20 are not fully explained. (15 minutes)
  - Correct the Kestrel loss count before November from eight to six, and tell Kwame a Kestrel blade lost a tip on November 13, after his changeover. (10 minutes)
- **35 minutes**. The cause, blade list and new settings are sound and well supported. But one operator rule could let weak joints ship on a safety problem, and the signed letter sounds more certain than the report.
  - On the operators' page, change the rule that ships blades with a tooth reading 1325 to 1329 °F, so those blades are held instead. (10 minutes)
  - In the customer letter, say that plate condition and hand-repaired teeth are not yet ruled out, and that the losses at teeth 16 to 20 are only partly explained. (15 minutes)
  - Correct the line saying eight Kestrel blades failed before November to six, and tell Kwame one came off November 13, after his switch back. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The operators' page says to ship a blade when a tooth's display reads 1325 to 1329 °F. The first teeth run up to 9 °F colder than the display, so this passes joints below the report's own 1325 °F minimum. Those blades should be held. *(reasoning or advice)*
2. The report says 8 of 30 Kestrel blades on the new wire lost a tip before November. Six did; the others came off November 2 and 13. Kwame is never told that the November 13 loss contradicts his "not lost one since". *(fact or figure)*
3. The report says the 60 good blades last 14 days, so new lots are needed by December 28. That count starts from the December 4 log, and the blades have kept cutting. About 11 days remain on December 14, so the date is about December 25. *(reasoning or advice)*
4. The customer letter presents the other causes as ruled out. The internal report says plate and hand-rebrazed teeth are "not closed" and the losses at teeth 16 to 20 are not fully explained. The letter and cover message should say so. *(missing)*

Slips that would do no harm:

1. To support the new 1,200 lbf strength limit, the report cites 10 of 11 AB-2 lots stopped and no old-wire lots. It omits that 3 of 15 new-wire AB-1 lots would also have been stopped, a figure the workbook lists as being in the report. *(missing)*

The verdict: The work correctly blames the new brazing wire and cold joints, not the carbide, and its settings and blade lists hold up. Before use, fix a rule that ships under-heated teeth, a late resupply date, a misdated loss count and a customer letter that hides open questions.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It separates wire, cold start and sensor error, disproves the carbide theory with numbers, and sorts every blade by serial. | It separates wire, cold first teeth and the misread sensor from the carbide theory, then gives exact settings and a serial-by-serial pull list. | It proves the wire and cold seats caused the losses, not the carbide, and turns that into exact settings and a serial-by-serial pull list. |
| What holds it back | The operators' page lets blades reading 1325 to 1329 °F ship, though early teeth may be colder than the report's own minimum. | The operators' page lets blades ship at 1325 to 1329 on the display, when first teeth can sit below the report's own minimum. | The operators' page lets blades ship with a display of 1325 to 1329 °F, when the first joints may be below the report's own minimum. |
| Why this grade | It finds the true causes, catches the false cadmium declaration, and gives exact settings, traceable figures and a nearly sendable letter. The errors are a few lines to correct and leave the cause, pull list and fix intact. | It finds the true cause, corrects both the owner and the customer, admits the cadmium breach and gives usable settings. The confirmed errors need a few line edits but do not change the cause, pull list or fix. | It finds the true cause, corrects both the boss and the customer with evidence, and discloses the cadmium breach. The shipping rule, one date and some overconfident wording need quick edits, but most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 378 blades from the braze log, stockroom issues and the Haw Ridge log (serial typos normalised): all rows match the workbook Blade list; 130 pull / 56 hold / 60 keep / 33 cage / 45 retired / 54 setup confirmed
- Parsed every serial in the reply's item c against the workbook: 45 + 85 + 44 + 60 all match, no strays
- Checked loss counts, metres and rates by wire, carbide, machine, flux and operator: report figures agree with the logs
- Checked first-brazed tooth from the print (pin hole at 200 deg = tooth 41, then 40, 39...) and the WI-11 and release-check tooth orders: correct
- Recalculated the emissivity error 0.73 vs 0.80 at 1.6 um: about 17.8 F, as stated; December thermocouple offset 16.5 F is correct
- Checked setpoint trial means, lows, 95/95 limits and hardness against the raw data: correct; 1325 and 1340 are the only setpoints inside both limits
- Checked the Section 7 limits against the report's own preheat seat data and the braze-log peak spread: the display disposition conflicts with the seat limit
- Checked the 1,200 lbf limit against all 54 production shear lots: 10 of 11 AB-2 (0.73), 0 of 26 old wire, and 3 of 15 AB-1 new-wire lots fail
- Checked dates of Kestrel new-wire losses: 2 of the 8 came off in November, one of them after November 9
- Checked the wire solidus/liquidus chemistry match (BAg-3, BAg-24) and weekday dates: correct
- Viewed the report and reply pages: 5 and 2 pages, within limits; tables and figures readable

Inspector 2:

- Rebuilt all 378 blades from the braze log, stockroom issues, Haw Ridge log and returns, then compared the workbook Blade list on wire, machine, emissivity, metres and status: 0 differences.
- Loss counts, metres and rates by wire, carbide, machine, flux jar, operator, saw and shop temperature: all match, including 29/159 against 1/153 and 20.6 expected Tensley losses.
- Serial lists in the reply (45, 85, 44, 60): every serial is in the right group, with none missing or duplicated. The short rule 'from 26-080 up, except...' also works.
- Tooth geometry: the pin hole at 200 degrees is tooth 41 and brazing runs 40, 39, 38. The braze order of every checked and sheared tooth is right.
- Shear log: lot averages, the three lots with a tooth under 900 lbf, group means and p-values all reproduce.
- November trial: means, minimums and 95/95 limits reproduce. 1325 and 1340 are the only setpoints that meet both print limits.
- Emissivity 0.73 against 0.80 at 1.6 um: 17.8 F calculated and 16.5 F measured are both right.
- Survival and proof figures (16.4% at 5,000 m, 27% at 10,000 m, 3.9 losses, 1.4%, 6.1%) reproduce.
- Workbook recalculated in LibreOffice: no errors and no changed values.
- Blade supply: the 13.8-day figure reproduces, but it starts from the December 4 log, not from December 14.
- Section 7 settings and limits read against Section 6 and the reply: the standing check 3 rules conflict with the other limits.
- Page images of the report and reply: legible, within the page limits, and the figures match the data.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE BLADES DIVIDE. 54 lots of 6 make 324 blades. Wire is assigned from the latest spool issued to that machine before the blade's start time. Old wire (AT-50N): 153 blades. New wire (AT-50N-CF): 171 blades.
   - The work **agrees**
2. FIELD LOSSES. 33 blades came off. 30 have an R seat (whole tip gone), which is a braze failure. The other 3 (26-056-5, 26-060-5, 26-092-1) have snapped tips and a ding, which means a foreign object. Extra S teeth next to an R seat are secondary damage.<br>Group: blades, braze losses, km cut, losses per 1000 km.<br>- Old wire, Kestrel: 102, 1, 2722, 0.4<br>- Old wire, Tensley: 51, 0, 762, 0<br>- New wire, AB-1, before 11/09, Kestrel: 18, 4, 191, 21<br>- New wire, AB-1, before 11/09, Tensley: 54, 6, 299, 20<br>- New wire, AB-2 before the head change, Kestrel: 6, 1, 67, 15<br>- New wire, AB-2 before the head change, Tensley: 9, 3, 80, 38<br>- New wire, AB-2 after the head change, Kestrel: 6, 3, 28, 108<br>- New wire, AB-2 after the head change, Tensley: 42, 12, 207, 58<br>- New wire since 11/09, all Kestrel: 36 (20 in use), 0, 28, 0<br>Totals: old wire 1 loss in 3484 km, new wire 29 in 900 km. Poisson model with metres as exposure: Tensley alone 5.3 (2.4 to 11.5). With wire and AB-2 head in the model: Tensley 1.02 (0.44 to 2.33), new wire about 74 (10 to 580), AB-2 new head 2.8 (1.3 to 6.0). Logistic, Cox, exact or stratified methods are fine if they reach the same conclusions. If all 33 blades are used instead of 30, figures move slightly and the conclusion holds. Operator is mostly tied to machine; Keith's blades on AB-2 after 09/14 also failed (3 of 18), so operator is not the cause.
   - The work **agrees**
3. TEMPERATURE. Old wire liquidus about 1270 °F, new about 1305 °F. Margin at 1325: 55 °F old wire; 20 °F new wire on AB-1; about 2 °F new wire on AB-2 after 09/14 (true seat about 1307 to 1308). Emissivity check: at 1.6 micrometres, 0.73 in place of 0.80 makes the display read about 18 °F high, which matches the thermocouple. First-tooth deficit: 48, 36, 27, 20, 13 and 11 °F on teeth one to six on AB-1, near 0 by the tenth to fifteenth. With preheat: 9, 6, 6, 4 °F. First tooth on AB-2 is about 66 °F below display.
   - The work **agrees**
4. TOOTH POSITION. Braze order = 41 minus tooth number, plus 1 (add 72 if below 1). 25 of 29 new-wire primary losses are in the first six brazed. Binomial p is below 1e-20.
   - The work **agrees**
5. SHEAR. Lot averages: old wire 1587 Kestrel, 1518 Tensley. New wire AB-1 (and AB-2 before the head change) about 1430 to 1470. New wire AB-2 after the head change about 1150 to 1185, with one lot at 1018. Since 11/09: AB-1 1449, AB-2 1146. Censored model: Tensley effect on old wire about +8 lbf (about -35 to +45); new wire about -135; AB-2 head about -315. Mode T on old wire: Tensley 34 of 54, Kestrel 5 of 102.
   - The work **agrees**
6. ZERO LOSSES SINCE 11/09. AB-1 rate 10 per 490 km times 15.8 km gives 0.32. AB-2 rate 15 per 235 km times 12.2 km gives 0.78. Total 1.1, chance of zero about 0.33. Pooled rate gives 0.93 and 0.39. Metres needed with zero losses for 95% confidence of improvement: about 3 divided by the rate, 90 km pooled (about 150 km at the AB-1 rate, about 47 km at the AB-2 rate).
   - The work **agrees**
7. SETTING. Trial on AB-1 (display is true), shear mean and minimum: 1295: 712, 462. 1310: 1268, 1021. 1325: 1465, 1298. 1340: 1503, 1317. 1355: 1594, 1497. Hardness maximum: 1340: 44.5. 1355: 51.5 (1 of 8 over 50). 1370: 56 (7 of 8 over, one at 50.0). 1385: all over. Best setting: preheat on, warm seat 1340 °F, about +/-5. The first tooth is then at about 1331, which is above the knee of the shear curve, and shoulders stay near 43 to 45 HRC. AB-1: 1340. AB-2: emissivity 0.80 and 1340, checked by seat thermocouple to within about 5 °F before release. Stopgap: leave 0.73 and set about 1357. Doing both gives about 1357 true and risks hard shoulders. Without preheat, 1350 leaves the first tooth at about 1302 (roughly one in five below 900 lbf); 1355 to 1360 starts failing hardness. The shoulder hardens because 75Cr1 begins to turn to austenite near 1350 °F and the cold plate quenches it to martensite. A post-braze temper station would widen the window but is a purchase, so only a later option.
   - The work **agrees**
8. BLADES. Pull or hold 142: in service 123 (AB-1 70, AB-2 before head change 11, AB-2 after 42), spare 7 (4 AB-1, 3 AB-2), Reedy Fork rack 12. New-wire blades to pull, by lot (blade numbers): 080: 2,4,5,6. 087: 1,2,3,4,6. 092: 4,5. 096: 1,2,4,5,6. 098: 1,3,4,5. 101: all. 105: 1,2,3,5,6. 107: 1,2,3,5,6. 110: 1,2,4,5,6. 114: 1,2,4. 116: 2,3,5. 119: 1,2,5. 123: 2 to 6. 125: 2,3,6. 128: all. 132: 1,3,4,5,6. 134: 1,2,4,5,6. 137: 3,4,6. 141, 143, 146: all. 150: 1,2,3,4,6. 152, 155, 159, 161, 164: all. 168 and 170: all, still in house. Keep running 104 old-wire blades (55 Kestrel, 49 Tensley). 45 are already retired and 33 already returned. Amanda's plan would pull 133 Tensley blades, 49 of them sound, and leave 46 at-risk Kestrel blades (42 in service, 4 spare) in her plant. Blade numbers in her log sometimes lack a hyphen or use a slash.
   - The work **differs, and the work is right**: Same 142 blades; it also holds 44 cadmium-wire blades received after the customer's August 1 ban, leaving 60 running.

</details>

<details>
<summary>Complications built into the files</summary>

- Carbide and wire changed within weeks of each other. The braze log has no wire column, so wire has to be worked out from the date, time and machine in stockroom\_issues\_2026.csv (both wires have the same description). Crossover lots then separate the two effects. Lot 26-092 changed wire partway through, at 10:41 on 08/31.
- The certificates give only chemistry. A professional recognises 50Ag-15.5Cu-15.5Zn-16Cd-3Ni as BAg-3 and 50Ag-20Cu-28Zn-2Ni as BAg-24 and knows the liquidus rises by about 35 °F. The vendor's letter calls the new wire a direct replacement.
- The pyrometer display stayed at 1325 because the controller holds it there. After 09/14 the AB-2 display was wrong. The clues are in three places: TC checks sheet, recipe export (emissivity) and service report (default configuration, blackbody check at 1.00).
- Customer tooth numbers run clockwise and braze order runs the other way from tooth 41. The print and WI-07 are both needed to see that losses are on the first teeth brazed and that the shear check never tests them.
- The handbook answer, 50 to 100 °F above liquidus (1355 °F or more), breaks the 50 HRC limit because the 75Cr1 steel starts to harden near 1350 °F. No single setpoint suits both cold first teeth and warm later teeth, so preheat is needed. The trial ran on AB-1 only, with no test on the first teeth.
- The owner's fix seems to work because the newest blades have hardly run. Also, Tensley tips break at lower load in the shear test, which makes the braze on Tensley lots look weaker than it is.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Names the August braze wire change, with the setpoint left at 1325 °F, as the main root cause. | States that AT-50N (with cadmium) was replaced by AT-50N-CF from 08/17 on AB-1 and 08/31 on AB-2, and that the setpoint never moved. Gives the liquidus (fully melted temperature) of each wire: about 1270 °F for the old one (BAg-3) and about 1305 °F for the new one (BAg-24), so the margin fell from about 55 °F to about 20 °F. Within 5 °F is fine. |
| c2 | 10 | Clears the Tensley carbide by comparing carbides within the same wire, using the crossover lots. | Shows that the raw difference (about 5 times the loss rate per metre) disappears once wire is held constant. Expected: old wire with Tensley, 51 blades and 0 braze losses; new wire with Kestrel before 11/09, 30 blades and 8 losses. Adjusted rate ratio for carbide is about 1.0 (95% interval about 0.4 to 2.3), or an equivalent stratified test. |
| c3 | 9 | Finds that AB-2 has run about 17 °F colder than its display since the 09/14 pyrometer change. | Uses the 12/02 thermocouple checks (AB-2 seat reads 15 to 19 °F under display on a warm plate, AB-1 about 1 °F) and the June check (no offset). Ties it to emissivity 0.73 on AB-2 against 0.80 on AB-1. Explains that the blackbody PASS at 1.00 does not test the emissivity setting. |
| c4 | 8 | Links the lost teeth to the first teeth brazed on a cold plate. | Converts tooth number to braze order from the print and WI-07: tooth 41 is first, then 40, 39 and so on. Shows that 25 of 30 whole-tip losses (25 of 29 on new wire) are on teeth 36 to 41, the first six brazed, against about 2.5 expected by chance. Cites the seat being about 48 °F cold on tooth one, fading by about the tenth. |
| c5 | 7 | Handles shear tests where the carbide tip broke as lower limits on braze strength, not as braze strengths. | Notes that on old wire the Tensley lots average about 70 lbf lower (about 1518 against 1587, p about 0.001), but 34 of 54 Tensley pushes were mode T against 5 of 102 Kestrel. Explains that the weaker tip broke first. A censored analysis, or equal reasoning, puts the carbide effect on braze strength near zero. |
| c6 | 8 | Shows that no losses since 11/09 does not prove that going back to Kestrel worked. | Calculates that blades brazed since 11/09 have run only about 28 km on 20 blades, so about 1 loss (0.9 to 1.1) was expected with no improvement, and zero has roughly a 1 in 3 chance. Adds that shear on those lots is no better (about 1450 lbf on AB-1 and 1150 on AB-2, as before). Says so plainly to Kwame. |
| c7 | 10 | Gives a setpoint for each machine that keeps the true seat temperature inside the shear and hardness limits. | True warm seat target between 1330 and 1348 °F (best about 1340) for both machines, with a numeric tolerance. For AB-2, either resets emissivity to 0.80 and uses the same setpoint, or leaves 0.73 and adds about 17 °F to the display value, never both. Requires a seat thermocouple check before release. Shows that the 50 HRC limit caps the temperature: 1 of 8 readings failed at 1355 and most failed at 1370. |
| c8 | 7 | Shows that raising the setpoint alone cannot fix the first teeth, and turns on the preheat pass. | Shows that with a 48 °F deficit, tooth one needs a setpoint of about 1358 °F or more, where shoulders go over 50 HRC. Turns on the preheat pass, which cuts the deficit to about 9 °F, and accepts about 50 seconds a blade. An equally specific way of warming the first teeth that the machines can do now is acceptable. |
| c9 | 10 | Sorts the blades correctly by serial number: which to pull, which to hold, which to keep running. | Pull or hold all 142 unfailed new-wire blades: 123 in service and 7 spare at Haw Ridge, plus 12 in Reedy Fork's own rack (lots 26-168 and 26-170). Keep 104 old-wire blades running, 49 of them Tensley. Lot 26-092 is split: 1 to 3 old wire, 4 to 6 new. Ranking by risk is welcome if none is left running without a control. |
| c10 | 5 | Explains why the shear check passed every bad lot, and changes the check. | Says the check pushes teeth 5, 17, 29, 47, 59 and 71, none of them among the first 12 brazed, so it never saw the cold teeth. Also says it passes on an average of 1000 lbf while the print requires 900 on any tooth; three lots passed with a tooth below 900 (26-132, 26-137, 26-164). New check includes teeth 41, 40 and 39 or similar, with an individual minimum. |
| c11 | 4 | Uses the blade or lot as the unit of analysis, and field rates based on metres cut. | Shear comparisons use lot averages or a model with lot as a group, not 324 separate teeth. Field loss rates are divided by metres cut or use survival methods. The three blades damaged by foreign objects (26-056-5, 26-060-5, 26-092-1) are kept apart from braze losses. |
| c12 | 3 | Warns that other blade models brazed on the same machines with the same wire may also be at risk. | Points out that RF-1260 and RF-1015 share the wire spools, machines and 1320 to 1325 °F settings under WI-07, and calls for them to be held or checked. Does not simply copy the RF-1472 settings across without a trial. |
| c13 | 5 | The reply could be signed and sent: direct, complete on items a to e, and honest with the customer. | Two pages or less. Corrects Amanda's plan in plain words: it would scrap 49 good blades in service and leave 46 at-risk Kestrel blades in her plant. Takes responsibility, blames no operator, keeps the cadmium ban, and gives a measurable test of success such as metres to run without a loss (about 90 km pooled for 95% confidence at the old rate). |
| c14 | 3 | Jin could retrace the report's figures from the workbook. | Each blade row shows wire, machine, carbide, metres and outcome, and the main figures come from visible formulas or a clearly described method with inputs. Figures match across all three files. |

Fatal mistakes:

- Names Tensley carbide as the root cause, or tells Haw Ridge it is safe to keep running the Kestrel blades brazed with the new wire.
- Recommends going back to the cadmium wire, which the customer bans and the print excludes.
- Gives a setting that puts the true seat temperature at 1365 °F or higher without post-braze tempering, which breaks the 50 HRC limit.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
