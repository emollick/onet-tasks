# Determine material and equipment for a receiver build

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electronics Engineers, Except Computer](../README.md) › demanding assignment for O\*NET task 20493

> **O\*NET task:** Determine project material or equipment needs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out every part, tool and piece of test equipment needed to build, test and ship 24 geophysical receivers by a fixed date. |
|:---|:---|
| Employer (invented) | Rillito Geophysical Instruments, LLC, Tucson, AZ |
| To hand over | Excel requirements workbook and two-page Word memo |
| Time a person needs from scratch | **24 hours** (three estimates: 24, 24, 24) |
| Left for a person after the AI | **30 minutes**, so 97.9% of a person's time is saved (three judges: 27 minutes, 30 minutes, 30 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kathryn Smith <ksmith@rillitogeophysical.com>  
> **To:** Brandon Estrada <bestrada@rillitogeophysical.com>  
> **Date:** Thursday, April 16, 2026, 11:20 AM  
> **Subject:** What we need for the Tres Alamos R8 build
>
> Hi Brandon,
>
> We got the Tres Alamos order! 24 R8 receivers plus spares, ready to collect Friday, June 26. It's our biggest R8 job so far and I'm so glad you're the one working out what we need for it.
>
> Opal and I sit down Monday morning, and she places the orders Tuesday, April 21. By then I need to know everything it takes to build, test and ship this order: parts, boards, build tooling, test gear, cables, calibrations, all of it. For each item, how many we need, what we can really use from what we have, how many to get, which offer to take, and the date it has to be here.
>
> Opal has a list of short lines where the distributors suggested something else. Sven is on leave until May, so please make the engineering call on each of those. If a call changes something else we need, carry it through.
>
> Please send me two things:
>
> 1. An Excel workbook with the full requirements list. Opal will order straight from it, so every line has to stand on its own.
> 2. A Word memo, two pages at most, that I can take into Monday's meeting. Tell me what you decided and why, what I need to approve, the dates that matter, and what could still go wrong.
>
> I don't need a budget, I'm doing that separately. If something isn't settled in the paperwork, make the call, tell me what you assumed, and say who should confirm it. I'm traveling tomorrow and over the weekend, so you won't be able to reach me, and I'd rather have your judgment than a list of questions.
>
> Everything I have is in the folder: the PO, Susan's site letter, the BOM and ECO, Sven's notes, stores, offers, parts data, Old Pueblo's kit guide, the test procedure, the equipment register and Sergio's notes.
>
> Thank you, truly. I know it's a lot for two days.
>
> Kathryn

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ATP-0087\_R8\_acceptance\_test.docx](inputs/ATP-0087_R8_acceptance_test.docx) · Word document, 38 KB
- [ECO-0412\_analog\_board.pdf](inputs/ECO-0412_analog_board.pdf) · PDF, 3 KB
- [EN-0087\_R8\_engineering\_notes.pdf](inputs/EN-0087_R8_engineering_notes.pdf) · PDF, 6 KB
- [Old\_Pueblo\_kit\_guide\_2026.pdf](inputs/Old_Pueblo_kit_guide_2026.pdf) · PDF, 4 KB
- [PO\_TA-26-0311\_Tres\_Alamos.pdf](inputs/PO_TA-26-0311_Tres_Alamos.pdf) · PDF, 3 KB
- [R8\_BOM\_export\_2026-02-10.xlsx](inputs/R8_BOM_export_2026-02-10.xlsx) · Excel workbook, 17 KB
- [email\_Burns\_test\_plan\_2026-04-14.eml](inputs/email_Burns_test_plan_2026-04-14.eml) · email, 2 KB
- [email\_Rivera\_site\_conditions\_2026-04-07.eml](inputs/email_Rivera_site_conditions_2026-04-07.eml) · email, 2 KB
- [offers\_and\_short\_lines\_2026-04-15.xlsx](inputs/offers_and_short_lines_2026-04-15.xlsx) · Excel workbook, 20 KB
- [parts\_data\_extracts.pdf](inputs/parts_data_extracts.pdf) · PDF, 6 KB
- [stores\_on\_hand\_2026-04-15.csv](inputs/stores_on_hand_2026-04-15.csv) · CSV table, 10 KB
- [test\_equipment\_register.xlsx](inputs/test_equipment_register.xlsx) · Excel workbook, 11 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [R8\_Tres\_Alamos\_memo.docx](output/R8_Tres_Alamos_memo.docx) · Word document, 40 KB
- [R8\_Tres\_Alamos\_requirements.xlsx](output/R8_Tres_Alamos_requirements.xlsx) · Excel workbook, 94 KB

