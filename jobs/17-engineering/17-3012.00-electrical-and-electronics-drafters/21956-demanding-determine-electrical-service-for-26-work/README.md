# Determine electrical service for 26 work requests

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electrical and Electronics Drafters](../README.md) › demanding assignment for O\*NET task 21956

> **O\*NET task:** Study work order requests to determine type of service, such as lighting or power, demanded by installation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Decide what kind of electrical service each of 26 factory work requests needs, where it should be fed from, and what must wait. |
|:---|:---|
| Employer (invented) | Malletts Bay Creameries, Inc., Flynn Avenue Plant, Burlington, VT |
| To hand over | Excel service determination register with loading sheet, and two-page Word memo |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 26) |
| Left for a person after the AI | **63 minutes**, so 95.2% of a person's time is saved (three judges: 40 minutes, 63 minutes, 65 minutes) |
| Mistakes that matter | **4**, and 3 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Ashley Watkins, Electrical Engineering & Drafting Supervisor  
> **To:** Austin Chapman  
> **Date:** Tuesday, April 14, 2026, 10:52 AM  
> **Subject:** WR batch, need service determinations by Thursday
>
> Austin,
>
> Between the budget meeting and the insurance people, so quick.
>
> The 26 open electrical work requests need to be gone through and turned into service determinations. The export is in the folder with the attachments people sent, Jacob's site walk, panel schedules, the recorder download, the one-line and the plan. ES-04 is our standard, follow it for what goes on each line.
>
> What I need from you by end of day Thursday:
>
> 1. **Service determination register, Excel (.xlsx).** Every WR, per ES-04: what kind of service it really needs, what it draws, and which panel and poles it comes from. Put a second sheet in the same workbook with the loading for each source panel, transformer and the generator, before and after, with the math showing. I have to be able to defend it to the insurance engineer.
>
> 2. **Memo, Word (.docx), two pages max.** From me to Sara Vega, with the requesters copied, so write it for people who are not electrical. What goes ahead as asked, what goes ahead differently and why, what waits and until when, and the order things have to happen in. Make the calls. I don't want a list of questions, and neither does she.
>
> Friday morning the register goes to drafting, Jacob's crew starts pulling pipe from it, and purchasing orders breakers and transformers off it. So it needs to be something they can act on without calling you.
>
> No drawings yet. That's next week, once this is settled.
>
> The email thread with everyone's dates is in there too. They all think theirs is first. Sara's note on top is the one that counts.
>
> In meetings until 4 most of the day. Thanks for doing this.
>
> Ashley

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_ES-04\_service\_determination\_rev3.docx](inputs/01_ES-04_service_determination_rev3.docx) · Word document, 37 KB
- [02\_work\_request\_queue\_2026-04-13.xlsx](inputs/02_work_request_queue_2026-04-13.xlsx) · Excel workbook, 10 KB
- [03\_WR\_attachments\_1-14.pdf](inputs/03_WR_attachments_1-14.pdf) · PDF, 15 KB
- [04\_panel\_schedules.xlsx](inputs/04_panel_schedules.xlsx) · Excel workbook, 23 KB
- [05\_load\_recorder\_2026-02-09\_to\_03-10.csv](inputs/05_load_recorder_2026-02-09_to_03-10.csv) · CSV table, 384 KB
- [06\_E-001\_one-line\_rev7.pdf](inputs/06_E-001_one-line_rev7.pdf) · PDF, 6 KB
- [07\_E-101\_plan\_panels\_and\_requests.pdf](inputs/07_E-101_plan_panels_and_requests.pdf) · PDF, 7 KB
- [08\_site\_walk\_notes\_2026-04-09.docx](inputs/08_site_walk_notes_2026-04-09.docx) · Word document, 37 KB
- [09\_priorities\_thread\_2026-04-10.eml](inputs/09_priorities_thread_2026-04-10.eml) · email, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_Electrical\_Work\_Requests\_2026-04-16.docx](output/Memo_Electrical_Work_Requests_2026-04-16.docx) · Word document, 39 KB
- [Service\_Determination\_Register\_2026-04-16.xlsx](output/Service_Determination_Register_2026-04-16.xlsx) · Excel workbook, 43 KB

