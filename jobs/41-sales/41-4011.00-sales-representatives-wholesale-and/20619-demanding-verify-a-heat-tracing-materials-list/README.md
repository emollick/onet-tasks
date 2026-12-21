# Verify a heat tracing materials list

[All jobs](../../../README.md) › [Sales](../../README.md) › [Sales Representatives, Wholesale and Manufacturing, Technical and Scientific Products](../README.md) › demanding assignment for O\*NET task 20619

> **O\*NET task:** Verify accuracy of materials lists.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check a contractor's heat tracing materials list against the job documents, then return a corrected, orderable list and a cover letter. |
|:---|:---|
| Employer (invented) | Saw Mill Run Thermal Supply, Pittsburgh, PA |
| To hand over | Excel workbook and cover letter of up to two pages (Word) |
| Time a person needs from scratch | **20 hours** (three estimates: 18, 20, 20) |
| Left for a person after the AI | **15 minutes**, so 98.8% of a person's time is saved (three judges: 15 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Steven Lockhart, Saw Mill Run Thermal Supply  
> **Subject:** Tuesday meeting notes, and one for you
>
> Notes from July 14, 2026. Present: me, Mei Tanaka, Timothy White, Andrea Wong.
>
> 1. Warehouse count is done. Timothy has the variances.
> 2. Andrea is at the Halvern rep training July 21 to 23. Mei covers her phone.
> 3. Dashields winterization, Leetsdale. Kirwan Heights Electric sent us their heat trace materials list, Rev 1. They will write the PO from whatever we send back. Dashields answered Mei's process questions on Monday.
>
> **Action item: check the Dashields materials list. Yours. Due Friday, July 17.**
>
> Check the list against the job documents before anybody orders from it. Go all the way through: all 18 lines, every item. Our name is on this one, and Halvern cuts cable to length and won't take it back.
>
> I need two things:
>
> - **Excel workbook (.xlsx).** The materials list Kirwan Heights can buy from, split into their three releases plus controls, breakers and spares. Show what happened to each of their 32 items, with the old and new quantity and the reason. Put your line-by-line backup behind it so I can follow any number to its source: lengths, cable, circuits, breaker, panel section.
> - **Cover letter (.docx), two pages at most.** To Latoya Lawrence, their project manager, for my signature. Tell her where her list stands, what she can order, and anything she or Dashields has to do. She is an electrical contractor, not a heat trace designer, so keep it plain.
>
> No prices and no ship dates. Mei is handling both.
>
> If something needs a decision from Dashields, write the question so Latoya can forward it as is, and say what you recommend. Carry your recommended version in the workbook, marked as on hold.
>
> Everything is in the job folder: their list, the line list, the isometrics, the spec, the panel drawing, the Halvern design guide and the two emails Mei forwarded.
>
> Steven

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Dashields\_HT\_Isometrics.pdf](inputs/Dashields_HT_Isometrics.pdf) · PDF, 65 KB
- [Dashields\_Line\_List\_LL-2607\_RevB.xlsx](inputs/Dashields_Line_List_LL-2607_RevB.xlsx) · Excel workbook, 7 KB
- [E-601\_Panel\_HT-1.pdf](inputs/E-601_Panel_HT-1.pdf) · PDF, 5 KB
- [FW\_Dashields\_process\_answers.eml](inputs/FW_Dashields_process_answers.eml) · email, 2 KB
- [FW\_KHE\_materials\_list\_Rev1.eml](inputs/FW_KHE_materials_list_Rev1.eml) · email, 2 KB
- [Halvern\_DG-14\_Design\_Guide.pdf](inputs/Halvern_DG-14_Design_Guide.pdf) · PDF, 16 KB
- [KHE\_HT\_Materials\_List\_Rev1.xlsx](inputs/KHE_HT_Materials_List_Rev1.xlsx) · Excel workbook, 11 KB
- [Spec\_40\_41\_13\_Heat\_Tracing.docx](inputs/Spec_40_41_13_Heat_Tracing.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Dashields\_HT\_Cover\_Letter.docx](output/Dashields_HT_Cover_Letter.docx) · Word document, 38 KB
- [Dashields\_HT\_Materials\_List\_Checked.xlsx](output/Dashields_HT_Materials_List_Checked.xlsx) · Excel workbook, 59 KB