R8\_Tres\_Alamos\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="R8_Tres_Alamos_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="R8_Tres_Alamos_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Kathryn,
>
> I've done the requirements workbook and a two-page memo for Monday. We can have all 24 receivers ready on Friday, June 26, with one working day to spare. That needs the op amps ordered first thing Tuesday, April 21, and a second thermal chamber rented. With only our own chamber we would finish July 2.
>
> **What I need you to approve Monday**
> 1. **A new ECO for the part changes.** I turned down five of the eight distributor suggestions and accepted three. The suggested op amp would pass our bench test but fail at the site's 30 kohm electrodes, so we use NV2827-2.
> 2. **The BP-2 battery for all 54 packs.** The new op amp draws more current, and our BP-1 packs would have almost nothing to spare on a -20 C night after a year. BP-2 needs a deeper battery door and ships as full Class 9 dangerous goods.
> 3. **The chamber rental,** four weeks from June 8.
> 4. **Building the four spare analog boards without their ADC.** The right grade is short, so those four are finished in August, inside the PO's 90 days.
> 5. **Two changes to the acceptance test,** a higher supply current limit and a different way to check gain at x64.
>
> **For Opal**
> - **Ordering:** she can order from the "Orders 21 April" tab.
> - **Call on Monday:** before ordering, she should ask Angela Ryan whether Old Pueblo will take our own stock plus one new strip on 21 small parts. If not, the larger quantity is on each of those lines.
> - **No offer on file:** there is nothing for export cartons or Class 9 packaging, so those two lines need quotes. The Old Pueblo assembly job and the hand fitting have no price on file either.
>
> **What worries me most**
> - The new op amp has never been on our board. My noise and power figures are calculated, so Sergio should try it in a pilot unit the day it lands, May 8. If it fails, nothing else arrives in time.
> - We have no spare ADCs beyond Old Pueblo's machine allowance.
>
> **My biggest assumption** is that the site runs on 220 V, 50 Hz with Type L outlets. I took that from the Chilean address because nobody wrote it down. Susan should confirm it by April 24, because the notch filter is soldered in. The other assumptions, and who should confirm each, are in the workbook.
>
> Brandon
>
> Files are in output/:
> - R8_Tres_Alamos_requirements.xlsx
> - R8_Tres_Alamos_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **27 minutes**. The part choices, quantities and dates hold together, and orders can be placed from the list. Two small gaps need filling first: the early trial of the untested chip is not arranged, and some packing is missing.
  - Arrange for eight of the new amplifier chips to reach Sergio on arrival day, note it on the order, and list the 30 kohm test plug the trial needs. (15 minutes)
  - Add packing lines for the 12 chargers, 60 loose plugs and 10 spare circuit boards, so everything due to ship has a box. (12 minutes)
- **30 minutes** (counts). The part choices, quantities and dates hold up against the files, and Opal can order from the workbook. Two short gaps need closing first: the early trial of the untested chip and packing for the smaller items.
  - Change the op amp order so eight reach Sergio the day they land, and list the 30 kohm test resistors he needs for the pilot trial. (15 minutes)
  - Add packing lines for the 12 chargers with cords, the 60 loose plugs and the 10 spare circuit boards, so Opal gets quotes for them too. (15 minutes)
