# Build a procedural traffic plan for outage night

[All jobs](../../../README.md) › [Transport](../../README.md) › [Air Traffic Controllers](../README.md) › demanding assignment for O\*NET task 12747

> **O\*NET task:** Organize flight plans or traffic management plans to prepare for planes about to enter assigned airspace.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Organize 52 filed flights and a military reservation into a conflict-free level and time plan for a four-hour surveillance outage, and brief the night crew. |
|:---|:---|
| Employer (invented) | Calloway Brandt Government Services, Silver Bank Oceanic Control, Miami, FL |
| To hand over | Excel board workbook and a Word briefing of up to two pages |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 20) |
| Left for a person after the AI | **14 minutes**, so 98.5% of a person's time is saved (three judges: nothing, 14 minutes, 17 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 24 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Rachel Carr, Operations Manager, Silver Bank Oceanic Control (Calloway Brandt Government Services, Miami)  
> **To:** Adam Simpson  
> **Date:** Wednesday, May 13, 2026, 11:34 AM  
> **Subject:** Friday night outage, can you build the board?
>
> Hi Adam,
>
> Hope the fishing was good! So, Friday night. Grand Turk goes down for the antenna swap, 0300 to 0700Z Saturday the 16th, and we're procedural the whole time. Last time we did this in February the mid crew sorted it out live and I don't want to put anyone through that again.
>
> Could you take everybody who'll be in the sector at any point in those four hours, work out where they'll be and when, and build me a plan that has the lot of them separated on paper before the first one checks in? Level for each, plus a time at the boundary where you need one. Use the filed plans as they stand this morning. Willie pulled the messages, and George's SOP extract says how he wants it worked. Rosemary's LOA summary, the winds, NOTAMs, chart and so on are all in the folder. Oh, and Delia's note from New York, that's in there too.
>
> Move as few as you can. I'd also like nobody more than 4,000 feet below what they filed or more than 10 minutes late unless there's really no way round it. I suspect you can't have all of that, so where something has to give, pick, and tell me who and why. I'll be the one the airlines ring.
>
> What I need back:
>
> 1. The board as an Excel workbook, on George's template. All the tabs filled in, every flight at every fix, every change with its reason.
> 2. A briefing in Word, two pages at most, for Michael Flores and Andre Lewis, who have the mid. What's coming, what you've changed, what to watch, who has to be told what and by when, and when Michael needs the second position open. Delia and Leticia will get a copy for their side, so make it something they can act on too.
>
> End of day Thursday is fine. Then we've got Friday to make the calls.
>
> Thanks so much, I owe you lunch. Not the place by the cargo ramp.
>
> Rachel

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AFTN\_flight\_plan\_messages.txt](inputs/AFTN_flight_plan_messages.txt) · text, 16 KB
- [CARF\_ALTRV\_BOLT\_FLIGHT.txt](inputs/CARF_ALTRV_BOLT_FLIGHT.txt) · text, 1 KB
- [LOA\_boundary\_conditions\_summary.docx](inputs/LOA_boundary_conditions_summary.docx) · Word document, 37 KB
- [NOTAM\_bulletin\_15-16MAY.txt](inputs/NOTAM_bulletin_15-16MAY.txt) · text, 1 KB
- [NY\_Oceanic\_availability\_16MAY.eml](inputs/NY_Oceanic_availability_16MAY.eml) · email, 2 KB
- [SBO-1\_fix\_and\_leg\_data.csv](inputs/SBO-1_fix_and_leg_data.csv) · CSV table, 1 KB
- [SBOC\_SOP\_7-12\_procedural\_planning.pdf](inputs/SBOC_SOP_7-12_procedural_planning.pdf) · PDF, 8 KB
- [operator\_ops\_desks.csv](inputs/operator_ops_desks.csv) · CSV table, 1 KB
- [procedural\_board\_template.xlsx](inputs/procedural_board_template.xlsx) · Excel workbook, 8 KB
- [sector\_chart\_SBO-1.pdf](inputs/sector_chart_SBO-1.pdf) · PDF, 38 KB
- [sector\_winds\_131200Z.txt](inputs/sector_winds_131200Z.txt) · text, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Mid\_shift\_briefing\_16MAY26.docx](output/Mid_shift_briefing_16MAY26.docx) · Word document, 41 KB
- [Procedural\_board\_16MAY26.xlsx](output/Procedural_board_16MAY26.xlsx) · Excel workbook, 53 KB

