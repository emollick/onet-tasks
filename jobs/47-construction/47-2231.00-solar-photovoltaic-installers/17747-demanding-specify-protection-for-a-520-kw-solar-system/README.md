# Specify protection for a 520 kW solar system

[All jobs](../../../README.md) › [Construction](../../README.md) › [Solar Photovoltaic Installers](../README.md) › demanding assignment for O\*NET task 17747

> **O\*NET task:** Determine appropriate sizes, ratings, and locations for all system overcurrent devices, disconnect devices, grounding equipment, and surge suppression equipment.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose and locate every breaker, fuse, disconnect, ground conductor and surge device for a rooftop and canopy solar system at a Boston wastewater plant. |
|:---|:---|
| Employer (invented) | Shawmut Bay Water Reclamation Authority, Boston, MA |
| To hand over | Excel protection schedule with calculations, one-sheet PDF one-line diagram, and PDF memo of up to two pages |
| Time a person needs from scratch | **36 hours** (three estimates: 34, 36, 38) |
| Left for a person after the AI | **12 minutes**, so 99.4% of a person's time is saved (three judges: 10 minutes, 12 minutes, 12 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Astrid Lockhart, Superintendent, Energy Construction  
> **To:** Keoni Walker, Lead PV Installer  
> **Cc:** Raymond Murray  
> **Date:** Monday, April 13, 2026, 6:50 AM  
> **Subject:** PV-26 Tenean Point: protection package, due Friday noon
>
> Keoni,
>
> I need the protection package for PV-26. Cover every overcurrent device, disconnect, grounding and bonding conductor, and surge device from the string terminals to SWBD-D, including anything in SWBD-D that has to change because we are landing there. Rev 4 of the basis of design says what is fixed and what is still open. Work inside that.
>
> Send me three files.
>
> 1. **PV26_protection_schedule.xlsx.** One line per device, tagged, with catalog number, rating, voltage, interrupting or short-circuit rating, settings where there are any, quantity, and exact location. Do the same for each grounding and bonding conductor: size, from, to. Put the calculations on their own sheets with live formulas, so Ray can follow each rating back to its source. Cite the code section for each.
>
> 2. **PV26_protection_one-line.pdf.** One 11 x 17 sheet. Every tag on the schedule appears on it, with rating and location. It goes to Harborline and to the wiring inspector, so it must read cleanly when printed.
>
> 3. **PV26_protection_memo.pdf.** Two pages at most, addressed to Ray. State what you decided where there was a real choice, what it costs us, and what you need from anyone else before we build. If you are not following something one of us told you, say so and say why. Ray stamps this, so he should not have to dig for anything.
>
> Nathan places the order from your schedule on Friday afternoon. Returns on this gear run 25 percent and the long items are already eight weeks out, so a device that is close is no use to me. I do not want "verify in field" or "per manufacturer" where the file gives you enough to settle it. If an item truly cannot be settled from what you have, list it once, with the name of the person who has to settle it.
>
> Everything you need is in the PV-26 folder. Use the approved device list for all catalog numbers.
>
> Astrid

Files that came with it ([all of them as text](inputs-as-text.md)):

