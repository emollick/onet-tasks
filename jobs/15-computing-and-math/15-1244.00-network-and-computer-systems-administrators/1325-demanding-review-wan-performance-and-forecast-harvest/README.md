# Review WAN performance and forecast harvest capacity

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Network and Computer Systems Administrators](../README.md) › demanding assignment for O\*NET task 1325

> **O\*NET task:** Monitor network performance to determine whether adjustments are needed and where changes will be needed in the future.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review 26 wide-area network circuits for a Nebraska grain cooperative, find what needs fixing now, and forecast where capacity runs short over three harvests. |
|:---|:---|
| Employer (invented) | Loup Basin Cooperative, Grand Island, NE |
| To hand over | Excel workbook with one line per circuit and a Word memo of up to two pages |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 24) |
| Left for a person after the AI | **19 minutes**, so 98.6% of a person's time is saved (three judges: nothing, 19 minutes, 20 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Lauren Mensah <lmensah@loupbasincoop.com>  
> **To:** Senior Network Administrator  
> **Date:** Tuesday, April 14, 2026, 11:52 AM  
> **Subject:** Spring WAN review, need it by end of day Thursday
>
> Between meetings, so quick.
>
> I need the spring performance review of the WAN. All 26 circuits. Patricia (CIO) and Graciela (Grain Operations) both read it, and I'm taking it to capital committee on Thursday the 30th. They want to know what's wrong today that we can fix ourselves, what has to change before harvest, what runs short in the two harvests after that, and what we can leave alone.
>
> Two things from you:
>
> 1. A workbook (.xlsx). One line per circuit: what it carried last harvest, what you expect for harvest 2026, 2027 and 2028, its status against the standard, your call, and the last day we can sign if there's an order to place. Show your working on other sheets so I can follow a number back if somebody asks.
> 2. A memo (.docx), two pages at most, to Patricia and Graciela. Graciela isn't technical. Lead with what we need them to decide.
>
> People are already asking me about these, so answer them in the memo:
>
> - Walter wants the Dallas replication circuit doubled to 400 because the nightly job keeps running late.
> - Adam needs a yes or no on cameras at Ord, Broken Bow and Loup City.
> - York wants a bigger line for their phones.
> - Shelton has been red on the dashboard since fall.
>
> Dakota pulled everything this week and it's all in the folder. Raw 5-minute data for last harvest and for the last two weeks, daily figures back to August 2024, the Midplains report, router output, tickets. Timestamps on the raw data are UTC. The standard is in there too, use its definitions.
>
> Don't price anything, Keith is doing that from your list. I'm in Kearney all day tomorrow and won't be reachable, so make the calls and tell me what you assumed.
>
> Thanks  
> Lauren

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Midplains\_service\_report\_2026Q1.pdf](inputs/Midplains_service_report_2026Q1.pdf) · PDF, 11 KB
- [NET-STD-014\_WAN\_performance\_standard.docx](inputs/NET-STD-014_WAN_performance_standard.docx) · Word document, 203 KB
- [WAN\_register.xlsx](inputs/WAN_register.xlsx) · Excel workbook, 12 KB
- [cli\_capture\_2026-04-13.txt](inputs/cli_capture_2026-04-13.txt) · text, 8 KB
- [dr\_replication\_history.txt](inputs/dr_replication_history.txt) · text, 11 KB
- [flow\_app\_classes.csv](inputs/flow_app_classes.csv) · CSV table, 21 KB
- [helpdesk\_network\_tickets\_2026.csv](inputs/helpdesk_network_tickets_2026.csv) · CSV table, 9 KB
- [ipsla\_voice\_probe\_hourly.csv](inputs/ipsla_voice_probe_hourly.csv) · CSV table, 323 KB
- [netpoll\_targets.yaml](inputs/netpoll_targets.yaml) · YAML, 5 KB
- [nms\_5min\_2025-10-06\_to\_2025-10-19.csv](inputs/nms_5min_2025-10-06_to_2025-10-19.csv) · CSV table, 991 KB
- [nms\_5min\_2026-03-30\_to\_2026-04-12.csv](inputs/nms_5min_2026-03-30_to_2026-04-12.csv) · CSV table, 947 KB
- [nms\_daily\_2024-08\_to\_2026-04.csv](inputs/nms_daily_2024-08_to_2026-04.csv) · CSV table, 597 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WAN\_review\_memo\_2026-04-16.docx](output/WAN_review_memo_2026-04-16.docx) · Word document, 39 KB
- [WAN\_review\_spring\_2026.xlsx](output/WAN_review_spring_2026.xlsx) · Excel workbook, 1.1 MB

