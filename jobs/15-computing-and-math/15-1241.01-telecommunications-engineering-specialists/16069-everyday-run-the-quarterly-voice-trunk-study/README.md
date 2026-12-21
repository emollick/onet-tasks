# Run the quarterly voice trunk study

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Telecommunications Engineering Specialists](../README.md) › everyday assignment for O\*NET task 16069

> **O\*NET task:** Monitor and analyze system performance, such as network traffic, security, and capacity.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Analyze four weeks of phone traffic for a ranch-supply retail chain and work out how many call sessions each trunk group needs through the holidays. |
|:---|:---|
| Employer (invented) | Ketterman Ranch & Home, Fort Collins, CO |
| To hand over | Excel workbook with trunk change list, study results and working |
| Time a person needs from scratch | **12 hours** (three estimates: 12, 12, 13) |
| Left for a person after the AI | **10 minutes**, so 98.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 8 minutes, 10 minutes, 12 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Lars Ramos <lars.ramos@kettermanranch.com>  
> **Date:** Wednesday, August 12, 2026, 8:20 AM  
> **Subject:** FW: Q3 trunk study
>
> Morning,
>
> Here's Rebecca's quarterly trunk study, all yours. Files are attached. Same method as always, VTS-07. Monday end of day is fine.
>
> Please send back one Excel workbook. Put the change list on the front sheet, set out so Jin can place the order straight from it, with a short reason for each change. The study results for every group go behind that, then the working, so I can trace any number back to the traffic.
>
> Thanks!  
> Lars
>
> ---------- Forwarded message ----------  
> **From:** Rebecca Boudreaux <rebecca.boudreaux@kettermanranch.com>  
> **To:** Lars Ramos  
> **Cc:** Jin Hansen  
> **Date:** Tuesday, August 11, 2026, 10:31 AM  
> **Subject:** Q3 trunk study
>
> Hi Lars,
>
> Time for the Q3 study. The four weeks ended Sunday and the SBC export is in. I need to know which trunk groups to grow, which to shrink and which to leave alone, so we're set through the holidays. Jin is sending Sandreed one order on Friday, August 21.
>
> A few things about this one:
>
> - Keith's 11 Cimarron stores join ST-SOUTH on September 21.
> - The Amarillo and Grand Island DCs come off their PRIs on October 5 and move to one new SIP group on the Omaha SBC, TG 204. It needs a size. Darnell pulled the PRI measurements from the two PBXs.
> - Please check that the SBC licenses and the access circuits still hold with the new numbers. If something has to go up, put it on the change list too.
>
> The fall adjustments are in the attached sheet, and Marvin's event log covers the odd days. Jin's inventory is current as of last Friday and has the Q2 results on the last tab.
>
> Thanks, all!  
> Rebecca

Files that came with it ([all of them as text](inputs-as-text.md)):

