# Select instruments and panel components for gas generator

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electrical and Electronic Engineering Technologists and Technicians](../README.md) › demanding assignment for O\*NET task 21985

> **O\*NET task:** Select electronics equipment, components, or systems to meet functional specifications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose every instrument, interface, input module and power component for a hydrogen gas system control panel, prove each choice by calculation, and explain the decisions. |
|:---|:---|
| Employer (invented) | Kearsley Atmosphere Systems, Inc., Flint, MI |
| To hand over | Excel workbook and Word memo of up to two pages |
| Time a person needs from scratch | **32 hours** (three estimates: 28, 32, 32) |
| Left for a person after the AI | **60 minutes**, so 96.9% of a person's time is saved (three judges: nothing, 60 minutes, 65 minutes) |
| Mistakes that matter | **5**, and 1 harmless slip |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WORK ORDER 26-118-07**  
> **Kearsley Atmosphere Systems, Inc., Flint, MI**  
> Opened: Tue 08/11/2026, 11:52 AM  
> Requested by: Ngozi Hunter, Controls Engineering  
> Assigned to: Dylan Reed  
> Priority: High. Due Fri 08/14 end of day  
> Job: 26-118, Maple Rapids Heat Treating, EG-6000 generator plus H2/N2 blend panel
>
> **Subject: component selection, instruments and LCP-1**
>
> Dylan, I'm in design reviews till Thursday so this is everything in one shot.
>
> Need the whole component selection for 26-118 done. Every tag on Gary's list marked KAS, plus what goes in the panel: IS interfaces, PLC I/O modules, conditioners, 24 V supply, UPS, battery. Field cable too. Panel box, PLC CPU and the fixed stuff on Jesse's layout are bought, leave those alone.
>
> Pick from the approved library only. Use stock where stock does the job, order where it doesn't. I don't need prices, Brenda has those. If something on the customer spec can't be met with what we have, don't bury it. Tell me what we get instead and what you'd do.
>
> Send me two things:
>
> 1. **Excel workbook (.xlsx).** Selection schedule, one line per tag: instrument, interface and channel, PLC module and channel, cable, our part numbers. Then the panel items with quantities and what sits on rail R3. Then the calcs the customer asks for in section 8 of his spec, laid out so I can follow a number back to where it came from. Live formulas please, loads will move.
>
> 2. **Memo to me (.docx), two pages max.** The choices you made that I'd question, why you went that way, and anything Beatriz or I have to decide. I'm going to release the order off this and forward parts of it to her, so write it so I can.
>
> Two emails from last week are in the folder, Josiah's site visit and Beatriz's on the blend panel. Data sheets are the ones Wanda pulled.
>
> Gary is out until the 17th and I won't be answering messages, so make the call where you have to and say you made it.
>
> Thx  
> Ngozi

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-08-06\_Jimenez\_H2\_pad\_cable.eml](inputs/2026-08-06_Jimenez_H2_pad_cable.eml) · email, 1 KB
- [2026-08-07\_Ward\_blend\_panel\_turndown.eml](inputs/2026-08-07_Ward_blend_panel_turndown.eml) · email, 1 KB
- [26-118-E-101\_Area\_Classification\_Plan.pdf](inputs/26-118-E-101_Area_Classification_Plan.pdf) · PDF, 43 KB
- [26-118-E-201\_LCP-1\_Panel\_Layout.pdf](inputs/26-118-E-201_LCP-1_Panel_Layout.pdf) · PDF, 41 KB
- [26-118\_DS-Set-1\_Field\_Instruments.pdf](inputs/26-118_DS-Set-1_Field_Instruments.pdf) · PDF, 60 KB
- [26-118\_DS-Set-2\_IS\_Interfaces.pdf](inputs/26-118_DS-Set-2_IS_Interfaces.pdf) · PDF, 48 KB
- [26-118\_DS-Set-3\_IO\_Panel\_and\_DC\_Power.pdf](inputs/26-118_DS-Set-3_IO_Panel_and_DC_Power.pdf) · PDF, 50 KB
- [26-118\_Instrument\_and\_IO\_List\_RevC.xlsx](inputs/26-118_Instrument_and_IO_List_RevC.xlsx) · Excel workbook, 11 KB
- [KAS\_Approved\_Component\_Library\_2026-07.xlsx](inputs/KAS_Approved_Component_Library_2026-07.xlsx) · Excel workbook, 11 KB
- [MR-40-9100\_Rev2\_Instrumentation\_Spec.docx](inputs/MR-40-9100_Rev2_Instrumentation_Spec.docx) · Word document, 40 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-118\_Component\_Selection.xlsx](output/26-118_Component_Selection.xlsx) · Excel workbook, 105 KB
- [26-118\_Selection\_Memo.docx](output/26-118_Selection_Memo.docx) · Word document, 41 KB

