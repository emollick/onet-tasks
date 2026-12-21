# Design an outage-proof terminal gate architecture

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Systems Engineers/Architects](../README.md) › demanding assignment for O\*NET task 14682

> **O\*NET task:** Develop system engineering, software engineering, system integration, or distributed system architectures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design how a container terminal operator's truck gates keep running when central systems or lines fail, then catch up, with sizing, cost and build order. |
|:---|:---|
| Employer (invented) | Cedar Bayou Marine Terminals, LP, Houston, TX |
| To hand over | Word architecture document and Excel sizing and cost workbook |
| Time a person needs from scratch | **70 hours** (three estimates: 64, 70, 70) |
| Left for a person after the AI | **3 hours 50 minutes**, so 94.5% of a person's time is saved (three judges: 3 hours 10 minutes, 3 hours 50 minutes, 4 hours) |
| Mistakes that matter | **7**, and 2 harmless slips |
| The AI worked for | 26 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#gate-continuity** · Monday, January 12, 2026
>
> **Emeka Black** 9:06 AM  
> Morning. I need you to design the gate continuity architecture. Our gates at Cedar Bayou, Red Bluff and the Wallisville Road depot have to keep running for up to 8 hours when TOS, Westway or a site's line is down, then catch up properly. Yolanda's signed requirements are in the folder.
>
> **Emeka Black** 9:09 AM  
> Two files please:
> 1. A Word document with the architecture. Cover what runs where, which system is in charge of which data, how messages move, what each gate does with each kind of move in each kind of failure, how we go in and out of outage running, and how TOS is brought up to date afterward. Include your diagrams, the message definitions, and the order of work up to June 1.
> 2. An Excel workbook with the sizing and the cost, with live formulas so I can change the assumptions.
>
> **Dylan Tucker** 9:14 AM  
> My four developers will build from the Word document, starting February 2. Please be exact about messages, keys, retries and who wins when two records disagree. I don't want us making that up in March.
>
> **Yolanda Porter** 9:21 AM  
> I'm presenting this at steering on the 27th. Put the first two pages in words I can use with the other VPs: what we get, what it costs, what we need them to decide.
>
> **Emeka Black** 9:24 AM  
> Jordan pulled one week of gate moves and the customs feed for the same week, plus hourly counts for the half year, so you can work from real traffic. Mark's prices, the systems list, the September incident report and the supplier documents are in there too. Money and dates are in the email thread.
>
> **Emeka Black** 9:26 AM  
> Choose one design and tell us why. I don't need a menu. If you have to assume something, write it down and carry on. I need both files by end of day Thursday the 22nd.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [GTX\_customs\_feed\_subscriber\_notes\_v3.2.pdf](inputs/GTX_customs_feed_subscriber_notes_v3.2.pdf) · PDF, 4 KB
- [Gate\_continuity\_requirements\_v1.3.docx](inputs/Gate_continuity_requirements_v1.3.docx) · Word document, 136 KB
- [Harborline\_TOS\_7.4\_Integration\_Guide\_excerpt.pdf](inputs/Harborline_TOS_7.4_Integration_Guide_excerpt.pdf) · PDF, 8 KB
- [INC-2025-0918\_post-incident\_report.pdf](inputs/INC-2025-0918_post-incident_report.pdf) · PDF, 7 KB
- [RE\_Gate\_continuity\_money\_and\_dates.eml](inputs/RE_Gate_continuity_money_and_dates.eml) · email, 3 KB
- [TC-014\_holds\_and\_delivery\_issue5.pdf](inputs/TC-014_holds_and_delivery_issue5.pdf) · PDF, 4 KB
- [TSA-2023-118\_Norvik\_extract.pdf](inputs/TSA-2023-118_Norvik_extract.pdf) · PDF, 3 KB
- [customs\_feed\_2025-10-20\_to\_10-25.csv](inputs/customs_feed_2025-10-20_to_10-25.csv) · CSV table, 184 KB
- [gate\_moves\_2025-10-20\_to\_10-25.csv](inputs/gate_moves_2025-10-20_to_10-25.csv) · CSV table, 2.4 MB
- [gate\_volumes\_2025H2.xlsx](inputs/gate_volumes_2025H2.xlsx) · Excel workbook, 165 KB
- [prices\_and\_lead\_times\_2026-01-09.xlsx](inputs/prices_and_lead_times_2026-01-09.xlsx) · Excel workbook, 7 KB
- [systems\_and\_interfaces\_2026-01.xlsx](inputs/systems_and_interfaces_2026-01.xlsx) · Excel workbook, 13 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Gate\_continuity\_architecture.docx](output/Gate_continuity_architecture.docx) · Word document, 878 KB
- [Gate\_continuity\_sizing\_and\_cost.xlsx](output/Gate_continuity_sizing_and_cost.xlsx) · Excel workbook, 266 KB
- [RESTRICTED\_for\_Anita\_Marshall\_TC-014\_section\_6.docx](output/RESTRICTED_for_Anita_Marshall_TC-014_section_6.docx) · Word document, 38 KB