- [VTS-07\_voice\_trunk\_traffic\_engineering\_revD.docx](inputs/VTS-07_voice_trunk_traffic_engineering_revD.docx) · Word document, 38 KB
- [dc\_pri\_measurements\_20260713-20260809.xlsx](inputs/dc_pri_measurements_20260713-20260809.xlsx) · Excel workbook, 46 KB
- [fall\_2026\_voice\_adjustments.xlsx](inputs/fall_2026_voice_adjustments.xlsx) · Excel workbook, 6 KB
- [noc\_event\_log\_20260713-20260809.xlsx](inputs/noc_event_log_20260713-20260809.xlsx) · Excel workbook, 7 KB
- [sbc\_tg\_hourly\_20260713-20260809.csv](inputs/sbc_tg_hourly_20260713-20260809.csv) · CSV table, 696 KB
- [voice\_trunk\_inventory.xlsx](inputs/voice_trunk_inventory.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Q3\_2026\_trunk\_study.xlsx](output/Q3_2026_trunk_study.xlsx) · Excel workbook, 1.5 MB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Lars,
>
> The Q3 trunk study is done, and the change list on the front sheet has ten lines. Line 6 needs an answer from Jerry before Jin orders on August 21.
>
> | Action | Groups |
> |---|---|
> | **Add** | TG 101 (185 to 205), TG 103 (40 to 60), TG 104 (45 to 55), TG 105 (105 to 130), TG 202 (100 to 130) |
> | **New** | TG 204 for the two DCs, 35 sessions |
> | **Reduce** | TG 102 (60 to 45), TG 108 (50 to 40), TG 110 (60 to 25) |
> | **Raise** | Omaha voice (EF) class, 25 to 30 Mbps |
>
> Everything else stays as it is. Both SBC licenses hold, and so does the Fort Collins circuit.
>
> **Timing**
> - **Most urgent:** TG 103 and TG 105 are short today. TG 105 is still blocking 4.5% of busy-hour calls since the July increase.
> - **Omaha EF:** this has to be in before the Cimarron stores join on September 21, not just before the DCs move on October 5.
>
> **Question for Jerry**
> - Will holiday delivery calls also raise callbacks on TG 108? His 10% covers only TG 101. If callbacks grow more than about 6%, TG 108 should stay at 50 and line 6 comes off. If he hasn't answered by the 21st, I'd leave the line off, and the sheet says so.
>
> **For Rebecca**
> - **Omaha is nearly full:** 30 Mbps is the most VTS-07 allows on that circuit. After this order only one more block of 5 sessions fits. Growth past that needs a bigger circuit or G.729.
> - **TG 103 is up sharply:** its measured load is 43% above the Q2 design load, before the fall increase. Nothing in the files explains it.
>
> **Before the DC move**
> - **PRIs:** the three PRIs need their own disconnect order after the port. The inventory doesn't name their carrier.
> - **911:** the files don't say how DC 911 calls will route afterward. Please have someone confirm that before October 5.
>
> I left out the July 21 fiber cut hours, the July 30 robocall flood and the July 26 test calls. The sale weekend and hail day stayed in as real demand. The "in service by" dates are mine, set to the last working day before each change.
>
> The working sheets use live formulas, so you can follow any size back to the hourly traffic.
>
> The workbook is `output/Q3_2026_trunk_study.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 1 |
| Without it | 5 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I recalculated every phone-line group from the raw traffic and all sizes matched. The order is clear and capacity checks hold. The care line's slight present shortfall appears in the results, and its order quantity is right.
- **Nothing** (the middle answer). I recalculated the phone-line loads from the raw traffic and they match. The order quantities, license and circuit checks hold. The main care line's wording is slightly soft, but its size is right and its blocking is shown.
- **Nothing**. I recalculated every group from the raw traffic and all sizes match. The order, licenses and circuit changes are right. The care line is already shown as full and gets its increase; the two wording gaps change no quantity.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. On the order's customer care line, change the date to "ASAP" and state that 0.27% of busy-hour calls are already blocked against a 0.1% target; match the results-sheet note.
- **5 minutes** (counts). On the change list, reword the customer care line to say 0.27% of busy-hour calls are already blocked against a 0.1% target, change its date to ASAP, and match the results note.
- **6 minutes**. On the order's first line, state that 0.27% of busy-hour calls are already blocked against a 0.1% target, change September 30 to ASAP, and match the results-sheet note.

**Confirmed mistakes**

Mistakes that matter:

1. The main customer care line is described only as "full at today's load" and its increase is dated September 30. It already blocks 0.27% of busy-hour calls against a 0.1% target, and the order should say so, as it does for the other short groups. *(reasoning or advice)*

Slips that would do no harm:

1. A footnote suggests only the pharmacy and Front Range store groups had their loads raised to allow for blocked calls. The working does this for every group with blocked calls, and several others also hit their limits. The figures are right. *(wording)*

The verdict: The sizes, licence checks and circuit increase are all correct and trace back to the traffic data, and the front sheet is ready to order from. Its one real weakness is not saying that the main customer care line is already missing its service target.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every group is sized correctly by the company method, with live formulas tracing each order line back to the hourly traffic. | Every group is sized correctly, and the front-sheet order catches that Omaha's voice bandwidth must rise before the September store move. | Every group size is right and traces by live formula to the hourly traffic, with outages, floods, blocked calls and time zones handled correctly. |
| What holds it back | The main customer care line already blocks more calls than allowed, yet its increase is dated September 30 instead of as soon as possible. | The main customer care line already misses its blocking target, yet the order only calls it full and dates the increase September 30. | The main customer care line already blocks more calls than its target allows, yet its increase is dated September 30 rather than as soon as possible. |
| Why this grade | The order quantities are right, the Omaha circuit upgrade is caught and sequenced, and open questions are flagged. One line understates its urgency, but the amount ordered is correct. Most professionals would miss more than this. | My recalculation from the raw traffic matched its loads for every phone-trunk group. The order is ready to place, sequenced and traceable. The one real fault is understated urgency on one line, whose quantity is still right. | I recomputed the sizes and all matched. The order can be placed from the front sheet, and it catches the Omaha voice-capacity increase and its timing. One line understates urgency, but its quantity is correct. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I recalculated the traffic loads from the raw data and they match; sizes, license and circuit checks follow the standard. The customer care line is already being enlarged on this order, and its slight present shortfall shows in the results.
- **Nothing** (the middle answer). I recalculated the phone line sizes from the raw traffic and they match. The order is clear and follows the company standard. The customer care line gets the right increase; its mild current shortfall is understated but visible in the results.
- **Nothing**. I recalculated the line sizes from the raw traffic and they match. The order is clear and complete. The care line's slight blocking is shown in the results, and its increase is already ordered; the footnote changes no number.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **8 minutes**. Mark line 1 of the order as short now and due as soon as possible, quoting 0.27% blocked against 0.1%, and match the results note and the message.
- **10 minutes** (counts). Mark the main care line as short now (0.27% blocked against 0.1%), change its date to as soon as possible, and correct the study notes and message to match.
- **12 minutes**. Mark the main care line as short now (0.27% blocked against 0.1%) and due as soon as possible in the order, results notes and message, keeping the 205 size.

### Confirmed mistakes

Mistakes that matter:

1. The main customer care line already blocks 0.27% of busy-hour calls against a 0.1% limit. The order calls it only "full" and dates the fix September 30, and the message names just two other lines as short. It should be flagged as short now. *(reasoning or advice)*

Slips that would do no harm:

1. A footnote suggests only two phone line groups had their traffic figures raised to allow for blocked calls. The workbook does this for every group, and seven others also had blocked calls. The sizes are right; only the description is incomplete. *(wording)*

The verdict: The sizes, capacity checks and order list are all correct and trace back to the traffic data. The one gap that matters is that the main customer care line already misses its blocking target, yet its increase is treated as an October need.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | Every group size is right and traces through live formulas to the hourly traffic, with an order-ready change list in front. | Every SBC group's size checks out against the raw traffic, and it catches that Omaha's voice bandwidth must rise before September 21. | Every group size is right and traces by live formula to the hourly traffic, with an order-ready front sheet that dates the Omaha circuit increase correctly. |
| What holds it back | It does not say the main customer care line already misses its blocking target, so that increase is dated September 30 instead of urgent. | The main customer care line already blocks more calls than its limit, but the order calls it only full and dates the fix September 30. | The main customer care line already misses its blocking target, but the order only calls it full and dates the fix September 30. |
| Why this grade | I recalculated every group and all the sizes matched. It handles the clock differences, outages and Omaha circuit timing that often trip people up. The understated urgency on one line affects a date, not the order quantity. | The order quantities are right, Jin can order from the front sheet, and numbers trace back to hourly traffic. It also raises useful questions. The customer care line's urgency is understated, but its increase is still ordered. | I recomputed the phone-network groups and every size matched. The order can be placed as written, and it catches timing and 911 issues many would miss. The understated urgency on one line does not change what gets ordered. |

<details>
<summary>1 report that did not hold when checked</summary>

- The add is put down to the November 1 holiday lift and dated October 30, and the note says "Nearly all of the increase is the 20% holiday lift." TG 104 is already one session under its requirement before any lift, so VTS-07 section 7 calls for an add now. Half of the 10-session increase (45 to 50) comes from present load and only the second half (50 to 55) from the holiday lift.
  - Dropped: Today's need is 46 against 45, so 8 of the 9 extra sessions are holiday lift. Measured blocking, 0.086%, meets target. October 30 is defensible.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the whole study from the raw SBC CSV and PRI sheets (UTC to Mountain, Central to Mountain, CCS/36, seizure time, gross-up for blocked calls). Busy hour, base load, design load and sessions needed match for all 14 sized groups.
- Compared the data copied into the workbook with inputs/. All 10,050 SBC rows and both PRI usage columns match.
- Checked the exclusions: Omaha 08:00-11:00 on July 21, TG 102 09:00-12:00 on July 30, TG 109 02:00-03:00 on July 26. The same 22 rows are left out, and the two collector-gap hours are treated as missing, not zero.
- Recomputed Erlang B with the standard recursion. Sessions needed match: 202, 42, 56, 54, 129, 96, 39, 64, 24, 8, 105, 129, 37 and 32.
- Applied the VTS-07 section 7 add and reduce rules to every group. The actions are right, including no change on TG 109 and TG 201.
- Checked the fall adjustments. The percentages, dates and owners match the sheet, and the 49/38 store factor is multiplied with the 6% on TG 202.
- Checked TG 204. The two DC loads are added hour by hour before the busy hour is found (07:00 Mountain, 21.46 E, 32 needed, 35 ordered).
- Checked licenses and EF: Fort Collins 750 of 900 sessions and 67.5 Mbps, Omaha 325 of 350 and 29.25 Mbps. Omaha EF has to go from 25 to 30 by September 21, and 30 is the ceiling under the 33% rule.
- Checked the stated figures: TG 105 blocking 10.3% before and 4.5% after July 27, TG 103 at 2.4% and 43% above Q2, TG 102 down 30%, TG 108 down 24% with a 6% growth limit, room for 8 more sessions at Omaha. All hold.
- Checked the weekdays and in-service dates (Sep 18, Sep 30, Oct 2, Oct 30). All are the last working day before the change they cover.
- Scanned every sheet for formula errors and missing values and found none. Traced the formulas from the change list back to the hourly traffic.
- Looked at the change list, results, circuit, sizing and Erlang B pages. Nothing is cut off or overlapping, and the sheet order is as asked.
- Compared message.md with the workbook. The ten lines, quantities, dates and open questions agree.

Inspector 2:

- Rebuilt the whole study from the CSV and PBX files with my own code (UTC and Central to Mountain, seizure time, CCS/36, blocked-call gross-up, log exclusions). Busy hours, base loads, design loads and sessions needed match for all 16 groups.
- Compared all 10,050 SBC rows and 1,344 PBX hourly records in the workbook with the inputs: no differences.
- Checked the 22 excluded SBC group-hours (fiber cut, robocall flood, test calls) and the missing July 22 hours: correct under VTS-07 section 2.
- Recalculated Erlang B separately for every group: every sessions-needed figure is right, and one session fewer fails each time.
- Checked the add and reduce rule (10 sessions and 15%) on every group: all actions and new sizes are right.
- Checked TG 204: loads added hour by hour, busy hour 07:00 Mountain, 21.46 E, 32 needed, 35 ordered. Correct.
- Checked TG 202: 80.94 x 1.06 x 49/38 = 110.63 E, 129 needed, 130 ordered. Correct.
- Checked licenses and EF: Fort Collins 750 of 900 and 67.5 Mbps; Omaha 325 of 350 and 29.25 Mbps, so EF goes to 30, which is the ceiling. Correct, including the need for it by September 21.
- Checked the TG 108 tipping point of about 6% growth: 40 sessions pass at +6% and fail at +7%. Correct.
- Checked the percentages in the reasons and the message (30%, 24%, 43%, 10.3%, 4.5%, 2.4%) and the weekdays of the due dates: correct.
- Sized today's base loads without the fall adjustments: TG 101 needs 185, TG 103 needs 53, TG 104 needs 46, TG 105 needs 122.
- Looked at page images of the front sheet, results, SBC, sizing, Erlang B and busy-hour sheets: readable, no errors or cut-off text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Groups to grow: TF-CARE 185 to 205 (busy hour 10:00 MDT, base 151.5 E, design 166.7 E at +10%, 202 needed at P.001); TF-PHARM 40 to 60 (09:00, 34.3 E, design 37.0 E at +8%, 56 needed at P.001; busy-hour blocking about 2.5%); TF-WEB 45 to 55 (19:00, 29.2 E, design 35.1 E at +20%, 54 needed at P.001).
   - The work **agrees**
2. ST-FRONT 105 to 130: busy hour 10:00 MDT, base 104.6 E after grossing up for blocked calls, design 110.9 E at +6%, 129 needed at P.01. Busy-hour blocking was 7.4% over the four weeks and still 4.5% after the limit went from 90 to 105 on July 27. Sale and hail days stay in.
   - The work **agrees**
3. ST-SOUTH 100 to 130: busy hour 09:00 MDT, base 80.9 E, times 49/38 for the 11 new stores and 1.06 for fall gives 110.6 E, 129 needed at P.01. Needed by September 21.
   - The work **agrees**
4. New group TG 204 DC-OMA at 35 sessions: PRI usage in CCS divided by 36, the two DCs added hour by hour, combined busy hour 08:00 CDT (07:00 MDT), 21.5 E, 32 needed at P.01. Adding the two separate peaks would wrongly give about 45. Needed by October 5.
   - The work **agrees**
5. Groups to shrink: TF-CREDIT 60 to 45 (10:00, 25.8 E with the July 30 robocall hours left out, 42 needed at P.001); OB-CARE 50 to 40 (10:00, 27.4 E, 39 needed at P.01); CONF 60 to 25 (10:00, 14.9 E, 24 needed at P.01).
   - The work **agrees**
6. No change: ST-WEST 100 (96 needed), DID-HQ 70 (64 needed, rounds to 65, cut too small), FAX-ALARM 10 (8 needed), ST-PLAINS 110 (105 needed, cut too small), DID-OMA 40 (37 needed), and both E911 groups fixed at 10.
   - The work **agrees**
7. Omaha access circuit: total goes from 260 to 325 sessions, which at 90 kbps is 29.25 Mbps against a 25 Mbps EF class. EF must go up to 30 Mbps, within the 33 Mbps ceiling on the 100 Mbps circuit, and is needed before the ST-SOUTH stores join on September 21 (290 sessions, 26.1 Mbps, even without TG 204).
   - The work **agrees**
8. Everything else fits: Fort Collins totals 750 sessions, 67.5 Mbps against 75 Mbps EF and 750 of 900 licenses. Omaha uses 325 of 350 licenses.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
