# Update the Cell 2 robot manual

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Robotics Engineers](../README.md) › everyday assignment for O\*NET task 16514

> **O\*NET task:** Document robotic application development, maintenance, or changes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Bring a yearbook plant's carton-packing robot manual up to date after eight months of changes, including a new pad station and a new padded-cover product. |
|:---|:---|
| Employer (invented) | Mockingbird Yearbooks, Dallas, TX |
| To hand over | Revised robot application manual, Rev D (Word document) |
| Time a person needs from scratch | **13 hours** (three estimates: 11, 13, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Randy Schultz <rschultz@mockingbirdyearbooks.com>  
> **To:** Robotics Engineering  
> **Date:** Monday, November 16, 2026, 8:12 AM  
> **Subject:** Fwd: Cell 2 manual is still Rev C
>
> Morning! Karen's right, this one got away from us (her note is below). Jacob has been changing Cell 2 since March and the manual never moved. Could you do Rev D? The whole manual, same Word document, brought up to what the cell runs today and ready for Silvia and me to sign.
>
> You should have everything:
>
> - the Rev C manual
> - Jacob's printouts of the programs and of the registers and I/O, from last Thursday. If you're wondering what's current, go by these
> - the Cell 2 change log
> - Silvia's safety change record for the pad drawer
> - the new layout drawing, just swap the picture
> - Jacob's email on the pad station, which he says is "basically the manual already." It isn't, but it's good
>
> Pads and padded covers are both new since Rev C, so those need a proper write-up. The new packers will be running both from day one.
>
> Date it November 20 and leave the signature boxes empty for us. I need the .docx by end of day Friday the 20th. No PDF, Karen makes that once it's signed. Gripper drawing GP-02 is in the drawing system already, so just point to it.
>
> Thanks, I owe you a coffee, or a yearbook. We have a few.
>
> Randy
>
> ---------- Forwarded message ----------  
> **From:** Karen Adams <kadams@mockingbirdyearbooks.com>  
> **To:** Randy Schultz  
> **Cc:** Betty Reyes, Steven Romero  
> **Date:** Friday, November 13, 2026, 3:41 PM  
> **Subject:** Cell 2 manual is still Rev C
>
> Hi Randy,
>
> Betty was about to print ENG-RB02-01 for the seasonal packer class on November 30. Steven looked it over and says it still has people clearing the count on the pendant for a short last carton, and there's nothing in it about pads.
>
> Can we get a Rev D before then? The usual rules are in section 1.3. Betty's training sheets point to the section numbers, so please keep those where they are.
>
> Thanks,  
> Karen  
> Document Control

Files that came with it ([all of them as text](inputs-as-text.md)):

- [C2-LAY-01\_rev4.png](inputs/C2-LAY-01_rev4.png) · picture, 150 KB
- [Cell2\_change\_log.xlsx](inputs/Cell2_change_log.xlsx) · Excel workbook, 9 KB
- [ENG-RB02-01\_Cell2\_robot\_manual\_RevC.docx](inputs/ENG-RB02-01_Cell2_robot_manual_RevC.docx) · Word document, 164 KB
- [Jacob\_pad\_station\_email.eml](inputs/Jacob_pad_station_email.eml) · email, 4 KB
- [RB02\_TP\_programs\_2026-11-12.txt](inputs/RB02_TP_programs_2026-11-12.txt) · text, 17 KB
- [RB02\_registers\_IO\_2026-11-12.txt](inputs/RB02_registers_IO_2026-11-12.txt) · text, 7 KB
- [SCR-26-07\_pad\_drawer\_DCS.pdf](inputs/SCR-26-07_pad_drawer_DCS.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ENG-RB02-01\_Cell2\_robot\_manual\_RevD.docx](output/ENG-RB02-01_Cell2_robot_manual_RevD.docx) · Word document, 193 KB

ENG-RB02-01\_Cell2\_robot\_manual\_RevD.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="ENG-RB02-01_Cell2_robot_manual_RevD.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="ENG-RB02-01_Cell2_robot_manual_RevD.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Randy,
>
> Rev D is done in the same Word document, dated November 20, with the signature and date boxes empty. It covers change log lines C2-035 to C2-055, and the values follow Jacob's November 12 printouts.
>
> **Before you and Silvia sign**
>
> 1. **The pad drawer's green lamp may light while the gripper is still in DCS zone 3.** PAD_TOP turns on "clear of pads" (DO[109]) at its position above the magazine. I work that out to about X -157, Y -956, Z 515 in world coordinates, and zone 3 goes up to Z 700.
>    - On alarm 7 the robot stops right there. A packer who opens the drawer on a green lamp to load pads can also get SRVO-402 (No.3).
>    - Zone 3 still does its job, and shutting the drawer, RESET and START should clear both alarms. Section 8.5 tells the packers this.
>    - SCR-26-07 says the lamp means the robot is clear, so Silvia and Jacob should check this at the cell.
> 2. **The cup change position doesn't look like it points at the gate.** PR[8] has J1 at 62°. On the layout that points northeast, and the gate is on the west side. The manual has the printed angles and says "at the gate", as Jacob and the change log do. Please have him confirm it.
>
> **For Betty and Karen**
> - All existing section, table and figure numbers are unchanged.
> - The new sections are 2.5 Top pads, 2.6 Padded covers, 3.4 Pad drawer, 5.9 Top pad program, 7.6 to 7.8 (loading pads, changing pad size, running without pads), 8.4 Carton flap in the way and 8.5 No pad picked. Table 2-4 is also new.
> - 7.4 Short last carton keeps its number and now says it no longer applies.
>
> **What I added that wasn't in your files**
> - 9.2: check that nobody is in the cell before running MNT_POS.
> - 3.4: the pad drawer is not a way into the cell.
> - 7.8: turn Pads back On once pads are in. Nothing I had says whether OP-2 does that by itself.
>
> I made the layout picture slightly smaller and tightened the contents page so each fits. I checked the pages in LibreOffice, not Word. Before Karen makes the PDF, she should right-click the contents list and choose Update Field, in case the page numbers shift.
>
> Files are in /work/output:
> - ENG-RB02-01_Cell2_robot_manual_RevD.docx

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

- **Nothing**. The manual matches the robot printouts, change log and safety record, keeps the section numbers, explains pads and padded covers clearly, and leaves the signature boxes empty. It is ready to sign.
- **Nothing** (counts). The manual matches the controller printouts, safety record and change log. Section numbers stayed put, pads and padded covers are properly explained, the new drawing is in, and the signature boxes are empty. It can go for signing.
- **Nothing**. The manual matches the controller printouts, safety record and change log. Section numbers stayed put, pads and padded covers are properly written up, and the signature boxes are empty. It can go straight to signing.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The manual matches the robot's current programs, settings and safety record, keeps every old section number, and explains pads and padded covers clearly for new packers. No mistakes were found, and it is ready to sign.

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
| What it does best | Every setting, register, signal, safety number and alarm matches the November 12 printouts, while the old section numbers stay where the training sheets expect them. | Every value, alarm and procedure matches the latest controller printouts, while section numbers stay fixed and the manual's own revision rules are followed. | Every value, alarm and procedure matches the current controller printouts, while the old section numbers stay put and the new pad work is clearly explained. |
| What holds it back | The Rev D history entry is one dense block, and nothing outside the manual points the signers to what they should check. | The dense revision entry lumps minor value changes together, and no cover note points the two signers to what needs checking. | The Rev D history entry is dense, and a few tables and step lists split across pages. |
| Why this grade | The whole manual matches how the cell runs today, follows the plant's own revision rules, and gives new packers clear steps for pads and padded covers. Most professionals would miss several of these scattered changes. | The whole manual now matches how the cell runs, including the easily missed changes. New packers get clear, safe steps for pads and padded covers. It can be signed as it stands; most professionals would miss a few items. | The whole manual is correctly updated, follows the house rules and is ready to sign. It even warns that opening the drawer after a failed pad pick can trigger a second safety stop, which most engineers would miss. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The manual matches the controller printouts, change log and safety record, keeps the old section numbers, and explains pads and padded covers clearly. It is ready to sign; the two flagged questions concern the cell itself.
- **Nothing** (counts). The manual matches the controller printouts, safety record and change log. Pads and padded covers are properly explained, old section numbers are kept, and signature boxes are empty. The message flags two cell questions, but the manual can be signed.
- **Nothing**. The manual matches the robot's current printouts, change log and safety record, keeps the old numbering, and explains pads and padded covers clearly. It is ready to sign, and two oddities in the cell itself are honestly flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The manual matches the controller printouts, change log and safety record throughout, keeps the old section numbers, and explains pads and padded covers clearly. No mistakes were found, and the message rightly flags a misleading drawer lamp to check before signing.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every value matches the controller printouts, and it catches that the drawer's green lamp can light while the robot is still inside the safety zone. | Every value matches the controller printouts, and it catches that the pad drawer's green lamp can light while the robot is still inside the safety zone. | Every setting matches the controller printouts, and it spots that the drawer's green lamp can light while the gripper is still inside the safety zone. |
| What holds it back | The green lamp conflict is spelled out only in the message, while the manual still tells packers that green means the robot is clear. | Pages were checked only in LibreOffice, and two cell questions, the lamp and the cup change position, still need confirming before signing. | The lamp conflict and doubtful cup-change position are raised only in the message, so two points need checking at the cell before signing. |
| Why this grade | The whole manual now matches what the robot runs, keeps the company's numbering rules, and gives new packers clear pad steps. It also flags two real safety and position questions before signing, which most engineers would miss. | The whole manual is correctly updated, keeps the section numbers training depends on, and explains pads and padded covers plainly for new packers. It also warns the signers about a real safety question most people would miss. | The whole manual is correctly updated, old section numbers are kept, and new packers get clear pad and padded-cover instructions. It also warns the signers about two real problems in the source files that most engineers would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Frames, payloads, joint positions, style settings, speeds and register set values checked against the Nov 12 printouts: all match, including PR[8], UFRAME 3 and 4, UTOOL 1 and R[24].
- DI, DO, GI, GO, RI and RO tables checked against the I/O printout: names, bit ranges and spare points match, and retired points are marked 'Spare (was ...)'.
- Sequence in 5.3 and 5.9 traced line by line through MAIN, SET\_STYL, PK\_CONV, PL\_CTN, PL\_REJ and PAD\_TOP: try counts, alarm order, the recheck of DI[110], odd-count rounding and the pad height formula are right.
- Alarm recoveries 5, 6, 7 and 8 traced through the jumps after each UALM: the instructions work as written, including Pads Off followed by RESET and START.
- DCS zones and signature numbers checked against SCR-26-07 and the controller printout: match. The yearly check cites the correct tests, 3 and 6.
- Books per minute recalculated from the C2-054 timings: 8.7, 8.5, 8.1 and 7.0 are correct.
- Change log C2-035 to C2-055 walked line by line: every change that affects the manual is in it, and the reverted trial C2-045/046 is correctly left at 1000 mm/s.
- Pad sizes, stock numbers, spares, PM intervals and packer steps checked against Jacob's email and the log: match.
- Rev C and Rev D text compared: existing section, table and figure numbers are unchanged, new sections and Table 2-4 sit at the end of their chapters, and 7.4 and VAC\_B\_ON follow the rules in 1.3.
- Message claim on the green lamp recalculated: ABOVE PADS works out to X -156.7, Y -955.7, Z 515.2, which is inside zone 3. The claim is correct and was disclosed.
- Message claim on PR[8] checked: J1 at 62 degrees points northeast on the layout while the gate is west. This is a fair query and was disclosed.
- Document rendered to 16 pages: contents page numbers match, footer shows Rev D 11/20/2026, signature boxes are empty, the embedded layout is identical to the rev 4 file, and nothing is cut off or overlapping.

Inspector 2:

- Frames, payloads, DCS zones and signature numbers (Tables 3-1, 3-2, 4-1 to 4-3) checked against the Nov 12 printout and SCR-26-07: all match.
- Style settings (Table 5-2) checked against SET\_STYL for styles 1 to 4: all 28 values match.
- Rates recalculated from C2-054: 8.7, 8.5, 8.1 and 7.0 books per minute are right. The 6.5 s pad time is right.
- Speeds in Table 5-3 traced to PK\_CONV, PL\_CTN, PAD\_TOP, GO\_HOME and MNT\_POS: all match.
- Sequence in 5.3 and PAD\_TOP description in 5.9 traced line by line through the programs (quantity read, flap check, pad retry, pad height, skip logic): correct.
- Size 7 turn pattern worked out from R[24]=2: two layers spines out, then two in, as written in 5.5.
- Register and I/O tables checked point by point, including the 'Spare (was ...)' and 'Deleted' rules in 1.3: correct.
- Change log C2-035 to C2-055 checked line by line. All relevant changes are included, and the reverted 1200 mm/s trial is correctly left out.
- Pad sizes, stock numbers, loading, alarms 6 to 8, PM tasks and spares checked against Jacob's email, the change log and the SCR: match.
- Section, table and figure numbers compared with Rev C: all kept. New sections are at the ends of their chapters, and 7.4 is kept with its one-line note.
- Cover date, footer, document properties, empty signature boxes and revision history row checked: correct for Rev D, 11/20/2026.
- Layout picture is byte-identical to the supplied C2-LAY-01 rev 4, and the caption is updated.
- Contents page numbers checked against a fresh 16-page render: match. No clipped or overlapping content found.
- Message claim about PAD\_TOP P[1] recalculated: world X -156.7, Y -955.7, Z 515.2, which is inside zone 3 as the message says. The J1 = 62 degrees direction warning is also sound.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Style settings (Table 5-2) from SET\_STYL: dwell R[22] 0.15 / 0.15 / 0.20 s for styles 1-3; max layers R[25] 12 / 8 / 6; new turn-every-N row R[24] 2 / 1 / 1. New style 4 padded: spacing 243, dwell 0.45, place speed 250, turn every 1, max layers 5, gap 1, center X 156. Spacing, speed, gap and center for styles 1-3 unchanged. Size 7 turns spines every 2 layers.
   - The work **agrees**
2. Setup values from the 12-Nov printout: UTOOL 1 Z 204.5 (was 182.0); UFRAME 3 -165.2, 806.4, 22.5; new UFRAME 4 -378.4, -1103.0, 35.2, R 0.3; payload 1 4.70 kg (0.0, 0.8, 11.6 cm), payload 2 7.40 kg (0.0, 0.5, 16.2 cm), heaviest book 2.7 kg; R[9]=8, R[11]=3, R[32]=2; PR[8] CUP CHANGE 62, 15, -12, 0, -45, 90.
   - The work **agrees**
3. I/O and programs: new DI[104] FLAPS CLEAR, DI[109] PAD DRAWER SHUT, DI[110] PAD REQUIRED, DO[109] CLEAR OF PADS. RI[2], RO[3] and R[12] marked Spare (was ...), VAC\_B\_ON marked Deleted, PAD\_TOP and MNT\_POS added. RI[1]/RO[1] are now VACUUM OK / VACUUM ON on one circuit, six 40 mm bellows cups on plate GP-02.
   - The work **agrees**
4. Carton quantity GI[3] is read and checked against the layer limit in MAIN at the start of every carton (C2-036), so 7.4 Short last carton no longer applies: heading and number kept, one line saying not used since Rev D. 5.3, the R[3] row and alarm 5 text change to match.
   - The work **agrees**
5. DCS: zone 3 restricted, -450,-1200,0 to 150,-650,700, power-off stop, off when SPI[3] pad drawer shut. Signatures Total 1847203961, Base 906115274 (unchanged, 11-JUN-24), Pos./Speed 2310874455, I/O connect 1129640387, set 08-OCT-26. Printout and SCR-26-07 agree. Guarding text, SRVO-402 (No.3) and the yearly safety check (SS-29, zone 3) follow.
   - The work **agrees**
6. New alarms 6 CARTON FLAP IN THE WAY (after 2 s, robot still holding a book over CV-21), 7 NO PAD PICKED (2 tries; Pads Off on OP-2 then RESET, START skips the pad), 8 PAD DRAWER OPEN. Alarm 1 now comes after 3 tries.
   - The work **agrees**
7. Rates from C2-054: 6.9, 7.1, 7.4, 8.6 s per book = 8.7, 8.5, 8.1, 7.0 books per minute; a pad adds 6.5 s per carton. C-8 carton inside depth is 12 in. Lift after pick stays 1000 mm/s because the C2-045 trial was reversed by C2-046. Pad search speed is 60 mm/s. Cups every 5 weeks, stock 40-1187, keep 12.
   - The work **agrees**
8. Revision control: Rev D, 11/20/2026 on cover and footer, history row covering C2-035 to C2-055 with sections listed, signatures blank, layout picture rev 4, related documents updated (GP-02, SCR-26-07). Existing section and table numbers do not move; new material goes at the end of its chapter (such as 5.9 pad station, 7.6 loading pads).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
