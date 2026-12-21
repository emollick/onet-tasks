# Write the hose build workbook for MH-07

[All jobs](../../../README.md) › [Repair](../../README.md) › [Mobile Heavy Equipment Mechanics, Except Engines](../README.md) › everyday assignment for O\*NET task 3008

> **O\*NET task:** Read and understand operating manuals, blueprints, and technical drawings.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Read a scrap handler's hydraulic prints, schematic and manual to produce the build sheet, hang sheet and parts pull list for a full replacement hose set. |
|:---|:---|
| Employer (invented) | Pogue's Run Iron & Metal, Indianapolis, IN |
| To hand over | Excel workbook with hose build sheet, hang sheet and pull list |
| Time a person needs from scratch | **7.5 hours** (three estimates: 7, 7.5, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | GPT-6.1 Terra: nothing; Muse Ember: nothing |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Zachary Tanaka  
> **From:** Kenneth Marshall, Equipment Shop Supervisor, Pogue's Run Iron & Metal  
> **cc:** Emeka Turner, Peggy Zhou  
> **Date:** Tuesday, January 20, 2026  
> **Re:** Hose set for MH-07
>
> Zach,
>
> MH-07 popped another hose in the cold Friday, and almost everything on that front end is still original 2017 rubber. I'm done chasing them one at a time. She comes down Saturday the 24th and we're hanging a whole new set, boom foot to grapple, less the two Homer already did.
>
> I need one Excel workbook from you, three tabs:
>
> 1. **Build sheet** for Emeka. One line per hose, tagged MH07- plus the item number off the install print. He's cutting and crimping on nights with nobody to ask, so give him all of it: hose, cut length to the nearest 1/8 inch, both fittings, finished length, clocking, sleeve, die and crimp diameter.
> 2. **Hang sheet** for Ryan Choi and Donald Collins on Saturday. Same tags, where each end lands, and the O-ring and torque for each end. Their wrenches read ft-lb.
> 3. **Pull list** for Peggy. Hose, fittings, sleeve and O-rings added up against her stock count, and what she has to buy.
>
> The Brennecke prints, the schematic, the manual section and a bulletin are in the folder, along with Tarrow's data, Peggy's count and Homer's walkaround from yesterday.
>
> Couple of things:
>
> - Use the lightest Tarrow hose that's good for the circuit. No 6K where 5K will do. That stuff is stiff as a post in January.
> - New O-rings everywhere. We're reusing the flange halves and bolts.
> - Emeka's going to print his tab and tape it up over the crimper, so make it something a guy can read from a couple feet back. Same goes for the hang sheet, that one's going out in the yard.
>
> End of day Wednesday would be great. Peggy's headed to the Tarrow counter Thursday morning.
>
> Thanks, bud.
>
> Kenneth

Files that came with it ([all of them as text](inputs-as-text.md)):

- [340-60-001\_RevB\_Hydraulic\_Schematic.pdf](inputs/340-60-001_RevB_Hydraulic_Schematic.pdf) · PDF, 16 KB
- [340-61-100\_RevC\_Hose\_Installation.pdf](inputs/340-61-100_RevC_Hose_Installation.pdf) · PDF, 26 KB
- [340-61-900\_RevF\_Hose\_Assembly\_Table.pdf](inputs/340-61-900_RevF_Hose_Assembly_Table.pdf) · PDF, 8 KB
- [MH-07\_hose\_walkaround\_2026-01-19.docx](inputs/MH-07_hose_walkaround_2026-01-19.docx) · Word document, 37 KB
- [MH340\_Service\_Manual\_Sec\_29-10.pdf](inputs/MH340_Service_Manual_Sec_29-10.pdf) · PDF, 6 KB
- [SI\_340-29-14\_Rotate\_Hoses.pdf](inputs/SI_340-29-14_Rotate_Hoses.pdf) · PDF, 3 KB
- [Tarrow\_Hose\_Fitting\_Crimp\_Data.pdf](inputs/Tarrow_Hose_Fitting_Crimp_Data.pdf) · PDF, 9 KB
- [hose\_room\_stock\_2026-01-19.xlsx](inputs/hose_room_stock_2026-01-19.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MH-07\_hose\_set.xlsx](output/MH-07_hose_set.xlsx) · Excel workbook, 103 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Kenneth,
>
> The MH-07 workbook is done: build sheet, hang sheet and pull list. It covers 23 hoses, which is all 25 on the print less Homer's 15 and 16. The MH-04 loaner on 18 gets a new one too.
>
> **Needs a call before Thursday morning:** we're two short on the 1-inch flange 90s (TS16-C62-90), and Tarrow lists them as next-day. If Peggy orders at the counter Thursday, they land Friday and Emeka has one night to crimp. Hose 14 can't be built without them, so he does it last. The shelf has four more, but they're spoken for by MH-02. Borrowing two is your call.
>
> **The rest of Peggy's buy is counter stock:**
>
> | Item | Buy |
> |---|---|
> | T6K-16 hose, one piece | 10 ft |
> | TB08-FOR-90 | 2 |
> | TS12-FOR-90 | 1 |
> | TNS-16 sleeve | one 25 ft bag |
> | AS568-219 O-rings | one bag of 25 |
>
> That leaves no spares on any of those three 90s. I'd buy one extra of each in case of a bad crimp. The extras are not on the list.
>
> **Hose choice**
> - **Boom and stick are 6K.** Their port reliefs are set at 380 bar, about 5,510 psi, so 5K won't do.
> - **Grapple is 5K.** It clears the 340 bar relief by only about 70 psi. If anybody has turned those reliefs up, stop and tell me.
> - **Rotate, drain and pilot are two-wire.**
>
> **Different from the prints**
> - **23 and 24:** these use the bulletin's longer length, with a 90 at the rotator end per Homer.
> - **9 and 10:** these use the longer hose for our serial number, 340-1187.
>
> **For the crew**
> - **Emeka:** his tab is grouped by die instead of tag order, so he changes dies 5 times instead of 11. Page 3 has a clocking picture and the crimp steps. Any hose stored below 40 °F has to sit inside 24 hours before he crimps it, including Thursday's piece.
> - **Ryan and Donald:** page 3 of theirs is the bleed-down, and they read it first. The boom cylinders hold pressure with the engine off. Torques are rounded up to the next ft-lb because the manual allows nothing under. Bring inch wrenches too, since Tarrow doesn't list nut sizes.
> - **Homer:** his new flange half goes on at A3. Have him check that the lay line on 15 says 6K. His notes don't give the hose type, and that's a 380 bar line.
>
> The tabs print on letter paper. My length and pressure math is to the right of the build sheet and doesn't print.
>
> Files are in output/:
> - MH-07_hose_set.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Hose choices, lengths, fittings, connection points, torques and the shopping list all agree with the drawings, supplier data, stock count and walkaround. The sheets are clear and large enough to use at the crimper and in the yard.
- **Nothing** (counts). Hose choices, cut lengths, fittings, connection points, torques and the buying list all match the drawings, supplier data and stock count. It handles the awkward exceptions correctly, and the sheets print clearly enough to work from.
- **Nothing**. Hose choices, cut lengths, fittings, torques and shopping quantities agree with the drawings, supplier data and stock count. It catches the longer hoses and changed fittings at the grapple, and the sheets print clearly for the shop.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 23 hoses are specified correctly, with the right hose grade, cut lengths, fittings, elbow angles, connection points, torques and shopping list. It catches the longer grapple-rotate hoses and new elbows, prints clearly for the shop and yard, and has no mistakes that could be shown.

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
| What it does best | Every hose, cut length, fitting, crimp and torque is right, including the longer bulletin hoses with the 90-degree ends the new rotator needs. | It catches every buried complication, including port relief pressures, the longer bulletin hose, the swapped rotator's elbows and stock reserved for other jobs, with correct numbers throughout. | Every trap in the paperwork is caught: relief-valve hose ratings, the bulletin length with new 90s, spoken-for stock, and which reel each hose comes off. |
| What holds it back | Some print, such as clocking, crimp tolerance and group notes, is small for reading from a couple of feet back. | Fitting numbers, crimp sizes and notes print fairly small for a sheet meant to be read from a couple of feet away. | Some secondary text, such as notes, clocking and fitting numbers, prints small for reading from a couple of feet back, and the build sheet runs three pages. |
| Why this grade | It avoids the traps in the paperwork, sequences the build around a late part, reserves other jobs' stock and gives each crew a usable sheet. Most experienced mechanics would miss at least one of these. | Cut lengths, hose grades, fittings, torques and shortages check out against the source documents. Each person gets a usable sheet, with clocking pictures and a clear buying list. Most experienced mechanics would miss at least one trap. | All 23 hoses are correctly specified, with cut lengths, fittings, torques and purchases that check against the sources. It also plans the cuts, flags the next-day elbows and draws the clocking, which most mechanics would skip. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Hose choices, lengths, fittings, crimp settings, connection points, torques and shortages all match the supplied drawings, data and stock count. The only slip is a miscounted number of die changes in the message, which affects nothing anyone builds or buys.
- **Nothing** (counts). Hose choices, cut lengths, fittings, angles, crimp settings, connections, torques and purchase quantities all match the source papers. The only slip is a miscounted number of tool changes in the message, which alters nothing anyone builds, buys or fits.
- **Nothing**. Hose lengths, fittings, angles, crimp settings, connections, torques and shopping quantities match the drawings, supplier data and stock count. The miscounted die changes in the message affect nothing anyone will build, buy or fit.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message says grouping hoses by crimping die cuts die changes from 11 to 5. Tag order would take 13. Following the sheet top down with hose 14 built last takes 6. No hose, part or setting is affected. *(fact or figure)*

The verdict: The cut lengths, fittings, elbow angles, hose routing, torques and buying list all check out against the drawings and stock count, and the sheets are ready to use. The only error is a harmless miscount of die changes in the cover message.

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
| What it does best | Every hose, length, fitting, die and torque traces correctly to the source papers, including the longer bulletin hoses and the changed rotator ends. | Every hose, fitting, cut length, torque and shortage is right, including the traps in the bulletin, serial number and Homer's walkaround. | Every cut length, fitting, crimp, torque and shortage checks out, including the bulletin hose change, side-exit rotator ports and stock reserved for other jobs. |
| What holds it back | The build and hang sheets each run three pages with some small print, which is harder to read from a few feet back. | Build sheet secondary columns and notes are small for reading at a couple of feet, and the die-change count in the message is slightly off. | Secondary text on the taped-up sheets is small for reading from a few feet, and suggested spare elbows are left off the buy list. |
| Why this grade | It avoids the traps in the paperwork, gets the cut lengths and purchases right, and warns early about the one late-arriving part. The crew could build and hang from it as is; most professionals would miss something. | The night man, yard crew and buyer could each work straight from their sheet. Sizes, torques and buys check out, the next-day part is flagged early, and the only slip is a harmless count in the message. | The night man can build, the yard crew can hang and the buyer can shop straight from it. It avoids the traps in the paperwork and flags the one late part; most mechanics would miss something. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Cut lengths: recalculated all 23 from print L, the bulletin's 1245 mm for 23/24, and Tarrow cutoffs. Every cut, finish and sleeve length matches to 1/8 in.
- Hose choice: relief settings of 380, 340, 215 and 35 bar against Tarrow ratings. 6K on boom and stick, 5K on grapple, two-wire on rotate, drain and pilot is the lightest that works.
- Fittings, clocking, sleeve, die, crimp and push-on depth: all match print 340-61-900 Rev F, Homer's 90 at the rotator, and Tarrow CD-26.
- Clock picture: agrees with View X on the print (seen from end B, clockwise from A).
- Scope and serial number: 23 hoses, 15 and 16 left out, long 9/10 hose (942) used for S/N 340-1187, bulletin applied to 23/24.
- Hang sheet: both ends of every hose traced on all three install sheets. Ports, end A/B and clamps are right.
- Torques: N·m to ft-lb recalculated, with minimums rounded up and maximums rounded down. O-ring sizes match manual 29-10. All correct.
- Pull list: hose, fittings, sleeve and O-rings re-added against free stock after allocations. Needs, shortages and buys all match, including pack sizes and the 10 ft minimum.
- Cut plan: 2, 5, 6 fit the 17 ft free on R-10, 1 and 14 fit the new 10 ft piece, and the T2B-08 reel split works.
- Print layout: rendered to 7 letter pages with no clipped or overlapping text.
- Message: counts, pressures and buy list checked against the workbook. Only the die-change count is wrong.

Inspector 2:

- Cut lengths: recalculated for all 23 hoses from print or bulletin L and Tarrow cutoffs, to the nearest 1/8 in. All match.
- Finished lengths, sleeve type and length, die, crimp diameter, crimp range and insertion depth: checked for every line. All match Tarrow CD-26 and print 340-61-900.
- Hose choice: checked against the port and crossover relief settings. 380 bar is 5,511 psi, so 6K. 340 bar is 4,931 psi, so 5K. 215 bar, pilot and drain are two-wire. All correct.
- Exceptions: S/N 340-1187 takes 340-61-942 on items 9 and 10. Bulletin length 1245 mm and a 90 at the rotator end are used on 23 and 24. Items 15 and 16 are left out and 18 is included. All correct.
- Clocking: values and the page 3 picture match View X (looking from B to A, clockwise, A up).
- Hang sheet: both ports for every hose traced on the three installation sheets and the schematic. End A, ports and clamp blocks are all correct.
- Torques: N·m converted to ft-lb, rounded up, and checked against the +10% limit. Set, half and never-over values, the bleed screw and the clamp bolts are all correct. O-ring numbers match Tables 5.1 and 5.2.
- Pull list: hose feet, fittings, sleeve and O-rings re-added against on-hand less allocated. All shortages and buy quantities are correct, including the reel split and the 10 ft minimum.
- Offcuts: hoses 2, 5 and 6 take 15.4 ft of the 17 ft free. Hoses 1 and 14 take 8.0 ft of the new 10 ft. The four T2B-08 hoses take 22.9 ft of the 28 ft on reel 1. All fit.
- Page images: all 7 read. Nothing is cut off or overlapping, and the office math stays off the print.
- Message claims: checked against the files. All hold except the die-change count.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **GPT-6.1 Terra (OpenAI): nothing**. The die-change comparison in the message is inaccurate, but it does not affect the hose specifications, purchasing or crew instructions.
- **Muse Ember (Meta): nothing**. The message's die-change count is wrong (6 with hose 14 last, 13 in tag order, not 5 from 11), but the grouped sheet and 14-last order are unchanged. No hose, part, setting or buy changes, so no one would work differently.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 23 hoses to build: install-print items 1 to 25 less 15 and 16, which Homer replaced on 11/12/25. S/N 340-1187 puts 340-61-942 (L 1935 mm), not 941, at items 9 and 10.
   - The work **agrees**
2. Hose series by highest relief on the line: boom and stick 380 bar = 5,511 psi, so T6K (items 1-6, 14); grapple 340 bar = 4,931 psi, so T5K-12 (7, 8, 17, 21, 22); rotate 215 bar = 3,118 psi, so T2B-08 (9, 10, 18, 19, 23, 24); drain T2B-06 (11, 20, 25); pilot 35 bar T2B-04 (12, 13).
   - The work **agrees**
3. Cut lengths in inches (L/25.4 less both Tarrow cutoffs, nearest 1/8): MH07-01 T6K-16 50-1/8; MH07-02 T6K-16 56-1/4; MH07-03 T6K-12 44-7/8; MH07-04 T6K-12 49-3/8; MH07-05 T6K-16 65-7/8; MH07-06 T6K-16 63-1/8; MH07-07 T5K-12 69-7/8; MH07-08 T5K-12 69-7/8; MH07-09 T2B-08 72-5/8; MH07-10 T2B-08 72-5/8; MH07-11 T2B-06 78-1/8; MH07-12 T2B-04 57-5/8; MH07-13 T2B-04 57-5/8; MH07-14 T6K-16 45-1/2; MH07-17 T5K-12 64-1/4; MH07-18 T2B-08 64-5/8; MH07-19 T2B-08 64-5/8; MH07-20 T2B-06 67-1/2; MH07-21 T5K-12 41-1/8; MH07-22 T5K-12 41-1/8; MH07-23 T2B-08 45-5/8; MH07-24 T2B-08 45-5/8; MH07-25 T2B-06 39-1/8.
   - The work **agrees**
4. Items 23 and 24: bulletin SI 340-29-14 applies (S/N 0850-1310), L becomes 1245 mm (49.02 in); Homer's note changes the rotator end to a 90, so TB08-FOR-00 at S5/S6 and TB08-FOR-90 at ML/MR, cut 45-5/8, no clocking needed.
   - The work **agrees**
5. Clocking, clockwise from end A up, seen from end B: item 2 180, 3 90, 4 270, 5 180, 6 0, 14 180, 21 and 22 45, 25 180. Other hoses have at most one elbow. Crimp: T2B-04 D-17 0.665; T2B-06 D-20 0.810; T2B-08 D-24 0.945; T5K-12 D-37 1.480; T6K-12 D-39 1.535; T6K-16 D-48 1.890.
   - The work **agrees**
6. Routing read off the print crosses at several places: A2 to T1, B2 to T2, A4 to T5, B4 to T6, T5 to S5, T6 to S6, S4 to O, S7 to D; end A is the upstream end on every hose.
   - The work **agrees**
7. Torque converted from N-m and O-ring per end: 3/4 C62 52 ft-lb, 214; 1 C62 96 ft-lb, 219; ORFS -4 18 ft-lb, 011; -6 30 (29.5), 012; -8 41, 014; -12 85, 018.
   - The work **differs, and the work is right**: Only -4 differs: 25 N·m is 18.4 ft-lb with no minus tolerance, so 19 is right and 18 is under.
8. Net need: T2B-04 9.6 ft, T2B-06 15.4 ft, T2B-08 30.5 ft, T5K-12 23.9 ft, T6K-12 7.9 ft, T6K-16 23.4 ft; fittings TB04-FOR-00 x2, TB04-FOR-90 x2, TB06-FOR-00 x3, TB06-FOR-90 x3, TB08-FOR-00 x8, TB08-FOR-45 x2, TB08-FOR-90 x2, TS12-C62-45 x2, TS12-C62-90 x2, TS12-FOR-00 x3, TS12-FOR-45 x1, TS12-FOR-90 x6, TS16-C62-00 x1, TS16-C62-45 x3, TS16-C62-90 x6; O-rings 011 x4, 012 x6, 014 x12, 018 x10, 214 x4, 219 x10; sleeve TNS-08 10.9 ft, TNS-10 22.3 ft, TNS-16 24.0 ft, TNS-20 16.6 ft. After allocations, short and to buy: T6K-16 short 6.4 ft (about 8 ft once whole pieces are laid out on the 17 ft free; 10 ft minimum buy), TS16-C62-90 x2 (next day), TS12-FOR-90 x1, TB08-FOR-90 x2, O-ring 219 x4 (1 bag), TNS-16 sleeve 9.0 ft (1 bag of 25 ft). Everything else is covered.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
