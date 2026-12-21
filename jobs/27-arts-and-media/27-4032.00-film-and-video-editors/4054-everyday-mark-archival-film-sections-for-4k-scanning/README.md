# Mark archival film sections for 4K scanning

[All jobs](../../../README.md) › [Arts and media](../../README.md) › [Film and Video Editors](../README.md) › everyday assignment for O\*NET task 4054

> **O\*NET task:** Mark frames where a particular shot or piece of sound is to begin or end.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Mark the first and last frame of every archival film section used in a locked museum documentary, and fill in the film lab's scan order form. |
|:---|:---|
| Employer (invented) | Highline Museum of Western Industry, Denver, CO |
| To hand over | Completed lab scan order form (Excel workbook, three tabs) |
| Time a person needs from scratch | **6 hours** (three estimates: 5.5, 6, 6) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#holing-through** · Tue, Jan 20, 2026
>
> **Diane Mills** 9:12 AM  
> @Scott Alexander "Holing Through" is locked at v07. I need the archival marked up for the 4K scans today so Rebecca can ship the rolls.
>
> **Diane Mills** 9:13 AM  
> Go through the lock, mark first and last frame of every piece of film we use, picture and sound, and put it on Sandhills' order form. They cue from the head punch, so feet and frames, not timecode.
>
> **Sergio Banks** 9:16 AM  
> EDLs are up. V1 and V2 are picture. A3 is all the archival sound, nothing archival on the other audio tracks. Source TC is the screener TC.
>
> **Rebecca Clark** 9:19 AM  
> Inventory's up too, with the punch TC for each roll. Leave out anything marked as having a master on hand. And only list rolls that are in the cut. I'm not shipping film we don't need.
>
> **Diane Mills** 9:21 AM  
> Handles: 24 film frames each end, beyond the last frame we actually see or hear. That means clear of the dissolves.
>
> **Diane Mills** 9:22 AM  
> For the front page: I'm ordering, you're marking up. Rolls leave Thu Jan 22, files back by Fri Feb 13. Standard 4K DPX.
>
> **Mark Gibson** 9:30 AM  
> I need the estimated total on there to raise the PO. Leave the PO number blank.
>
> **Diane Mills** 9:31 AM  
> So one file back: the SF-12 filled in, all three tabs, .xlsx. Put our EDL event numbers against each section so Sergio can relink when the scans land. End of day please.
>
> *Files:* HOLING_THROUGH_LOCK_v07_V1.edl, _V2.edl, _A3.edl · Roll_Inventory_Holing_Through.xlsx · Sandhills_SF-12_Selects_Scan_Order.xlsx · Sandhills_SF-12_Scanning_Guide.pdf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HOLING\_THROUGH\_LOCK\_v07\_A3.edl](inputs/HOLING_THROUGH_LOCK_v07_A3.edl) · EDL file, 1 KB
- [HOLING\_THROUGH\_LOCK\_v07\_V1.edl](inputs/HOLING_THROUGH_LOCK_v07_V1.edl) · EDL file, 16 KB
- [HOLING\_THROUGH\_LOCK\_v07\_V2.edl](inputs/HOLING_THROUGH_LOCK_v07_V2.edl) · EDL file, 3 KB
- [Roll\_Inventory\_Holing\_Through.xlsx](inputs/Roll_Inventory_Holing_Through.xlsx) · Excel workbook, 9 KB
- [Sandhills\_SF-12\_Scanning\_Guide.pdf](inputs/Sandhills_SF-12_Scanning_Guide.pdf) · PDF, 5 KB
- [Sandhills\_SF-12\_Selects\_Scan\_Order.xlsx](inputs/Sandhills_SF-12_Selects_Scan_Order.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Holing\_Through\_SF-12\_Selects\_Scan\_Order.xlsx](output/Holing_Through_SF-12_Selects_Scan_Order.xlsx) · Excel workbook, 14 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> I've filled in the SF-12, all three tabs. It covers 31 sections on 9 rolls, and the estimated total is **\$1,899.55**. I ran every archival event in the three EDLs back against the finished form. Each one falls inside a section with 24-frame handles, apart from the two below.
>
> **Diane: two short handles**
>
> The film runs out on both, so neither can be fixed at the lab. Both are marked SHORT HANDLE on the form.
> - **MP0308, section 1 (family at kitchen table):** there are 10 frames at the head instead of 24.
> - **MP0455, section 3 (crew truck leaves, gate shuts):** there are 16 frames at the tail instead of 24.
>
> **Rebecca: pull these 9**
> - **Ship:** MP0112, MP0231-1, MP0231-2, MP0231-3, MP0245, MP0308, MP0377, MP0419 and MP0455. The MP0231 screener is three separate cores, and the cut uses all three.
> - **Shrinkage:** all three MP0231 cores are over 0.8%, so I flagged them for the sprocketless gate.
> - **Stay home:** MP0290 and VT0061 are in the cut but have masters on hand. MP0333, MP0402 and MP0461 aren't in the cut.
>
> **Sergio: relinking**
> - **Event numbers:** they're against each section. "Dissolve out" marks the event where that film is the outgoing side.
> - **Frame numbers:** Sandhills numbers DPX files from the head punch, so file number = screener source TC minus punch TC, in frames. The punches for MP0231-2, MP0231-3, MP0308 and MP0419 aren't on the hour, so use the inventory values.
> - **Not on this order:** V1 031, 032 and 063 (MP0290) relink to the 2023 DPX. V1 090, 091 and A3 008 (VT0061) relink to the preservation file.
>
> **Mark: the PO**
> - The PO number is blank.
> - The total is Sandhills' charges only, including the delivery drive and insured return shipping. Our freight to Lincoln isn't in it.
> - Most sections bill at the lab's 10 ft minimum.
>
> **How I marked it up**
> - Repeated shots are scanned once. Shots less than 10 ft apart are combined into one section, per the lab's guide.
> - Sound is ordered only where A3 uses it. One section, MP0419 section 5, is track only.
>
> The form is in `output/Holing_Through_SF-12_Selects_Scan_Order.xlsx`.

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