- [E-600\_series\_drawings.pdf](inputs/E-600_series_drawings.pdf) · PDF, 12 KB
- [Harborline\_HE-DG-25-3391\_conditions.pdf](inputs/Harborline_HE-DG-25-3391_conditions.pdf) · PDF, 3 KB
- [MWO\_log\_area\_D.csv](inputs/MWO_log_area_D.csv) · CSV table, 13 KB
- [PV26\_basis\_of\_design\_rev4.docx](inputs/PV26_basis_of_design_rev4.docx) · Word document, 38 KB
- [PV26\_conductor\_schedule.xlsx](inputs/PV26_conductor_schedule.xlsx) · Excel workbook, 7 KB
- [PV26\_location\_register.xlsx](inputs/PV26_location_register.xlsx) · Excel workbook, 8 KB
- [PV26\_string\_map.csv](inputs/PV26_string_map.csv) · CSV table, 3 KB
- [PV26\_vendor\_data\_book.pdf](inputs/PV26_vendor_data_book.pdf) · PDF, 13 KB
- [RE\_SWBD-D\_cells\_lightning\_and\_data.eml](inputs/RE_SWBD-D_cells_lightning_and_data.eml) · email, 2 KB
- [RE\_canopy\_inverters\_and\_PVP-1\_main.eml](inputs/RE_canopy_inverters_and_PVP-1_main.eml) · email, 2 KB
- [SBWRA\_approved\_devices.xlsx](inputs/SBWRA_approved_devices.xlsx) · Excel workbook, 14 KB
- [SWBD-D\_cells\_and\_loads.xlsx](inputs/SWBD-D_cells_and_loads.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PV26\_protection\_memo.pdf](output/PV26_protection_memo.pdf) · PDF, 9 KB
- [PV26\_protection\_one-line.pdf](output/PV26_protection_one-line.pdf) · PDF, 15 KB
- [PV26\_protection\_schedule.xlsx](output/PV26_protection_schedule.xlsx) · Excel workbook, 76 KB

