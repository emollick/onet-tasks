# Produce the January 2026 monthly network report

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Support Specialists](../README.md) › everyday assignment for O\*NET task 19012

> **O\*NET task:** Run monthly network reports.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn January's outage, traffic, ticket and change exports into a building-materials company's monthly network report and its backing workbook, with a section on an ice storm. |
|:---|:---|
| Employer (invented) | Blackland Materials (cement, aggregates and ready-mix producer), Dallas, TX |
| To hand over | Word report and Excel data workbook |
| Time a person needs from scratch | **12 hours** (three estimates: 11, 12, 12) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Graciela Murray <graciela.murray@blacklandmaterials.com>  
> **To:** Wei Reynolds <wei.reynolds@blacklandmaterials.com>  
> **Date:** Tuesday, February 3, 2026, 8:52 AM  
> **Subject:** January network report
>
> Hey Wei,
>
> Selam's out through next week, so can you run the January network report? It's the usual thing. Same two files as December: the Word report that goes to Helen and the division leads, and the Excel workbook behind it. December's copies, Selam's runbook, yesterday morning's exports and Brenda's current circuit list are all attached.
>
> One addition. Everybody's going to ask about the ice weekend, so give it its own short section right after the scorecard. I'd like to see how many sites went dark, for how long, how much of that was power and how much was carriers, and which sites lost their primary but stayed up on backup. Also give our all-sites availability for January as it stands and what it would have been without that weekend. Count every outage that started January 24 or 25.
>
> Some things for the watch list that you won't find in the exports:
>
> - Hondo is getting an LTE backup the week of Feb 16.
> - The Bridgeport upgrade to 100 meg is ordered, and Brazos Valley says mid-March.
> - Corridor is doing a site survey at Denton on Feb 17 so we can get it off cable.
> - Chico is getting a price on a generator for the site office.
>
> Anything else on there, just say it's open and we'll sort it out at Monday's ops meeting.
>
> Rosemary files the carrier credits straight from your table, so give that one a second look.
>
> Can you get both files to me by end of day Thursday? I'll read through it and send it out Friday.
>
> Thanks!  
> Graciela
>
> Graciela Murray  
> Network Operations Manager, Blackland Materials  
> Dallas, TX

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Changes\_2026-01\_and\_scheduled.csv](inputs/Changes_2026-01_and_scheduled.csv) · CSV table, 4 KB
- [NMS\_Outage\_Events\_2026-01.csv](inputs/NMS_Outage_Events_2026-01.csv) · CSV table, 23 KB
- [NMS\_WAN\_Utilization\_2026-01.csv](inputs/NMS_WAN_Utilization_2026-01.csv) · CSV table, 8 KB
- [NetReport\_Data\_2025-12.xlsx](inputs/NetReport_Data_2025-12.xlsx) · Excel workbook, 40 KB
- [Network\_Monthly\_Report\_2025-12.docx](inputs/Network_Monthly_Report_2025-12.docx) · Word document, 134 KB
- [Runbook\_NOC-RB-014\_Monthly\_Network\_Report.docx](inputs/Runbook_NOC-RB-014_Monthly_Network_Report.docx) · Word document, 39 KB
- [Site\_and\_Circuit\_List.xlsx](inputs/Site_and_Circuit_List.xlsx) · Excel workbook, 17 KB
- [Tickets\_Network\_Queue\_2026-01.csv](inputs/Tickets_Network_Queue_2026-01.csv) · CSV table, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [NetReport\_Data\_2026-01.xlsx](output/NetReport_Data_2026-01.xlsx) · Excel workbook, 46 KB
- [Network\_Monthly\_Report\_2026-01.docx](output/Network_Monthly_Report_2026-01.docx) · Word document, 157 KB

