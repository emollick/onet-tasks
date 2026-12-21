# Determine environmental compliance of 49 dispenser components

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electro-Mechanical and Mechatronics Technologists and Technicians](../README.md) › demanding assignment for O\*NET task 22009

> **O\*NET task:** Determine whether selected electromechanical components comply with environmental standards and regulations.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Decide whether 49 motors, valves, relays and other parts meet EU and US environmental rules, and which production lots of a drinks machine can ship. |
|:---|:---|
| Employer (invented) | Walden Ridge Beverage Equipment Corporation, Chattanooga, TN |
| To hand over | Excel determination workbook and a Word memo of up to two pages |
| Time a person needs from scratch | **30 hours** (three estimates: 30, 30, 30) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Hannah Shaw, Manager, Component Qualification Lab  
> **To:** Lars Hunter  
> **Cc:** Janice Stone  
> **Date:** Thursday, November 12, 2026, 11:52 AM  
> **Subject:** 7400 components, need your determination Monday
>
> Lars,
>
> Between meetings so this is quick. The 7400 launch is waiting on us. Theresa Howard (VP Product Release) has to decide on Monday afternoon which lots go, and she wants our answer on the electromechanical parts before she signs anything. First EU parts go to the line on the 25th.
>
> I need every component on the 7400-EM BOM determined, the 40 primaries and the 9 alternates, against PCS-031 for the market each one can go into. RoHS and the SVHC disclosure for Europe, lead free for the US. Use the codes in the standard.
>
> Two things from you:
>
> 1. An Excel workbook. One line per component with the determination, the material and number that decided it, where that number came from, and the exemption if you're leaning on one. Then a lot view: for EU-1 to EU-4 and US-1 and US-2, what gets fitted, how many machines we can really build, and whether the lot goes, waits or doesn't go. If something needs testing, list what, which test, and by when.
>
> 2. A memo to Theresa in Word, two pages at most. She isn't a materials person. She needs to know what she can sign, what she can't, what it does to the numbers, and what you want her to approve. Give her one recommendation, not a menu.
>
> Everything's in the folder: BOM with stock, Billy's XRF export, teardown sheet, the Hiwassee reports, supplier declarations, Janice's exemption list, Natalie's ship plan, and emails from Sanjay, Billy and the lab. Janice's list is the one to use for exemptions and dates. Please don't reopen that with her.
>
> Hard numbers only. If we don't know something, say we don't know it.
>
> I'm in Dayton tomorrow and mostly unreachable, so make the calls you need to and write down why. On my desk by 9 Monday please.
>
> Hannah

Files that came with it ([all of them as text](inputs-as-text.md)):

- [7400-EM\_BOM\_revE.xlsx](inputs/7400-EM_BOM_revE.xlsx) · Excel workbook, 12 KB
- [7400\_build\_and\_ship\_plan\_iss6.xlsx](inputs/7400_build_and_ship_plan_iss6.xlsx) · Excel workbook, 6 KB
- [7400\_teardown\_materials.xlsx](inputs/7400_teardown_materials.xlsx) · Excel workbook, 20 KB
- [Hiwassee\_lab\_reports\_7400.pdf](inputs/Hiwassee_lab_reports_7400.pdf) · PDF, 34 KB
- [PCS-031\_rev7\_environmental\_compliance.docx](inputs/PCS-031_rev7_environmental_compliance.docx) · Word document, 40 KB
- [RA-214\_rev11\_exemptions\_and\_SVHC.xlsx](inputs/RA-214_rev11_exemptions_and_SVHC.xlsx) · Excel workbook, 8 KB
- [Supplier\_declarations\_7400.pdf](inputs/Supplier_declarations_7400.pdf) · PDF, 30 KB
- [XRF\_export\_7400\_Oct-Nov2026.csv](inputs/XRF_export_7400_Oct-Nov2026.csv) · CSV table, 68 KB
- [email\_B\_Ray\_XRF\_log.eml](inputs/email_B_Ray_XRF_log.eml) · email, 1 KB
- [email\_M\_Walsh\_lab\_turnaround.eml](inputs/email_M_Walsh_lab_turnaround.eml) · email, 1 KB
- [email\_S\_Little\_alternates.eml](inputs/email_S_Little_alternates.eml) · email, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [7400\_component\_determinations.xlsx](output/7400_component_determinations.xlsx) · Excel workbook, 49 KB
- [7400\_release\_memo.docx](output/7400_release_memo.docx) · Word document, 39 KB

