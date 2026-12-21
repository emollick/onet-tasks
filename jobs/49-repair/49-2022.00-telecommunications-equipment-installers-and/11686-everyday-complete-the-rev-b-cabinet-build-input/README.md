# Complete the Rev B cabinet build input

[All jobs](../../../README.md) › [Repair](../../README.md) › [Telecommunications Equipment Installers and Repairers, Except Line Installers](../README.md) › everyday assignment for O\*NET task 11686

> **O\*NET task:** Provide input into the design and manufacturing of new equipment.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Fill out a manufacturer's form giving the rack layout, DC power plan, cable schedule and design changes for a railroad's new trackside communications cabinet. |
|:---|:---|
| Employer (invented) | Llano & Pacific Railway, Dalhart, TX |
| To hand over | Completed Excel build input form (five tabs) |
| Time a person needs from scratch | **11 hours** (three estimates: 10, 11, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#dalhart-telecom**, Thursday, November 12, 2026
>
> **Lori Ortiz** 7:48 AM  
> David, Red Fork is ready to draw Rev B of the wayside comm cabinet and they want our input before they cut metal. It's 12 cabinets for the 2027 program, and your gang will be installing and maintaining them, so I want it to come from you.
>
> **Lori Ortiz** 7:51 AM  
> Please fill out their form, RFE_Build_Input_Form.xlsx, all five tabs: project, rack elevation, DC power, cable schedule, and the changes we want to the Rev A cabinet. The Rev A drawing is in the folder, along with TS-310 and the log Walter, Timothy and Layla kept on the prototype at MP 391.4.
>
> **Monique Nelson** 8:03 AM  
> The equipment and the port-to-port connections are in WCC_Equipment_Connections.xlsx. That list is final. It only covers signal and RF. Power feeds, battery leads and grounds still have to be worked out and go on the cable schedule too.
>
> **David Owens** 8:10 AM  
> Do you want the rack laid out like the prototype?
>
> **Lori Ortiz** 8:14 AM  
> No, start over on the layout. Go by TS-310 and what the crew wrote.
>
> **Lori Ortiz** 8:16 AM  
> On the changes tab, mark what's a must and what's a would-like. Gerald Hudson at Red Fork will price the would-likes separately. If something on Rev A works and they shouldn't touch it, put that down too.
>
> **Lori Ortiz** 8:19 AM  
> Send me the finished workbook by noon Tuesday the 17th and I'll pass it on to Gerald. His shop draws and wires straight from it, and he won't have TS-310 or our log, so it has to make sense on its own. Put me down as the contact, l.ortiz@llanopacific.com. The one .xlsx is all I need.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Prototype\_Log\_MP391.docx](inputs/Prototype_Log_MP391.docx) · Word document, 38 KB
- [RFE-2744\_RevA\_Cabinet.pdf](inputs/RFE-2744_RevA_Cabinet.pdf) · PDF, 20 KB
- [RFE\_Build\_Input\_Form.xlsx](inputs/RFE_Build_Input_Form.xlsx) · Excel workbook, 16 KB
- [TS-310\_Wayside\_Cabinets.pdf](inputs/TS-310_Wayside_Cabinets.pdf) · PDF, 6 KB
- [WCC\_Equipment\_Connections.xlsx](inputs/WCC_Equipment_Connections.xlsx) · Excel workbook, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RFE\_Build\_Input\_Form.xlsx](output/RFE_Build_Input_Form.xlsx) · Excel workbook, 27 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Lori, the Red Fork form is filled out on all five tabs: `output/RFE_Build_Input_Form.xlsx`. It explains itself, so Gerald won't need TS-310 or the log.
>
> **What it comes to, per cabinet**
> - **Rack:** Batteries are at the bottom. The DC plant, laptop shelf and terminal blocks sit at standing height. The base station has open space above and below. U13 and U14 are kept for growth.
> - **Power:** 2 battery strings, 4 rectifier modules and an 8,000 BTU/h air conditioner. Three breaker positions are spare.
> - **Cables:** 58 in all: 15 power and battery, 14 ground, 23 signal, 6 RF. The router-to-mux DS1 has to be a crossover, and it's marked that way.
> - **Changes:** 11 musts, 5 would-likes and 3 keeps. The would-likes are the door stay's second, all-the-way-back position, the filter size, the hand-opened grille, a rear light and the generator inlet.
>
> **Please settle these before Gerald cuts metal**
> 1. **Does the Cat6 patch panel need its own ground wire?** (Monique) It's surge protected, but TS-310 doesn't list it, so I left it off. The 24-position ground bar just meets the 25% spare rule with 19 used. One more wire would push it to the 36-position bar.
> 2. **Where do the conduit stubs sit left to right?** (Dalhart gang) The log only gives 4 in off the rear wall. I kept Rev A's left-right positions, so someone should measure a pad.
> 3. **Can Monique send the details missing from her list?** We need the chassis ground stud sizes, the DC plant's AC input, and the pinout of the base station LINE jack. The form says "lug to suit", "circuits for 4 modules" and "1:1 in color order" for now.
>
> **My calls, so change any you don't like**
> - Door stays are rated for a 60 mph wind. The log only says gusts of about 45 bent the old one.
> - The generator inlet is a NEMA L14-30, about 30 in above the pad.
> - The coax plate is about 16 x 4 in, to fit six ports at 2-1/2 in spacing.
> - Coax ports 3 and 4 must have arrestors that pass DC, because those cables power the microwave outdoor unit and the GPS antenna. Rev A doesn't say what type it used.
> - David is shown as preparer, dated 11/12/26. Change the date if you want the day it goes out.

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

