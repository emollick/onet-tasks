# Revise the manifold machining programs after trouble

[All jobs](../../../README.md) › [Production](../../README.md) › [Computer Numerically Controlled Tool Operators](../README.md) › demanding assignment for O\*NET task 11939

> **O\*NET task:** Modify cutting programs to account for problems encountered during operation, and save modified programs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn two weeks of operator workarounds into corrected machine programs for a right-hand and left-hand valve manifold, with a change record the operators can follow. |
|:---|:---|
| Employer (invented) | Cabresto Block Press Co., Questa, NM |
| To hand over | Revised .NC program files for both manifolds, any new subprogram, and a change record of up to three pages (Word or PDF) |
| Time a person needs from scratch | **11 hours** (three estimates: 11, 11, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Christine Rivera <crivera@cabrestoblockpress.com>  
> **To:** Alan Guzman <aguzman@cabrestoblockpress.com>  
> **Cc:** Andre Warren, Noah Hughes, Gary Hunt, Layla Garza  
> **Date:** Thursday, August 20, 2026, 10:52 AM  
> **Subject:** 1187 manifold programs, need them today
>
> Alan,
>
> Between meetings so this is quick. The valve manifold has been a fight for 14 parts. Andre and Noah have kept it going with the override knobs, hand edits and offsets, and I can't have it live in their heads any more. Amy posted the programs and she's out until after Labor Day, so it's you.
>
> I need the fixes put into the programs properly and saved as new revisions:
>
> - RH, O1187. Andre loads it at 6 tomorrow morning for the other 16.
> - LH, O1188. It hasn't cut a chip yet. Noah puts the first one on Monday, 20 pieces. I don't want to learn all the same lessons over again on that one.
>
> It has to run at 100 percent with nobody standing at the knobs. Nicole sold the truck date on 41 minutes a part, door closed to door open, and that goes for both hands. We're well over that right now. I can't buy anything before Monday, so use what's in the crib. The part stays as Layla drew it.
>
> Everything's in the folder: Amy's released programs, what Noah punched off the control last night, the shared subs, directory and offsets, the run log, Gary's measurements, the drawing, Isabella's setup sheets, crib stock and SP-07.
>
> What I want back:
>
> 1. The .NC files, complete and ready to load, named and marked the way SP-07 says. Both main programs, plus any sub you had to make or change.
> 2. One change record, Word or PDF, three pages tops. What you changed and why, what you left alone and why, what has to be set on the machine before each one runs, and the cycle time you expect for each hand. Andre and Noah will be working from it at the machine. Gary is reading it too, he has the 14 on his rack and wants to know where they stand.
>
> I'm with the bank until 3 and then on the phone with the Taos dealer, so don't wait on me for anything. If you have to make a call, make it and write it down.
>
> Thanks,  
> Christine

Files that came with it ([all of them as text](inputs-as-text.md)):

- [1187RH\_INSPECTION\_SN001-014.csv](inputs/1187RH_INSPECTION_SN001-014.csv) · CSV table, 17 KB
- [1187RH\_RUN\_LOG.xlsx](inputs/1187RH_RUN_LOG.xlsx) · Excel workbook, 9 KB
- [40-1187\_DRAWING\_REV\_E.pdf](inputs/40-1187_DRAWING_REV_E.pdf) · PDF, 22 KB
- [CRIB\_STOCK\_082026.csv](inputs/CRIB_STOCK_082026.csv) · CSV table, 1 KB
- [FX-1187\_SETUP\_SHEETS.pdf](inputs/FX-1187_SETUP_SHEETS.pdf) · PDF, 7 KB
- [HMC1\_DIRECTORY\_081926.TXT](inputs/HMC1_DIRECTORY_081926.TXT) · text, 2 KB
- [HMC1\_OFFSETS\_081926.TXT](inputs/HMC1_OFFSETS_081926.TXT) · text, 1 KB
- [O1187\_C.NC](inputs/O1187_C.NC) · machine code (G-code), 5 KB
- [O1187\_HMC1\_PUNCH\_081926.NC](inputs/O1187_HMC1_PUNCH_081926.NC) · machine code (G-code), 6 KB
- [O1188\_A.NC](inputs/O1188_A.NC) · machine code (G-code), 5 KB
- [SP-07\_CNC\_PROGRAM\_CONTROL.docx](inputs/SP-07_CNC_PROGRAM_CONTROL.docx) · Word document, 37 KB
- [SUBS\_8000\_HMC1.NC](inputs/SUBS_8000_HMC1.NC) · machine code (G-code), 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [40-1187\_CHANGE\_RECORD\_082026.pdf](output/40-1187_CHANGE_RECORD_082026.pdf) · PDF, 14 KB
- [O1187\_D.NC](output/O1187_D.NC) · machine code (G-code), 7 KB
- [O1188\_B.NC](output/O1188_B.NC) · machine code (G-code), 7 KB
- [O7187\_A.NC](output/O7187_A.NC) · machine code (G-code), 1 KB

40-1187\_CHANGE\_RECORD\_082026.pdf (the first 2 of 3 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="40-1187_CHANGE_RECORD_082026.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="40-1187_CHANGE_RECORD_082026.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Christine,
>
> Both programs are ready to load, with one new sub and a three-page change record. They are set to run at 100 percent with nobody at the knobs, using only what's in the crib. I checked them on a back-plot against the drawing, clamp studs and tool list, but they haven't cut metal. Gary should measure the first part of each hand before the second one is cut.
>
> | | Expected cycle | Sold |
> |---|---|---|
> | RH, O1187 Rev D | 39:40 | 41:00 |
> | LH, O1188 Rev B | 40:10 (estimate, never timed) | 41:00 |
>
> **You need to know**
> - **The RH order is short.** None of the 14 on Gary's rack meets the drawing. SN001 to 003 can be reworked to print. With tomorrow's 16 that makes 19 good against 30, so you are 11 short unless Layla accepts some of the others.
> - **I recommend scrapping SN006 to 014.** SN006 has the broken tap in it. On 007 to 014, drilling the 3/8 holes .100 deeper left about .037 of wall to a pressure passage, where the drawing wants .100. SN004 and 005 are for Layla to decide.
> - **The old LH program would have hit the clamp studs** with nine tools. Rev B clears them.
> - **Check the 22 relief blocks (40-0930).** The log has no entry taking the manifold offsets out before they ran. Gary should check them before they go anywhere.
>
> **Before 6 tomorrow**
> - **Warm-up:** Andre starts the 20-minute spindle warm-up at 5:40, or the first part starts at 6:20. The cold spindle is why the first part each day came out shallow.
> - **Offsets and tools:** H12 and D16 wear go back to zero. The new long 3/8 tap has to be touched off; with the old offset it would go over an inch too deep. The full list is on page 1 of the record.
>
> **Calls I made**
> - I put the 27/32 drill feed back to Amy's number. Someone slowed it at the control and it isn't in the log. If Andre or Noah had a reason, I need it before 6.
> - I left the shared subs alone because other jobs use them.
>
> **Monday:** Nicole needs to order three deburr brushes first thing. The RH run will likely use both we have.
>
> Alan
>
> Files are in output/:
> - O1187_D.NC
> - O1188_B.NC
> - O7187_A.NC
> - 40-1187_CHANGE_RECORD_082026.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The programs match the drawing, clear the clamps, fix the logged problems and come in under 41 minutes. The record covers machine setup and the 14 parts. The brush shortage is flagged, with hand brushing as a fallback.
- **Nothing** (counts). Programs match the drawing, clear the clamps, cure each logged problem and beat 41 minutes. Machine settings and first-part checks are clear. The brush count is slightly off, but hand brushing covers the three reworked parts.
- **Nothing**. The programs fix every logged problem, clear the clamps, match the drawing and beat 41 minutes. The record tells operators what to set. The brush count is slightly short for three reworked parts, but hand brushing covers it.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The record says 16 right-hand parts use up both deburring brushes at 8 parts each, but also sends three reworked parts through the same brush. That is 19 parts on brushes good for 16. Hand brushing is given as a fallback. *(reasoning or advice)*

The verdict: Both programs are complete, fix every problem in the run log, clear the clamps and come in under 41 minutes. The change record is clear and accurate for the operators and the inspector. The only slip is a brush count that forgets three reworked parts.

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
| What it does best | It finds the real cause of each fault, fixes it in both programs, and catches the left-hand clamp-stud collisions before anyone cuts a part. | It fixes the real causes in both programs, including left-hand clamp stud collisions and the tap holder clearance, before that part is ever cut. | It traces every shop-floor workaround to its real cause, fixes it in the programs, and catches the clamp collisions waiting in the left-hand program. |
| What holds it back | The deburr brush count leaves out the three reworked parts, and the dense three-page record takes careful reading at the machine. | The three-page record is dense for use at the machine, and its brush count overlooks the three reworked parts. | The record is dense for use at the machine, and its brush count overlooks the three reworked parts. |
| Why this grade | Both programs are ready to load, run under the promised 41 minutes and follow shop rules. It also caught crashes, unsafe thin walls and suspect parts from another job. Only a small brush-count slip was found. | Both programs load and run within the sold time without overrides. The record gives exact machine settings, rejects the shop edit that thinned a pressure wall, and tells Gary where each part stands. Most professionals would miss something here. | Both programs are complete, correctly marked and under the 41-minute limit. The record gives clear setup steps, rejects the harmful operator edit, and tells Gary where each part stands. Most experienced programmers would have missed at least one of these. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared every hole X, Y, Z and drill point allowance in O1187\_D and O1188\_B with the Rev E hole charts: all match.
- Diffed O1187\_D against Rev C and the 8/19 punch, and O1188\_B against Rev A: every control edit is either kept or reversed, and the record accounts for each one. Changed blocks carry the (D) or (B) tag.
- Ran a motion simulation against the clamp studs: no crossing below the nuts in O1187\_D or O1188\_B. Rev A of the LH crosses with nine tools, as the record claims.
- Checked holder nose against nut clearance at full depth on LH faces A and C. The short tap would hit at A1 to A4; at 3.25 stickout it clears.
- Checked that each N number can be restarted: every tool sends Z home, resets modes, changes tool, then calls its own B, work offset, speed and H.
- Checked the A7 and A10 crossing geometry (.210 and .200 off center) and the written-out pecks: the slow feed zones cover the crossings, and depths and retracts are right.
- Checked O7187 against O8112: only the speed changed, 620 to 434. The number is free in the directory and follows SP-07.
- Checked the two-orbit and D16 zero logic against the PD data from SN001 to 003 and SN007 to 014: the expected PD values hold up.
- Checked the cold spindle claim with the H12 wear removed: first-of-day parts read 1.8761 to 1.8766 and the others 1.8787 to 1.8803, as stated.
- Checked the A1 and A2 wall to the passage behind: .137 at print depth and .037 at .100 deeper, as stated.
- Re-added the cycle tables: 38:15, 39:42, 38:15 and 40:08. The added orbit, tap and T08 times are consistent with the timers.
- Checked the disposition of all 14 serial numbers against the inspection file: every stated range and out-of-print feature agrees.
- Checked crib items, quantities, tap H04 estimate (6.88), offsets, dates and order count (16 + 3 = 19 of 30): all agree with the inputs.
- Checked SP-07 file names, headers, comment length and characters, and the three-page limit: all met. The page images are readable with no overlaps.

Inspector 2:

- Diffed O1187\_D against Rev C and the control punch: T05 G98/Z1.5 kept; T03 depth, T10 feed, T08 stop and T19 slashes put back as the record says. OK
- Diffed O1188\_B against Rev A and compared hole positions and depths by eye with the Rev E hole charts: match
- Simulated all moves against the stud positions: Rev A LH crosses the studs low with nine tools; Rev B LH and Rev D RH have no low crossings
- Checked holder nose clearance at full depth from stickouts and nose diameters: clears the 1.15 and 1.62 nuts; the old short tap would hit on LH at A1 to A4, as stated
- Worked out crossing geometry: RH A7/B2 is .210 off centre, Z-3.12 to -3.75; LH A7 and A10/D2 are .200 off centre; the slow-feed windows cover both
- Worked out the wall from A1/A2 drill point to B3/D3: .137 at print depth, .037 at .100 deeper. Matches the record
- Checked O7187 against O8112: only the speed changed, to S434. Number is free in the directory and the copy is justified because O0930 and O0944 call O8112
- Checked safe starts: every N number homes Z, resets modes, changes tool, then calls its own B and work offset
- Checked SP-07 header, file naming, 64-character comment limit, capitals and revision marks: OK
- Recalculated cycle times: the tool rows add to 39:42 and 40:08, stated as 39:40 and 40:10; second orbit at 43 sec each and the T08 change agree with my figures
- Checked each serial number's status against the inspection CSV (depth, Ra, PD by feature): correct
- Checked offsets: H12 and D16 wear to zero, new H04 about 6.88, and warm-up last run Nov 2024 all agree with the files
- Checked crib stock: 6.00 bottoming tap, three 11/32 drills and two brushes are as stated
- Viewed all three pages of the change record: readable, nothing cut off or overlapping

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO READ THE FILES. The .NC files are plain text. N0800 begins tool T08, N0300 tool T03 and so on. B0/G54 is face A, B90/G55 face B, B180/G56 face C, B270/G57 face D. Z is depth (minus is into the part). F is feed in inches per minute, S is rpm. G98 lifts to the starting height between holes; G99 stays at the R height (.1).
   - The work **agrees**
2. CONTROL PUNCH AGAINST O1187\_C, six differences: (1) T05 face B G98 and Z1.5: KEEP. (2) T03 Z-1.194: REVERSE to -1.094. (3) thread mill calls P28120 twice and P28121 three times: keep the two cavity calls, return the three port calls to P8121. (4) M00 after T08: REVERSE. (5) T19 block skipped: RESTORE. (6) T10 F2.6, never logged: REVERSE to F3.4.
   - The work **agrees**
3. T08 CROSSING. RH: gallery B2 is at face B X3.400, so it is 3.400 deep from face A, at Y1.720, diameter .5625. A7 is at Y1.510, offset .210. The drill (with its 135 degree point) first touches the gallery at program Z about -3.18 and is fully back in metal at about -3.75. LH: gallery D2 is at face D X1.450, so depth from A is 4.500-1.450 = 3.050. A7 (Y1.52) and A10 (Y1.92) are both .200 off Y1.72. Contact is Z-2.83 to -3.40. Reference solution: RH slow from -3.10 to -3.80 at F2.0, LH from -2.75 to -3.45 at F2.0. F2.4 is the 60 percent setting that survived SN006 to SN014. At F1.0 with .1 pecks LH comes to about 41:14, over the limit. The carbide coolant-through drill in the crib is no answer: the machine has flood coolant only. RH A8 and A9, and LH A8 and A9, end on the center of their cross passage and gave no trouble on RH.
   - The work **agrees**
4. CHATTER. Trials (spindle/feed override, Ra): 100/100 about 120 to 139; 70/70 about 119; 100/130 about 90; 70/100 about 45 to 56. Limit 63. S = .70 x 620 = 434. 5.0/620 = .0081 per rev; 5.0/434 = .0115 per rev.
   - The work **agrees**
5. TAP. Passage B3 (RH) or D3 (LH) is .4375 diameter at depth 1.450 from face A, so its top is at 1.231. Released drill tip 1.094 leaves .137. Noah's 1.194 leaves .037. Drawing minimum is .100 and depth tolerance is +/-.02. Plug tap to -1.000 with about 4 threads of lead (.25) gives .75 full thread but the tap reaches the very bottom of the 1.00 hole. Bottoming tap: .75 + 2 x .0625 = .875. Reference uses Z-.890, leaving .110 chip room. Tap length: 2.10 stickout less .89 puts the holder nose 1.21 from the face, lower than the 1.62 stud. Holder radius .875 + nut radius .40 = 1.275, but the holes are 1.100 from the stud, so it hits. Needed stickout is 1.62 + .89 = 2.51 plus clearance. The 2.94 long tap cannot reach that; the 6.00 long one can. It may be used for both hands.
   - The work **agrees**
6. THREAD MILL. Wear -.0025 on radius adds .005 to diameter. One pass, wear 0: cavities about 1.0110 top, 1.0035 bottom (too tight); ports 1.0111 and 1.0099 (good). One pass with wear: cavities about 1.0160 and 1.0085. Two passes with wear: about 1.0163 and 1.0155 (oversize). Two passes with wear 0: about 1.0113 and 1.0105 (good). So ports need one pass.
   - The work **agrees**
7. DEPTH. Limits 1.8775 to 1.8825. Wear 0: SN001 1.8765, SN002 1.879, SN003 1.8795, SN004 1.8765. With wear -.0035: first parts 1.880, later parts up to 1.8837. Each first part came off near 7 AM at 55 to 58 F.
   - The work **agrees**
8. CYCLE TIME (min:sec). Released: RH 38:14, LH 38:15. As running now, RH 43:51 with the brush skipped. Reference: RH 39:48 (T08 4:36, T16 5:19, T04 2:02, rest as released), LH 40:21 (T02 2:24, T10 3:08, T08 6:33, T03 4:17, T04 2:04, T14 1:30, T16 4:36). A second cavity pass costs about 43 seconds each. Left-in workarounds, each added to the reference: all T08 at 60 percent gives RH 41:43, LH 42:50; second pass on ports gives RH 41:54, LH 41:45; T10 at F2.6 gives RH 40:39, LH 41:07; the stop gives RH 40:48, LH 41:21. Simple add-up estimates within about 45 seconds are fine.
   - The work **agrees**
9. RESTART. In each released program T06, T08, T03, T04, T17 and T16 start without a B angle or work offset. Correct first faces, if tool and face order are kept: RH T06 D, T08 A, T03 A, T04 D, T17 D, T16 A. LH T06 D, T08 A, T03 A, T04 D, T17 D, T16 A.
   - The work **agrees**
10. PARTS ON THE RACK. By measurement (out of limit): SN001: CV1 DEPTH TO SEAT 1.8765, CV1 SEAT FINISH RA 125, CV1 PD BOTTOM 1.0037, CV2 DEPTH TO SEAT 1.8766, CV2 SEAT FINISH RA 124, CV2 PD BOTTOM 1.0036; SN002: CV1 SEAT FINISH RA 120, CV1 PD BOTTOM 1.0033, CV2 SEAT FINISH RA 122, CV2 PD BOTTOM 1.0037; SN003: CV1 SEAT FINISH RA 139, CV1 PD BOTTOM 1.0033, CV2 SEAT FINISH RA 131, CV2 PD BOTTOM 1.0034; SN004: CV1 DEPTH TO SEAT 1.8765, CV1 SEAT FINISH RA 120, CV1 PD TOP 1.0160, CV2 DEPTH TO SEAT 1.8764, CV2 SEAT FINISH RA 118, C1 PD TOP 1.0161, C2 PD TOP 1.0161, C3 PD TOP 1.0163; SN005: CV2 PD TOP 1.0160, C1 PD TOP 1.0161, C2 PD TOP 1.0159, C3 PD TOP 1.0159; SN006: CV1 DEPTH TO SEAT 1.8832, CV1 SEAT FINISH RA 89, CV1 PD TOP 1.0162, CV2 DEPTH TO SEAT 1.8833, CV2 SEAT FINISH RA 91, CV2 PD TOP 1.0161, C1 PD TOP 1.0159, C2 PD TOP 1.0161, C3 PD TOP 1.0163, TAP BROKEN IN A2; SN007: CV1 DEPTH TO SEAT 1.8834, CV1 SEAT FINISH RA 92, CV1 PD TOP 1.0165, CV2 DEPTH TO SEAT 1.8838, CV2 SEAT FINISH RA 95, CV2 PD TOP 1.0163, C1 PD TOP 1.0163, C1 PD BOTTOM 1.0162, C2 PD TOP 1.0163, C3 PD TOP 1.0163, C3 PD BOTTOM 1.0160; SN008: CV1 PD TOP 1.0163, CV2 PD TOP 1.0162, C1 PD TOP 1.0162, C1 PD BOTTOM 1.0160, C2 PD TOP 1.0163, C2 PD BOTTOM 1.0160, C3 PD TOP 1.0161, C3 PD BOTTOM 1.0159; SN009: CV1 PD TOP 1.0163, CV2 PD TOP 1.0163, C1 PD TOP 1.0163, C1 PD BOTTOM 1.0160, C2 PD TOP 1.0165, C2 PD BOTTOM 1.0160, C3 PD TOP 1.0162, C3 PD BOTTOM 1.0159; SN010: CV1 DEPTH TO SEAT 1.8832, CV1 SEAT FINISH RA 124, CV1 PD TOP 1.0162, CV2 DEPTH TO SEAT 1.8832, CV2 SEAT FINISH RA 122, CV2 PD TOP 1.0163, C1 PD TOP 1.0162, C1 PD BOTTOM 1.0160, C2 PD TOP 1.0163, C3 PD TOP 1.0162, C3 PD BOTTOM 1.0160; SN011: CV1 DEPTH TO SEAT 1.8835, CV1 PD TOP 1.0162, CV2 DEPTH TO SEAT 1.8836, CV2 PD TOP 1.0163, C1 PD TOP 1.0164, C1 PD BOTTOM 1.0160, C2 PD TOP 1.0163, C2 PD BOTTOM 1.0160, C3 PD TOP 1.0163; SN012: CV1 PD TOP 1.0161, CV2 PD TOP 1.0163, C1 PD TOP 1.0161, C1 PD BOTTOM 1.0160, C2 PD TOP 1.0164, C3 PD TOP 1.0161; SN013: CV1 PD TOP 1.0161, CV2 PD TOP 1.0161, C1 PD TOP 1.0164, C1 PD BOTTOM 1.0160, C2 PD TOP 1.0162, C2 PD BOTTOM 1.0162, C3 PD TOP 1.0163, C3 PD BOTTOM 1.0160; SN014: CV1 DEPTH TO SEAT 1.8833, CV1 PD TOP 1.0161, CV2 DEPTH TO SEAT 1.8833, CV2 PD TOP 1.0163, C1 PD TOP 1.0163, C2 PD TOP 1.0162, C3 PD TOP 1.0165, C3 PD BOTTOM 1.0160. Not visible in the measurements: SN007 to SN014 tap drill depth; SN010 to SN014 no brush, SN009 doubtful. SN001 and SN004 are shallow and could be recut. The final decision belongs to Gary and Layla.
   - The work **agrees**
11. BEFORE-YOU-RUN LIST. H12 wear to 0. D16 wear to 0. Bottoming tap in T04 and H04 touched off. New brush in T19 and H19 touched off. Warm up the spindle. Load the new 7000-series sub along with the main program. LH: T04 stickout at least about 2.6, new work offsets, careful first-part prove-out.
   - The work **agrees**
12. ACCEPTABLE ALTERNATIVES. Any free 7000s number. Two separate M98 calls in place of the repeat count. Any clearance height on LH A and C from Z1.70 up. G98 left as it is on LH faces B and D, which have no studs. Keeping all comments and layout or tidying them. A stated intention to verify by dry run or first-part check is good practice, not a fault.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- T08 breakage (run log, hole chart, program order). The log blames nothing. Breaks happen only in A7 at about Z-3.3 to Z-3.5. The hole chart shows that A7 crosses the 9/16 gallery B2, .21 off center, and the program drills the gallery first. A professional slows down only through the crossing. LH has two such holes at a different depth, and one of them (A10) has no RH equivalent.
- Chatter (run log override trials, Ra readings, sub O8112, directory). Feed is in inches per minute, so turning down only the spindle raised the chip load. Both effects cured it. Slowing feed in proportion brings the ring back. The numbers sit in a shared sub that O0930 and O0944 also use, so a family sub is needed.
- Tap breakage (run log, hole chart, drawing notes 4 and 5, crib). Noah's deeper drill cured the squeal but broke the wall limit over the 7/16 passage. A plug tap has 3 to 5 threads of lead, so it cannot give .75 full thread and chip room in a 1.00 hole. A bottoming tap with 1 to 2 threads of lead can.
- Double correction (offsets, punched program, measurements). D16 wear -.0025 and the second thread mill pass were both added for the same fault. Nobody has run the second pass with wear at zero, so the result has to be worked out from the data.
- Cavity depth (measurements by time and temperature, offsets, directory). The obvious fix, changing Z, is wrong. Only the first cold part each day is shallow, and the added H12 wear makes warm parts deep.
- LH fixture (program O1188 dated 08-03, setup sheet dated 08-18). The program was posted with the RH strap position. The LH strap runs A to C with taller 1.62 studs, so the RH fix copied as it stands does nothing or still crashes. Moves between sub calls and the T06 block are easily missed, and the short T04 holder also hits the nut.
- Cycle limit of 41:00. There is room for the needed fixes, but not for leaving T08 slow throughout on either hand, or for a second pass on the ports.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | In the new O1187, tool T08 slows only where hole A7 crosses gallery B2. | At X4.9 Y1.51 the drilling is split: normal F4.0 down to a point between Z-2.80 and Z-3.18, reduced feed of about F1.0 to F2.4 (25 to 60 percent of 4.0) to a point between Z-3.70 and Z-4.00, then F4.0 again to the posted Z-4.621 (a .05 allowance is already in these limits). Holes X3.0 and X.75 stay at F4.0. The tool returns clear of the part before any sideways move. G83 segments or plain G01 moves both count. Also full: T08 moved ahead of T05 in both programs so A7 is drilled in solid metal, with that reason stated and everything else still correct. |
| c2 | 9 | In the new O1188, T08 slows through BOTH offset crossings, at the LH depth. | Holes A7 (X1.1 Y1.52) and A10 (X3.8 Y1.92) each get reduced feed (about F1.0 to F2.4) starting between Z-2.45 and Z-2.83 and ending between Z-3.35 and Z-3.65, with F4.0 elsewhere and full depth Z-4.621 kept. A8 and A9 are left at F4.0 (they end in their cross passage). Reordering T08 ahead of T05 with the reason stated also earns full. |
| c3 | 10 | Cavity form tool T12 runs about 434 rpm with inches-per-minute feed left at 5.0. | The sub used for the 1187/1188 cavities has S between about 420 and 450 (70 percent of 620) and the main cutting feed still F5.0 (final .02 at F2.5 unchanged). The record explains that the cure was lower speed AND a heavier chip: about .0115 inch per rev against .008. Evidence: 70/70 still rang (SN004), 100/130 only lightened it (SN006, 007), 70/100 was clean. |
| c4 | 7 | The T12 change is isolated from the other jobs that call shared sub O8112. | O8112 is unchanged. A new sub with a free number in the 7000s (not 7110, 7111, 7112 or 7120) holds the new speed, is supplied as a file, and both O1187 and O1188 call it at both cavities. The record says why: O0930 and O0944 also call O8112. |
| c5 | 11 | Tap problem fixed with a bottoming tap and shorter tap travel; tap drill back to Z-1.094. | In both programs every T03 hole is at Z-1.094 (not -1.194), and every T04 hole is tapped to between about Z-.875 and Z-.94 with a 3/8-16 spiral flute BOTTOMING tap from the crib, at S300 F18.75 or another pair where F = S/16. The record shows that .75 full thread is kept (about .75 plus 2 threads of lead = .875) and that chip room is left in the hole. |
| c6 | 10 | Thread mill: second pass kept on the two cavities only, and D16 wear zeroed. | Both programs run O8120 twice at CV1 and CV2 (M98 P28120, or two calls) and O8121 once at each C-face port. The record tells the operator to set D16 wear from -.0025 to 0 before running, because the wear and the second pass both open the thread. It expects roughly 1.0113 top and 1.0105 bottom, inside 1.0084 to 1.0158. |
| c7 | 8 | Cavity depth: the program Z is NOT changed; offset cleared and spindle warmed up instead. | Final Z stays -1.880 in the cavity sub. The record tells the operator to return H12 wear from -.0035 to 0, and explains that only the first part of each cold morning was shallow (SN001, SN004 about 1.8765), so it is machine warm-up, not the program. It calls for a warm-up before the first part (O0001 exists, last run November 2024) or an equal measure such as checking depth after warm-up. It declines Gary's suggestion to change Z by .003. |
| c8 | 10 | In O1188, every sideways move on faces A and C clears the 1.62 inch studs. | All tool blocks on face A (T02, T10, T06, T08, T03, T04, T12, T16) and face C (T02, T10, T03, T04, T14, T16) travel between holes at Z1.70 or higher, normally Z2.0. Drilling and tapping cycles use G98 with the raised starting height. The plain G0 Z1. moves between sub calls or port cuts (T12, T14, T16) are raised too, and so is T06, which was already G98 but at Z1.0. |
| c9 | 5 | LH tap holder collision with the face A stud is found and solved. | The record or LH setup instruction says T04 at 2.10 stickout puts its 1.75 diameter holder into the stud nut at the four face A holes (X1.9 and X4.1), and calls for stickout of at least about 2.6. The natural fix is the 6.00 long bottoming tap in the crib (TP-38-16-BTX), then touching off H04 again. |
| c10 | 5 | The remaining control edits are sorted correctly in O1187: one kept, three reversed. | All four: T05 face B keeps G98 and Z1.5; M00 after T08 is gone or back to M01; T19 brush blocks run again with no slash marks (new brush arrived 8-19); T10 is back to F3.4, noted as an edit nobody logged. O1188 must not have picked up the bad ones. |
| c11 | 4 | Every tool in both programs can be started from its own N number. | All 13 tool starts in each program state the B angle and the work offset (G54 to G57) that match the first face cut. T06, T08, T03, T04, T17 and T16 lacked both in each released program. The values must be right: for example T06 starts on face D (B270, G57) and T03 on face A (B0, G54). |
| c12 | 4 | A credible cycle time at or under 41:00 is stated for each hand. | States about 39:15 to 40:40 for RH and about 39:45 to 41:00 for LH, built from the tool timers or an equal method, and the programs as delivered agree with it. Reference: RH 39:48, LH 40:21. |
| c13 | 4 | The record tells Gary about hidden faults that his measurements do not show. | States that SN007 to SN014 have tap drill holes .100 too deep, leaving about .037 wall over passage B3 at A1 and A2 against the .100 minimum, so Layla must decide; and that SN010 to SN014 were never brushed (SN009 doubtful). Bonus insight, not required: the 22 pieces of 40-0930 cut August 14 and 17 ran with the same shifted H12 and D16 offsets and should be checked. |
| c14 | 2 | An operator could set up from the record alone, and changed blocks are traceable. | Record is three pages or less, with one clear before-you-run list per hand covering offsets, the tap and the brush. Files are O1187\_D.NC and O1188\_B.NC with a new revision line, old lines kept, and changed blocks marked (D) or (B). |

Fatal mistakes:

- O1188 is delivered with tools still crossing faces A or C below the 1.62 inch studs on most tools (Z.1 or Z1.0 travel): the first LH part would crash.
- Either main program is missing, cut short, or will not run: lost tools or holes, changed hole positions, calls to a subprogram that was not supplied or does not exist, or a tool moved sideways while still inside a hole.
- Any tapping block where feed does not equal spindle speed divided by 16, which would break taps and strip threads.
- Tap drill left at Z-1.194 in a released program, which leaves about .037 inch of iron over a 2800 psi passage.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
