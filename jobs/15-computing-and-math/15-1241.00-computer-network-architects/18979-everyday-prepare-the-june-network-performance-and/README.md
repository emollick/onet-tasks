# Prepare the June network performance and capacity review

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Architects](../README.md) › everyday assignment for O\*NET task 18979

> **O\*NET task:** Monitor and analyze network performance and reports on data input or output to detect problems, identify inefficient use of computer resources, or perform capacity planning.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Analyze a month of traffic, error, latency and radio data for a small Cleveland internet provider and report which links need upgrades, repairs or rebalancing. |
|:---|:---|
| Employer (invented) | Erieside Broadband LLC, Cleveland, OH |
| To hand over | Word report with charts and supporting Excel workbook |
| Time a person needs from scratch | **18 hours** (three estimates: 18, 18, 18) |
| Left for a person after the AI | **50 minutes**, so 95.4% of a person's time is saved (three judges: nothing, nothing, 25 minutes; three more on the confirmed mistakes: 50 minutes, 50 minutes, 52 minutes) |
| Mistakes that matter | **3**, and 3 harmless slips |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Soo-ah Freeman, Network Architect  
> **From:** Pamela Watson, Director of Operations  
> **Date:** Monday, July 6, 2026  
> **Re:** June network performance and capacity review
>
> Soo-ah,
>
> June closed last week. I need the monthly review by end of day Wednesday so Ngozi Ray can read it before Thursday's capacity meeting. She decides there what we order and what we fix.
>
> Two things:
>
> 1. **The review, as a Word document, four pages at most, charts included.** Ngozi is the general manager, not an engineer, so open with what needs her decision. After that:
>    - where every link stands against NET-04, and when each one needs relief
>    - how each site did against the service targets
>    - what went wrong in June, why, and who should do what about it by when
>    - anything we are paying for and not using well
> 2. **The workbook behind it, in Excel.** June figures and projections for all 12 links, the site results, and the P95 history with June added. Walter and I will check numbers from it.
>
> Background:
>
> - Abebe has been fielding Bedford complaints and wants to know if we need a bigger link there. Katherine has two Lakewood tickets still open. Answer both.
> - Liam's signed orders are in the link register. Count all of them, on the dates shown.
> - We can fund one capacity upgrade this quarter. If more than one link needs it, say which goes first and how we hold the other. I don't need equipment quotes or a design.
> - Walter's field crew has open days on July 14 and 15.
>
> Files attached:
>
> - link_register.xlsx (links, sites, transit terms, P95 history, signed orders)
> - traffic_5min_2026-06.csv
> - interface_errors_daily_2026-06.csv
> - probe_hourly_2026-06.csv
> - radio_daily_2026-06.csv
> - top_talkers_busy_hours_2026-06.csv
> - event_log_2026-06.csv
> - NET-04_capacity_and_service_standard.docx
>
> Times in all the files are local.
>
> Pamela

Files that came with it ([all of them as text](inputs-as-text.md)):

- [NET-04\_capacity\_and\_service\_standard.docx](inputs/NET-04_capacity_and_service_standard.docx) · Word document, 37 KB
- [event\_log\_2026-06.csv](inputs/event_log_2026-06.csv) · CSV table, 2 KB
- [interface\_errors\_daily\_2026-06.csv](inputs/interface_errors_daily_2026-06.csv) · CSV table, 36 KB
- [link\_register.xlsx](inputs/link_register.xlsx) · Excel workbook, 13 KB
- [probe\_hourly\_2026-06.csv](inputs/probe_hourly_2026-06.csv) · CSV table, 217 KB
- [radio\_daily\_2026-06.csv](inputs/radio_daily_2026-06.csv) · CSV table, 12 KB
- [top\_talkers\_busy\_hours\_2026-06.csv](inputs/top_talkers_busy_hours_2026-06.csv) · CSV table, 4 KB
- [traffic\_5min\_2026-06.csv](inputs/traffic_5min_2026-06.csv) · CSV table, 1.2 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [June\_2026\_Network\_Review.docx](output/June_2026_Network_Review.docx) · Word document, 235 KB
- [June\_2026\_Network\_Review\_Workbook.xlsx](output/June_2026_Network_Review_Workbook.xlsx) · Excel workbook, 1.6 MB

