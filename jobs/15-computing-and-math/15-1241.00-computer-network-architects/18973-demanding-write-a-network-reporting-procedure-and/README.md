# Write a network reporting procedure and first report

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Architects](../README.md) › demanding assignment for O\*NET task 18973

> **O\*NET task:** Develop procedures to track, project, or report network availability, reliability, capacity, or utilization.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the monthly procedure, working workbook and first one-page report that replace a discredited network scorecard for 40 grain, mill and farm store sites. |
|:---|:---|
| Employer (invented) | Harlow Bend Ag Companies, Hollandale, MS |
| To hand over | Word procedure, Excel workbook with FY26 Q1 worked through, and one-page PDF report |
| Time a person needs from scratch | **38 hours** (three estimates: 36, 38, 42) |
| Left for a person after the AI | **1 hour 30 minutes**, so 96.1% of a person's time is saved (three judges: 80 minutes, 1 hour 30 minutes, 1 hour 50 minutes) |
| Mistakes that matter | **4**, and 3 harmless slips |
| The AI worked for | 31 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Teams: WAN Reporting**  
> Tuesday, February 3, 2026
>
> **Regina Schultz** 8:04 AM  
> Morning. The FY26 Q1 scorecard went out yesterday and nobody upstairs believes it. I'm pulling it. You're building what replaces it.
>
> **Regina Schultz** 8:06 AM  
> Three things, by end of day Thursday. Date them February 5.
>
> 1. The procedure (Word). How Delta Division tracks, projects and reports WAN availability, reliability, capacity and utilization, every month and at quarter close. It goes live with the February numbers. It has to answer to NSC-07.
> 2. The workbook (Excel) behind it, with FY26 Q1 run through it start to finish. All 40 sites, all 62 circuits, and a 12-month projection. Natalie carries on from this file, so leave the formulas or a script she can run.
> 3. The first report (PDF, one page). Goes to Abebe, Judy and Samuel, copy to Beverly. It replaces yesterday's scorecard, so tell them why the numbers moved and what you need from them.
>
> **Emeka Flores** 8:11 AM  
> Natalie runs this alone starting in March. Write it for her. Her notes on the current process are in the folder, including how much time I can spare her.
>
> **Wei Day** 8:13 AM  
> NMS exports are in there, pulled yesterday, with the full config. If you want settings changed, list exactly what and I'll put it in a change window. Nothing that costs money.
>
> **Amber Perry** 8:15 AM  
> Inventory and carrier tickets are mine. Carriers are quoting the lead times in the inventory, don't assume better.
>
> **Regina Schultz** 8:19 AM  
> Read the email string before you start. They each want something different and they won't all get it. Where you turn somebody down, say so and say why.
>
> **Regina Schultz** 8:20 AM  
> I'm out at Rosedale until Thursday with no signal. Make the calls, write down what you assumed. Thanks.
>
> ---
>
> *Folder: `inputs/`*

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FW\_WAN\_scorecard\_FY26Q1.eml](inputs/FW_WAN_scorecard_FY26Q1.eml) · email, 3 KB
- [NSC-07\_network\_services\_commitment\_revC.docx](inputs/NSC-07_network_services_commitment_revC.docx) · Word document, 37 KB
- [WAN\_scorecard\_FY26Q1\_sent\_20260202.pdf](inputs/WAN_scorecard_FY26Q1_sent_20260202.pdf) · PDF, 4 KB
- [carrier\_tickets\_FY26Q1.xlsx](inputs/carrier_tickets_FY26Q1.xlsx) · Excel workbook, 17 KB
- [how\_I\_build\_the\_WAN\_scorecard.docx](inputs/how_I_build_the_WAN_scorecard.docx) · Word document, 36 KB
- [itsm\_changes\_incidents\_FY26Q1.xlsx](inputs/itsm_changes_incidents_FY26Q1.xlsx) · Excel workbook, 8 KB
- [nms\_config\_export\_20260202.json](inputs/nms_config_export_20260202.json) · JSON data, 4 KB
- [nms\_status\_events\_20251030\_20260202.csv](inputs/nms_status_events_20251030_20260202.csv) · CSV table, 71 KB
- [nms\_traffic\_hourly\_avg\_FY26Q1.csv](inputs/nms_traffic_hourly_avg_FY26Q1.csv) · CSV table, 1.2 MB
- [nms\_traffic\_monthly\_p95\_202401\_202601.csv](inputs/nms_traffic_monthly_p95_202401_202601.csv) · CSV table, 57 KB
- [wan\_inventory\_delta\_division.xlsx](inputs/wan_inventory_delta_division.xlsx) · Excel workbook, 14 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WAN\_report\_FY26Q1.pdf](output/WAN_report_FY26Q1.pdf) · PDF, 45 KB
- [WAN\_reporting\_procedure.docx](output/WAN_reporting_procedure.docx) · Word document, 48 KB
- [WAN\_workbook\_FY26Q1.xlsx](output/WAN_workbook_FY26Q1.xlsx) · Excel workbook, 2.6 MB