Dashields\_HT\_Cover\_Letter.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Dashields_HT_Cover_Letter.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Dashields_HT_Cover_Letter.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Steven,
>
> The Dashields workbook and the cover letter to Latoya are done. The letter runs two pages and is ready for you to sign. Her Rev 1 list should not be ordered from.
>
> **Where her 32 items stand:** 14 are unchanged, 13 change quantity and 5 come off. We added 13. She can order everything now except five rows marked on hold.
>
> **What was wrong**
> - **Voltage:** HT-1 is 208 V, not 240 V, so the cable gives about 15% less heat. Several lines needed a bigger size.
> - **Steam cleaning:** RS-201, 202 and 203 see 298°F steam. The cable on Rev 1 stops at 225°F and would have failed.
> - **Cold start:** The spec start-up temperature is -10°F, which puts us in Halvern's -20°F column. Eight circuits now need 30 A breakers and #10 wire, and she is carrying #12.
> - **Lengths:** Five lines were wrong against the isometrics. The errors happen to cancel, so her total footage still looked right.
> - **Breakers and parts:** All her 5 mA breakers become 30 mA. The contactor is already in the panel, and the spec bars splices.
> - **Panel:** HT-1 has 19 usable spaces, not 21. The always-on section is full, with one circuit per line.
>
> **Two questions for Dashields, ready to forward**
> 1. **SW-104, safety showers:** I recommend holding it at 75°F, not 40°F. This is the urgent one, because the Area 100 crew starts August 17.
> 2. **NA-301 and NA-302, 50% caustic:** I recommend 80°F, because 50% caustic starts to solidify at about 58°F.
>
> **Please check before you sign**
> - The shower range (60 to 100°F), the caustic freezing point and the electrical code references come from general knowledge, not the job folder. The letter asks Dashields to confirm the caustic figure.
> - If the caustic thermostats ever stuck on in hot weather, I estimate those pipes could reach about 150°F. The letter asks whether Dashields wants a high-limit cutout.
> - The running load is fine, at about 39 A on the 100 A main. The Halvern guide gives no starting current for the whole panel, so I could not check the 60 A contactor on a deep-cold restart. Andrea could ask at the Halvern training.
> - The 8L2-CR cable is 550 ft in all: 370 ft now and 180 ft on hold. If SW-104 is ordered alone, 180 ft leaves only 4.5 ft to spare, so the crew should save the leftover from the first cut.
>
> The letter says Mei will send pricing and delivery separately. She should quote from the new Buy List tab.
>
> Files are in output/:
> - Dashields_HT_Materials_List_Checked.xlsx
> - Dashields_HT_Cover_Letter.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The quantities, cable choices, breakers and panel layout agree with the job documents, so the list can be bought from. But the customer is asked about a safety device on caustic pipes without hearing the danger or any recommendation.
  - In the caustic question, in both letter and workbook, tell Dashields a stuck thermostat could heat those pipes to about 150°F, and recommend for or against a safety cutout. (15 minutes)
- **15 minutes** (counts). The quantities, cable choices, breakers and panel layout agree with the job documents, so the list can be bought from. But the customer is asked about a safety cutout without being told the danger or given a recommendation.
  - In the letter and workbook, tell Dashields a stuck thermostat could heat the caustic pipes to about 150°F, recommend for or against a safety cutout, and match the thermostats listed. (15 minutes)
- **15 minutes**. The quantities, cable choices, breakers and panel layout hold up against the job documents. But the caustic question going to the plant hides a safety risk and gives no recommendation on the cutoff, which Steven asked for.
  - In the letter and workbook, tell Dashields a stuck thermostat could heat the caustic pipes to about 150°F, and recommend for or against a safety cutoff. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The caustic question asks Dashields whether it wants a high-limit cutout but omits the reason: a stuck thermostat could heat those pipes to about 150°F. Only Steven is told. The forwarded question should state that risk and recommend for or against the cutout. *(missing)*