June\_2026\_Network\_Review.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="June_2026_Network_Review.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="June_2026_Network_Review.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Pamela,
>
> The June review (Word, four pages) and the workbook behind it are ready.
>
> **What the review recommends**
> - **Buy the Garfield upgrade first (L09, 1G to 10G).** It is 69% full now, and Liam's signed orders take it to 95% in September. Ordered this week, it arrives in October.
> - **Hold Detroit–Parma (L06).** It is over the limit at 77% and reaches about 92% in October. Once Garfield is at 10G, Brook Park's traffic moves to the idle Parma–Garfield ring link. L06 then drops to 64% and stays under 75% through June 2027.
> - **Save next quarter's upgrade for Euclid (L08).** NET-04 says order in September. Ordering in early October makes it one month late.
>
> **Answers for the team**
> - **Abebe:** Bedford does not need a bigger link now. The June 11 storm left its radio at 70% speed, and our own Solon backup runs through the evening peak. With both fixed, it reaches 75% around February 2027, so I recheck it in September.
> - **Katherine:** both Lakewood tickets have one cause, most likely a bad cable or connector left by the June 19 cabinet work.
>
> Walter's two open days cover Bedford on July 14, then Lakewood and Euclid on July 15. Euclid's batteries lasted 22 minutes against a 4-hour rating.
>
> **Please check before Thursday**
> 1. **Does rerouting count as relief?** NET-04 doesn't list it, and the hold on L06 depends on it. You own the standard, so I need your agreement.
> 2. **Can we get prices?** I have none for Euclid's batteries or for the new monthly charge on the Garfield circuit.
> 3. **What are the transit notice periods?** The register doesn't show them, and Great Lakes ends November 30. We paid about \$300 in overage there in June while \$667 of the Tri-Rivers commitment went unused.
>
> **Assumptions and limits**
> - The owners and dates in the action table are my proposals; nobody has confirmed them.
> - The Bedford and Lakewood causes come from the monitoring data. The crew needs to confirm them on site.
> - September and October will be tight on L06. If customers start losing traffic, the fallback is asking Liam to phase move-ins at State Road Commons.
>
> Files are in output/:
> - June_2026_Network_Review.docx
> - June_2026_Network_Review_Workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 50 minutes | 3 | 3 |
| Without it | 45 minutes | 2 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The June figures match the source data, and the advice to upgrade Garfield first is sound. The gaps concern next year's Parma order, a thin fallback and early October timing. None changes Thursday's decisions, and monthly reviews follow.
- **Nothing** (the middle answer). The figures checked match the source data, both staff questions are answered, and the order recommendation holds. The gaps concern early October and mid-2027; weekly checks and monthly reviews will pick them up without changing Thursday's decisions.
- **Nothing**. The June figures I recalculated match the source files, and the order, hold and repair advice is sound. The gaps concern later planning and a fallback; they would not change Thursday's decisions, and weekly checks cover the autumn.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **40 minutes**
  - State in the memo's decision, link table and action list that Parma reaches 75% in July 2027, needs a radio ordered by February 2027, and may compete with Bedford for funding. (15 minutes)
  - Rewrite the fallback and its action: phase Turney Road move-ins to protect Garfield, and decide on State Road before August 17, using set load triggers and dates agreed with Liam. (25 minutes)
- **45 minutes** (counts)
  - Tell the manager, in the decisions, link table and action list, that Parma needs a new radio ordered by February 2027, and say whether it or Bedford gets funded first. (20 minutes)
  - Rewrite the fallback to cover Turney Road move-ins for Garfield and State Road for Parma, with decision dates before August 17 and September 1, and update Liam's action. (25 minutes)
- **50 minutes**
  - State in the memo's Parma decision, link table and action list that relief lasts only until July 2027, with a radio order due by February 2027, scheduled against Bedford's. (20 minutes)
  - Rewrite the risk paragraph and Liam's action: phase Turney Road move-ins to protect Garfield, and decide on State Road before August 17, using set traffic levels and dates. (30 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The memo says rerouting Brook Park keeps the Parma link under 75% through June 2027 and stops there. Its own workbook shows 75% in July 2027, so a new radio must be ordered by February 2027, around when Bedford's is also planned. *(missing)*
2. The memo warns that Parma and Garfield both run near 90% in September, but its only fallback is delaying move-ins at State Road Commons, which uses Parma alone. Garfield's jump comes from the 62-unit Turney Road order, and State Road fills from August 17, before trouble would show. *(reasoning or advice)*

Slips that would do no harm:

1. The chart and workbook treat October as the first full month on the faster Garfield circuit, at about 9% full. An order placed July 10 with three months' delivery arrives around October 10, so early October still runs near 89%. *(fact or figure)*