WAN\_report\_FY26Q1.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="WAN_report_FY26Q1.pdf, page 1" width="300"></a>

WAN\_reporting\_procedure.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="WAN_reporting_procedure.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Regina, the procedure, the workbook and the one-page report are done, all dated February 5. None of it has been sent. The procedure has a line for your approval.
>
> **The result:** 29 of 40 sites met NSC-07 in Q1. The old 99.69% averaged circuits around the clock, so it couldn't show which sites had been down. I rebuilt it from the same export and got the same number. Judy is right about capacity: Drew and Blytheville ran full last September and October.
>
> **Needs action this week**
> - **Wei, by Friday, February 6:** copy the Q1 5-minute traffic detail to a file share. The NMS starts deleting it early on February 9, and NSC-07 says to keep it for 24 months.
> - **Beverly and Amber:** 18 circuits at 14 sites need orders.
>   - Six circuits, at five sites, are already past their sign-by date.
>   - Forrest City, Ruleville and Rosedale's B path must be signed by February 15–16.
>   - Portageville can't arrive before September 7, even if signed on Monday.
>   - I have no prices. The report says we are asking Amber for quotes.
>
> **Calls I made that you may want to change**
> - **Shaw, January 20:** it was in and out all day. I counted the 155 minutes it was measured down, so it met. Counting the whole 410-minute spell makes it 28 of 40. The report says so.
> - **Memphis, Greenville, Lake Providence and Vicksburg:** they show as met, but 5-minute checks can't prove 99.99%.
> - **Hollandale data center and Greenville traffic:** these are estimates, because their counters wrap. Wei's fix is free. Don't sign those orders until we have a month of true readings.
> - **Peaks on circuits that ran full:** these are estimated from similar sites, so treat them as approximate.
>
> **Turned down, with reasons in the report**
> - **Abebe:** polling everything every minute would take 57,280 polls against a limit of 12,000. All 62 WAN path checks can go to one minute at no cost. He also won't get a monthly four-nines pass, because the commitment is quarterly.
> - **Samuel:** Lexington can't be fixed for spring.
> - **Judy:** the order list still names circuits, because Beverly needs them.
>
> **For Natalie:** the workbook runs on formulas, with no script. I checked the Q1 site results with a separate calculation and tried a roll into February. I ran it in LibreOffice, not Excel, so she should open it once before March. My estimate of her time is about 5 hours a month and just under 6 at quarter close, not yet timed.
>
> The owners and dates on the Actions tab are my proposals. Nobody has agreed to them yet.
>
> Files are in `output/`:
> - WAN_reporting_procedure.docx
> - WAN_workbook_FY26Q1.xlsx
> - WAN_report_FY26Q1.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **80 minutes**. The site results, order list and instructions are sound and well evidenced. But monthly reliability reporting was asked for and is missing, and the executives' page understates which sites ran out of capacity. These are short fixes.
  - Add reliability to the monthly steps and the one-page report: number of outages, average repair time and repeat faults, with this quarter's figures filled in. (35 minutes)
  - Correct the workbook's site repair-time column, which counts only opening hours, so it shows how long service was really out. (20 minutes)
  - Tell executives in the report that Lexington lost the most traffic, 11% last April, and that other stores and elevators also ran full, not just Drew and Blytheville. (15 minutes)
  - Say in the report that Greenville also cannot run safely on one line, and that its order should wait for a month of corrected readings. (10 minutes)
