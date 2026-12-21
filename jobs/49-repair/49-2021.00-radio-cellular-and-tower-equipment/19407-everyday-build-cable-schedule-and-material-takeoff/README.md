# Build cable schedule and material takeoff

[All jobs](../../../README.md) › [Repair](../../README.md) › [Radio, Cellular, and Tower Equipment Installers and Repairers](../README.md) › everyday assignment for O\*NET task 19407

> **O\*NET task:** Read work orders, blueprints, plans, datasheets or site drawings to determine work to be done.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Read a building's emergency radio drawings and produce a workbook listing every cable run, the expected signal loss at each antenna, and the material to order. |
|:---|:---|
| Employer (invented) | Potomac Sentry Fire & Life Safety, Washington, DC |
| To hand over | Excel workbook with cable schedule, antenna loss table and material order list |
| Time a person needs from scratch | **9 hours** (three estimates: 8, 9, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; GPT-6.1 Terra: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Robert Murray, Senior Project Manager, Harbrook Builders  
> **To:** Alejandra Parker, alejandra.parker@potomacsentryfls.com  
> **Cc:** James Ray; Donald Hart; Curtis Cruz  
> **Date:** Tuesday, March 10, 2026, 8:42 AM  
> **Subject:** Anacostia Landing B, radio system: cable schedule and material list
>
> Hey Alejandra,
>
> Hope the week's treating you well. We're getting close on Building B and I'd love to get the radio material bought before you guys roll in on the 23rd.
>
> Could you go through the Kestrel set and send me back one Excel workbook with:
>
> - The cable schedule, every run on the job, with from/to, cut length and what loss you expect on it. James will open ceilings off this, so keep it sorted by floor.
> - Expected loss from the BDA to each antenna. Curtis is doing the commissioning and wants it before you test, so he has something to hold your readings up against.
> - The material list, by floor, with a total, what we already have in the conex, and what Donald needs to order. Full reels, bags and boxes, so he can just type it into a PO.
>
> Everything should be attached: the Rev 1 drawings, the CAD file if you'd rather measure off that, the approved cut sheets and James's count of the conex from Friday. RFI-031 is in there too. That's the added antenna in the fire pump room, and it never made it onto the sheets, so please work it in.
>
> I put your job ticket and your shop's takeoff standard in the same folder so it's all in one place. Your usual allowances for slack and waste are fine by me.
>
> Friday would be great. Donald places the order Monday morning.
>
> Thanks a bunch,  
> Rob
>
> Robert Murray  
> Harbrook Builders

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Conex2\_Inventory\_2026-03-06.xlsx](inputs/Conex2_Inventory_2026-03-06.xlsx) · Excel workbook, 6 KB
- [ERRCS\_IFC\_Set\_Rev1.pdf](inputs/ERRCS_IFC_Set_Rev1.pdf) · PDF, 50 KB
- [ERRCS\_Plans\_Rev1.dxf](inputs/ERRCS_Plans_Rev1.dxf) · CAD drawing (DXF), 77 KB
- [FS-12\_Coax\_Takeoff\_Standard.docx](inputs/FS-12_Coax_Takeoff_Standard.docx) · Word document, 37 KB
- [Job\_Ticket\_26-0417.pdf](inputs/Job_Ticket_26-0417.pdf) · PDF, 4 KB
- [RFI-031\_Response\_Fire\_Pump\_Rm.pdf](inputs/RFI-031_Response_Fire_Pump_Rm.pdf) · PDF, 6 KB
- [Submittal\_28-46\_Coax\_Passives\_Cut\_Sheets.pdf](inputs/Submittal_28-46_Coax_Passives_Cut_Sheets.pdf) · PDF, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Anacostia\_B\_ERRCS\_Cable\_Schedule\_and\_Material\_List.xlsx](output/Anacostia_B_ERRCS_Cable_Schedule_and_Material_List.xlsx) · Excel workbook, 34 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Rob,
>
> The workbook is attached, with RFI-031 worked in. I need one answer from Kestrel before Donald orders on Monday (first item below).
>
> **What's in it**
> - **Cable Schedule (James):** There are 47 runs sorted by floor, with from/to, the spaces each run passes through, cut length and expected loss. The total is 2,397 ft of plenum coax and 100 ft of outdoor.
> - **Antenna Loss (Curtis):** It covers all 27 antennas at 869 MHz, with blank columns for our readings. Every path is under Kestrel's 28.0 dB limit.
> - **Material List and PO Lines (Donald):** The first is by floor, with totals and conex stock. PO Lines is the 20 items to order in full reels, bags and boxes.
> - **Supporting tabs:** One lists the sleeves and factory jumpers, and one shows the rates and assumptions.
>
> **Needs an answer or action**
> 1. **Penthouse wall, before Monday:** RF-601 calls for a boot where the roof coax enters PH-02, but gives no part number. RF-106 marks that room 2-hour but shows no firestop at that wall. Neither is on the order. Please ask Kestrel which boot they want and whether the wall is rated. If it is, change the FS-2EMT firestop kits from 12 to 13.
> 2. **Fire pump room, before March 23:** RFI-031 has Harbrook adding a 2" sleeve in the P-07 wall. We need it in before we pull P1.
> 3. **Boardroom 502:** The hard lid goes in April 13, so we have to pull and sweep that cable first. It is also the tightest path, at 27.3 dB. That leaves just under 30 ft of extra coax, so please don't let that route grow.
>
> **Conex stock**
> - I counted James's 340 ft partial reel as good. With it, five new reels cover the job including waste.
> - I left out the antenna with the cracked radome and the non-plenum coax.
> - The two 20 dB couplers are from the 90% set and aren't used in Rev 1. You may be able to return them.
> - The BDA, battery cabinet, donor antenna, mast and arrestor are all on site, so none are on the order.
>
> Labels, ties, tape, ground wire, lugs and screws come off our truck, so they aren't listed.
>
> The file is `output/Anacostia_B_ERRCS_Cable_Schedule_and_Material_List.xlsx`. The three main tabs are set to print on 11x17.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Cable lengths match the drawings, the added fire pump room antenna is included, and the signal losses add up. Order quantities correctly subtract usable stock and round to full packages, so purchasing can order from it.
- **Nothing** (counts). Cable lengths match the drawings, the added pump room antenna is included, losses follow the data sheets, and order quantities correctly subtract stock and round to full packages. The one open question, a wall seal, is clearly flagged.
- **Nothing**. Every cable length matches the drawings, the added fire pump antenna is worked in, the loss figures add up, and order quantities correctly subtract usable stock and round to full packages. Purchasing can order from it.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook lists all 47 cables by floor, works in the added fire pump room antenna, and gives signal losses and order quantities that match the drawings, data sheets and stock count. Nothing in it was found to be wrong.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every cable, loss figure and order quantity traces correctly to the drawings and shop standard, with the added fire pump antenna fully worked in. | Every cable length matches the CAD drawing, and lengths, losses and order quantities are linked by live formulas through to a ready-to-type purchase order sheet. | All 47 cables, 26 antenna losses and the order quantities trace by live formula to the drawings, data sheets and shop standard. |
| What holds it back | The unresolved penthouse wall firestop question sits at the bottom of the material list, where purchasing could miss it before ordering. | The open question about the penthouse wall entry firestop sits at the bottom of the material sheet, where the purchaser could miss it. | The open question on the penthouse wall firestop sits at the foot of the material sheet, where purchasing could miss it before ordering. |
| Why this grade | All three requested lists are there, correct and ready to use. It avoids the traps in the stock count, includes the late antenna, and adds a ready-to-type order sheet and columns for field readings. | All 47 cables, 27 antenna losses and 20 order lines follow the drawings and shop rules. The added fire pump room antenna is included, unusable stock is excluded, and each reader gets a sheet they can use directly. | Everything asked for is there and correct, including the added fire pump room antenna and unusable stock left out. Purchasing can type the order straight in, and the commissioning agent gets a ready comparison sheet. Few would be this thorough. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Cable lengths match the drawings, the signal losses and order quantities check out, and the added antenna is included. The one open question, about a penthouse wall, comes from the drawings and is clearly flagged.
- **Nothing** (counts). Cable lengths, signal losses and order quantities agree with the drawings, data sheets and stock count, and the added antenna is included. The one open question, about the penthouse wall, comes from the drawings and is clearly flagged.
- **Nothing**. Cable lengths, signal losses and order quantities match the drawings, data sheets and stock count, and the added antenna is included. The one open question, a penthouse wall detail the drawings leave out, is clearly flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook can be used as it stands: cable lengths match the drawings, signal losses and order quantities add up, and the late fire pump room antenna is included. It also flags an unresolved penthouse wall detail before ordering. No mistakes were found.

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
| What it does best | Every cable length, antenna loss and order quantity I checked against the drawings, data sheets and stock count came out right, including the added fire pump room antenna. | Every cable length, antenna loss and order quantity follows the drawings and shop standard, with the added fire pump room antenna carried through all sheets. | Every cable length, loss figure and order quantity traces correctly to the drawings, cut sheets, shop standard and stock count, with the added antenna worked in. |
| What holds it back | The penthouse wall boot and possible extra firestop kit are left as an open question to settle before Monday's order. | The penthouse wall boot and possible extra firestop kit are left as an open question the customer must settle before ordering. | The penthouse wall boot and possible extra firestop kit are left as an open question to settle before Monday's order. |
| Why this grade | All three pieces requested are there and correct, with a ready-to-type purchase list. It also catches the unclear penthouse wall, the boardroom ceiling deadline and the tightest signal path, which many experienced installers would miss. | All three lists are complete, correct and ready to use. The purchaser gets full-package order lines, the tester gets a loss breakdown with blank columns for readings, and real site problems are flagged. Most professionals would slip somewhere. | All 47 runs, 27 antenna losses and 20 order lines check out against the source files. Each reader gets a usable sheet, and the message flags real site issues most installers would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Measured all 29 coax polylines in the DXF and in the PDF vector linework: every plan length on the Cable Schedule matches. P1-04 at 60 ft matches SK-RF-01 (11+28+21).
- Recomputed vertical, slack, cut length, cable loss and hanger count for all 47 cables: no differences. Totals are 2,397 ft plenum and 100 ft outdoor.
- Checked elevations on Basis against RF-100 to RF-106 and RFI-031, including the FCC low antenna at 9 ft, the riser drops and the D-01 roof path: all correct.
- Rebuilt the loss for all 27 antennas from the listed path and data sheet values: all match to 0.1 dB. The maximum is 27.3 dB at A-5-1, whose margin works out to about 29.6 ft of coax, as stated.
- Checked one-line connectivity, coupler values and CPL/OUT ports against RF-501: all match.
- Checked room and location names and the spaces each cable crosses against the CAD walls and room tags: correct.
- Checked cable numbering and label rules against FS-12: they follow the standard.
- Recounted antennas, splitters, couplers, jumpers, termination, riser clamps, roof blocks, ground kits and 16 firestopped sleeves by floor: all correct.
- Checked waste and spares, conex deductions and package rounding: 5 reels, 150 ft outdoor, 8 bags, 6 boxes, 12 firestop kits and the other lines are all correct. The cracked antenna, 20 dB couplers and non-plenum coax are properly excluded.
- Compared PO Lines with the Material List: 20 lines, all linked and matching.
- Checked message claims against the files (run count, dates, RFI sleeve, penthouse wall gap, boardroom lid, 11x17 print setup): all true.
- Looked at all seven page images: readable, nothing cut off or overlapping.