- **Nothing**. All five tabs are complete. The layout, power sizing, cable list and cabinet changes agree with the railway standard, equipment list and crew log. The shop can draw and wire from it without other documents.
- **Nothing** (counts). All five tabs are complete and agree with each other. The layout, power sizing, cable list and cabinet changes follow the railway's standard, the equipment list and the crew's log, and the shop can build from it alone.
- **Nothing**. All five tabs are complete. The layout, power sizing, cable list and cabinet changes match the railway standard, the final equipment list and the crew's log, and the shop can build from it without other papers.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All five tabs are complete and agree with each other. The power sizing, rack layout, 58 cable lines and cabinet changes match the railway's standard, equipment list and crew log. The shop could build from it without those papers, and no mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every power feed, ground, battery lead and signal cable is worked out correctly, with ports, connectors and lengths the shop can wire from directly. | Every power feed, battery lead, ground and signal cable is worked out correctly, including the crossover DS1 and DC-pass arrestors many would miss. | Every power, ground, signal and RF cable is worked out correctly and matched to a rack layout that meets the railway's standard. |
| What holds it back | A few items, such as ground bar spacing and some chassis lugs, are left for the shop to settle, and the notes are dense. | Some notes are dense and a few items, such as air conditioning circuit sizes and ground bar spacing, are left for the shop to settle. | A few change lines pack several requirements into one dense cell, so the shop must read them carefully. |
| Why this grade | All five tabs are complete and follow the railway's standard and the crew's log. It catches the subtle points, such as the crossover cable and power-passing arrestors, and the shop could build from it without other documents. | All five tabs are complete, the layout and sizing follow the railway's standard, and the crew's complaints become buildable changes. The shop could draw and wire from it without other documents, and no mistake that matters was found. | All five tabs are complete and the sizing is right. It catches traps many would miss, such as the crossover cable, arrestors that must pass power, and a full ground bar. The shop could build from it unaided. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All five tabs are complete and agree with the railway standard, equipment list and crew log. Layout, breaker sizes, cable list and lengths check out, and the few open questions are flagged without holding up the hand-off.
- **Nothing** (counts). All five tabs are complete. The layout, power sizing, cable list and cabinet changes match the railway's standard, equipment list and crew log. The shop can work from it alone, and the few open questions are flagged with workable defaults.
- **Nothing**. All five tabs are complete. The layout, power sizing, cable list and cabinet changes match the railway standard, equipment list and crew log. The shop can work from it alone, and the few open points are flagged honestly.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All five tabs are complete and correct: the rack layout, power sizing, 58 cables and cabinet changes follow the railway's standard and the crew's log. The shop can build from it, and the few open questions are clearly raised. No mistakes found.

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
| What it does best | Every power, battery, cooling, ground and cable entry follows the railway standard, and it catches the crossover DS1 cable and DC-pass arrestors. | Every power, battery, ground, signal and radio cable is scheduled correctly, including the crossover data cable and surge arrestors that must pass DC. | Every power, battery, ground, signal and RF cable is worked out correctly, including the DS1 crossover and power-passing arrestors many installers would miss. |
| What holds it back | A few shop details stay open, such as "lug to suit" ground ends, circuit sizes and the side-to-side position of the conduit openings. | A few details stay open for the shop, such as chassis ground lug sizes, AC circuit sizes and the conduit openings' left-right position. | A few details stay open for the shop, such as chassis ground lug sizes and the left-right position of the conduit openings. |
| Why this grade | All five tabs are complete, the sums check out, and the shop could build from it without the standard or log. It avoids traps most installers would hit and honestly lists the few open questions. | The shop could draw and wire from this form. The layout follows the railway standard, the sizing sums check out, crew complaints become buildable changes, and the few open questions are flagged honestly. Most professionals would miss something. | All five tabs are complete, the sizing and layout follow the railway's standard, and crew complaints became buildable changes. The shop could work from it alone, and the few open questions are stated honestly. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- DC sizing reworked from the equipment list and TS-310: 618.5 W average, 1,417 W maximum, 153.3 Ah, 2 strings, 4 modules, 8,000 BTU/h, 783 lb. All match.
- All breaker and wire sizes recomputed (W/42 x 1.25, next plug-in size, TS-310 wire table). All match. VHF and DR220 are on opposite buses, dual-feed items are split A/B, and 3 positions are spare.
- Rack elevation checked for RU counts, heights and TS-310 section 3 (36 to 60 in band, open RUs around VHF and above DCP, duplexer, cable manager, 2 RU growth). All are met and all 44 RU are accounted for.
- All 58 cable lengths recomputed with the form's rule, including stock patch cord lengths. No differences.
- All 27 connections on Monique's list traced to the cable schedule, with ports, cable types and end connectors. All are present and correct, including the DS1 crossover pinout.
- Grounds checked against TS-310 section 7: 13 equipment and shelf grounds plus one 2 AWG return reference. 19 bar positions are used and the 24-position bar meets the 25% spare rule.
- Changes tab compared with every log entry, TS-310 and the Rev A sheet and zone references. Every cabinet issue is covered, and the ratings and keeps are right.
- Message counts checked: 58 cables (15/14/23/6), 11 musts, 5 would-likes, 3 keeps and 3 spare breakers. All are true to the workbook.
- Form structure and page renders checked. No form text was altered apart from unused row numbers on tab 5, and nothing is unreadable.