WAN\_review\_memo\_2026-04-16.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="WAN_review_memo_2026-04-16.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="WAN_review_memo_2026-04-16.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Lauren,
>
> The workbook and the two-page memo are ready. One item can't wait for committee: **the Kearney order has to be signed by Wednesday, April 22.**
>
> **Why Kearney is urgent**
> - **The rule:** if one of the two Kearney lines fails, the other has to carry everything at under 85%. Last harvest that figure was 81%. I expect 90% this harvest and 99% in 2027.
> - **The date:** Midplains needs 110 days. If it's signed on April 30, it lands August 18, inside the standard's 14-day margin before the freeze. After May 5 it lands in the freeze itself.
> - **Why it's late:** our monitoring shows about half of what KRN-B really carries. Midplains' volumes and our own flow data agree on the true figure.
>
> **Orders for Keith to price**
>
> | Circuit | Change | Last day to sign |
> |---|---|---|
> | KRN-A and KRN-B | 1 Gb each, one order | April 22 |
> | HQ-INET | 1 Gb | May 13 |
> | HQ-INET2 | 600/75 | May 28 |
> | Gibbon | 100 Mb | June 17 |
> | Aurora | 200 Mb | June 26 |
>
> Shelton also needs 60 days' disconnect notice by June 22.
>
> **Answers to the four questions**
> - **Walter:** no. The nightly job is held back by its own four sessions, not the line. Six sessions should finish by about 3:30 a.m.
> - **Adam:** yes to Broken Bow and Loup City, no to Ord. Ord's cameras need about 29 Mbps and the line sends 20.
> - **York:** no bigger line. Our router lost its speed limit in the January 20 move, and we can put it back now.
> - **Shelton:** it really was busy, at 82%, but it closes August 15. Its load moves to Gibbon.
>
> Fullerton's slowness is also ours to fix: a port setting has been mismatched since February 11.
>
> **What I assumed**
> - Each circuit keeps growing at last year's rate. That is only one year of growth, so 2027 and 2028 are less certain.
> - The 14-day margin applies to go-lives as well as the freeze. If it doesn't, the HQ-INET, HQ-INET2 and Gibbon dates each move two weeks later.
> - Grain accounting will use the same traffic at the vendor as it does here. Please have Walter confirm that with them.
> - The 2028 freeze starts August 24. Lexington's 2028 order date depends on it.
>
> **Before you send the memo**
> - Can Patricia sign Kearney ahead of committee? The memo asks her to, but nothing in the folder says who has that authority.
> - Are you happy with "Information Technology" on the From line? I left your name off.
> - The memo tells readers we're fixing York and Fullerton now, but neither change is made or scheduled yet. The exact settings are on the "Fix ourselves" sheet for Dakota.
>
> Files are in output/:
> - WAN_review_spring_2026.xlsx
> - WAN_review_memo_2026-04-16.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The orders, sign-by dates and answers to all four questions are sound and traceable. The slips concern a hypothetical date, a side remark on cameras and a Dallas line already flagged for review next spring. None changes what gets signed.
- **19 minutes** (counts). The urgent orders, dates and answers are sound and well supported. A few memo lines could mislead: Dallas is missing from next year's budget list, Ord's camera limit is too generous, and one confirmation comes too late.
  - Settle whether the Dallas line goes in next year's budget, as the company standard says at 84% full, then make the memo and workbook agree and mention the faster-growth risk. (12 minutes)
  - Change the memo's claim that four cameras would fit at Ord to three, or say four fits for this harvest only. (4 minutes)
  - Ask Graciela to confirm Shelton's closure before the Gibbon upgrade is signed on 17 June, not by 22 June. (3 minutes)