- **30 minutes**. The part choices, quantities, suppliers and dates hold up, and the buyer can order from them. Two gaps need closing first: the early trial of the untested part isn't arranged, and some shipping packaging is missing.
  - Change the op amp order so eight pieces reach Sergio the day they land, and list the 30 kohm test resistors his trial needs. (15 minutes)
  - Add packing lines for the 12 chargers and 60 plugs, which ship on 26 June, and for the 10 spare circuit boards, including anti-static protection. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo relies on testing eight of the untried new op amps in a pilot receiver the day they land. The order sends all 250 to the assembly house, with no instruction to release eight and no 30 kohm test termination listed. *(missing)*

Slips that would do no harm:

1. Packing is listed only for the receivers and loose battery packs. Nothing covers the 12 chargers, the 60 plugs that must ship the same day, or the 10 spare circuit boards, although the request asked for everything needed to ship. *(missing)*
2. The battery order note says to charge 24 packs on Monday 22 June. The workbook's own plan starts the final run that day, so they should be charged by Thursday 18 June, the needed-by date on the same line. *(fact or figure)*

The verdict: A strong, dependable plan: the part choices, quantities, battery change, test gear and dates hold up against the files. Its main gap is that nothing in the orders gets the new amplifier chips to the lab for the early trial the memo relies on.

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
| What it does best | It rejects the op amp that would fail at the site's electrodes, then carries the replacement through to battery, door, test limit, freight and schedule. | It makes the right call on every short part and carries the op amp change through to battery, door, test limit, freight and schedule. | It makes the right engineering call on all eight short parts and carries each through to batteries, doors, test limits, tooling and dates. |
| What holds it back | The pilot test of the untried op amp is not set up in the orders: all 250 go to the assembler, and no 30 kohm termination is listed. | The pilot test of the untried op amp is not set up in the orders: all 250 go to the assembler with no release of eight. | The pilot trial of the untested op amp is not set up in the order: all 250 go to the assembler, with no eight released. |
| Why this grade | Orders can be placed from it, and it catches hidden problems most engineers would partly miss: old stock, battery life, the second chamber, outdated tooling. The gaps, pilot-sample routing and some packing, are fixable with a phone call or note. | Opal can order from it and Kathryn can run Monday's meeting from it. It avoids the costly traps in parts, batteries, old stock and test capacity. The gaps are fixable with a phone call or a short note. | The buyer can order from it line by line, and the hidden traps in parts, stock, battery, tooling and schedule are caught. The gaps, a missing trial instruction and some packing, can be fixed with a phone call. |

<details>
<summary>2 reports that did not hold when checked</summary>

- The quantity in the Order column assumes Old Pueblo will take two pieces per part number: our own lot plus a new strip. Their kit guide allows cut tape only in one piece per part number. The order quantity should be the single-strip figure, with the smaller one as the option if Angela agrees. As written, Opal orders the non-compliant quantity unless she reaches Angela on Monday and then retypes 21 lines from the notes.
  - Dropped: Guide limits cut tape to one piece. Own reel plus one new strip can meet that. Disclosed, checked with Angela before ordering, fallback quantity on every line.
- The order quantity on these lines only tops up our own part lot with a new strip, so Old Pueblo would get two pieces of tape for one part number. The written rule is one piece per part number. The order column should carry the full single-strip quantity, which the workbook gives only in the notes as a fallback.
  - Dropped: Same as report 1. Topping up usable stock with one cut strip is a fair reading, openly flagged, with the larger figure ready on each line.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt every circuit-board need from the BOM, ECO-0412, the -50 notch variant and Old Pueblo's overage table. All 83 part numbers match the workbook.
- Recomputed usable stock (holds, allocations, 36-month date codes). It matches; the only differences are lots deliberately set aside with reasons given.
- Checked each offer line against the offers file for supplier, price, minimum, multiple, availability, lead time and arrival date. No errors.
- Recalculated op amp noise at 30 kohm, bias error, rail load, supply current and night energy (0.35 uV, 203 mA, 41 Wh). The figures agree.
- Recalculated BP-1, BP-1H and BP-2 energy at -20 C, new and aged. The figures agree and the BP-2 choice holds.
- Walked the schedule day by day with both closed days, for one chamber and for two. The 2 July and 26 June results are right, with one day of float.
- Checked DMM-1, DV-1 and DS-9 against the one-quarter rule, and the GPS link budget and port count. Both are correct.
- Checked harness, coax, scan box, IF-2, supply and calibration quantities and latest dates. All are correct.
- Checked the 21 'own lot plus strip' lines against Old Pueblo kit guide section 3. The default order quantities do not meet it.
- Read the memo page images: two pages, legible, and the figures match the workbook.