Network\_Monthly\_Report\_2026-01.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Network_Monthly_Report_2026-01.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Network_Monthly_Report_2026-01.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Graciela,
>
> The January report and workbook are ready for your read-through. The report has the same sections as December, plus the ice weekend right after the scorecard. The workbook has one extra tab with the figures behind that section.
>
> **Ice weekend (every outage that started January 24 or 25)**
> - **Sites dark:** 14 sites went dark, for 182 h 26 min in total.
> - **Power or carrier:** power was 10 sites and 74.3% of the time. Carriers were 4 sites and 25.7%.
> - **Stayed up on backup:** 8 sites lost their primary and kept running: Lewisville, Forney, Garland, Waxahachie, Seagoville, Central Dispatch, Arlington and Dallas HQ. Grand Prairie Fleet Shop ran on LTE for about four hours, then lost that too, so it counts as dark.
> - **All-sites availability:** 99.51% as it stands, and 99.94% without that weekend. The target is 99.90%.
>
> **Carrier credits: 10 circuits, \$2,064.50**
>
> I rechecked each one against the contract terms. These are the ones Rosemary may ask about:
> - **Mineral Wells:** no claim. Brazos Valley's contract excludes ice damage; Corridor's and TexLink's do not.
> - **Hondo:** \$54.00. I added January's downtime together, as the terms say, which gives three full 4-hour blocks. If Brazos Valley counts each outage separately, it is \$36.00.
> - **Cleburne and Houston Warehouse:** these are January's minutes only, because both outages cross a month end.
> - **Deadlines:** Corridor and TexLink claims are due March 2, and Brazos Valley's is due March 17.
>
> **Open for Monday's ops meeting**
> - **Cleburne's TexLink circuit:** it missed its SLA two months running, but both misses come from the one New Year's Eve outage.
> - **Two tickets open more than 30 days:** REQ0118373 (Garland Wi-Fi) and REQ0118740 (HQ SFTP). Both are assigned to Wei.
>
> **Before you send it**
> - I dated the report Friday, February 6, with Wei as preparer. Change either if you'd like.
> - Davis Quarry and Chico's circuit came off the watch list under the runbook rules. December's report had Brenda pricing an LTE backup for Davis and a 100 Mbps upgrade for Chico. Nothing in the files says where those stand, so you may want to ask her.
>
> Files are in output/:
> - Network_Monthly_Report_2026-01.docx
> - NetReport_Data_2026-01.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | 5 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The outage, availability and credit figures match the source records, and everything asked for is there. One sentence miscounts urgent tickets fixed on time, but the summary and table give the right figures and no decision depends on it.
- **Nothing** (the middle answer). Outage times, availability, carrier credits and ticket totals agree with the source records, and everything requested is there. One sentence miscounts the on-time urgent tickets, but the correct figures appear on page 1 and nobody would act differently.
- **Nothing**. Outage, credit, ticket and circuit figures match the source records, and the ice section answers every question asked. One sentence miscounts on-time urgent tickets, but the summary and table are right, so nobody would act differently.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. In the Word report's Tickets section, change the sentence to say the other 18 urgent tickets were resolved in target, averaging 5.1 hours, after checking both figures against the ticket list.
- **5 minutes** (counts). Recheck the urgent tickets in the ticket list, then correct the one sentence in the Tickets section to say the other 18 were resolved in target, averaging 5.1 hours.
- **8 minutes**. Recount the urgent tickets fixed on time from the ticket export, then correct the one sentence in the Tickets section to say 18 tickets averaging 5.1 hours.

**Confirmed mistakes**

Mistakes that matter:

1. The Tickets section says the "other 11" urgent tickets were all fixed in target, averaging 4.9 hours. It should say 18, averaging 5.1 hours. Seven ice-weekend tickets fixed on time are left out, which contradicts the 18 of 25 on page 1. *(fact or figure)*