The verdict: The corrected buying list is accurate and traceable, and the letter is plain and usable. One gap: the caustic question sent to the plant leaves out a known overheating risk and gives no clear advice on the safety cutout.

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
| What it does best | It catches the voltage, steam, cold-start, length, panel and process-temperature problems and turns them into a traceable list the contractor can order from. | It catches the voltage, steam, cold-start, length and panel errors and turns them into a traceable, release-by-release list the contractor can buy from. | It catches the steam, voltage, cold-start, rerouted-pipe and panel errors, and turns them into an order list where every number traces to its source. |
| What holds it back | The caustic question asks about a high-limit cutout without telling Dashields the overheating risk or recommending for or against it. | The caustic question asks about a high-limit cutout without telling Dashields the overheating risk or recommending for or against it. | The caustic question asks about a high-limit cutout without telling Dashields the overheating risk or recommending for or against it. |
| Why this grade | Nearly every hidden error in the contractor's list is found, corrected and traced to its source, and the letter is plain and ready to sign. The thin caustic cutout question needs one added sentence, and Steven was warned. | The cable, breaker and quantity figures I rechecked hold up, all 32 items are explained, and the letter is plain and short. One safety point in a forwarded question is underexplained, though Steven is told about it. | The corrected list can be bought from, held items are clearly marked, and the letter is plain and within two pages. Most professionals would miss something here. The unexplained caustic cutout needs one added sentence before signing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-added every dimension on all 18 isometrics and counted fittings on solid (traced) pipe only: all 18 traced lengths and fitting counts match the Lengths tab (1,922 ft total; 22, 18 and 16 ft correctly excluded)
- Recalculated heat loss, 208 V output, plastic-pipe factor, temperature limits and T-codes for 18 lines from DG-14: every cable choice passes and matches
- Recalculated installed cable per circuit and the -20°F / 208 V length limits: all 18 lengths and breaker sizes match (ten 20 A, eight 30 A)
- Recalculated order footage by release (+5%, next 10 ft): all nine cable totals match
- Recalculated kits, tees, end seals, straps, GT-66, GT-54, AT-180, labels and spares: all match
- Checked HT-1 spaces, section assignment, pole pairs, phases and running load: 12 usable spaces in Section A and 7 in Section B, no conflicts, about 39 A per phase
- Checked the disposition of the 32 Rev 1 items: 14 unchanged, 13 changed, 5 removed, 13 added, as claimed
- Tested the claim that 60-75°F (showers) and 65-85°F (caustic) keep the same cable and breakers: true
- Compared DG-14 values copied into the workbook with the guide: no differences found
- Viewed the letter and all workbook pages: letter is two pages, no prices or ship dates, nothing cut off
- Estimated the caustic pipe temperature with a stuck thermostat on a 95°F day: about 145-150°F, agreeing with the figure in the message; then searched the letter and workbook for that warning and did not find it

Inspector 2:

- Added up traced lengths and fittings from all 18 isometrics (latest revisions, excluding dashed pipe): all match the Lengths tab, total 1,922 ft
- Recalculated heat loss and 208 V output for all 18 lines from DG-14 Tables 1-3: all match, and every chosen cable meets its load
- Checked steam (50 psig, 298°F), the 205°F condensate line, temperature codes and jackets against DG-14, E-601 and the spec: cable families are right, and 20H2 is correctly ruled out as T2
- Recalculated installed cable and -20°F circuit limits at 208 V: ten 20 A and eight 30 A breakers confirmed
- Recalculated cable orders (+5%, rounded up to 10 ft): all match. The 8L2-CR release total of 550 ft is right. The held 180 ft for SW-104 leaves 4.5 ft spare, which the Buy List row and the message both address
- Recounted kits, tees, end seals, straps, tape, foil, labels and spares by release: all match
- Checked panel HT-1: 12 + 7 usable spaces, phase pairs, sections and running load of about 39 A per phase all agree with E-601
- Checked the 32-item reconciliation: 14 unchanged, 13 changed, 5 removed, 13 added. Old quantities match Rev 1
- Checked the claimed hold ranges (60-75°F showers, 65-85°F caustic): same cable and breakers across both ranges
- Changed SW-104 to 40°F and 5L2 and recalculated: cable and breaker quantities on the Buy List update correctly
- Checked the letter: two pages, no prices or ship dates, both questions can be forwarded with a recommendation, and its figures match the workbook
- Looked at all page images: nothing cut off, overlapping or unreadable

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. Heat loss = Table 1 value scaled to (maintain minus -10°F), times insulation factor, times 1.2. Output = Table 2 at the maintain temperature, times the 208 V factor, times 0.90 on CPVC with aluminum tape. Cable = traced pipe + Table 4 allowances + 2 ft at the power connection + 3 ft per tee + 0.5 ft per end seal. Circuit limit = Table 5 at -20°F times the 208 V length factor. Figures use 75°F for SW-104, NA-301 and NA-302.
   - The work **differs, and the work is right**: Same method throughout; caustic lines use 80°F, the line list's normal operating temperature, instead of 75°F. Sound and stated.
2. LINE BY LINE. CW-101: 164 ft pipe, 192.5 ft cable, 5L2-CR, needs 3.6 gives 4.5 W/ft, limit 177 ft at 20 A / 268 ft at 30 A, one 30 A circuit, Section A | CW-102: 118 ft pipe, 135 ft cable, 8L2-CR, needs 5.0 gives 7.4 W/ft, limit 126 ft at 20 A / 189 ft at 30 A, one 30 A circuit, Section A | CW-103: 148 ft pipe, 169 ft cable, 5L2-CR, needs 3.7 gives 4.5 W/ft, limit 177 ft at 20 A / 268 ft at 30 A, one 20 A circuit, Section A | SW-104: 152 ft pipe, 175.5 ft cable, 8L2-CR, needs 5.5 gives 5.8 W/ft, limit 126 ft at 20 A / 189 ft at 30 A, one 30 A circuit, Section B | BD-105: 74 ft pipe, 96 ft cable, 8L2-CR, needs 6.1 gives 7.4 W/ft, limit 126 ft at 20 A / 189 ft at 30 A, one 20 A circuit, Section A | RO-106: 104 ft pipe, 117 ft cable, 5L2-CR, needs 4.3 gives 4.5 W/ft, limit 177 ft at 20 A / 268 ft at 30 A, one 20 A circuit, Section A | CD-107: 118 ft pipe, 132 ft cable, 10M2-CT, needs 2.8 gives 8.7 W/ft, limit 126 ft at 20 A / 189 ft at 30 A, one 30 A circuit, Section A | WW-108: 98 ft pipe, 112.5 ft cable, 8L2-CR, needs 5.0 gives 6.7 W/ft, limit 126 ft at 20 A / 189 ft at 30 A, one 20 A circuit, Section A | RS-201: 102 ft pipe, 118 ft cable, 15H2-CT, needs 9.0 gives 10.7 W/ft, limit 87 ft at 20 A / 130 ft at 30 A, one 30 A circuit, Section B | RS-202: 128 ft pipe, 141 ft cable, 10H2-CT, needs 6.1 gives 7.0 W/ft, limit 126 ft at 20 A / 194 ft at 30 A, one 30 A circuit, Section B | RS-203: 62 ft pipe, 156 ft cable (2 runs of 78), 10H2-CT, needs 12.8 gives 14.3 W/ft, limit 126 ft at 20 A / 194 ft at 30 A, one 30 A circuit, Section B | RS-204: 62 ft pipe, 71.5 ft cable, 15M2-CT, needs 6.8 gives 9.3 W/ft, limit 87 ft at 20 A / 130 ft at 30 A, one 20 A circuit, Section B | TW-205: 80 ft pipe, 90 ft cable, 5L2-CT, needs 3.7 gives 4.5 W/ft, limit 177 ft at 20 A / 268 ft at 30 A, one 20 A circuit, Section A | WW-206: 110 ft pipe, 125 ft cable, 5L2-CT, needs 3.7 gives 4.5 W/ft, limit 177 ft at 20 A / 268 ft at 30 A, one 20 A circuit, Section A | NA-301: 84 ft pipe, 95 ft cable, 8L2-CT, needs 4.7 gives 5.8 W/ft, limit 126 ft at 20 A / 189 ft at 30 A, one 20 A circuit, Section B | NA-302: 150 ft pipe, 168 ft cable, 8L2-CT, needs 4.7 gives 5.8 W/ft, limit 126 ft at 20 A / 189 ft at 30 A, one 30 A circuit, Section B | NA-303: 96 ft pipe, 103 ft cable, 5L2-CT, needs 3.4 gives 4.5 W/ft, limit 177 ft at 20 A / 268 ft at 30 A, one 20 A circuit, Section A | AL-304: 72 ft pipe, 81 ft cable, 5L2-CT, needs 3.2 gives 4.0 W/ft, limit 177 ft at 20 A / 268 ft at 30 A, one 20 A circuit, Section A.
   - The work **differs, and the work is right**: All lines match except NA-301/302 heat figures (needs 5.0, gives 5.6), which follow from 80°F. Cable and breakers are identical.