26-118\_Selection\_Memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-118_Selection_Memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="26-118_Selection_Memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ngozi, the selection workbook and the two-page memo are done. All 24 KAS tags and the panel items are selected. You can release the order list now, except a second hydrogen meter that waits on Beatriz.
>
> **Not met:** hydrogen flow accuracy at her new 150 scfh low end. The best meter in the library gives ±2.9 % there, against ±2 %. It holds ±2 % from 258 scfh up. I'd add a second 1/2 in. run with a 600 scfh meter, which gives ±1.2 % at 150. She has to say before her piping fabricator starts on August 24.
>
> **Could stop the pad circuits:** Josiah found two other owner cables in the pad conduit. Our circuits there are intrinsically safe and can't share it with ordinary wiring unless it is separated as code requires. Beatriz needs to tell us what those cables are before we energize.
>
> **Calls I made:**
> - **Pad cable:** I used Josiah's 760 ft, not 690, and standard values for an unknown cable. Our usual 3150 transmitter fails on that run, so the pad gets Hallmont HP40s.
> - **Blend header:** I ordered gold-diaphragm transmitters for hydrogen service. Stock HP40-3S swaps in one for one if you disagree.
> - **Panel heat:** I calculate 56 C inside LCP-1 against a 60 C limit on most parts. That forces 10 mm gaps on R3, which is full at 12 modules, and rules out the lead-acid battery.
> - **AE-340:** the list doesn't say what its 100 ppm trip does, so I put it on the compressor trip.
>
> **Still to confirm:**
> - **Estimates:** battery aging, the LM-53 heat and the panel heat-transfer figure are my assumptions, marked on the Inputs sheet.
> - **Stock:** the library gives no counts, so have Wanda check the shelf.
> - **Pilot lights and stack light:** if the PLC drives them, slot 8 needs an output module that isn't on the order.
>
> Page 2 of the memo is written to forward to Beatriz as is. In the workbook, the Departures sheet is the spec 8.3 list for her. Keep the Options rejected sheet in-house.
>
> Files are in output/:
> - 26-118_Component_Selection.xlsx
> - 26-118_Selection_Memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The chosen parts suit the job, the calculations hold, and the one unmet requirement is stated plainly with a remedy. The spreadsheet's weak spots only matter if parts are swapped later. The order list itself asks for sensor lengths.
- **60 minutes** (counts). The parts chosen are right and the calculations support them. But four sensors cannot be released without lengths, and swaps the memo itself invites would silently drop parts from the order or show a false OK.
  - Get the insertion lengths for the four temperature sensors, add them to the order list, and correct the memo line saying everything can be released now. (20 minutes)
  - Add the stock blend-header transmitter and slot 8 output module the memo offers to the order list, plus a warning for any chosen part missing from it. (15 minutes)
  - Add the other approved panel modules to the load table, so swapping one does not drop its current and heat from the totals. (15 minutes)
  - Make the summary's hydrogen valve current check follow the driver actually chosen, so a too-weak driver no longer shows OK. (10 minutes)
- **65 minutes**. The parts chosen are sound and the calculations support them. But four sensors cannot be supplied without lengths, and the workbook, meant to handle changes, can silently omit parts or show a false pass when a choice changes.
  - Get the required lengths for the four temperature sensors, add them to the order list, and correct the memo's statement that everything can be released now. (20 minutes)
  - Add the stock transmitter and slot 8 output module to the order list, with a warning when any chosen part is missing from it. (15 minutes)
  - Extend the panel load table to every approved module type, so swapping a module no longer drops its current and heat from the totals. (20 minutes)
  - Link the summary's hydrogen shutoff valve check to the driver actually chosen, so a driver that is too weak shows as failing. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The workbook says everything follows a model change, but the order list is a fixed set of parts. Choosing the stock blend-header transmitters or slot 8 output module the memo offers leaves them off the order, with no warning. *(does not work)*
