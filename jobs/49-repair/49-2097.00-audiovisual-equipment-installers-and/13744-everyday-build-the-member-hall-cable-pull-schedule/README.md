# Build the Member Hall cable pull schedule

[All jobs](../../../README.md) › [Repair](../../README.md) › [Audiovisual Equipment Installers and Repairers](../README.md) › everyday assignment for O\*NET task 13744

> **O\*NET task:** Read and interpret electronic circuit diagrams, function block diagrams, specifications, engineering drawings, and service manuals.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Read a set of audiovisual drawings and equipment wiring pages, then produce the cable schedule, wire-by-wire termination list and wire order for an installation crew. |
|:---|:---|
| Employer (invented) | Double Mesa Electric Co. (low voltage division), Lubbock, TX |
| To hand over | Excel cable schedule workbook |
| Time a person needs from scratch | **7 hours** (three estimates: 6.5, 7, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | GPT-6.1 Terra: nothing; Muse Ember: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#26-118-mesquite-flats** | Tuesday, June 9, 2026
>
> **Selam Day** 8:12 AM  
> @Kavita Hart need the cable schedule for the Mesquite Flats Member Hall. Piotr's crew starts pulling Monday.
>
> **Selam Day** 8:13 AM  
> Rev 2 drawings are in the folder, PDF plus the plan as DXF if you'd rather measure there. Connection data submittal is there too, for the terminals.
>
> **Selam Day** 8:15 AM  
> Ronald answered the RFI yesterday. Owner gets two spare network drops, so put those in. They aren't on the drawings.
>
> **Piotr Okafor** 8:21 AM  
> Field cables only pls, rack shop has the inside of the rack. And I want every conductor on the terminations tab, both ends. Last job we were standing on ladders looking up pinouts.
>
> **Linh Riley** 8:26 AM  
> Shelf count from yesterday is in the folder. Fill in the wire totals too and tell me what to order. My cutoff is noon Thursday.
>
> **Selam Day** 8:29 AM  
> Use form LV-12, all three tabs. Our length and color rules are on the standards tab, same as always. One Excel file back, named 26-118_Cable_Schedule.xlsx. It has to print clean on 11x17, Piotr tapes it up in the closet.
>
> **Kavita Hart** 8:31 AM  
> On it
>
> **Selam Day** 8:32 AM  
> Thx. Post it here when it's done and I'll send it on to Piotr and Linh.
>
> *Folder: MFCC_AV_Drawings_Rev2.pdf, MFCC_AV_Plan_Rev2.dxf, Connection_Data_Submittal_274116-02.pdf, RFI_AV-003_answered.pdf, Cable_Schedule_Form_LV-12.xlsx, Wire_Shelf_2026-06-08.csv*

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Cable\_Schedule\_Form\_LV-12.xlsx](inputs/Cable_Schedule_Form_LV-12.xlsx) · Excel workbook, 15 KB
- [Connection\_Data\_Submittal\_274116-02.pdf](inputs/Connection_Data_Submittal_274116-02.pdf) · PDF, 21 KB
- [MFCC\_AV\_Drawings\_Rev2.pdf](inputs/MFCC_AV_Drawings_Rev2.pdf) · PDF, 36 KB
- [MFCC\_AV\_Plan\_Rev2.dxf](inputs/MFCC_AV_Plan_Rev2.dxf) · CAD drawing (DXF), 31 KB
- [RFI\_AV-003\_answered.pdf](inputs/RFI_AV-003_answered.pdf) · PDF, 3 KB
- [Wire\_Shelf\_2026-06-08.csv](inputs/Wire_Shelf_2026-06-08.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-118\_Cable\_Schedule.xlsx](output/26-118_Cable_Schedule.xlsx) · Excel workbook, 24 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> @Selam Day the Mesquite Flats cable schedule is done on LV-12: 43 field cables, both ends of every conductor, and the wire totals. The two owner spares are in as N-05 (lectern) and N-06 (lobby display), per Ronald's RFI answer.
>
> **Linh, order by noon Thursday, all CMP:**
>
> | Code | Cable | Order | Short |
> |---|---|---|---|
> | C6A | Cat 6A F/UTP | 1 x 1000 ft | 157.5 ft |
> | 8X | RG-8X, 50 ohm | 1 x 500 ft | 58.5 ft |
> | 16-2 | 16/2 stranded, red/black | 1 x 500 ft | 164.5 ft |
>
> - Everything else is covered from the shelf.
> - I did not count riser, FPLR or direct burial cable, or the Cat 6 reel held for 26-104.
> - Cut 22-2S, C6A, 8X and 16-2 in the order on the Wire Totals tab so no run needs a splice.
>
> **Piotr:**
> - **FB-1 runs:** these are 63 ft horizontal because they go to the north wall, then back 12 ft under the platform. Tracing straight across the plan comes up short.
> - **S-B1:** channel B on the AMP-1 plug is mirrored (A+ A- B- B+).
> - **C-04, screen:** the relays have no common. Jumper 1A to 2A to 3A at the plugs.
> - **C-02, fire alarm mute:** land on NO and C, not NC.
> - **RG6:** the shelf reel is quad shield, so bring quad-shield BNC and F plugs.
> - **Hall east wall sleeve:** we firestop it after V-05, N-06, C-01 and S-C1 are through.
>
> **Selam, one question for Ronald before Thursday:** is RG-8X OK for antenna A (R-01)? The receiver allows 6 dB of loss. At about 72 ft, typical RG-8X loss at UHF puts us right around that. That is from general cable figures, because the submittal gives no loss data or frequency band. If he changes the cable, the 8X order changes too. I left it as drawn.
>
> **My assumptions:**
> - The screen control box gets 5 ft of slack as a ceiling device.
> - The touch panel gets a jack in its box, so it needs a patch cord that is not on this schedule.
>
> It is set for 11x17 landscape: pull schedule 2 sheets, terminations 3, wire totals 1, standards 1. I widened a few columns for the notes. I checked the pages in LibreOffice, not Excel, so look at print preview before you run it. "Prepared by" shows Kavita Hart, 06/09/2026.
>
> The file is `output/26-118_Cable_Schedule.xlsx`.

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