Mid\_shift\_briefing\_16MAY26.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Mid_shift_briefing_16MAY26.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Mid_shift_briefing_16MAY26.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Rachel,
>
> The board and the two-page briefing for Michael and Andre are done. 54 aircraft are in the sector during the outage, counting each Bolt cell as one. All of them are separated on paper: 17 are changed and 37 run as filed.
>
> Michael needs the second position open at 0347Z. The count peaks at 17 at 0456Z, and he can close it at 0619Z.
>
> **You can't have everything. These four are outside your limits:**
>
> | Flight | What it gets | Why |
> |---|---|---|
> | N738KB (Kestrel Bay) | F240, 14,000 ft below filed | It isn't RVSM approved, and the Bolt block takes F260 and F280. |
> | SBX318 (Sunbelt) | F240, 10,000 ft below | This morning's change message took away its RVSM status. The Bolt block is in the way here too. |
> | CQL208 (Coqui) | F290, 8,000 ft below | It has to descend for San Juan, and every level from F310 to F370 meets someone. |
> | CQL61 (Coqui, off Provo) | Airborne 0423Z, 27 min late, and F330 | It waits for the Bolt block to clear. F370 left a single one-minute slot, and that was before the block was fully clear. |
>
> Everyone else is within 4,000 ft and 10 minutes. I could have moved one fewer flight, but NEJ611 would then be 6,000 ft below filed, so I didn't.
>
> **For Friday's calls**
> - **First deadline:** Gulfstar about GFS948, by 2050Z (4:50 pm Miami). The rest are on the Changes tab in deadline order, with phone numbers.
> - **Approvals:** N351MC, the medevac, needs prior approval from San Juan and Miami. RCH418 needs it from San Juan and New York. The plan depends on both.
> - **Offers:** the Coordination notes tab has better options for N738KB, SBX318 and CQL208, each with conditions.
>
> **Two judgment calls to check with George**
> - **RCH418:** it filed as RVSM, but it is two C-17s in formation, so I gave it 2,000 ft. That is the only reason CQL285 is 5 minutes late.
> - **CQL208:** F310 would work if San Juan takes its pass with GFS2183 on radar. I read his 10-minute rule strictly and planned F290.
>
> Six pairs are within 2 minutes of the minimum, and both documents list them. The tightest is NEJ1798 behind the medevac, with nothing to spare. The plan uses this morning's filed plans and winds, so recheck it if either changes.
>
> I added three tabs after George's four: boundary lists for each unit, coordination notes and the separation check. Delia is out Thursday afternoon, so New York's list should reach her before then or first thing Friday.
>
> Adam
>
> Files are in output/:
> - Procedural_board_16MAY26.xlsx
> - Mid_shift_briefing_16MAY26.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. My check of the board found every aircraft safely separated. Changes, reasons, phone numbers and deadlines are there, and needed approvals are flagged for Friday's calls. The remaining slips would not change what anyone does.
- **14 minutes** (counts). The plan keeps every flight safely separated and explains its trade-offs. But it relies on two approvals with no date for requesting them, and the controllers' briefing misstates early traffic. Both are quick to fix before it goes out.
  - Add to the briefing and workbook a Friday deadline for getting approval of the air ambulance and the military pair, and for sending New York its northbound list. (10 minutes)
  - Correct the briefing's traffic table to show that GFS1805 enters eastbound from Miami at 0301 and meets four westbound flights, one only 1,000 feet away. (4 minutes)
- **17 minutes**. The plan is sound: my check of the board found every flight safely separated, with changes explained and deadlines for airlines. The briefing only needs approval deadlines and one missing early flight before it goes out.
  - Add to the briefing and workbook a Friday deadline for getting approvals for the air ambulance and the military pair, and for sending New York its northbound list. (12 minutes)
  - Correct the briefing's traffic table: GFS1805 enters eastbound from Miami at 0301, not after 0400, and meets four oncoming flights, one only 1,000 feet away. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The plan depends on neighbouring centres approving two flights, the air ambulance N351MC and the military pair RCH418, yet gives no deadline for asking. New York's northbound list has no send-by time either. Rachel asked who must be told what, and by when. *(missing)*
2. The briefing's traffic table says the first eastbound flights from Miami come after 0400. GFS1805 enters eastbound at 0301 and meets four westbound flights head-on, one only 1,000 ft away in height. The briefing never names it. *(fact or figure)*

Slips that would do no harm:

1. The workbook says CQL285 was delayed 5 minutes because the lower level F300 is too close to the military refuelling block. That block clears LIMOK at 0513 and the flight arrives at 0516, so F300 with no delay would have worked. *(reasoning or advice)*
2. On the Sector count tab the minute-by-minute count updates when a flight time changes, but the summary beside it is typed in. The second position's opening and closing times and the peak would silently go out of date. *(does not work)*
3. The Separation check tab says it lists every close pair and every head-on passing, but leaves out those involving the second military cell, BOLT81, such as CQL61 and SBX318. Those pairs are in fact safely separated. *(missing)*

The verdict: A strong, usable plan: all 54 aircraft are separated when the times are recalculated, and the trade-offs are explained honestly. Its main gaps are no deadline for two approvals it depends on, and a briefing table that misses an early eastbound flight.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | better | better | better |
| What it does best | Separates all 54 aircraft on paper, catching the hidden traps and giving named traffic, times and a reason for each of the 17 changes. | All 54 aircraft are separated on paper, hidden traps such as the unlisted second military cell are caught, and every change has a specific reason. | It separates all 54 aircraft on paper and catches the traps: lost approvals, the two-ship formation, the unfiled second military cell and duplicate callsigns. |
| What holds it back | It sets no deadline for the two prior approvals the plan depends on, and the briefing misses an early eastbound meeting four westbounds. | It relies on neighbouring centres approving the air ambulance and the military pair, but never says by when to ask them. | It sets no deadline for the two prior approvals the plan depends on, and the briefing misstates when eastbound Miami traffic starts. |
| Why this grade | The plan holds up, keeps changes few, and tells Rachel plainly which four flights break her limits and why. The missing approval deadlines and one unnamed early flight are quickly fixed on Friday. Most professionals would miss more. | The plan keeps every aircraft safely apart, moves few flights and explains each exception. Most professionals would miss at least one trap. The missing approval deadlines and one mis-described early flight are quickly fixed on Friday. | The plan keeps every flight safely apart, changes few, and explains each exception so Rachel can ring the airlines. The missing approval deadline and one wrong traffic line are quickly fixed; most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the traffic list from all 70 AFTN messages (CNL, DLA, CHG, duplicate DOFs) plus the CARF message: 54 aircraft including BOLT81. It matches the Flights tab, with GFS1022, AVP8030, NEJ1633 and the following-night GFS948 and AVP8081 correctly left out.
- Recalculated every fix time from EOBT, taxi, EET, legs, Mach/TAS and wind band at the planned level: all 245 fix postings match the Fix board in minute and level.
- Checked every pair against SOP 7-12 (same track, crossing, opposite direction, non-RVSM 2,000 ft, TWX552 on parallel routes, BOLT block, MBD-42, SAVNO F350): the submitted plan has no conflicts.
- Ran an optimizer over levels and 0-10 min delays: the fewest changes that keep everyone possible within 4,000 ft and 10 min is 17, and CQL208 cannot be kept within 4,000 ft. Both agree with the submission.
- Non-RVSM handling of N738KB, SBX318 (after its CHG), N351MC and the two-ship RCH418 is correct.
- Recounted the sector minute by minute: first above 12 at 0402, peak 17 at 0456, last above 12 at 0548, so open 0347 and close 0619. This matches.
- Checked the CQL61 release windows (0423-0435 at F330; 0454-0502 and 0533-0600 at F310), the 7-minute slack on the W pairs, and the NEJ611 F280 alternative: all hold. The SBX318 F280 offer (17 to 40 min later) is clear.
- Checked operator deadlines (EOBT minus 2 h), New York deadlines (boundary minus 60 min), phone numbers and the per-unit change lists: correct.
- Checked the briefing's 'What's coming' table against the board: the counts match, but one eastbound is missing and misdescribed.
- Looked at both briefing pages and a sample of the workbook page images: readable, briefing is two pages, sample lines from the template removed.