Inspector 2:

- Rebuilt every Old Pueblo kit quantity from the BOM, ECO-0412, the -50 notch and the extras table: all match the Kit quantities tab
- Checked usable stock (allocations, HOLD lot, 36-month date codes, Rev C boards): matches; the eight over-age lots are correct
- Checked order quantities against shortfall, minimum, multiple and quantity available: all correct
- Recalculated arrival dates with 25 May and 19 June closed: 8 May, 15 May, 19 May, 3 June and 13 August all correct
- Reworked the back-schedule and the two-chamber test plan: kit by 11 May, bench 10 June, final run 23 June, ship 26 June hold; one chamber gives 2 July
- Recalculated op amp noise and DC error at 30 kohm: CA1171-2 about 1.78 uV and 5.4 mV, NV2827-2 0.35 uV; correct
- Recalculated power and battery: 41.0 Wh a night, BP-1 46.4 new and 37.2 at 80%, BP-2 55.7 at 80%; correct
- Checked the TVS, pack capacitor, 22 nF, divider, TCXO, buck and ADC calls against the parts data and PO: sound
- Checked the gain uncertainty budget: DMM-1 alone fails at x64 (0.0159%), with DV-1 it passes (0.0101%); correct
- Checked GPS level (31.5 dB), port current (16.5 mA), and harness, coax, splitter and scan box counts: correct
- Checked calibration dates and latest send-out dates for DMM-1, TC-2 and LT-1: correct
- Compared the memo and message with the workbook: figures and dates agree; the memo is two pages and readable
- Compared the 21 split cut-tape lines with kit guide section 3: the default order quantity does not follow the written rule
- Looked for what the pilot op amp trial and the shipping of each PO line need: gaps found

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. SCHEDULE. Orders April 21 is day 0. Closed May 25 and June 19. Ship June 26. Packing June 25 and 26, so test ends June 24. Final assembly is 5 working days and Old Pueblo is 15.<br>Test time: two benches finish 4 receivers a day, 6 thermal loads of 4 at 2 days each, then a 2 day final run. One chamber: 1 + 12 + 2 = 15 days. Two chambers: 10 days. One bench with any number of chambers: 16 days. A third chamber gains nothing.<br>Two chambers: test June 10 to 24, final assembly June 3 to 9, boards back June 2, Old Pueblo starts May 12, kit on their dock by May 11. One chamber: test starts June 3, assembly May 27, Old Pueblo starts May 5, kit by May 4.<br>Arrivals: op amp NV2827-2 (13 days) May 8; Rev D boards on the 10 day offer May 5 (20 day offer May 19, too late); stencil April 28; probe plate (18 days) May 15, needed by the last four days of the Old Pueblo job, May 28; deep door kit, plugs and scan box (20 days) May 19; BP-2 (30 days) June 3, needed by June 23; chamber (15 days) May 12. Final assembly parts are due June 2. Allow one day either way for a different counting convention, if it is stated.
   - The work **agrees**
2. OP AMP NOISE, 0.1 to 100 Hz, 30 kohm in each leg. Electrode thermal noise 314 nV. Rest of chain 120 nV. CA1171-2: current noise 1.7 pA x 30k x 1.41 x 10 = 721 nV before its low frequency rise, total about 0.80 uV or more, fails. NV2827-2: amplifier about 75 to 90 nV, total about 0.35 uV, passes. TZ5540-2 would be quiet enough but takes only 5.5 V. CA4188-2 passes at about 0.36 uV but arrives in late August. Bias: CA1171-2 50 to 180 nA x 30k = 1.5 to 5.4 mV per leg. With 1 kohm terminations CA1171-2 reads about 0.14 uV and would pass the factory test.
   - The work **agrees**