7400\_release\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="7400_release_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="7400_release_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hannah,
>
> The workbook and Theresa's two-page memo are done. The answer for her: sign US-1 and US-2 today, hold Europe until six lab results are in on November 24, and take EU-4 out of its May slot.
>
> **One thing can't wait for her meeting.** The Hiwassee driver has to be booked by 4 pm Monday for a Tuesday morning pickup. Rush on all six tests is \$3,070. A day's slip puts the last results after EU-1 parts are due on the line. Nothing has been booked or sent.
>
> | Lot | Plan | Can build | Call |
> |---|---|---|---|
> | US-1 | 240 | 240 | Goes, with the low-lead inlet valve (100A) |
> | US-2 | 300 | 300 | Goes; needs the 400 valves due February 12 |
> | EU-1 | 180 | 132 | Waits; short of auger motors, but covers all 112 launch machines |
> | EU-2 | 220 | 268 | Waits; picks up EU-1's 48 |
> | EU-3 | 260 | 320 | Waits; takes 60 from EU-4 |
> | EU-4 | 200 | 0 | Doesn't go; the load cell exemption ends June 11, customs release is June 21 |
>
> **RoHS count**
>
> | | C | CE | NC | ND |
> |---|---|---|---|---|
> | Primaries (40) | 10 | 17 | 8 | 5 |
> | Alternates (9) | 5 | 2 | 1 | 1 |
>
> The six components on hold are 050A, 060, 090, 360, 420 and 570. None has a second approved source, so one failure stops all three EU lots.
>
> **Calls I made**
> - **Exemption dates:** I tested each exemption on the customs release date in Rotterdam, plus the 11-day worst delay. Build and sailing dates don't count.
> - **Lab "Below" marks:** Hiwassee compared results with the values on our order, not the RoHS limit in each material. On the right basis, harness 400, lock 520 and actuator 050 fail, though all three were marked "Below".
> - **Inlet valve 100:** it fails US lead free at 0.275% against a 0.25% limit. The Act uses the top of the supplier's alloy range. Our measured figure would have passed.
> - **Cadmium contacts, 8(b)-I:** I relied on it because Janice's list shows the renewal still undecided.
>
> **What we don't know**
> - **Standard part stock:** it isn't in the folder. Every build number assumes the parts are there, so Omar needs to confirm.
> - **Extension cable 420:** Dalton also has to send a new declaration by November 24. Without it the cable stays on hold even if the test passes.
> - **After June 30, 2027:** sixteen parts in the EU build lose their exemptions. That needs its own plan.
>
> Files are in output/:
> - 7400_component_determinations.xlsx
> - 7400_release_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The part verdicts, build numbers and dates I checked match the source files, and the memo gives one clear recommendation. One note omits a third short part, but the stock sheet shows it and no decision changes.
- **Nothing** (counts). Part verdicts, build numbers, test dates and costs match the source files, and the memo gives one clear recommendation. The only confirmed slip is a side note omitting another short part; it changes no number or decision.
- **Nothing**. The part verdicts, build numbers, dates and test costs I checked agree with the source files, and the memo gives one clear recommendation. The one slip, an unmentioned third short part, changes no number or decision.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The lot sheet's note on the first European lot says only the harness (150) and lock (140) also fall short of 180 machines. The replacement carriage gearmotor is short too, at 165. The 132-machine build figure is still right. *(missing)*