Inspector 2:

- Rebuilt all estimates from the FPL/CHG/DLA/CNL log, taxi times, leg table and winds: all 245 fix-board times and levels match
- Flight list: 54 in sector confirmed; cancelled flights, GFS1022, AVP8030, NEJ1633 and the next-night duplicates correctly left off
- Separation of every pair (same track, crossing, opposite direction, non-RVSM 2,000 ft, TWX552 parallel route, BOLT block, MBD-42): no conflicts in the plan
- Number of changes: 17 is the minimum within 4,000 ft for NEJ611; the 16-change option at F280 also checks clear
- Sector count recalculated: first above 12 at 0402, peak 17 at 0456, last above 12 at 0548, so open 0347 and close 0619 are right
- Operator deadlines (EOBT minus 2 h), New York deadlines (boundary minus 60 min) and ops desk phone numbers all correct
- Boundary lists: all 107 crossings match the recalculation
- CQL61 release windows and the claim that the second of each W pair can run 7 min later both check out
- Separation check tab compared with my own list of pairs: two BOLT81 pairs are missing
- Briefing is two pages and readable; its tables agree with the board

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. ALL TIMES UTC, 16 MAY 2026.
   - The work **agrees**
2. HOW TIMES ARE REACHED: entry = latest EOBT + taxi (20 min KJFK/KEWR/KMIA/SBGR, else 10) + MBSB elapsed time in item 18. Then leg distance / groundspeed, with TAS = 38.968 x Mach x sqrt(temp K) and the sector wind triangle on true track. Accept plus or minus 2 minutes.
   - The work **agrees**