Inspector 2:

- Plan lengths: measured all 29 drawn coax routes in the DXF and separately in the PDF vectors; all match the schedule. P1-04 is 11+28+21 = 60 ft per SK-RF-01.
- Vertical, slack and cut lengths: checked against the sheet elevations and FS-12, including R-01 (21 ft), R-05 (16 ft), D-01 (19 ft) and the low FCC antenna; totals of 2,397 ft plenum and 100 ft outdoor are right.
- Cable count and numbering: 47 field cables and 6 factory jumpers match RF-501 plus RFI-031; numbering follows FS-12.
- Rooms and sleeves: route coordinates compared with the CAD walls and room names; the spaces listed and the 16 sleeves are right.
- Antenna losses: rates and passive losses match the cut sheets; paths for all 27 antennas traced against RF-501, with the totals for the tight paths reworked; no errors. A-5-1 is worst at 27.34 dB, and its margin equals about 29.6 ft of coax as stated.
- Material counts by floor: coax, connectors, hangers, roof blocks, splitters, couplers, antennas, terminations, clamps, firestop and ground kits recounted; all agree.
- Waste, conex stock and packaging: 5 reels, 150 ft outdoor, 8 bags, 6 boxes and the remaining order quantities are right; cracked antenna, non-plenum coax and DC20 couplers are correctly left out.
- PO Lines: 20 lines link to the right Material List rows with the right quantities and units.
- Message claims: the boot and PH-02 wall question, 12 to 13 firestop kits, boardroom date, P-07 sleeve and 11x17 print setup all check out against the files.
- Page images of the cable schedule, antenna loss, material list and PO tabs: legible, nothing cut off or overlapping.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. All three deliverables are complete and internally consistent: 47 runs by floor, 27 antenna paths under 28 dB, and by-floor quantities with conex stock and packaged PO lines. The Kestrel boot/firestop questions are flagged as conditions, not errors.
- **GPT-6.1 Terra (OpenAI): nothing**. The workbook provides the requested schedules, loss calculations and order quantities. The unresolved roof-entry detail is clearly flagged for Kestrel before purchasing.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Run count: 47 field cables = 46 plenum (riser 6; L5 6; L4, L3, L2 6 each; L1 8; P1 8 including the RFI-031 run) plus 1 outdoor donor run. Six factory jumpers (L1-L5 coupler to splitter, SA-1 to BDA) are separate.
   - The work **agrees**