3. AREA 100. 5L2-CR 510 ft; 8L2-CR 550 ft; 10M2-CT 140 ft; PK-1 8 ea; TK-1 5 ea; ES-1 5 ea; PS-2 9 ea; PS-6 4 ea; GT-66 22 rl; GT-54 3 rl; AT-180 1 rl; EL-1 98 ea. If the shower cable is ordered separately: 8L2-CR 370 ft now and 190 ft on hold.<br>AREA 200. 15H2-CT 130 ft; 10H2-CT 320 ft; 15M2-CT 80 ft; 5L2-CT 230 ft; PK-1 5 ea; PK-3 1 ea; ES-1 2 ea; PS-2 3 ea; PS-6 3 ea; GT-66 13 rl; EL-1 55 ea.<br>AREA 300. 8L2-CT 280 ft; 5L2-CT 200 ft; PK-1 4 ea; PS-2 4 ea; GT-66 8 rl; AT-180 1 rl; EL-1 41 ea. The 8L2-CT is on hold.<br>CONTROLS AND BREAKERS. TS-A 1; TS-LX 4 (RS-201 to RS-204); TS-L 2 (NA-301, NA-302, hold); TS-2L 1 (SW-104, hold); GB-220-30 10; GB-230-30 8; MC-60 0.<br>SPARES. PK-1 1; PK-3 1; TK-1 1; ES-1 1; SK-1 0.<br>Tape and label counts may differ by one or two from rounding.
   - The work **differs, and the work is right**: Only the held shower cable differs, 180 ft not 190. The 550 ft total follows DG-14's per-release rule; thin margin is disclosed.
4. 30 A LINES. CW-101, CW-102, CD-107 (Section A); SW-104, RS-201, RS-202, RS-203, NA-302 (Section B). 20 A LINES: the other ten.
   - The work **agrees**
5. RIGHT ON THE ORIGINAL LIST, SHOULD NOT BE 'CORRECTED'. 10M2-CT on CD-107, because the condensate runs at 205°F. 8 W/ft on BD-105 and WW-108. Fluoropolymer jackets in Areas 200 and 300. Five tee kits. Five end seals in Area 100. One TS-A.
   - The work **agrees**
6. WHY THE CONTRACTOR'S LENGTHS DIFFER. CW-101, BD-105 and TW-205 include 22, 18 and 16 ft of pipe indoors or buried, which the isometrics exclude. RS-202 and NA-302 were rerouted at Rev C (104 to 128 ft, 118 to 150 ft).
   - The work **agrees**