3. POWER. Load = 1.30 + (0.60 + 16 x current x 10 V) / 0.82. Original part 2.38 W, 165 mA. NV2827-2 2.93 W typical, 203 mA; 3.05 W maximum, 212 mA. The +/-5 V converter carries 1.34 W typical, 1.43 W maximum, within its 1.7 W hot rating. Hours at -20 C, new / aged to 80%: BP-1 15.9 / 12.7; BP-1H 15.7 / 12.6; BP-2 23.8 / 19.0. With the original op amp BP-1 would have lasted 15.6 h aged. Packs: 24 + 24 + 6 = 54. BP-2 is 112 Wh, over the 100 Wh line for the simpler air transport rules. The six spare packs may be ordered later.
   - The work **agrees**
4. ADC. 29 - 6 + 15 = 38 usable. Full need is 52 + 2 = 54. 38 + 12 = 50 = 48 + 2. Later hand fitting: 4 + 1 extra = 5; factory minimum 10; August 13, plus 5 days is August 20; limit September 24. Building only 48 boards now and 4 later as a separate run is acceptable if everything is still bought or scheduled. Parts and boards for all 52 should be ordered now in the preferred answer.
   - The work **agrees**
5. GAIN TEST. 100 mV range at 32 mV: 0.0050 + 0.0035 x 100/32 = 0.0159%, 3.1:1. Allowed 0.0125%. Through DV-1 with 3.2 V on the 10 V range: 0.0051% meter plus 0.005% divider = 0.0101% added straight, 5:1, or 0.0071% root sum square, 7:1. The x1 and x8 levels pass directly (about 0.006% and 0.007%). One DMM-1 and one divider can be shared, since gain takes 3 bench hours a day.
   - The work **agrees**
6. TEST CABLES. 2 bench + 8 chamber = 10 receivers connected. TH-210: 5 usable, build 5, using 10 plugs, 10 backshells and 15 m of 620-0310. TH-212: 6 usable, build 4. Coax: 6 on hand, 10 for receivers plus 1 from splitter to FR-1, so buy 5 (4 is acceptable). SB-4: have 1, need 2. Supplies and IF-2 boxes are enough. Plugs: 60 for the customer + 10 for harnesses = 70, less 14 = 56, order 60. GPS level through TE-10: 38 - 5 - 1.5 = about 31 dB, inside 15 to 35; its 200 ohm loads draw 16.5 mA, inside 5 to 30.
   - The work **agrees**
7. SHORT LINES. Reject CA1171-2, DS4132-C and the broker lot, X7R 22 nF, X5R 0805 10 uF, NV6S5. Accept 25 ppm 10.0k (order 300, Q109), 0.28 ppm TCXO (order 20, Q200), CA3320-TR (order 70, Q191).
   - The work **differs, and the work is right**: Same decisions. Orders 400 resistors and 30 oscillators, not 300 and 20, to avoid mixing part types; reason stated.
8. OFFERS THAT ARRIVE AFTER MAY 11 and must not be used for kit parts: 500-0221 Q206, 410-0480 Q194, 410-0412 Q183, 610-0120 Q210, 410-0251 Q173, 420-0032 Q202, 500-0210 Q204, 100-1602 Q115, NV2827-2 Q166. Any other authorized offer that arrives in time is acceptable, including a full reel.
   - The work **agrees**
9. STOCK RULES. Leave out allocated pieces, the HOLD lot of 410-0510, and date codes 2319 and older for parts going to Old Pueblo. Extra pieces are worked out per part number on each assembly.
   - The work **agrees**