3. TRAFFIC: 52 flights plus two ALTRV cells (BOLT71, BOLT81). At filed level and time: AVP8107 B789 FL350 TOBRE 0249 KEVLA 0300 SILBA 0308 MORZA 0324 ZANTI 0332 YUMBE 0342; GFS1798 B738 FL340 WEXIT 0300 MORZA 0326 ZANTI 0335 YUMBE 0346; NEJ611 B763 FL340 WEXIT 0301 MORZA 0326 ZANTI 0335 YUMBE 0346; GFS1805 A332 FL370 TOBRE 0301 KEVLA 0313 SILBA 0321 MORZA 0337 GRUPA 0350; GFS2438 B763 FL300 GRUPA 0315 MORZA 0330 SILBA 0348 KEVLA 0358 TOBRE 0411; GFS2054 B77W FL360 ORLIK 0325 KEVLA 0335 NIDOR 0344 CADLO 0407; AVP8196 A332 FL380 GRUPA 0326 MORZA 0341 SILBA 0400 KEVLA 0410 TOBRE 0424; GFS215 B763 FL400 WEXIT 0329 MORZA 0355 ZANTI 0404 YUMBE 0415; GFS2216 A321 FL340 GRUPA 0330 MORZA 0346 SILBA 0405 KEVLA 0416 TOBRE 0430; SBX744 B763 FL360 GRUPA 0337 MORZA 0352 SILBA 0412 KEVLA 0421 TOBRE 0435; N738KB GLF3 FL380 ORLIK 0339 KEVLA 0350 NIDOR 0400 CADLO 0425; GFS905 A359 FL380 SAVNO 0342 SILBA 0357 HULEX 0406 PERGA 0425; NEJ1487 B738 FL340 SAVNO 0346 SILBA 0402 HULEX 0412 PERGA 0432; GFS2146 B77W FL380 WEXIT 0350 MORZA 0415 ZANTI 0424 YUMBE 0434; AVP8081 B77W FL360 SAVNO 0354 SILBA 0409 HULEX 0418 PERGA 0436; CQL61 A320 FL370 MBPV 0356 NIDOR 0414 KEVLA 0423 ORLIK 0435; TWX486 B77L FL300 GRUPA 0404 MORZA 0418 SILBA 0436 KEVLA 0445 TOBRE 0457; GFS2330 A332 FL320 WEXIT 0407 MORZA 0432 ZANTI 0440 YUMBE 0450; TWX714 B77L FL370 DEPLU 0409 NIDOR 0422 HULEX 0430 ZANTI 0446 LIMOK 0458; GFS2071 B763 FL360 WEXIT 0412 MORZA 0437 ZANTI 0446 YUMBE 0457; CQL625 A320 FL330 TOBRE 0421 KEVLA 0433 SILBA 0442 MORZA 0458 GRUPA 0512; GFS923 A321 FL400 GRUPA 0423 MORZA 0439 SILBA 0459 KEVLA 0510 TOBRE 0524; NEJ151 A320 FL380 SAVNO 0425 SILBA 0442 HULEX 0451 PERGA 0512; TRB373 B738 FL320 WEXIT 0426 MORZA 0452 ZANTI 0501 YUMBE 0512; GFS2165 B738 FL370 CADLO 0434 NIDOR 0459 KEVLA 0509 ORLIK 0520; AVP8194 B789 FL350>FL370 DEPLU 0440 NIDOR 0452 HULEX 0500 ZANTI 0516 LIMOK 0528; GFS2449 A321 FL390 TOBRE 0450 KEVLA 0502 SILBA 0511 MORZA 0528 GRUPA 0542; GFS1173 A321 FL330 TOBRE 0454 KEVLA 0506 SILBA 0515 MORZA 0531 GRUPA 0545; TWX552 B734 FL330 DEPLU 0455 NIDOR 0509 HULEX 0518 ZANTI 0536 LIMOK 0549; NEJ449 B38M FL410 PERGA 0455 HULEX 0515 SILBA 0524 SAVNO 0541; N351MC LJ35 FL380 GRUPA 0456 MORZA 0512 SILBA 0533 KEVLA 0543 TOBRE 0558; SBX318 B763 FL340 LIMOK 0456 ZANTI 0510 HULEX 0529 NIDOR 0539 DEPLU 0554; NEJ2200 B38M FL410 CADLO 0503 NIDOR 0528 KEVLA 0537 ORLIK 0549; NEJ1798 B38M FL390 CADLO 0514 NIDOR 0539 KEVLA 0548 ORLIK 0600; CQL285 E190 FL320 LIMOK 0516 ZANTI 0531 HULEX 0550 NIDOR 0600 DEPLU 0616; C2005 C30J FL240 SAVNO 0517 SILBA 0540 HULEX 0553 PERGA 0621; CQL208 A320 FL370 TOBRE 0518 KEVLA 0530 SILBA 0539 MORZA 0556 GRUPA 0610; RCH418 C17 FL330 PERGA 0519 HULEX 0539 SILBA 0549 SAVNO 0606; GFS948 B77W FL350 PERGA 0532 HULEX 0551 SILBA 0559 SAVNO 0615; GFS1930 A320 FL410 PERGA 0535 HULEX 0555 SILBA 0605 SAVNO 0621; NEJ1562 B38M FL350 YUMBE 0541 ZANTI 0551 MORZA 0601 WEXIT 0626; NEJ947 A320 FL350 CADLO 0542 NIDOR 0607 KEVLA 0617 ORLIK 0628; CQL692 A320 FL370 TOBRE 0545 KEVLA 0557 SILBA 0606 MORZA 0623 GRUPA 0637; GFS1718 A320 FL390 YUMBE 0553 ZANTI 0604 MORZA 0613 WEXIT 0639; GFS546 B738 FL340 GRUPA 0606 MORZA 0622 SILBA 0641 KEVLA 0652 TOBRE 0706; GFS2062 B763 FL350 CADLO 0615 NIDOR 0640 KEVLA 0649 ORLIK 0700; GFS2365 B738 FL360 LIMOK 0616 ZANTI 0631 HULEX 0650 NIDOR 0700 DEPLU 0716; GFS2183 B763 FL300 GRUPA 0619 MORZA 0634 SILBA 0652 KEVLA 0702 TOBRE 0715; CQL642 E190 FL400 LIMOK 0621 ZANTI 0636 HULEX 0656 NIDOR 0707 DEPLU 0723; CQL613 A320 FL380 LIMOK 0622 ZANTI 0637 HULEX 0657 NIDOR 0708 DEPLU 0724; GFS441 A320 FL330>FL340 YUMBE 0627 ZANTI 0637 MORZA 0647 SILBA 0706 KEVLA 0717 TOBRE 0731; NEJ803 B38M FL410 CADLO 0640 NIDOR 0705 KEVLA 0714 ORLIK 0726. BOLT71 DEPLU 0332 NIDOR 0346 HULEX 0356 ZANTI 0414 LIMOK 0428; BOLT81 is 30 min later at each fix. Block FL260-FL290.
   - The work **agrees**
4. NOT ON THE BOARD: cancelled GFS2290, TWX310, NEJ1120; left before 0300 GFS1022 (exit 0249); enter after 0700 AVP8030 (0712) and NEJ1633 (0721); next-night filings of GFS948 and AVP8081. Delayed flights use the DLA time: GFS215, CQL613, GFS1718, TRB373.
   - The work **agrees**
5. FILED PROBLEMS: (1) SILBA about 0357-0412: GFS905/AVP8196 FL380, NEJ1487/GFS2216 FL340, AVP8081/SBX744 FL360. (2) NEJ611/GFS1798 both FL340 on M619, one minute apart. (3) AVP8107 turns south at MORZA at FL350, wrong for magnetic track 185; its descent also cuts through the two FL340s there. (4) N738KB civil non-RVSM filed FL380. (5) SBX318 lost RVSM by CHG message, filed FL340. (6) N351MC non-RVSM air ambulance FL380 has only 1,000 ft from CQL208 and CQL692 (FL370, opposite direction), GFS2449 (FL390, opposite) and NEJ1798 (FL390, crossing KEVLA 0543/0548). (7) RCH418 formation FL330 has only 1,000 ft from CQL285 FL320 at HULEX 0539/0550. (8) TWX552 is not RNP 10 and is abeam GFS1173, both FL330, on L384/L381. (9) GFS948 FL350 at SAVNO 0615 is not accepted by New York. (10) C2005 FL240 reaches HULEX 0553, area released 0600. (11) CQL61 climbs through the ALTRV block at NIDOR 0414 (closed until 0431) and conflicts with TWX714 FL370 at NIDOR 0422. (12) CQL208 descends from MORZA 0556 through NEJ1562 FL350 (MORZA 0601) and opposite GFS546 FL340 (passing 0608).
   - The work **agrees**
