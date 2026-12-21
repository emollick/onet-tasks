# Estimate the Johnson Creek network refresh

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Architects](../README.md) › everyday assignment for O\*NET task 18974

> **O\*NET task:** Estimate time and materials needed to complete projects.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Prepare a priced bill of materials, labor hours and schedule for replacing the network and Wi-Fi in an occupied three-story assisted living building. |
|:---|:---|
| Employer (invented) | Larkmere Senior Living, Portland, OR |
| To hand over | Excel workbook with cost summary, bill of materials, labor, schedule and assumptions |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 18) |
| Left for a person after the AI | **25 minutes**, so 97% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 25 minutes, 25 minutes, 30 minutes) |
| Judges from other companies say | DeepSeek V4.1 Flash: 30 minutes; Muse Ember: 60 minutes |
| Mistakes that matter | **1** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kathryn Gutierrez, Director, Network Engineering <kgutierrez@larkmereliving.com>  
> **To:** Arjun Olson <aolson@larkmereliving.com>  
> **Cc:** Malia Bishop, Capital Projects <mbishop@larkmereliving.com>  
> **Date:** Monday, March 9, 2026  
> **Subject:** NET-26-014 Johnson Creek: time and materials estimate
>
> Arjun,
>
> The Revision B design for the Larkmere at Johnson Creek network and Wi-Fi refresh is approved. Please prepare the time and materials estimate for the complete project. Malia will take it to the Capital Review Committee on Thursday, March 26, and I would like to have it by the end of the day on Wednesday, March 18.
>
> Please send one Excel workbook (.xlsx), set out as section 8 of our estimating guide requires. Three points in particular:
>
> - Malia's buyer will place the Northway order directly from the bill of materials, so it must list Northway part numbers in orderable quantities.
> - Please keep the calculations live. If the committee changes the scope, we will need to change a count or a rate and see the new total.
> - For the schedule, assume that both purchase orders are released on Monday, March 30. Please show the main dates from the order through closeout. Donna Singh has asked that we be entirely finished before Monday, June 22, when her state survey window opens. Please state whether we can meet that date.
>
> Tabor will do the cabling and device mounting under our master agreement. We will buy all of the materials. Our own staff will handle configuration, cutover, and validation.
>
> Attached:
>
> - Design package, Revision B (PDF)
> - Outlet schedule, Revision B (Excel)
> - Northway quote Q-88314 (Excel)
> - NE-205 Project Estimating Guide, Revision 6 (Word)
> - Tabor 2026 rate schedule (PDF)
> - Gerald Marquez's site walk notes, February 19 (Word)
>
> Thank you,
>
> Kathryn Gutierrez  
> Director, Network Engineering  
> Larkmere Senior Living

Files that came with it ([all of them as text](inputs-as-text.md)):

