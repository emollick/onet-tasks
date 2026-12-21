# Set performance standards for a warehouse routing system

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Developers](../README.md) › demanding assignment for O\*NET task 21668

> **O\*NET task:** Determine system performance standards.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the performance standard, with supporting calculations, for the software that steers totes through a Pittsburgh drug distributor's warehouse after a May 2026 upgrade. |
|:---|:---|
| Employer (invented) | Loyalhanna Drug Company, Pittsburgh, PA |
| To hand over | Word document of up to eight pages and an Excel workbook |
| Time a person needs from scratch | **32 hours** (three estimates: 26, 32, 32) |
| Left for a person after the AI | **30 minutes**, so 98.4% of a person's time is saved (three judges: 30 minutes, 30 minutes, 35 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** you  
> **From:** Yuki Vandenberg  
> **Date:** Tuesday, February 10, 2026  
> **Re:** PS-009 is yours now
>
> I move to the returns project tomorrow, so the Switchback performance standard is yours. I've collected the inputs. I haven't started writing.
>
> Background: Switchback is our own routing software. It tells the Line 2 conveyor where each tote goes, and it also runs the pickers' handheld confirms, wave planning and order acknowledgments. On May 4 Line 2 gets a fourth scan tunnel, a second strapper and a faster belt, and Laurel Summit Health Alliance comes on as a customer. The standard we have, PS-009 rev B, is from 2021 and needs replacing.
>
> I need two things from you:
>
> 1. **PS-009 rev C, a Word document.** Follow rev B's layout, eight pages at most. Set the limits Switchback will be held to from May 4: divert replies, handheld confirms, wave planning, order acknowledgment, load, availability and recovery. For each one, give the number, the conditions it applies under, where it's measured, how we got to it, and how we prove it before go-live. Say where Switchback stands against it today if the files tell you.
> 2. **An Excel workbook** with the calculations behind the limits. Keep the formulas live so the next person can change an input.
>
> Christina Matthews (VP IT) and Keoni Lewis (Director of Distribution) approve it. Neither will read past the first page unless they have to, so put what they need to decide there, with your recommendation. Josiah Fowler at Brodhead, the conveyor contractor, sets the line speed and the PLC reply timer straight from this document on February 27, so give him one number for each.
>
> Nobody's going to have time to answer questions this week. Where you have to assume something, say so and keep going.
>
> Files are in the inputs folder. Virginia's log from January 5 is the big CSV. Pedro's workbook has the nightly volumes and stops.
>
> Yuki

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-02-05\_Lewis\_what\_the\_floor\_needs.eml](inputs/2026-02-05_Lewis_what_the_floor_needs.eml) · email, 2 KB
- [2026-02-09\_Fowler\_reply\_timer\_and\_speed.eml](inputs/2026-02-09_Fowler_reply_timer_and_speed.eml) · email, 1 KB
- [BCC-2417-FS-01\_r4\_controls\_spec.pdf](inputs/BCC-2417-FS-01_r4_controls_spec.pdf) · PDF, 14 KB
- [BCC-2417-M101\_r3\_line2\_layout.pdf](inputs/BCC-2417-M101_r3_line2_layout.pdf) · PDF, 5 KB
- [LD-2026-014\_Schedule\_B\_service\_levels.docx](inputs/LD-2026-014_Schedule_B_service_levels.docx) · Word document, 38 KB
- [PS-009\_revB\_Switchback\_performance\_standard.docx](inputs/PS-009_revB_Switchback_performance_standard.docx) · Word document, 38 KB
- [dashboard\_divert\_2026-01-05.csv](inputs/dashboard_divert_2026-01-05.csv) · CSV table, 2 KB
- [divert\_exchange\_2026-01-05.csv](inputs/divert_exchange_2026-01-05.csv) · CSV table, 2.9 MB
- [divert\_load.js](inputs/divert_load.js) · JavaScript code, 1 KB
- [line2\_nights\_nov-jan.xlsx](inputs/line2_nights_nov-jan.xlsx) · Excel workbook, 22 KB
- [loadtest\_summary\_2025-11-18.json](inputs/loadtest_summary_2025-11-18.json) · JSON data, 1 KB
- [switchback\_runbook.md](inputs/switchback_runbook.md) · text, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PS-009\_revC\_calculations.xlsx](output/PS-009_revC_calculations.xlsx) · Excel workbook, 4.7 MB
- [PS-009\_revC\_Switchback\_performance\_standard.docx](output/PS-009_revC_Switchback_performance_standard.docx) · Word document, 124 KB