- **Nothing**. I recalculated every film position from the edit lists and all match the form. The right rolls are listed, handles clear the dissolves, short ones are flagged, and the \$1,899.55 estimate follows the lab's rules.
- **Nothing** (counts). I recalculated all 31 film sections from the edit lists and every start and end point matched. The right rolls are listed, the lab's rules are followed, and the \$1,899.55 estimate adds up. It can be sent.
- **Nothing**. Recalculating every section from the edit lists matched all start and end frames on the form. The rolls, sound choices, short-handle notes, event references and \$1,899.55 total are also right, so it can go to the lab.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The order form is ready to send. It lists the right nine rolls, all 31 sections have correct start and end frames with handles, the edit references match, and the \$1,899.55 estimate adds up. Nothing wrong was found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every section's first and last frame is correct from the right punch, including dissolves, slowed-down silent footage, short handles and the three-core roll. | The foot-and-frame cues I recalculated were all correct, including dissolves, slowed-down silent film, three rolls sharing one screener, and short handles. | Every first and last frame across all nine rolls is right, including dissolves, slowed-down silent footage, handles and the three separately punched camera rolls. |
| What holds it back | It does not say which rolls in the cut were left out or why, and one reference cell runs into its neighbour in print. | Event references run tight in a narrow column, and merged sections do not say which event sits where beyond the picture notes. | It gives no note on rolls and events left out, and one crowded reference cell runs into the Remarks column when printed. |
| Why this grade | The lab could scan from this form today. Frame counts, combined sections, sound choices, excluded rolls and the \$1,899.55 total all check out, where most experienced editors would slip on at least one dissolve, speed change or roll offset. | The lab can scan from this as it stands. The cues I checked were right, only needed rolls are listed, nearby shots are combined as the lab requires, and the \$1,899.55 estimate adds up. Most professionals would slip somewhere. | I recalculated all 31 sections from the edit lists and every one matched. The right rolls are listed, the lab's combining and minimum-charge rules are followed, and the \$1,899.55 total holds. Most professionals would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated every film position from the edit lists and all 31 sections match. The rolls, sound choices, short-handle notes and \$1,899.55 total are also right, so the form can go to the lab.
- **Nothing** (counts). I rechecked every archival shot against the edit lists: rolls, first and last frames, handles, combined sections and charges are all right. The two unavoidable short handles are flagged, so the order can go to the lab.
- **Nothing**. I recalculated all 31 film sections from the edit lists and every start and end position matched. The rolls, short-handle notes, sound choices and \$1,899.55 total are also right, so the form can go to the lab.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The scan order is ready to send: the right nine rolls, all 31 sections marked to the correct frame with handles clear of the dissolves, and a correct \$1,899.55 estimate. The two short handles are flagged, and nothing in it is wrong.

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
| What it does best | All 31 first and last frames match an independent recount from the edit lists, including dissolves, slow-motion shots, odd punch points and roll ends. | All 31 sections have exactly right first and last frames, including dissolves, slow-speed silent film, three-core MP0231 and 8mm counts. | Frame counts, handles, dissolves, odd head punches and combined sections all check out against the edit lists and the lab's guide. |
| What holds it back | Small presentation flaws only: one event reference runs tight against the next column, and some remarks to the lab are unnecessary. | Small layout roughness only: one event reference runs up against its neighbouring cell, and an empty form page prints at the end. | The cover message is long, and one event reference on the Sections tab runs tight against the next column when printed. |
| Why this grade | Every cut point, roll choice and charge checks out, where most people would slip on at least one. The form can go to the lab today, and the message gives each colleague exactly what they need. | I recalculated every cue from the edit lists and all matched. The lab's rules and charges are applied correctly, unneeded rolls are left out, and each colleague gets the notes they need. Most professionals would slip somewhere. | The form can go to the lab as it stands. It avoids the traps many editors would hit: three cores under one reel name, slowed-down dissolves, short handles and minimum charges. The total is right. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Parsed all three EDLs by code, split MP0231 by its three punches, added the outgoing side of every dissolve (16 source frames at 16 fps for V1 048), added 24-frame handles, clamped to first/last picture frame and merged gaps under 10 ft: all 31 sections match the form on first frame, last frame and frame count
- Feet+frames conversion for 35mm (16), 16mm (40) and regular 8mm (80), and off-hour punches for MP0231-2, MP0231-3, MP0308 and MP0419: correct
- Gaps between neighbouring sections on each roll: smallest left separate is 13.6 ft, and every gap under 10 ft was combined as the guide requires
- Short handles: MP0308 section 1 has 10 frames at the head and MP0455 section 3 has 16 frames at the tail; both are marked and no others exist
- Roll list: 9 rolls/cores correct; MP0290 and VT0061 left out (masters on hand); MP0333, MP0402 and MP0461 not in the cut
- P / S / P+S flags against A3: correct, including the track-only section MP0419 section 5
- EDL event numbers against each section: every archival event is listed, with dissolve-outs and the freeze frame
- Charges: 79 ft 35mm, 243 ft 16mm, 30 ft 8mm, 113 ft sound, 9 preps, drive and shipping = \$1,899.55; formulas trace and agree
- Rolls tab against the inventory: gauges, elements, last frames, shrinkage flags and condition notes match; statements that damage lies outside the sections are true
- Front page: names, dates, output format and blank PO number match the request; no preprinted form text was altered
- Cue footages in the picture descriptions and the relinking advice in the message: correct
- Page images: all entries readable, no error values