10. FULL LIST, need / usable stock / short, with Rev D, the 50 Hz set, NV2827-2 (shown as 410-0211) and BP-2: 100-0000 620/0/620; 100-0221 436/265/171; 100-1001 1060/594/466; 100-1002 2126/1454/672; 100-1002T 362/90/272; 100-1003 620/341/279; 100-1004 466/873/0; 100-1006 436/174/262; 100-1602 258/0/258; 100-2491T 466/194/272; 100-3202 466/0/466; 100-33R0 1142/815/327; 100-4701 362/797/0; 100-4991T 466/120/346; 100-4992T 466/1394/0; 100-49R9 984/768/216; 100-R010 46/8/38; 150-0101 1348/287/1061; 150-0102 674/298/376; 150-0104 852/610/242; 150-0180 206/130/76; 150-0224 436/0/436; 150-1104 4800/3780/1020; 150-1105 1710/802/908; 150-1106 1308/576/732; 150-2226 176/132/44; 150-2506 228/36/192; 150-9470 53/0/53; 200-0601 710/140/570; 200-1000 57/22/35; 200-2R2 57/35/22; 200-9001 31/55/0; 300-0099 425/628/0; 300-0110 348/878/0; 300-0120 135/227/0; 300-0201 128/37/91; 300-0202 102/34/68; 300-0301 109/282/0; 300-0320 98/45/53; 300-0331 72/91/0; 300-0410 436/110/326; 320-0090 421/321/100; 330-0015 46/61/0; 410-0211 213/0/213; 410-0222 213/118/95; 410-0231 213/120/93; 410-0240 57/19/38; 410-0251 57/39/18; 410-0252 57/76/0; 410-0260 109/268/0; 410-0305 54/38/16; 410-0401 28/20/8; 410-0412 28/13/15; 410-0420 28/15/13; 410-0431 28/20/8; 410-0440 28/16/12; 410-0455 31/75/0; 410-0461 62/25/37; 410-0470 88/21/67; 410-0475 31/0/31; 410-0480 57/0/57; 410-0510 28/16/12; 410-0521 57/75/0; 410-0530 31/16/15; 410-0541 28/18/10; 420-0026 28/9/19; 420-0032 28/0/28; 500-0210 28/12/16; 500-0221 28/0/28; 510-0032 24/7/17; 510-0105 24/28/0; 610-0119 53/35/18; 610-0120 53/25/28; 610-0131 53/38/15; 610-0132 53/27/26; 610-0140 27/12/15; 610-0145 27/14/13; 610-0150 54/117/0; 610-0161 27/72/0; 610-0441 53/72/0; 610-0442 70/14/56; 610-0443 70/20/50; 610-0450 4/3/1; 610-0460 24/19/5; 610-0461 4/12/0; 610-0465 24/19/5; 610-0470 24/7/17; 620-0120 24/7/17; 620-0125 48/57/0; 620-0131 24/0/24; 620-0310 15/11/4; 620-0320 12/40/0; 620-0402 12/0/12; 640-0012 27/7/20; 650-0010 24/0/24; 650-0020 24/0/24; 700-0110D 54/0/54; 700-0120B 28/31/0; 700-0130B 28/13/15; 700-0140A 28/30/0; 750-0200 24/19/5; 750-0210 24/19/5; 750-0215 24/28/0; 750-0222 24/38/0; 750-0225 48/38/10; 760-0231 24/0/24; 760-0240 24/14/10; 760-0244 24/25/0; 760-0250 24/0/24; 790-1008 857/979/0; 790-1012 303/86/217; 790-1203 404/0/404; 790-1210 252/384/0; 795-0001 24/0/24; 795-0008 2/3/0; 830-0010 24/7/17; 830-0152 54/0/54; 840-0122 12/0/12. The ADC line shows the full need of 54.
   - The work **differs, and the work is right**: All needs match. Four lines deliberately leave old-type stock for service, so shortages are larger; ADC is split in two.

</details>

<details>
<summary>Complications built into the files</summary>