- **Nothing**. Every cable, length, connection point and wire order agrees with the drawings, equipment manuals, shelf count and shop rules. The two extra network drops are included, and it prints cleanly, so the crew and buyer can use it now.
- **Nothing** (counts). Cable lengths, connection points and wire orders agree with the drawings, equipment manuals and stock list. Both added network drops are included, and it prints cleanly. The crew can pull from it and the buyer can order.
- **Nothing**. Every field cable is listed, including the two spares. Lengths match the plan, both ends of every conductor agree with the manufacturers' pages, and the wire order is right. It prints cleanly, so crew and purchasing can use it.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The schedule is ready to use: all 43 cables are listed with correct lengths, every wire end matches the equipment terminals, and the three reels to order are right. It prints cleanly on 11x17, and no mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | Every cable length, conductor pinout and reel count follows the drawings and shop rules, including the mirrored amplifier plug and crossed serial pins. | Every cable length, terminal and wire order checks out against the drawings, manuals and shelf count, including the traps such as mirrored amplifier terminals. | Every field cable, length and conductor landing matches the drawings and manuals, including the mirrored amplifier plug, swapped left/right speakers and both spare drops. |
| What holds it back | The order for Linh sits inside the notes column rather than in a short summary, and continuation pages lack the job heading. | The order list sits inside the wire totals notes, and the sleeve firestopping the contractor owes after the pull is not mentioned. | The three-reel order sits in table notes rather than a short summary, and column headers are cramped when printed. |
| Why this grade | The crew can pull and connect every cable from these sheets without looking anything up. The lengths I checked match the plan, both spare drops are in, and the order is right, with advice on which reel to cut. | The crew can pull and connect every cable from this without looking anything up, and the buyer knows exactly which three reels to order. Most professionals would slip somewhere in this many lengths and pinouts. | The crew can pull and connect from it without looking anything up, and the buyer knows exactly which three reels to order. Most professionals would slip somewhere across this many lengths and pinouts. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every cable is listed, with lengths, connections at both ends and wire order agreeing with the drawings, equipment manuals, shop rules and shelf count. It prints cleanly, and the one open antenna question is clearly flagged for the designer.
- **Nothing** (counts). Every cable length matches the plan, the wiring connections match the equipment manuals, both spare drops are included, and the order quantities are right. It prints cleanly. The antenna cable question is a sensible flag, not a defect.
- **Nothing**. Cable lengths match the plan, connections match the equipment manuals, and the order quantities are right. Both spare network drops are in and it prints cleanly. The antenna cable question is a sensible flag; the schedule follows the drawings.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The schedule is complete and correct: all 43 field cables, their lengths, every wire connection and the order list match the drawings, equipment data and shop rules. It prints cleanly and flags a sensible question about antenna cable loss. No mistakes were found.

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
| What it does best | All 43 cables have correct lengths and both-end terminations, with the traps in the drawings and equipment pages caught. | Every field cable is measured along the real route and every conductor is landed at both ends, with the drawing traps caught. | Every cable, conductor, tap setting and wire order is right, including traps like the mirrored amplifier channel, the relay jumpers and the plenum-only stock. |
| What holds it back | The jumper, firestop and antenna-loss warnings are partly only in the message, and the print layout was not checked in Excel. | The cover message is long, and print layout was checked only in LibreOffice, so someone must confirm it in Excel. | The antenna cable loss question rests on general figures, and printing was checked only in LibreOffice, so Selam must preview it before taping it up. |
| Why this grade | The crew can pull and connect from it, and the buyer can order from it, without rework. It handles mirrored plugs, spare drops and unusable shelf reels correctly, and raises a real antenna cable question most people would miss. | The crew can pull and terminate straight from it, and the buyer gets a correct three-reel order. It avoids traps such as mirrored amplifier terminals and non-plenum reels, which many experienced people would partly miss. | All 43 cables are listed with worked lengths, both ends of every wire and a correct order list. Close testing found no mistake that matters, where most people would slip on a route, pin or reel. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Horizontal lengths: measured every pathway from the DXF and checked against the AV-101/AV-102 dimensions; all 43 runs match
- Vertical, slack, total and round-up: recomputed under shop rules 7-11 for all 43 cables; no differences
- Cable count: 41 field cables on AV-501/AV-102 plus the two RFI AV-003 spares (PP-1 ports 5 and 6) = 43; no rack interconnects included
- Ports and wire codes: traced each line on AV-501 for DSP, SW-1, CP-1, AMP-1, AMP-2, WMR-1, ALS-1, ENC-1 and PP-1; all match
- Terminations: checked every conductor at both ends against the submittal and AV-502, including RS-232 TX/RX, the volume pot, screen relays, fire alarm NO/C, the mirrored channel B and NL4 poles; all correct
- Conductor colors, drain handling and spare conductors: match shop standards 12-17 and the AV-502 details
- Speaker taps: position 4 = 16 W for zones A and B, position 2 = 4 W for zone C; match AV-102 and the CS-6T table
- SPK-L south and SPK-R north: correct as seen from the audience facing the west screen
- Wire totals: recomputed footage, 10% allowance, CMP-only shelf stock, shorts and reels; order of one reel each of C6A, 8X and 16-2 is right
- No-splice cutting plan: every reel grouping fits the footage on the shelf reel
- Form LV-12: all four tabs kept, no form text altered, formulas and cached values agree
- Print: 7 landscape 11x17 pages, column headings repeat, widths fit the page, nothing clipped or overlapping in the page images
- Message: order table, page counts, installer notes and stated assumptions agree with the workbook and inputs