Inspector 2:

- Recalculated tab 3 from the equipment list and TS-310 section 6. Average 618.5 W, maximum 1,417 W, 153.3 Ah, 2 strings, 4 rectifier modules, 7,332 BTU/h so 8,000, and 783 lb all match.
- Recalculated every breaker and wire size at watts / 42 V x 1.25. All are right. A and B feeds are paired, VHF and DR220 are on different buses, and 3 positions are spare.
- Checked the rack elevation against TS-310 section 3. RU counts, the 36 to 60 in zone for the DC plant, laptop shelf and terminal blocks, the open RUs around VHF and above DCP, and the 2 RU of growth space all comply. The retired modem is left out.
- Compared the cable schedule line by line with Monique's connection list. All 27 listed connections are there with the right ports. The three plant alarms are split into separate pairs, which gives 23 signal and 6 RF cables.
- Checked power, battery and ground cables. There are 13 load feeds, 2 battery leads, 13 chassis and shelf grounds and 1 return reference, with lug and stud types matching the Ports tab.
- Recomputed all 58 cable lengths from the form's rule, including stock patch cord lengths. There were no differences, and the reference RUs for off-rail items are correct.
- Checked the DS1 crossover pinout (1-4, 2-5, 4-1, 5-2) against both jacks. It is correct.
- Checked the ground bar count. 14 + 4 bonds + site lead = 19, and 19 x 1.25 = 23.75, so the 24-position bar is right.
- Checked sheet and zone references on tab 5 against the Rev A drawing images. All land on the right part, and the Rev A values are quoted correctly.
- Checked the prototype log against tab 5. Every cabinet complaint and every keep item is covered, and the bad SFP is correctly left out.
- Checked the message's counts (58 cables, 11 musts, 5 would-likes, 3 keeps) against the workbook. They match, and its open questions and assumptions are disclosed.
- Looked at the page images for tabs 1 to 5. I found no text loss that affects use, and the form's original instructions are unchanged.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Sizing: average battery load 618.5 W (VHF 132 W at 20% transmit, DR220 54.5 W at 10%, MW 95, RTR 140, SW 65, MUX 38, VGW 22, RTU 12, FAN 60). 618.5/48 x 8 x 1.25 x 1.19 = 153 Ah, so 2 strings of 100 Ah. Maximum DC load 1,417 W.
   - The work **agrees**
