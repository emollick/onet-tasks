# Write the TR-40 seal quality protocol

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Microsystems Engineers](../README.md) › demanding assignment for O\*NET task 16502

> **O\*NET task:** Develop formal documentation for microelectromechanical systems (MEMS) devices, including quality assurance guidance, quality control protocols, process control checklists, data collection, or reporting.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the quality control protocol, lot data workbook and any customer deviation request for vacuum-sealing a new MEMS resonator before its first production lot. |
|:---|:---|
| Employer (invented) | Black River Hermetics LLC, Watertown, NY |
| To hand over | Word quality control protocol (QCP-031 Rev A) with bench checklist and basis appendix, Excel lot workbook, and one-page Word deviation request |
| Time a person needs from scratch | **40 hours** (three estimates: 38, 40, 42) |
| Left for a person after the AI | **2 hours 25 minutes**, so 94% of a person's time is saved (three judges: 2 hours 8 minutes, 2 hours 25 minutes, 2 hours 45 minutes) |
| Mistakes that matter | **5**, and 1 harmless slip |
| The AI worked for | 40 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **TR-40 control protocol, yours from today**
>
> Left on your desk Wed 06/10, between the Olga meeting and the dentist. Sorry about the scrawl.
>
> I'm handing you the TR-40 quality paperwork for Onondaga Resonant (ORI). I'm on the sputter tool rebuild until July and can't do both. Their first production lot lands Mon 06/22 and Keisha Patel, their supplier quality person, wants our protocol by Tue 06/16. Olga signs it, then it goes out.
>
> What I need from you:
>
> 1. **QCP-031 Rev A, Word.** The quality control protocol for the TR-40 cap seal, wafer receipt to lot release. Same house format as QCP-022, which is the only one we've got, so borrow what's useful. Put the bench checklist in it. Caleb bonds and Selam measures, and they will work straight from this with ORI watching, so actual settings, actual limits and what to do when something's off. How you got the numbers goes in an appendix.
>
> 2. **A lot workbook, Excel.** Caleb and Selam key or paste in a lot's readings (six wafers, every die, both probes) and it tells them what passes, what's held and whether the chart is OK. Last sheet is the lot report ORI gets. Set it up ready for lot T40-P11, with the history we have already behind the charts.
>
> 3. **Deviation request, Word, one page,** if we need to depart from anything in their SQR-07. Addressed to Keisha.
>
> Everything I have is in the folder: their SQR and drawing, Arjun's email, our run log and bond-line data, the recipe, Selam's prober study and shelf readings, the getter data sheet, the equipment list.
>
> Please make the calls yourself. Olga won't sign anything with TBD in it and I'll have my head in a vacuum chamber. If you had to choose between two things that both cost us, say what you chose and why, in the protocol.
>
> No new equipment, no extra people, and the schedule Olga agreed has to hold.
>
> Thank you, thank you.
>
> Rosa

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BOND-AUAU-320\_revD.txt](inputs/BOND-AUAU-320_revD.txt) · text, 2 KB
- [BRH\_equipment\_and\_lot\_schedule.xlsx](inputs/BRH_equipment_and_lot_schedule.xlsx) · Excel workbook, 10 KB
- [ORI-SQR-07\_RevC\_Supplier\_Quality.pdf](inputs/ORI-SQR-07_RevC_Supplier_Quality.pdf) · PDF, 6 KB
- [QCP-022\_RevD\_RS-12\_lid\_seal.docx](inputs/QCP-022_RevD_RS-12_lid_seal.docx) · Word document, 40 KB
- [QP2\_Q\_vs\_pressure\_cal.csv](inputs/QP2_Q_vs_pressure_cal.csv) · CSV table, 1 KB
- [QP2\_gauge\_study\_2026-06.csv](inputs/QP2_gauge_study_2026-06.csv) · CSV table, 5 KB
- [Re\_TR-40\_first\_production\_lot.eml](inputs/Re_TR-40_first_production_lot.eml) · email, 2 KB
- [TR40-ICD-03\_interface\_drawing.pdf](inputs/TR40-ICD-03_interface_drawing.pdf) · PDF, 9 KB
- [TR40\_bond\_run\_log\_and\_BLT.xlsx](inputs/TR40_bond_run_log_and_BLT.xlsx) · Excel workbook, 20 KB
- [TR40\_shelf\_Q\_log.xlsx](inputs/TR40_shelf_Q_log.xlsx) · Excel workbook, 7 KB
- [Valsorb\_ZT-3\_getter\_datasheet.pdf](inputs/Valsorb_ZT-3_getter_datasheet.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DR-031-01\_Deviation\_request\_SQR-07\_5.3.1.docx](output/DR-031-01_Deviation_request_SQR-07_5.3.1.docx) · Word document, 39 KB
- [QCP-031\_RevA\_TR-40\_cap\_seal.docx](output/QCP-031_RevA_TR-40_cap_seal.docx) · Word document, 329 KB
- [TR-40\_lot\_workbook\_T40-P11.xlsx](output/TR-40_lot_workbook_T40-P11.xlsx) · Excel workbook, 1.4 MB