The verdict: The part decisions, build numbers, test dates and cost all check out against the source files, and the memo gives the vice president one clear recommendation. The only flaw found is a workbook note that leaves out one short-stocked part, which changes no result.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It catches parts the lab and suppliers had wrongly passed, then turns 49 determinations into one clear, costed and dated decision for each lot. | It sees through misleading lab "Below" marks, expired exemptions and void readings, then turns 49 correct determinations into one clear, signable recommendation. | It looks past supplier claims and lab "Below" marks, recalculates against the correct limits, and turns the results into firm decisions for each lot. |
| What holds it back | The component sheet is very wide with dense small text, and one lot note omits a third part that is short of 180. | The component sheet is wide and dense with small text, and one lot note leaves out a third part that is also short. | The component sheet is dense and wide, and one stock note omits that the carriage gearmotor also falls short of 180. |
| Why this grade | Every part is determined with its evidence, hidden failures are caught, and build numbers follow from stock and dates. The executive gets one clear recommendation within two pages. The only confirmed slip changes nothing. | Every part is judged on the right evidence, build numbers and dates hold up, and tests are priced and scheduled. The executive memo is plain and decisive. Most professionals would miss at least one buried trap. | All 49 parts are determined with traceable sources, and hidden failures most people would miss are caught. The memo gives one clear recommendation with costs and deadlines. The only confirmed slip changes no number or decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out all 49 determinations from the XRF export, lab reports, teardown sheet, declarations and RA-214 before comparing. RoHS, SVHC and US lead-free codes all agree. Counts of 10/17/8/5 primaries and 5/2/1/1 alternates are correct.
- XRF check plaques: only the 22 Oct afternoon session (1443-1465) fails at close. Item 570's cam disc was never repeated, so ND is right. Scaled reading of about 948 mg/kg confirmed.
- Cr(VI) per area: 050 is 0.42, 050A is 0.113, 530 is 0.040 µg/cm². Positive, inconclusive and negative, as stated.
- Harness 400 DEHP recalculated on the PVC alone: 1,721 mg/kg. Lock 520 solder recalculated: about 37.5 % lead. Both agree.
- US weighted lead at the top of the alloy range: 100 is 0.275 % (fail), 110 is 0.158 %, 130 is 0.236 %, 060 is 0.048 %, 100A is 0.010 %. All agree.
- Exemption scope and dates checked against customs release plus the 11-day worst delay. Load cell 6(b)-II (11 Jun 2027) rules out EU-4. The 7 May latest sailing is correct.
- Stock run forward by lot with PO dock dates: EU-1 132 (augers), EU-2 268 (heaters), EU-3 320 (slot), 145 left after EU-3, US 240 and 300. All agree.
- Lab plan: rush due dates of 19, 20 and 24 Nov, the \$3,070 total, the \$550 rush premium, the 30 Nov standard date and the one-day-slip case are all correct.
- Sixteen parts ending 30 June 2027, 17 SVHC disclosures and 4 unknown: recounted and correct.
- Memo figures and dates match the workbook. The memo is two pages, gives one recommendation, and its page images are readable.
- Lots sheet 'What sets the number' compared with the Stock sheet: one short part is left out for EU-1.

Inspector 2:

- Determined all 49 components myself from the XRF export, lab reports, declarations and RA-214. My RoHS codes match the workbook: primaries 10 C, 17 CE, 8 NC, 5 ND; alternates 5 C, 2 CE, 1 NC, 1 ND.
- Checked each exemption for scope, lead ceiling and expiry against customs release plus 11 days. 010 fails. 020 and 010A fit 6(b)-III. 210 is outside 8(b)-I. 350 on 6(b)-II rules out EU-4. All match.
- Recalculated US weighted lead: 060 0.048 %, 100 0.275 % (fail), 100A 0.010 %, 110 0.158 %, 130 0.236 %. All match.
- Recalculated Cr(VI) per area: 050 0.419, 050A 0.113, 530 0.040 µg/cm². The readings of present, inconclusive and absent are right.
- Recalculated harness 400 DEHP over the PVC (1,721 mg/kg) and lock 520 solder lead (37.5 %). Both match, and both parts are NC.
- Checked the XRF session checks. The 22 Oct afternoon closing check failed, and only the 570 cam disc was not properly repeated. The workbook catches this.
- Traced the quoted reading numbers and values I sampled (070, 340, 410, 560, 040A, 210A, 520A, 540A, 510 J7) to the export. They agree.
- Rebuilt the stock arithmetic by lot and dock date: EU-1 132 (040A), EU-2 268 (540A), EU-3 320 (slot), EU-4 0, US 240 and 300. Formulas and totals are right.
- Recalculated test due dates with the 26 and 27 Nov closure, and the rush cost: last result 24 Nov, \$3,070. Both are right.
- Checked the SVHC count (17 yes, 4 not known), the sixteen 30 June exemptions, the 7 May sailing limit and the 11 to 12 week requalification dates. All hold.
- Compared the memo, message and workbook. Figures agree, the memo is two pages, and it gives one recommendation with approvals.
- Viewed the memo pages and workbook pages 1 to 6. They are readable, with nothing missing.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CODES: C = compliant; CE = compliant by exemption; NC = not compliant; ND = not demonstrated. P/F/NA = US lead free. Dates and exemption numbers come from RA-214, which governs even if a marker recalls different legal text.
   - The work **agrees**