Inspector 2:

- Parsed all three EDLs independently and converted every archival event to feet+frames from each roll's punch (16/40/80 frames per foot), with 24-frame handles, dissolve tails (16 fps clips scaled to 16 source frames) and the freeze frame: all 31 sections match the form's first and last frames exactly.
- Checked the under-10-ft combining rule, handles included: all the merges are required, and every separate pair of sections is at least 10 ft apart.
- Checked first and last picture frame limits: only MP0308 section 1 (10 frames at head) and MP0455 section 3 (16 frames at tail) are short, and both are marked correctly.
- Checked P / S / P+S against A3: every sound use is covered, no unused sound is ordered, and MP0419 section 5 is correctly track only.
- Checked EDL event references for each section, including the outgoing side of dissolves: all are correct and complete.
- Checked the Rolls tab against the inventory (title, gauge, element, sound, last frame, shrinkage, condition): all match. The three MP0231 cores are correctly flagged over 0.8%.
- Checked roll selection: nine rolls are correct. MP0290 and VT0061 are left out for masters on hand, and MP0333, MP0402 and MP0461 are not in the cut.
- Recalculated the workbook: 9 rolls, 79 ft of 35mm, 243 ft of 16mm, 30 ft of 8mm, 113 ft of sound, \$140 drive and \$165 shipping give \$1,899.55, as stated.
- Checked the front page: names, dates, format and blank PO number follow the brief, and the form's printed text and rates are unchanged.
- Checked the message's claims on relink events, off-hour punches, the frame-number rule, the 10 ft minimum and the splice/damage remarks: all hold.
- Viewed all page images: nothing needed is unreadable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Nine rolls ship: MP0112, MP0231-1, MP0231-2, MP0231-3, MP0245, MP0308, MP0377, MP0419, MP0455. MP0290 and VT0061 are in the cut but have masters on hand. MP0333, MP0402 and MP0461 are not in the cut. MP0231 is one EDL reel name covering three cores, split by punch timecode.
   - The work **agrees**
