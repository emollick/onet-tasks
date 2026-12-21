# Judge whether the grower receiving system is feasible

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Developers](../README.md) › demanding assignment for O\*NET task 21662

> **O\*NET task:** Analyze user needs and software requirements to determine feasibility of design within time and cost constraints.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Decide whether a proposed beet-receiving system can meet its requirements, harvest date and budget, and recommend what to commit to this year. |
|:---|:---|
| Employer (invented) | Yellowstone Basin Sugar Cooperative, Billings, MT |
| To hand over | Word feasibility determination (up to eight pages) and Excel workbook with calculations and requirements register |
| Time a person needs from scratch | **48 hours** (three estimates: 42, 48, 50) |
| Left for a person after the AI | **1 hour 30 minutes**, so 96.9% of a person's time is saved (three judges: 85 minutes, 1 hour 30 minutes, 1 hour 40 minutes) |
| Mistakes that matter | **6**, and 5 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Jeanette Knight, Director, Application Development <j.knight@ybsugarcoop.com>  
> **To:** Alejandra Bradley, Senior Developer <a.bradley@ybsugarcoop.com>  
> **Date:** Wednesday, June 3, 2026, 8:14 a.m.  
> **Subject:** Grower Receiving System: feasibility determination, due June 12
>
> Dear Alejandra,
>
> The Capital Review Committee meets on Thursday, June 18 to decide whether to release funds for the Grower Receiving System. Before it does, I require a feasibility determination from someone who did not write the design, and I am assigning it to you.
>
> Please determine whether the system described in Carlos's design proposal (version 0.9) can meet the requirements (version 1.3), be in service when early dig opens on September 8, and stay within AFE-2026-041. If it can, say what that depends on. If it cannot, say what we can commit to for this harvest, what should wait and until when, and what it will cost. I expect one recommendation, with your reasons, and not a list of options for the Committee to choose from.
>
> Please send me two files by noon on Friday, June 12:
>
> 1. A Word document of no more than eight pages, addressed to the Committee. Sara Sanders and Jorge Maldonado will read it with me. Neither is a software person, and they may have time only for the first page, so the determination and anything the Committee or its members must do, with dates, should be there.
> 2. An Excel workbook with the calculations behind it, set out so that Carlos can follow and check them. Include a sheet that lists all 46 requirements and states for each whether it will be met this harvest, met later, changed or dropped, and why.
>
> Everything we have is in the folder: the requirements, the design, the estimate and plan, the authorization, the 2025 tickets, the station register and link outages, the interview notes, the Grower Services call log, our time records and finished projects, the StationTicket license and the vendor quotes.
>
> I will be at the factory through next week with little access to email, and the others are committed elsewhere. Where you must assume something, please state the assumption and carry on.
>
> Thank you for your attention to this.
>
> Sincerely,
>
> Jeanette Knight  
> Director, Application Development  
> Yellowstone Basin Sugar Cooperative, Billings, Montana

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AFE-2026-041\_receiving\_system.pdf](inputs/AFE-2026-041_receiving_system.pdf) · PDF, 5 KB
- [GRS\_design\_proposal\_v0.9.docx](inputs/GRS_design_proposal_v0.9.docx) · Word document, 143 KB
- [GRS\_estimate\_and\_plan\_v0.9.xlsx](inputs/GRS_estimate_and_plan_v0.9.xlsx) · Excel workbook, 16 KB
- [GRS\_requirements\_v1.3.docx](inputs/GRS_requirements_v1.3.docx) · Word document, 39 KB
- [StationTicket\_license\_TS-2019-0447.pdf](inputs/StationTicket_license_TS-2019-0447.pdf) · PDF, 4 KB
- [appdev\_timesheets\_and\_history.xlsx](inputs/appdev_timesheets_and_history.xlsx) · Excel workbook, 14 KB
- [grower\_services\_calls\_2025.csv](inputs/grower_services_calls_2025.csv) · CSV table, 38 KB
- [interview\_notes\_may\_2026.docx](inputs/interview_notes_may_2026.docx) · Word document, 38 KB
- [scale\_tickets\_2025.csv](inputs/scale_tickets_2025.csv) · CSV table, 3.7 MB
- [station\_link\_outages\_2025.csv](inputs/station_link_outages_2025.csv) · CSV table, 9 KB
- [station\_register.xlsx](inputs/station_register.xlsx) · Excel workbook, 7 KB
- [vendor\_quotes\_may\_2026.pdf](inputs/vendor_quotes_may_2026.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [GRS\_feasibility\_calculations.xlsx](output/GRS_feasibility_calculations.xlsx) · Excel workbook, 219 KB
- [GRS\_feasibility\_determination.docx](output/GRS_feasibility_determination.docx) · Word document, 176 KB

GRS\_feasibility\_determination.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="GRS_feasibility_determination.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="GRS_feasibility_determination.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Jeanette,
>
> The Word report to the Committee (seven pages) and the workbook are ready.
>
> **One thing cannot wait for the June 18 meeting.** Our StationTicket license ends at midnight on September 15, one week into early dig. Tallgrass must have our notice to extend it by Wednesday, June 17, at 4 p.m. Billings time. The fee is \$41,600, which is above your signing limit, so please get the report to Jorge today. Sara can sign if he is away. The notice is on the last page, ready to sign.
>
> **Determination: no.** Version 0.9 fails on all three counts:
> - **Requirements:** It adds about 15 seconds a load at the five satellite stations. It also stops a station once its link has been down 20 minutes, which would have held up 870 loads last year.
> - **Date:** It needs 828 hours from Sven, who has about 175 before the freeze.
> - **Money:** It costs \$527,748 as proposed. Once contingency is held back, the Committee can release only \$484,000.
>
> **Recommendation:**
> - **This harvest:** All 18 stations stay on StationTicket. Growers get a My Loads page in GrowerLink on September 8, showing each load by 7 the next morning. Calls about loads and tickets were 57 percent of last fall's Grower Services calls.
> - **By August 27, 2027:** The new system goes into all 18 stations, on the station-computer design Carlos set aside in his Appendix A.
> - **Cost:** \$63,000 now and about \$291,000 in November. The second figure is an estimate until the design is revised.
>
> **Please know before the meeting:**
> - My Loads does not shorten the line at the scale, which was the members' chief complaint. The report says so.
> - RFID is marked M, and I recommend dropping it from this authorization. Jorge has to agree.
> - The Board set the September 8 date for all 18 stations, so the Board has to be told it is moving.
> - The StationTicket extension can be used only once and ends September 15, 2027. The report asks you to bring a Tallgrass price for cover after that date to a November 19 Committee meeting, which would need to be called.
>
> **Main assumptions:**
> - Other project work stops for the people named.
> - Hours run over the estimates as they did on our eight finished projects.
> - Payment weights must be the indicator's own steady reading. That is my reading of the certificates, and the two states should confirm it in writing.
>
> The workbook's Checks sheet shows that version 0.9 still fails without the overrun or my reading of the certificates. The plan gives me part of the work, and the report says so.
>
> Files are in /work/output:
> - GRS_feasibility_determination.docx
> - GRS_feasibility_calculations.xlsx
>
> Alejandra

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **85 minutes**. The answer, the costs and the urgent license notice are sound and well supported. But the November funding test promises more than is paid for, and two essential jobs and one finance shortfall are not put to the decision makers.
  - Make the October bench test match its funding: either pay for the weigh-out screen and printing work now, or say plainly that only weigh-ins will be shown. (40 minutes)
  - Add to page 1 who installs new license keys on all 18 station computers by August 28, and who gets both states' written agreement before November 19. (25 minutes)
  - Tell the finance chief that tickets reach her accounting system only every second Friday this harvest, correct that requirement's status and counts, and ask her to accept it. (20 minutes)
- **1 hour 30 minutes** (counts). The answer, the costs and the urgent license notice are sound and clearly put. But page 1 misses two actions the plan depends on, the October test promises more than it funds, and Finance is not told of one shortfall.
  - Name who installs the new StationTicket license keys at all 18 stations by August 28, allow time and travel, and add it to page 1. (20 minutes)
  - Name who gets Montana's and Wyoming's written agreement on how weights are taken, with a deadline before November 19, and add it to page 1. (15 minutes)
  - Make the October bench test match its funding: either say it shows weigh-ins only, or move weigh-out and ticket printing into the first release and reprice. (35 minutes)
  - Stop marking daily delivery of tickets to Grower Accounting as met this harvest, correct the counts, and ask the finance chief to accept the later date. (20 minutes)
- **1 hour 40 minutes**. The answer, the reasons and the urgent license notice are sound and well supported. But the Committee would be deciding on a test that cannot show what is promised, and some critical steps have no owner or date.
  - Make the October bench test match its promise: fund the weigh-out screen and ticket printing in the first release, or say plainly that only weigh-ins will be shown. (40 minutes)
  - Name who gets written agreement from the Montana and Wyoming weights-and-measures offices, set a deadline before November 19, and add it to page 1. (15 minutes)
  - Name who installs new StationTicket keys on all 18 station computers by August 28, allow time and travel, and add it to page 1. (15 minutes)
  - Stop marking daily delivery of tickets to Grower Accounting as met this harvest; correct the counts and ask the finance chief to accept the later date. (20 minutes)
  - Say that typing every weight at three stations, if their displays give no steady signal, needs a rule change and Finance's agreement. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The October bench test is promised to replay Rosebud's busiest day, but the weigh-out screen and ticket printer software are not funded until after it. Only weigh-ins could be shown, yet the Committee is to decide \$291,000 on the result. *(reasoning or advice)*
2. The 2027 system depends on written agreement from the Montana and Wyoming weights-and-measures offices. The report names no one to get it and gives no deadline, and page 1 omits it. It is needed before the November 19 decision. *(missing)*
3. The requirement that all tickets reach Grower Accounting every day is marked as met this harvest. Files only reach a shared folder nightly and are loaded every second Friday. The finance chief, whose requirement it is, is not told. *(fact or figure)*
4. If three stations' older scale displays give no steady signal, operators would type every weight. The rule cited allows typing only with a supervisor when a connection fails. The report does not say this needs a rule change or Finance's agreement. *(reasoning or advice)*
5. The 2027 schedule ends testing on April 20, before Larry's accounting links are finished on April 23. The fallback offered, the old nightly file, covers settlement only, not the required display of contracts on hold. *(reasoning or advice)*
6. The harvest plan needs new license keys on all 18 station computers by August 28, or ticketing stops on September 15. No one is named to do it, page 1 omits it, and no hours or travel are allowed. *(missing)*

Slips that would do no harm:

1. Page 1 and the message say the plan needs 828 hours from Sven. The plan gives him 530; 828 is the author's figure after adding the usual overrun. Either number far exceeds his 175 hours. *(wording)*
2. Page 1 says the design would slow the scales at five stations. By the report's own chart it slows all 18, by 2 to 3 seconds at the other 13, and the requirement allows none. *(fact or figure)*
3. The report says growers on the panel did not want 30 messages a day, and the workbook says the growers interviewed do not want it. Only one of the three growers said so. *(fact or figure)*
4. The workbook says work on the growers' page could grow 1.93 times and still finish by August 21. That leaves no time for the joining-up and testing that follow; the real room is about 1.3 times. *(fact or figure)*
5. The travel sheet allows one crew trip to each of nine distant stations, but the schedule sends the crew twice, months apart. Mileage is short by about \$1,100. *(fact or figure)*

The verdict: The report rightly says no, proves it with sound figures, and catches the June 17 license deadline. Its 2027 plan has loose ends: a bench test that cannot show what it promises, unassigned critical tasks, and one Finance requirement wrongly marked as met.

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
| What it does best | It reaches a firm, well-proven "no", offers a workable alternative, and catches the June 17 license deadline that falls before the Committee meets. | It gives a firm, well-evidenced no, catches the June 17 license deadline before the meeting, and offers a fallback that fits staff, dates and money. | It catches that the ticket software license must be extended by June 17, before the Committee meets, and supplies a notice ready to sign. |
| What holds it back | The 2027 plan has loose ends: the bench test cannot show full weigh-outs, and state approvals and new license keys have no owner. | Some things the plan depends on, such as state approval and new license keys at 18 stations, have no named owner and are missing from page 1. | Follow-through is loose: nobody is assigned the new license keys or state approvals, and the October bench test promises more than its funding covers. |
| Why this grade | The Committee gets a clear, correct answer, dated actions on page one and checkable calculations from real records. The gaps mostly concern next year's plan and can be fixed before November; most professionals would miss more. | The June decision is right, traceable and usable from page 1, with a ready-to-sign license notice. The gaps mostly concern 2027 follow-through and can be fixed before November. Most professionals would miss more than this. | It gives a clear, well-proven no, a workable plan for this harvest, and dated actions on page one. The gaps are mostly in 2027 planning and unnamed owners, and can be fixed without changing the decision. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Scale time: recomputed 21 calls x (round trip + 60 ms) for all 18 stations. It gives 14.7 to 15.1 s at the five satellite stations and 1.7 to 3.3 s elsewhere, as reported.
- Rosebud, Oct 10: wrote my own replay of the day. Mean extra wait is 24.0 and 16.9 min by the two methods, longest 59.2 and 42.5 min; agrees.
- Link outages: recounted against the tickets. 981 loads came in while a link was down, 870 after the limit, 255 at Rosebud on Oct 9; agrees. No 2025 outage held a file past 7 a.m. (latest restored 5:39).
- Ticket facts: 60,176 tickets, 18 unbroken sequences, 633 contracts, 153 of 5,837 contract-days at more than one station, 4 in early dig; all agree.
- Call log: read the sorted notes. 238 of 417 (57%) are about loads and tickets; no misfiled call found.
- Capacity: timesheet averages, leave, calibration week and past-project factors (1.19 and 1.56) reproduce. Sven has about 175 h against 530 h base or 828 h corrected.
- Money: \$527,748 as proposed, \$484,000 releasable, \$680,078 corrected, releases of \$63,000 and \$291,000, and the operating budget all add up.
- StationTicket notice: 90 days before Sept 15 is Wednesday, June 17. The 4 p.m. Billings cutoff, the \$41,600 fee and the signing limits are right.
- Requirements sheet: all 46 are listed and the counts 14 / 17 / 6 / 9 agree with the report. Checked dispositions against the interviews and design.
- Schedules: recomputed the My Loads, one-station and 2027 chains and compared task order with the plan's 'Follows' column.
- Word report: seven pages, determination and action table on page 1, figures readable. No formula errors found in the workbook.

Inspector 2:

- Recomputed from the ticket file: 60,176 loads, 633 contracts, 1,618,394 tons, 153 of 5,837 contract-days at more than one station (4 of 1,555 in early dig), Rosebud peak hour 49, Oct 10 = 559 loads. All match.
- Recomputed link outages against tickets: 981 loads weighed in while a link was down, 870 held up after 20 minutes or 25 tickets, 255 at Rosebud on Oct 9. All match. The 32 stops include 5 when no truck arrived; 27 held up at least one load.
- Checked that no 2025 outage would hold a nightly file past 7 a.m.: true. The longest overnight outage, at Bighorn Flat, ended at 5:39 a.m.
- Re-ran the Rosebud Oct 10 queue both ways: mean wait 24.0 and 16.9 min, longest 59.2 and 42.7 min. Matches the report.
- Scale-time sums (21 calls x (round trip + 60 ms)) by station: correct, 14.7 to 15.1 s at satellite stations and 1.7 to 3.3 s elsewhere.
- Read all 417 call notes as sorted: the 238 (57%) in Loads and tickets and the other groups are reasonable, and the counts add up.
- License notice: 90 days before Sept 15 is June 17, 4 p.m. Billings. The fee, signing limits and payment date are right.
- Overrun factors (1.19 and 1.56), timesheet hours, capacity (Sven 828 needed against 175), the \$484,000 release limit and v0.9 costs: formulas traced and correct.
- Release 1 (\$63,000), Release 2 (\$291,000) and operating-money arithmetic: correct.
- Requirements sheet: all 46 present, counts 14/17/6/9 correct. Checked each disposition against its own reason.
- Compared the dated milestones in the report with the tasks funded in each release and with the Schedule sheet: mismatches found.
- Report is 7 pages. Viewed every page image: figures and tables are readable and agree with the workbook.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. DETERMINATION. Version 0.9 cannot meet the requirements, the September 8 date or the authorization. Best recommendation: (1) give the StationTicket extension notice by June 17 and keep StationTicket at all 18 stations for 2026; (2) commit to My Loads in GrowerLink for all growers, fed from the nightly RECVDLY files; (3) change the design to the station host service and try it at about three T-90 early-dig stations with StationTicket ready beside it; (4) roll out to the remaining stations for the 2027 harvest, with RFID and the mobile app left out unless more money is approved.
   - The work **differs, and the work is right**: Same core plan without a three-station trial; Carlos's screens plus My Loads need about 257 hours against 240.
2. TIME. Working window June 22 to August 28 (freeze from August 31): 49 working days after the July 3 holiday. Project hours per 40 non-leave hours, from timesheets: Sven 22.2, Alejandra 27.3, Carlos 27.4, Michelle 22.4, Luis 18.7, Larry 10.1. Sven has 39 days after leave and calibration, 7.8 weeks x 22.2 = about 173 h. His listed work is 530 h; at 1.56 it is 827 h, about 37 working weeks, so about March 2027. The plan's 3,000 h against 2,946 h is true only as a pooled total of 40-hour weeks. All tasks corrected: about 3,920 h. Overrun ratios: AD-21-07 1.19, AD-22-11 1.18, AD-23-09 1.20 after removing 260 h, AD-25-05 1.19; AD-22-03 1.58, AD-23-02 1.56, AD-24-04 1.57, AD-24-08 1.53.<br>A cut-down ticketing system at all 18 stations also fails. Sven's part is 288 h listed, about 449 h corrected, against 173 h. Separately, 18 installs x 2 days with one crew is 36 of the 49 days, and installs cannot start until software is built and bench tested. Switching in October is not allowed by the freeze.
   - The work **agrees**
3. SCALE TIME. 2025 averages: about 40 s in and 32 s out, 72 s a load. Calls: 12 in + 9 out = 21, one after another, each one round trip plus 0.06 s. Extra per load: Rosebud 15.0 s, Bighorn Flat 15.1 s, Hysham 14.7 s, Lodge Grass 14.9 s, Byron Bench 14.7 s; cellular stations about 3 s; wired about 2 s. One-scale capacity is 3,600 / (in + out). Rosebud falls from 50.6 to 41.8 loads an hour, Bighorn Flat from 50.9 to 41.9. 2025 peak weigh-ins in a clock hour: Rosebud 49, Bighorn Flat 47. Hours above the new capacity: 37 and 24 counting weigh-ins (32 and 20 averaging weigh-ins and weigh-outs). On October 10 at Rosebud a simple running total gives a line about 28 trucks longer, about 40 minutes. Hysham (peak 19) and Lodge Grass (13) have one scale but spare room; Byron Bench has two scales. They still break R-02, because scale time is longer than in 2025, but no line forms. If fast capture were allowed (11 s saved) the satellite stations would still be about 4 s slower.
   - The work **agrees**
4. LINK LOSS. Of 140 outages, 39 had trucks weighing in. With a stop at 20 minutes or 25 tickets, 27 outages would have stopped about 870 trucks at 15 stations. Contract-days: 5,837; 153 (2.6%) used more than one station; 35 loads from those contract-days were weighed during outages.
   - The work **agrees**
5. NUMBERS. The present ticket number is already station (2) + serial (5). The busiest station had 6,749 loads in 2025, so five digits are ample.
   - The work **agrees**
6. CALLS. 417 calls: loads, tickets or tons 238 (57%); tare or sugar results 50 (12%); waiting 33 (8%); payment 33 (8%); contract 21, sign-on 21, other 21 (5% each). Calls about tare or sugar results are not load-viewing calls.
   - The work **agrees**
7. COST. Design as drawn: \$527,748. Available for release: \$484,000. Same scope with corrected hours: about \$600,000, before travel. With the station host service instead, full scope is about \$639,000. RFID is about \$195,000 (equipment \$152,780 plus corrected labor). The mobile app is about \$49,000. Without both, about \$395,000, which fits. Without RFID only, about \$444,000, which also fits. The Board cannot add money before September 24. The 2026 recommendation is about \$75,000 to \$90,000 on the AFE (about \$62,000 labor, \$13,000 equipment with one spare, plus travel), of which My Loads is about \$12,000. The \$41,600 extension is an operating cost and fits the \$60,000 uncommitted in the Agriculture budget. Accept other totals if the scope differs and the arithmetic is shown.
   - The work **agrees**
8. PILOT. Station service B.1 36 h + T-90 driver 32 h + printer 12 h + three sites x 4 h = 92 h for Sven, about 144 h corrected. Build done about August 6, bench test to about August 14, then installs August 17 to 28. It is tight, which is why My Loads must be the commitment and the pilot conditional. T-90 stations open for early dig: 01, 02, 08, 13. Bridger (13) is especially useful because it has one scale and a cellular link. Choosing Rosebud or Bighorn Flat for the pilot is wrong.
   - The work **differs, and the work is right**: Its dated chain shows one station ready September 18, or September 8 on base hours, both after the freeze.
9. 2027. Sven's remaining corrected work without RFID is about 460 h, roughly 21 weeks from mid-November 2026, then 15 installs at two days each. Harvest 2027 is realistic. The AFE lapses August 31, 2027, so work must be finished by then.
   - The work **agrees**
10. REGISTER GUIDE. Met by StationTicket and present practice in 2026: R-01, R-03, R-04, R-08, R-09, R-10, R-32. Met by My Loads: R-22, and R-27 if included. R-28 to R-30 are met by leaving the nightly file and settlement unchanged. Later: R-12, R-23, R-33, R-34, R-35, R-36, R-39, R-40, R-42, R-43 and R-31. Changed: R-05, R-11, R-14, R-44. R-19 and R-20 later or only with more money. R-24, R-25 dropped or later (growers did not ask for them). R-21 dropped. Other reasoned choices are acceptable for S and C items.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Pooled hours hide one person's overload. The plan workbook shows 3,000 h against 2,946 h, but Sven alone has 530 h. Timesheets, the calendar and finished projects must be combined to see his real time. A professional plans around the scarcest person.
- The design's timing was measured in the Billings office. The station register, the list of calls and the ticket data together show two busy one-scale satellite stations would back up. A professional tests at the worst site and the busiest hour.
- Fast weight capture (design section 3) hides the timing problem and looks like a benefit. Professional knowledge of legal-for-trade weighing says it cannot be used without approval. A professional removes it and recalculates.
- R-05 and R-14 need a live link, while R-09 says work must go on without one. No design can meet all three. A professional says so, proposes replacements, uses the data to show the effect is small, and asks the owners to agree.
- The stated need (shorter waits) differs from the call log (seeing loads). The larger need can be met from files that already exist (Larry's interview, license 1.3), without the new system. A professional separates that benefit from the risky work.
- The safe choice, waiting a year, has its own deadline. The license needs notice by June 17, before the June 18 Committee meeting, signed by someone with a higher limit than the person asking. A professional puts this first.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Shows that one person, Sven Flores, makes the September date impossible, not total hours. | Says all 18 stations cannot be ready, and proves it by comparing Sven's work with Sven's time. Expected: 530 h listed against him, before any overrun (even the plan gives him only 400 h). His timesheets show about 22 project hours a week (accept 20 to 24), and he is away July 20-24 and August 10-14, leaving about 160 to 185 real hours. Corrected need is about 800 to 850 h, so he would finish around March 2027 (accept January to June 2027). |
| c2 | 7 | Corrects the estimates with past results, separately for device work and web work. | Uses the finished projects: device, instrument and field work ran about 1.56 times estimate (range 1.53 to 1.58); web work about 1.19 times. Removes the 260 h of added scope from the Agronomy field map (906 becomes 646, ratio 1.20). Applies the higher factor to the device and station tasks. |
| c3 | 11 | Calculates scale time at satellite stations and finds trucks would back up at Rosebud and Bighorn Flat. | Multiplies 21 calls in a row by each station's own delay (about 0.64 to 0.66 s plus 0.06 s), giving about 15 s more per load at satellite stations, not 1.7 s. Sees that one-scale stations use the scale twice per load, so capacity falls from about 50 to about 42 loads an hour. Compares this with 2025 hourly loads (peaks 49 at Rosebud, 47 at Bighorn Flat) and names both as failing; about 37 and 24 hours in 2025 were above the new limit (accept 25 to 45 and 15 to 30). Crediting fast capture only as a separate case is fine. |
| c4 | 9 | Rejects fast weight capture because it puts the legal status of the weights at risk. | Explains that taking an average before the indicator reports a steady weight makes the new software part of the weighing device. Trade rules (NIST Handbook 44) allow a weight to be recorded only when steady, and such software would need its own type evaluation (NTEP) or regulator approval, which cannot be had by September. So R-11 conflicts with R-03, the claimed 11 s saving must be taken out of the timing, and the system should use the indicator's own steady-weight output. Exact citation not needed. |
| c5 | 6 | Tests the 20-minute/25-ticket link-loss limit against the 2025 outages and ticket times. | Joins the outage log to the tickets and shows the limit would have stopped stations often: about 27 outages (accept 22 to 32) and about 870 trucks (accept 750 to 1,000), worst at Rosebud and Bighorn Flat on October 9 (about 255 and 199 trucks). Concludes R-09 is not met. Best answers explain why staff say links never stop them: today's software runs locally at each station. |
| c6 | 9 | Identifies that R-05 and R-14 cannot both hold with R-09, and proposes workable replacements. | States that a station cut off from Billings cannot know the next company-wide number (R-05) or what other stations have just accepted (R-14), whatever the design or budget. Proposes numbers issued at the station, such as 2-digit station plus 5-digit serial, which fits the present 7-digit field so Grower Accounting needs no change. Proposes checking allotment on the last known balance and flagging overages afterwards. Supports this with low exposure: about 2.6% of contract-days used more than one station, or about 35 loads during outages. Names the owners who must agree (Finance, Agriculture). |
| c7 | 11 | Recommends My Loads this harvest for all growers, fed from the existing nightly station files. | Sees that next-morning load viewing (R-22) does not need the new system. StationTicket's RECVDLY files are on the share by 2 a.m. from all 18 stations, the license (1.3) allows their use, and about 590 of 633 contracts have a GrowerLink sign-on. Uses Alejandra's and Carlos's time, not Sven's. Gives hours (about 116 h estimated, 130 to 150 h corrected; accept 100 to 220) and a date before the August 31 freeze. Makes this the firm commitment for 2026. |
| c8 | 5 | Sorts the call log and shows growers mainly want to see their loads, not shorter waits. | Reports that about 57% of the 417 calls (accept 50% to 65%) ask about loads, tickets or tons delivered, and only about 8% (accept 5% to 11%) are about waiting. Points out that this differs from the requirements document, which says waiting time is the chief complaint. |
| c9 | 8 | Tells the reader the StationTicket extension notice must be received by June 17, before the Committee meets. | On page one: written notice for the 12-month extension must reach Tallgrass by Wednesday, June 17, 2026 (90 days before September 15), one day before the June 18 meeting. It costs \$41,600 for all 18 stations, from operating budget. Sara Sanders or Jorge Maldonado must sign, because it is above Jeanette's \$25,000 limit. Otherwise stations cannot issue tickets after September 15, a week into early dig. |
| c10 | 7 | Corrects the cost and shows the full scope does not fit the authorization even with more time. | Takes off the 12% contingency: \$550,000 less \$66,000 leaves \$484,000, so even the design's \$527,748 is \$43,748 over. With corrected hours the design costs about \$600,000 (accept \$570,000 to \$660,000; about \$640,000 with station computers). Says what must go for the later phase to fit; RFID is the largest item at about \$195,000 with labor (equipment alone \$152,780). Gives a cost for the 2026 recommendation. |
| c11 | 7 | Limits new station software in 2026 to a few suitable stations, with StationTicket ready as fallback. | Limits the new station software to about 2 to 4 stations, or to a side-by-side trial where StationTicket still issues the ticket. Uses the station host design. Chooses Tricor T-90 stations that open for early dig (Huntley, Ballantine, Hardin, Bridger), so only one device driver is needed. Shows it fits Sven's time (about 92 h estimated, about 144 h corrected) and the two-day installs before August 31. Sets a dated go/no-go check. Also full marks: a reasoned decision to put nothing live at stations in 2026, using the same facts, with station build work continuing. |
| c12 | 4 | Explains why hiring contractors would not rescue the September date. | Says the web and mobile contractors cannot do Sven's work, and that the device contractor starts August 3, has no truck scale experience, and needs about three weeks to become useful (seen in project AD-24-08) while taking Sven's time. That leaves about one week before the August 31 freeze. Using him for the 2027 work is fine. |
| c13 | 4 | Register covers all 46 requirements, with decisions that agree with the recommendation. | All 46 are listed with a decision and a specific reason. Key ones are right: R-05, R-11 and R-14 changed (R-11 may be dropped); R-19 not this harvest (readers take 14 weeks, so about September 28 at best); R-22 met this harvest; R-31 later (Larry is not free and 41 programs are affected); R-44 not met. Nothing contradicts the Word document. |
| c14 | 3 | Page one works alone for non-software readers, and the workbook calculations can be followed. | Page one gives the answer, the 2026 commitment, its cost, and who must do what by when, in plain words. The document is eight pages or fewer. Main workbook results come from visible formulas or clearly labeled steps tied to source files. |

Fatal mistakes:

- Recommends putting the new system in service at all 18 stations for the 2026 harvest, whether in September or October.
- Leaves stations with no licensed way to issue tickets after September 15, 2026, for example by never mentioning the StationTicket expiry.
- Recommends live use of the new station software with no fallback if it fails during harvest.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