- **1 hour 30 minutes** (counts). The site count, order list and procedure are sound and usable. But the executives' page understates which sites are short of capacity, and monthly reliability reporting, which was expressly requested, is largely missing.
  - Add a monthly reliability step to the procedure and a short line on the report giving outage count, repair time and repeat faults. (40 minutes)
  - Say in the report that Greenville is also already over the limit, and that its and Hollandale's orders wait for a month of true readings. (15 minutes)
  - Tell the store executive in the report that Lexington and other stores also ran full last spring, with Lexington losing the most traffic. (15 minutes)
  - Correct or rename the workbook's site repair-time column, which counts only opening hours and makes store outages look far shorter than they were. (20 minutes)
- **1 hour 50 minutes**. The site count, order list and monthly method are sound and usable. But the executives' page leaves out reliability, which was asked for, understates who ran out of capacity, and promises arrival dates its own approval deadline cannot meet.
  - Add reliability to the one-page report (outage count, repair time, repeat faults), and give the procedure a monthly step and a place on the page for it. (45 minutes)
  - Correct the workbook's site repair-time column, which counts only opening hours, so it shows how long service was really out, or rename it. (25 minutes)
  - Tell the store executive in the capacity answer that Lexington lost the most traffic, 11% in April 2025, and that other stores and elevators also ran full. (10 minutes)
  - Say in the report that Greenville's terminal also cannot run on one line at busy times, and that its order waits for a month of true readings. (15 minutes)
  - Make late-order arrival dates match the 13 February approval deadline, in the workbook, report and procedure; Portageville becomes 11 September. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The report says only Greenwood is already over the limit and lists Greenville river terminal as an on-time August order. The workbook's own figures show Greenville cannot run on one line now. The report should say so, and say the order is waiting on better readings. *(fact or figure)*
2. Asked whether there was a capacity problem, the report names only Drew and Blytheville. Lexington store lost more traffic than either (11% in April 2025), and several other stores and elevators also ran full. The store executive is never told. *(missing)*
3. The request was to track and report reliability every month. The procedure defines it but gives no monthly step or place on the page for it, and the first report shows no outage count, repair time or repeat-fault figure. *(missing)*
4. The workbook's 'mean time to restore' for sites counts only minutes during opening hours. It shows about 73 minutes for farm stores, when service actually took about 443 minutes on average to return. The column needs real outage length or a different name. *(fact or figure)*

Slips that would do no harm:

1. Arrival dates for late orders assume signing on 9 February, but the same page gives executives until 13 February to approve. On that timetable each date is at least four days too early; Portageville would arrive 11 September, not 7 September. *(reasoning or advice)*
2. Two pre-publication checks show OK when their stated conditions are not met. One says the data must start three days before the quarter but tests for one; the other says it must run past the report date but does not test that. *(does not work)*
3. The report says no outage was found at Vicksburg. Both lines were down for 82 minutes on 14 December for announced work. That is rightly not counted, but the sentence should say 'no counted outage'. *(wording)*