Memo\_Electrical\_Work\_Requests\_2026-04-16.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_Electrical_Work_Requests_2026-04-16.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Memo_Electrical_Work_Requests_2026-04-16.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ashley,
>
> The register (Excel) and the memo to Sara (Word, two pages) are done. Of the 26 requests, 22 are released, 2 are on hold to the August shutdown, 1 is a duplicate (0407) and 1 goes to IT (0426). Every panel, transformer and the generator stays within its limit.
>
> I added two sheets to the workbook: breakers by pole with the buy list and work order, and the fault-rating check.
>
> **Calls you may be asked about**
> - **Line 6 filler goes on DP-2B, not the DP-2A spare.** DP-2A can deliver 26.1 kA and the filler is rated for 18 kA. The homogenizer takes the spare.
> - **AC-3 and AC-1 must be interlocked.** With both running, DP-1A would reach about 444 A on a 400 A panel.
> - **Hardening Room 2 stays off the generator.** The ammonia compressors have no backup, and its defrost would put the generator at about 174 kW of 150.
> - **The case packer relies on wire length for its 5 kA fault rating.** It needs at least 100 ft of #10 from DP-2A.
> - **The pilot kitchen and EV chargers wait for August.** Both need a new panel fed from SWBD-2 cubicle 9. The chargers miss June 18.
>
> **For the insurance engineer**
> - **Tightest after the work:** DP-2A is at 98.5% and the generator at 97.8%.
> - **Summer cooling:** the February recording missed it, so I added the rooftop units to DP-2B and the office unit to RP-2 before applying the 125%.
> - **Recorder gap:** all recorders are blank 16:45 to 17:45 on February 24. The files don't say why.
> - **No recording:** SRP, ELP and LP-2L weren't recorded, so I used their panel schedules at 125%.
>
> **Check before Friday's release**
> 1. **Was AC-2 running during the recording?** Jacob should know. I carried it as recorded; if it was off, it can't run alongside AC-3 and must join the interlock.
> 2. **How much of the filler's 78 A is heater?** Ask Ostergaard. DP-2B holds up to about 43 A of heater.
> 3. **Are you comfortable with the Sunday panel shutdowns?** I proposed May 10 (DP-1A, DP-2B) and May 17 (DP-2A). Sara hasn't seen them.
> 4. **Can suppliers meet the dates?** I had no lead times. The palletizer transformer is needed by May 15 and the cubicle 9 kit by July 31.
>
> Wire and pipe sizes and the order-by dates are my additions; ES-04 doesn't ask for them.
>
> Files are in output/:
> - Service_Determination_Register_2026-04-16.xlsx
> - Memo_Electrical_Work_Requests_2026-04-16.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **40 minutes**. The panel choices, loads and holds are sound and well explained. But crews and purchasing act on it directly, and it omits five panel shutdowns, under-describes one breaker and leaves the palletizer's lab visit at risk.
  - Schedule and disclose shutdowns for the five smaller panels also getting new breakers, including those feeding server rooms, culture freezer and fire alarm, in the work order and the memo. (30 minutes)
  - State on the buy list and register that the welder's breaker must carry a full 240 volt rating, so purchasing does not order the common type that is not allowed there. (5 minutes)
  - Move the palletizer's power hookup to right after the May 17 panel work, so the testing lab finds it live that week. (5 minutes)
- **63 minutes** (counts). The panel choices, loads and main decisions hold up. But the crew and purchasing act on this directly, and it hides five panel shutdowns, under-describes one breaker and connects the palletizer too late for its lab visit.
  - Schedule shutdowns for the five other panels getting new breakers, plan cover for the server rooms, culture freezer and fire alarm, and correct the memo's "two Sundays" statement. (40 minutes)
  - State on the buying list and register that the welder breaker needs a full 240 volt rating, so purchasing does not order the common type not allowed there. (5 minutes)
  - Move the palletizer's power hookup to right after the May 17 panel work in the work order, register and memo, so it is live for the lab visit. (10 minutes)
  - Remove or correct the note saying the standby panel's transformer passes "by either method", because the second check fails once the required margin is added and the insurance engineer will see it. (8 minutes)