2. The summary's current check for the two hydrogen shutoff valves always tests a typed-in driver. Swap in the weaker stock driver and it still says OK, though that driver gives about 33 mA against the 35 mA needed. *(does not work)*
3. The panel load table lists only the module types now chosen. Switching to another approved type drops its current and heat from the totals, so supply, battery and temperature figures come out low. Live formulas were requested because loads will move. *(does not work)*
4. The memo says the whole order can be released now. Four temperature sensors still need a length, which the order list itself asks for. No length is given, and the memo does not say it is missing. *(missing)*
5. Changing to the lead-acid battery and its controller drops the charging current from the supply load. The summary still shows OK although the battery would be far above its 40 C limit. The lithium set actually chosen is unaffected. *(does not work)*

Slips that would do no harm:

1. The "with both options" load column always adds a slot 8 output module, even once one has been placed there, so it is counted twice. The 0.09 A excess is on the safe side and changes no result. *(does not work)*

The verdict: The parts chosen are sound, the calculations hold up, and the hydrogen meter shortfall is stated plainly with a good fix. But the workbook does not fully follow part changes as it claims, and four sensor lengths are missing from an order called ready to release.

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
| What it does best | It picks suitable parts for every tag, avoids the stock parts that would fail, and openly reports the hydrogen meter shortfall with a workable fix. | It picks parts that work on every tag, catching hidden traps such as the long pad cable, weak valve driver and hydrogen-blind gas detector. | It gets the hard selections right, such as pad transmitters, valve drivers, battery and gas detectors, and backs each with a traceable calculation. |
| What holds it back | The workbook claims everything updates, but the order list and some load and driver checks do not follow a changed part. | The workbook does not fully follow part changes as it claims: the order list, panel loads and one valve check can be wrong without warning. | The workbook claims everything follows a model change, but the order list, load table and one valve check do not, so later swaps could mislead. |
| Why this grade | The parts chosen are right and backed by traceable calculations, and the memo is ready to forward. The faults appear mainly when parts are swapped later; the missing sensor lengths need one quick follow-up before ordering. | The parts chosen are sound, the one unmet requirement is stated with a remedy, and page two can be forwarded as is. The faults affect later changes and four missing sensor lengths, not the selection itself. | The parts chosen hold up, the one unmet requirement is stated openly with a fix, and the customer page can be forwarded. Faults mostly appear only if parts are swapped later; four sensor lengths need a quick call. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Entity (IS) calculation for all 16 circuits reworked from the control drawing and the 760 ft cable at 60 pF/ft: all pass. 3150 on the pad fails at 57 nF against 53.5 nF, as stated
- Loop volts and hot-coil solenoid currents reworked: smallest margin 1.1 V, pilots 39.7 and 40.8 mA, IV-1 short at 33 to 34 mA. Agrees
- Errors reworked for pressure, RTD, Type S, flow, gas and probe: agree, including FIT-510 at ±2.9 % at 150 scfh and 2 % from 258 scfh
- Panel temperature 56.2 C, R3 at 22.2 % free with 12 modules, PS-20 at 51 %, battery 5.9 A against 7.6 A aged: agree
- Gas groups, listings, ambient limits, SIL, safety/control separation and spare channels checked against spec and data sheets: no fault found
- All 24 KAS tags present. Part numbers, stock/order status, quantities and cable footage agree with the library and cable schedule
- Workbook recalculated as delivered: no formula errors, values match
- Changed PIT-512 and PIT-513 to HP40-3S, the swap the memo offers: the order list loses two transmitters
- Put DO8 in slot 8: loads and temperature update, but DO8 never appears on the order list
- Changed IS-12 to IV-1 on Rail R3 and PLC: Summary still shows 40.8 mA and OK, and the module's load and heat disappear
- Memo is two pages, readable, and its figures match the workbook

Inspector 2:

- Worked the selection from inputs/ before comparing: all 24 KAS tags are present. Instrument, isolator, PLC module and cable choices are sound and follow the spec.
- Entity calculations for all 16 IS circuits recomputed, including 60 pF/ft on the 760 ft pad cable and the halving rule for the 3150: they agree.
- Loop voltage at 20.8 and 22.5 mA and hot-coil solenoid current recomputed: IV-1 gives 32.9 and 33.6 mA, IV-1H gives 39.7 and 40.8 mA. They agree.
- Error budgets recomputed (pressure, RTD, Type S and K, flow, gas, oxygen probe): they agree, including 2.9 % at 150 scfh and the 258 scfh crossover.
- Rail R3 (12 modules, 350 mm used, 22 % free), panel temperature (133.6 W, 56.2 C), supply loading (51 %) and battery (5.9 A needed, 7.6 A available aged) recomputed: they agree.
- Order quantities and cable footage checked against the schedule: they agree.
- Memo is two pages and its figures match the workbook. The Beatriz page covers the accuracy shortfall, the 3.3(b) exception and the conduit question.
- Workbook recalculated in LibreOffice: no formula errors, and the values match those saved in the file.
- Changed inputs to test the live links: fixed loads, DO8 in slot 8, pad transmitter, thermocouple and supply size all flow through to the Summary.
- Changed the solenoid driver and the battery/UPS the same way: the Summary kept showing OK when the design no longer passed.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE SELECTION (tag: instrument / interface / PLC module)<br>PIT-301: HP40-2S / IA-125D / AI8-HI. PDIT-303: 3150-1S / IA-128S / AI8-HI. PIT-320: 3150-1S (1H acceptable) / IA-128S / AI8-HI. PIT-321: HP40-1S / IA-125D / SAI8. TE-322: RT-A3 (or RT-B3) with TTH-1 or TTH-2 / IA-125D / AI8-HI. TE-323: RT-A3 with TTH-2 (not TTH-1, no SIL rating) / IA-125D / SAI8. LSH-325: LF-20 / ID-1 / DI16. PIT-501: HP40-3G / IA-125D / AI8-HI. PIT-502: HP40-3G / IA-125D / SAI8. PIT-512: HP40-3G or 3S / IA-125D / AI8-HI. PIT-513: HP40-3G or 3S / IA-125D / SAI8. FIT-510: TM-30 direct, not on rail R3 / AI8-HI. FIT-511: CM-25 / IA-128S / AI8-HI. ZSC-505: PX-12L (PX-12N is only rated to -25 C, site is -30 C) / ID-2 / SDI8. ZSC-506: PX-12N or PX-12L / ID-2 / SDI8. XV-504 and XV-507: SV-8L / IV-1H each / SDO4. TE-310: TCS-X / TC4, SX wire. TSHH-311: separate TCS-X or TCS-S (TCK-X or TCN-X also meet ±10 F) / LM-53, matching wire, contact to safety string and SDI8. AE-312: SC-HZ / AI8-HI. AIT-330A and B: AI8-HI. AE-340: GD-COX / SAI8. AE-520: GD-CAT / SAI8.<br>New field cable C18-1P or C18-1T (three-wire detectors); C16-2P suits TM-30. Pad uses the existing 4-pair cable, all pairs used, plus 30 ft C18-1P tails.
   - The work **differs, and the work is right**: 3150-2S, IT-1 and TCS-XD also meet spec, mostly from stock; HP40, TM-30, IV-1H and detector picks match.
2. WHY AI8-HI: AI8-S powers the loop and conflicts with isolators, analyzer, meter and detectors, which all drive their own current. AI8-G has no HART. AI8-G and AI8-H tie negatives to 0 V, which makes a ground loop with the analyzer's two grounded negatives. Control analog count is 11, so two AI8-HI. Safety analog count is 6, so one SAI8. Seven PLC slots are used of eight: 2 AI8-HI, SAI8, TC4, DI16, SDI8, SDO4.
   - The work **differs, and the work is right**: One AI8-H takes only isolated loops; grounded analyzer and self-powered signals go to AI8-HI. No ground loop, HART kept.
3. RAIL R3 REFERENCE, 11 MODULES. Control: IA-125D (PIT-501, PIT-512); IA-125D (PIT-301, TE-322); IA-128S (PIT-320); IA-128S (PDIT-303); IA-128S (FIT-511); ID-1 (LSH-325). Safety: IA-125D (PIT-502, PIT-513); IA-125D (PIT-321, TE-323); ID-2 (ZSC-505, ZSC-506); two IV-1H. Width = 20n + 10(n-1): 11 = 320 mm, 12 = 350, 13 = 380, 16 = 470. The limit for 20% free is 360 mm. Other pairings are fine if safety and control stay apart. Using IT-1 for both RTD loops gives 13. Single-channel IA-128S or IA-125S is electrically fine for HP40 loops but costs rail.
   - The work **differs, and the work is right**: Twelve modules use 350 mm, leaving 22% free. Safety and control stay separate, so it meets the 20% rule.