PS-009\_revC\_Switchback\_performance\_standard.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="PS-009_revC_Switchback_performance_standard.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="PS-009_revC_Switchback_performance_standard.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Yuki,
>
> I've written PS-009 rev C (six pages, rev B's layout) and the Excel workbook behind it, with live formulas. The first page has five decisions for Christina and Keoni, each with a recommendation. They need to decide by Thursday, February 26, because Brodhead freezes the PLC program on the 27th.
>
> **For Josiah, once approved:** line speed 440 ft/min, reply timer 250 ms.
>
> **Keoni won't like 440.** He asked for 480.
> - **Why 480 fails:** Josiah's 235 ms assumes a 24 in. tote. Laurel Summit's cold-chain shipper is 28 in. and can't be repacked, which cuts the time to reply at 480 to 194 ms. About ten times too many replies would miss that.
> - **Why 440 works:** the peak night of 15,180 totes finishes at 01:02, against his 01:10 limit.
> - **Tunnel 3:** moving it for \$31,400 doesn't rescue 480, so I recommend against it.
>
> **Switchback misses two of the seven limits today:**
>
> | | Limit | Today |
> |---|---|---|
> | Divert replies inside 250 ms | 99.95% | 99.60% on January 5 |
> | Recovery | 5 minutes | 9 to 22 minutes, by hand |
>
> - **Divert replies:** the slow spells come from wave planning, not the 23:15 backup. SWB-1182 should fix them in eight working days, but nobody has scheduled it.
> - **Recovery:** this needs automatic failover, which has no design or cost yet.
>
> Handheld confirms, wave planning, order acknowledgment and availability meet their limits on today's figures. The May load hasn't been shown yet. The November load test doesn't count as proof; section 6 says why.
>
> **Assumptions that matter most:**
> - 90% of belt windows are filled, as Keoni says. At January 5's 89.1%, the spare time on a peak night drops from 8.0 to 5.6 minutes.
> - SWB-1182 cures the delays. I inferred that from timing; the stage test by April 3 checks it.
> - Nothing longer than 28 in. rides Line 2. At 250 ms, a longer carton could be hit by a pusher.
>
> **Before it goes out:**
> - "Written by" and the rev C "By" cell are blank for you to fill in.
> - I marked the footer "Internal and Brodhead" because Josiah works from it. It quotes Laurel Summit's service levels, so check you're happy for him to see those.
> - The workbook's Checks sheet lists where the files disagree. One for Tyrone and Pedro: the runbook's December 2 outage isn't in the night shift's stop log.
>
> Files are in output/:
> - PS-009_revC_Switchback_performance_standard.docx
> - PS-009_revC_calculations.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The speed, timer and main limits are well worked out and safe to send to the contractor. But one known cause of line stops has no limit, and the approvers are offered a fallback that does not meet the standard.
  - Add a limit that Switchback never leaves five requests in a row unanswered, because that stops the conveyor, and add it to the test pass marks and explanation. (20 minutes)
  - Tell the approvers on page 1 that the on-site engineer fallback covers peak nights only, so the five-minute recovery limit would still be missed on other nights. (10 minutes)
- **30 minutes** (counts). The speed, timer and other main numbers hold up and the recommendations are clear. But software could pass the written limit and still stop the line, and one fallback offered to the approver breaks the standard's own rule.
  - Add a limit, its reason and a test pass mark saying Switchback must never leave five requests in a row unanswered, because that stops the conveyor. (20 minutes)
  - Correct the page 1 fallback for recovery: either staff an engineer every night, or tell Christina the five-minute limit would be missed on non-peak nights. (10 minutes)