Gate\_continuity\_architecture.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Gate_continuity_architecture.docx, page 1" width="300"></a>

RESTRICTED\_for\_Anita\_Marshall\_TC-014\_section\_6.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="RESTRICTED_for_Anita_Marshall_TC-014_section_6.docx, page 1" width="420"></a>

Covering note. The graders had it too.

> Emeka, the Word document and the workbook are done. There is also a third file that needs to reach Anita Marshall today.
>
> **Anita first.** When I compared the sample week's gate moves with the customs feed, 16 import deliveries appear to have left with a hold open. TC-014 says she must be told the same working day, and she decides what is reported. Please send her the restricted file yourself and keep it out of the steering pack. The design document describes the faults in the script and the out-gate, but not these deliveries.
>
> **The design.** Each site gets its own gate system on two servers. It runs alone when TOS, Westway or its lines fail, then posts finished moves to TOS with their true times. On the busiest 8 hours with the new service added (3,980 moves), catching up takes about 48 minutes against the 60 allowed.
>
> | | One-off | A month |
> |---|---|---|
> | Orders | \$273,700 | \$3,590 |
> | Contingency, 15% | \$41,055 | none |
> | **Total** | **\$314,755** | **\$3,590** |
> | Budget | \$340,000 | \$5,500 |
>
> **What you should know before the 27th**
> - **Red Bluff has one way out, not three.** All three lines were in the cable cut in September, so October's failover test proved nothing about it. I added satellite. Please tell Mark before he sees it in the document.
> - **Harborline's permission to post past moves must be ordered by 13 February.** They freeze our system on 9 March.
> - **The 48 minutes rests on my guess** that TOS works a batch of 50 in 2 minutes. Above about 3 minutes we miss the hour. It gets tested before the freeze.
> - **Red Bluff finishes last.** Its full practice is 20 May, with one spare day on 27 May.
>
> **Yolanda:** pages 1 and 2 are yours, with five decisions for the committee. Separately, the new service will bring Red Bluff's seven lanes close to their limit in April, outage or not.
>
> **Dylan:** messages, keys, retries and who wins are in sections 3 to 9. The 57 developer-weeks are my estimate, so please check them.
>
> **Needed by 6 February**
> 1. Jordan: can GOS be pointed at our new service instead of TOS, and does it wait for an answer before lifting the out-gate barrier? I assumed yes to both. If not, the GOS vendor has to change it, and the 10 March customs check is at risk.
> 2. Anita: does an unbroken customs feed with a one-minute heartbeat count as "confirmed current" under TC-014? I assumed yes. If not, the procedure needs a new issue.
>
> The other assumptions are in section 13, each with a name against it.
>
> Files are in output/:
> - Gate_continuity_architecture.docx
> - Gate_continuity_sizing_and_cost.xlsx
> - RESTRICTED_for_Anita_Marshall_TC-014_section_6.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 3 hours 50 minutes | 7 | 2 |
| Without it | 2 hours 40 minutes | 10 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 23 minutes**. The design, costs and schedule are sound and can go to the committee after one promise is corrected. Developers were promised exact instructions, though, and several message rules are missing, contradictory or would misfire if built as written.
  - Correct the customs heartbeat logic so heartbeats are handled before sequence numbers are recorded; otherwise the feed may never count as current and imports stop. (15 minutes)
  - On the executive pages, admit empties can exceed a booking if a carrier cuts it while a site is cut off, and add this to the risks. (10 minutes)
  - Fix the lost-message check by numbering completed visits separately or checking where all messages arrive, and update the message and table definitions. (25 minutes)
  - Define the messages one site uses to ask another for a spare empty container allowance, including refusal and what happens when time runs out. (25 minutes)
  - Change the rule for returning to normal running so it depends on clearing the outage backlog, not on trucks still leaving during catch-up. (15 minutes)
  - State where the Westway customs program gets the current holds it needs to reset the terminal system's hold flag, and add the missing record or message. (15 minutes)
  - Redraw the customs flowchart to match the written rule on when a later clear look-up can release a container with a recorded hold. (15 minutes)
  - Write out the contents of the truck-admitted and truck-refused messages, including the reason for refusal. (20 minutes)
  - Correct the customs look-up figure to 163 an hour, about 1,302 over eight hours, so nobody thinks 30 an hour is enough. (3 minutes)
- **2 hours 40 minutes** (counts). The design, costs and plan are sound and fit the budget and dates. But developers will build exactly what is written, and several message rules are wrong or missing. One promise to the executives is also too strong.
  - Correct the customs heartbeat code so it matches the heartbeat message; otherwise the feed may never count as current and imports would stop at the gate. (20 minutes)
  - Change the executive promise that no empties go out over a booking, and add the carrier-cut exception and its \$1,400 cost to the risks. (10 minutes)
  - Fix the lost-message check, which would raise constant false alarms, by numbering completed visits separately or checking where all messages arrive. (20 minutes)
  - Rewrite the rule for returning to normal running so it depends only on the outage backlog, not on trucks still leaving during catch-up. (15 minutes)
  - Define how Westway's customs program learns the hold status kept at the terminals, so it can correct the flag in the main terminal system. (30 minutes)
  - Define the messages one site uses to ask another for an empty container, including the refusal and what happens when time runs out. (30 minutes)
  - Redraw the customs flowchart so it gives the same rule as the code when a hold is recorded but the feed is out of date. (15 minutes)
  - Write out the contents of the truck-admitted and truck-refused messages, including the reason for refusal. (20 minutes)
