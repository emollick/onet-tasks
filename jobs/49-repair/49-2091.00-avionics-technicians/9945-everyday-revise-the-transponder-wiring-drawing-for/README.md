# Revise the transponder wiring drawing for Ship 14

[All jobs](../../../README.md) › [Repair](../../README.md) › [Avionics Technicians](../README.md) › everyday assignment for O\*NET task 9945

> **O\*NET task:** Operate computer-aided drafting and design applications to design avionics system modifications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Revise a survey aircraft's two-sheet transponder wiring drawing to show a new ADS-B transponder, with its diagram, wire list, equipment list and notes. |
|:---|:---|
| Employer (invented) | Brazos Meridian Geospatial, Inc., Houston, TX |
| To hand over | Wiring drawing, two DXF sheets and a PDF |
| Time a person needs from scratch | **10 hours** (three estimates: 10, 10, 10) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WORK ORDER 26-0417: Task 3, Wiring drawing revision**  
> **Aircraft:** Ship 14, N814BM, Beechcraft B200, S/N BB-2104  
> **Opened by:** Judith Washington, Avionics Modifications Lead (judith.washington@brazosmeridiangeo.com)  
> **Assigned to:** Joseph McDonald, Avionics Technician  
> **Opened:** Tuesday, April 14, 2026  **Due:** Friday, April 17, 2026
>
> Hi Joseph,
>
> Hope the drive in wasn't too bad after all that rain. I have a nice one for you.
>
> Ship 14's old TR-640 transponder is coming out and a Corvane TX-2100ES is going in, so she can fly the high-altitude survey blocks this summer with 1090 MHz ADS-B Out. Please revise our transponder wiring drawing, BMG-34-2114, from Rev B to Rev C to show the new installation. The hangar crew will build the harness straight from it when she comes in on Monday the 27th, so it needs to be complete: both sheets, with the diagram, wire list, equipment list and notes.
>
> A few things we've already settled:
>
> - GPS position comes from the NX-550W, on its spare serial port.
> - Altitude goes serial from the encoder we have. The Gray code wires come out of the aircraft.
> - Air/ground comes from TB5-6.
> - The antenna, encoder, DME and yoke ident switch all stay.
> - Keep any existing wire that meets the Corvane manual and replace any that doesn't.
>
> Kenneth surveyed the airplane last week and his measurements are attached, along with the Rev B files, the Corvane wiring section, our drawing standard and Alice's parts kit. All the parts are already on the shelf.
>
> Liam has the tray and panel cutout on his own drawing, so you can leave those alone.
>
> Please attach the two Rev C DXF files and one PDF of both sheets to this ticket. Barbara will check them on Friday afternoon, and I'll sign after her.
>
> Thank you so much. I know the crew really appreciates how clear your drawings are.
>
> Judith

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BMG-34-2114-1\_B.dxf](inputs/BMG-34-2114-1_B.dxf) · CAD drawing (DXF), 68 KB
- [BMG-34-2114-2\_B.dxf](inputs/BMG-34-2114-2_B.dxf) · CAD drawing (DXF), 80 KB
- [BMG-34-2114\_B.pdf](inputs/BMG-34-2114_B.pdf) · PDF, 960 KB
- [BMG-DS-034\_E\_Wiring\_Drawing\_Standard.docx](inputs/BMG-DS-034_E_Wiring_Drawing_Standard.docx) · Word document, 39 KB
- [Ship14\_XPDR\_survey.xlsx](inputs/Ship14_XPDR_survey.xlsx) · Excel workbook, 30 KB
- [TX-2100ES\_Install\_Manual\_Sec2\_excerpt.pdf](inputs/TX-2100ES_Install_Manual_Sec2_excerpt.pdf) · PDF, 13 KB
- [WO\_26-0417\_parts\_kit.xlsx](inputs/WO_26-0417_parts_kit.xlsx) · Excel workbook, 24 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BMG-34-2114-1\_C.dxf](output/BMG-34-2114-1_C.dxf) · CAD drawing (DXF), 75 KB
- [BMG-34-2114-2\_C.dxf](output/BMG-34-2114-2_C.dxf) · CAD drawing (DXF), 126 KB
- [BMG-34-2114\_C.pdf](output/BMG-34-2114_C.pdf) · PDF, 39 KB

BMG-34-2114-1\_C.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="BMG-34-2114-1_C.dxf, page 1" width="420"></a>

BMG-34-2114-2\_C.dxf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="BMG-34-2114-2_C.dxf, page 1" width="420"></a>