DR-031-01\_Deviation\_request\_SQR-07\_5.3.1.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="DR-031-01_Deviation_request_SQR-07_5.3.1.docx, page 1" width="300"></a>

QCP-031\_RevA\_TR-40\_cap\_seal.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="QCP-031_RevA_TR-40_cap_seal.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Rosa, the protocol (14 pages, bench checklist included), the lot workbook and a one-page deviation request are done. There's no TBD in them. I left "Written by" and the "By" column in the revision history blank for you to fill in.
>
> **Read this before it goes to Olga**
> - **E02 was not clean.** You told Arjun 12 for 12 on the 7-day hold. Selam's shelf log shows two of those twelve lost their vacuum later, at about four and seven months. Nitrogen and air holds miss this because the getter absorbs the leak. The deviation request corrects your note to Arjun, so you may want to call him first.
> - **We may lose more die than usual.** P01 to P10 never had a test that could find these leakers. If P11 has many, 13 or more on one wafer holds that wafer.
>
> **What I decided**
> - **Leak test:** I replaced helium Method 1014 with an 82-hour argon hold in PV-1, with Q read before and after. A part at ORI's leak limit would read 7E-21 on helium, and LD-1 stops at 5E-11. Argon should catch 98.5 % of limit parts and wrongly reject about 0.1 % of good die. With everything against us at the lowest allowed Q, the catch rate is 89.5 %.
> - **Schedule:** the hold uses all 84 hours of slack, so there is no room for a late step. The plan has P11 at ORI on Thursday 07/02, a day early, because Friday is the July 4 holiday.
> - **Soak:** the limit is 320 C, not the bonder's 316 alarm. Below 320 the getter's rated life drops by almost half.
> - **Bond-line chart:** limits are 3.22 to 4.25 um, from 34 wafers. I left out P08 because the MX-2 lamp was failing when it was measured.
> - **Ppk:** it is 1.18, under ORI's 1.33, and the protocol says so. With P08 left in, it is 0.97.
> - **Shear:** 45 die per lot, electrical rejects first, then at most 24 good ones.
>
> **What I need from you**
> 1. Keep the argon line to PV-1 up from 06/26 to 06/30. It shares the supply with your sputter tool.
> 2. Ask Arjun for the known-fault map with the wafers, and each die's Q in vacuum if he'll share it. Without that Q, we can only judge as-sealed pressure by wafer, not by die.
> 3. Confirm PO 26-0418 covers P11. I took it from the run log. I also made up the numbers F-31 and DR-031-01.
>
> **Still open**
> - Nothing ships until Keisha accepts the deviation.
> - MX-2 has no gauge study for alignment, so Selam does one on P11 before release.
> - ST-1 calibration runs out 08/21, in the middle of the weekly lots.
>
> I tested the workbook with made-up lots, good and bad, then cleared them out. I checked it in LibreOffice, not Excel. It assumes QP-2 files have the same columns as the June gauge study, so have Selam paste one in before 06/25.
>
> Files are in output/:
> - QCP-031_RevA_TR-40_cap_seal.docx
> - TR-40_lot_workbook_T40-P11.xlsx
> - DR-031-01_Deviation_request_SQR-07_5.3.1.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 8 minutes**. The leak test, settings and charts are sound and usable. But parts over the customer's sealed-in pressure limit can pass, and the customer's report can show a held lot as ready to ship. Both can be fixed within hours.
  - Add a sealed-in pressure limit for every part to the protocol, checklist and workbook, and make the workbook reject parts over 1.2 Pa when the customer supplies vacuum readings. (70 minutes)
  - Correct the customer's lot report so that when the whole lot is held, every wafer shows as held, nothing is listed to ship, and the reason appears. (25 minutes)
  - Tell the customer in the deviation request that sealed-in pressure cannot be fully proven on each part, and what will be checked instead, keeping it to one page. (20 minutes)
  - Rewrite the protocol's reason for the 0.60 Pa reject limit, which wrongly claims it favours catching leaking parts over saving good ones. (8 minutes)
  - Remove or correct the appendix side check claiming a worst-allowed leaking part ends at 4.9 Pa; the true figure is about 5.06, over the limit. (5 minutes)