Inspector 2:

- Horizontal runs for all 43 cables measured from the DXF and checked against the AV-101 and AV-102 dimensions: all match
- Vertical, slack, total and round-up to 5 ft recomputed for every cable under shop rules 7 to 11: no differences
- Cable list compared with AV-501 and RFI AV-003: 43 field cables, both spares on PP-1 ports 5 and 6, no rack interconnects included, ports and numbering correct
- Terminations checked line by line against the submittal, AV-502 and the color rules (XLR, AP-35, volume control, GPI with NO/C, RS-232 crossover, relay jumpers, drains, mirrored channel B, NL4, speaker IN/OUT): all correct
- Speaker taps checked: 16 W is position 4 and 4 W is position 2, with the note on the feeding cable: correct
- Wire totals, 10% allowance, CMP-only shelf stock, the held reel, shorts and reels to order recomputed: all match. Order is 1 each of C6A, 8X and 16-2
- Cut plans checked against individual reel lengths: every run comes off one reel with no splice
- Form compared with the blank LV-12: headings and Shop Standards text intact, formulas live, range covers all rows
- Print setup and all 7 page images checked: 11x17 landscape, repeated header rows, nothing cut off or overlapping
- Message checked against the workbook and inputs: counts, order table, sleeve cables, FB-1 route and antenna loss question all hold up

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **GPT-6.1 Terra (OpenAI): nothing**. The schedule, terminations and wire order are ready to use. The antenna-loss question is clearly flagged for the designer without changing the specified cable.
- **Muse Ember (Meta): nothing**. Usable as handed in: 43 field cables with both-end terminations, correct lengths and wire totals/order quantities, RFI spares included, prints clean on 11x17. The flagged RG-8X question is a pending external answer, not a defect in the schedule.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 43 field cables: 6 mic/line, 5 HDBaseT, 1 SDI, 6 network, 4 control, 3 antenna, 18 speaker (2 mains + 16 loop pieces). 41 come from AV-501/AV-102; 2 are the RFI AV-003 spares (FB-1 to PP-1 port 5, LD-1 to PP-1 port 6).
   - The work **agrees**