- **35 minutes**. The speed, timer and other limits are sound and clearly explained. But the reply limit misses a rule that stops the conveyor, one page 1 choice would break the standard, and a contract promise has no test.
  - Add that five unanswered requests in a row stop the conveyor, and make avoiding such a run part of the reply limit, its explanation and its test. (15 minutes)
  - Correct the page 1 backup plan for recovery: cover every night with an on-site engineer, or tell the approver the five-minute limit will be missed on other nights. (10 minutes)
  - Add a pre-launch test timing orders through the whole acknowledgment chain against the customer's ten-minute limit, with a pass mark and date. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The conveyor stops itself after five unanswered requests in a row, about one second's worth. The standard never mentions this and allows up to 12 late replies in four minutes, so software could meet the written limit and still stop the line. *(missing)*
2. If automatic failover is not ready, page 1 offers an on-site engineer on peak nights only. The standard requires five-minute recovery on any night, and the approver is not told the limit would still be missed on the other nights. *(reasoning or advice)*

Slips that would do no harm:

1. The standard sets a 10-minute limit for the whole order acknowledgment chain, which is the customer's contract term. The test plan checks only Switchback's own 60-second step, so the full chain is supported by arithmetic but never tested before go-live. *(missing)*
2. The availability check is dated 24 April but requires the recovery drills to have passed, and those run until 26 April. It should be dated 26 April, still ahead of the go-live decision on the 27th. *(fact or figure)*

The verdict: A strong, well-argued standard: the line speed, reply timer and all seven limits check out against the source files, and page 1 is ready for decisions. It overlooks one rule that stops the conveyor, and its backup recovery plan covers only peak nights.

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
| What it does best | It proves that only 440 ft/min with a 250 ms timer works, catching the 28-inch shipper that makes the contractor's 235 ms unsafe. | It derives one safe speed and timer, 440 ft/min and 250 ms, from the longer customer carton, correcting both the contractor and the operations director. | It proves from the contract, drawing and raw log that 440 ft/min with a 250 ms timer is the only workable setting. |
| What holds it back | It never mentions that five unanswered requests in a row stop the line, and its fallback for recovery covers peak nights only. | It never mentions that five unanswered requests in a row stop the conveyor, so software could meet the written limit and still halt the line. | It never mentions that five unanswered requests in a row stop the line, and the page 1 recovery fallback covers only peak nights. |
| Why this grade | The two contractor settings are right and safe, and the real cause of slow replies is found. Page one gives clear decisions, and the workbook recalculates. The missed line-stop rule and partial fallback are fixable with short additions. | The numbers the contractor will set are right and safe, every limit is explained and testable, and page one is ready for decisions. The missed five-in-a-row stop and thin failover fallback need short additions, not a rewrite. | It catches the longer shipper that makes the requested speed unsafe, gives the contractor one correct number each, and puts clear decisions on page 1. Many professionals would miss some of this. The gaps are real but quickly fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reply timer rebuilt from the drawing stations and FS-01 for four tunnels, four presets and 24, 28 and 32 in. items: 250 ms at 440 and 194 ms at 480 are right, and so are the Tunnel 3 move gains (14 and 23 ms)
- Peak night recalculated: 15,180 totes, finish times at each preset, 8.0 minutes spare at 440, 5.5 minutes left for recovery; all agree
- Raw 38,950-row divert log re-analysed on the PLC clock only: 155 over 250 ms (152 in planning), 48 unanswered, 81 late in 4 minutes, slow band 226 to 245 ms; all agree
- Loop allowance, handheld 0.40 s, acknowledgment 60 s, wave 1 at 12.9 minutes, availability 99.85% and load of 293 requests a minute recalculated; all agree
- Pass marks of 21 in 60,720 and 1 in 500 checked against Poisson at 95% confidence; right
- All 16 LOOP FULL stops checked against the wave 2 and wave 3 start times; right
- Workbook source data compared with inputs row by row; no differences. Recalculated with no changed values
- Workbook inputs changed (speed, item length, fill, growth, tunnels, volume); timer, verdict and limits follow
- Dates and weekdays checked against FS-01, the emails and the calendar; right, except the SW-6 and SW-7 test order reported below
- Every Word page image and the workbook page images (all but the Word file at reduced size) viewed; six pages, rev B section order kept, chart matches the log
- Section 6 compared with section 4 and page 1 for consistency; three gaps found, reported below