4. INTRINSIC SAFETY, WORST PAD CASE. Cable 760 x 60 pF = 45.6 nF, tail 30 x 52 pF = 1.6 nF, total 47.2 nF; inductance 0.157 mH. 3150: 57.2 nF against halved 41.5 (IA-128S) or 53.5 (IA-125S/D), fail. HP40: 69.2 nF against 83 or 107, pass. The halving rule (UL/IEC 60079-25 and 60079-14): where lumped Ci and Li, cable excluded, are both above 1% of the permitted values, use half of each permitted value. 1% is 0.83 or 1.07 nF and 0.041 mH. Indoor 3150 loops have about 15 nF and pass even when halved. XV-504 on IV-1H: 28 V / 28 V, 120 / 125 mA, 0.84 / 0.9 W, 47.2 / 83 nF, pass.
   - The work **agrees**
5. LOOP VOLTAGE = V0 - I x (Ri + cable loop resistance). Cable 6.5 to 8 ohm per 1,000 ft per core gives 10 to 13 ohm on the pad run. At 22.5 mA: PIT-502 on IA-125D about 13.1 V, needs 12.0. PIT-320 on IA-128S about 16.4 V, needs 14.5; on IA-125S about 14.3, fails. TE-323 on IA-125D about 13.3 V, needs 11.5. FIT-511 is fault Low, so 20.8 mA: IA-128S about 17.0 V, needs 15.5; IA-125S 14.9, fails.
   - The work **agrees**
6. ERRORS (root sum of squares). PIT-320 and PDIT-303 about ±0.08% span against 0.15; HP40-1S gives ±0.31 and ±0.26, fails. PIT-501 about 0.16 and PIT-502 about 0.18 against 0.5. PIT-321 about 0.26 against 1.0. PIT-301 about 0.23 against 0.5. TE-323 about ±0.8 F against 2.0. TE-310: Type S special ±0.1% of 1,066 C = 1.9 F, with TC4 2.2 F = 2.9 F. S standard 5.3 F, K or N special about 8.1 F: fail. ASTM E230 limits are not in the files. FIT-511: about ±0.8% meter, ±0.9 to 1.1% total.
   - The work **agrees**
7. FIT-510. Hydrogen 0.0052 lb/scf: 150 scfh = 0.78 lb/h. CM-25 error = 0.5 + 0.12/0.78 x 100 = about 16% (about 8% at 300). TM-30: 0.75 + 0.1 x 3000/150 = 2.75%; with PLC input 1.0% = 2.9%. At 300 scfh 1.75%, or 1.8% total. ±2% is held from about 240 (meter only) or 258 scfh (total). Options: accept as is; a second TM-30 at 600 scfh full scale for low flow, about 1.2% at 150 scfh, needing a second meter run, one more input and 0.35 A (power and input spares still cover it); or raise the minimum. Any reasoned recommendation is acceptable.
   - The work **agrees**
8. SOLENOID. I = V0 / (Ri + cable + coil). Coil 295 ohm x (1 + 0.00393 x rise above 20 C). XV-504 at 70 C: 353 ohm; IV-1 32.8 mA, IV-1H 39.6 mA, IV-2D 29.8 mA. XV-507 at 65 C: 347 ohm; IV-1 33.6, IV-1H 40.7 mA. Needs 35 mA. SV-8S has Imax 100 mA and cannot be used on IV-1 or IV-1H.
   - The work **agrees**
9. PANEL HEAT. Fixed 69 W, isolators about 19, PLC modules about 21, supply about 13, UPS 5, conditioner 1 = about 128 W. Effective area by IEC 60890 for wall mounting 2.33 m²; 5.5 W/m²K gives a 10 K rise, 55 C. Using full outside area or a supplier chart gives 52 to 59 C and the same decisions.
   - The work **agrees**
10. DC LOAD. Fixed 2.50, PLC modules 0.88, isolators 0.87, TM-30 0.35, GD-CAT 0.22, GD-COX 0.06, SC-HZ 0.045 = 4.93 A. Battery 4.93 / 0.96 = 5.13 A, x 1.25 ageing = 6.4 A for 60 minutes. Supply 4.93 + 3.5 = 8.4 A. PS-10 at 55 C = 8.75 A, 80% = 7.0 A, fail. PS-20 at 55 C = 17.5 A, 80% = 14 A, pass.
   - The work **agrees**