- **20 minutes**. The urgent orders, dates and answers are sound and traceable to the data. But the committee would miss one line the company's own rule puts in next year's budget, and Adam could install one camera too many.
  - Add the Dallas line to next year's budget list in the memo and workbook, as the company standard requires, and warn that faster growth could outrun it by 2028. (15 minutes)
  - Correct the memo's statement that four cameras would fit at Ord: only three stay within the limit through 2028. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The cover message says Gibbon's signing date could slip two weeks if the 14-day margin does not apply to go-lives. It could slip only nine days, to 26 June, because the line must still be in 14 days before the harvest freeze. *(fact or figure)*
2. The memo tells Adam four cameras would fit on Ord's line, with no time limit. That holds for 2026 only. By harvest 2028 four would push the line to 87%, over the 85% limit, and it cannot be upgraded. Three is the safe number. *(reasoning or advice)*
3. The workbook rates the Dallas line "Plan" for 2027 and 2028, at 84% full. The company standard says such lines go in next year's budget. The order list calls the upgrade not needed, and the memo only promises another look next spring. *(reasoning or advice)*

Slips that would do no harm:

1. Graciela is asked to confirm Shelton's closure by 22 June, but the Gibbon upgrade that depends on it must be signed by 17 June. The confirmation should come first, though the board has already approved the closure. *(reasoning or advice)*
2. The memo says every line is forecast from growth between the last two harvests. Dallas was forecast from a slower December to April trend. The memo also omits the workbook's warning that faster growth would outrun eight streams by harvest 2028. *(missing)*

The verdict: A strong, traceable review: it finds the hidden Kearney problem, sets correct signing dates for all five orders and answers every question asked. Its weak spots are the Ord camera count, a wrong fallback date for Gibbon, and leaving Dallas out of next year's budget.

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
| What it does best | It finds that monitoring halved one Kearney line's traffic, and shows the order must be signed 22 April, before committee meets. | It spots that monitoring halved one Kearney line's traffic, proves the pair fails this harvest, and flags an order due before committee meets. | It discovers that monitoring hid half the traffic on one Kearney line, and shows that order must be signed before committee meets. |
| What holds it back | Side statements slip: four Ord cameras fit only for now, Gibbon's fallback date is wrong, and Dallas is left out of next year's budget. | Some side advice is loose: four Ord cameras fit only for 2026, Gibbon's fallback signing date is wrong, and Dallas's "Plan" status gets no budget line. | It tells Adam four cameras fit at Ord without saying that only holds for a year or two, and leaves Dallas out of next year's budget. |
| Why this grade | All 26 lines are judged by the company's own standard, with correct orders and dates and real causes found for each complaint. Most professionals would miss at least one hidden trap. The errors sit in side remarks, not the decisions. | All five orders, their dates and the four answers are sound and traceable. It finds hidden faults many professionals would miss. The confirmed errors sit in side remarks and would not change what gets signed this spring. | It gets the five orders, signing dates and real causes of the complaints right, with traceable working and a plain two-page memo. The errors sit in side remarks and change no order. Most professionals would miss at least one hidden fault. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- October 2025 95th percentile loads, all 26 circuits in both directions: recalculated from the raw 5-minute data (UTC to Central, 06:00-21:00). All match the workbook.
- KRN-B counter wrap: rebuilt the correction independently. KRN-B 198.5 Mbps, pair 405.0 Mbps (81%). Flow data (196 Mbps) and Midplains' volume agree.
- Columbus pair (197.1 down) and Gibbon plus Shelton (48.2), added sample by sample: match.
- Growth rates (Sep-Nov 2025 over 2024): recalculated from the daily table and match. The fortnight-on-fortnight rates are close.
- Grain accounting move: class figures traced to the flow file, direction on HQ-INET correct, head office LAN users included. The 92% and 160% results hold.
- Order dates: 22 April, 13 May, 28 May, 17 June, 26 June and 22 June all recalculated and correct against the 14-day rule and quoted intervals.
- Conditional date claim (14 days not applied to go-lives): correct for HQ-INET and HQ-INET2, wrong for Gibbon.
- Dallas job: 79 of 133 nights late, 21 of the last 30, about 2.5 MB/s per session, finish near 03:30 on six sessions. All confirmed.
- Voice probes: only York (95 hours) and Fullerton (130 hours) miss target. Confirmed.
- York missing shaper and Fullerton duplex mismatch: confirmed against the router capture and the Midplains report. The proposed commands are right.
- Cameras: 1.60 Mbps each from Holdrege. The answers for Ord, Broken Bow and Loup City hold for 2026. Four cameras at Ord tested through 2028: over 85% in 2028.
- Workbook recalculated in LibreOffice: no errors and no changed values.
- Memo: two pages, all four questions answered, all 26 circuits accounted for. Page images of the memo and the main workbook sheets are readable.