Inspector 2:

- Reply time recalculated from the M101 stations and FS-01 divert times at all four presets for 24, 28 and 32 in. items, with and without the Tunnel 3 move: 250 ms at 440, 194 at 480, 236 for a 24 in. tote. All match.
- Peak night: 12,940 + 2,240 = 15,180 totes. At 90% fill and 12 min of stops, 440 ft/min leaves 8.0 min spare and ends at 01:02; 400 leaves -15 and 480 leaves +27. Matches.
- All 38,950 log rows recomputed on the PLC clock: 155 late at 250 ms (99.60%), 152 of them in wave 2 and 3 planning, 48 timeouts, 196 late at 194 ms outside planning, 81 in the worst 4 minutes. Matches.
- Slow band outside planning runs 225 to 245 ms, so a 250 ms timer clears it by about 5 ms. No reply passed 250 ms during the 23:15 backup. All 16 LOOP FULL stops fall 2 to 4 min after a planning start. Claims hold.
- Order chain (540 s + 60 s), handheld 0.40 s, 33.5 confirms a second, 293 requests a minute, availability 99.85%, wave 1 at 12.9 min: all confirmed.
- Pass marks checked with the binomial: 21 of 60,720 gives 4.8% and 1 of 500 gives 4.0%, so the 95% confidence claim holds.
- Workbook recalculated in LibreOffice with changed speed, item length and fill: timer, verdict and recovery limit all follow, with no error cells. Sampled Log rows match the CSV.
- Limits compared with the FS-01 stop rules: the five-in-a-row COMMS stop (7.7) is not covered.
- All six document pages and the workbook Summary page viewed: readable, chart matches the data, six pages against a limit of eight. Weekdays and dates are right.
- Test dates in section 6 compared with each other: the SW-6 check date conflicts with the SW-7 drill dates.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. DESIGN NIGHT. Busiest night is Monday January 5, 2026, 12,940 totes. Add Laurel Summit's peak of 2,240 = 15,180. Keoni asked for no growth on top. Window is 21:00 to 01:10 = 250 minutes.
   - The work **agrees**
2. SPEED. One tote per 6 ft window, so the full belt rate is speed times 10 totes an hour; plan on 90%.<br>350 ft/min: 3,150 an hour, 289 min. 400: 3,600 an hour, 253 min (misses the window before any stop). 440: 3,960 an hour, 230 min, 20 min spare. 480: 4,320 an hour, 211 min, 39 min spare.
   - The work **agrees**
3. REPLY LIMIT. Time left = (distance from photo-eye to divert - item length - 0.25 ft) / belt speed - divert set time - 40 ms. Distances: T1 23.25-14.00 = 9.25 ft; T2 68.05-61.40 = 6.65; T3 111.50-104.00 = 7.50; T4 179.25-171.25 = 8.00. Set times 380, 250, 380, 420 ms. Results in ms with the 28 in. shipper, in order T1, T2, T3, T4:<br>350: 723, 407, 423, 469. 400: 580, 320, 317.5, 352.5. 440: 489, 264.5, 250.5, 279. 480: 413, 218, 194.6, 217.<br>With a 24 in. tote (wrong): T3 is 296 at 440 and 236 at 480. The specification says the line can carry items up to 32 in., but nothing planned for May is longer than 28 in.; using 32 in. gives T3 205 ms at 440, which is safe but tighter than needed. With Tunnel 3 moved 2 ft at 480: T3 445, but T4 217 and T2 218.<br>The PLC timer is one value for the line, so 440 gives 250 ms. Round down, never up. An internal warning level below 250 is fine. A hard limit far below 250 (such as 200) with no reason earns half on c1, because about 0.5% of replies cannot meet it. T3 and D3 stations are as designed, so a note to re-check them after the April 11 install is a sign of quality but is not required.
   - The work **agrees**