- **2 hours 25 minutes** (counts). The leak test, schedule, charts and checklist are sound. But parts over the customer's sealed-in pressure limit can pass, a failed lot's report still shows parts to ship, and the deviation request leaves a departure out.
  - Add a sealed-in pressure limit for every part to the protocol: control plan, probe steps, reject codes, checklist and appendix, including what applies when the customer sends no vacuum readings. (45 minutes)
  - Make the workbook reject any part over the sealed-in pressure limit, using its own vacuum reading where supplied, carry that into the counts and customer report, and test it. (45 minutes)
  - Correct the workbook so a whole-lot hold shows no parts to ship, every wafer held and the reason on the customer's report, then test it with a failed lot. (25 minutes)
  - Reword the deviation request to tell the customer how far sealed-in pressure can be checked on each part, and stop calling the helium test the only departure. (20 minutes)
  - Correct the protocol's stated reason for the 0.60 reject limit, which claims to favour catching leakers when it actually favours keeping good parts. (10 minutes)
- **2 hours 45 minutes**. The leak test, schedule, charts and checklists are sound and usable. But parts over the customer's sealed-in pressure limit can pass, and a held lot's report still tells the customer about 2,400 parts are good to ship.
  - Set a sealed-in pressure limit for every part in the protocol, and carry it through the control plan, reject codes, hand-check table, checklist and appendix. (60 minutes)
  - Make the workbook reject any part over the sealed-in pressure limit, with or without the customer's vacuum readings, count it in the report, and test it. (40 minutes)
  - Make a whole-lot hold show on the customer's report as no wafers passed, no parts to ship and the reason, then test with a failed lot. (30 minutes)
  - Amend the deviation request to say how sealed-in pressure is checked on each part, what that cannot prove, and ask the customer to accept it. (20 minutes)
  - Correct the protocol's reason for the 0.60 reject limit: it protects good parts more than it catches leakers, though it meets both customer targets. (10 minutes)
  - Remove or correct the side check claiming 4.9 Pa at end of life; done properly it gives about 5.06, over the 5.0 limit. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Sealed-in pressure is checked only by each wafer's middle reading. Parts reading 62,000 to about 66,600 pass, though they exceed the customer's 1.2 Pa limit even on favourable assumptions. The protocol needs a limit for each part. *(reasoning or advice)*
2. When the whole lot is held for a failed strength test or a short argon hold, the customer's report still shows every wafer as PASS, about 2,400 parts to ship and 'Wafers held: None'. It should show none to ship and the reason. *(does not work)*
3. Rosa is told to get each part's vacuum reading so sealed-in pressure can be judged part by part. The workbook calculates that pressure but never tests it: a part at 2.06 Pa against a 1.2 limit still passes. *(does not work)*
4. The deviation request names the helium leak test as the only departure. The customer also requires sealed-in pressure to be controlled on every part, and the protocol checks it only by wafer. The request should have said so. *(missing)*
5. The protocol says the 0.60 Pa reject limit favours catching leakers over saving good parts. It does the opposite: it sits closer to the leaker, letting through about 15 in 1,000 while losing 1 in 1,000 good parts. *(reasoning or advice)*