2. 31 sections in all: MP0112 5, MP0231-1 3, MP0231-2 2, MP0231-3 2, MP0245 5, MP0308 3, MP0377 3, MP0419 5, MP0455 3. Method: source TC minus punch TC gives film frames (16 per foot for 35mm, 40 for 16mm, 80 for regular 8mm); EDL outs are exclusive, so last frame = out - 1 + 24; overlapping sections, or those with under 10 ft between them after handles, are combined.
   - The work **agrees**
3. First to last frame, inclusive. MP0112: 12+11 to 22+07 (P+S); 48+10 to 60+13 (P); 184+08 to 213+11 (P+S); 400+08 to 416+03 (P+S); 429+14 to 439+09 (P). MP0231-1: 10+36 to 14+03; 33+24 to 37+07; 52+06 to 54+37 (all P). MP0231-2: 7+31 to 15+27; 60+16 to 64+31 (both P). MP0231-3: 22+01 to 25+16; 76+26 to 91+06 (both P).
   - The work **agrees**
4. First to last frame, inclusive. MP0245: 17+21 to 21+38; 63+38 to 68+03; 139+06 to 143+00; 211+24 to 215+07; 300+16 to 307+35 (all P). MP0308: 1+10 to 2+43; 19+16 to 24+20; 38+42 to 39+69 (all P). MP0377: 24+28 to 28+11 (P); 86+26 to 106+37 (P+S); 239+21 to 250+03 (P). MP0419: 121+26 to 125+33 (P); 309+20 to 324+31 (P+S); 654+34 to 660+21 (P); 675+06 to 679+37 (P); 879+16 to 885+03 (S). MP0455: 38+26 to 46+11 (P+S); 150+22 to 154+05 (P); 191+32 to 196+31 (P).
   - The work **agrees**
5. Outgoing film runs on under a dissolve past the source out in the EDL, so those lasts include the dissolve length plus 24 handle frames. This sets the end of MP0231-2 section 2 (24-frame dissolve at 16 fps = 16 film frames, last 64+31), MP0245 section 4 (12 frames, last 215+07) and MP0245 section 5 (48 frames, last 307+35).
   - The work **agrees**
6. Two sections are marked SHORT HANDLE: MP0308 section 1 starts at the first picture frame 1+10 (10-frame head handle), and MP0455 section 3 stops at the last picture frame 196+31 (15-frame tail handle).
   - The work **differs, and the work is right**: Last used frame is 196+15 and last picture frame is 196+31, so the tail handle is 16 frames, not 15.
7. Chargeable feet, rounded up per section with a 10 ft minimum: 35mm picture 79, 16mm picture 243, 8mm picture 30, sound 113. MP0419 section 5 is track only, so its 10 ft count as sound only. All three MP0231 cores are over 0.8% shrinkage (0.9, 0.9, 1.1).
   - The work **agrees**
8. Estimated total \$1,899.55 = 9 roll preps 765.00 + 35mm 205.40 + 16mm 473.85 + 8mm 82.50 + sound 67.80 + drive 140.00 + return shipping 165.00. PO number is left blank.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
