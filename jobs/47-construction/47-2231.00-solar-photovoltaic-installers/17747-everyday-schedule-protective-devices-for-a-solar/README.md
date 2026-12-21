# Schedule protective devices for a solar repower

[All jobs](../../../README.md) › [Construction](../../README.md) › [Solar Photovoltaic Installers](../README.md) › everyday assignment for O\*NET task 17747

> **O\*NET task:** Determine appropriate sizes, ratings, and locations for all system overcurrent devices, disconnect devices, grounding equipment, and surge suppression equipment.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Size, rate and place every fuse, breaker, disconnect, ground conductor and surge protector for a 60 kW rooftop solar inverter replacement, then list what to buy. |
|:---|:---|
| Employer (invented) | Frankford Creek Solar Service, Philadelphia, PA |
| To hand over | Excel protection schedule with buy list, and marked-up equipment plan (PDF) |
| Time a person needs from scratch | **13 hours** (three estimates: 11, 13, 14) |
| Left for a person after the AI | **60 minutes**, so 92.3% of a person's time is saved (three judges: 60 minutes, 60 minutes, 60 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Memo**
>
> **To:** Oscar Vargas  
> **From:** Kimberly Carter  
> **Date:** Friday, July 10, 2026  
> **Re:** Job 2618, Bridesburg Linen Supply: protection schedule
>
> Oscar,
>
> Thank you for getting the Torresdale job over the line this week. I know it was hot up there.
>
> The next one I'd love your hands on is the laundry on Almond Street. Dylan has the circuits and conduit routes settled, and Darnell has been through all the old gear. What's still open is the protection: every fuse and breaker, every disconnect, the grounding and bonding, and the surge protectors.
>
> Please put together:
>
> 1. **The protection schedule, in Excel.** One line per device or grounding conductor: tag, the circuit it serves, rating, enclosure where it has one, exactly where it goes, and the NEC section or other reason behind it. Cover the old gear too, and say what stays, what gets changed and what comes out. Add a second tab with the buy list for Rosa, using Erie Avenue's catalog numbers, quantities and prices. Dylan is ordering all the wire, conduit and fittings, so she only needs the rest. He does need your ground wire sizes from the schedule.
>
> 2. **Sheet E-2 marked up, as a PDF.** Show where each device goes, with tags that match the schedule. Mark up the PDF or work from the DXF, whichever is easier for you.
>
> Both go to Bernice for the L&I filing on Thursday the 16th, and Darnell's crew will build from them. Could I have them by Tuesday afternoon, so I can read them through before I sign?
>
> Dylan's wire sizes and the inverter locations are final. Bernice's email has what PECO, L&I and the insurance company asked for, and Shop Standard 4 has our own house rules.
>
> I'm really glad it's you on this one. Gary Mensah at the laundry has been without his solar for a year, and he'll be thrilled to see it back.
>
> Thank you,  
> Kim

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2618\_Circuits\_and\_Survey.xlsx](inputs/2618_Circuits_and_Survey.xlsx) · Excel workbook, 13 KB
- [2618\_E-1\_One\_Line\_revB.pdf](inputs/2618_E-1_One_Line_revB.pdf) · PDF, 4 KB
- [2618\_E-2\_Equipment\_Plan\_revB.dxf](inputs/2618_E-2_Equipment_Plan_revB.dxf) · CAD drawing (DXF), 109 KB
- [2618\_E-2\_Equipment\_Plan\_revB.pdf](inputs/2618_E-2_Equipment_Plan_revB.pdf) · PDF, 10 KB
- [2618\_Email\_PECO\_LI\_insurance\_08Jul2026.eml](inputs/2618_Email_PECO_LI_insurance_08Jul2026.eml) · email, 2 KB
- [Erie\_Avenue\_price\_sheet\_Jul2026.xlsx](inputs/Erie_Avenue_price_sheet_Jul2026.xlsx) · Excel workbook, 10 KB
- [Kestrin\_KT20-208\_manual\_extract.pdf](inputs/Kestrin_KT20-208_manual_extract.pdf) · PDF, 7 KB
- [Shop\_Standard\_4\_Protection\_and\_Grounding.docx](inputs/Shop_Standard_4_Protection_and_Grounding.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [2618\_E-2\_revB\_Protection\_Markup.pdf](output/2618_E-2_revB_Protection_Markup.pdf) · PDF, 112 KB
- [2618\_Protection\_Schedule.xlsx](output/2618_Protection_Schedule.xlsx) · Excel workbook, 26 KB

2618\_E-2\_revB\_Protection\_Markup.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="2618_E-2_revB_Protection_Markup.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Kim,
>
> The protection schedule and the marked-up E-2 are ready for you to read. Rosa's buy list comes to **\$5,805.00** before tax, and Erie Avenue's July sheet shows everything on it in stock. I added a third tab with the sizing arithmetic, in case the L&I reviewer asks.
>
> **What may surprise you**
> - **Ground wire at the main PV switch:** Darnell found the #6 to the ground bar tight, but it's too small for the 350 kcmil tap. It changes to #2.
> - **Main PV switch:** it stays, with new 225 A fuses in place of the 300s.
> - **Rooftop breakers:** I get about 12.4 kA of fault current at the panel, so the 10 kA breakers won't do. The list has the 22 kA ones.
> - **Inverter fuses:** they ship with 20 A fuses, and our modules allow 15 A at most. All 27 come out before any string is landed.
> - **PECO's switch:** it goes on the Almond Street wall, 4 ft south of the meter. Opening it also starts rapid shutdown.
> - **INV-3:** it gets its own stainless disconnect and surge protector, because its breaker is 218 ft away and the dryer exhaust is close.
>
> **For Dylan, ground wire by circuit length, no slack added**
>
> | Size | Length | Where |
> |---|---|---|
> | #10 green | 83 ft | D1–D3 |
> | #8 green | 20 ft | A1, A2 |
> | #4 green | 310 ft | A3, A4, A5 |
> | #2 bare | 9 ft | Main PV switch to ground bar |
>
> A3's ground goes up to #4 because its phase wires were upsized. He should also allow for bonding bushings or hubs on the DC conduits.
>
> **To settle before you sign or order**
> 1. **Code sections:** there was no NEC book in the folder, so I cited the 2020 sections from memory. Please have someone check them against the book before Thursday.
> 2. **PECO's switch rating:** 200 A covers the 166.5 A load, but it sits behind 225 A fuses. Rosa should ask Wanda whether its 200 kA rating still holds. If not, the 400 A switch and neutral kit add \$683, and the schedule and E-2 change before filing.
> 3. **PECO outage:** the line lugs in the main PV switch stay live with the handle off. Darnell will need a plan with PECO for the work inside it.
> 4. **Empty fuse positions:** six have no string, so I left them empty. If Shop Standard 4 means all nine in each inverter, add six fuses (\$47.10).
> 5. **Spare fuse box:** the survey doesn't show one and Erie doesn't list one. Please check the shop.
>
> Bernice should leave the Buy list tab out of the filing, since it shows our prices. Warning labels aren't covered in either file.
>
> Oscar
>
> Files are in output/:
> - 2618_Protection_Schedule.xlsx
> - 2618_E-2_revB_Protection_Markup.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 60 minutes | 2 | 0 |
| Without it | 25 minutes | 2 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. Nearly everything is right and ready to build from. But the outdoor shutoff switch is smaller than the fuses protecting it, so its safety rating is unproven. That must be corrected before signing, city filing and ordering.
  - Change the outdoor utility shutoff switch from 200 A to the 400 A model with matching neutral kit, in the schedule, checks, buy list and drawing, removing the supplier-confirmation note. (25 minutes)
- **25 minutes** (counts). Nearly everything is complete, correct and ready to build from. But the outdoor shutoff switch is too small for the design load and its fuses, and that error would be filed with the city, ordered and installed.
  - Change the outdoor utility shutoff switch to the 400 A model with its matching neutral kit, correcting the schedule, sizing notes, buy list and drawing, and removing the supplier query. (25 minutes)
- **40 minutes**. Nearly everything is correct, complete and ready to build from. But the outdoor shutoff switch is too small for its fuses and design load, and that error would go to the city, the supplier and the crew.
  - Change the outdoor utility shutoff switch from 200 A to the 400 A model with its matching neutral kit, on the schedule, drawing, buy list and total. (30 minutes)
  - Confirm the new switch's 200,000 A fault rating with the supplier for 225 A fuses, then make the schedule and buy-list note agree. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The outdoor utility shutoff switch (ACD-1) is 200 A, but the fuses feeding it are 225 A and the design load is 208 A. It should be the 400 A switch with its matching neutral kit, about \$683 more. *(reasoning or advice)*
2. The schedule going to the city states the shutoff switch's 200,000 A fault rating as settled. Only a buy-list note admits the supplier must still confirm it with 225 A fuses, so the signer and reviewer could miss the open question. *(fact or figure)*

The verdict: A thorough, clearly tagged schedule and plan, with fuses, breakers, grounding, surge protection and old gear handled correctly. The one real fault is the outdoor utility shutoff switch: it is undersized at 200 A and should be 400 A before filing or ordering.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 3 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | worse |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every fuse, breaker, ground wire, surge protector and old part is listed with location and reason, and the tags match a clear marked-up plan. | Covers every fuse, breaker, ground wire and piece of old gear with rating, exact place and code reason, all tagged to match a clear drawing. | It covers every fuse, breaker, ground wire and piece of old gear, with reasons, matching tags on a clear drawing, and a correctly priced buy list. |
| What holds it back | The outdoor utility shutoff switch is 200 A behind 225 A fuses, and the schedule hides that its fault rating still needs supplier confirmation. | The outdoor utility shutoff is a 200 A switch behind 225 A fuses, and the schedule does not flag its fault rating as still unconfirmed. | The outdoor utility shutoff is a 200 A switch behind 225 A fuses, and the filed schedule states its fault rating as settled. |
| Why this grade | Thorough, buildable work that gets most of the hard sizing choices right. One important switch is undersized and its open question is tucked into the buy list, but swapping it is a contained fix before signing. | Nearly all the hard calls are right, including fault ratings, upsized ground wires and corrosion-proof gear, and crews could build from it. One important switch is undersized and must be corrected before filing, a contained fix. | Nearly everything is right, thorough and easy to build from. But the one switch the utility asked for is undersized, and the doubt appears only in a buying note, so it must be corrected before signing and filing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **60 minutes**. Nearly everything is complete, correct and clearly placed. But the utility's outdoor switch is too small for the fuses protecting it, and that error would go into the permit filing, the order and the installation.
  - Change the outdoor utility shutoff switch from 200 to 400 amps, with matching neutral kit, in the schedule, drawing, buy list and total, removing the open question about its fault rating. (30 minutes)
  - Check the electrical code section numbers against the 2020 code book before filing, because the author says they were cited from memory. (30 minutes)
- **60 minutes** (counts). The schedule, drawing and buy list are thorough and nearly all sound. But the utility's outdoor switch is too small for the fuses ahead of it, and that error would be filed, bought and built.
  - Change the outdoor PECO switch from 200 A to the 400 A model with matching neutral kit, in the schedule, drawing, sizing tab, buy list and total. (35 minutes)
  - Check the electrical code section numbers against the 2020 code book, because the author cited them from memory and the permit reviewer relies on them. (25 minutes)
- **60 minutes**. The schedule and drawing are thorough and nearly ready to file and build from. But the outdoor utility switch is smaller than the fuses protecting it, and the code references were never checked against the book.
  - Change the outdoor PECO switch from 200 A to the 400 A model with matching neutral kit, correcting the schedule, drawing, sizing notes, buy list and total. (30 minutes)
  - Check the electrical code section numbers against the 2020 code book, because they were written from memory and the city reviewer will rely on them. (30 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The outdoor PECO isolation switch is specified, drawn and priced at 200 A, but it sits behind 225 A fuses and the work's own sizing figure is 208.1 A. It should be the 400 A switch with matching neutral kit, \$683 more. *(fact or figure)*
2. The schedule going to the permit reviewer states the PECO switch's 200 kA fault rating as settled. The message and buy list say the supplier must still confirm it behind 225 A fuses, so the filing document should carry that caveat. *(wording)*

The verdict: A thorough, well-matched schedule, drawing and buy list, with fuses, breakers, grounding and surge protection sized correctly. One important error: the outdoor utility shutoff switch is too small at 200 A and must become 400 A in all three before filing or ordering.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It catches the hard points, such as undersized ground wire, 22 kA breakers and wrong factory fuses, and ties every tag to a clear drawing. | Catches the hidden traps, including the undersized ground wire, weak breakers, wrong factory fuses and upsized ground, and ties every tag to a clear drawing. | It covers every device, ground wire and piece of old gear with a rating, location and reason, and its tags match a clear marked-up drawing. |
| What holds it back | The PECO switch is listed at 200 A behind 225 A fuses, and the filing schedule states its fault rating without the caveat. | The utility's outdoor switch is specified at 200 A behind 225 A fuses, and the filing schedule states its fault rating as settled. | The outdoor PECO switch is specified, drawn and priced at 200 A when it needs 400 A, and the filing schedule states its fault rating as settled. |
| Why this grade | Nearly every device, ground wire and price is right, complete and buildable. The one undersized switch is a real error, but the message flags the doubt, names the replacement and gives its cost before anyone signs or orders. | Nearly every device is correctly sized, located, justified and priced, and the drawing is ready to build from. One important switch is undersized, but the message flags the doubt, the replacement and its cost before signing. | Nearly all the hard calls are right, including breaker strength, fuse sizes and ground wires. One important switch is undersized, but the message flags it with the priced replacement, so it can be fixed before filing. |

<details>
<summary>2 reports that did not hold when checked</summary>

- Six of the 27 inverter string positions are left with no fuse. Shop Standard 4 says to fuse every position. The job needs 27 fuses plus 3 spares = 30 of PV10-15, not 24. The buy list is six fuses (\$47.10) short, and the schedule and E-2 tell the crew to leave the positions empty.
  - Dropped: The six empty positions have no string to protect. All 21 strings are fused as the standard intends, and the message flags the other reading with its price.
- Six inverter fuse positions, +C on MPPT 2 and MPPT 3 in each inverter, are left empty. The house rule is to fuse every string position in the wirebox. It should be 27 fitted fuses plus 3 spares, so 30 of PV10-15, not 24.
  - Dropped: Same as report 2. The rule covers inputs that do not need fusing, not positions with no string; 21 plus 3 spares is sound.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Device sizing redone: string 13.6 A to 15 A gPV, inverter 69.4 A to 70 A, feeder 208.1 A to 225 A Class J. All match the schedule.
- Fault current redone point to point from 36,400 A: about 32.0 kA at PVS-1, 25.6 kA at ACD-1, 12.2 kA at ACP-1, 3.0 kA at INV-3. Matches; the 22 kA breakers are right.
- Grounding conductors redone: #8 for A1/A2, #4 for A3 (2.005 x 16,510 cmil), #4 for A4/A5, #10 for DC, #2 GEC. All right, and Dylan's lengths (83, 20, 310, 9 ft) add up.
- Surge protectors checked against the manual and Shop Standard 4: 3 AC Type 1 and 9 x SDP-600 (720 V, 2.8 kV). Right.
- Row bond readings checked: only M9, A2, A3, A5 and A6 are over 0.10 ohm, so 10 lugs. 588 washers need 6 bags. Right.
- Buy list checked line by line against Erie's sheet: catalog numbers, prices, stock and the \$5,805.00 total are right. The \$683 switch difference is right.
- PECO switch checked against the 225 A fuses ahead of it and the 208.1 A design current: the 200 A frame is below both.
- String fuse count checked against Shop Standard 4 and manual figure 4-3: 21 of 27 positions are fused, six are left empty.
- E-2 markup viewed at high zoom: tags match the schedule, text is readable. Scaled distances (4 ft to meter, 13 ft and 64 ft to EF-2, 42 ft to EF-1) are right.
- Old gear checked against the survey: every item has a stay, change or remove action.

Inspector 2:

- Overcurrent sizing recalculated: string 13.6 A to 15 A, inverter 69.4 A to 70 A, combined 208.1 A to 225 A. All match.
- Fault current recalculated point to point: 32.0 kA at PVS-1, 25.6 kA at ACD-1, 12.2 kA at ACP-1 (12.4 kA with inverters), 3.0 kA at INV-3. All match, and the 22 kA breakers are needed.
- Grounding conductors checked against 250.122, 250.122(B), 250.66 and Shop Standard 4: #10, #8, #4 (A3 upsized 2.005 times), #4 and #2 are right. Lengths of 83, 20, 310 and 9 ft are right.
- DC surge protectors: the SDP-600 at 720 V and 2.8 kV fits the 588.8 V maximum and the 3.2 kV inverter limit. Nine are needed. Right.
- AC surge protectors: three Type 1 SA1-208Y at PVS-1, ACP-1 and INV-3 follow Shop Standard 4. Right.
- INV-3 disconnect: the 100 A NEMA 4X switch is right, because #1 wire will not fit the 60 A switch lugs and EF-2 is within 15 ft.
- Row bonding: only M9, A2, A3, A5 and A6 read over 0.10 ohm, so 10 lugs. 588 washers need 6 bags. Right.
- Buy list: every catalog number, price, stock figure and extension checked against the Erie sheet. The total of \$5,805.00 adds up, and so does the \$683 alternative.
- PECO switch rating compared with the upstream fuse and 125 % load: a 200 A switch sits behind 225 A fuses. Problem found.
- String fuse count compared with the Shop Standard 4 wording and the inverter manual: 21 of 27 positions are fused. Problem found.
- E-2 markup viewed at high resolution: tags match the schedule, device positions and dimensions scale correctly, the lug dots are on the right rows, and the text is readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. String fuses: 15 A gPV, 10 x 38 mm, 1000 VDC (PV10-15), positive pole, in all 7 used positions of each inverter wirebox = 21, plus 3 spares = 24. 8.72 A x 1.25 x 1.25 = 13.6 A, next size 15 A, equal to the module 15 A max series fuse. Replaces the 20 A fuses the inverter ships with. Code needs fuses only on MPPT 1 (3 in parallel, 2 x 10.9 = 21.8 A > 15 A); the shop standard fuses all.
   - The work **agrees**
2. Inverter breakers: three 3-pole 70 A, 240 V, 22 kA (TB22-370) in ACP-1. 55.5 x 1.25 = 69.4 A, next size 70 A, under the 100 A inverter maximum and #4 Cu at 85 A. Fault current at ACP-1 is about 12 to 14 kA (36,400 A at MSB through 92 ft of 4/0), so 10 kA breakers are too low. ACP-1: 250 A bus, main lug, NEMA 3R (TP250-3R); the 125 A bus is too small for 208 A and a 400 A bus would also work at higher cost. It goes on the penthouse south wall between INV-1 and INV-2, in sight and within 10 ft of both, so its breakers are their AC disconnects.
   - The work **agrees**
3. PV feeder fuses in PVS-1: three 225 A Class J (J225TD) plus 3 spares = 6. 3 x 55.5 = 166.5 A x 1.25 = 208.1 A, next size 225 A, protects 4/0 Cu (230 A at 75 C). The old 300 A fuses are discarded. The existing 400 A Class J switch stays: service rated, 200 kA, takes the 201-400 A case size, and 9 ft from the tap, inside the 16.5 ft limit of NEC 705.11.
   - The work **agrees**
4. New outdoor PV disconnect: 400 A, 3-pole, 240 V, non-fused, heavy duty, NEMA 3R, visible blade, lockable (HN4003R with neutral and ground kits), on the Almond Street wall at the feeder drop about 4 ft south of the PECO meter (must be within 10 ft), handle centre 5 ft above grade. 200 A is too small for 208.1 A and 225 A fuses. General duty fails at 10 kA because fault current there is about 25 kA. It also starts rapid shutdown. Neutral is isolated from ground here.
   - The work **differs, and the work is wrong**: Work picks a 200 A switch; 208.1 A design current and 225 A fuses call for 400 A. Location and features agree.
5. INV-3 AC disconnect: 100 A, 3-pole, 240 V, non-fused, NEMA 4X, lockable (HN1004X with neutral and ground kits), on the strut rack beside INV-3. Needed because ACP-1 is 218 ft away and the inverter has no AC disconnect. 60 A is below 69.4 A and its lugs stop at #3. 4X because the dryer exhaust EF-2 is about 11 ft away, inside the 15 ft shop rule. The integral DC switches serve as the DC disconnects for all three inverters.
   - The work **agrees**
6. Equipment grounding conductors, copper: #10 in DC conduits (shop rule; code minimum #14 at 15 A); #8 for INV-1 and INV-2 (70 A, Table 250.122); #4 for INV-3, because phase wire went from #4 to #1: 16,510 x 83,690 / 41,740 = 33,103 cmil, next size #4 (250.122(B)); #4 for both feeder sections (225 A uses the 300 A row).
   - The work **agrees**
7. Service-side grounding at PVS-1: replace the existing #6 Cu grounding electrode conductor to GB-1 with #2 Cu (Table 250.66, 350 kcmil Cu). The #2 supply-side bonding jumper and factory neutral bond are right and stay. The old INV-0 #4 DC grounding electrode conductor, INV-0, DCD-0, and the combiner fuses and bus bars come out; CB boxes stay as splice boxes. Roof bonding: new tin-plated lugs at both ends of rows M9, A2, A3, A5 and A6 = 10, and 294 x 2 = 588 bonding washers = 6 bags.
   - The work **agrees**
8. Surge protectors: three AC Type 1, 208Y/120 V (SA1-208Y), at PVS-1 load side, ACP-1 and INV-3; nine DC Type 2, 600 V class (SDP-600), one per MPPT slot. 720 V continuous is above 588.8 V and 2.8 kV is under the 3.2 kV limit; the 300 V class is too low and the 1000 V class lets through 4.0 kV. Buy list for the devices in these answers, with ground bar, neutral and ground kits, comes to \$6,469.00 before tax; bonding bushings, if listed, add to it.
   - The work **differs, and the work is wrong**: Surge protectors agree. The \$5,805 total is low because it prices the 200 A switch; one extra \$19 ground kit is harmless.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