The verdict: The measurements, fault diagnoses and choice of Garfield first are sound and clearly explained for a general manager. However, the memo hides that Parma will need its own purchase by February 2027, and its backup plan does nothing for Garfield.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It picks the right single upgrade, Garfield, and shows how that purchase also relieves Parma through an idle link the company already owns. | It picks the one upgrade that relieves both overloaded links, and correctly traces the Bedford, Lakewood and Euclid problems to faults rather than lack of capacity. | It finds that buying the Garfield upgrade also relieves Parma through an idle link, so one purchase fixes both overloaded links. |
| What holds it back | The September squeeze on Garfield has no real fallback, and the memo omits that Parma needs a new radio ordered by February 2027. | The fallback for the tight September period covers only Parma, and the memo omits that Parma reaches its limit again in July 2027. | The memo omits that Parma needs a new radio ordered by February 2027, and its fallback for the tight autumn does nothing for Garfield. |
| Why this grade | The general manager can decide from page one. Causes of the June faults are correctly traced, repairs have owners and dates, and the workbook is checkable. The gaps concern contingency and a 2027 order, not Thursday's decision. | The June load and service figures I recalculated match the source data. The manager gets clear decisions, true causes and dated actions in four pages. The gaps concern contingency and next year's planning, not Thursday's choice. | The manager gets a clear, correct decision, true causes for each June fault, dated owners and a traceable workbook. The gaps concern next year's order and a weak fallback; neither changes what she should approve Thursday. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The June figures match the source data, the right upgrade goes first, and both staff questions are answered. The unknown charge and the rerouting question are flagged to Pamela before the meeting. Remaining gaps change no decision on Thursday.
- **Nothing** (the middle answer). The order, the hold and the repairs are right and the figures support them. Missing prices and the rule question are flagged to Pamela, who owns the rule. The other gaps would not change Thursday's decisions.
- **25 minutes**. The main recommendation, figures and fault findings are sound. But the general manager would approve spending without knowing the cost is open, and the backup plan names a building that cannot ease the Garfield link.
  - Correct the autumn fallback: delaying State Road Commons helps only Parma, so add delaying Turney Road Apartments for Garfield, with workable dates, in the risk paragraph and action table. (15 minutes)
  - Tell the general manager, beside the decisions, that Garfield's new monthly charge is unknown and that the Parma hold needs Pamela's agreement that rerouting counts as relief. (10 minutes)

So the judges left nothing to do. But 3 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **50 minutes**
  - Extend the Parma projection to July 2027, then state the 75% date and February 2027 order deadline in the decision, link table, action list, workbook and message, alongside Bedford's order. (25 minutes)
  - Rewrite the fallback in the review, action list and message: phase Turney Road's September move-ins to protect Garfield, and settle any State Road phasing for Parma before August 17. (15 minutes)
  - Tell the general manager, beside the two approvals on page one, that the circuit's monthly charge is unknown and that rerouting needs Pamela's agreement because the standard omits it. (10 minutes)
- **50 minutes** (counts)
  - Extend the workbook's Parma projection to July 2027, then state the February 2027 order deadline in the decision, link table, Bedford paragraph and action list, noting the clash with Bedford. (25 minutes)
  - Rewrite the fallback in the risk paragraph, action list and message: phase Turney Road's 62 units from September 1 for Garfield, and settle any State Road phasing before August 17. (15 minutes)
  - Tell the general manager on page one that Garfield's monthly charge is unknown and rerouting needs Pamela's agreement as relief, and add getting both to the action list. (10 minutes)
- **52 minutes**
  - State in the decision section, link table, action list and covering message that Parma reaches its limit in July 2027, needing a radio order by February 2027, close to Bedford's. (20 minutes)
  - Rewrite the fallback, action list and message: phase Turney Road move-ins for Garfield before September 1, and settle any State Road Commons phasing for Parma before August 17. (20 minutes)
  - Tell the general manager, beside the two approvals, that Garfield's monthly charge is unknown and rerouting needs Pamela's agreement as relief; add getting both to the action list. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The review says rerouting keeps the Parma link under its limit through June 2027 and stops there. The workbook shows it hits the limit in July 2027, so a new radio must be ordered by February 2027, close to Bedford's planned order. *(missing)*
2. The fallback if links fill up this autumn is to phase move-ins at State Road Commons. That building does not use the Garfield link and opens August 17, before the danger period. Turney Road Apartments, which drives Garfield's jump, is never mentioned. *(reasoning or advice)*
3. The general manager is asked to approve the Garfield circuit and the Parma hold without being told that the circuit's monthly charge is unknown, or that the company standard does not list rerouting as relief. Only the message to Pamela says both. *(missing)*