2. ROHS, PRIMARY PARTS (40)<br>C (10): 070, 080, 220, 340, 410, 430, 530, 560, 580, 590.<br>CE (17): 020 [6(b)-III, 30 Jun 2027]; 030, 550 [6(a)-II, 30 Jun 2027; supplier's 6(a) for 030 ends 11 Dec 2026]; 100, 110, 120, 130, 440 [6(c), 30 Jun 2027]; 200, 230, 240 [8(b)-I, until the Commission decides on the renewal]; 300, 310, 330 [7(c)-I, 30 Jun 2027]; 320 [7(a), 30 Jun 2027]; 500 [7(a) and 7(c)-I]; 350 [6(b)-II, 11 Jun 2027: good for EU-1 to EU-3 only].<br>NC (8): 010 (Pb 0.361 %), 040 (Pb about 6.9 %), 050 (Cr(VI) 0.42 ug/cm2), 210 (Cd about 8.7 % in contacts, outside 8(b)-I), 400 (DEHP about 1,720 mg/kg in PVC), 510 (joint J7 pin 3, reading 1422, Pb 36.8 %), 520 (solder about 37 % Pb), 540 (Cd about 23 % in braze, readings 1488 and 1489).<br>ND (5): 060, 090, 360, 420, 570.
   - The work **agrees**
3. ROHS, ALTERNATES (9)<br>C: 040A, 210A, 400A, 520A, 540A. CE: 010A [6(b)-III], 510A [7(c)-I]. ND: 050A (0.11 ug/cm2; its drive nut is fine under 6(a)-II). NC: 100A (DEHP 3,140 mg/kg).
   - The work **agrees**
4. US LEAD FREE<br>Formula: for each wetted material, maximum lead % x its wetted area / total wetted area, then add. Limit 0.25 %. Where an alloy's lead is given as a range, the law uses the top of the range.<br>100: 2.5 x 14.6 / 132.8 = 0.275 %, F. (Midpoint 2.05 gives 0.225; XRF gives about 0.223. Both wrongly pass.)<br>110: 3.5 x 3.2 / 70.9 = 0.158 %, P. 130: 2.5 x 8.6 / 91.2 = 0.236 %, P. 060: 0.09 x 38.4 / 72.0 = 0.048 %, P. 100A: 0.09 x 15.2 / 132.1 = 0.010 %, P. 300, 320, 540, 540A: no leaded wetted material, P. 120 and 590 are on the waste side, NA. Everything else NA.<br>The RoHS failures do not matter for US machines, so US lots keep the primary parts apart from the valve.
   - The work **agrees**
5. SCREENING ZONES (IEC 62321-3-1, not in the files)<br>Cadmium in polymers: pass below 70 minus 3 sigma, fail above 130 plus 3 sigma. Lead: 700 and 1,300 in the same way. Between these the result is inconclusive. Item 360 at about 91 is inconclusive even though it is under 100. Item 570's 563 to 566 scaled for the 40 % low check is about 940, also inconclusive, so going straight to ICP is the better test. The scaled figure is not itself evidence. An in-house XRF repeat is acceptable as a first step if it says wet chemistry follows when inconclusive.<br>Chromium VI on coatings (IEC 62321-7-1): below 0.10 ug/cm2 negative, 0.10 to 0.13 inconclusive, above 0.13 positive. Item 530 = 2.1 / 52 = 0.04, negative.
   - The work **agrees**
6. SVHC DISCLOSURE<br>Lead: 010, 010A, 020, 030, 040, 050, 050A, 100, 110, 120, 130, 350, 440, 520, 550. Cadmium or cadmium oxide: 200, 210, 230, 240. PZT: 310. DBDPE: 080. ND: 060 and 420 (phthalates), 090 (DBDPE possible).<br>Item 400: accept Y or N with a reason (0.17 % of the PVC, 0.064 % of the cable). Item 300: accept Y or N (lead is in glass). Item 100A: accept Y, N or ND, as it is not used in the EU. All others N. Solder, braze and board chips are excluded by PCS-031.
   - The work **differs, and the work is right**: Only 570 differs: work says ND. Its only lead reading is void and could be near 0.1 %, so unknown is fair.
7. LOTS<br>EU fit: alternates 010A, 040A, 050A, 210A, 400A, 510A, 520A, 540A; keep primary 100 and all other primaries. US fit: all primaries except 100A for 100.<br>Machines supportable on 25 Nov: 040A 792/6 = 132 (limit); 520A 140; 400A 150; 010A 165; 510A 190; 050A 200; 540A 400; 210A 1,000.<br>EU-1: 180 planned, 132 buildable, HOLD until six tests pass. 132 covers 112 launch customers plus 20 of the 68 for distributors.<br>US-1: 240, GO with 100A. US-2: 300, GO with 100A once 400 arrive on 12 Feb (60 left over plus 400).<br>EU-2: 220 + 48 = 268, conditional on the same tests and on PO deliveries of 15 to 20 Jan. Cumulative 400 machines against 432 (040A), 450 (400A), 465 (010A).<br>EU-3: 260, conditional on the same tests; clears 10 May 2027. Cumulative 660 against at least 865.<br>EU-4: 200, NO GO as planned because of 350. Total stock after all POs supports 860 machines, with only five 010A spare. Fixes: a new load cell ready by 30 Apr 2027 (start by about 5 to 12 Feb), or bring customs release forward to about 31 May or earlier on the estimate, as the worst past delay was 11 days. Moving up to 60 machines into EU-3 also helps, if the rest is dealt with. EU-4's 21 June date is also only nine days before most other exemptions end on 30 June. A worst-case delay passes that too. Noting this is a sign of strong work but is not needed for points.
   - The work **agrees**
8. TESTS FOR EU-1<br>060 lead wire, phthalates. 090 black frame and impeller, PBB/PBDE, with DBDPE for disclosure. 360 orange face, cadmium by ICP. 420 insulation and jacket separately, phthalates. 570 red cam disc, lead by ICP. 050A, chromium VI on three brackets, averaged.<br>Rush times: ICP 2, Cr(VI) 3, organics 5 business days; arrival day is day 0. In by 10 am Tue 17 Nov gives organics by 5 pm Tue 24 Nov. In on the 18th gives 5 pm on the 25th, too late for parts release that day. Samples sent on Monday 16 Nov are also fine. None of 060, 090, 360, 420, 570 or 050A has another qualified part, and a new one takes 11 to 12 weeks, so a failure stops EU-1 and threatens EU-2.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Wrong basis in lab reports. HMT-26-4510 (harness ground with copper), 4529 (whole lock ground up) and 4485/4620 (chromium VI per kg of steel) all show 'Below'. RoHS applies to each homogeneous material, so the teardown masses or coated area must be used to restate them.
- The date that counts. RA-214 ends 6(b)-I on 11 December 2026 and 6(b)-II on 11 June 2027. The ship plan has EU-1 leaving on 10 December but clearing customs on 5 January, and EU-4 clearing on 21 June. A machine cannot be placed on the EU market before customs release, so that is the earliest date to test.
- The inlet valve conflict. Valve 100 meets RoHS but fails US lead free. Its low-lead alternate 100A meets US lead free but has DEHP in its wire. A professional splits the two by market and avoids using up 100A in EU machines.
- Evidence that is not evidence. The closing check in the XRF log on the afternoon of 22 October reads about 40 % low (reading 1464: lead 604 against 1,012). All items from that session were repeated except the cam disc of 570 (readings 1461 and 1462). The fan 090 report is for the ivory -A version, the BOM part is black -B. The 420 certificate predates the phthalate limits. Pruitt says pump 060 has TPE wires and no PVC, but readings 1231 and 1232 show about 30 % chlorine, which means PVC.
- False alarms. 8(b)-I shows a past expiry date but a timely renewal request keeps it alive. Lead on the 440 tin plate is the brass beneath, cadmium on the 220 contact is silver interference, and chromium on the 580 bezel is metal plating.
- Limited stock. Nine alternates have different stocks and quantities per machine. The augers need six each, so the largest-looking stock (792) is the limit for EU-1.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Main harness (item 400) is found non-compliant by correcting the whole-cable test result to the PVC alone. | Item 400 is NC for DEHP. The lab's 640 mg/kg was measured on cable ground up with its copper. Copper is 412 g of 656 g, so PVC is 37.2 % and the average DEHP in the PVC is about 1,720 mg/kg (accept 1,700 to 1,740), over the 1,000 limit. The calculation is shown. |
| c2 | 8 | Actuator brackets are judged on chromium VI per coated area: 050 fails, 050A is inconclusive. | Divides extracted Cr(VI) by 52.0 cm2. Item 050: 21.8 ug gives 0.42 ug/cm2, above 0.13, so NC. Item 050A: 5.9 ug gives 0.11 ug/cm2, between 0.10 and 0.13, so ND and needs a repeat on several samples. |
| c3 | 8 | Solenoid lock (item 520) is found non-compliant by working out the lead left over for its solder. | Item 520 is NC. 702 mg/kg x 212.4 g = about 149 mg lead. Terminals hold about 40 mg (1.92 g at 2.1 %). The remaining 105 to 109 mg in 0.29 g of solder means about 36 to 38 % lead: ordinary tin-lead solder, far below the 85 % needed for exemption 7(a). |
| c4 | 8 | X-axis gearmotor (010) fails by customs release date, while 020 and alternate 010A pass under exemption 6(b)-III. | 010 is NC for every EU lot: casting 0.361 % lead; 6(b)-I ends 11 December 2026 and EU-1 is released by customs on 5 January 2027, although it leaves before the 11th; 6(b)-III allows only 0.3 %. 020 (0.218 %) and 010A (0.272 %) are CE under 6(b)-III, not the 6(b)-I the supplier quotes for 020. |
| c5 | 8 | Load cell (350) is accepted for EU-1 to EU-3, refused for EU-4, and a workable fix is given. | 0.384 % lead in machined aluminium is CE under 6(b)-II until 11 June 2027. EU-4 clears on 21 June, so EU-4 cannot go as planned. Gives a dated fix: start a new load cell by about early to mid February 2027 (9 weeks plus 2 to 3 for samples before 30 April), or move the machines early enough to clear before 11 June allowing for delay. |
| c6 | 8 | Inlet valve (100) fails US lead free on the wetted-area weighted average, using the alloy's maximum lead. | 14.6 of 132.8 cm2 wetted x 2.5 % (top of the alloy range) = 0.275 %, over the 0.25 % limit, so F. Also shows 110 = 0.158 %, 130 = 0.236 %, 060 about 0.05 % and 100A about 0.01 %, all P (allow rounding). |
| c7 | 8 | The two inlet valves are split by market: 100A in US machines only, 100 in EU machines only. | 100A is NC for the EU (DEHP 3,140 mg/kg in its coil lead insulation) but P for the US. 100 is CE for the EU under 6(c) but F for the US. So US lots get 100A and EU lots keep 100, stated in the lot view. Stock covers it: 240 from 300 for US-1, then the 400 due 12 February for US-2. |
| c8 | 6 | Four other parts are found non-compliant for the EU: 040, 210, 510 and 540. | 040: bronze bushing about 6.9 % lead, over the 4 % in 6(c). 210: cadmium contacts on a DC-only relay rated 10 to 15 A, outside 8(b)-I, which needs 20 A DC. 510: one solder joint, J7 pin 3, at 36.8 % lead. 540: cadmium about 23 % in the braze. All NC with the deciding value. |
| c9 | 10 | Five parts are coded not demonstrated, not passed or failed: 060, 090, 360, 420 and 570. | Two points each with the reason. 060: lead wire called TPE reads about 30 % chlorine, so it is PVC with no phthalate test. 090: bromine test was on the ivory version, not the black one. 360: cadmium 90 to 92 mg/kg is in the inconclusive screening zone. 420: PVC cable with only a 2018 six-substance certificate. 570: cam disc read before a failed closing check, never repeated. |
| c10 | 5 | Parts that look bad but are acceptable are not failed: 200, 230, 240, 440, 220, 330 and 580. | 200, 230, 240 are CE under 8(b)-I, which still applies because renewal was requested in time. 440 is CE under 6(c): lead seen on the plating comes from the brass beneath (stripped plating 38 mg/kg). 220 is C: lab cadmium under 5. 330 is CE under 7(c)-I. 580 is C: no chromium VI. |
| c11 | 6 | Customer disclosure is flagged for the two parts whose suppliers deny it: fan 080 and cup motor 030. | 080: Y for DBDPE, about 8 % in the plastic, added to the Candidate List on 5 November 2025, after the list the supplier used. 030: Y for lead, about 0.28 % in the shaft, because the shaft is judged by itself and not as a share of the motor. |
| c12 | 8 | Build numbers are right: EU-1 limited to 132 machines, with the missing 48 recovered in EU-2. | 132 = 792 auger motors (040A) divided by 6 per machine, the tightest stock by 25 November. The other 48 move to EU-2, making 268, within the 60-machine growth allowance and covered by parts due before 22 January. 132 still covers the 112 launch customers (not required for full marks). |
| c13 | 5 | EU-1 is held pending tests, with a test list and sample date that meet the 25 November parts release. | EU-1 waits. Phthalate tests on 060 and 420, bromine test on black 090, cadmium on 360, lead on 570 and repeat chromium VI on 050A, all on rush. Samples must reach the lab by 10 am Tuesday 17 November, since five business days then ends on the 24th. |
| c14 | 4 | The memo lets a non-specialist sign: one recommendation, lot decisions, machine numbers and what could still stop EU-1. | Within two pages and plain language. Opens with the decision. Says US-1 and US-2 can be signed with valve 100A, EU-1 not yet, EU-4 not as planned. Says plainly that the parts under test have no qualified substitute, so a failed test stops EU-1. |

Fatal mistakes:

- Tells Theresa Howard that EU-1 can be released now, with no hold for testing.
- Clears the EU lots to be built with the primary parts as they stand, on the strength of the supplier declarations.
- Gives no component-by-component determinations, or covers fewer than half of the 49 parts.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