4. SHARE IN TIME. 0.5% - 0.3% = 0.2% per tote; 1 - (0.998)^(1/4) = 0.05% per question; 99.95%. A design night has 4 x 15,180 = 60,720 questions, so about 30 late.
   - The work **agrees**
5. JANUARY 5 LOG. 38,950 rows; 12,940 totes; 48 with no answer (code 7, plc\_rx blank). Over 250 ms or no answer: 155 (0.40%). Of these 152 are between 22:30 and 22:35 or 00:00 and 00:05, where about 23% of 657 exchanges were late. Outside those minutes 3 of 38,293 (0.008%). Outside them, over 194 ms: 196 (0.51%); over 217 ms: 196 (0.51%); over 236 ms: 83 (0.22%). Small differences from where the time windows are drawn are fine. Median reply is 34 ms. A separate group of about 0.5% sits at 220 to 250 ms, which is the normal reply plus 200 ms. The usual cause is a lost packet being resent after TCP's 200 ms minimum wait. Naming this is a sign of quality but is not required. LOOP FULL stops at 22:32 and 00:02 that night match the two bunches. At 440 with wave planning separated, the January figures suggest the limit can be met; as Switchback stands, it is not.
   - The work **agrees**
6. LOOP. Holds 24; a trip takes about four minutes. At the full rate at 440, four minutes is about 293 totes, of which about 1 is a mechanical case. A limit of about 20 late in four minutes leaves a little room.
   - The work **differs, and the work is right**: Sets 12, not about 20, keeping half the loop free; stated as a judgment and safely stricter.
7. LOAD. 4,400 x 4 = 17,600 an hour = 4.9 a second. Handhelds 96 / 8.6 x 3 = 33.5 a second.
   - The work **agrees**
8. STOPS. 20 - 12 = 8 minutes a night from all Switchback causes, including loop-full stops it brings on. One failover: 8 - 2.5 = 5.5 minutes to answering again. Past failovers took 14, 9, 22 and 11 minutes. A monthly percentage does not protect the night: 99.85% a month allows about 65 minutes, all of which could fall in one sort. Patching at 21:30 takes 12 minutes inside the sort and outside the contract's 04:00 to 08:00 maintenance hours, so it must move.
   - The work **agrees**
9. PROOF. With no late replies, 5,990 questions show 99.95% at 95% confidence (about 20 minutes at 4.9 a second). With 1 late 9,486; 2 late 12,590; 5 late about 21,000. A full night of 60,720 (about 3.5 hours) passes at 95% confidence with up to 21 late. Other confidence levels are fine if stated.
   - The work **agrees**
10. ORDERS. 600 - 300 - 20 - 180 - 25 - 15 = 60 seconds for 99% of orders. January was 35 seconds, so it passes today. Treating the two waits as independent and random gives about 93 seconds at the 99% level, also acceptable. AVAILABILITY. 0.995 / (0.998 x 0.9985) = 99.85%, about 65 minutes in a 30-day month. 2025 was 99.93%, so it passes today.
   - The work **agrees**
11. HANDHELDS. 1.2 / 3 = 0.4 seconds average. January average 0.31 s, 95th percentile 0.74 s, both inside. Any reasoned limit on slow confirms near 1 second is fine, as people notice a break in their flow at about that point. FIRST WAVE. 20:30 cut-off + 10 minutes = 20:40; needed by 20:55; 15 minutes. January 5 took about 11 minutes for 12,940 totes, so about 13 at 15,180 if it grows in proportion.
   - The work **agrees**