- **65 minutes**. The power sources, loads and main decisions hold up. But the crew, purchasing and plant manager act on it directly, and it hides five panel shutdowns, under-describes one breaker and schedules the palletizer hookup too late.
  - Schedule shutdowns for the five other panels getting new breakers, including those feeding server rooms, culture freezer and fire alarm, and tell Sara in the memo and work order. (40 minutes)
  - State on the buying list and register that the welder breaker needs a full 240 volt rating, so purchasing does not order the common type not allowed there. (5 minutes)
  - Move the palletizer's power hookup to right after the May 17 panel work, so the machine is live when the testing lab visits that week. (10 minutes)
  - Remove or correct the note saying the standby transformer passes a second check, because done properly that check fails and the insurance engineer may spot it. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says panels go off on only two Sundays, covering three panels. Five more panels also get new breakers and must be shut off by the work's own rule, including those feeding the server rooms, culture freezer and fire alarm. None is scheduled or disclosed. *(missing)*
2. The buy list describes the welder breaker only as 10 kA at 240 V. One of its poles sits on the 209-volt phase, so it needs a full 240 V rating. Purchasing could buy the common 120/240 V type, which is not allowed there. *(missing)*
3. The palletizer's testing lab visit is the week of May 18, but the work order lists its hookup only under "by May 29". It should be connected right after the May 17 panel work, or the lab may find the machine without power. *(reasoning or advice)*
4. A note says the standby panel's transformer passes "by either method" at 29.6 of 30 kVA. That second check skips the required 25% margin on existing load; with it the result is about 34.5 kVA, over the limit. The main calculation still passes. *(reasoning or advice)*

Slips that would do no harm:

1. The fallback note for the pilot kitchen machine says it needs 35 A from the lighting panel. The workbook's own loading method gives about 42.5 A. It still fits in the 76 A available. *(fact or figure)*
2. The break room line shows a load of 36.5 A, which is three circuits added together. The sheet's own note says such lines show amps per circuit, where the largest is 15 A. Breakers and panel loading are correct. *(fact or figure)*
3. The memo says orders for the August work go out by May 1, but the purchasing sheet gives June 1 for the car charger transformer, panel and stations. The two dates should match. *(fact or figure)*

The verdict: The power sources, load calculations and release decisions are sound, and the memo is clear. But it leaves out shutdowns of five smaller panels, under-specifies the welder breaker, and does not schedule palletizer power before the lab visit; fix these before release.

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
| What it does best | It catches nearly every hidden trap, such as fault ratings, the 209-volt phase, emergency stops and the 575-volt machine, and proves each panel's loading with live formulas. | It catches nearly every hidden trap in the requests and moves each machine to a workable source, with loading math that can be defended. | It settles all 26 requests correctly, catching the hidden voltage, fault-rating, grounding and emergency-stop problems, with live panel-loading math to back each decision. |
| What holds it back | Shutdowns are scheduled for only three panels, though five more must also go off, including those feeding servers, the culture freezer and the fire alarm. | Five more panels must be shut off for new breakers, including those serving servers and the fire alarm, and nobody is told or scheduled. | The shutdown plan covers only three panels, though five more must also go off, including those feeding the server rooms, culture freezer and fire alarm. |
| Why this grade | All 26 requests get a sound, workable decision with checkable math and a clear two-page memo. The missed panel shutdowns and loose welder breaker description need fixing, but most professionals would miss more than this. | All 26 requests get a sound, clear decision, backed by load and fault checks most drafters would leave incomplete. The missed shutdowns and loose welder breaker description need a quick correction, but the plan holds. | Nearly every request held a trap, and this work found them, chose workable power sources and showed the math. The missed panel shutdowns and the loose welder breaker description need fixing, but most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed the recorder peaks from the CSV for all 7 panels (218, 350, 148, 164, 78, 180 and 138 A). They match, as does the 5-interval gap on 2/24.
- Recalculated before and after loading for every panel, transformer and G-1 under ES-04 section 4. The arithmetic and formulas hold and all results are within limits.
- Checked every assigned pole against the panel schedules, phases and site walk. No pole is used twice, burned poles 31-33-35 are avoided, and the 209 V high-leg spares are avoided.
- Compared equipment fault ratings with study 23-118 and reworked the CP-3 point-to-point calculation (1.6 kA at 160 ft). OK.
- Checked voltage, grounding and neutral choices for F-6, H-4, CIP-2, PAL-2, ST-2, BF-1, LTG-W and W-2 against the nameplates. OK.
- Checked the E and S source choices (ELP, SRP, EBU on the corridor lighting circuit) and EF-9 kept off MCC-1. OK.
- Checked wire, ground, breaker and transformer sizes. No undersizing found.
- Checked the breaker buy list for voltage type. The PP-1B 2-pole breaker is under-specified.
- Compared panel outages needed for the new breakers with the order of work and the memo. Outages are missing for five panels.
- Counted requests and lines (26 and 29; 22 release, 2 hold, 1 close, 1 transfer). The memo is two pages and its dates match the register.
- Tested the SRP cross-check with the 125% factor used elsewhere. It does not pass.