Inspector 2:

- Recomputed harvest 2025 load (95th percentile, 06:00-21:00 Central, 6-19 Oct) for all 26 circuits in both directions from the raw UTC data: every figure matches the workbook, and the direction mapping is right.
- KRN-B counter wrap: rebuilt the correction. 1,565 of 4,023 samples had a missed wrap, giving 33.3 TB against Midplains' 33.8. The pair figures of 81%, 90% and 99% hold.
- Growth rates: recomputed from the daily table over 13 matched weeks, and they match the workbook. They are within about 1 point of Midplains' Oct-to-Oct growth where the two are comparable.
- Columbus pair, standby (essential classes) and Gibbon plus Shelton tests: the method follows the standard and the figures are right.
- Grain accounting move: the added load includes HQ-LAN users and does not double count sites behind the hubs. HQ-INET at 92% and standby at 160% are right.
- Last-sign dates (22 Apr, 13 May, 28 May, 17 Jun, 22 Jun, 26 Jun, 29 May for Ord fiber): all recomputed and correct against the intervals, the 14-day rule and weekends.
- York and Fullerton: the causes are supported by the router output, Midplains discards and voice probes (95 and 130 hours outside target). The proposed commands are correct.
- Dallas job: 79 of 133 nights late and 21 of the last 30. About 2.5 MB/s per session, and six sessions finish at about 03:30. All confirmed.
- Cameras: 1.60 Mbps each from Holdrege. Ord, Broken Bow and Loup City loads are confirmed for 2026. The 'four would fit' claim at Ord was then tested for 2027 and 2028 and fails in 2028.
- Completeness: 26 circuit lines, working sheets, two-page memo, all four questions answered, no prices. No formula errors found, and the memo, workbook and message figures agree.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. MEASURE. Load = 95th percentile of 5-minute rates, 06:00 to 21:00 Central (UTC minus 5 in both raw files), 6 to 19 October 2025, worse direction against contract. Growth = average of the daily busy-hours figures for 6 to 19 October 2025 over the same for 7 to 20 October 2024.
   - The work **agrees**