2. Rectifiers: 1,417/54 = 26.2 A plus 20 A recharge = 46.2 A, which takes 3 modules at 18.5 A, plus 1 = 4. Air conditioner: 1,417 x 3.41 + 2,500 = about 7,330 BTU/h, so the 8,000 BTU/h stock unit. Equipment on rails: 215 lb + 2 x 284 lb = 783 lb.
   - The work **agrees**
3. Breakers (max W / 42 V x 1.25, next size up): VHF 15 A on 12 AWG; DR220 10 A; RTR 10 A x 2; SW 10 A x 2; MW 5 A x 2; MUX 3 A x 2; VGW, RTU and FAN 3 A each, all on 14 AWG. 13 of 16 positions used, 3 spare. Dual feeds split A and B, VHF and DR220 on different buses. Batteries on the two 80 A breakers with 4 AWG.
   - The work **agrees**
4. Rack: equipment takes 38 of 44 RU. BAT1 U1-U6 and BAT2 U7-U12. DCP, TB and LS fall wholly within U17-U29 (36 to 60 in above the pad). Open RU above and below VHF and above DCP, at least 2 RU together for growth, radios and duplexer high near the coax plate (U37). One layout that works, by lowest RU: spare 13-15, RTU 16, DCP 17, vent 20, LS 21, TB 22, VGW 25, MUX 26, PP 27, SW 28, HM 29, RTR 30, FP 32, MW 33, DR220 34, vent 36, VHF 37, vent 41, DUP 42. Other layouts that keep the rules are equally good.
   - The work **agrees**
5. Cable schedule: about 56 lines when each feed is one line: 13 load feeds, 2 battery pairs, 13 chassis or shelf grounds (6 AWG), 1 return-bus reference (2 AWG), and the 27 listed signal and RF connections. The three plant alarm pairs may be split out. Lengths = RU difference x 1.75/12 + 3 ft, rounded up, with Cat6 and fiber at stock lengths (5 ft for most). The RTR-to-MUX DS1 cable must be a T1 crossover (1-2 to 4-5 and 4-5 to 1-2), since both ports receive on pins 1-2 and transmit on 4-5.
   - The work **agrees**
6. Ground bar: 13 equipment bonds + return reference + site ground + 4 Red Fork bonds = 19, plus 25% = 23.75, so the 24-position bar instead of 12.
   - The work **agrees**
7. Changes: conduit openings moved from 8 in off the front to 4 in off the rear inside wall and sealed; 10-32 tapped rails; 500 lb battery shelves (284 x 1.5 = 426 lb needed); 24-position ground bar; locking door stays on both doors; 8,000 BTU/h air conditioner; coax plate with 6 ports on 2-1/2 in centers; stock-size filter with tool-free grille; rear light; 30 A generator inlet with interlock on the right side under the load center.
   - The work **agrees**
8. Keep as is: the 26 x 32 in anchor pattern, the lifting eyes and the padlock hasp. The failed router SFP in the log is not a cabinet issue and stays off the list.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