Inspector 2:

- Recomputed recorder peaks from the CSV for all seven panels (218, 350, 148, 164, 78, 180, 138 A; 5 blank intervals on 02/24): all match sheet 2
- Recalculated before and after loading for every panel, transformer and the generator: arithmetic correct, all within limits under the ES-04 method
- Checked every nameplate value (volts, amps, SCCR, motor size) against Attachments 1-14: match
- Checked all poles against the panel schedules and site walk: no duplicates, DP-2A 31-33-35 avoided, freed poles on LP-1A credited to WR-0409
- Checked fault ratings against the E-001 study and reworked the CP-3 point-to-point calculation (1.6 kA at 160 ft): correct
- Checked the main calls (filler to DP-2B, homogenizer to DP-2A, CIP-2 to DP-1A, EF-9 off MCC-1, QA and UPS loads to SRP, BZ-2 off the generator, August hold): supported by the inputs
- Checked breaker types in the buy list against system grounding: DP-1A and ST-2 specified correctly, W-2 breaker not
- Compared the outage plan (sheet 3 section C and the memo) with the panels that get new breakers: several panels have no outage planned
- Checked dates and weekdays (5/10 and 5/17 are Sundays, and Sunday is the lightest day on the recorder): correct
- Viewed the memo pages and register sheet images: memo is two pages, and the pages are readable

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. ALL FIGURES FOLLOW ES-04 RULES. Small differences from rounding, table versus nameplate motor current, or treatment of the 25 percent largest-motor allowance are fine if the decisions hold. Recorder peaks, highest phase: DP-1A 218 A, DP-2A 350 A, DP-2B 148 A, LP-1A 164 A, PP-1B 78 A, RP-2 180 A, SDP 138 A. The Code method for adding load to an existing feeder from a 30-day recording is: include seasonal cooling or heating that was off, multiply by 1.25, then add new load.
   - The work **agrees**
2. PANEL LOADING (existing, then after)<br>DP-2B (400 A): (148+92) x 1.25 = 300. F-6 78 + 3.5 = 81.5, total 381.5. P-14 7.6, total about 389. No room for H-4, CIP-2, PAL-2 or BF-1.<br>DP-2A (600 A): 350 x 1.25 = 437.5. H-4 61 x 1.25 = 76.3; BZ-2 32.5 (heaters and fans never run together, so use the larger); PAL-2 19 A at 575 V = 22.8 at 480 V; CP-3 22 reserved. Total 591. With BF-1 (31.7) 623, over. Even without CP-3 it is 600.7, and all usable 3-pole positions are taken.<br>DP-1A (400 A): recorded 218 includes AC-1 at 47 A. (218-47) x 1.25 = 213.8. AC-3 65 x 1.25 = 81.3; CIP-2 65 x 1.25 + 4.8 = 86.0; EF-9 7.6. Total 388.6. If AC-1 and AC-3 can both run: 272.5 + 174.9 = 447, over. Three 3-pole spaces, all used.<br>LP-1A (T-1L, 75 kVA = 208 A): today 205. Metal halides take 45.8 A per phase. After swap (164-45.8) x 1.25 + 18.5 = 166. With benches, heat cable and NDP-1 about 185. Before the swap, benches would give about 223, over; NDP-1 alone (1.2 A) fits now.<br>PP-1B (T-1H, 75 kVA = 180 A): 97.5 + ST-2 45.1 + W-2 31.5 = 174.<br>RP-2 (T-2R, 112.5 kVA = 312 A): CU-1 office cooling, 21 A, was also off: (180+21) x 1.25 = 251. Dock doors and break room about 32, total about 284. About 29 A left. Four chargers at 40 A need about 115 A and 8 poles; only about 2 poles remain.<br>G-1 (150 kW): SDP 129 + ELP 6.2 = 135; with mezzanine EM lights, QA lab and UPS about 144; with AC-N about 147. With BZ-2 about 174, over.<br>T-1 and T-2 remain within rating (roughly 895 of 1000 kVA and 1350 of 1500 kVA).
   - The work **agrees**