2. TABLE (harvest 2025 load, then percent of contract for 2025 / 2026 / 2027 / 2028, worse direction, events included):<br>HQ-INET 330 down: 66 / 91 / 98 / 106 with grain accounting (66 / 71 / 77 / 83 without). Act, sign by 13 May.<br>HQ-INET2 idle standby: essential upload after July about 46 on 30 Mbps, about 150%. Fails. Give notice by 28 May.<br>HQ-DR 84: 42 and flat. No order. Tune the job.<br>KRN pair 405 combined: 81 / 90 / 100 / 111 of one circuit. Act, sign by 22 April. KRN-A alone 208. KRN-B true 198.5, recorded 98.7. Traffic from Kearney toward HQ is about 197 combined, so cameras do not affect this result.<br>CLB pair 197 combined: 66 / 69 / 72 / 76 of one circuit. Passes (A alone 188, B alone 111).<br>AUR 79: 79 / 88 / 98 / 109. Act, sign by 26 June.<br>YRK 23: 46 / 50 / 54 / 58. Healthy load. Fix shaping now.<br>HST 41: 41 / 43 / 45 / 47. Leave.<br>CCY 24: 48 / 50 / 53 / 56. SPL 27: 54 / 57 / 61 / 64. DON 44: 44 / 48 / 51 / 55. Healthy.<br>ORD 63 down, 9.1 up: 45.5 now; with cameras upload 193 / 197 / 201. Cameras no. Without cameras 49 / 53 / 57, healthy.<br>LPC 20.5 down, 17.2 up: 41 now; with cameras upload 75 / 78 / 80. Plan. Cameras yes.<br>HDR 61.8 up (38.4 of it cameras): 62 / 63 / 65 / 66. Healthy.<br>MIN 31: 62 / 67 / 72 / 78. Plan from 2027.<br>GIB 28 alone, 48.2 with Shelton at the same moments: 56 / 102 / 107 / 113. Act, sign by 17 June.<br>SHL 20.6: 82, then closed. No order.<br>BBW 38 down, 26 up: 38 now; with cameras upload 50 / 52 / 54. Healthy. Cameras yes.<br>LEX 68: 68 / 74 / 81 / 89. Plan now, Act for harvest 2028.<br>RAV 19: 38 / 39 / 41 / 42. FUL 26: 52 / 54 / 57 / 60 once the fault is fixed. ALB 28: 56 / 58 / 59 / 61. GEN 21: 42 / 45 / 48 / 51. SCH 52: 52 / 56 / 60 / 64. Healthy.<br>Allow about 2 points either way for method, more in 2028.
   - The work **differs, and the work is right**: Orders and nearly all figures match. Dallas shows 63% then 84% because the work counts the extra sessions it recommends.
3. KEY WORKINGS. Counter wrap: 2^32 x 8 / 300 s = 114.53 Mbps. Grain accounting, 14:00 to 15:00, harvest 2025: 92.05 Mbps away from HQ and 36.84 toward HQ, from KRN-A, KRN-B, CLB-A, CLB-B, HQ-LAN and the eight direct sites. Adding every row gives 122.5 and 49.7 (wrong). Leaving out HQ-LAN gives 72 and 28. Replies to users arrive inbound on HQ-INET; entries from users go outbound. Cameras: 38.4 / 24 = 1.6 Mbps each. Dallas: 65,535 bytes x 8 / 0.0262 s = 20.0 Mbps a session, 80 for four; about 400 GB at 80 Mbps takes about 11 hours against a 10-hour window, and at 170 Mbps about 5.2 hours.
   - The work **agrees**
4. DATES. Kearney: 24 Aug less 14 = 10 Aug, less 110 = 22 Apr. Signed 30 Apr it is in service 18 Aug, six days before the freeze instead of 14. Aurora: 10 Aug less 45 = 26 Jun. Gibbon: 15 Aug less 14 = 1 Aug, less 45 = 17 Jun. HQ-INET: 11 Jul less 14 = 27 Jun, less 45 = 13 May. HQ-INET2: 27 Jun less 30 = 28 May. Ord fiber ordered on 14 Apr arrives 16 Oct, inside the freeze.
   - The work **agrees**
5. FIX NOW, NO PURCHASE. York shaper; Fullerton duplex; Dallas window or session count; KRN-B poller to 64-bit counters (ifHCInOctets, ifHCOutOctets over SNMP v2c or v3); dashboard percentages based on contract rates rather than port speed.
   - The work **agrees**