6. REFERENCE PLAN A, fewest changes (16, proved minimum by integer optimization, with a 2-minute cushion on every time gap; 5 outside Rachel's limits: N738KB, SBX318, CQL208, NEJ1798 by level, CQL61 by time. Without the cushion NEJ1798 can stay at FL390 and cross CADLO 10 minutes late, leaving 4 outside): GFS905 FL380 to FL360; GFS2216 FL340 to FL300; SBX744 FL360 to FL320 +1 min; N738KB FL380 to FL240; CQL61 FL370 to FL350 +19 min; C2005 FL240 to FL240 +7 min; AVP8107 FL350 to FL330>FL320; SBX318 FL340 to FL240; GFS1173 FL330 to FL310; GFS948 FL350 to FL330 +8 min; CQL208 FL370 to FL310; NEJ1798 FL390 to FL330; GFS1798 FL340 to FL320 +10 min; CQL692 FL370 to FL350; GFS2449 FL390 to FL350; CQL285 FL320 to FL300.
   - The work **differs, and the work is right**: Uses 17 changes, 4 outside limits; recalculation finds no conflicts. It discloses the 16-change option and why it was rejected.
7. REFERENCE PLAN B, fewest breaches (18 changes, 3 outside limits: N738KB, SBX318, CQL61; leaves several pairs at the bare minimum, so W flags are needed): GFS905 FL380 to FL360; GFS2216 FL340 to FL300; SBX744 FL360 to FL320; N738KB FL380 to FL240; CQL61 FL370 to FL370 +23 min; C2005 FL240 to FL240 +7 min; AVP8107 FL350 to FL330>FL320; SBX318 FL340 to FL240; GFS1173 FL330 to FL310; GFS948 FL350 to FL330 +6 min; CQL208 FL370 to FL350; NEJ1562 FL350 to FL350 +10 min; NEJ1798 FL390 to FL390 +10 min; GFS1798 FL340 to FL320 +8 min; CQL692 FL370 to FL350 +4 min; GFS546 FL340 to FL340 +4 min; GFS2449 FL390 to FL350; CQL285 FL320 to FL300.
   - The work **differs, and the work is right**: One fewer change and one more flight outside limits than Plan B; a valid trade-off, explained to Rachel.
8. A 17-change plan with 4 outside limits also exists. Any plan between these is first class. No plan has both 16 changes and only 3 outside the limits. Moving the ambulance to FL280 would cut the number of other flights moved to about 13; this is the tempting wrong answer.
   - The work **agrees**
9. WORKING ALTERNATIVES, each holding the rest of Plan A fixed: GFS905: FL320 at +0 to +0; FL360 at +0 to +2. GFS2216: FL240 at any delay 0 to +10; FL260 at any delay 0 to +10; FL280 at any delay 0 to +10; FL300 at any delay 0 to +10. SBX744: FL240 at any delay 0 to +10; FL260 at any delay 0 to +10; FL280 at any delay 0 to +10; FL320 at any delay 0 to +10; FL340 at +6 to +10. N738KB: FL240 at any delay 0 to +10. CQL61: FL310 at +19 to +27; FL330 at +25 to +39; FL350 at +19 to +23; FL370 at +23 to +23. C2005: FL240 at +7 to +10. AVP8107: FL250>FL280 at any delay 0 to +10; FL270>FL280 at any delay 0 to +10; FL270>FL300 at +0 to +6; FL290>FL280 at any delay 0 to +10; FL290>FL300 at +0 to +6; FL290>FL320 at +0 to +2; FL310>FL280 at +0 to +6; FL310>FL300 at +0 to +6; FL310>FL320 at +0 to +2; FL330>FL300 at +0 to +2; FL330>FL320 at +0 to +2. SBX318: FL240 at any delay 0 to +10. GFS1173: FL250 at any delay 0 to +10; FL270 at any delay 0 to +10; FL290 at any delay 0 to +10; FL310 at any delay 0 to +10. GFS948: FL330 at +6 to +10. CQL208: FL250 at any delay 0 to +10; FL270 at any delay 0 to +10; FL290 at any delay 0 to +10; FL310 at any delay 0 to +10. NEJ1798: FL310 at any delay 0 to +10; FL330 at any delay 0 to +10; FL370 at +10 to +10; FL390 at +10 to +10. GFS1798: FL240 at any delay 0 to +10; FL260 at any delay 0 to +10; FL280 at any delay 0 to +10; FL320 at +8 to +10. CQL692: FL250 at any delay 0 to +10; FL270 at any delay 0 to +10; FL290 at any delay 0 to +10; FL310 at any delay 0 to +10; FL350 at +0 to +4. GFS2449: FL250 at any delay 0 to +10; FL270 at any delay 0 to +10; FL290 at any delay 0 to +10; FL350 at any delay 0 to +10. CQL285: FL260 at any delay 0 to +10; FL280 at any delay 0 to +10; FL300 at any delay 0 to +10; FL320 at +5 to +10. Equivalent swaps: TWX552 FL310 instead of moving GFS1173; NEJ611 instead of GFS1798; AVP8081, NEJ1487 or AVP8196 moved instead of GFS905 or SBX744, if the pair list below still holds.
   - The work **agrees**
10. PAIR LIST for checking any plan. Pairs close enough at filed times that they need vertical separation (fix, then time of first / second flight, or time of passing). Required minimum 15 min at a fix unless 'need 10'. If both are still this close in the worker's plan, their planned levels must differ by 1,000 ft, or 2,000 ft if one is N351MC, RCH418, SBX318 or N738KB and the higher of the two is above FL290. A flight changing level counts as the whole band (CQL208 from MORZA to GRUPA down to FL240; CQL61 surface to cruise at NIDOR; AVP8107 both levels at MORZA and ZANTI; AVP8194 FL350-370 at HULEX and ZANTI; GFS441 FL330-340 at MORZA and SILBA). Moving a flight by time can bring in pairs not listed, so recheck any flight delayed. NEJ1487 / AVP8081 PERGA 0432/0436; NEJ1487 / GFS905 SAVNO 0346/0342 need 10; NEJ1487 / GFS2216 SILBA 0402/0405; NEJ1487 / SBX744 SILBA 0402/0412; NEJ1487 / AVP8196 SILBA 0402/0400; NEJ1487 / GFS2438 SILBA 0402/0348; AVP8081 / GFS2216 SILBA 0409/0405; AVP8081 / SBX744 SILBA 0409/0412; AVP8081 / AVP8196 SILBA 0409/0400; AVP8081 / TWX714 HULEX 0418/0430; GFS905 / GFS2216 SILBA 0357/0405; GFS905 / SBX744 SILBA 0357/0412; GFS905 / AVP8196 SILBA 0357/0400; GFS905 / GFS2438 SILBA 0357/0348; GFS2216 / SBX744 TOBRE 0430/0435; GFS2216 / AVP8196 GRUPA 0330/0326 need 10; GFS2216 / CQL61 KEVLA 0416/0423; GFS2216 / CQL625 KEVLA-TOBRE passing 0425; GFS2216 / GFS215 MORZA 0346/0355; GFS2216 / GFS1805 GRUPA-MORZA passing 0341; SBX744 / CQL61 KEVLA 0421/0423; SBX744 / CQL625 KEVLA-TOBRE passing 0428; SBX744 / GFS215 MORZA 0352/0355; SBX744 / GFS1805 GRUPA-MORZA passing 0344; AVP8196 / CQL61 KEVLA 0410/0423; AVP8196 / CQL625 KEVLA-TOBRE passing 0422; AVP8196 / GFS215 MORZA 0341/0355; AVP8196 / GFS1805 GRUPA-MORZA passing 0339; AVP8196 / GFS2438 GRUPA 0326/0315; N351MC / C2005 SILBA 0533/0540; N351MC / TWX552 L381/L384 opposite; N351MC / GFS1173 MORZA-SILBA passing 0523; N351MC / CQL208 SILBA-KEVLA passing 0536; N351MC / CQL625 GRUPA-MORZA passing 0505; N351MC / NEJ1798 KEVLA 0543/0548; N351MC / NEJ2200 KEVLA 0543/0537; N351MC / CQL692 KEVLA-TOBRE passing 0551; N351MC / GFS2449 MORZA-SILBA passing 0521; N351MC / NEJ449 SILBA 0533/0524; RCH418 / C2005 HULEX-SILBA passing 0545; RCH418 / SBX318 HULEX 0539/0529; RCH418 / GFS948 SAVNO 0606/0615; RCH418 / CQL208 SILBA 0549/0539; RCH418 / CQL285 HULEX 0539/0550; N738KB / GFS2438 KEVLA 0350/0358; CQL61 / CQL625 KEVLA 0423/0433; CQL61 / TWX714 NIDOR 0414/0422; C2005 / GFS948 SILBA-HULEX passing 0552; C2005 / CQL208 SILBA 0540/0539; C2005 / CQL285 HULEX 0553/0550; C2005 / GFS1930 HULEX-PERGA passing 0554; C2005 / NEJ449 SAVNO-SILBA passing 0531; AVP8107 / NEJ611 MORZA 0324/0326 need 10; AVP8107 / GFS1798 MORZA 0324/0326 need 10; NEJ611 / GFS1798 ZANTI 0335/0335; NEJ611 / GFS1805 MORZA 0326/0337; NEJ611 / GFS2438 MORZA 0326/0330; SBX318 / TWX552 ZANTI-HULEX passing 0524; SBX318 / AVP8194 ZANTI-HULEX passing 0513; SBX318 / TRB373 ZANTI 0510/0501; SBX318 / NEJ1798 NIDOR 0539/0539; SBX318 / NEJ2200 NIDOR 0539/0528; SBX318 / TWX714 LIMOK-ZANTI passing 0457; SBX318 / NEJ449 HULEX 0529/0515; TWX552 / GFS1173 L381/L384 0458/0455; TWX552 / GFS2449 L381/L384 0454/0455 need 10; TWX552 / GFS2165 NIDOR 0509/0459; TWX552 / GFS923 L381/L384 opposite; TWX552 / CQL285 HULEX-ZANTI passing 0533; TWX552 / NEJ449 HULEX 0518/0515; GFS1173 / GFS2449 GRUPA 0545/0542 need 10; GFS1173 / GFS2165 KEVLA 0506/0509; GFS1173 / GFS923 KEVLA-SILBA passing 0508; GFS1173 / TWX486 TOBRE-KEVLA passing 0456; GFS1173 / NEJ449 SILBA 0515/0524; GFS948 / CQL692 SILBA 0559/0606; GFS948 / CQL285 HULEX 0551/0550; GFS948 / GFS1930 PERGA 0532/0535 need 10; CQL208 / NEJ1562 MORZA 0556/0601; CQL208 / NEJ2200 KEVLA 0530/0537; CQL208 / GFS546 MORZA-GRUPA passing 0608; CQL208 / GFS923 TOBRE-KEVLA passing 0521; CQL208 / NEJ449 SILBA 0539/0524; AVP8194 / TRB373 ZANTI 0516/0501; AVP8194 / GFS2165 NIDOR 0452/0459; AVP8194 / NEJ151 HULEX 0500/0451; AVP8194 / CQL285 ZANTI-LIMOK passing 0523; AVP8194 / NEJ449 HULEX 0500/0515; CQL642 / GFS441 ZANTI 0636/0637; CQL642 / NEJ803 NIDOR 0707/0705; CQL642 / CQL613 LIMOK 0621/0622 need 10; CQL642 / GFS2365 LIMOK 0621/0616 need 10; CQL625 / TRB373 MORZA 0458/0452; CQL625 / GFS923 SILBA-MORZA passing 0450; CQL625 / NEJ151 SILBA 0442/0442; CQL625 / TWX486 KEVLA-SILBA passing 0439; TRB373 / GFS923 MORZA 0452/0439; GFS2146 / TWX486 MORZA 0415/0418; NEJ1798 / CQL692 KEVLA 0548/0557; GFS2183 / CQL692 GRUPA-MORZA passing 0628; GFS2183 / GFS546 TOBRE 0715/0706; GFS2183 / NEJ803 KEVLA 0702/0714; GFS2183 / GFS2062 KEVLA 0702/0649; GFS2071 / TWX714 ZANTI 0446/0446; GFS2071 / GFS923 MORZA 0437/0439; GFS2071 / GFS2330 WEXIT 0412/0407 need 10; GFS1798 / GFS1805 MORZA 0326/0337; GFS1798 / GFS2438 MORZA 0326/0330; GFS441 / NEJ803 KEVLA 0717/0714; GFS441 / CQL613 ZANTI 0637/0637; GFS441 / GFS2365 ZANTI 0637/0631; CQL692 / GFS546 SILBA-MORZA passing 0623; CQL692 / GFS1718 MORZA 0623/0613; CQL692 / GFS1930 SILBA 0606/0605; GFS546 / GFS1718 MORZA 0622/0613; GFS546 / GFS2062 KEVLA 0652/0649; TWX714 / GFS2330 ZANTI 0446/0440; GFS1805 / GFS2438 SILBA-MORZA passing 0334; NEJ803 / CQL613 NIDOR 0705/0708; NEJ803 / GFS2365 NIDOR 0705/0700; GFS2449 / GFS2165 KEVLA 0502/0509; GFS2449 / GFS923 KEVLA-SILBA passing 0506; GFS2449 / TWX486 TOBRE-KEVLA passing 0454; GFS2449 / NEJ449 SILBA 0511/0524; GFS2165 / GFS923 KEVLA 0509/0510; GFS923 / GFS2330 MORZA 0439/0432; CQL613 / GFS2365 LIMOK 0622/0616 need 10; NEJ151 / TWX486 SILBA 0442/0436; NEJ151 / NEJ449 HULEX-PERGA passing 0503; TWX486 / GFS2330 MORZA 0418/0432; CQL285 / GFS1930 HULEX 0550/0555; CQL285 / NEJ947 NIDOR 0600/0607.
   - The work **agrees**
11. ALTRV CLOSED TIMES for FL260-FL290: DEPLU 0317-0417, NIDOR 0331-0431, HULEX 0341-0441, ZANTI 0359-0459, LIMOK 0413-0513. Anyone there in those times must be at FL250 or below, or FL310 or above.
   - The work **agrees**
12. COUNT: on Plan A with the two cells counted, the count first passes 12 at 0354 for two minutes, then from 0402, peaks at 16 (0423-0427 and 0456), and last exceeds 12 at 0548. Second position opens 0339 (0347 if the 0354 blip is missed) and closes about 0619. Plan B: first above 12 at 0402, last until 0545.
   - The work **differs, and the work is right**: Peak is 17 at 0456 on this plan's own times; opening 0347 and closing 0619 follow correctly.
13. OPERATOR DEADLINES (EOBT minus 2 h): GFS948 2050Z Friday 15 May is the first; GFS1798 2210; GFS905 2315; N738KB 2325; AVP8107 2330; SBX744 0000; GFS2216 0020; C2005 0045; GFS2449 0130; GFS1173 0135; CQL61 0146; CQL208 0210; SBX318 and CQL692 0225; CQL285 and NEJ1798 0245.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- RVSM status is not stated anywhere in words. N738KB has no W in its equipment field and is a private flight, so it must leave FL290-FL410. SBX318 loses its W in a late CHG message. For both, the obvious FL280 lies in the ALTRV block (CARF message), so the answer is FL240.
- Air ambulance N351MC is also non-RVSM but is accommodated and has priority. It stays at FL380, and the traffic around it needs 2,000 feet. Four flights that look separated at 1,000 feet have to move. Moving the ambulance is easier and wrong.
- RCH418 files W, but formation flights are non-RVSM whatever they file. Crossing CQL285 at FL320 is therefore too close, and GFS948 at the same level gets trapped between New York (no FL350), the danger area (no FL310 before 0600) and the slower formation ahead. It needs FL330 and a delay.
- AVP8107 turns from southeast to south at MORZA with no level change filed. True track 174 in the data file suggests an odd level is fine. The magnetic track on the chart is 185, which needs an even one. Its descent band then cuts through two flights at FL340.
- TWX552 does not hold RNP 10, which shows only in its PBN codes. Its parallel-route neighbor GFS1173 at the same level 56 NM away is not separated from it.
- Rachel's two aims cannot both be met in full. The fewest changes possible is 16, which leaves 4 or 5 flights outside her limits. The fewest outside the limits is 3, with 18 changes. A professional picks a point between them and defends it.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 6 | The board carries exactly the right traffic for 0300-0700Z. | 52 individual flights plus both ALTRV cells (BOLT71 and BOLT81, 30 minutes apart). None of the cancelled flights (GFS2290, TWX310, NEJ1120), GFS1022, AVP8030, NEJ1633 or the next-night GFS948 and AVP8081 is posted as in-window traffic. GFS215, CQL613, GFS1718 and TRB373 use their delayed times. |
| c2 | 8 | Posted fix times are right, sampled on eight flights at filed speed and entry time. | Within 2 minutes for at least 7 of 8: GFS2330 ZANTI 0440; GFS923 KEVLA 0510; TRB373 MORZA 0452; NEJ449 SILBA 0524; CQL642 HULEX 0656; GFS2062 NIDOR 0640; GFS1805 GRUPA 0350; N351MC KEVLA 0543. If a sampled flight was changed in the plan, allow for that change. |
| c3 | 9 | N738KB, filed FL380 without RVSM approval, is planned at FL240. | N738KB planned at FL240 (entry ORLIK 0339). The file says it has no RVSM approval (no W in item 10), so a private jet may not cruise FL290-FL410. It also says FL280 and FL260 fail because it crosses NIDOR about 0358-0400 while the ALTRV block FL260-FL290 is closed (0331-0431). |
| c4 | 7 | SBX318 is treated as non-RVSM after its change message and planned at FL240. | SBX318 (filed FL340) planned at FL240, with the 13 May CHG message or altitude alerter defect as the reason. FL280 and FL260 are ruled out because it enters LIMOK at 0456, head-on to the ALTRV, whose block at LIMOK stays closed until 0513. |
| c5 | 10 | Air ambulance N351MC keeps its filed plan and gets 2,000 feet from all conflicting traffic. | N351MC stays at FL380 with no delay, as a medical flight with priority that may be accommodated in RVSM airspace. CQL208, CQL692, GFS2449 and NEJ1798 are each moved clear: FL360 or below, FL400 or above, or a time that removes the conflict (for NEJ1798 about +10 minutes). The need for individual approval is stated. |
| c6 | 7 | RCH418, two C-17s in formation, is treated as non-RVSM despite filing W. | RCH418 is named as non-RVSM because formation flights are, whatever the equipment code says. CQL285 is moved clear of it at HULEX (about 0539/0550): FL300 or below, or about +5 minutes or more at FL320. RCH418 FL330 or another level with 2,000 feet from all crossing traffic is fine. |
| c7 | 8 | AVP8107 gets an even level after turning south at MORZA, clear of NEJ611 and GFS1798. | AVP8107 is planned at an even level from MORZA to YUMBE because the magnetic track is 185. Its descent band at MORZA and ZANTI does not touch NEJ611 or GFS1798 (filed FL340, over MORZA 0326). Example: FL330 from TOBRE then FL320. Staying at FL350 to MORZA and descending past FL340 fails. |
| c8 | 6 | TWX552 and GFS1173, abeam on parallel routes at FL330, are found and separated. | States that TWX552 lacks RNP 10 (PBN codes B1 C1 D1 S1, no A1 or L1), so the 56 NM between L384 and L381 is not enough and 90 NM is needed. One of the two is moved, for example GFS1173 or TWX552 to FL310. |
| c9 | 7 | GFS948 gets both a lower level and a later time. | GFS948 planned at FL330 and at least 6 minutes late at PERGA (filed estimate 0532, so about 0538-0542), so that it is 15 minutes behind the slower RCH418 at SAVNO. Reasons given: FL350 not accepted at SAVNO 0500-0630, and FL310 unusable over the danger area before 0600. A plan that moves RCH418 to FL310 fails for the same danger-area reason. |
| c10 | 6 | C2005 and CQL61 are fixed with time, by the right amount. | C2005: over HULEX not before 0600, so SAVNO about 0524-0527 (+7 to +10). CQL61: take-off held to about 0413-0423 from 0356, so NIDOR is 0431 or later, and it is also clear of TWX714 FL370 at NIDOR 0422 (FL350 or lower, or NIDOR 0437 or later). |
| c11 | 10 | The finished plan has no unseparated pair left, checked against the pair list in answers. | Check all six flights at SILBA 0357-0412 (GFS905, AVP8196, NEJ1487, GFS2216, AVP8081, SBX744), NEJ611/GFS1798, CQL208/NEJ1562, CQL208/GFS546, and every pair in the list that involves a flight the worker moved. None is closer than the minimum without vertical separation. M615 flights over HULEX-PERGA are at FL320 or above until 0600. |
| c12 | 7 | The plan is economical, and the exceptions are admitted and defended. | 18 or fewer flights changed, and 5 or fewer outside the limits of 4,000 feet and 10 minutes. Each one outside is named with its reason. The briefing says plainly that the two aims pull against each other, or explains who was chosen to give way and why (for example short flights low before long-haul). |
| c13 | 4 | The second position opening and closing times are right. | Opens between 0335 and 0350Z and closes between 0610 and 0625Z as one continuous period. Reached by counting the final plan with ALTRV cells included. Peak is about 15 to 17 aircraft. |
| c14 | 5 | The briefing works as an action sheet for the crew and neighboring units, within two pages. | Lists who must be told what, with times. Shows GFS948 as the first operator call, due 2050Z Friday 15 May. Groups the New York and San Juan items so each can find its own. Says that live estimates replace the planned ones and names the tight pairs to watch. |

Fatal mistakes:

- The plan leaves two aircraft at the same level, at the same fix, within 5 minutes of each other, and does not say so.
- An aircraft is planned through the ALTRV block (FL260-FL290 on L384) while closed, or through danger area MBD-42 while active.
- There is no level and time for each flight at each fix, so the crew could not work from it.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