2. Rack-to-device pull lengths (path + vertical + slack, rounded up to 5 ft): FB-1 90 (57+11+18=86), WP-1 90 (87), WP-2 75 (72.5), PROJ-1 80 (77), SCR-1 90 (87.5), TP-1 55 (52), VC-1 100 (98), CAM-1 65 (62.5), LD-1 85 (82.5), FRM-1 30 (29.5), ANT-A 75 (72), ANT-B 60 (58), ANT-C 45 (43), SPK-L 110 (108.5), SPK-R 90 (86.5).
   - The work **differs, and the work is right**: FB-1 only: path to north wall and back under platform is 10+38+3+12=63, so 92, pull 95. Rest match.
3. Speaker loops: home runs A1 65 (61), B1 40 (37), C1 60 (58); every speaker-to-speaker piece 25 except C2 to C3, which is 30 (16+2+10=28).
   - The work **agrees**
4. Totals by type in ft: 22-2S 510, C6A 420, C6 465, 22-4S 270, 18-2 30, 8X 135, RG6 110, 16-2 495, 12-2 200; 2,635 overall. With 10%: 561, 462, 511.5, 297, 33, 148.5, 121, 544.5, 220.
   - The work **differs, and the work is right**: Five FB-1 cables at 95 give 22-2S 520, C6A 425, C6 475. Other types match.
5. Order: C6A one 1000 ft (462 needed, 310 on shelf, short 152); 8X one 500 ft (148.5 vs 90, short 58.5); 16-2 one 500 ft (544.5 vs 380 CMP, short 164.5). Usable shelf for the rest covers it: 22-2S 635, C6 610 (1000 ft box held for 26-104, riser does not count), 22-4S 340, 18-2 120, RG6 400, 12-2 265.
   - The work **differs, and the work is right**: Same order; with FB-1 at 95, C6A needs 467.5, short 157.5, not 152.
6. RS-232 to PROJ-1: CP-1 COM 1 TX (red) to DB9 pin 3 RXD; RX (white) from pin 2 TXD; G (black) to pin 5; green spare; drain on G at the rack only.
   - The work **agrees**
7. Screen: relays 1A/2A/3A to red UP, white DN, green STOP; 1B/2B/3B jumpered to black COM (A and B sides may be swapped); drain to rack ground bar. Volume control: red 5V to RW-1 terminal 1, white IN to 2, black G to 3, green spare, drain on G at the rack. Fire alarm mute: GPI 1 and G to NO and C.
   - The work **agrees**
8. Mic runs: red + to XLR pin 2, black - to pin 3, drain G to pin 1. WP-2 line runs: red + to L or R, black - to shared S, drain landed at DSP only. CS-6T: in on 3 (+) and 2 (-), out on 4 (+) and 1 (-); taps 16 W (switch position 4) in zones A and B, 4 W (position 2) in zone C.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