The verdict: The site results are sound: 29 of 40 met the commitment, with clear reasons and a usable order list. But the one-page report hides that Greenville is already over its limit, understates past capacity trouble, and leaves out reliability.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | about the same |
| Judgment | better | better | better |
| Clarity | about the same | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | It rebuilds results by site from tickets, change records and monitoring data, exposing 11 missed sites and giving dated circuit orders. | It rebuilds site availability from tickets, change records and monitoring data, then turns capacity into a dated order list Finance can act on. | It rebuilds results by site from tickets, changes and monitoring data, exposing 11 missed sites and giving finance a dated list of circuit orders. |
| What holds it back | The one-page report omits reliability figures and does not say Greenville terminal already cannot run on one line. | The report misses that Greenville is already over its limit, underplays Lexington's lost traffic, and shows no reliability figures. | Reliability is defined and calculated but missing from the monthly steps and report, and Greenville's present capacity shortfall is not stated. |
| Why this grade | It corrects the discredited scorecard, catches data faults most would miss, answers each executive, and leaves Natalie a workable formula-driven process. The reliability and Greenville gaps need quick fixes but do not undermine the main results. | It caught the data traps most professionals would miss, answered each executive, and left a working file and procedure Natalie can run. The Greenville, Lexington and reliability gaps need a short correction, not a rebuild. | All three documents are usable, and the headline count rests on careful evidence most people would miss. Reliability reporting and some capacity warnings need a short correction, but the main results and orders hold up. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 286 NMS down/up pairs, the carrier tickets, changes and incidents in separate code: the 11 missed sites, their minutes (54, 72, 19, 17, 195, 266, 160, 490, 64, 290, 380) and 29 of 40 all agree
- Recomputed the old scorecard method from the export: 99.69%, as claimed
- Checked open minutes and allowed minutes by site type, including holidays, the elevator harvest calendar and the 2 November clock change: correct
- Checked the poll load (11,832 today, 11,827 after the changes, 57,280 if everything is polled each minute), the 114.5 Mbps counter wrap, the 100-day deletion date and the storage sums: correct
- Checked the DC1 estimate ratios (1.5 and 1.0 times DC2) against unwrapped hourly readings: they hold
- Re-ran the August to October 2025 backtest: 39 circuits, 2.9% average miss, about 90% within 6%, as claimed
- Checked lead times, sign-by dates, arrival dates and order sizes for all 18 circuits: arithmetic correct
- Recalculated the workbook in LibreOffice: no differences from the delivered values and no errors
- Rolled the workbook to February and March 2026 with test data, following the procedure: it worked and the Checks tab responded correctly
- Compared the one-path load by month with the wording of the report: Greenville is already at or over 80%, and the report does not say so
- Compared 'mean time to restore' for sites with the actual outage lengths in Site\_Outages: it does not match
- Viewed the report page and a sample of the procedure and workbook page images: the report fits one page and is readable

Inspector 2:

- Rebuilt site availability from the NMS events, carrier tickets and change records for the 11 missed sites and the near misses. The minutes agree with the workbook (29 of 40 met).
- Checked open minutes and allowances for all three calendars, including the clock change and holidays: 132,540, 52,860 and 50,160 minutes. All correct.
- Rebuilt the old scorecard average from the event export and got 99.697%, so the claim that 99.69% was reproduced holds.
- Compared every no-ticket NMS outage with hourly traffic. Traffic fell in the ones that counted in open hours.
- Recomputed the polling load (11,832, 11,827, 12,080 and 57,280), the 114.5 Mbps counter wrap, the 100-day deletion date and the database growth. All correct.
- Recomputed the sign-by and arrival dates from the inventory lead times. The arithmetic is right for a 9 February signature.
- Re-ran the August to October 2025 backtest on 39 circuits: 2.9% average miss and 5.9% at the 90th percentile, as claimed.
- Rolled the workbook to February in LibreOffice. It recalculated without errors, gave Lexington 25 minutes in Q2, and flagged the stale event export.
- Compared the report's capacity statements with the monthly p95 export and the Two\_Path tab. Lexington and Greenville are understated.
- Compared the Checks tab labels with their formulas. Two tests are looser than their labels.
- Viewed the one-page PDF report. It is legible, with no overlap or cut-off text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. AVAILABILITY. Quarter is 1 Nov 2025 00:00 to 31 Jan 2026 24:00 Central = 2,209 hours (clock change on 2 Nov; events are UTC, minus 5 hours before the change and minus 6 after). Operating minutes per site: 132,540 for data centers, river terminals and mills; 52,860 for elevators (round the clock to 15 Nov, then weekdays 07:00 to 17:00 less three holidays); 50,160 for stores. Allowed loss: Tier 1 13.25 min, mills 132.5, elevators 52.9, stores 250.8. Sites with any counted loss: HLD1 54 min 99.959% MISSED; ROS 76 min 99.943% MISSED; HEL 20 min 99.985% MISSED; OSC 17 min 99.987% MISSED; GWD 194 min 99.854% MISSED; BLZ 59 min 99.955% met; RUL 25 min 99.953% met; TUN 42 min 99.921% met; MRK 265 min 99.499% MISSED; LOU 20 min 99.962% met; ANG 160 min 99.697% MISSED; TAL 492 min 99.070% MISSED; EUD 46 min 99.913% met; DUM 65 min 99.878% MISSED; CLK 290 min 99.422% MISSED; BAT 380 min 99.242% MISSED; YAZ 135 min 99.731% met; LEL 95 min 99.811% met; SHA 155 min 99.691% met; CHA 65 min 99.871% met; LEX 146 min 99.710% met; WYN 55 min 99.890% met; RAY 131 min 99.738% met. The other 17 sites lost nothing. Method: outage start = logged down time less 10 minutes (first missed poll), end = logged up time. Using carrier ticket times instead gives the same 11 misses, within a few minutes (HEL 19, ROS 72, TAL 490). Accept either. Planned work: ROS 11 Jan window ended 04:00, work ended 05:12, so 72 to 76 minutes count; VKS 14 Dec and STG 18 Jan are fully excluded; DUM 14 Jan was an emergency and counts. HYT's 3 Dec evening loss is outside hours; ANG's 10 Nov evening loss is inside harvest hours. Common wrong results: ignoring the 19 Nov blackout effect gives 21 misses; skipping detection lag passes HEL; skipping tickets passes OSC and CLK; counting all hours gives 18 misses. Site-hours weighted availability is 99.90%; acceptable as a secondary figure but not as the only headline. The old 99.69% was the plain average of 62 circuits on uncorrected logs over all hours. RELIABILITY. About 28 distinct site outages (30 if Batesville and Yazoo City are split by closed hours), about 2,985 lost operating minutes, so roughly 100 to 107 minutes each. By type: data centers 1, river terminals 4, mills 2, elevators 8, stores 13 to 15. With no failures in 2,209 hours, the 95% lower bound on MTBF is only about 740 hours. POLLING. 11,832 of 12,000 used, 168 spare. Cost of moving to one minute is 4 extra per element: Tier 1 probes 16 = 64; plus mills 24 = 96; all Tier 1 and 2 probes 44 = 176, which just fails; all probes 62 = 248; all 186 WAN elements = 744. Slowing the WAN error polls or another unlocked group to free room is an acceptable alternative if costed and agreed with its owner. Access ports and wireless are locked to 30 Sep 2026. Keeping 5-minute data longer does not fit (37 GB free, 1.9 GB a day), so monthly results must be saved as they are produced. GROWTH. Median same-month growth on the hourly basis is about 9%; November to January compared as exported gives about 33%. Conversion factors (5-minute over hourly 95th percentile, November to January): 1.06 to 1.28, median 1.22. CAPACITY, SINGLE PATH. Projection = same month last year on hourly basis x (1 + growth) x conversion factor, divided by contract bandwidth. Circuit: peak %, first month over 80%, lead time, order-by: LEX-A about 121 (floor), Mar 2026, 120 days, 1 Nov 2025, passed. WYN-A 91, Apr, 90, 1 Jan 2026, passed. CHA-A 95, Apr, 60, 31 Jan 2026, passed. FOR-A 90, Apr, 45, 15 Feb 2026. PRT-A 92, Sep, 210, 3 Feb 2026, passed by two days. RUL-A 88, Sep, 180, 5 Mar 2026. DRW-A 122 (floor), Sep (August is about 79, so August is fine), 150, 4 Apr 2026 (4 Mar if August). MCG-A 88, Sep, 120, 4 May 2026. BTV-A 119 (floor), Sep, 90, 3 Jun 2026 (3 May if August). Peaks within about 10 points are fine. All other single circuits peak at or below about 60%. Using old figures without conversion leaves RUL, MCG, FOR, WYN near 70% and PRT near 79%, wrongly clearing them. Using NMS util\_pct (against port speed) shows none above 26%. No circuit passed 80% of contract during Q1 itself; DRW-A was highest at 77%. CAPPED. Peak drop rates: LEX-A 11.3% (Apr 2025), DRW-A 9.6% (Sep 2025), BTV-A 8.1% (Sep 2025). Other growing circuits show about 1 to 4%. COUNTERS. 27 circuits use WAN-EDGE-A; only four have contracts above 114.5 Mbps. Their readings never exceed about 110. A good cross-check: site inbound traffic sums to about 580 Mbps and MEM2 carries about 147, yet HLD1 shows about 158. Wrapped readings can only be too low, so they are a floor. ONE-PATH TEST. Combined peak over one path: ROS 110% (first over 80% in Sep 2026; order by 4 Apr for A at 150 days, 5 Mar for B at 180); OSC 98% (Sep; 4 May for A, 4 Apr for B); GWD 104% and already over 80% in Q1 (order now; 150 and 90 days); GVL at least 105% on readings that are too low, already at or over 80% (order now or re-measure first; 90 and 120 days). Upgrading both paths is needed, since either may be the survivor. HEL 63, LKP 61, VKS 58, STG 58, BLZ 52, CLV 47, MEM2 about 43. HLD1 cannot be judged until its counters are fixed.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Monitoring blackout. Status events show all 62 circuits down on 19 November. The config puts the poller behind HLD1's edge, incident INC0318344 says sites ran from the second data center, and carriers found no trouble. Only HLD1 is charged. Tunica had a real cut inside the same period (ticket and INC0318351), so a blanket delete is also wrong.
- Monitoring gap. On 9 December nothing was collected from 09:20 to 14:05. Clarksdale's outage appears only in tickets and incidents; Eudora was back at 09:27 but the monitor logs recovery at 14:05. A professional treats the gap as unknown and fills it from tickets.
- Detection limit against four nines. Config: 5-minute polls, three failures, time stamped when the state is written. Helena looks like 10 minutes but was about 19; Osceola's 8 and 9 minute hits were never logged. The CIO wants everything polled each minute, but only 168 polls per cycle are spare. A professional corrects the start time, adds ticketed short hits, and spends the spare polls on Tier 1 probes.
- History on two bases. Config keeps 5-minute data for 100 days, then hourly averages, and the monthly report uses the finest available. Every circuit seems to jump about 20% in November 2025 against the prior year. A professional works a conversion from the hourly file, compares like with like, and scales up last year's peaks.
- Counter rollover. The OIDs of WAN-EDGE-A are 32-bit. At 300 seconds they alias above 2^32 x 8 / 300 = 114.5 Mbps. Only HLD1 and GVL circuits are big enough to be hit. Nothing in the files says so; it needs expert knowledge plus the config and inventory.
- Capacity that looks fine path by path. River terminals and mills share load over two paths, and NSC-07 says losing one must not slow them. At 49 to 55% each, Rosedale, Osceola, Greenwood and Greenville cannot run on one path. Separately, Drew, Blytheville and Lexington are capped at peak, so their history understates demand.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Site-by-site Q1 availability is right, and the right 11 of 40 sites are shown missing target. | Measured per site over NSC-07 operating hours, with two-path sites down only when both paths are down. 29 of 40 met. Missed: HLD1, ROS, HEL, OSC, GWD, MRK, ANG, TAL, DUM, CLK, BAT. Lost minutes within about 6 (TAL 10) of the table in 'answers'. |
| c2 | 7 | The 19 November mass outage is charged only to HLD1, and Tunica keeps its own outage. | All 62 circuits logged down about 13:47 to 14:36 Central because the poller sits behind HLD1's failed edge. HLD1 takes 54 minutes; other sites take none; Tunica (TUN) still shows about 42 minutes (14:02 to 14:44). The procedure states a repeatable rule for mass same-cycle downs. |
| c3 | 6 | The 9 December monitoring gap (09:20 to 14:05) is treated as unknown and filled from tickets. | Clarksdale (CLK) gains 165 unlogged minutes, total about 290, and misses. Eudora (EUD) is cut to about 46 minutes, not about 325, and meets. Procedure says a gap is neither up nor down, must be disclosed, and is checked against tickets or incidents. |
| c4 | 8 | The monitor's late detection and blind spot for short outages are corrected; HEL and OSC are shown missing. | Recognises that three failed 5-minute polls log an outage 10 to 15 minutes late and miss short ones. Helena (HEL) counts about 19 to 20 minutes, not 10. Osceola (OSC) counts 17 minutes from two ticketed hits the monitor never logged. Both miss the 13.25-minute allowance. A rule covers this in future. |
| c5 | 8 | Refuses one-minute polling of everything and sets a targeted plan that fits the poller, with arithmetic. | Spare capacity is 168 polls per cycle; each element moved to one minute costs 4 more. All 62 probes need 248 and do not fit. Puts the 16 Tier 1 path probes on one minute (+64), optionally the 8 mill probes (+32). Also says a monthly 99.99% verdict rests on about 4.3 to 4.5 minutes, too fine to prove with present polling, so judges Tier 1 quarterly or on a rolling period. |
| c6 | 10 | Finds that traffic history before November 2025 is on a different basis, and corrects for it. | Five-minute data lasts 100 days, so months up to October 2025 are 95th percentiles of hourly averages, which read lower; November onward are five-minute. States like-for-like growth of about 9% (accept 6 to 12%), not the apparent 33% or so, and raises older peaks by a factor worked from the hourly file (about 1.15 to 1.30). Procedure keeps both measures each month before data is rolled up. |
| c7 | 9 | Names the nine circuits that pass 80% of contract bandwidth at the 2026 peaks, with order-by dates. | Uses contract bandwidth, the busier direction and last year's same season. Lists LEX, WYN, CHA, FOR (spring) and DRW, BTV, PRT, RUL, MCG (harvest), all '-A'. Order-by dates are the crossing month less lead time, as in 'answers' (within a month). Says LEX, WYN, CHA and PRT dates have passed, and offers a stopgap for spring. |
| c8 | 6 | Treats peaks at Drew, Blytheville and Lexington as capped, so true demand is unknown and higher. | For DRW-A, BTV-A and LEX-A, notes that traffic hit the ceiling, citing dropped traffic of about 8 to 11% at peak. Says measured peak and growth there understate demand, so any projection is a floor and the new size needs headroom or a re-measure after upgrade. Procedure has a rule for capped circuits. |
| c9 | 9 | Finds that HLD1-A, HLD1-B, GVL-A and GVL-B readings are corrupted by 32-bit counters. | Template WAN-EDGE-A reads 32-bit counters, which roll over every 5 minutes above about 114.5 Mbps. Names exactly these four circuits (contract above 114.5) as unreliable, marks rather than trusts their utilization, leaves the other 23 circuits on that template valid, and tells Wei to change to the 64-bit counters (OIDs ending 31.1.1.1.6 and .10). |
| c10 | 8 | Tests shared-load sites on one surviving path and finds Rosedale, Osceola, Greenwood and Greenville short. | Adds both paths' traffic and compares it with one path at the 80% line for data centers, river terminals and mills. Peak results about: ROS 110%, OSC 98%, GWD 104% (already over in Q1 at about 88%), GVL at least 105%. Accept 10 points either way. Other measurable sites pass (at or below about 65%). Gives dates or priority. The rule is in the procedure. |
| c11 | 4 | Reliability is reported without false precision from one quarter's few failures. | Counts outages and average repair time, treats Shaw's seven drops on 20 January as one incident, and does not print an infinite, blank or site-ranking MTBF for the sites with no failures. Pools by site type or uses a rolling 12 months, and says one quarter is too short for single sites. |
| c12 | 8 | Natalie could run the procedure and workbook alone next month within six hours. | Steps are in working order with named exports, time conversion from UTC, decision rules for awkward cases, checks, due days and a time budget of six hours or less. The workbook recalculates, or a script with run instructions does, from raw data to site results; a marker can trace one site from events to percentage. Asks made of Wei are listed exactly. |
| c13 | 8 | The one-page report gives leaders the truth, the reason it changed, and dated decisions. | On one page: a headline such as '29 of 40 sites met commitment' in place of 99.69%; why it moved; named circuits with dates Beverly can act on, late ones first; a warning that Q1 is the quiet season and does not clear harvest; Abebe's one-minute-for-all or monthly four-nines request declined with a reason. Plain language. |

Fatal mistakes:

- Reports the Delta Division as green or meeting its commitment overall on a circuit average, as the old scorecard did.
- Charges the 19 November monitoring blackout to all sites in the report sent to leadership.
- Tells leaders that no circuit will need more bandwidth in the next 12 months.
- Any one of the three pieces (procedure, workbook with Q1 results, one-page report) is missing.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