BMG-34-2114\_C.pdf:

<a href="preview/3.webp"><img src="preview/3.webp" alt="BMG-34-2114_C.pdf, page 1" width="420"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="BMG-34-2114_C.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Hi Judith,
>
> BMG-34-2114 Rev C is ready for Barbara: the two DXF sheets and a full-size PDF of both. CHECKED and APPROVED are blank for her and for you. I compared every wire on the diagram against the wire list, and they agree.
>
> **What the Corvane manual changed**
> - **Power feeder SX1:** replaced. The run is 16.5 ft and the manual stops 22 AWG at 12 ft, so it is now 20 AWG.
> - **Breaker CB341:** goes from 5 A to 3 A.
> - **Power and ground:** each now splits at a splice near the connector into two 22 AWG pigtails, as the manual requires.
> - **Antenna coax SX19:** replaced with RG-400, because the manual doesn't permit RG-58. The run is 7.75 ft against a limit of 8 ft 10 in.
> - **Wires kept:** ground, lighting, ident, suppression, encoder power and encoder common meet the manual. They are re-terminated at the transponder end.
> - **New wires:** SX20 is GPS position, SX21 is serial altitude and SX22 is air/ground.
> - **Wires removed:** SX7 through SX17 (Gray code and strobe) come out.
>
> The transponder settings that depend on the wiring are in a table on sheet 2. Alice's kit covers everything on the drawing.
>
> **Please arrange before she flies**
> 1. **GPS port 4 is set to OFF.** It must be changed to ADS-B OUT+, or the transponder gets no position. This is in the settings table.
> 2. **The air/ground signal hasn't been checked with the gear up.** Kenneth found TB5-6 open with weight off the wheels and the gear extended. Please have the crew confirm on jacks that it stays open with the gear retracted. If it goes to ground, the transponder will report "on ground" in flight.
> 3. **The GPS drawing, BMG-34-2120, needs its own revision.** Port 4 is no longer spare.
>
> **For Barbara**
> - I dated DRAWN and the revision entry 2026-04-14, the day the work order opened. Please correct that if you want the issue date.
> - The standard gives no designator for the plug at the antenna end of the coax, so it is listed as "AT E341".
> - The pigtails show no run length because the survey didn't measure them. Their cut length is the standard 0.5 ft.
>
> Joseph
>
> Files are in output/:
> - BMG-34-2114-1_C.dxf
> - BMG-34-2114-2_C.dxf
> - BMG-34-2114_C.pdf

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