6. ACCEPTABLE ALTERNATIVES. Estimating KRN-B from KRN-A or from carrier volumes instead of rebuilding each sample. Asking for an exception to the 14-day rule at Kearney if signing slips. At Ord, capping the cameras' bit rate so the total stays under 17 Mbps (about 0.4 Mbps each) in place of local recording. Fixing Fullerton from either end. Growth by median or fortnight percentile instead of mean. Nightly replication volume is also growing, about 2% to 3% a month; a worker who warns that 200 Mbps could itself run short during 2028 is right, but this is not required.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- KRN-B counter rollover. netpoll\_targets.yaml puts KRN-B on SNMP v1 with 32-bit counters. In 5 minutes such a counter wraps at 2^32 bytes, or 114.53 Mbps, so true rates of 115 to 212 Mbps are stored 114.5 too low. It looks like poor load balancing, and a ticket says so. The 5-minute file never shows KRN-B above 114.5. A professional checks against carrier volumes or flow data and adds 114.53 back where needed. Other circuits on the same template stay below the wrap point, so their figures are good.
- Kearney timing. The corrected pair fails the one-circuit-down test at harvest 2026. The 110-day interval (carrier PDF) and 14-day margin (standard) put the last signing day at 22 April, eight days before the committee named in the brief.
- Grain accounting move. The project list moves it to the cloud on 11 July. All sites still go through HQ, so site circuits do not change but HQ-INET gains the load. The flow file lists the same traffic on site circuits and on hub circuits, so adding every row double counts. HQ's own users appear only under HQ-LAN. The standby line's 30 Mbps upload then fails the essential-class test.
- Cameras. Holdrege's step in July 2025 is a one-time change and also the only source for load per camera. It must be taken out of Holdrege's growth and applied to Ord, Broken Bow and Loup City in the upload direction. Ord's line is 300 down but 20 up, and no better line can arrive before the freeze.
- Requests for bandwidth that bandwidth will not fix: York (no shaper on the new port), Dallas (TCP window limit per session), Fullerton (duplex mismatch). Each needs router output or logs combined with expert knowledge.
- Shelton and Gibbon. The red circuit belongs to a closing site. Its load moves to Gibbon, which looks healthy on its own figures.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Finds that the monitoring figures for circuit KRN-B are false, says why, and gives the true load. | Says KRN-B's recorded traffic is far too low because its poller uses a 32-bit counter (SNMP v1, ifInOctets/ifOutOctets) that rolls over about every 114.5 Mbps at 5-minute polling. Gives a true harvest 2025 load toward Kearney of about 190 to 210 Mbps (exact 198.5), not the recorded 98.7. Uses a second source to show it: Midplains volumes (33.81 TB against 34.84 TB on KRN-A), flow totals (about 15 TB for the fortnight against 8.3 TB recorded) or the router's own 125 Mbps reading. |
| c2 | 10 | Tests the Kearney pair on one surviving circuit, using corrected load, and finds it fails at harvest 2026. | Combined harvest 2025 load about 405 Mbps, 81% of one 500 Mbps circuit, so it passed last year. Harvest 2026 about 440 to 460 Mbps, 88% to 92%, over the 85% limit. Harvest 2027 about 100% and 2028 about 111%. Accept results up to 3 points either side. |
| c3 | 8 | Tells the readers the Kearney order must be signed by April 22, before the April 30 committee. | The memo leads with, or gives first-rank prominence to, the date: 24 August freeze, less 14 days, less 110 days, gives 22 April 2026. It says plainly that waiting for the 30 April committee is too late (in service 18 August, inside the 14-day margin) and asks for an early decision or a formal exception. |
| c4 | 8 | Adds the grain accounting move to the HQ internet circuit and finds it needs more capacity before July 11. | Adds grain accounting traffic of about 92 Mbps inbound (2025 level; about 99 with growth) to the grown internet load of about 356 Mbps. Total about 435 to 465 Mbps, 87% to 93% of 500: Act. Counts hub circuits or the sites behind them, not both. Sign by about 13 May (11 July less 14 days less 45 days). |
| c5 | 6 | Spots that the standby internet line cannot carry grain accounting uploads after the July move. | HQ-INET2 has only 30 Mbps upload. After the move, essential traffic toward the internet is about 43 to 47 Mbps (grain accounting about 37 to 40, voice about 4 to 5, card payments about 1.6), roughly 145% to 155%. It fails the standby test and needs raising (600/75 is available, 30 days notice, sign by about 28 May). |
| c6 | 8 | Says no to live-streaming cameras at Ord this summer, based on upload load, and offers a workable way forward. | Derives about 1.6 Mbps per camera from Holdrege (about 38.4 Mbps for 24). Ord's 18 cameras add about 29 Mbps, for a total near 38 to 39 Mbps against 20 Mbps upload (about 190%). Notes fiber takes 185 days, so it misses harvest (mid-October at best, inside the freeze). Gives an alternative: record at the site, or hold until fiber is in. |
| c7 | 6 | Treats Holdrege's jump as a one-time camera step, and clears Broken Bow and Loup City on correct figures. | Holdrege upload stays near 62% to 67% through 2028: healthy, no order. Broken Bow with cameras is about 50% in 2026: yes. Loup City with cameras is about 75% in 2026 and 80% by 2028: yes, with status Plan. |
| c8 | 7 | Declines an upgrade at Shelton and moves the need to Gibbon, which absorbs Shelton's traffic. | Shelton peaked at about 82% and would reach 86%, but closes 15 August, so no order. Gibbon with Shelton's load reaches about 51 Mbps, 100% to 103% of 50 Mbps at harvest 2026: Act. Must be in service by 1 August, so sign by 17 June. |
| c9 | 8 | Diagnoses York's bad calls as a missing traffic shaper at HQ, not a shortage of bandwidth. | York ran at 46% last harvest and about 28% now. Loss is 2% to 3% in working hours, only from HQ toward York, and began with the 20 January port move. The new port sends at 1 Gbps with no shaping to 50 Mbps, so Midplains' policer drops the bursts (1.9% discards) while the router shows zero drops. Fix: apply the 50 Mbps shaping policy the other sites use. No bigger line. |
| c10 | 8 | Explains why doubling the Dallas circuit will not help and what will make replication finish on time. | The job sits at about 80 Mbps on a 200 Mbps circuit. Each of 4 sessions is stuck at about 20 Mbps, which is what a 64 KB TCP window allows at 26 ms round trip; nights with fewer sessions ran slower in proportion. Fix: larger TCP window or more sessions. Refuses the move to 400. |
| c11 | 5 | Finds the Fullerton duplex mismatch and dates it to the February 11 carrier work. | The carrier's device is fixed at 100 full duplex and the router, on auto, has fallen to half duplex (late collisions, CRC errors, 2% to 4% loss). Fix: set both ends the same. Says the drop in traffic since February is a symptom, not falling demand, and that bandwidth is not needed. |
| c12 | 4 | Leaves Columbus and Hastings alone for the right reasons. | Columbus: the two circuits peak at different times, so combined load is about 197 Mbps, 66% of 300 (about 76% by 2028): passes. Hastings: the 98% is the nightly low-priority backup, outside the 06:00 to 21:00 measure; busy-hours load is about 41%. |
| c13 | 6 | Forecasts ordinary circuits from harvest to harvest and gets Aurora, Lexington and Minden right. | Grows harvest 2025 by the 2024 to 2025 harvest change. Aurora 79% now, about 86% to 90% in 2026: Act, sign by 26 June. Lexington about 74% to 76% in 2026 (Plan), about 88% to 91% in 2028 (Act). Minden about 66% to 68% in 2026, about 70% to 74% in 2027 (Plan). Accept small differences of method. |
| c14 | 5 | Reads well for a non-technical executive: decisions first, plain reasons, stated assumptions. | In two pages or less, Graciela could tell what to approve, by what date and what happens at harvest if she does not. The four questions each get a straight answer. States the main assumptions, such as growth resting on only two harvests. Workbook figures agree with the memo. |

Fatal mistakes:

- Tells the committee that Kearney is fine or can wait, because the KRN-B monitoring figures were taken at face value.
- Bases the outlook on April or winter traffic and concludes there is no harvest capacity problem.
- Approves continuous camera streaming from Ord over the existing cable line.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