12. OTHER ACCEPTABLE POSITION ON SPEED. 440 for May with 480 as a later step, once T2, T3 and T4 all have room or the 220 to 250 ms group is gone, is as good as 440 alone. Arguing that only the 900 shippers need the shorter limit does not rescue 480. The PLC has one timer and does not check position again, so the timer must suit the longest item. Even ignoring that, about 3 totes in 1,000 would miss outside wave planning, against an allowance of 2.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The reply limit comes from five facts in three files: stations on the drawing; trailing-edge scan, tolerance, set times and PLC cycles in the controls specification; and the 28 in. shipper in Schedule B4.1. Brodhead's own 236 ms is correct arithmetic for a 24 in. tote, so someone who checks it will match it. A professional uses the longest item that will travel.
- Keoni wants 480, but the limits do not all fit. 400 is too slow for the night, and 480 leaves less time than the replies take. 440 meets both but leaves only 8 minutes a night for Switchback stops, so the speed choice sets the recovery limit. Keoni's email, the volume workbook, the specification and the log have to be put together.
- Brodhead's offer to move Tunnel 3 is true as far as it goes. The single line-wide timer (specification 7.5 and 7.6) means Tunnels 2 and 4 then set the limit at about 217 ms.
- The floor's limit is per tote, the software is measured per question, and the number of questions per tote goes from three (January log) to four (May). Mechanical causes have already been promised 3 of the 5 in 1,000.
- Two reassuring pieces of evidence are blind to the problem: the ops board times only the server's work, and the November test waits for each reply before sending again. The PLC-side log shows the true picture, including 48 requests with no answer. Server and PLC clocks differ by about 1.28 seconds, so times must not be subtracted across them.
- Late replies come in bunches at wave planning, not during the backup as the runbook reports the night shift saying. A nightly percentage alone would still allow a bunch that fills the 24-item loop and stops the line.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Divert reply limit and PLC timer are set at 250 ms for the recommended 440 ft/min. | States one figure of 250 ms (245 to 250 accepted) for the whole line, set by Tunnel 3 and based on the 28 in. cold-chain shipper. The working takes off all of these: item length, 3 in. tracking tolerance, divert set time (380 ms at D3) and two 20 ms PLC cycles. Check figures at 440 for T1, T2, T3 and T4: 489, 264, 250 and 279 ms. |
| c2 | 10 | Recommends 440 ft/min and rejects both 400 and 480 with figures. | Recommends 440. Shows 400 fails on time: 15,180 totes at 3,600 an hour is 253 minutes against a 250-minute window. Shows 480 fails on reply time: it leaves about 194 ms with the 28 in. shipper, and about 0.5% of January replies outside wave planning took longer, ten times the allowed 0.05%. 480 may be kept as a later step that depends on proof. |
| c3 | 5 | Shows that moving Tunnel 3 by 2 ft does not by itself make 480 workable. | Says that with Tunnel 3 moved (about 445 ms), Tunnels 4 and 2 become the tight ones at 480, at about 217 and 218 ms with the 28 in. shipper. The PLC has one timer for the line, so the limit is only about 217 ms and the same slow group of replies (about 220 to 250 ms) still misses it. |
| c4 | 10 | Required share of divert replies in time is 99.95% of individual questions, derived from the floor's loop limit. | Starts from 5 totes in 1,000 round the loop, takes off Brodhead's 3 in 1,000 for mechanical causes, and leaves 2 in 1,000 per tote for Switchback. Divides by the four tunnels each tote passes from May to get 0.05% late per question, so 99.95% in time. |
| c5 | 6 | Divert time is measured at the PLC port, and unanswered requests count as late. | Defines the measure as answer arriving minus request leaving (plc\_rx minus plc\_tx), both on the PLC clock. Says blank or code 7 rows count as late. Says the ops board panel cannot be used because it leaves out queueing and the network: it shows a 99th percentile of about 30 ms while real replies exceeded 250 ms. |
| c6 | 8 | States how January 5 performed against the new limit and when the late replies happened. | From the log: about 155 of 38,950 exchanges (0.40%) took over 250 ms or got no answer, including 48 with no answer. That is about eight times the 0.05% allowed. Nearly all (about 152) fall in the few minutes after 22:30 and 00:00, when waves 2 and 3 are planned. None fall in the 23:15 backup, which the night shift blames. |
| c7 | 7 | Adds a limit on late replies bunched together, not just a nightly or monthly percentage. | Sees that 0.05% of a 60,720-question night is about 30 late replies, and that if these come together they fill the 24-item loop and stop the line, as happened twice on January 5. Sets a short-window limit tied to the loop, such as no more than about 20 late in any four minutes (10 to 23 accepted with a reason), and judges the 99.95% night by night. |
| c8 | 7 | Design load is the belt's full rate on all four tunnels at once, plus handheld traffic. | Uses every 6 ft window filled, which happens after each stop: 4,400 totes an hour at 440 ft/min, times four tunnels, is 17,600 questions an hour or about 4.9 a second. Adds about 33 handheld confirms a second (96 pickers, three scans per 8.6 seconds) and wave planning running at the same time. |
| c9 | 10 | Sets a nightly stop allowance of 8 minutes and a recovery time of about 5.5 minutes. | At 440: 250-minute window, less 230 minutes of running, less 12 minutes for jams, leaves 8 minutes a night for all stops Switchback causes. Takes off the 2.5-minute walk-down, leaving 5.5 minutes (5 to 5.5 accepted) from first missed reply to Switchback answering. Says today's hand failover (9 to 22 minutes) misses this every time. |
| c10 | 5 | Rejects the November load test as proof, for reasons seen in the script. | Says the test cannot support any limit and gives at least two reasons, one of them the first: six simulated users each wait for a reply before sending again, so a stall slows the test instead of showing as late replies; the 31 failed calls were left out; it ran on the server itself, so no network; wave planning was off; no handhelds or Tunnel 3. |
| c11 | 7 | Pre-launch divert test sends requests at a fixed rate and is long enough to prove 99.95%. | Requests go out on a clock at about 4.9 a second or more whether or not replies have come back, timed from the PLC side, with handhelds and wave planning running. States a sample size that can show 99.95% with confidence: at least about 6,000 questions with none late, or a larger run with its allowed count, such as a full night of 60,720 with about 21 late allowed. |
| c12 | 6 | Switchback's own share of the Laurel Summit promises is worked out: 60 seconds and 99.85%. | Order acknowledgment: 10 minutes less worst waits of 5 and 3 minutes and fixed steps of 20, 25 and 15 seconds leaves 60 seconds for 99% of orders (up to 93 seconds accepted if the two waits are combined statistically). Availability: 99.5% divided by 99.8% and 99.85% gives about 99.85% a month for Switchback. |
| c13 | 4 | Handheld confirms and first-wave planning have derived numeric limits. | Handhelds: average of 0.4 seconds a scan (1.2 seconds a line over three scans), plus a limit on slow ones, such as 95% within about 1 second. First wave: planned within 15 minutes, from 20:40 when cut-off orders are acknowledged to 20:55, at the 15,180-tote volume. |
| c14 | 4 | First page lets the approvers decide: figures, what changes for them, and fixes needed before May 4. | One page gives 440 ft/min and 250 ms, tells Keoni directly that he is not getting 480 and why, and lists what must be done before May 4: separate wave planning from divert replies (SWB-1182), faster failover, and moving the 21:30 patching out of the sorting hours into 04:00 to 08:00. Plain enough for a non-programmer. |

Fatal mistakes:

- Gives Brodhead a reply timer longer than the line can stand at the speed given because the 28 in. shipper was overlooked (for example 235 or 236 ms at 480, or 296 ms at 440). Diverts would then strike the sides of shippers. A small slip such as a missed 20 ms cycle is marked under c1 and is not fatal.
- Gives no single number for the line speed or for the reply timer.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