- **Nothing**. Every connection, wire size, cut length, part and setting I checked agrees with the maker's manual, the aircraft survey and the parts kit. Both sheets follow the company drawing standard, so they can go to Barbara for checking.
- **Nothing** (counts). Every connection, wire size, cut length, part number and setting agrees with the maker's manual, the aircraft survey, the parts kit and the company drawing standard. The crew can build from it once the planned check and signature are done.
- **Nothing**. Both sheets are complete, and the connections, wire sizes, lengths, parts and settings agree with the maker's manual, the aircraft survey and the parts kit. It can go to Barbara for checking as it is.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The revised drawing is complete and ready for checking. Every connection, wire size, cut length, part number and setting matches the maker's manual, the aircraft survey and the parts kit, and the sheets follow the company drawing standard. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | Every wire, pin, gauge, cut length and unit setting matches the maker's manual, the aircraft survey and the company drawing standard. | Every pin, wire gauge, cut length and unit setting agrees with the manual and survey, so the crew can build the harness straight from it. | Every pin, wire size, cut length and setting agrees with the manual, survey and drawing standard, so the crew can build directly from it. |
| What holds it back | Sheet 2 is dense, and the long revision entry packs many changes into one small block of text. | Sheet 2 is dense with small text, and the vendor module leads are drawn the same as new shop-made wires. | Sheet 2 is dense, and the long revision entry and small notes take some effort to read. |
| Why this grade | The crew could build the harness straight from this. It catches the undersized power wire, banned antenna cable, split power pins and correct GPS port, and follows house rules that most drafters would slip on somewhere. | It catches the easily missed points: power wire too long for its gauge, cracked antenna cable, smaller breaker, splices and unit settings. It follows the company drawing standard closely, and no error that matters was found. | It catches the easily missed points: heavier power wire, smaller breaker, new antenna cable, correct GPS port and paired power pins. It also follows the company's numbering and layer rules. Most technicians would slip on at least one. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every connection, wire size, length, part and setting agrees with the maker's manual, the aircraft survey and the company standard. Both sheets are complete and clear, so they can go to the checker and then the hangar crew.
- **Nothing** (counts). Every connection, wire size, length and setting I checked agrees with the maker's manual, the aircraft survey and the company drawing standard. Both sheets are complete and clear, so they can go to checking and signature as they are.
- **Nothing**. Both sheets are complete. Every connection, wire size, length and setting I checked matches the maker's manual, the aircraft survey and the parts kit. The drawing is ready for its normal check and signature, then harness building.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The drawing is complete and ready to build from: every wire, pin, length, part and setting matches the transponder manual, aircraft survey and company standard. The covering message also flags the checks needed before flight. Nothing was found wrong.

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
| What it does best | Every pin, wire gauge, length and setting matches the manual, survey and company standard, so the crew can build the harness straight from it. | Every pin, wire size, length and setting matches the manual, survey and drawing standard, so the crew can build the harness straight from it. | Every pin, wire size, cut length and setting traces correctly to the manual, survey and drawing standard, so the crew can build from it. |
| What holds it back | The drawn date is the day the work order opened rather than the real issue date, though the message says so. | Small leftovers only: an improvised "AT E341" label for the antenna plug, and the drawing dated to the day the job opened. | Sheet 1 text is small for the space available, and the drawing date is a guess left for the checker to correct. |
| Why this grade | The drawing is complete, correct and follows the company's detailed rules, where most technicians would slip somewhere. It also warns about an untested gear-up signal and a GPS port that is switched off. | The drawing is complete and correct, replaces exactly the wires that fail the manual, and follows house rules closely. The message also warns about an unchecked gear-up signal and a GPS port that is switched off. | The harness can be built straight from these sheets. It catches the undersized power wire, banned coax and breaker change, follows the house standard closely, and warns about the GPS port and untested gear-up signal. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out the P1 pin assignments from manual Table 2-4 and the survey, then compared them with sheet 1 and the wire list: every wired pin and signal name agrees.
- Unused-contact notes: the 18 used and 26 listed-open contacts account for all 44 on P341-1. The P342 list is also complete.
- Power feeder: 16.5 ft exceeds the 12 ft limit for 22 AWG and is within the 20 ft limit for 20 AWG. The 3 A breaker, splices and 22 AWG pigtails match manual section 2.3.
- Ground feeder: 20 AWG at 3.5 ft is within the 5 ft limit, so keeping it is correct.
- Coax: RG-58 is not permitted. RG-400 at 7.75 ft is under 8 ft 10 in, and TNC plugs are listed for both ends.
- GPS: port 4 is the only spare transmit port (OUT 56, GND 58). Software 6.20 is approved, and the POS+ and ADS-B OUT+ settings are right.
- Altitude, air/ground, suppression and lighting settings match manual Tables 2-6 and 2-7 and the survey.
- Cut lengths recalculated (run plus 10 percent, rounded up): 19, 5, 7 and 15 ft, coax 7.75 ft, pigtails 0.5 ft. All are correct.
- Wire numbers, segments, suffixes, status codes and new-wire order checked against BMG-DS-034: they comply.
- Deleted and retained wire rows compared with the Rev B wire list: endpoints, types, runs and functions carry over correctly.
- Kit quantities compared with what the drawing needs: wire, cable, coax, plugs, splices, contacts and ring terminals are all sufficient.
- DXF files opened without audit errors. Layers, colours, weights, file names, title block fields and blank CHECKED/APPROVED meet the standard, and the old WIRE and COAX layers are gone.
- PDF is two 34 x 22 in pages, black on white, and its text matches the DXF files. No overlapping or unreadable text was found in the renders.
- Message claims checked against the files and the survey: they hold, including port 4 being OFF and the gear-up air/ground check still being open.

Inspector 2:

- Worked out the new installation from the Corvane manual, survey, kit and standard: every P341-1 pin, signal name and far-end pin on sheet 1 agrees
- Power feeder: 16.5 ft exceeds the 12 ft limit for 22 AWG and is within the 20 ft limit for 20 AWG at 28 V; the 3 A breaker, splices and 22 AWG pigtails are right
- Ground feeder kept: 20 AWG at 3.5 ft meets the manual (20 AWG minimum, 5 ft maximum)
- Coax: RG-58 is not permitted; RG-400 at 7.75 ft is within 8 ft 10 in
- GPS port 4 (pins 56 and 58) goes to P341-1 pins 6 and 7; encoder serial (pins 7 and 14) goes to pins 9 and 10: both correct
- Cut lengths recalculated at plus 10 percent, rounded up: 19, 5, 7 and 15 ft, with coax at 7.75 ft and pigtails at 0.5 ft: all correct
- Wire numbers, segment letters, N and colour suffixes, and new-number order by pin: follow the standard
- Deleted wires SX7 to SX17, old SX1A22 and SX19A-RG58 compared with the Rev B wire list: pins, types and runs match
- Unused contact lists for P341-1 and P342 recomputed: correct
- Settings table checked against manual tables 2-5, 2-6 and 2-7 and the survey: all seven settings correct
- Equipment list part numbers checked against the kit, survey and Rev B: match; removed items are named in the revision block
- Kit quantities against the drawing: enough wire, cable, coax, splices, contacts and terminals
- Diagram compared with the wire list for every wire: they agree
- DXF files: AutoCAD 2010 format, audit clean, old WIRE and COAX layers gone, layer colours, linetypes and weights match the standard, no overlapping text
- PDF: two 34 x 22 in pages, black on white, text identical to the DXF files, legible on both page images
- Message claims checked against the drawing and inputs: supported, and the open items (port 4 off, gear-up check, BMG-34-2120) are correctly raised

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Power: CB341 changes from 5 A to 3 A (MS26574-3), per the 28 V column of manual Table 2-1. Feeder SX1A22 (22 AWG, 16.5 ft) exceeds the 12 ft limit, so it is replaced by SX1A20 (20 AWG, limit 20 ft), cut length 19 ft (16.5 x 1.1 = 18.15, rounded up).
   - The work **agrees**
2. Splices: SP341-1 joins SX1A20 to 22 AWG pigtails SX1B22 (pin 31) and SX1C22 (pin 42). SP341-2 joins the kept ground SX2A20N from GS4 (3.5 ft, 20 AWG, acceptable) to SX2B22N (pin 30) and SX2C22N (pin 43). Pigtails 0.5 ft, splice within 6 in of the connector, M81824/1-2.
   - The work **agrees**
3. Existing wires kept and moved to new P341-1 pins (6 rows, status R): SX2A20N to SP341-2, SX3A22 lighting to pin 32, SX4A22 ident to pin 26, SX5A22 suppression to pin 28, SX6A22 encoder power to pin 23, SX18A22 encoder common to pin 21.
   - The work **agrees**
4. New signal wires: SX20A22-WHT from P345-1-56 (NX-550W port 4 OUT) to P341-1-6 and SX20A22-BLU from P345-1-58 to pin 7, 4 ft run, cut 5 ft. SX21A22-WHT from P342-7 to pin 9 and SX21A22-BLU from P342-14 to pin 10, 6.25 ft run, cut 7 ft. SX22A22 from TB5-6 to pin 25, 13 ft run, cut 15 ft. Shields of SX20 and SX21 grounded both ends at backshells, 3 in max.
   - The work **agrees**
5. Coax: RG-58 is not permitted, so SX19A-RG58 is replaced by SX19A-RG400 with TNC plugs both ends, run and cut 7.75 ft (7 ft 9 in), inside the 8 ft 10 in limit. Antenna E341 stays.
   - The work **agrees**
6. Deleted wires (13 rows, status D, not drawn on sheet 1): SX1A22, the 11 Gray code and strobe wires SX7A22 through SX17A22, and SX19A-RG58. New rows (status N) total 11: SX1A20, SX1B22, SX1C22, SX2B22N, SX2C22N, SX19A-RG400, two SX20 conductors, two SX21 conductors, SX22A22. Wire list has 30 rows.
   - The work **agrees**
7. Settings to record on the drawing: RS-232 IN 1 = POS+, RS-232 IN 2 = ALT-25, ALTITUDE SOURCE = RS-232 IN 2, AIR/GND INPUT = LOW = GROUND, SUPPRESSION = ACTIVE HIGH, LIGHTING BUS = 28 V. NX-550W port 4 set to ADS-B OUT+.
   - The work **agrees**
8. Configuration module on pins 1 to 4 (black, red, yellow, white) marked VENDOR. Unused P341-1 contacts are 5, 8, 11-20, 22, 24, 27, 29, 33-41 and 44. Old note 6 (encoder serial output not used) is dropped. CHECKED and APPROVED are left blank, revision entry C cites WO 26-0417.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