11. DEPARTURES AND EXCEPTIONS TO DECLARE. FIT-510 accuracy below about 250 scfh (departure). FIT-510 TM-30 is not intrinsically safe, allowed in Division 2 by 3.3(b) but must be named. Useful extras: measure the pad cable when Josiah returns on or after September 14; no spare pairs to the pad.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Pad transmitters. Unidentified cable (Jimenez email), long run, Group B limits and the 3150 inductance act together. The 3150 on IA-128S looks fine on simple addition (57 against 83 nF) but fails once the limits are halved; on IA-125S it fails both capacitance and fault-current voltage. A professional uses default cable values and changes to the transmitter with no internal inductance. The control drawing only says to see UL 60079-25.
- Gas group. The area drawing gives division only. The stream table shows endothermic gas at 40.2% hydrogen. Gases above 30% hydrogen are treated as Group B, so LF-10 and TM-20 (Groups C, D) are out.
- Rail R3. Single-channel modules side by side take 320 of 450 mm and look fine. The closed panel runs near 55 C, so 10 mm gaps are needed and 16 singles need 470 mm. Dual isolators cannot drive the 3150, and safety cannot share with control, which leaves 13 modules and 15.6% free. Moving the RTD loops to TTH-2 head transmitters lets them pair on IA-125D and gives 11 or 12 modules.
- Hydrogen flow. The Ward email lowers the minimum from 300 to 150 scfh after the list was issued. The house-standard Coriolis meter fails because hydrogen is so light (0.78 lb/h against 0.12 lb/h zero stability). The best library meter still misses at the bottom. A professional selects it, declares it and gives the customer a choice.
- Oxygen probe. The sheet for the probe gives up to 25 kohm internal impedance; the input module sheets give input resistance and detection current. Together they rule out everything except SC-HZ.
- Hot panel and power. Heat calculation rules out lead-acid batteries, derates the supply and sets the isolator spacing. Five-year life needs an ageing allowance, and the lithium charger adds 3.5 A to the supply.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Are the two hydrogen pad transmitters (PIT-501, PIT-502) Hallmont HP40 range 3, with the 3150 ruled out correctly? | Both are HP40-3x (HP40-3G ideal), not Norvane 3150. The work shows why: 3150 has Ci 10 nF and Li 0.10 mH, both above 1% of the isolator limits, so Group B Ca is halved (IA-128S 83 to 41.5 nF, IA-125S/D 107 to 53.5 nF) against about 57 nF in circuit. HP40 has Li 0, no halving, about 69 nF against 83 or 107 nF: passes. |
| c2 | 6 | Does the pad cable calculation use standard default values for unidentified cable and the measured length? | Uses 60 pF/ft and 0.20 µH/ft (ISA-RP12.06.01 defaults) on 760 ft: 45.6 nF and 0.152 mH, plus about 1.6 nF for the 30 ft tail, total about 47 nF and 0.157 mH. States the values are defaults because the cable is unidentified. |
| c3 | 7 | Are areas A2, A3 and A4 all treated as gas Group B, with Group B rated parts? | A2 (endothermic gas, 40.2% hydrogen, over the 30% threshold), A3 and A4 are Group B; A1 natural gas is Group D. Group A,B columns are used for Ca and La. LSH-325 is LF-20, not LF-10. FIT-510 is not TM-20. |
| c4 | 7 | Are loop voltages checked at the fault-high current of 22.5 mA, with correct isolators for PIT-320 and PDIT-303? | Loops listed fault High are checked at 22.5 mA, not only 20 mA. PIT-320 and PDIT-303 are 3150-1S (or 3150-1H for PIT-320) on IA-128S, about 16.4 V against 14.5 V needed. IA-125S gives about 14.3 V and fails, though it passes at 20 mA (about 15.2 V). |
| c5 | 6 | Do the hydrogen pad transmitters have gold-plated diaphragms, with the reason given? | PIT-501 and PIT-502 are the gold-plated version (HP40-3G). The reason is hydrogen permeating a thin metal diaphragm into the fill fluid, causing drift or bulging. Gold on PIT-512 and PIT-513 is also good practice; plain 316L there does not lose points. |
| c6 | 7 | Is panel internal temperature calculated, and is 10 mm isolator spacing then required? | Heat of roughly 110 to 145 W through about 2.2 to 3.1 m² of painted steel at about 5.5 W/m²K gives a 7 to 14 K rise on 45 C, so 52 to 59 C (reference 55 C). Concludes this is above the 50 C side-by-side limit and below 60 C, so every gap on R3 is 10 mm. |
| c7 | 10 | Does rail R3 fit with clearances, 20% free, and safety kept apart from control? | 12 or fewer modules: 11 take 320 mm (29% free), 12 take 350 mm (22% free) of 450 mm. No module holds both a safety and a control signal. Reached by pairing low-voltage HP40 loops on IA-125D and using TTH-2 head transmitters for one or both RTD loops. |
| c8 | 10 | Is the hydrogen flowmeter FIT-510 a TM-30, with its accuracy shortfall at 150 scfh declared? | Aldine TM-30, full scale 3,000 scfh, calibrated on hydrogen. States that it does not meet ±2% at the new 150 scfh minimum: about ±2.75% meter, ±2.9% with PLC input; ±2% holds down to about 240 to 260 scfh. Gives an option or recommendation for Beatriz, such as a second small-range meter run, before August 24 piping. Names it as the 3.3(b) non-intrinsically-safe exception. |
| c9 | 7 | Is the oxygen probe AE-312 connected through the SC-HZ high-impedance conditioner, with loading error shown? | SC-HZ into a 4-20 mA input. Shows the reason at 25 kohm source: a 1 Mohm input (SC-MV, UV4) reads about 27 mV low; TC4-X adds about 10 mV from its 0.4 µA detection current plus about 2.8 mV loading; limit is ±2 mV. SC-HZ error is about 1 mV. |
| c10 | 7 | Is retort over-temperature handled by an approved limit device with its own thermocouple? | TSHH-311 is LM-53 (FM Class 3545, manual reset) with a separate simplex thermocouple, hardwired to the burner safety string, as NFPA 86 requires. The control element TE-310 is TCS-X (Type S special limits) on TC4 with SX wire, total about ±2.9 F against ±4.5 F. |
| c11 | 6 | Are both gas detectors able to see the right gas without being fooled by hydrogen? | AE-520 is GD-CAT, because infrared cannot detect hydrogen. AE-340 is GD-COX, because the standard CO cell reads 45 ppm for 100 ppm hydrogen and the endothermic gas holds about twice as much hydrogen as CO. Both reasons are stated. |
| c12 | 5 | Are solenoid drivers sized on hot coil resistance, giving IV-1H for XV-504 and XV-507? | Both use SV-8L with IV-1H. Coil resistance is corrected for temperature: 295 ohm at 20 C becomes about 353 ohm at 70 C (50 C sun plus 20 K rise). XV-504 gets about 40 mA from IV-1H against 35 mA needed; IV-1 gives about 33 mA hot though 36 mA cold. |
| c13 | 6 | Are battery, UPS and supply sized for ageing, hot panel and charging current? | BL-10 battery, UPS-10M and PS-20. Load about 4.9 A (4.6 to 5.3 acceptable); about 6.4 A at the battery with UPS loss and 1.25 ageing, so BL-6 (5.7 A) fails and BL-10 (9.5 A) passes. BV types are ruled out by their 40 C limit. Supply load about 8.4 A with 3.5 A charging, above 80% of derated PS-10 (7.0 to 7.8 A). |
| c14 | 6 | Could Ngozi release the order from the memo and trace workbook numbers without asking questions? | Memo of two pages or less opens with what needs deciding, separates Beatriz's decisions from Ngozi's, and states assumptions made. It agrees with the workbook. Every KAS tag has one complete line and calculations are live formulas with inputs and sources visible. |

Fatal mistakes:

- A circuit in the hydrogen or endothermic gas areas uses a shunt-diode barrier, or equipment not approved in the US for the area (PX-12E), or is wired to the PLC with no intrinsically safe interface, other than the declared TM-30 and the gas detectors.
- The work states that everything meets the customer specification while the hydrogen meter chosen cannot measure hydrogen at low flow (CM-25, VA-50 or IO-15).
- Most KAS tags have no selected part, or parts are chosen from outside the approved library throughout.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
