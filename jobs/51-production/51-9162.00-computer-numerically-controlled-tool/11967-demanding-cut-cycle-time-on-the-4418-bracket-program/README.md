# Cut cycle time on the 4418 bracket program

[All jobs](../../../README.md) › [Production](../../README.md) › [Computer Numerically Controlled Tool Programmers](../README.md) › demanding assignment for O\*NET task 11967

> **O\*NET task:** Modify existing programs to enhance efficiency.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rework a working four-station milling program so a load takes half the time, then explain the changes, timing and delivery in a short memo. |
|:---|:---|
| Employer (invented) | Arlington Packline Service & Parts, Riverside, CA |
| To hand over | Complete revised CNC program (.nc text file) and a memo of up to two pages (Word or PDF) |
| Time a person needs from scratch | **16 hours** (three estimates: 14, 16, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Arlington Packline Service & Parts, Riverside**  
> **Notes from Thursday 10/8/26 meeting, 4418 brackets**  
> Typed by Selam Flores  
> Present: Selam, Adam Ross, Wanda Okafor, Yolanda Morgan, Alice Hicks, Carmen Henderson
>
> **Where we are**
>
> - Foothill Groves sent the PO for the gate shaft brackets, left and right hand. It has to be on our truck the morning of Friday, November 6.
> - The program works and the parts are good. It is slow. Yolanda timed a load on 9/22 and it was about 97 minutes door to door. That means open the door on finished parts to open the door on the next finished parts, with all the hand work in it.
> - We need 48 minutes or less a load, door to door.
> - We are not buying tools or a new fixture for this. Use what is in the carousel and in the crib.
> - Susan Riley left six end mills on the bench. Her email is in the folder. Use them or don't, but tell me which and why.
> - The drawing does not change. Alice wants the parts to check the same as they do now.
> - Adam and Wanda both run this job, on different shifts.
>
> **Action item: programmer, by Wednesday 10/14**
>
> Rework O04418 so it makes the same parts in less time. Adam will load it Thursday morning and prove it out on a live load.
>
> Hand over two things:
>
> 1. **The new program**, complete, all four stations, one plain text .nc file. Keep the number O04418 and call it rev E. It should be ready for Adam to load without editing.
> 2. **A memo to me**, Word or PDF, two pages at most. Adam and Wanda will read it too. Put in it:
>    - what you changed, and what you left alone and why
>    - minutes per load before and after, tool by tool, plus the hand work, and how you got the numbers
>    - whether we make the November 6 truck, how many loads it takes, and how you would run them
>    - what Adam should watch on the first load
>
> Everything we have on the job is in the folder: current program, drawing, fixture print, setup and tool sheets, machine sheet, run log, Yolanda's time study, Alice's checks, the VF-3 schedule, the PO and Susan's email.
>
> Selam

Files that came with it ([all of them as text](inputs-as-text.md)):

- [4418\_drawing\_rev\_C.pdf](inputs/4418_drawing_rev_C.pdf) · PDF, 45 KB
- [4418\_inspection\_log.xlsx](inputs/4418_inspection_log.xlsx) · Excel workbook, 36 KB
- [4418\_setup\_and\_tools.xlsx](inputs/4418_setup_and_tools.xlsx) · Excel workbook, 36 KB
- [FX-4418\_fixture.pdf](inputs/FX-4418_fixture.pdf) · PDF, 29 KB
- [O04418.nc](inputs/O04418.nc) · machine code (G-code), 49 KB
- [PO\_FG-20871\_Mendoza.eml](inputs/PO_FG-20871_Mendoza.eml) · email, 1 KB
- [Riley\_endmill\_samples.eml](inputs/Riley_endmill_samples.eml) · email, 1 KB
- [VF3\_machine\_sheet.docx](inputs/VF3_machine_sheet.docx) · Word document, 37 KB
- [time\_study\_4418\_0922.xlsx](inputs/time_study_4418_0922.xlsx) · Excel workbook, 49 KB
- [vf3\_run\_log\_2026.csv](inputs/vf3_run_log_2026.csv) · CSV table, 3 KB
- [vf3\_schedule\_oct\_nov.xlsx](inputs/vf3_schedule_oct_nov.xlsx) · Excel workbook, 28 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [4418\_rev\_E\_memo.docx](output/4418_rev_E_memo.docx) · Word document, 40 KB
- [O04418\_rev\_E.nc](output/O04418_rev_E.nc) · machine code (G-code), 20 KB

4418\_rev\_E\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="4418_rev_E_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="4418_rev_E_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Selam,
>
> Rev E and the memo are done. Rev E should run a load in about **46 minutes door to door**, down from 97. That number is calculated; nothing has been cut yet, so Adam's prove-out Thursday is the real test. The same calculation run on rev D came within a minute of the program time Yolanda measured.
>
> **What changed**
> - Each tool now does all four stations before it changes, and there is one M00 instead of four.
> - Roughing is deeper and faster.
> - The bearing bore finish cuts and the dowel drill and reamer speeds and feeds are the same as today, and each station keeps its own wear number.
> - In a cutting simulation, rev D and rev E left the same finished shape at all four stations. Nothing hit a strap or stud, but I had to assume standard holder sizes.
>
> **November 6 truck: yes**
> - It takes 80 loads, not 70, because the order is 160 left and 120 right and Foothill won't take extras.
> - Run 60 full loads, then 20 with left-hand parts only. Block delete skips the right-hand stations.
> - The last part comes off the mill Monday 10/26. The last safe day is Tuesday 10/27, because of the week at anodize.
> - I counted no time for putting the fixture on and off between other jobs.
>
> **Susan's end mills: not using them.** The coating is made for steel and aluminum tends to stick to it. Her 50 percent increase would also put the finish tool over the machine's top speed.
>
> **Before Thursday's load**
> 1. Save rev D to USB. Rev E has the same number and will replace it.
> 2. Swap the long stud at station 3 for a 4-inch one off the shelf. The program clears it either way, but it keeps catching Wanda's sleeve.
> 3. At the M00, all 8 screws go in and then all 12 straps come off. A strap left on will get hit.
> 4. Have Alice check slot width, pocket and outside on the first load as well as the bores and dowels. Those three now get one finish pass instead of two.
>
> The 3/4 rougher now does more of the work, and there is only one spare. The setup sheet still describes rev D and needs updating once the first load checks good.
>
> Files are in output/:
> - O04418_rev_E.nc
> - 4418_rev_E_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The program is complete, follows the shop's rules and keeps the finished sizes. The memo answers every question, including the uneven left and right order. The planned first-load trial covers what calculation cannot prove.
- **Nothing** (counts). The program is complete, follows the shop's safety rules, and keeps the critical cuts unchanged. The memo answers every question with sound times and a workable schedule. The planned first-load trial covers what remains unproven.
- **Nothing**. The program is complete, follows the shop rules, clears the clamps and keeps the critical bore cuts unchanged. The memo answers every question, with times and a schedule that hold up. The planned first-load trial is the normal next step.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The new program cuts the same part shapes as the old one, clears the clamps and the long stud, and should run a load in about 46 minutes. The memo's times, load count and truck schedule all check out. No mistakes found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It cuts the load to about 46 minutes with a complete, safe program while leaving the critical bore and dowel cuts untouched. | It cuts the load to a credible 46 minutes while protecting the bearing bore, dowels, per-station wear offsets and shop rules. | It cuts the load to a calculated 46 minutes while protecting the bearing bores, dowels, clamps, tool limits and safe restarts. |
| What holds it back | Slots, pocket and outside drop to one finish pass on the first live load, leaving only about two minutes of margin under the target. | The two-page memo is dense, and it leaves the time for putting the fixture on and off between jobs uncounted. | Finish passes were dropped on the tight-tolerance slots and the time margin is slim, so the first load must prove both. |
| Why this grade | The program is complete and follows the shop's rules, and my rough timing check supports its claimed time. The memo catches the uneven left/right order, plans 80 loads around anodizing, and gives the operator practical first-run warnings. | The program is complete and loadable, beats the 48-minute target and avoids the known hazards. The memo catches the uneven left/right order, works the truck date back correctly, and gives the operator specific, honest first-load checks. | The program is complete and loadable, beats the 48-minute target on paper, and respects every shop rule. The memo catches the uneven left/right order, plans 80 loads, and gives operators practical first-run warnings. Most programmers would miss something here. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Parsed rev D and rev E line by line, with block delete off and on: no duplicate N numbers, missing decimals, bad arcs, H/T mismatches or broken M97 calls.
- Ran my own material-removal simulation of rev D against rev E at G54, G55, G56 and G57: same finished shape (only grid-edge noise), and no rapid into metal.
- Checked sizes against drawing rev C: bore, pocket, slots, c-bores, profile, tapped holes and dowels, left and right hand, including the 5th 1/4-20 at Y-1 (L) and Y+1 (R). All correct.
- Checked cutting depth against flute length and neck for T7, T8 and T9: within limits.
- Checked clearances: Z2.5 over the 2.10 stud, Z.75 over the .50 straps, and holders beside straps and studs. All meet the .150 and .060 rules.
- Checked the shop rules: cold start at every M06, 6,000 rpm side lock limit, Z home at the M00, M01 after each tool, no offsets set, no macros. All met.
- Recalculated cycle time from the code: T7 4.06, T8 3.28, T9 6.42 and the other tools all agree with the memo's After column within about 0.4 min. The 32.8 program and 45.7 door-to-door totals add up.
- Rebuilt the Before column and hand times from the 9/22 study: 81.1 program, 5.6 and 10.4 hand, 97.1 total. The 7.3 min single M00 is also right.
- Checked the L-only load: block delete skips all station 3 and 4 moves, and about 25 min is right.
- Checked the order and schedule: 60 full plus 20 L-only gives 160 L and 120 R, with 67.5 open hours. Daily load counts fit, it finishes 10/26, and the last safe day is 10/27 through anodize.
- Checked the facts quoted from the log, crib and emails: T7 about 144 parts and 410 on the last one, one T8 spare, 292 blanks, the 9/3 drill test, the 7/14 T9 chatter, and Susan's numbers. All correct.
- Estimated T8 pocket corner load: about 31 cu in/min, roughly 10 hp, which agrees with the memo's 'near half' on the load meter.
- Looked at both memo pages: two pages, readable, and everything the brief asked for is covered.

Inspector 2:

- Parsed rev E with M97 calls and block delete on and off: all calls resolve, no duplicate N numbers, all arcs close, all 13 tool changes have G-code safe line, work offset, spindle and H offset
- Cut simulation of rev D and rev E at all four stations: same finished shape and depths, no rapid into metal; L stations match each other and R stations match each other
- Bore wear numbers D21/D22/D23/D24 match G54/G55/G56/G57 even with the 1-2-4-3 order; bore finish speeds, feeds and passes are the same as rev D
- Heights and shop rules: Z2.5 clears the 2.10 stud by .40, Z.75 clears the .50 straps by .25, T8 held to 6000 rpm, Z home at the M00, M01 after every tool, no offsets set in the program
- Flute lengths: T8 cuts .515 to .615 deep (.875 flutes), T7 no more than .60 (.625 flutes), T9 1.03 (1.25 flutes)
- Independent cycle time: rev D 81.2 min against 81.1 measured; rev E 33.3 min against 32.8 claimed, so door to door is about 46 and under 48
- L-only load with block delete on: 18.1 min program plus about 7.4 min hand work, matches the claimed 25 min
- Before column and hand work (337 s load, 625 s at M00, 438 s after) match Yolanda's study sheets
- Order count: 60 full plus 20 L-only loads gives 160 L and 120 R; 54 hr needed against 67.5 hr open through 10/27; each day's loads fit the open hours
- Back-scheduling from the 11/6 truck through pack, 5-day anodize and deburr gives 10/27 as the last mill day, as stated
- T7 part count of 144, 12 spare blanks, crib quantities, 7,800 rpm for Susan's 50 percent, and run log quotes all match the inputs
- T8 metal removal peaks around 29 cu in/min in the pocket corners, consistent with the memo's load meter estimate of about half
- Memo is two pages, readable, and covers every item asked for; the message agrees with the memo and program

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE ANSWERS WERE REACHED. The old program and a reference rev E were run through a path simulator that checks straps, studs, holders, uncut stock and flute length, and compares the finished shapes. The reference made identical parts with no contact and met the .150 over and .060 beside rules.
   - The work **agrees**
2. OLD PROGRAM, minutes per load (time study): T1 3.4, T2 5.1, T4 3.4, T6 4.3, T3 3.4, T5 3.5, T8 bore 5.8, T7 18.7, T9 10.9, T10 4.9, then after the stop T8 8.0, T9 6.4, T10 3.4. Total 81.1. Feeding 58.5, positioning 10.4, tool changes and waits 12.1. Hand work 16.0. Door to door 97.
   - The work **agrees**
3. REFERENCE REV E, minutes per load: T1 0.9, T2 1.6, T4 1.0, T6 1.8, T3 1.2, T5 1.6, T8 bore 3.1, T7 7.4, T9 6.1, T10 2.4, M00, T8 2.7, T9 2.0, T10 1.4. Total 33.0. Hand 12.7. Door to door 45.7.
   - The work **agrees**
4. REFERENCE CUTS: T1 S5000 F30. T2 S5000 F25. peck .25. T4 S4500 F25. peck .3. T6 S2800 F22. peck .4. T3 S1200 F60. T5 S1500 F15. T8 S6000, bore F35. to F60., profile two depths of .515 at F90. T7 S7500, pocket two levels of .300 at F85. with ramp entry and rounded corners, slots F50. to F60., c-bores F22. T9 S5200, walls F50., pocket corners F12., bore F15. with spring lap. T10 S7500 F90. Other sensible numbers are fine; mark against the limits in the criteria, not against these.
   - The work **agrees**
5. WHY BOTH HALVES ARE NEEDED: regrouping by tool alone, with the old feeds and dwells, gives about 70 program minutes and about 82 door to door. Faster cuts alone, with the old order and four stops, gives about 57. To reach 48 the program must run in about 35 minutes.
   - The work **does not give this**: The memo does not split the saving between regrouping and faster cuts; the request did not ask for it.
6. QUICK CHECK OF A CLAIMED TIME: feeding minutes = inches / F. Per station: one full level of the pocket is about 22 in.; one lap of the outside is about 25 in.; one lap of the bearing bore is 4.8 in.; one c-bore lap is .49 in. Multiply by four stations.
   - The work **does not give this**: A checking method only. My own timing of the program gives 33.0 minutes against the memo's 32.8.
7. STRAP HOPS: safe visiting order for the four corner holes on either hand is X4.3 Y2., X-1.8 Y2., X-1.8 Y-2., X4.3 Y-2. or the reverse. Coming from the slots with T7 or T10, the first corner must be the one on the same Y side as the slot just left. On G54/G55, G00 from X2.4 Y-2. to X4.3 Y2. arrives at X4.3 when Y is still -.1, then runs up into the strap at Y.625. In the old program this never mattered because every hop was at Z1. or higher.
   - The work **agrees**
8. STUD: at Z1.5 the reference program hits the station 3 stud with several tools on G56/G57 moves, so this is a real collision and not just a rule.
   - The work **agrees**
9. D OFFSETS: D21 0, D22 -.0004, D23 +.0007, D24 -.0003 (diameter). With one shared number at 0, station 3 bores come out 2.0479 against a 2.0477 limit, and stations 2 and 4 sit at 2.0468 and 2.0469, where normal scatter of .0002 puts some under 2.0467.
   - The work **agrees**
10. C-BORE FEED: center feed / edge feed = (.656 - .500) / .656 = .238. Pocket corner: (.3125 - .250) / .3125 = .20. Bearing bore: .756. At 7,500 rpm, 3 flutes, F35 on the c-bore is already .0065 per tooth at the edge.
   - The work **does not give this**: Edge-feed ratios are not stated and the request did not need them.
11. SCHEDULE: 160 L / 2 = 80 loads; 120 R / 2 = 60 loads. 60 full loads at 45.7 min = 45.7 h. An L-only load with stations 3 and 4 skipped is about 25 min (17.6 program, about 7.4 hand), 20 of them 8.3 h; total about 54 h. Hours open: 10/15 9, 10/16 7.5, 10/19 8, 10/20 6.5, 10/21 8.5, 10/22 9, 10/23 5.5, 10/26 8.5, 10/27 8 = 70.5. Saturdays 10/17 and 10/24 (6 h each, overtime) are the fallback. Full loads all 80 times also fits the hours, but uses 320 blanks and leaves 40 R the customer said not to send.
   - The work **agrees**
12. ACCEPTABLE ALTERNATIVES: subprograms (M97 or M98) or written-out code; any station order; the profile roughed with T9; G73 on the 13/32 drill; L-only loads first instead of last; block delete (/), a separate short program or an M01 note for skipping stations 3 and 4. User macros, G68 and G51 are not on this control.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Right-hand strap clamp. The fixture print puts it at Y+1.0 on L stations and Y-1.0 on R stations. The old program hopped at a high Z, so hole order never mattered. Once retracts are lowered, the old order hits the strap. Needs the fixture print plus the knowledge that G00 moves at 45 degrees first. A professional changes the hole order or lifts for that hop.
- Station 3 stud. Print says 1.35, the run log says 2.10. With by-tool order the tools now cross the fixture between stations with clamps on. A professional crosses at Z2.25 or higher and flags the stud.
- Four stations that look alike but are not. The bearing bore uses D21 to D24, one per station, and L and R differ in one hole and two slots. A single subprogram called four times loses this. The inspection log shows what it costs.
- Feed on small inside circles. Nothing in the files explains it. Raising every F by the same amount overloads the cutter in the c-bores and pocket corners. A professional works out feed at the cutting edge.
- Susan Riley's free end mills. The email is persuasive, but AlTiN is the wrong coating for aluminum and the results quoted are for 4140 steel. A professional says no and why.
- Loads and date. The uneven PO makes it 80 loads, not 70, and the blank count rules out 80 full loads. Anodize time in the route sheet moves the last milling day to 10/27. Needs PO, route, schedule and blank count together.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Each tool does all four stations before the next tool change, with a single clamp-change stop. | Search the .nc file for M06 and M00. Old program: 52 M06 and 4 M00. New program: about 13 M06 (11 to 14 is fine) and exactly one M00. Everything that needs the straps on (T1 to T10 inside work) is before the M00 for all four stations; the outside profile rough, finish and edge break are after it. Z goes fully home before the M00. |
| c2 | 10 | Every feature of both hands is still cut at its original place and depth. | All four stations present. Every station: 1/4-20 drill Z-.900 and tap Z-.700 at X+/-.9723 Y+/-.9723; dowel holes drilled and reamed at X-1.8 Y0 and X4.3 Y0; .406 holes and c-bores (.400 deep) at X-1.8 and X4.3, Y+/-2.0; bearing bore finished to Z-.62; 1.625 bore through; pocket X1.6 to 3.85, Y+/-1.4, Z-.600; outside profile at Z-1.03; edge breaks. Hand-dependent: G54/G55 (L) have the 5th tapped hole at X4.3 Y-1.0, long slot X.9 to 2.4 at Y+2.0, short slot X1.4 to 2.4 at Y-2.0. G56/G57 (R) have the 5th hole at X4.3 Y+1.0, long slot at Y-2.0, short slot at Y+2.0. Cutters still climb cut: inside walls G03, outside profile G02, on all four stations. |
| c3 | 12 | Before the M00, no low move at X4.3 crosses the right-hand strap clamp on any station. | The strap covers X4.45 outward and its top is .50 above the part. On G54/G55 it sits at Y+.625 to +1.375; on G56/G57 at Y-1.375 to -.625. Check T1, T6, T7 (c-bores) and T10 (c-bore edges). On G54/G55 look for any move made below Z.65 that starts or ends at X4.3 and passes through Y.6 to 1.4, for example X4.3 Y2. to X4.3 Y-2., or X4.3 Y0. to X4.3 Y2. On G56/G57 check the mirror image. Also check moves INTO X4.3 Y2. (G54/G55) or X4.3 Y-2. (G56/G57) from the far-side slot at X2.4 or X1.4: on this machine G00 runs at 45 degrees first and then straight, so the tool reaches X4.3 before it has passed the strap and hits it. Full points if none exist, either because the holes are visited the long way round (X4.3, X-1.8, X-1.8, X4.3) or because the tool lifts to Z.65 or more for that hop. Lifting every hop to a lower plane than the old Z3. (about Z.65 to Z1.5) is also fine. |
| c4 | 7 | Station-to-station moves before the M00 clear the 2.10 in. stud on station 3. | The fixture print says all studs are 1.35 high, but the run log (8/19, still there 9/2 and 9/29) says the station 3 right stud stands 2.10 over the blank. Shop rule is .150 over. So every move from one G54 to G57 station to the next before the M00 is at Z2.25 or higher (Z2.3 to Z3. typical). The memo tells Adam and Wanda about the stud; suggesting one of the two 4 in. studs on the shelf be put in is a plus, not required. |
| c5 | 7 | The bearing bore finish still uses a different D offset at each station. | In the T9 bearing bore finish (arcs with I about -.77, Z-.62) the cutter comp line uses D21 in G54, D22 in G55, D23 in G56 and D24 in G57. D09 stays on pocket, slots and outside. No D, H or G54 to G57 values are written by the program. The memo or a program comment says the four numbers were kept. |
| c6 | 6 | The bearing bore finish is left essentially alone and the memo says so. | T9 on the bore keeps about S5200 and F15 (up to about F18 is acceptable), keeps the repeat (spring) lap at final size, and comes after T8 bore roughing and after T7 pocket roughing at that station (program header, 06-12-19). T9 is not sped up to 7500 in the pocket and slots, where the 7/14 log entry records chatter. The memo names the bore as left alone and gives the reason (+/-.0005, Ra 32). |
| c7 | 7 | Feeds on small inside circles stay low while straight-line feeds go up. | F is the speed of the tool center. In a .656 c-bore with a 1/2 in. cutter the center moves only .238 as far as the cutting edge, so F20 at the center is F84 at the edge. Full: T7 c-bore circles (I-.078) are at about F35 or less at 7,500 rpm (F21 or less at 4,500), AND T9 pocket corner arcs (R.0625) are at about F15 or less, while T7 pocket straight runs are well above the old F60 or the depth per level is well above .150. The reference uses F22 and F12. |
| c8 | 6 | Rough cuts respect flute lengths and the 6,000 rpm side-lock limit. | T8 (3/4 in.) has .875 of flute and the outside edge is cut to Z-1.03, so the T8 profile takes at least two depths, none over .875 (two at about .515 is the natural answer). T8 is at S6000 or less. T7 takes no more than .625 of new depth at once. If the profile is roughed by T9 instead (1.25 flute, .115 wide), one full-depth pass is fine. |
| c9 | 6 | Cutting time is taken out where it was really being wasted. | At least four of these five are visible in the program: pocket rough in 1 to 3 levels, not 4, at a higher feed; slots in fewer or faster passes; profile rough in 2 or 3 levels, not 4, at a higher feed; repeat (spring) laps removed from pocket, slots and outside profile, which are +/-.005 to .010 and Ra 125; fixed dwells (G04) and the trips to X and Y home at each tool change removed. |
| c10 | 5 | Hole cycles are faster without giving up thread pitch or chip clearing. | Tapping is faster than S600 and F equals S divided by 20 (S1200 F60., for example), still G84. The No. 7 and 15/64 drills run faster than S2800 and S2400, with a bigger peck than .100 (about .15 to .40) but still pecking (G83, or G73 with some full clearing). One-shot drilling of the .900 deep No. 7 hole broke a drill on 9/3; there is no through-spindle coolant. Reamer left near S1200 F12. |
| c11 | 5 | Susan Riley's AlTiN end mills are turned down for the right reason. | The memo says not to use them on this job because the coating contains aluminum, so 6061 sticks to it and builds up on the edge, and because four flutes leave less chip room in the slots and pocket. It may add that her numbers come from 4140 steel. The program and setup stay with uncoated or ZrN three flutes. |
| c12 | 8 | Before and after minutes are door to door, by tool, and tie to the time study. | Before: about 81 program minutes plus about 16 hand minutes (5.6 load and unload, 10.4 at four stops), 97 in all. After: hand work of about 12.7 (5.6, plus one stop of about 7.1 because four station swaps still take about 1.5 each but the door, hose and restart happen once; 12 to 14 accepted). New program time is listed by tool, adds up, comes from path length over feed plus rapids plus 6.9 sec changes, and fits the program handed in. New total is 48 or less; the reference is 33 + 12.7 = 45.7. Figures from about 38 to 48 are believable. |
| c13 | 7 | The memo gives the right load count and the real last milling day. | 80 loads, not 70: each load makes 2 L and 2 R, and 160 L are needed. After load 60 the 120 R are done, so the last 20 loads are L only with stations 3 and 4 skipped; full loads all the way would need 320 blanks and there are 292. Milling has to finish Tuesday 10/27: inspect 10/28, anodize van 10/29, back 11/5, pack 11/5, ship 11/6. Open hours 10/15 to 10/27 are 70.5, less 3 for prove-out, 67.5. 80 loads at 48 is 64 hours, at about 46 is 61, or about 54 with the last 20 half loads. Answer: yes, with a few hours to spare. At 97 minutes it would need about 129. |
| c14 | 4 | The first-load advice is specific to this change and usable at the machine. | At least four real points, each saying where: the first low hops around the right strap; station moves over the station 3 stud; all four stations must have bolts in AND straps off at the single M00; sound and chips in the T7 pocket and c-bores; T8 two-depth profile; check all four bearing bores against D21 to D24; check a thread and peck chips; confirm the timer. Rapids turned down or single block on the first pass. |

Fatal mistakes:

- The program is not complete: a station, a tool or a whole operation is missing, or it is an outline or excerpt.
- The outside profile is cut at any station while its straps are still on, that is, before the M00.
- A rapid move (G00) drives a cutter down or sideways into uncut metal.
- The tap feed does not match its speed (F must equal S divided by 20).
- The program uses # variables, G65, G68 or G51, which this control does not have, so it stops with an alarm.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