- [NE-205\_Estimating\_Guide\_Rev6.docx](inputs/NE-205_Estimating_Guide_Rev6.docx) · Word document, 40 KB
- [NET-26-014\_Design\_Package\_RevB.pdf](inputs/NET-26-014_Design_Package_RevB.pdf) · PDF, 27 KB
- [NET-26-014\_Outlet\_Schedule\_RevB.xlsx](inputs/NET-26-014_Outlet_Schedule_RevB.xlsx) · Excel workbook, 14 KB
- [Northway\_Quote\_Q-88314.xlsx](inputs/Northway_Quote_Q-88314.xlsx) · Excel workbook, 9 KB
- [Site\_Walk\_Notes\_2026-02-19.docx](inputs/Site_Walk_Notes_2026-02-19.docx) · Word document, 38 KB
- [Tabor\_Rate\_Schedule\_2026.pdf](inputs/Tabor_Rate_Schedule_2026.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [NET-26-014\_Johnson\_Creek\_TM\_Estimate.xlsx](output/NET-26-014_Johnson_Creek_TM_Estimate.xlsx) · Excel workbook, 77 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Kathryn,
>
> The Johnson Creek time and materials estimate is ready. **The total is \$286,300, and we can meet Donna's date: work finishes Friday, June 12.**
>
> | Cost | Amount |
> |---|---|
> | Material | \$179,596 |
> | Labor: Tabor, 25 crew-days plus cutover standby | \$68,271 |
> | Labor: our staff, 136.5 hours | \$11,795 |
> | City permit | \$640 |
> | Contingency, 10% (Class 3) | \$26,030 |
> | **Total, rounded** | **\$286,300** |
>
> The Northway order is \$178,742, and the quote expires April 30. The Tabor purchase order is \$68,911, including the permit.
>
> **Schedule**
> - **Main dates:** Tabor works April 20 to May 26. Cutovers are on the nights of June 2, 3 and 4, followed by the survey, equipment removal and as-built records.
> - **What sets the finish:** Tabor's work sets the finish date, not the switch lead time. Tabor can finish as late as June 1 and we still meet the date.
> - **Purchase order deadline:** Tabor holds the April 20 crew only if it has the purchase order by March 30, two working days after the committee meets.
>
> **To settle before the order goes out**
> 1. **How do the WAN routers connect to the new cores?** The drawings show existing copper cords, but the core switches have SFP+ ports only. If the cords are RJ45, we need copper transceivers. Northway did not quote any, and none are in the total.
> 2. **Can Northway ship the access points to the site instead of the lab?** The quote sends all active equipment to the lab. Each apartment can be entered only once, so the access points must be on site by April 27. The bill of materials shows where each line ships. The buyer needs to add the street addresses.
>
> **Judgments to check**
> - I included removing the 140 dead Cat5e cables in the apartments. Gerald's notes call for it, but the drawings do not show it.
> - The old staff and common-area cable goes dead at cutover and stays for Maintenance to remove. The fire marshal's deputy has already asked about dead cable, so Donna may want it out before her survey window opens.
> - The \$854 for labels, Velcro and fasteners is not on the Northway quote and needs a separate purchase.
>
> To test a scope change, edit the blue figures. On the Outlets sheet, setting a location to N removes it from the cabling, device and labor counts. Switches, racks and other room equipment are changed on Inputs. I tested several changes, including dropping the third floor, and the total, crew-days and dates all updated. The Checks sheet flags anything that no longer fits.
>
> The workbook is `output/NET-26-014_Johnson_Creek_TM_Estimate.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 1 | 0 |
| Without it | 20 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Quantities, prices, labor and dates agree with the design, quote and guide, and open questions are flagged. The schedule wouldn't react to very late switches, but today's dates are right and it states the three-day margin.
- **Nothing** (the middle answer). The total, order list and dates are right on the quoted delivery times, and costs update when counts change. Only a switch delivery over a week late would make the finish date wrong, and the schedule shows that slack separately.
- **Nothing**. The total, order quantities, labor and planned dates all match the source documents. The weak spot appears only if switches arrive much later than quoted; today's dates are right and the sheet shows three days' slack.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. On the Schedule sheet, make all three cutover nights wait for both the test review and switch installation, correct the related notes, then test a 10-week delivery shows "NO".
- **20 minutes** (counts). On the Schedule sheet, make all three cutover nights wait for both the cabling review and the installed switches, correct the related slack figures and notes, then test a 10-week delivery.
- **20 minutes**. Make all three cutover nights start after both the test review and switch installation are finished, correct the related notes and slack figures, then retest with a 10-week delivery.

**Confirmed mistakes**

Mistakes that matter:

1. The cutover and finish dates ignore when the network switches arrive. If delivery slips from 6 to 10 weeks, the workbook still shows cutover two weeks before the switches are installed and still answers "YES" to June 22. Cutover should wait for them. *(does not work)*

The verdict: The estimate is accurate and ready to order from: quantities, prices, labor, the \$286,300 total and the planned June 12 finish all hold up. Its one real fault is that late switch delivery does not move the finish date or trigger a warning.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Quantities, labor and costs follow the guide correctly and stay live, so the buyer can order from it and the committee can test changes. | Quantities, pack rounding, labor and the \$286,300 total follow the guide, stay live, and give the buyer a Northway order list ready to place. | Every order quantity, labor hour and dollar traces live to the outlet schedule and guide, so the buyer can order directly from it. |
| What holds it back | Cutover dates are not tied to switch delivery, so a long supplier delay would still show a false "YES" for June 22. | Cutover dates are not tied to switch delivery, so a long delay would still show "YES" for June 22. | Cutover dates are not linked to switch delivery, so a late shipment would still show June 12 completion and a false "YES". |
| Why this grade | The total, order list and planned dates are right, and it catches traps many would miss, such as dead cable removal and router connections. The schedule flaw only bites if switches arrive over a week late. | The cable and labor figures I recomputed matched, and it catches traps such as dead cable removal and the router connection. The broken switch-delivery link matters only if delivery slips; the dates as requested are right. | The total, order list and June 12 finish are right for the facts given, and traps in the source files were caught. The missing switch-delivery link matters only if delivery slips, and the sheet separately shows three days' slack. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Quantities, prices, labor and dates agree with the source files, and the open questions are clearly flagged. The schedule mishandles only a hypothetical long switch delay; at the quoted six weeks, its dates are right.
- **Nothing** (the middle answer). The total, order quantities and June 12 finish agree with the source files, and cost changes flow through. The schedule misjudges only a longer switch delivery than quoted, which affects neither the approval nor the order.
- **Nothing**. The total, order list and planned dates are right on the supplied quote, and scope changes update the total. The schedule misses only a much later switch delivery, which nobody expects now. Open questions are clearly flagged.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**. Make the first switchover night wait for both the cabling review and the installed switches, add a late-switch check that feeds the summary, then retest with longer lead times.
- **25 minutes** (counts). Make all three switchover nights wait for switch installation as well as test review, add a late-switch warning to Checks and the Summary status, then retest with longer delivery times.
- **30 minutes**. Make switchover dates wait for both the installed switches and the cable review, add a late-switch warning to Checks and the Summary status, then retest with longer lead times.

### Confirmed mistakes

Mistakes that matter:

1. The live schedule ignores late switches. With a 10-week lead time they are installed June 16, yet the workbook still shows switchover on June 2, a June 12 finish, "YES" and "All OK". Switchover should wait for the switches, and the Checks sheet should flag the conflict. *(does not work)*

The verdict: The quantities, prices, labor and \$286,300 total are right, and the planned June 12 finish holds. The one real fault is in the live schedule: if the switches arrive late, it still promises the same finish date and raises no warning.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | Cable footage, pack rounding, spares and billed crew-days follow the guide and quote, giving a buyer-ready order list and a sound \$286,300 total. | Quantities, labor and total trace correctly to the sources, giving the buyer an orderable parts list and the committee a reliable figure. | The quantities, crew-days and \$286,300 total trace correctly to the sources, and the parts list can be ordered from directly. |
| What holds it back | The live schedule ignores late switches, so a long switch delay would still show a June 12 finish and "All OK". | The live schedule ignores late switches, still showing the same finish date and "All OK" when switches would arrive after the planned switchover. | If switches ship very late, the live schedule still shows June 2 cutovers, a June 12 finish and "All OK". |
| Why this grade | The cost, order list and June 12 finish are right for the case asked, and it catches design and delivery problems many would miss. The late-switch fault matters only if lead times slip well beyond the quote. | The total, order list and June 12 finish are right as requested, and it catches a router connection gap others would miss. The schedule fault only matters if switch delivery slips, but it should be fixed. | The cost, order list and June 12 finish are right as requested, and it spots real problems such as the router connection. The late-switch fault misleads only if delivery slips by more than about two weeks. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the takeoff from the Rev B outlet schedule: 146 locations, 182 cables, 18,979 ft white and 12,915 ft blue. All match.
- Compared all 146 outlet rows and all 39 quote lines with the source files. No differences.
- Checked order quantities, pack rounding, spares, licenses, optics, DACs, power supplies and stack cables against T-001, T-501, NE-205 and Q-88314. All correct; Northway total is \$178,742.05.
- Recalculated contractor labor: 441.44 productive hours / 18 = 25 crew-days, \$68,271 with vehicle and standby. Correct.
- Recalculated Larkmere labor (136.5 h, \$11,795), permit, 10% contingency and rounding to \$286,300. Correct.
- Rebuilt the base calendar with May 8, May 25 and Tue-Thu cutovers: Tabor May 26, cutovers June 2-4, complete June 12, latest Tabor finish June 1. Correct.
- Recalculated the workbook in LibreOffice with third floor dropped, ceiling APs dropped, outlet added, class 2, crew size and PO date changed. Totals moved as expected with no formula errors.
- Changed switch lead time to 8, 10 and 12 weeks, and staging to 15 days. Cutover and completion dates did not move, and Checks stayed All OK.
- Viewed the Summary, Bill of Materials, Labor, Schedule, Assumptions, Inputs and Checks page images. All are readable, with no overlaps.

Inspector 2:

- Rebuilt the takeoff from the outlet schedule and design package in Python: 182 cables, 18,979 ft white and 12,915 ft blue, 21 and 15 reels, 12 jack packs, 12 plug packs, 428 J-hooks (18 boxes). Every quantity matches the bill of materials
- Compared all outlet rows and all Northway price, pack and lead-time rows cell by cell with the source files: no differences
- Recalculated material \$179,596.22, with the Northway order at \$178,742.05: matches. Second power supplies, included stack cables, spares, mounts and licenses are handled correctly
- Recalculated contractor labor: 441.44 productive hours, 25 crew-days, \$68,271 including standby. Matches
- Recalculated staff labor: 136.5 hours, \$11,795. Permit, 10% contingency and the \$286,300 total all match
- Rebuilt the base calendar with May 8, May 25 and Tuesday to Thursday cutovers: contractor finishes May 26, cutovers June 2 to 4, complete June 12. The latest contractor finish of June 1 is also right
- Checked that all NE-205 section 8 contents are present, and viewed the main sheets as page images: readable, with no cut-off text affecting use
- Recalculated the workbook in LibreOffice with changed inputs (third floor dropped, apartments dropped, longer access point and switch lead times, later purchase order). Costs and crew-days update correctly, but cutover dates ignore when the switches are ready

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): 30 minutes**. The cost build-up is sound and the planned six-week case is right, but the cutover is not tied to the switches; a late delivery would still be shown meeting June 22.
  - Make cutover nights 1–3 wait until the network switches are racked on site, so a late delivery pushes the finish and changes June 22 to NO. (12 minutes)
  - Update the slip block and Summary's 'contractor can finish as late as…' line so they reflect switch delivery and stop claiming the date holds when it does not. (15 minutes)
  - Update the schedule note and Assumption 9 to say cutover also waits for the switches to be racked. (3 minutes)
- **Muse Ember (Meta): 60 minutes**. Apart from the switch-delay link, the workbook is complete, live and ready to use; fixing that link restores a trustworthy June 22 answer without redoing the estimate.
  - Make cutover, contractor-finish and completion dates wait for switches to be racked, so a ten-week delivery moves them and changes the June 22 answer. (60 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Cable count: 182 Cat6A cables at 146 locations (70 WP, 25 WAP, 36 DO2, 3 DO1, 12 CAM); 85 on floor 1, 48 on floor 2, 49 on floor 3. Count of the outlet schedule, two cables per DO2.
   - The work **agrees**
2. Horizontal cable: 18,979 ft installed white and 12,915 ft blue (route + 15 ft + 12 or 10 ft per cable). With 10% waste, rounded up: 21 white reels and 15 blue reels of plenum Cat6A, 36 in all.
   - The work **agrees**
3. Connectors and hooks: 257 jacks (182 panel + 75 outlet) x 1.05 = 12 packs of 24; 107 plugs x 1.05 = 12 packs of 10; 428 J-hooks (3 floors x 92, plus 2 x 76 locations) = 18 boxes of 25. Other counts derived from notes and T-501: 8 LR transceivers, 4 DACs, 8 LC cords, 6 second power supplies, 0 extra stack cables (one ships with each switch), 72 wall-plate APs and 26 ceiling APs with spares (70/50 and 25/50 rounded up), 95 AP licenses, 8 switch licenses, 165 ft OS2 fiber in cuts of 75 and 90 ft, 8 putty sticks.
   - The work **agrees**
4. Materials total \$179,596.22: copper and fiber \$28,472.35, 3% consumables \$854.17, pathway, rack and power \$13,293.70, active equipment \$136,976.00. No sales tax (Oregon) and no freight (order over \$10,000).
   - The work **agrees**
5. Contractor labor: about 441.4 productive person-hours after condition factors; / 18 = 24.5, rounded up to 25 crew-days. Billed 600 hours = \$63,500 (25 x 8 x \$317.50) plus \$2,125 vehicle, plus \$2,646 cutover standby (3 nights x 6 h x \$147), plus \$640 permit: \$68,911.
   - The work **agrees**
6. Larkmere staff labor: 136.5 hours, \$11,795 (99.5 engineer hours at \$94 and 37 technician hours at \$66).
   - The work **agrees**
7. Total: subtotal \$260,302.22, Class 3 contingency 10% \$26,030.22, total \$286,332.44, rounded to \$286,300.
   - The work **agrees**
8. Schedule: PO 30 March; contractor 20 April to 26 May 2026 (25 working days, skipping 8 and 25 May); APs arrive 27 April, so apartments start then, 12 days at 6 per day; switches arrive 11 May, staged by 15 May; results review 27-28 May; cutovers on the nights of 2, 3 and 4 June; survey 5, 8 and 9 June; closeout 12 June. This meets the 22 June date with one week of float.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