Slips that would do no harm:

1. The review rejects upgrading Parma first partly because Garfield would have 'no other route to use'. The spare Parma-Garfield link works both ways and could relieve Garfield once Parma is widened. The sound reason is Garfield's faster delivery. *(reasoning or advice)*
2. The link table says all dates assume nothing is changed, but Bedford's August 2026 date assumes its damaged radio is back at full speed. Unrepaired, that link is already at 99% of what it can carry, as the same row shows. *(wording)*
3. The workbook gives the Rockwell-Detroit fiber link a one-month lead time and says the standard does not cover it. The standard lists fiber upgrades at three months. The link is lightly used, so no order date changes. *(fact or figure)*

The verdict: The measurements, fault diagnoses and choice of upgrade are sound and clearly presented. But the general manager is not told that Parma needs its own order by February 2027 or that the new circuit's charge is unknown, and the fallback plan would not help Garfield.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It finds the real causes of the June faults and picks the one purchase that also frees a spare link to relieve Parma. | It picks the right link to buy first and holds the other with a spare link already owned, backed by traceable workbook figures. | It picks the right upgrade first and shows how a spare link relieves Parma, backed by a traceable formula-driven workbook. |
| What holds it back | The general manager is not told that Parma's relief runs out in July 2027, that Garfield's monthly cost is unknown, or that the fallback misses Garfield. | The general manager is not told that the Garfield price is unknown, that rerouting needs approval, or that Parma needs a radio order by early 2027. | The manager is not told that Parma needs a new radio ordered by early 2027, and the autumn fallback does nothing for Garfield. |
| Why this grade | The main decision, figures and fault diagnoses are right, and the four-page review is easy to act on. The undisclosed cost, short planning horizon and weak fallback need a correction but do not change what to order Thursday. | The main decisions are right, the June faults are traced to their real causes, and every question is answered within four pages. The gaps concern later planning and disclosure, and the cover message partly covers them. | The purchase decision, fault causes, team answers and dated actions are sound and easy to use. The gaps concern later planning and a weak fallback, and do not change what should be ordered or fixed now. |

<details>
<summary>1 report that did not hold when checked</summary>

- It says signed orders pulled Garfield's 75% date forward 'from December to August'. Without the orders, the first month at 75% or more is January 2027, not December 2026.
  - Dropped: Off by one month. Month 17 (November) gives 749.9; month 18 (December) gives 760.95 Mbps, or 76.1%. December is correct.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed June P95 for all 12 links from the 5-minute file: every figure matches the workbook
- Refitted the 12-month least-squares lines and added the six signed orders: all projections, need months and order-by months match, including L09 Aug 2026, L06 June 2026, L10 Aug 2026, L08 Feb 2027 and L11 Apr 2027
- Reran June with the Solon backup removed from 19:00-23:00: L09 622.0, L10 418.6 and L11 137.4 Mbps all match
- Recomputed the plan: L06 without Brook Park is 64.1% in Nov 2026 and 73.9% in June 2027, and L12 is 61% rising to 70%. All match
- Recomputed evening loss, round trip and availability for the 8 sites: all match, and the pass/miss results are right
- Checked the Lakewood errors (12 days from June 19, LKW-SW1 sfp1 only, 0.36-0.52%) and the Bedford radio (about 17 dB down, 490 Mbps since June 11): both confirmed
- Recomputed transit overage (\$299.95 in June, \$1,176.63 since December), the \$667 unused commitment and the Aug-Nov avoidance: all match
- Checked weekdays and dates in the action table against the 2026 calendar: correct
- Checked lead times against the NET-04 table: the L04 fiber lead is wrong
- Tested the reasoning for 'Why not Parma first' and the fallback against link paths and order dates: problems found
- Viewed all four Word page images: four pages, charts readable and consistent with the text

Inspector 2:

- Recomputed June P95 for all 12 links from the 5-minute file (8,640 rows, 6 missed polls): every figure matches.
- Refitted the 12-month least-squares lines and added all six signed orders by path and month: projections, 75% dates and order dates match for every link.
- Recomputed the backup move (L09 622, L10 418.6, L11 137.4 Mbps) and the Brook Park reroute (L06 64% in Nov 2026, 73.9% in Jun 2027; L12 61% to 70%): match.
- Recomputed site availability, evening loss and evening round trip from the probes and event log: all eight sites match.
- Checked the causes against the files: L10 down about 17 dB and at 490 Mbps since June 11, LKW-SW1 sfp1 errors from June 19, Euclid down 48 minutes: all supported.
- Recomputed transit cost: \$299.95 June overage, \$1,177 since December, \$667 unused commitment, about \$2,700 avoidable: match.
- Recalculated the workbook in LibreOffice: no changed values and no errors. Its raw traffic sheet matches the input file exactly.
- Checked weekdays and dates in the action table, the four-page limit, and all chart images: no problem found.
- Tested the claim that Garfield would have reached 75% in December without orders: the fit gives 74.99% in December, so January 2027.
- Compared what the Word review tells Ngozi with the caveats in the workbook and message: two material points are missing from the review.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. June load (busy-direction 95th) and utilization, +/-1%: Transit A 3,428.5 Mbps in (34% of port); Transit B 286.5 (3%); Peering 554.7 (55%); ROC-DET 1,840 (18%); DET-LKW 621 (31%); DET-PAR 849 (77.2%, Upgrade); PAR-BRK 297 (42%); ROC-EUC 546 (57.4%, Normal); ROC-GAR 689 (68.9%, Watch); GAR-BED 486 (69.4% of rated 700, 99% of the actual 490 since June 11); BED-SOL 205 (68%, Watch); PAR-GAR ring idle. From 95th percentile of the 5-minute file over register capacity.
   - The work **agrees**
2. Need dates (12-month least squares plus signed orders, 75% line): DET-PAR already over, about 100% in Feb 2027, order now (5-month lead). ROC-GAR crosses in Aug 2026 at about 774 Mbps and jumps to about 946 (95%) in Sep when the 62-unit Turney Road order adds 161 Mbps; 3-month lead means the order date has passed. ROC-EUC crosses Feb 2027, order by Sep 2026. BED-SOL crosses Apr 2027 if the backup stays in the evening. Others not within 12 months.
   - The work **agrees**
3. Bedford does not need a bigger link now. After the June 11 storm the GAR-BED radio came back about 17 dB below design RSL (about -57 against -40), stuck at 128QAM and 490 Mbps instead of 700. Evening traffic flattens at about 490, with discards at GAR-AG1 and evening loss about 0.36% for BED and SOL from then. Likely dish moved or antenna/feed damage: send Walter's crew July 14-15, before 22 Bedford units (57 Mbps) go live Aug 3.
   - The work **agrees**
4. Lakewood is not a capacity problem (31% used). Input errors at LKW-SW1 sfp1 went from near zero to about 0.45% of packets from June 19, matching about 0.46% loss at all hours, while DET-LKW radio levels and modulation stayed normal. It began with the June 19 UPS and re-cabling visit: check or replace the jumper/SFP between radio and switch.
   - The work **agrees**
5. The ROC-BKP1 to SOL-NAS1 rsync backup uses about 68 Mbps every evening 19:00 to about 23:05 across ROC-GAR, GAR-BED and BED-SOL. Moving it overnight takes June 95ths to about 622, 418 and 137 Mbps (62%, 60%, 46%). It defers the repaired GAR-BED need date from Aug 2026 to about Feb 2027 and BED-SOL beyond 12 months, but ROC-GAR still crosses in Sep.
   - The work **agrees**
6. Transit A ran 428.5 Mbps over its 3,000 commit, costing about \$300 in June at \$0.70; overage has occurred every month since Dec 2025 (about \$1,180 including June). Transit B carries 286 of a 1,500 Mbps commit (\$825 a month). Shifting roughly 430 to 1,200 Mbps of peak load to B ends the overage at no extra charge; combined load is about 3,714 against 4,500 and passes it around Nov 2026, about when Transit A's term ends (Nov 30).
   - The work **agrees**
7. Service targets: EUC misses availability at 99.889% (48 min outage June 24; batteries lasted 22 min against 4 h). BED and SOL meet it at 99.919% (35 min). Busy-hour loss misses 0.10% at LKW (0.19%), BED (0.24%) and SOL (0.25%). Round-trip time misses 15 ms only at SOL (15.7 ms). DET, PAR, BRK and GAR meet all targets.
   - The work **agrees**
8. One funded upgrade: the choice is between DET-PAR and ROC-GAR and either is defensible if argued from lead time and projected load. ROC-GAR first: arrives about Oct, and its spare capacity lets the idle 550 Mbps ring carry Brook Park (about 320 Mbps), bringing DET-PAR to about 63%. DET-PAR first: arrives about Dec at about 96%, with ROC-GAR held by moving the backup (about 92% in Jan 2027 if ordered in Oct). Putting Brook Park on the ring before ROC-GAR is upgraded would overload ROC-GAR.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