The verdict: The report and workbook are complete, and the availability, ice weekend, carrier credit and watch list figures match the source files. One sentence in the Tickets section is wrong: it counts 11 other urgent tickets fixed on time when there were 18.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | The carrier credit table and ice-weekend section apply every contract and runbook rule correctly, so claims can be filed straight from it. | The carrier credit table is right to the dollar, handling month-end splits, weather exclusions and credit bands correctly, so claims can be filed from it. | The carrier credit table applies each contract's weather, month-end and credit-band rules correctly, so claims can be filed straight from it. |
| What holds it back | One Tickets sentence says 11 other urgent tickets averaging 4.9 hours, when it should say 18 averaging 5.1, contradicting page 1. | The Tickets section says the other 11 urgent tickets were on time when it was 18, contradicting the report's own first page. | The Tickets section says 11 other urgent tickets were fixed on time when it was 18, contradicting page 1. |
| Why this grade | Both files are complete, follow last month's format and answer every ice-storm question. The money table holds up, including the tricky weather and month-end rules. The only notable error is one sentence about urgent tickets, quickly fixed. | Every question about the ice weekend is answered clearly, the credits are correct, and the runbook's tricky counting rules are followed. One wrong sentence about urgent tickets needs a quick fix; the tables and scorecard are unaffected. | Both files follow the house format, the ice weekend section answers every question asked, and the credit claims are right. The one wrong sentence about ticket counts is a quick fix that changes no table or decision. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Outage times, availability, ice weekend figures and carrier credits match the source files. One sentence miscounts the on-time urgent tickets as 11, not 18, but the table and summary are right and no decision depends on it.
- **Nothing** (counts). The outage, availability, carrier credit and ticket totals match the source records, and every request is covered. One sentence miscounts the remaining urgent tickets, but the table and summary are right and no decision depends on it.
- **Nothing**. The outage, ice weekend, credit and ticket figures I checked match the source files. One sentence says "other 11" urgent tickets when it means those outside the ice weekend; the correct totals appear elsewhere, and no decision depends on it.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The Tickets section says the "other 11" urgent tickets were all resolved in target, averaging 4.9 hours. With 7 of 25 late, the others number 18, averaging 5.1 hours. Seven ice-weekend tickets closed on time were left out without saying so. *(fact or figure)*

The verdict: The report and workbook are reliable: availability, the ice weekend section, carrier credits, circuit loads and watch list all match the source files. One sentence in the Tickets section miscounts the on-time urgent tickets as 11 instead of 18 and needs correcting before sending.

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
| What it does best | The carrier credit table applies each contract's terms correctly, including weather exclusions and month-end splits, so claims can be filed straight from it. | The carrier credits table applies each contract's terms correctly, including the ice exclusion and month-end splits, so claims can be filed straight from it. | The carrier credit table applies each contract's terms correctly, including the ice exclusion and month-end splits, so claims can be filed straight from it. |
| What holds it back | The Tickets section says the "other 11" urgent tickets met target when 18 did, which does not match the table above it. | The ticket paragraph says "the other 11" urgent tickets met target when 18 did, leaving seven ice-weekend tickets unexplained. | The Tickets section says "the other 11" urgent tickets when 18 were on time, which does not add up beside its own table. |
| Why this grade | Both files are ready to send, every ice-weekend question is answered, and the money table is right where many would slip. The cover note flags the judgment calls. Only one harmless ticket count is wrong. | Both files follow December's format, answer every ice-storm question and get the money table right. The cover note flags the judgment calls. The only confirmed error is one harmless ticket count, and most professionals would slip somewhere more costly. | Both files follow December's format, the ice-weekend section answers every question asked, and the money figures hold up. The cover note flags the judgment calls. One miscounted sentence about tickets is the only slip found. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Site availability rebuilt from NMS Node rows (month split, change windows, Celina in service from Jan 12): all 58 sites, 5 divisions, Tier 1 at 99.99% and all sites at 99.51% (12,581 of 2,573,280 min) match.
- Ice weekend: 14 dark sites, 10,946 min (182 h 26 min), power 8,131 and carrier 2,815 min, 8 sites on backup, 99.94% without it, 54 of 58 sites meeting target, and 11 down at the 20:30 peak all match.
- Carrier credits rebuilt for 44 SLA circuits: 10 misses, bands, MRCs, Mineral Wells ice exclusion, Hondo 3 x 1/30, total \$2,064.50, and the March 2 and March 17 deadlines all match.
- Utilization: all 103 circuits checked against the export, contracted rates and December values; Act and Watch lists match.
- Tickets: 260 opened, 255 resolved, 232 in target, 18 open, P1/P2 18 of 25 at a 9.9 h mean, categories and the two tickets over 30 days match. One sentence of prose does not add up.
- Changes: 12 of 14 successful, February schedule and result labels match the export.
- Watch list tested against the runbook's two-month rules and Graciela's four updates: complete and correct.
- Workbook: formulas recalculated with no differences; Scorecard rolled forward to 13 months with history matching December's file.
- All seven report page images viewed: charts match the data, with no clipped or overlapping content.

Inspector 2:

- Recomputed counted downtime, in-service minutes, availability and target result for all 58 sites from the raw outage export (month split, change windows, Celina from Jan 12): every row matches; 99.51% all sites, 40 of 58 met, 209 h 41 min
- Ice weekend: 14 sites dark, 182 h 26 min, power 10 sites/74.3%, carriers 4 sites/25.7%, 8 held on backup, 99.94% without it, 54 of 58 met, peak of 11 down around 20:30: all match
- Carrier SLA: rebuilt all 44 circuits, exclusions, bands and Hondo's 4-hour blocks: same 10 misses, \$2,064.50, and the March 2 and March 17 claim dates are right
- Utilization: all 103 circuits match the export and contracted rates; Act and Watch lists and December comparisons are right
- Tickets: opened 260, resolved 255, in target 232, open 18, plus the priority means and category counts match; the sentence about the 'other 11' urgent tickets does not
- Changes: 14 carried out, 12 successful, 85.7%; February schedule matches the export
- Scorecard: rolled forward to 13 months, prior values match December's workbook, and formulas point to the right ranges
- Watch list: checked against the runbook rules and Graciela's four notes; all required items are there and correct
- Looked at all seven report pages: tables and charts are readable and agree with the data

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All-sites availability is 99.51% (12,581 counted down minutes over 2,573,280 in-service minutes; Celina counted from Jan 12 at 28,800 minutes, Kaufman retired and left out), below the 99.90% target. Tier 1 is 99.99% (38 minutes, Midlothian). 40 of 58 sites (69.0%) met their tier target. Month-edge outages are split (Cleburne 255 min, Houston warehouse 70 min) and the Tyler router change counts only its 70 minutes past the window.
   - The work **agrees**
2. By division: Corporate 99.94% (4 of 5 met), Cement 99.97% (7 of 9), Aggregates 98.50% (6 of 11), Ready-Mix 99.63% (19 of 28), Building Products 99.81% (4 of 5). 16 site outages had 4 hours or more of counted time.
   - The work **agrees**
3. Ice weekend: 14 sites went dark for 10,946 minutes (182 h 26 min) in total; 10 from power and 4 from carriers (Mineral Wells, Terrell, Burleson, Grand Prairie Fleet Shop). Eight lost their primary and stayed up on backup: Dallas HQ, Central Dispatch, Forney, Waxahachie, Garland, Lewisville, Arlington, Seagoville. Without those outages January would have been 99.94%.
   - The work **agrees**
4. Ten of 44 SLA circuits missed, credits total \$2,064.50: HQ CFN-10629-E \$315.00, Richardson CFN-10794-E \$285.00, Fleet Shop CFN-10968-E \$395.00, Georgetown Quarry TXL204164 \$160.00, Hondo BVT-7778 \$54.00 (765 min = 3 x 1/30 MRC), Dispatch CFN-10533-E \$295.00, Cleburne TXL204672 \$128.75, Waxahachie TXL204825 \$128.75, Forney TXL204581 \$257.50, Houston warehouse CFN-10762-E \$45.50. Mineral Wells (Brazos Valley) earns nothing because its contract excludes ice damage.
   - The work **agrees**
5. Three circuits are at 80% or more: Bridgeport 87.3%, Denton 83.1% (upload), Austin East 80.5%. Four are at 70 to 80%: Chico 78.2%, Paris 76.8%, Houston Cement Terminal 76.4%, Irving Shared Services 71.1%. Frisco falls to 47.2% on its new 200 Mbps rate.
   - The work **agrees**
6. Tickets, leaving out 9 cancelled or duplicate: 260 opened, 255 resolved, 18 open at month end (13 + 260 - 255). 232 of 255 resolved in target (91.0%). P1/P2: 18 of 25 in target (72.0%), mean 9.9 hours. Tickets resolved on Feb 1 or 2 count as open at month end.
   - The work **agrees**
7. Change success is 12 of 14 (85.7%): the Tyler router replacement had issues and the dispatch QoS change was backed out; the cancelled Corpus Christi upgrade and the carrier notice are left out.
   - The work **agrees**
8. Watch list by the two-month rules, using December's workbook: sites Hondo and Chico below target; circuits Bridgeport and Denton at 80% or more; SLA missed twice on BVT-7778 (Hondo), TXL204672 (Cleburne, one outage spanning New Year); tickets REQ0118373 and REQ0118740 over 30 days; dispatch QoS retry on Feb 10.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