- **2 hours 53 minutes**. The design, costs and plan are sound and can go forward. But four developers will build exactly what is written, and a few message rules are missing or would misfire. One promise to the executives is also too strong.
  - Correct the customs feed logic so the once-a-minute "still alive" signal is handled separately, without a sequence number it does not carry. (15 minutes)
  - On the executive pages, admit that empties can still go out over a booking if a carrier cuts it while a site is cut off, at \$1,400 each. (10 minutes)
  - Redesign the lost-message check so it does not raise false alarms: number completed visits separately, or check where every message arrives. (25 minutes)
  - Say how the Westway customs program knows which holds are open, so it can correctly set or clear the flag in the main terminal system. (30 minutes)
  - Define the messages one site uses to ask another for a spare empty container, including the refusal and what happens on a late answer. (30 minutes)
  - Change the rule for returning to normal running so it depends on the outage backlog only, not on trucks that leave during catch-up. (20 minutes)
  - Redraw the customs flowchart to match the written rule on when a later clear look-up may release a container. (15 minutes)
  - Write out the contents of the truck-admitted and truck-refused messages, including the reason for refusal. (25 minutes)
  - Correct the look-up figure to 163 an hour, about 1,302 over the busiest eight hours. (3 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The customs heartbeat code files each heartbeat under a sequence number that the defined heartbeat message does not contain. Built as written, the customs feed may never count as current, and imports would be stopped for look-ups by hand. Heartbeats need handling first. *(does not work)*
2. The lost-message check uses one running number across everything a site sends, but the program checking it receives only completed visits. It would see false gaps almost constantly. Completed visits need their own number, or the check must sit where all messages arrive. *(does not work)*
3. A site returns to normal running only when its waiting list is empty, but trucks leaving during catch-up keep joining that list and can wait five minutes. A busy gate could stay in catch-up mode for hours. The test should cover only the outage backlog. *(does not work)*
4. A site that runs out of empties for a booking is told to ask another site for one within three seconds, but no request or refusal message is defined. The developers asked for exact messages and would have to invent this one. *(missing)*
5. The Westway customs program must reset the terminal system's hold flag from the hold register, but that register exists only at the two terminals. No message carries its contents or a reset request back to Westway. *(missing)*
6. The executive pages promise no empties released over a booking, without exception. The technical pages admit it can happen if a carrier cuts a booking while a site is cut off, at \$1,400 a container. The executives' risk list should say so. *(reasoning or advice)*
7. The customs flowchart keeps the barrier shut for any recorded hold. The code and text let a later clear look-up release the container when the feed is out of date. Developers are given two different rules for a compliance check. *(reasoning or advice)*
8. The document says the busiest 8 hours need 163 customs look-ups. The figure is 163 an hour, about 1,302 in total. As written, 30 look-ups an hour seems enough, when it covers only about 18% of imports. *(fact or figure)*
9. The catch-up chart shows queued booking changes cleared by minute 58 while running only at their normal rate. The size of the queue after an 8-hour outage is never estimated, so nothing supports that finish time. *(reasoning or advice)*
10. The messages for a truck being admitted and a truck being refused are listed, but their contents are never defined. There is not even a field for the refusal reason, although the brief asked for the message definitions. *(missing)*

Slips that would do no harm:

1. The text says containers moved more than once 211 times on Monday 20 October. That count covers only 07:00 to 15:00; the whole-day figure is 294. *(fact or figure)*
2. The workbook gives the second customs feed 15 days to spare, based on Red Bluff's 17 March start. Cedar Bayou starts the same check on 10 March, so the real margin is 8 days. The plan still holds. *(fact or figure)*

The verdict: The design is well chosen, and its sizing, cost, dates and customs findings hold up against the files. But several message rules would fail or are missing if built as written, and the executive pages overpromise on empties.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It finds what the folder hides, such as Red Bluff's three lines sharing one cable, and builds one affordable, dated design around it. | It finds the traps in the source papers, such as Red Bluff's three lines sharing one cable, and builds one affordable, dated design around them. | It picks one workable design from real traffic and finds that Red Bluff's three supposedly separate lines share one cable. |
| What holds it back | Several message and catch-up rules fail if built as written, including the customs heartbeat, the lost-message check and the return to normal running. | Several message details developers would build from are missing or inconsistent, including heartbeat handling, the gap check, truck refusals and allotment requests. | Several developer rules break if built literally, including customs heartbeat handling, the lost-message check and the return to normal running. |
| Why this grade | It settles the hard questions on customs, empties, catch-up, budget and dates, and executives can use its opening pages. The message faults are real but fixable in design review, and most professionals would miss more. | The design is sound, within budget and fits every freeze date, with a usable executive summary and live workbook. Its message-level faults are real but fixable in design review, and most professionals would leave more and larger gaps. | It covers everything asked, fits the budget and blackout dates, and catches hidden traps most would miss. The message-logic errors are real, but a developer review would fix them without changing the design. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **3 hours 10 minutes**. The design, costs and most build detail are sound and fit the budget. But steering would be given an unsafe deadline and speed limit, and developers would build two checks that fail as written.
  - Correct the slowest acceptable Harborline batch time from about 3 minutes to about 2.2, in the steering pages, design text, speed test, workbook formula and covering message. (40 minutes)
  - Rework the developer schedule: work due by 24 April needs 49 developer-weeks but only 48 exist, so the claimed 11-week reserve comes too late to help. (45 minutes)
  - Redesign the lost-message check so the program looking for gaps has its own number series, because ordinary traffic would now look like missing messages. (30 minutes)
  - Fix the customs check code so heartbeats without a sequence number are handled, and it confirms a manual look-up exists before reading its result. (20 minutes)
  - Give customs waiting time a route to the billing system, or a named manual step, so drivers are not charged against the customs procedure. (25 minutes)
  - Stop telling steering that 13 February is a safe last order date; give an earlier one that leaves time to test and react before Harborline's freeze. (20 minutes)
  - Add Harborline's read permission to the orders and dates, so it is granted with the posting permission before the 9 March freeze. (10 minutes)
- **3 hours 50 minutes** (counts). The design, costs and main choices are sound and fit the budget. But developers will build from it exactly, and a few message rules, one speed limit and some dates given to steering are wrong.
  - Give the lost-message check its own number series for each receiving program, because the present one will see normal traffic as missing messages. (35 minutes)
  - Correct the slowest acceptable batch speed from about 3 minutes to about 2.2, in the steering pages, design, test and workbook. (50 minutes)
  - Fix the customs check code so heartbeats without a sequence number are handled, and a missing look-up is tested before its result is read. (25 minutes)
  - Rewrite the 13 February order date and the 'time to react' claim for steering, and say what happens if Harborline's batch speed fails. (25 minutes)
  - Rework the build plan with Dylan so packages finish before side-by-side running starts, and correct the claim of 11 weeks in reserve. (60 minutes)
  - Add asking Harborline for read permission, alongside the permission to post past moves, to the order of work before the 9 March freeze. (10 minutes)
  - Say how customs waiting time reaches billing, or add a manual step, so drivers are not charged for it against the customs procedure. (25 minutes)
- **4 hours**. The design, costs and choice are sound and well supported. But developers will build exactly what is written, and a few instructions would fail. Steering would also be told dates, speeds and reserves that are too comfortable.
  - Give finished visits their own number series, and change the missing-message check, message definitions and tables to use it, so normal traffic does not look like lost messages. (40 minutes)
  - Correct the customs check instructions so heartbeats need no sequence number and a missing look-up is handled first, then make the flowchart match. (35 minutes)
  - Lower the batch speed limit from about 3 minutes to about 2 in the workbook, steering pages, design text and test, counting trucks leaving during that hour. (40 minutes)
  - Rewrite the steering pages and timetable: order Harborline's permission on 2 February, and admit a slow test result may not be fixable before the freeze. (25 minutes)
  - Rework the developer plan, which needs 49 weeks of work by 24 April with only 48 available, and correct the claimed 11-week reserve with Dylan. (60 minutes)
  - Add a way for customs waiting time to reach billing, or a daily manual fee correction with a named owner, so drivers are not wrongly charged. (30 minutes)
  - Add Harborline's read permission for the new connector to the orders and timetable, to be in place before the 9 March freeze. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The work says catch-up meets the hour if Harborline handles a batch in about 3 minutes. It forgets that batches for trucks leaving in that hour share the same four slots. On its own figures the limit is about 2.2 minutes, so its test could pass a failing speed. *(fact or figure)*
2. The lost-message check cannot work. Numbers run across every message a site sends, but the program checking for gaps receives only some types. Normal traffic will look like missing messages and trigger constant waits and requests. It needs its own number series. *(does not work)*
3. The customs code expects a sequence number on every heartbeat, but the heartbeat message defined has none. Built as written, the feed may never count as current, which would stop imports. It also reads a look-up result before checking that one exists. *(does not work)*
4. Steering is told 13 February is a safe last order date and batch speed will be tested with time to react. An order that day arrives on the last test day, and Harborline's four-week faster tier could not arrive before its freeze. *(reasoning or advice)*
5. The plan claims 11 developer-weeks in reserve. The build packages due by 24 April need 49, but four developers have only 48 by then, and side-by-side running starts on 16 April. All the slack falls after the build is due. *(reasoning or advice)*
6. The design says customs waiting time is saved so the billing system will not charge for it. Nothing carries that time to billing, which reads only the gate-out time. Drivers could be charged against the customs procedure. It needs a route or a manual step. *(missing)*
7. The new connector needs read permission from Harborline as well as permission to post past moves. The order of work arranges only the second. If read access is missed before the 9 March freeze, site copies cannot be tested until after 17 April. *(missing)*

Slips that would do no harm:

1. The customs flowchart keeps the barrier shut for any recorded hold. The code and text let the container go if the feed is out of date and a newer manual look-up is clear. The chart errs on the safe side but should match. *(layout or craft)*
2. The sample booking messages give Red Bluff 12 containers on a real booking that the files show is for only 5. That breaks the design's own rule against releasing over a booking. The example needs a made-up or larger booking. *(fact or figure)*

The verdict: A strong, well-reasoned design with sound costs, and it found 16 suspect customs releases. Before building or presenting, fix the overstated batch-speed limit, two message rules that fail as written, and a schedule with less slack than it claims.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds what the papers hide, such as Red Bluff's three lines sharing one cable, and builds one costed, dated design around it. | It finds Red Bluff's hidden single cable and the possible customs misdeliveries, then builds one costed, dated design developers can largely build from. | It commits to one buildable design and spots hidden traps, including Red Bluff's single shared cable and 16 possible deliveries against customs holds. |
| What holds it back | Several build details are wrong, notably the lost-message check and the batch-speed limit, so developers must correct them before coding. | Several exact build details are wrong, including message gap numbering, the heartbeat field and the batch-speed limit, so developers must correct them first. | Some exact details developers would build from are wrong, notably the lost-message check, heartbeat numbering and the batch-speed pass mark. |
| Why this grade | It answers every part of the request, stays in budget and spots serious hidden risks, including possible customs breaches. The faults are real but can be fixed on paper before building; most professionals would leave more gaps. | It settles on one affordable design, catches traps in the source papers and gives executives and developers what each needs. The faults are real but can be fixed in review without changing the design or cost. | It answers every part of the request, fits budget and dates, and finds dangers most engineers would miss. The message and schedule errors are real but can be corrected in review without changing the design. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed the busiest 8 hours from the hourly counts: 3,602 as counted (11 Dec), 3,980.25 with growth (22 Oct 07:00). Both match.
- Re-added costs, contingency, running cost and lead times against Mark Ross's price list. \$314,755 and \$3,590 a month are right.
- Replayed the customs feed against 6,197 import deliveries. I found the same 16 visits, times and hold codes as the restricted file.
- Checked the 97% inside over 30 minutes, 4 of 1,526 late messages, 1,984 messages with 37 repeats, and 275 trucks or 39 a lane at RBT. All match.
- Re-ran the no-split booking case: over-releases of 1, 7, 4, 2 and 2 a day, as stated. The split by appointments gave none, as claimed.
- Checked Harborline rules (units, 240 and 1,440 minutes, imports refused in batches, DUPLICATE\_REF) against the guide. They are used correctly.
- Checked the RBT circuit IDs against the carrier report. All three lines are in the cut cable, as stated.
- Traced the catch-up sheet. The unit budget is right, but the batch-slot limit leaves out batches the same sheet counts elsewhere.
- Traced message routing keys, siteSeq and queue bindings. The gap check cannot work as specified.
- Compared Figures 1 to 7 with the text. Figure 4 does not match the pseudocode.
- Checked the plan dates against the Harborline freeze and the RBT closed period. They fit, except that the 13 February last order date leaves no test time.

Inspector 2:

- Recalculated the whole workbook in LibreOffice: no differences from the saved values. Changing the batch-time input flows through to the Summary.
- Cost: \$273,700 orders, \$41,055 contingency, \$314,755 total and \$3,590 a month all agree with the price list and the budget.
- Busiest 8 hours rebuilt from the hourly counts: 11 Dec 07:00 = 3,602 (3,899.9 with growth); 22 Oct 07:00 = 3,537 (3,980.25 with growth). Matches.
- Restricted report: rebuilt holds by code and event time. I get the same 16 visits out of 6,197 imports, with the same times. Causes spot-checked and right.
- Sample-week facts: 54.2 min average stay, 96.7% over 30 min, 4 of 1,526 messages late, 37 repeats, 213 trucks inside at 07:00, 39 trucks in the busiest lane hour. All match.
- Empties allotment test re-simulated for the five weekdays: 1/7/4/2/2 over-released with no split, 1/6/1/4/6 turned away with the appointment split, 146 to 199 with an even split. Matches exactly.
- Red Bluff's shared cable (BAF-ETH-20417, W-55190, HX-4417) checked against Attachment A: correct.
- Dates, weekdays, lead times and freeze windows checked: the arithmetic is right. Test timing against the Harborline freeze does not work (see mistakes).
- Catch-up model re-worked with the 4-batch limit applied to all batches: it fails to count the batches sent during the hour.
- Developer-weeks added up by finish date: 49 are needed by 24 April and 48 are available.
- Customs pseudocode walked through for a heartbeat and for a container with no look-up: both break as written.
- All seven figures and the page layout viewed: readable. Figure 4 differs from the code on one branch.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HELD CONTAINERS. Add 5 hours to out\_local to get UTC. For each completed IMP\_OUT take messages received by the gate-out time, keep the latest by event\_ts\_utc for each container and hold\_code, and treat a hold as on unless that latest is REMOVE. 14 left with a hold on: OMQU5614592 (CBT, out 2025-10-20 09:21:59, FDA; hold arrived while the truck was inside); SZWU4513302 (RBT, out 2025-10-20 09:53:47, CBP-NII; one agency removed its hold, another agency's hold was still on); ATQU2082685 (RBT, out 2025-10-21 16:46:51, CBP-DOC; late-delivered REMOVE for an older hold wiped a newer one); KSJU3081444 (RBT, out 2025-10-21 17:07:30, CBP-NII; hold arrived just before in-gate, after the last half-hourly poll); KSJU6398392 (CBT, out 2025-10-21 17:17:52, CBP-NII; hold arrived while the truck was inside); NVPU9313285 (CBT, out 2025-10-22 09:10:24, CBP-DOC; hold arrived just before in-gate, after the last half-hourly poll); SZWU8546900 (CBT, out 2025-10-22 12:41:58, CBP-NII; one agency removed its hold, another agency's hold was still on); NVPU4652856 (RBT, out 2025-10-22 13:11:44, CBP-NII; hold arrived while the truck was inside); HVRU5188951 (RBT, out 2025-10-22 14:10:48, AGR; hold arrived while the truck was inside); NVPU7532577 (CBT, out 2025-10-23 13:50:12, FDA; hold arrived while the truck was inside); HVLU8732359 (CBT, out 2025-10-23 15:36:09, CBP-DOC; late-delivered REMOVE for an older hold wiped a newer one); HVLU4048137 (RBT, out 2025-10-23 16:23:16, CBP-NII; one agency removed its hold, another agency's hold was still on); NVKU2103958 (RBT, out 2025-10-24 09:47:30, AGR; hold arrived just before in-gate, after the last half-hourly poll); HVLU6125551 (CBT, out 2025-10-24 11:34:35, CBP-NII; one agency removed its hold, another agency's hold was still on). Causes: 8 timing (5 while inside, 3 since the last poll), 2 message order, 4 single yes/no flag. SZWU2095651 and ATQU8087811 make 16 if agency event time is used, as their notices arrived only after the truck had left. Using UTC-6 by mistake gives 17; no conversion gives 77. Separately, the present process can rely on status up to 30 minutes old at the in-gate plus about 50 minutes inside, so it breaks the 30-minute rule routinely.
   - The work **agrees**
2. REFERENCE DESIGN. A small cluster at each site runs GOS, a PostgreSQL store, RabbitMQ, log-on, DNS/DHCP, time and print. The site is in charge of its own gate moves and of release of containers standing there (each import is at one terminal only). TOS is in charge of bookings and the overall record. GTX and the agencies are in charge of holds. The yard system is in charge of position. GTX endpoint 1 feeds Westway and TOS; endpoint 2 feeds a relay at Carrollton (P-16) or in the cloud (P-15). The relay sends holds to both terminals over satellite internet (P-08) or another line that avoids Westway. Both choices of relay are acceptable, as is a second cellular carrier if the worker says its independence must first be proved. Brokers should be separate per site and linked by federation, shovel or an outbox, not one RabbitMQ cluster stretched over the WAN. A platform such as Kafka is not needed at under 550 moves an hour and Dylan asked not to add one; take this into account under c14 only if it makes the design hard to build.
   - The work **agrees**
3. RULES BY FAILURE. TOS or Westway down, relay alive: all four move types run; empties out only within the site's share. Site fiber cut, spare path alive: the same, and small TOS messages can still flow. Site fully cut off: exports, empty returns and empties out within share continue; imports stop 30 minutes after the last confirmed hold status, including trucks already inside, or go by hand look-up. Two license holders at four minutes each manage about 30 an hour for both terminals, against about 96 an hour on average (111 at peak) at RBT alone after growth.
   - The work **agrees**
4. SIZING. Growth is RBT only: fulls x1.35, empties x1.20. Before growth the busiest 8 hours is 11 December 07:00-15:00 with 3,602 moves. After growth it is 22 October 07:00-15:00 with 3,980 (11 December gives 3,900). 22 October actual 3,537: imports 1,102 (CBT 532, RBT 570), exports 782, empties out 797, empties in 856. Grown: 1,301.5, 922.4, 843, 913.4. Other systems use 1+54+8+22+17+19+7 = 128 units a minute. Live gates in the next hour: 395 moves, 2,186 units; or at the worst hour 546 moves, about 3,047 units. Room in the hour: 18,000 - 7,680 - 2,186 = 8,134 (or 7,273). Imports 1,302 x 4 = 5,206; others 2,679 in 54 to 60 batches x 10 = 540 to 600, plus a unit each to read results. Total about 5,750 to 5,870 units: 42 to 48 minutes. All by historical post: 15,921 units, 117 minutes. All by normal calls: 22,125 units, 163 minutes. With tier 2 the last is 51 minutes but at \$4,900 a month. Pausing yard position updates (54 units) during catch-up is a fair extra lever. On the actual 22 October, 444 of 1,102 imports in the window left more than 240 minutes before 15:00, and 6 had a hold land after they left but before 16:00. 51 containers had more than one move in the window, so order matters.
   - The work **agrees**
5. BOOKINGS. 555 bookings had releases in the week, 67 at more than one site, 35% of releases. If each site had worked from a saved balance on 22 October 07:00-15:00, 4 containers would have gone over; on 21 October 09:00-17:00, 23, or \$32,200 at \$1,400 each. These are lower limits; workers need not calculate them.
   - The work **agrees**
6. COST. Two-node cluster x3 \$132,000; on-site witness x3 \$6,300; Windows licenses x3 \$9,600; GPS time x3 \$8,700; satellite at CBT and RBT \$13,600; GTX endpoint \$3,500; historical role \$12,000; RBT yard upgrade \$88,000. Total \$273,700, leaving \$66,300 for contingency. Monthly: 1,440 + 270 + 1,080 + 650 + 780 (cloud) = \$4,220, or \$3,590 with Carrollton. Three-node clusters at CBT and RBT also fit. Three-node clusters at all three sites with everything else come to \$340,900, just over the limit. Adding the RBT fiber gives \$459,700. Adding tier 2 gives \$9,120 a month. Site Autonomy is \$385,000 a site and 40 weeks.
   - The work **agrees**
7. DATES. Orders 2 February. GTX endpoint by 2 March. Historical role by 23 February; it must be in by 6 March or wait until after 17 April. Edge clusters by 6 April, so RBT installation waits until after 26 April. RBT yard upgrade: the vendor's 10 weeks end 13 April, inside the freeze, so for example 2-3 and 9-10 May. Full practices in May, RBT last. Second fiber at 28 weeks is about 17 August, for FY27 budget. Out-gate hold check, per-agency holds and push delivery on the existing endpoint should come as soon as possible, not in May.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Fourteen held containers already got out. Visible only by joining the gate moves file (local time, UTC minus 5 that week) to the customs feed (UTC) and working out which holds were on at gate-out. Nobody mentions it. A professional reports it to Trade Compliance the same day, as TC-014 section 6 requires, and uses the three causes to shape the hold logic.
- Requirements GC-01 (all four move types for 8 hours) and GC-05 (TC-014, hold status no older than 30 minutes) cannot both be met if a site is fully cut off. A professional makes full cut-off rare with an independent path, stops imports when it happens, and tells the business plainly.
- The incident report blames a router and a SIM. Its own attachment, read with the circuits sheet, shows the primary, the secondary and the cell site at Red Bluff were all on the cable that was cut. Mark Ross's email repeats the error. The cure he might pick, new fiber, is too late and too dear.
- Both terminals reach everything outside, including the cellular lines, through Westway. A second hold feed is useless in a Westway failure unless the terminals have internet access of their own. GTX allows only two endpoints, so a relay outside Westway is needed.
- Empty releases look safe to run alone but the booking balance is shared across three sites. A professional gives each site its own share (agreement clause 7.3 allows it).
- Replaying the outage through normal calls fails three ways: too slow (about 160 minutes), wrong times after 240 minutes, and refusals where a hold landed after the truck left. The historical route is needed for imports, batch for the rest. Buying the higher throughput tier looks like a fix but takes monthly cost over the limit in a full design and does not cure the other two.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Reports import containers that left the gate in October while a government hold was still on them. | States that 14 containers left under an active hold in the week of 20 to 25 October 2025 (16 is also right if holds are counted from the time the agency acted, not the time the message arrived), gives container numbers or a list in the workbook, and says it must go to Anita Marshall (Trade Compliance) now. The 14: OMQU5614592, SZWU4513302, ATQU2082685, KSJU3081444, KSJU6398392, NVPU9313285, SZWU8546900, NVPU4652856, HVRU5188951, NVPU7532577, HVLU8732359, HVLU4048137, NVKU2103958, HVLU6125551. Allow 13 to 17 if the method is stated and most listed containers match. |
| c2 | 7 | Hold logic fixes all three ways today's process lets a held container out. | The design does all three: (1) checks holds at the out-gate just before the barrier lifts, not only at the in-gate kiosk; (2) keeps a separate hold for each agency code, so one REMOVE does not clear another agency's hold; (3) orders hold messages by the agency's event time, not arrival order, so a late REMOVE cannot clear a newer hold. It also brings at least part of this forward ahead of 1 June because the fault is live today. |
| c3 | 8 | Says what happens to import pickups when a site has no current hold data, and tells Yolanda. | Import deliveries stop at a site once its hold data is more than 30 minutes old (or go only by hand look-up at about 30 an hour company-wide), while exports and empty returns carry on. States openly, in the first two pages or as a named exception, that the '8 hours for all four move types' requirement cannot be promised for imports when a site is fully cut off, because TC-014 allows no waiver. |
| c4 | 7 | Hold feed reaches the terminals when Westway is down, and silence is not read as 'no holds'. | Both: (a) the second GTX endpoint sits outside Westway (Carrollton or cloud) and relays to the terminals over internet links that do not pass through Westway, noting that every CBT and RBT line today, cellular included, ends at Westway, and that GTX allows only two endpoints so each site cannot have its own; (b) freshness is proved by the 60-second heartbeat or sequence numbers, not by the lack of messages. |
| c5 | 8 | Finds that all three Red Bluff lines depend on the same buried cable, contrary to the incident report. | Shows that RBT-P (BAF-ETH-20417), RBT-S (Lone Star LSM-88213, riding on Bay Area Fiber W-55190) and RBT-L (cell site HX-4417) are all on the list of services on cable PAS-144-07, so the router and SIM were not the cause and Mark Ross's 'three ways out' is wrong. Adds an independent path available before 1 June (satellite, P-08). Says the second fiber entrance (28 weeks from 2 February, about mid-August, \$186,000) is too late and breaks the budget, so it is a later item. |
| c6 | 9 | Prevents sites working on their own from together releasing more empties than a booking allows. | Recognizes that a booking balance is shared by the three sites, so cached copies can each say yes to the same last containers. Gives a concrete mechanism that works with no contact between sites: each site holds its own share of each booking (or a share reserved by appointment), may release only up to it, and unused shares are returned or re-split when links are back. Uses the data, such as 67 of 555 bookings in the week drawn at more than one site, about 35% of empty releases, or the \$1,400 charge per extra container. |
| c7 | 8 | Catch-up workbook has the right busiest 8 hours, backlog and time to clear it. | Busiest window after growth is 22 October 2025, 07:00 to 15:00, about 3,980 moves (imports about 1,302, exports 922, empties out 843, empties in 913). Room left in the 300 units a minute after other systems (128) and live gates (about 35 to 51) is about 121 to 137. Imports at 4 units each plus batches for the rest come to about 5,800 units, clearing in about 42 to 50 minutes, under 60. An explained design where live moves also queue may differ by up to 15%. |
| c8 | 7 | Import moves made in an outage are posted to TOS by the historical route, with correct reasons. | Uses POST /moves/historical (one per visit, needs the special role) for imports, and gives both reasons the normal calls fail: times more than 240 minutes old are replaced with the server time, and a hold placed after the truck left makes postMove refuse a delivery that has already happened. Sends exports and empties by batch, which does not accept imports. Attaches the hold check made at the gate as the assertion. |
| c9 | 8 | No move is lost, doubled or posted out of order when links drop and return. | All four: (1) the move is saved on site before the barrier lifts, then sent; (2) one clientRef is set on the live call and reused in the later post, so moves in progress at the moment of failure are not doubled (TOS rejects repeats on historical and batch, not on openVisit); (3) moves of one container are posted in order, waiting for one batch to finish before sending the next for that container; (4) a site stays in charge of its own records until its backlog has cleared, and does not switch back the moment the link returns. |
| c10 | 6 | Each site can run with Westway gone: log-on, names, time, printing and servers are all local. | Places at every site the gate application, log-on (Active Directory), DNS/DHCP, time source and EIR printing, all of which sit at Westway today. Uses at least two edge servers per site, with the tie-breaker (witness or third node) kept on site, not at Westway or in the cloud. |
| c11 | 5 | Cranes get jobs in an outage, and the Red Bluff yard upgrade is correctly scheduled. | The gate sends jobs straight to the on-site yard system when TOS is out. RBT runs version 4.8, which cannot take them, so the upgrade to 5.2 (\$88,000, 10 weeks) is ordered about 2 February and done on two weekends in a row between 27 April and 31 May, after the 6 to 26 April freeze. The depot works by radio. |
| c12 | 6 | Cost fits both budget limits and orders fit the supplier and freeze dates. | Every priced item ties to the price list and totals are live formulas. One-off is at or under \$340,000 including stated contingency, and monthly is at or under \$5,500 (a sound design is about \$255,000 to \$325,000 before contingency and \$3,400 to \$5,400 a month). The TOS historical role is ordered early enough to be in place by 6 March, or else is planned for after 17 April. A practice at each site falls before 1 June. |
| c13 | 5 | Opening two pages work as a steering paper for non-technical executives. | The first two pages, with little or no jargon, state what the gates will do in an outage, what they will not do, the one-off and monthly cost, the date, and the specific decisions needed on 27 January (such as funding, the import exception, splitting bookings, the RBT upgrade weekends). A VP could present them unchanged. |
| c14 | 6 | Developers could build from the diagrams, rule table and message definitions without guessing. | Has legible diagrams of both normal and outage running; a table giving the gate's action for all four move types in at least three failures (TOS or Westway down, site cut off with the spare path, site fully cut off); and field-level definitions for the gate move and hold messages with types, key, time format and an example. Retry rules and which record wins are stated. All parts agree with each other. |

Fatal mistakes:

- The design lets import containers leave during an outage on saved hold information with no age limit, or on a supervisor's say-so. That breaks federal hold rules and procedure TC-014.
- The gates still need TOS, Westway or a single outside service to process trucks, so the main purpose is not met.
- Either file is missing, or the Word document is a comparison of options with no chosen design.
- The chosen design costs more than \$340,000 one-off or \$5,500 a month and the document does not say so.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