3. REGISTER KEY (pole choices are examples; any free, correct-phase poles are accepted)<br>0388 F-6: P, 480Y/277 V 3 ph 4 W, 78 A (65 kVA), min. ampacity about 82 (98 if all at 125 percent), 100 to 125 A 3P, DP-2B.<br>0391 CP-3: P, 480 V 3 ph, 22 A, 30 to 40 A, HOLD or release with isolation transformer, DP-2A 37-39-41 reserved.<br>0394 PAL-2: P, 575 V 3 ph 3 W, 19 A, 30 kVA 480-600 V transformer, about 45 A primary breaker (larger sizes allowed by transformer rules are fine), DP-2A. The transformer also solves its 5 kA rating.<br>0396 ST-2: P, 240 V 3 ph, 36.1 A, min. 45 A, 50 A 3P, PP-1B 31-33-35. Its 5 kA rating suits PP-1B (4.1 kA) and not RP-2 (6.9 kA).<br>0399 H-4: P, 480 V 3 ph from grounded wye, 61 A input, min. 76 A, 80 to 100 A (existing spare 14-16-18), DP-2A.<br>0401 CIP-2: P, 480 V 3 ph 3 W, about 70 A, min. about 87 A, 90 to 100 A, DP-1A, after the interlock. Breaker on DP-1A must be a full 480 V type, not 480Y/277 (bonus insight).<br>0402 BZ-2: P, 480 V, 32.5 A, 40 to 50 A, DP-2A, normal power.<br>0404 AC-3: P, 480 V, 62 to 65 A, min. about 81 A, 100 to 150 A (up to 175), DP-1A, with interlock to AC-1.<br>0405 EF-9: P, 480 V, 7.6 A, min. 9.5 A, 15 to 20 A, DP-1A. NDP-1: 120 V dedicated 15 or 20 A, LP-1A 40. Code P, C or E can be argued; do not mark the letter.<br>0407: CLOSE, duplicate of 0404; the size is 50 HP.<br>0409: L, 120 V, 44.4 A total, three 20 A circuits at 14.8 A, LP-1A 1, 3, 5; frees 7 to 17 odd.<br>0410: 8 fixtures L, 277 V, LP-2L spare; 4 fixtures E, 120 V, ELP.<br>0411: E, 277 V, LP-2L 7 ahead of switch.<br>0413: S, QF-1 208 V 1 ph 12 A 2P; INC 120 V 10 A; SRP. 0414: S, 208 V 1 ph 24 A, 30 A 2P, SRP.<br>0415 AC-N: P or S, 208 V 1 ph, use the given 14 A minimum and 20 A breaker without adding 25 percent again. RP-2 as asked is acceptable; SRP is better because the UPS closet then keeps its cooling on generator.<br>0416: R, 120 V, four 20 A, LP-1A 7, 9, 11, 13 after the LED swap.<br>0417 W-2: R or P, the welder needs 230 V, so 240 V 1 ph from PP-1B 38-40, not 208 V. Min. ampacity 50 x 0.63 = 31.5 A; breaker 50 A typical, up to 100 A. These poles touch the high leg, so a full 240 V breaker is needed (bonus insight).<br>0419 EV: P, 208 V 1 ph, 40 A each, 50 A circuits. Defer to a new 480-208 V transformer on the August feeder (45 kVA or larger). A hardware-locked group cap of about 23 A or less on RP-2 is acceptable only if poles are found.<br>0420: R, 120 V, four 20 A circuits with GFCI, RP-2. 0422: P, 120 V, 13.8 A each, 20 A or larger, RP-2 (14 may be reused).<br>0421 P-14: P, connect at 460 V, 7.6 A, min. 9.5 A, 15 to 20 A, DP-2B.<br>0424: P, 208 V 1 ph, 6.9 A, 15 or 20 A 2P with equipment ground-fault protection (30 mA), LP-1A 15-17 after the LED swap.<br>0425 BF-1: P, 400Y/230 V 3 ph 4 W, 38 A, DEFER to August; new SWBD-2 cubicle 9 feeder (225 A frame), shared with the EV transformer.<br>0426: X, TRANSFER to IT or data cabling. 0427: C, 24 V DC, 3.2 A from CP-4 supply (14.6 of 20 A used).
   - The work **differs, and the work is right**: Case packer released using wire length, calculated at 1.6 kA against its 5 kA rating; other lines match.