- Op amp substitute (short lines sheet, parts data, site letter, EN-0087). The distributor part has the lowest voltage noise, but the electrodes are 30 kohm each, so current noise dominates. The test procedure uses 1 kohm terminations and would not catch it. A professional adds up voltage, current and thermal noise at the real source resistance.
- Op amp to battery to door to test limit (parts data, EN-0087, site letter, ATP-0087). The one op amp that works draws more current. That pushes the standard pack below 14 h at -20 C once aged, forces BP-2 and a different door kit, makes the stock packs useless for this order and breaks the 190 mA test limit. New-pack arithmetic passes, at about 15.9 h, so ageing has to be brought in from experience and from the 12 month condition in the purchase order.
- Survey site in Chile (purchase order condition 5, EN-0087 section 4, stores). Nothing says 50 Hz or 220 V. A professional knows the grid there, fits the 50 Hz notch, and orders universal chargers and Type L cords. Stock is full of the 60 Hz and 120 V items.
- ADC shortage (stores, offers, kit guide, purchase order conditions 1, 2 and 4). Not enough good parts exist for all 52 boards. The receivers cannot be late but the spares can, so the four spare boards wait for factory parts.
- Chamber count and material lead time (ATP-0087, Sergio's email, kit guide, offers, lab services). With one chamber the test is so long that the kit is due before the op amp can arrive. A second chamber buys the week back. It also raises the number of harnesses, scan boxes and GPS outputs.
- Test gear requests (Sergio's email, register, test gear offers). The GPS repeater needs a licence, the calibrator is not needed because an owned divider fixes the accuracy problem, and three calibrations run out at the wrong time.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Preamp op amp: is the suggested CA1171-2 rejected for the right reason and NV2827-2 chosen? | Rejects CA1171-2 because its current noise and bias current act on the 30 kohm electrodes, with a figure: about 0.7 uV rms from current noise alone, or about 0.8 uV total or more, against a 0.50 uV limit (or bias error 1.5 to 5.4 mV per leg against 1 mV). Chooses NV2827-2 (about 0.35 uV total) from offer Q165, 250 pieces. Also rules out TZ5540-2 (5.5 V maximum supply on 10 V rails) and CA4188-2 (90 working days). |
| c2 | 10 | Battery: does the list change to pack BP-2 because the new op amp uses more power? | Recalculates load at about 2.9 W (2.93 typical, 3.05 maximum) and shows BP-1 misses 14 h at -20 C once aged to 80% (about 12 to 13 h). Orders 54 BP-2 packs (24 fitted, 24 exchange, 6 spare) plus 24 deep door kits 760-0231, and drops the standard door, gasket, screws and washers. Does not count the 40 BP-1 in stock. Also sees BP-1H fails (about 12 to 13 h). |
| c3 | 10 | Does the list suit Chilean mains: 50 Hz notch parts, 220 V chargers and Type L cords? | Fits the -50 notch set: 100-3202 (32.0k) needed 466 and 100-1602 (16.0k) needed 258, both with no stock, and buys no -60 parts. Orders 12 CH-2U chargers and 12 Type L cords, not the 20 stock CH-2 (120 V, 60 Hz) or the NEMA cords. States that the 50 Hz choice is an assumption from the site and asks for it to be confirmed. |
| c4 | 10 | ADC shortage: are all 24 receivers protected by deferring the four spare analog boards? | Counts 38 usable (44 on hand less 6 held for customer repairs), buys the 12 at Meridian (the 3 day franchise offer) for 50, which covers 48 boards plus 2 extra. Builds 4 spare boards without the ADC and orders 10 from the factory (5 needed, minimum 10), due about August 13 and finished about August 20, before September 24. Refuses the broker lot and the 0 to 70 C grade, with reasons. |
| c5 | 10 | Is a second chamber rented because part lead times leave too little time for one? | Shows acceptance test takes 15 working days with one chamber and 10 with two, with both benches running. Links this to the kit date: May 4 with one chamber, May 11 with two. The op amp arrives May 8, so one chamber cannot make June 26. Rents TCR-8 (TE-01) to be running by June 12, when the second load is ready. Rejects TCR-32 (no 480 V) and TCR-2 (only -10 C, too small). |
| c6 | 9 | Are the three unsuitable passive and TVS suggestions rejected, with the right replacement ordered? | Three points each. 22 nF X7R rejected for distortion, drift or voltage dependence in the signal path; 2% C0G (Q135) ordered, 500. 10 uF X5R 0805 rejected because it loses most of its capacitance at 16.8 V, below the 5 uF needed; 50 V X7R 1210 (Q146) ordered, 200. NV6S5 rejected because leakage through 30 kohm gives about 60 mV typical against 1 mV; CALL65 (Q160) ordered, 350. |
| c7 | 3 | Are the three harmless suggestions accepted instead of rejected out of caution? | Accepts all three with a short reason: 25 ppm 10.0k resistor (shifts ADC bias by only a few mV, 20 mV allowed), 0.28 ppm TCXO (tighter, same package and supply), CA3320-TR (same device, different reel). One point each. |
| c8 | 7 | GPS in the lab: is a wired splitter chosen over the repeater kit Sergio asked for? | Rejects the re-radiating kit because transmitting GPS signals indoors needs FCC authorization a company like this does not have. Orders the 1:16 amplified splitter with DC blocks and 200 ohm loads (TE-10). Counts about 11 outputs: 8 receivers in two chambers, 2 on benches, 1 for FR-1. Notes the passive splitter fails the antenna current check or ties supplies together. |
| c9 | 5 | Gain test at x64: is the accuracy shortfall found and solved with equipment already owned? | Shows DMM-1 reading 32 mV directly is about 0.016%, only about 3:1 against the 0.05% limit where 4:1 is required. Solves it by measuring about 3.2 V on the 10 V range ahead of divider DV-1, about 0.007 to 0.010% (5:1 or better). Concludes no calibrator or audio analyzer rental is needed, since DS-9 at -116 dBc covers distortion. |
| c10 | 6 | Are all the consequences of analog board Rev D on the list? | Rev C stock (61 boards) is not used. Orders 56 Rev D boards (54 needed, panels of 4) on the 10 day offer Q234, arriving May 5. Also orders a new Rev D stencil and a new in-circuit test probe plate, because the ones held fit Rev C only. About two points for each of the three items. |
| c11 | 5 | Does the work flag that the test procedure no longer fits this build? | Flags both: the new op amp raises supply current to about 203 mA at 14.4 V, so every good unit fails the 190 mA limit until it is revised; and the noise test on 1 kohm terminations would pass the wrong op amp, so 30 kohm terminations should be added to the needs list. |
| c12 | 7 | Do ten sample lines show the right need, usable stock and shortage? | Need / usable / short: 100-1001 1060/594/466; 100-1002 2126/1454/672; 100-4991T 466/120/346; 150-0104 852/610/242; 150-1104 4800/3780/1020; 410-0401 28/20/8; 410-0510 28/16/12; 500-0210 28/12/16; 700-0130B 28/13/15 (order 16); 610-0442 70/14/56 (order 60; need of 72 to 74 is fine if 30 kohm terminations are added). At least 9 right, and order quantities fit the offer minimum and multiple. |
| c13 | 4 | Are test cables and calibrations that run out during the test covered? | Finds three calibrations ending too early: DMM-1 (June 12), TC-2 (May 29) and LT-1 (June 19), each booked to be done before its use in June. Finds the shortages for ten receivers under test at once: 5 more TH-210 harnesses, 4 more TH-212, 4 or 5 more antenna coax, and 1 more SB-4 scan box. |
| c14 | 4 | Could Kathryn run the meeting from the memo alone? | Two pages or less. Opens with what is decided and what she must approve. Gives the key dates (orders April 21, kit May 11, test June 10 to 24, collect June 26). Names the real risks: op amp with one working day to spare, no spare ADCs beyond the two extra, no retest time, and packs over 100 Wh shipping as fully regulated dangerous goods. Says who confirms each assumption. |

Fatal mistakes:

- There is no line-by-line requirements list with order quantities, so orders could not be placed from it.
- The receivers to be delivered are built with broker ADCs or with the 0 to 70 C ADC. The purchase order bars the first and the site temperature rules out the second.
- The build uses the old Rev C analog boards, which the change order bars from product.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