PV26\_protection\_memo.pdf (the first 1 of 2 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="PV26_protection_memo.pdf, page 1" width="300"></a>

PV26\_protection\_one-line.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="PV26_protection_one-line.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Astrid,
>
> The PV-26 protection package is ready: the schedule, the one-line and a two-page memo to Ray. The order is **\$34,810 to buy and \$8,231 from stores**. Grounding copper and lugs are extra, because the approved list does not price them. The feeder disconnect is the longest item at 8 weeks, so June 12 if ordered Friday.
>
> **Where I did not follow what we were told**
> - **Ray, 52-M and cell 2:** 52-M has to come down from 2,500 A to 2,250 A, and our breaker can only go in cell 10. The combined heat and power unit (CHP-1) counts as a source on that bus too. The new setting leaves 560 A over the plant's peak.
> - **Ray, SPD-D1:** The unit in cell 8 is the wrong type for that board. The log shows it failing after each long ground fault, not after lightning. The schedule replaces it.
> - **Anthony, stores 1000 A main:** It is too large for the 760 A wire on PVP-1. I used a 700 A, 100 percent rated breaker. This costs no time, because the disconnect takes longer.
> - **Anthony and Corvane, canopy strings:** The 30 A fuses are too small once light on the back of the panels is counted. I went to two strings per input with solid links. That uses the input Anthony wanted kept open.
> - **Roof layout, combiner CB-3:** It moves 10 ft, because it was inside the gas envelope of a roof vent.
>
> **Before Nathan orders on Friday**
> 1. Ray has to stamp the package. No code book was in the folder, so he should check the code sections and table values against his own.
> 2. Anthony has to confirm 42 in of clear space in front of the disconnect on the TX-PV platform (L2).
> 3. Nathan needs part numbers for lugs and padlock attachments on the two large breakers and the disconnect. They are not on the approved list.
> 4. The disconnect and the cell 10 breaker must be bought as a pair. The disconnect's short-circuit rating depends on that breaker.
>
> The rest of the open items are in the memo, each with a name. One needs Ray's ruling: the neutral already cut for the two canopy circuits may be a size small.
>
> The memo goes out under Keoni's name, and the drawing shows him as drafter. The checked-by and stamp spaces are blank.
>
> Files are in output/:
> - PV26_protection_schedule.xlsx
> - PV26_protection_one-line.pdf
> - PV26_protection_memo.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The equipment choices, calculations, drawing and memo are sound and ready for the engineer. But purchasing orders from this list, and it leaves out locking parts for four breakers that must lock open for safe servicing.
  - Add padlock attachments for the four 175 A inverter breakers (52-AC-1 to 52-AC-4) to the order note, memo item 3 and covering message, so purchasing gets them too. (10 minutes)
- **12 minutes** (counts). The equipment choices, ratings and drawing are sound and ready for the engineer's review. But the order asks for too few padlock attachments, so four inverter shut-off breakers could arrive unable to be locked off.
  - Add padlock attachments for the four 175 A inverter shut-off breakers, naming each, to the order note, memo item 3 and covering message, so Nathan sources them too. (12 minutes)
- **12 minutes**. The equipment choices, ratings, drawing and memo are sound and can go to the engineer. But purchasing would miss the locking parts for four breakers that serve as inverter shut-offs, which the design says must lock open.
  - Add padlock attachments for the four 175 A inverter breakers, 52-AC-1 to 52-AC-4, to the order note, memo item 3 and message, so purchasing gets part numbers for them too. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The order note and message seek padlock attachments only for the two large breakers and the main disconnect. The four 175 A breakers that serve as inverter shut-offs must also lock open, so they need attachments and should be named. *(missing)*

The verdict: A thorough, well-reasoned package: the equipment choices, settings, grounding sizes and costs check out against the files, and departures from advice are explained. One gap: the ordering note leaves four inverter breakers off the list of items needing padlock attachments.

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
| What it does best | It overrules bad advice from colleagues and the vendor with clear arithmetic, and every device chosen traces back to live calculations. | It catches the hidden traps, such as main breaker setting, cell 10, wrong surge unit and undersized canopy fuses, and backs each with traceable calculations. | It catches the costly traps, such as the main breaker setting, wrong surge unit, undersized canopy fuses and vent clearance, and backs each with live calculations. |
| What holds it back | The order notes leave out padlock attachments for the four 175 A breakers that also serve as inverter shut-offs. | The order note leaves out padlock attachments for the four 175 A breakers that serve as inverter shut-offs, so those parts could be missed. | The order note leaves the four 175 A inverter breakers out of the padlock attachments, though they serve as shut-offs that must lock open. |
| Why this grade | It catches nearly every trap in the folder: main breaker setting, wrong surge unit, undersized canopy fuses and combiner in a gas zone. The order list is priced and usable. The missed padlock parts are a cheap, easy fix. | The equipment choices are right, priced and orderable, and it politely overrules bad advice with clear reasons. The missed lock attachments are cheap add-ons, fixed with one line. Most experienced people would miss at least one bigger trap. | Every major device choice is sound, traceable and priced, and bad advice is politely overruled with reasons. The missing padlock parts are a small, cheap addition that does not change the order's main items. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Workbook recalculated in LibreOffice: every formula cell matches its saved value
- String voltage and fuse sizing reworked: 996 V roof and 972 V canopy at -18 C; 21.8 A needs a 25 A roof fuse; 31.9 A on the canopy rules out the 30 A holder. Matches
- Combiner switches: 209, 209, 226 and 192 A give 250/250/250/200 A. Matches
- SWBD-D duty reworked: 42.9 + 3.4 + 5.0 + 0.8 = 52.0 kA, so 65 kA and full 480 V rating are needed. Only K08PX-TE passes
- 705.12(B)(2) bus check: 2,250 + 825 + 470 = 3,545 A against 3,600 A. Cell 2 fails. 560 A margin is right
- PVP-1 main: 660 A continuous on 760 A transformer secondary wire gives a 700 A, 100 % rated breaker. Right
- Disconnect locations L1 to L6 checked for flood level, handle height, access and gas envelope: only L2 passes
- CB-3 move to (220, 78): 14.1 ft from V-2, inside the 15 ft slack and clear of array R-3 on E-603
- Grounding sizes reworked, including 3/0 for PV-F1 and #4 for AC-5/6, and the 2/0 and 1/0 jumpers. All right
- SPD-D1 failure history traced to the work order log: dates, phases and failed modules match
- Order list prices, stock, lead times, totals (\$34,810 and \$8,231) and dates match the approved list
- All schedule and grounding tags were searched for on the one-line: none missing. Sheet is 11 x 17 and legible
- Memo is two pages, addressed to Ray, with departures and named open items

Inspector 2:

- Recalculated the whole workbook in LibreOffice: every stored value matched and no formula errors.
- DC side: 996.5 V roof and 971.7 V canopy at -18 C, 25 A roof fuses, two canopy strings per MPPT with links, and combiner switch sizes all hold.
- AC side: 175 A and 100 A branch breakers, 700 A 100 % PVP-1 main on 760 A transformer secondary wire, and 800 A cell 10 breaker on PV-F2 all hold. PVP-1 branch sum is 960 A on a 1000 A bus.
- Short-circuit duty: 42.9 + 3.4 + 5.0 + 0.8 = 52.0 kA at SWBD-D. Downstream values agree with R + jX.
- SWBD-D bus rule: 2,250 + 825 + 470 = 3,545 A against 3,600 A. Cell 2 alternative falls to 1,625 A, below the 1,690 A peak. Correct.
- Breaker choice for cell 10: checked every K08 and K10 line on the approved list. Only K08PX-TE passes voltage, kA, duty, backfeed and inrush.
- Disconnect position: L2 is the only one that meets flood level, 79 in handle, Harborline access and gas envelope. Handle is at 59 in and enclosure bottom at El. 20.55.
- CB-3 move: 7.2 ft to 14.1 ft from V-2, 14 ft measured square against 15 ft of slack, clear of array R-3 on E-603.
- Grounding sizes (EGC, SSBJ, SBJ, GEC, upsizing for AC-5/6 and PV-F1) checked against the tables. Correct.
- SPD-D1 failure pattern checked against the maintenance log: phases and dates match.
- Stock, lead time and price for every catalog number match the approved list. Order totals of \$34,810 and \$8,231 and the copper footages add up.
- All 59 strings match the string map except the three canopy moves, which are marked as changed.
- Every schedule and grounding tag appears on the one-line. The sheet is 11 x 17, one page, with no overlapping text. The memo is two pages.
- Lock-open provision checked across the BOD, schedule, order list, memo and message: gap found for the PVP-1 branch breakers.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CURRENTS. Output 4x127 + 2x76 = 660 A; x1.25 = 825 A. Type A: 13.93 A; x1.25 = 17.41; x1.5625 = 21.77. Type B bifacial: 20.41 A; x1.25 = 25.5; x1.5625 = 31.9 (front-only 18.42 gives 28.8). Combiner maximum current: 12 strings 209 A, 13 strings 226 A, 11 strings 192 A; x1.25 again 261, 283, 239 A, within 285 A for 300 kcmil. Cold voltage at -18 C: type A 996 V, type B 970 to 972 V, both under 1000 V, so 1000 Vdc devices. FAULT LEVELS. T-D full load 2,406 A; 2,406 / (0.0521 + 2/500) = 42.9 kA. CHP-1 376 / 0.11 = 3.4 kA. Motors without drives 1,238 A x 4 = 5.0 kA. Total 51.3 kA (up to about 56 with 6 x or with drive-fed motors). At the feeder disconnect about 20.7 kA, PVP-1 about 8.8 kA (17.7 kA if an unlimited source is assumed), canopy inverters about 4 kA. BUS RULE (NEC 705.12(B), 120 % case). 3,000 x 1.2 = 3,600 A. 2,500 + 825 + 470 = 3,795 fails. 2,250 + 825 + 470 = 3,545 passes. Highest main setting allowed is 2,305 A, so 0.90 is the top usable step. From cell 2 the limit is 3,000 A and cannot be met. Adding up all branch breakers instead also exceeds 3,000 A. DEVICES. SWBD-D cell 10: K08PX-TE, 700 or 800 plug. L2: HD800-NF-4X. PVP-1 main: K08NX-TE, 700 plug (K08HX-TE is in stock and also works). INV-1 to INV-4 breakers: J25N-175 (127 x 1.25 = 159 A, and 2/0 copper = 175 A; 200 A is too large for the wire). INV-5 and INV-6 breakers: F12N-100 (95 A). PVP-1 surge breaker: F12N-60. Local AC disconnects at INV-5 and INV-6: HD100-NF-4X on columns C4 and C11. INV-1 is 8 ft from PVP-1 and the others 14, 20 and 26 ft, so local switches or lockable PVP-1 breakers are both acceptable. Inverter DC disconnects are built in. Combiners: 48 PVF10-25 and DCS10-250 (DCS10-200 allowed on CB-4). Canopy: LK-10 links, no fuses. Roof rapid shutdown is started by opening the PVP-1 main or the L2 switch, which removes AC from the inverters; the open canopy is exempt. Ground-fault trip is not required below 1000 A and has no use on the resistance-grounded side. TRANSFORMER. 902 A full load. A primary device of 700 or 800 A is under 125 %, so it protects the transformer. Inrush is about 9,020 A. GROUNDING. 2 x 500 kcmil = 1,000 kcmil: electrode conductor 2/0 (Table 250.66), system bonding jumper 2/0 (Table 250.102(C)(1)), supply-side jumper 1/0 in each conduit. Table 250.122: 800 A 1/0, 300 A #4, 175 A #6, 100 A #8, 25 to 60 A #10. PV-F1: 105,600 x 1.5 = 158,400 cmil, next size 3/0. A worker who argues in writing that PV-F1 is a PV system circuit exempt under 690.45 may use 1/0 and keep the credit. PV-F2 1/0 in each conduit. Array strings #10, or #6 where exposed to damage. CODE. Section numbers are from the 2023 NEC. A wrong sub-paragraph number should not lose points if the rule is stated correctly.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Two grounding systems. E-601 shows a 5 A neutral resistor (NGR-D) on the plant transformer, while TX-PV's wye side will be solidly grounded. Plant-side breakers need a straight 480 V rating and the surge device a 480 V line-to-ground rating. Nothing in the text files says this. The maintenance log supports it: SPD-D1's two unfaulted phases fail after long ground alarms, and short alarms or a lightning strike cause no damage.
- The 660 A output. 125 % gives 825 A and the obvious answer, 1000 A, which the conductors cannot support and which brings ground-fault protection rules. A 100 % rated breaker resolves it. Most will stop at 800 A; because the conductors are transformer secondary conductors, rounding 760 A up to 800 A is barred, so the answer is 700 A.
- Busbar loading. The cell schedule, the CHP-1 rating on E-601 and the PV output must be combined. Only cell 10 plus a lower 52-M setting works. Ray asks for the arithmetic before touching the main, and the professional gives it to him.
- Canopy string fuses. The vendor's 30 A fuse works on the front-only current but not on the bifacial rating. A larger fuse does not fit the holder or the #10 wire. Landing two strings per MPPT removes the need for fuses, at the price of the spare input that the crew wanted for a future, unfunded extension.
- Feeder disconnect position and type. Flood elevation, handle height limit, hazardous area, utility access and continuous-current duty each rule out candidates. L2 with the non-fused switch is left, and its fault rating depends on the breaker chosen at SWBD-D.
- CB-3 as laid out is inside the hazardous envelope of vent V-2. It shows only when coordinates in two sheets of the location register are compared. It has to move within the cable slack.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Devices on the SWBD-D side of TX-PV are voltage-rated for a resistance-grounded 480 V system, with the reason given. | SWBD-D breaker for the PV feeder has a straight 480 V (or 600 V) rating, not a slash 480Y/277 V rating, and the work says why: drawing E-601 shows T-D's neutral grounded through a 55.4 ohm, 5 A resistor (NGR-D), so the bus is not solidly grounded and slash-rated breakers are not allowed there (NEC 240.85). It also recognizes that 480Y/277 V breakers are acceptable in PVP-1, where the transformer's wye side is solidly grounded. |
| c2 | 12 | PVP-1 main breaker is 700 A, 100 % rated, and the transformer-secondary conductor rule is the reason. | Main is an 800 A frame with the 700 A plug, 100 % rated (K08NX-TE; K08HX-TE, K08SX-TE or K08PX-TE also fine). Reasons shown: continuous current is 4x127 + 2x76 = 660 A, which a 100 % rated 700 A breaker may carry; PV-F3 is (2) 500 kcmil = 760 A at 75 C; rounding up to 800 A is not allowed on transformer secondary conductors (NEC 240.21(C)); 1000 A (the shelf breaker K10N) is rejected. |
| c3 | 7 | SWBD-D PV feeder breaker is K08PX-TE, 700 or 800 A, with instantaneous set above transformer inrush. | K08PX-TE with 700 A or 800 A plug: 480 V, 65 kA, 100 % rated, LSI, not marked LINE/LOAD so it may be backfed. Instantaneous pickup is above TX-PV inrush of about 9,020 A (10 x 902 A): at least 13 x with the 700 A plug or 11.5 x with the 800 A plug, and below the roughly 20 kA fault level at the transformer. |
| c4 | 10 | PV lands in cell 10 and main breaker 52-M is turned down to 2,250 A, with CHP-1 counted. | Cell 10 (opposite end from the main), not cell 2. Arithmetic shown: 125 % x 660 = 825 A PV, plus 125 % x 376 = 470 A CHP-1; with the main at 2,500 A the total is about 3,795 A, over 120 % of the 3,000 A bus (3,600 A). Main long-time setting reduced to 0.90 = 2,250 A, total about 3,545 A. Margin over the 1,690 A peak stated (560 A, about 33 %). 0.85 or 0.80 accepted if margin is shown. |
| c5 | 6 | Fault level at SWBD-D includes utility, CHP-1 and motor contribution and comes out above 50 kA. | Calculated duty at SWBD-D of about 51 kA (accept 50 to 56): utility through T-D about 42.9 kA (500 MVA, 5.21 %), CHP-1 about 3.4 kA, motors about 5 kA or more. Also states a duty at PVP-1, about 9 kA (accept 8 to 18 kA), and at the feeder disconnect, about 21 kA (accept 18 to 52 kA if conservative). |
| c6 | 10 | Canopy strings are re-landed no more than two per MPPT, with no string fuses, using the bifacial current. | INV-5 strings land 2/2/2 and INV-6 strings 2/2/1 on MPPT A/B/C. The 30 A fuses shipped in the units are replaced with solid links (LK-10). Shows why: bifacial short-circuit current 20.41 A x 1.56 = 31.9 A, above the 30 A fuse, holder and #10 wire limits; with two strings the other string can feed back only 25.5 A, below the module's 35 A limit, so no fuse is needed (NEC 690.9(A)). Says the spare MPPT C is given up and the vendor's 30 A advice is not followed. |
| c7 | 7 | Roof combiners have 25 A string fuses and DC disconnects large enough for each combiner. | 25 A gPV fuses, PVF10-25, 48 in total (13.93 x 1.5625 = 21.8 A, and 25 A is also the module maximum), with the 60 C check shown: 25 x 0.87 = 21.75 A against 17.4 A. Load-break DCS10-250 (or 400) on CB-1, CB-2 and CB-3, whose currents are 209, 209 and 226 A. CB-4 at 192 A may have 200 A or more. No fuse is needed in the DC feeders. |
| c8 | 7 | SPD-D1 at SWBD-D is found to be the wrong type and replaced with a 480 V three-wire unit. | Replaces SPD-480Y-160 with SPD-480D-160 (550 V line-to-ground) at cell 8 on its 60 A fused switch. Ties the three failures (August 2022, November 2023, July 2025) to long ground alarms just before them: the two healthy phases rise to 480 V to ground, above the unit's 320 V rating. Does not accept the lightning explanation or stock the spares. |
| c9 | 6 | Remaining surge devices cover roof combiners, CVX-100 DC inputs, PVP-1 and the copper data runs. | All four: (1) type 1 DC units, SPD-DC10-T1, in CB-1 to CB-4, because the racking is bonded to the lightning system; (2) SPD-DC10-T2 at the DC inputs of INV-1 to INV-4, because the NS units came without modules and the runs are 110 to 250 ft; (3) SPD-480Y-160 at PVP-1 on a 60 A breaker; (4) data protectors at both ends of RS-485 loop 1 and the WS-1 roof circuit. |
| c10 | 7 | Feeder disconnect is an 800 A non-fused visible-blade switch, stainless, at position L2. | HD800-NF-4X at L2, serving as utility disconnect and transformer disconnect. Position reasons: at L1 the box must sit 4.7 ft up to clear flood El. 20.5, putting the handle about 100 in high against the 79 in limit (NEC 404.8(A)); L4 is inside the 15 ft gas hazard envelope; L3, L5 and L6 are locked. At L2 the handle is about 58 in high. Device reasons: the fusible 800 A switch carries only 640 A continuously; the 65 kA rating depends on the K08P, K08PX or K08SX breaker upstream. |
| c11 | 4 | Combiner CB-3 is moved out of the hazardous area around roof vent V-2. | Notes that CB-3 at (228, 84) is about 7.2 ft from V-2 at (234, 80), inside the 10 ft Class I Division 2 envelope, where fuses and a switch in an ordinary enclosure are not allowed. Gives a new position more than 10 ft from V-2 and no more than 15 ft from the old one, for example (222, 84). |
| c12 | 8 | Grounding and bonding conductor sizes are right for the transformer, feeders, branch circuits and canopy. | At least seven of these eight, all copper: (1) TX-PV grounding electrode conductor 2/0, to the building ring; (2) X0 system bonding jumper 2/0, made at one point only, transformer or PVP-1; (3) PV-F3 supply-side bonding jumper 1/0 in each conduit (one 2/0 or larger in each also fine); (4) PV-F1 ground 3/0 in each conduit, scaled up from 1/0 because the feeder went from 500 to 750 kcmil (4/0 accepted if worked from a 400 kcmil base); (5) DC-1 to DC-4 #4; (6) AC-1 to AC-4 #6; (7) AC-5 and AC-6 #8 citing the PV exemption in 690.45, or #4 if scaled up; (8) canopy pier rebar electrode connected with #4. |
| c13 | 4 | The one-line prints as a clean single sheet and agrees with the schedule. | One 11 x 17 sheet with no overlapping or unreadably small text. It shows the path from strings to SWBD-D, every device with tag, rating and location, the resistor-grounded and solidly grounded sides marked, and the single neutral-to-ground bond. Five tags picked at random match the schedule in rating and location. |
| c14 | 4 | The memo tells Ray what to approve, what advice was not followed, and what it costs. | Within two pages, names at least four of these with reasons: 52-M setting change (Ray's approval), cell 10 over cell 2, shelf 1000 A breaker not used, Park's 30 A fuses not used and MPPT C given up, SPD-D1 type changed, CB-3 moved. Gives cost or lead time for the long items (HD800-NF-4X 8 weeks, \$11,400; K08PX-TE 7 weeks, \$8,110). |

Fatal mistakes:

- PVP-1 main or SWBD-D feeder breaker rated above 800 A on the conductors already bought, leaving them without proper overcurrent protection.
- Array string fuses rated above the module's maximum (25 A type A, 35 A type B).
- No disconnect that gives the utility a visible break, so the system cannot be connected.
- The neutral of SWBD-D is solidly grounded, or inverters are connected to SWBD-D without TX-PV, to make the devices fit.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