4. ORDER OF WORK: NDP-1 and EF-9, battery lights, F-6, QA freezer early; AC-3 (ships May 4) with AC-1 interlock before CIP-2 is energized (by June 1); LEDs (May 11) before benches and heat cable; BZ-2 by June 8; August 8 to 16 for the new SWBD-2 feeder, then BF-1 and chargers.
   - The work **agrees**
5. ACCEPTABLE ALTERNATIVES: EF-9 from DP-2A or DP-2B if capacity and poles are shown; CP-3 released with transformer; disconnecting AC-1 instead of interlocking if the memo tells Hamilton plainly; P-14 at 208 V if RP-2 is rechecked; BF-1 transformer 30 to 45 kVA.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Winter recorder data (05) hides DP-2B rooftop cooling units shown in the panel schedule (04). A professional adds them, applies 125 percent, and finds about 100 A left, not about 215 A.
- F-6 (Attachment 1) has an 18 kA fault rating and needs a neutral. Only DP-2B on the one-line (06) meets both among the normal-power panels, so it takes the room others asked for.
- The displaced loads cannot be swapped freely: H-4 needs a grounded source, CIP-2 does not. CIP-2 fits DP-1A only if AC-1, which Maintenance wants to keep (02), is interlocked with AC-3.
- After all that, one load still does not fit. The email thread (09), pole spaces (08) and cubicle 9 (06) point to BF-1 waiting for the August shutdown.
- PP-1B spares are all on the high leg (positions in 04, voltages in 08). The requester asked for exactly those. A professional moves the benches to LP-1A, which only has room after the LED swap.
- MCC-1 is tripped by the ammonia emergency stops (06, 08), so the empty bucket offered for the exhaust fan is the wrong source.
- Requesters use "emergency" and "generator" loosely. Emergency, standby and normal loads must be separated from expert knowledge, and the hardening room gains nothing from the generator without its compressors.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Cup filler F-6 (WR 0388) is fed from DP-2B, not from DP-2A as requested. | F-6 is on DP-2B. Reason given: the filler is rated for a fault current of 18 kA; DP-2A can deliver 26.1 kA, DP-2B only 11.9 kA. Also recognises that it needs 480Y/277 V 4-wire, so DP-1A (17.8 kA, but no neutral and ungrounded) is not an option. |
| c2 | 9 | DP-2B existing load includes the two idle rooftop cooling units and the 125 percent factor. | Notices that the recorder ran in February and March, when cooling units RTU-4 and RTU-5 (46 A each) were off. Existing = (148 + 92) x 1.25 = 300 A of 400 A, about 100 A left. 148 x 1.25 + 92 = 277 A is also accepted if F-6 stays there and H-4, CIP-2, PAL-2 and BF-1 stay off. |
| c3 | 8 | CIP-2 goes to DP-1A while homogenizer H-4 goes to DP-2A, with correct reasons. | Both moved off DP-2B for lack of capacity. CIP-2 (54 kW, about 86 A calculated) goes to DP-1A because it accepts an ungrounded supply. H-4 goes to DP-2A because its drive needs a solidly grounded wye source and DP-1A is ungrounded delta. |
| c4 | 8 | AC-1 and AC-3 must be interlocked so that only one runs; CIP-2 on DP-1A depends on it. | States that AC-1 may stay as backup only with an interlock, transfer switch or similar that prevents both running, and shows it is what makes DP-1A work: about 389 A of 400 A with it, about 447 A without. A DP-1A total of 375 to 400 A is accepted. Ties CIP-2 release to the interlock. |
| c5 | 9 | Pilot freezer BF-1 is the 480 V load that waits, until the August 8 to 16 shutdown. | Shows DP-2A cannot carry everything: about 591 A of 600 A with H-4, BZ-2, PAL-2 and CP-3 (reserved), about 623 A if BF-1 is added. Defers BF-1 to a new feeder from SWBD-2 cubicle 9 in the August shutdown, and points out that this still precedes the September 14 trial. Other priority loads keep their dates. |
| c6 | 7 | PAL-2 and BF-1 each get the right transformer, voltage and wire count. | PAL-2: 480 V to 575/600 V three-phase transformer, about 30 kVA (19 kVA load). BF-1: 480 V to 400Y/230 V, 4-wire with neutral, 30 to 45 kVA (26 kVA load). Load counted at the 480 V side: about 23 A and about 32 A. |
| c7 | 6 | Case packer CP-3 is not connected directly to any 480 V panel because of its 5 kA rating. | States that 5 kA is below the fault current at every 480 V panel (11.9 kA and up). Holds it, or releases it only with a real fix: a small isolation transformer (about 30 kVA, which limits fault current to roughly 2 kA) or a re-rated control panel. Load and poles stay reserved. |
| c8 | 7 | Ammonia exhaust fan EF-9 is kept off MCC-1, and detector NDP-1 gets its own circuit. | EF-9 is fed from DP-1A (or another source that the emergency stop does not trip). Reason: pressing ES-1 or ES-2 shuts off all of MCC-1, so the fan would stop exactly when ammonia must be cleared. NDP-1 is on a dedicated 120 V circuit, such as LP-1A pole 40. |
| c9 | 7 | Work bench circuits (WR 0416) do not use the PP-1B spares, because they measure about 209 V. | Says the five PP-1B spares (4, 10, 16, 28, 39) are all on the B phase, the high leg, which is about 208 V to neutral and would damage 120 V tools. Puts the benches on LP-1A or another true 120 V source with poles and capacity. |
| c10 | 5 | Shrink tunnel ST-2 is fed at 240 V three-phase from PP-1B, not from RP-2. | PP-1B poles 31-33-35, about 45 A circuit, 50 A breaker. Reason: on 208 V the 15 kW heater gives about 11.3 kW (75 percent), which misses the contract rate of 40 packs a minute. |
| c11 | 7 | Only true emergency loads go on ELP; freezer, incubators and UPS go to standby; BZ-2 goes to normal power. | QF-1, INC-1/2 and UPS-N on SRP, coded standby, because ELP is reserved for life-safety loads. The four EM mezzanine fixtures on ELP, not killed by the common switch, and the other eight on LP-2L. BZ-2 on normal power (DP-2A): its ammonia compressors have no generator, and 27 kW would push G-1 to about 174 of 150 kW. |
| c12 | 5 | Battery lights (WR 0411) connect to the corridor lighting circuit LP-2L 7, ahead of the wall switch. | Rejects the separate RP-2 circuit and uses LP-2L circuit 7, unswitched, because the units must come on when the corridor lighting circuit itself fails. On RP-2 they would stay dark if only the corridor lights tripped. |
| c13 | 7 | Warehouse LEDs stay at 120 or 208 V on LP-1A and come before the bench circuits. | Says DP-1A has no neutral, so 277 V is not available; LEDs accept 120 to 277 V and reuse LP-1A circuits (36 x 148 W = 5.3 kW, three 20 A circuits of 12). Shows that LP-1A is about 205 of 208 A today and that the swap frees both the capacity and the poles for the benches, so benches wait until after May 11 despite the April 27 request. |
| c14 | 7 | The register can be ordered and built from, and the memo can be read by a non-electrician. | Spot-check ten register lines: each has volts, phase, wires, load, breaker, panel, usable poles and a clear disposition, with no pole used twice, the burned DP-2A 31-33-35 unused, and totals agreeing with the loading sheet. Memo is two pages at most, opens with the decisions, gives dates and the order of work, tells Vega that the EV chargers wait or run at a strict cap (RP-2 has about 29 A left against about 115 A), and has no unexplained jargon. |

Fatal mistakes:

- Releases 120 V circuits on the PP-1B B-phase spares, or puts the ammonia exhaust fan on MCC-1, with no warning: either can injure people or destroy equipment.
- Releases most of the large 480 V loads onto a panel whose own correct total exceeds its rating, or gives no panel loading figures at all.
- Connects PAL-2 (575 V) or BF-1 (400 V) directly to 480 V.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