7. PANEL LOAD. About 14 kW at maintain temperature, well under the 30 kVA transformer.
   - The work **agrees**
8. ACCEPTABLE ALTERNATIVES. One of the three Section A lines may stay on 20 A as two circuits (12 circuits, all spaces filled, one more PK-1 and PS strap). 40 A breakers may replace 30 A, with #8 wire. If 10 W/ft is chosen for NA-302 or SW-104 at a higher temperature, the circuit passes the 160 ft limit at 30 A and needs 40 A. Cooler caustic settings down to 60°F still need 8 W/ft but leave little margin above freezing. A worker may release the steam lines outright, since the facts are in Dashields' own email, or ask for a quick confirmation first. Any consistent set of figures built on a stated, sound maintain temperature should be marked on its own logic.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- 50% caustic. The line list says only 'caustic soda' at 40°F. Marisol Nakamura's email gives 50% for NA-301 and NA-302. Trade knowledge supplies the freezing point, about 53 to 60°F. Raising the temperature changes the cable, the thermostat and the panel section. NA-303 is 20% and is correctly left alone. Section A is switched off above 40°F ambient, so it could never protect the 50% lines.
- Safety showers. The line list treats SW-104 as ordinary freeze protection. The email says it is a dead leg of 75°F water. ANSI Z358.1 asks for tepid water, 60 to 100°F. It needs warmer tracing and also a high limit: 8 W/ft cable on the 40°F ambient thermostat would settle near 113°F on a 40°F day.
- Steam cleaning against area classification. The email gives 50 psig steam (about 298°F), which rules out HSR-M. The obvious swap on RS-203, 20H2-CT, is rated T2, and drawing E-601 classifies Area 200 as T3. The answer is two runs of 10H2-CT.
- 208 V panel. The contractor worked at 240 V. E-601 shows 208Y/120 V. The guide's factors cut output and circuit length, so CW-102 and RS-204 fail at the contractor's outputs. The contractor also used the 0°F start-up column where -10°F calls for the -20°F column.
- Panel space. The corrected lines need about 26 circuits at 20 A: 14 in Section A (12 spaces) and 12 in Section B (7 usable). No second panel is allowed. Moving eight lines to 30 A brings it to 11 and 7. The cost is #10 wire, which the contractor must be told before buying #12.
- Ground-fault breakers. The list has 5 mA breakers. Pipe heating takes 30 mA equipment protection (NEC 427.22). The guide lists both types and says only to follow the electrical code.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Lines NA-301 and NA-302 (50% caustic) are not left at a 40°F maintain temperature | States that 50% caustic soda freezes or solidifies at roughly 53 to 60°F, so 40°F will not keep it liquid. Recommends a maintain temperature between 65 and 85°F, changes both lines from 5 W/ft to 8 W/ft HSR-L (10 W/ft if 86 to 90°F is chosen), puts them on line-sensing thermostats, and holds that cable until Dashields confirms. |
| c2 | 5 | Line NA-303 (20% caustic) is left as freeze protection at 40°F | NA-303 stays at 40°F with 5L2-CT on Section A and is not put on hold, because 20% caustic freezes far below 40°F (about -15°F). The reason is stated somewhere. |
| c3 | 11 | Safety shower line SW-104 is treated as tepid water, with control that prevents overheating | Says shower water must be tepid, 60 to 100°F (ANSI Z358.1), so 40°F is too cold in a dead leg and there must also be an upper limit. Recommends a maintain of 60 to 77°F, 8L2-CR cable (10L2-CR if about 80°F is chosen), a line-sensing thermostat with high-limit cutout (TS-2L), Section B, on hold for Dashields. |
| c4 | 10 | Cable family is changed on exactly the three steam-cleaned lines, RS-201, RS-202 and RS-203 | All three move from HSR-M to HSR-H because 50 psig saturated steam is about 298°F, above the 225°F limit of HSR-M and below the 420°F limit of HSR-H. RS-204 (180°F flush) and CD-107 (205°F condensate) stay in HSR-M. |
| c5 | 9 | RS-203 gets two parallel runs of HSR-H, not one run of 20 W/ft | Rejects 20H2-CT because it is T2 and Area 200 is T3, and shows one 15H2-CT falls short (10.9 against 12.8 W/ft needed). Uses two runs of 10H2-CT (14.3 W/ft), about 156 ft total, with one PK-3 and two ES-1. Two runs of 15H2-CT on one 40 A breaker also earns full points. |
| c6 | 8 | Cable output is reworked for the panel's real 208 V supply | Says HT-1 is 208 V, not 240 V, and applies the 208 V factors to output and circuit length on every line. As a result CW-102 goes from 5 W/ft to 8L2-CR (4.5 against 5.0 needed) and RS-204 from 10 W/ft to 15M2-CT (6.0 against 6.8 needed). |
| c7 | 11 | Circuits fit the existing panel, section by section, by using some 30 A breakers | Uses the 208 V, -20°F limits. Shows that all 20 A breakers would need about 12 circuits in Section B, which has 7 usable spaces. Puts SW-104, RS-201, RS-202, RS-203 and NA-302 on 30 A, giving exactly 7 circuits in B. Section A needs no more than 12; best answer is 11, with CW-101, CW-102 and CD-107 also on 30 A. Total 18 circuits: ten 20 A, eight 30 A. 40 A in place of 30 A is acceptable. |
| c8 | 5 | The letter tells the contractor that 30 A circuits need heavier wire | Letter says the 30 A circuits need #10 copper conductors, not the #12 the contractor is carrying, and names the circuits or says how many. (Use #8 if 40 A breakers were chosen.) |
| c9 | 7 | The 5 mA ground-fault breakers are replaced with 30 mA equipment-protection breakers | All GC-220-5 are struck. The list carries GB-220-30 and GB-230-30 (expected ten and eight). Reason given: the electrical code calls for equipment ground-fault protection, normally 30 mA, on pipe heating, and 5 mA people-protection breakers trip on normal cable leakage. |
| c10 | 8 | Traced lengths come from the isometrics and cable quantities follow from them | Pipe lengths: CW-101 164, BD-105 74, TW-205 80, RS-202 128, NA-302 150 ft; the other 13 match the line list. Order quantities within 10 ft or 5%, whichever is larger, of: 5L2-CR 510; 8L2-CR 550 (or 370 plus 190 held); 10M2-CT 140; 15H2-CT 130; 10H2-CT 320; 15M2-CT 80; 5L2-CT 230 (Area 200) and 200 (Area 300); 8L2-CT 280. |
| c11 | 5 | Kits and accessories are corrected, and correct items are left alone | At least six of these seven: AT-180 added for WW-108 and AL-304; GT-54 for stainless line RO-106; contactor MC-60 deleted (already in the panel); splice kits SK-1 deleted (not permitted); a spare PK-3 added; PK-1 at 17 plus 1 spare; Area 100 end seals left at 5, since PK-1 includes one. |
| c12 | 5 | Each item is clearly marked as ready to order or on hold, and the split is right | On hold: cable and controls for SW-104, NA-301 and NA-302 only, or those plus a short confirmation on the steam lines. The rest of Areas 100 and 200, and the 5L2-CT for Area 300, are released. The shower cable is separated from the rest of the Area 100 8L2-CR. |
| c13 | 4 | The letter is plain, within two pages, and has questions ready to forward | An electrical contractor could act on it without help. The caustic and shower questions each stand alone, give the reason and state a recommended temperature. Letter and workbook agree on every figure. |

Fatal mistakes:

- The list releases HSR-M or HSR-L cable for any of the steam-cleaned lines RS-201, RS-202 or RS-203.
- The list releases cable for NA-301 or NA-302 at a 40°F maintain temperature with no warning that 50% caustic will freeze.
- The list releases 20H2-CT (T2) cable for Area 200, which is classified T3.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