2. Plenum coax cut length totals 2,397 ft (small measuring differences are fine): riser 140, L5 302, L4 335, L3 335, L2 335, L1 445, P1 505. From scaled plan length plus rises/drops plus 5 ft antenna / 3 ft other-end slack, rounded up. Donor outdoor run = 73 plan + 19 vertical + 8 slack = 100 ft, about 2.2 dB.
   - The work **agrees**
3. Plenum coax order: 2,397 x 1.10 = about 2,637 ft, less 340 ft on hand = about 2,297 ft = 5 reels of 500 ft. Outdoor coax: 100 x 1.10 = 110 ft, order 150 ft (50 ft increments).
   - The work **agrees**
4. RFI-031: A-P1-6 fed from SP-P1 port 4; 60 ft plan + 5 ft vertical + 8 ft slack = 73 ft cut; one more IP66 antenna, one more firestop kit, and the SP-P1 termination is deleted, leaving 1 termination on the job (SP-14).
   - The work **agrees**
5. Expected loss at 869 MHz, BDA SERVER port to antenna, dB. A-5-1..4: 27.3, 23.5, 25.5, 25.6. A-4-1..4: 25.7, 26.1, 26.1, 26.8 (26.85 unrounded). A-3-1..4: 23.5, 23.9, 23.9, 24.6 (24.65 unrounded). A-2-1..4: 24.5, 24.9, 24.9, 25.6 (25.65 unrounded). A-1-1..5: 25.5, 26.0, 25.4, 26.5, 26.2. A-P1-1..6: 17.7, 18.2, 18.3, 18.8 (18.85 unrounded), 14.2, 13.9. About 0.1 dB either way is fine. All 27 are within the 28.0 dB maximum; A-5-1 is highest.
   - The work **agrees**
6. Device totals: 27 antennas (20 OM-360-PL, 7 OM-360-WP); splitters 16 two-way, 1 three-way, 1 four-way; couplers 2 x 15 dB, 2 x 12 dB, 1 x 10 dB, 1 x 6 dB; 1 termination; 6 jumpers. Order after stock: 8 OM-360-PL (cracked one not counted), 7 OM-360-WP, 10 SP2, 1 SP3, 1 SP4, 1 DC15, 2 DC12, 1 DC10, 1 DC06, 1 TL-NM-5W, 2 jumpers.
   - The work **agrees**
7. Connectors: 92 NM-PL12 + 10% = 102, less 24 on hand = 78, order 8 bags of 10. NM-OD12: 2 + 10% = 3 each.
   - The work **agrees**
8. Hardware: 386 J-hooks (one per 5 ft, cable by cable), less 100 = 286, order 6 boxes of 50; 16 firestop kits (6 slabs, 10 rated-wall sleeves including P-07), less 4 = order 12; 12 riser clamps; 15 roof blocks; 2 coax ground kits. BDA, BBU, donor yagi, mast sled and SA-1 are on hand, order 0.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