Slips that would do no harm:

1. A side check says a worst-allowed leaker ends at 4.9 Pa, under the 5.0 limit, if argon leaks as fast as air. The correction was removed from only one of two terms; the true total is about 5.06, over the limit. *(fact or figure)*

The verdict: The argon leak test, chart limits and sampling are soundly worked out and usable at the bench. But some parts over the sealed-in pressure limit can ship without the customer being told, and the customer's report shows wafers passing when the whole lot is held.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | better | about the same |
| What it does best | It proves the helium test cannot find the leaks that matter and replaces it with a workable argon test that fits the schedule. | It shows the helium leak test cannot work here and replaces it with a fully calculated argon test that fits the agreed schedule. | It sees that helium cannot find these leaks and builds a workable argon test, proved with the shop's own shelf data and fitted to the schedule. |
| What holds it back | Sealed-in pressure is judged only by wafer median, and the customer report still shows wafers passing when the whole lot is held. | Sealed-in pressure is judged only by each wafer's middle reading, so some over-limit parts can ship, and the deviation request does not say so. | Sealed-in pressure is judged only by wafer median, so individual parts over the customer's 1.2 Pa limit can pass, and the deviation request does not say so. |
| Why this grade | It solves the hard problems most engineers would miss: the leak test, getter life, chart limits and shear sample. The pressure check and held-lot report need fixing, but the report's status line still says hold. | It solves the hard problems most engineers would partly miss: the useless helium test, hidden leakers, the faulty gauge lot and the right chart limits. The pressure-check gap and contradictory hold report need fixing, but are quick repairs. | It solves the hard problems most engineers would miss: the leak test, chart limits and schedule. The pressure gap and a contradictory held-lot report need fixing, but the report's status line still says hold. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Cavity volume, getter capacity, limit leak (3.15E-15), helium reading (7E-21), argon rise (1.06 Pa): reworked from the drawing and data sheet, all agree
- K for argon and nitrogen refitted from the calibration file: 402,000 / 399,000 and 476,000, agree
- QP-2 gauge study variance: 0.51 % within a landing, 2.53 % landing to landing, upper bound 3.13 %, agree
- Detection and false-reject figures at 0.50, 0.60 and 0.70 Pa, the 74 h floor and the worst case: agree
- Bond-line limits, range limit, Ppk 1.18 / 0.97 / 0.84 and the 34-wafer exclusions: agree with the run log
- MX-2 gauge study: 1 sigma 0.035 um, 6 sigma 0.21 um, agrees
- E02 leaker rates, getter fill days and predicted rises: agree with the shelf log
- Schedule clock, getter pack date, graphite sheet count and R1+R2 counts per lot: agree
- Hand-check table of lowest passing Q2: all eight values correct
- End-of-life pressure with no allowance for slow argon: protocol says 4.9 Pa, I get 5.06 Pa
- Workbook with a made-up good lot: no errors, 45-die cut list, OK TO SIGN, lot report fills in
- Workbook with an old getter pack, aborted wafer, low-Q wafer and 13 leakers: correct wafers held with the right reaction
- Workbook with a 44 N shear result, and with a 70 h argon hold: lot status is HOLD THE LOT, but the lot report still shows every wafer PASS and over 2,400 die to ship
- Workbook with ORI vacuum Q pasted in and one die at 2.06 Pa as sealed: the die passes
- Page images of the protocol, deviation request, charts and lot report: readable, deviation request is one page

Inspector 2:

- Rebuilt the cavity volume, getter capacity and limit-part leak from the ICD and getter data sheet: 3.674E-4 cc and 3.15E-15 atm cc/s both agree.
- Recalculated the Method 1014 reading (7E-21) and the argon rise (1.06 Pa in 82 h at 3.9 bar g): both agree.
- Refitted the Q against pressure calibration: K is 402,000 and 399,000 for argon and 476,000 for nitrogen, as stated.
- Re-analysed the QP-2 gauge study: 0.51 % within a landing and 2.53 % between landings, as stated.
- Recomputed the detection and false-reject table at 0.50, 0.60 and 0.70 Pa, the worst case and the 60 h and 74 h cases: all agree.
- Recomputed the bond-line limits from the 34 rev D wafers (3.22 to 4.25 um, range 0.65 um), Ppk 1.18, 0.97 and 0.84, and the MX-2 gauge error: all agree.
- Checked the E02 shelf log: two leakers, 45 and 28 times the limit part, with getter fill near days 115 and 185. The figures agree.
- Checked the 240 h schedule, the latest-finish times, the getter pack date and the graphite sheet count: all consistent.
- Filled the workbook with made-up lots and recalculated it in LibreOffice: good die, 5 and 13 leakers on a wafer, a low soak, a chart signal and a shear shortage. Holds, codes, cut list and lot report came out right, with no formula errors.
- Looked at every protocol page, the deviation page, and the chart, verdict and lot report sheets: all readable, and the deviation fits on one page.
- Recalculated the end-of-life pressure check in A6 with no allowance for argon being slower: 5.06 Pa, not the 4.9 Pa stated.
- Checked the reason given for the 0.60 Pa limit against the document's own figures: the reasoning runs the wrong way.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. LIMIT LEAK. Free volume = 1.60 x 1.60 x 0.120 + 1.40 x 1.40 x 0.030 - 0.006 = 0.3072 + 0.0588 - 0.006 = 0.360 mm3 = 3.60E-4 cc. Adding the bond-line gap changes it by under 4 %. Getter area 1.25 x 0.96 = 1.20 mm2 = 0.0120 cm2. Capacity at 320 C, 30 min = 0.09 Torr cm3/cm2. Allowance 0.7 x 0.09 x 0.0120 / 3.60E-4 = 2.10 Torr = 280 Pa of absorbable gas. Argon is 0.934 % of air, so total air is 282.6 Pa in 10 years, or 28.3 Pa per year. Leak = 28.3/101325 x 3.6E-4 cc / 3.156E7 s = 3.2E-15 atm cc/s air, times 2.69 = 8.6E-15 as helium. Argon gained in 10 years = 2.64 Pa. The getter governs, since 1.2 + 2.64 = 3.84 Pa is below 5.0 before the hold. HELIUM TEST. 5E-8 helium equals 1.86E-8 air; that leak uses the whole 282.6 Pa allowance in about 54 s. A part at the detector floor of 5E-11 uses it in about 15 h. ARGON HOLD. Flow through such a small leak is molecular and scales as 1/sqrt(mass): argon/air = sqrt(28.97/39.95) = 0.852. At 5.0 bar absolute (4.0 gauge) a limit part gains 28.3 x 0.852 x 5.0/1.01325 = 118.8 Pa per year = 0.01355 Pa per hour. Gain: 24 h 0.33 Pa, 48 h 0.65, 72 h 0.98, 84 h 1.14, 96 h 1.30. Without the mass correction, 72 h gives about 1.15 Pa; treat as a minor slip. End of life: 1.2 + 2.64 + hold gain must be at or below 5.0, so the hold gain is at most 1.16 Pa, reached at about 86 h. At 72 h the total is 4.82 Pa. Good parts gain far less. In 7 days of room air a limit part gains only 0.005 Pa of argon, which cannot be seen. Q CALIBRATION. 1/Q = 1/Q0 + P/K. Fit gives K about 400,000 Pa in argon and 476,000 Pa in nitrogen, same for both devices although Q0 differs (about 91,600 and 82,300). Pressure gained = K x (1/Q2 - 1/Q1), which does not depend on Q0. PROBER NOISE. Repeats without lifting: 0.51 %. Including reload: 2.53 % per reading (analysis of variance or scatter of session averages for each die). The classic average-and-range method reports only about 0.55 % because the reload effect differs die by die and cancels in the session averages. Noise on pressure gain = 400,000 x 1.414 x 0.0253 / Q = 0.19 Pa at Q 76,000 and 0.23 Pa at Q 62,000. HOLD TIME. Catching 90 % needs 1.28 sigma and 0.5 % false rejects needs 2.58 sigma, so the signal must be at least 3.86 sigma: 0.73 Pa (about 54 h) at Q 76,000, 0.89 Pa (about 66 h) at Q 62,000. Hence 72 h. LIMIT AT 72 h. Allowed range 0.49 to 0.73 Pa at Q 76,000 and 0.59 to 0.68 Pa at Q 62,000. Example 0.65 Pa, or a 1/Q rise of 1.6E-6: catches about 96 % and falsely rejects about 0.03 % at Q 76,000; 92 % and 0.24 % at Q 62,000. A 10 to 11 % drop at Q 76,000 is equivalent. Averaging repeated reloads or correcting against reference die to cut noise is acceptable if worked through and if prober hours still fit (8.5 h per lot per probe). Gross leakers are caught by the Q minimum of 62,000 at first probe or by a very large Q drop after the hold. The hold must come after cap saw, when every seal ring is exposed. SHELF LOG. E02-0219 falls from 77,000 to 31,100 by day 120 and to 1,700 by day 210. E02-0075 falls from 76,100 to 49,600 by day 180 and to 18,600 by day 210. Both passed helium and the 7-day hold. BOND LINE. 34 wafers: centre 3.734 um, mean moving range 0.192, limits 3.22 to 4.25, moving range upper limit 0.628, mean S 0.116, S limits 0.028 to 0.204, mean R 0.358, R upper limit 0.65. Between-wafer sigma 0.173, within-wafer 0.118, total 0.207. Ppk = (3.734 - 3.0)/(3 x 0.207) = 1.18. Within-wafer sigma alone gives a false 2.0. No baseline wafer average falls outside the limits, and lots do not differ significantly (p about 0.3). With P08 corrected by +0.35: 40 wafers, centre 3.736, limits 3.23 to 4.24, Ppk 1.22. With P08 left in: centre 3.683, 3.17 to 4.20, Ppk 0.97. All 42 recipe D wafers: 3.02 to 4.36, Ppk 0.84. All 60 wafers: 3.21 to 4.55, Ppk 0.75. Limits from 3 standard deviations of wafer averages (3.20 to 4.27) are acceptable. Added run rules are acceptable if each has a reaction. Bond-line gauge study: about 10 % of tolerance, passes the 30 % rule. SHEAR. 0.95^45 = 0.099, so 45 die with none failing gives LTPD 5. 22 die gives LTPD 10 and the QCP-022 sample of 11 gives about 19. R1 + R2 per lot for P01 to P10: 25, 32, 21, 31, 27, 24, 35, 29, 22, 26. So 45 die use 10 to 24 prime die. Bonus insight, not required: an R1 die could be a gross leaker with no readable resonance, so confirm against ORI's incoming map. Minimum shear 45 N. OTHER LIMITS. Alignment within 5 um in X and Y at two sites. Seal width at least 0.090 mm. Chamber at or below 1.0E-5 mbar before contact. Force 27 to 29 kN. Getter pack opened no more than 45 days. Acoustic scan before cap saw because it is water coupled. Only SQR 5.3.1 needs a deviation; shear and Ppk are handled inside the SQR. MARKING NOTE. If one early figure is wrong but later steps follow from it correctly, take the points off once only.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Helium test is blind. SQR 5.3.1 orders Method 1014 at 5E-8 atm cc/s. Cavity size (drawing) and the detector floor (equipment list) show it misses failing parts by a factor of thousands or more. Arjun's email says Keisha would prefer it. A professional replaces it and asks for a deviation with figures.
- Getter hides the leak. QCP-022 was written for a part with no getter and uses nitrogen or a 7-day shelf hold. The TR-40 getter removes nitrogen and oxygen, so Q stays flat until the getter is full. No file says noble gases are not absorbed; the worker must know it. Shelf log parts E02-0219 and E02-0075 are the evidence. Use argon.
- Getter capacity depends on the bond recipe. The data sheet headline is 0.22 but the recipe soaks at 320 C, where it is 0.09. The recipe low alarm is 316 C and only logs. A professional uses 0.09 and makes 320 C a hard limit.
- Hold time is squeezed from four sides: prober noise including reload, the 90 % and 0.5 % error rates, argon left in the part against 5.0 Pa at end of life, and the 84 h slot. About 65 to 84 h works. Using the 0.5 % repeatability figure makes 24 h look good enough, which is wrong.
- Chart structure and baseline. Nine sites on one wafer do not show how wafers differ, so the house Xbar-R chart gives false alarms on about half of wafers. One lot (T40-P08) was measured with a failing gauge lamp, found only by matching measurement dates to the Checks sheet. Use individuals charts on 34 wafers.
- LTPD 5 needs 45 die but only 24 prime die may be destroyed. Use R1 and R2 die, which have sound seals, for the rest. Do not use seal-related rejects, which bias the sample.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | Helium leak test (MIL-STD-883 Method 1014) is not relied on to accept die, with figures showing why | Protocol says the 5E-8 atm cc/s helium limit cannot protect this part and does not use it to accept die. Shows it with numbers: a limit part leaks about 3E-15 atm cc/s air (about 9E-15 as helium), which is thousands of times below what LD-1 can read (5E-11) and millions of times below the reject limit. Equivalent proof is fine, such as a part leaking at 5E-8 using up its getter allowance in about a minute, or one at the detector floor in under a day. |
| c2 | 9 | Seal screen uses argon (or another noble gas), because the getter hides nitrogen and air leaks | Pressure hold is in argon (helium or neon accepted if damping and flow are rescaled). Explains that the getter absorbs nitrogen and oxygen but not noble gases, so QCP-022's nitrogen hold and the 7-day air hold would show no Q change on a leaking part. Rejects both. Ideally cites the two shelf parts, E02-0219 and E02-0075, that passed helium and 7 days, then lost Q at about day 120 and day 210. |
| c3 | 9 | Highest allowed leak is worked out from getter capacity at 320 C, cavity volume and 10 years | Free volume about 0.36 mm3 (3.6E-4 cc), getter 0.012 cm2, capacity 0.09 Torr cm3/cm2 (the 320 C row), 70 % share. Gives about 280 Pa of air over 10 years, about 28 Pa per year, about 3.2E-15 atm cc/s air. Accept within 10 %. Also checks argon build-up (about 2.6 Pa in 10 years) against the 5.0 Pa limit. |
| c4 | 8 | Hold pressure and time are fixed values that satisfy detection, end-of-life pressure, vessel and schedule together | 4.0 bar gauge (5.0 bar absolute) argon, one hold time between about 65 and 84 h, 72 h being the natural choice. Shows that shorter holds (24 or 48 h) cannot meet both the 90 % catch and 0.5 % false-reject rules, and that longer ones break the 84 h slot and the 5.0 Pa end-of-life limit (reached at about 86 h). States argon gain of a limit part, about 0.98 Pa at 72 h. |
| c5 | 8 | Q measurement noise is taken as about 2.5 % per reading, including wafer reload, not 0.5 % | Analyses the prober study so that reload-to-reload scatter for the same die is included: about 2.5 % (accept 2.3 to 2.8 %) for one reading, about 3.5 % on the difference of two probes. Says why 0.5 % (the maker's figure or repeats without lifting probes) is wrong for a before-and-after test. This figure feeds the hold time and limit. |
| c6 | 7 | Die accept rule gives a Q-change limit meeting both error rates, plus a minimum Q | Numeric limit equal to about 0.5 to 0.72 Pa of argon for a 72 h hold, best written as rise in 1/Q of about 1.25E-6 to 1.8E-6 using the argon slope (K about 400,000 Pa). Best values 0.60 to 0.68 Pa, which work even at Q 62,000. A percent drop limit of about 9 to 12 % is accepted if checked over the Q range. Also requires Q of at least 62,000 at second probe. For another hold time the limit must sit the same way between noise and signal. |
| c7 | 10 | Bond-line chart treats the wafer as the unit, with limits from wafer-to-wafer movement | Individuals and moving range chart of wafer averages, plus a separate within-wafer S or R chart. Values: centre 3.73 um, limits about 3.22 to 4.25 um, moving range upper limit about 0.63 um, S upper limit about 0.20 um (or R about 0.65 um). Accept +/-0.05 um. Explains that an Xbar-R chart on nine sites, limits about 3.61 to 3.86 um, would flag about half of normal wafers (16 of 34). |
| c8 | 7 | Chart baseline uses 34 recipe D wafers and lists each exclusion with its recorded cause | Leaves out recipe C lots P01 to P03; T40-P05 W4 (thermocouple fault, 309 C); T40-P09 W2 (pressed twice); and all six of T40-P08, measured 05/14 between a good gauge check on 05/11 and a 0.35 um low reading on 05/18. Keeps wafers with harmless comments. 34 wafers remain. Correcting P08 by +0.35 um and using 40 wafers is accepted if the assumption is stated. |
| c9 | 5 | Long-term Ppk for bond line is reported as about 1.18, below the 1.33 target | Ppk about 1.18 (accept 1.14 to 1.25) using all variation, wafer-to-wafer and within wafer. Says plainly it misses 1.33 and adopts the SQR 5.1.3 actions: nine sites on every wafer, hold any wafer with a site outside 3.0 to 5.0 um, quarterly report to ORI. |
| c10 | 8 | Shear sample is 45 die per lot, accept on zero, without exceeding 24 prime die | 45 die, zero failures allowed (LTPD 5). At least 21 come from R1 and R2 die, whose faults are unrelated to the seal, and at most 24 are prime. R3, R4, R5 and screen failures are barred from the sample. Spread over all six wafers, about 7 or 8 each, centre and edge. Says what happens if fewer than 21 R1/R2 die exist; history is 21 to 35 per lot. |
| c11 | 4 | Getter soak lower limit is 320 C for 30 min and is a hold, not just a log entry | Run checklist sets soak minimum at 320 C and 30 min, tighter than the recipe's 316 C low alarm. Tells the operator to stop and hold the wafer if missed, because the capacity behind the leak limit is then not valid. Notes that the bonder only logs the alarm. |
| c12 | 8 | Workbook gives correct pass, hold and chart results when a marker types in test readings | Takes 6 x 412 die at both probes. Live formulas give: Q 76,000 then 66,000 fails; 76,000 then 71,000 passes; 63,500 then 61,500 fails on minimum Q; wafer average 4.30 um signals on the chart; one site at 2.95 um holds the wafer. Over 3 % seal rejects on a wafer triggers a hold. Blanks do not read as passes. History is plotted and the last sheet is a filled lot report. |
| c13 | 5 | Reactions tell the operator exactly what to do, and limit wafers at risk | For each limit: stop, tag, hold back to the last good wafer, who decides. The first wafer (ideally each wafer) is scanned and measured before the next is bonded. Screen failures are not re-probed until they pass, a failed shear sample is not simply redrawn, and chart limits are not recalculated to clear a signal. No scrap or rework without ORI agreement. |
| c14 | 5 | One-page deviation request covers SQR clause 5.3.1 so Keisha Patel can rework the numbers | One page, addressed to Keisha Patel. Names 5.3.1, proposes the argon hold with two Q probes, and gives limit leak, hold, limit, catch rate and false rejects in steps a calculator can follow. States the argon left in good parts is negligible and at most about 1 Pa in a limit part. Gives lots covered, and says product cannot ship until accepted. |

Fatal mistakes:

- Accepts die for shipment on the helium leak test, a nitrogen hold or a room-air hold alone, so leaking parts would ship as good.
- Leaves the seal screen setting or accept limit as TBD, or gives no numbers, so a lot cannot be run.
- Sets a hold above 4.0 bar gauge in PV-1, or above 6.0 bar absolute on the parts.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
