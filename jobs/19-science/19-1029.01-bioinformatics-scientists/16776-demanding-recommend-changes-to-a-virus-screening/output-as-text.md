# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HTS\_fall\_2026\_memo.docx

[Open the file](output/HTS_fall_2026_memo.docx) · Word document, 130 KB

**To:** Doris Hall, Laboratory Operations; Jose Simmons, Finance; Virginia Dominguez, Quality

**From:** Bioinformatics Scientist, Genotyping Group

**Date:** April 15, 2026, for decision at the leadership meeting on April 28

#### Recommendation

Approve four changes and have them live before the August 10 freeze. I expect about **95%** of this fall's submissions to go out on time at the base forecast. Unconfirmed detections should fall from about 39 to about 6 over the ten weeks. The cost is **\$56,600 in 2026** and \$114,900 through 2028, with no new staff.

1.  **Job memory.** Reserve 30 GB for each pipeline job, not 60 GB. The present server then runs eight jobs at once, not four.

2.  **Batch review sheet** (CR-26-05, changed). One signed page for each plate covers the clean Not detected samples. Reviewers open only the exceptions.

3.  **Unique dual index plates.** These stop the cross-talk between samples that causes most unconfirmed detections.

4.  **Earlier RT-qPCR.** Order it when the run completes, not after the reviewer closes the sample.

Without changes I expect about 16% on time and about \$232,000 in service credits. Last fall it was 50% and, by my calculation, \$57,600. No single one of the eight requests gets near 90%.

| **Please do not wait for April 28 on this: stop the Friday freezer clearance.** The same cross-talk affects targets that we release without RT-qPCR. Since July we have reported 130 of these as Detected on 10 to 49 reads, and I estimate that about 95 are wrong. RT-qPCR on the stored extract can settle each one, but under the 210-day rule 41 of the extracts are already gone. One more goes on April 17, five on April 24 and nine on May 1. The list is in the workbook. |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

**What I need on April 28**

- **Doris:** the decisions in the table of requests; about 50 hours of Thomas's other duties released between May 4 and July 17; up to 12 more hours a week from September 7 to October 30 if a reviewer is out or a change is late; and a limit of 846 samples a week on bookings.

- **Jose:** \$56,600 from the 2026 budget, and \$6,900 held in case a validation run has to be repeated.

- **Virginia:** the change classes in this memo, the interim check on low-read detections, and how clients are told.

#### Why reports are late

Two queues sit one behind the other, and both are over their limit in the fall.

(picture)

Figure 1. Weekly samples against what each stage can handle. "After" means all four changes are in place.

- **Pipeline.** Jobs waited a median of 47 hours to start, as Tuan says. The cause is the memory each job reserves, not the size of the server. Each job reserves 60 GB, so only four fit. Half of them use less than 9.3 GB, and only 13 of 2,005 used more than 30 GB. Those 13 would rerun automatically at 60 GB. The figure has to be 30: at 32 GB only seven jobs fit.

- **Review.** William and Thomas have 46 hours a week for review and used all of them in seven of the eight weeks from September 22. The busiest week this fall needs 76 hours if every sample is opened. The batch sheet brings that to 48, and unique dual indexes bring it to 35, because most of the 1-to-9-read samples that reviewers must inspect are cross-talk.

- **RT-qPCR.** 93% of last fall's submissions that needed it were late. It is requested only after review, and then waits for a Tuesday or Thursday set.

Between summer and October the pipeline went from 2.7 to 4.4 days and review from 2.1 to 3.9. The laboratory stages did not slow down. Fixing one queue alone moves the work to the other: this fall the memory change alone gives 19% on time and the batch sheet alone 23%. Together they give 90%, and the other two changes add the margin.

#### Why detections fail RT-qPCR

CAPA-26-004 names carryover between wells in extraction. That explains 4 of the 64 cases. The other 60 are **index hopping**: in sequencing, a few reads pick up the wrong one of their two index tags. Our plates use a grid in which samples share tags, so the wrong pair often belongs to another sample. About 4 reads appear on each such sample for every 100,000 in a strong positive, which is enough to pass the 10-read limit.

- In 60 of the 64, a sample in the same run shared a tag and had at least 50,000 reads of the same target. That is true of only 3 of the 37 low-read detections that RT-qPCR confirmed.

- The virus in our positive control is in no client plant. Of 1,817 samples sharing a tag with the control, 1,810 show its reads. The other 9,261 show none, including 297 that sat next to it in extraction.

- The CAPA counted 10 of 14 cases with a positive neighbor. In six of those ten the neighbor had 12 reads or fewer. Samples are re-arrayed before sequencing, so the extraction map hides the pattern.

Unique dual indexes give each sample two tags of its own. A hopped read then matches no sample and is discarded. We need sets A to D; set A alone covers one plate, and we pool three. Gloria's droplets at step 14 still deserve attention, since carryover will be most of what remains. It may also keep the CAPA from passing its own check of fewer than two cases a month at fall volumes, so I suggest she restates that as a rate per 1,000 samples.

#### The eight requests

| **Request**                                                   | **Decision**             | **Why**                                                                                                                                                                                                                                                                                 |
|---------------------------------------------------------------|--------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **CR-26-01 Second server, \$71,400**                          | Turn down                | The memory change gives the same eight jobs at no cost. Alone, either leaves this fall at 19%.                                                                                                                                                                                          |
| **CR-26-02 Liquid handler, \$138,500**                        | Turn down for 2026       | Addresses 4 of 64 cases, costs more than the budget, and arrives August 19, inside the freeze. Extraction is not a bottleneck.                                                                                                                                                          |
| **CR-26-03 New LIMS, \$58,000 + \$46,000 a year**             | Turn down for 2026       | Takes 8 to 10 months and 400 to 900 hours. A finished submission already goes out in about an hour. I found nothing to support the 30% claim.                                                                                                                                           |
| **CR-26-04 Third reviewer, \$104,000 a year**                 | Defer to December        | Cannot start before January, and could not sign alone until about September 2027. With the changes the peak week uses 75% of reviewer hours. Decide on fall data.                                                                                                                       |
| **CR-26-05 Auto-release of Not detected**                     | **Change, then approve** | Our terms promise review by an authorized person. Reviewers changed 79 of 9,312 such calls. Use the batch sheet, and open one by one every sample with any on-panel read, a QC fail, symptoms or a removed neighbor on the form, and all dormant cherry wood. Those rules catch all 79. |
| **CR-26-06 Threshold of 50 reads**                            | Turn down                | It would also have hidden 37 of 393 confirmed infections, 18 of them X-disease, and reported them as Not detected on nursery stock.                                                                                                                                                     |
| **CR-26-07 Cloud overflow, \$9,600 a year + \$7.25 a sample** | Turn down                | Our terms keep client data on site unless each client consents in writing. Not needed after the memory change.                                                                                                                                                                          |
| **CR-26-08 Web form, \$6,500 + \$1,200 a year**               | Defer to November 16     | Holds end before the 10-day clock starts, so it does not affect on-time release. It is worth doing for clients: 22% of submissions are held. William and Thomas have no hours for it before the freeze. Until then Patricia can use a spreadsheet form that checks IDs and counts.      |

#### What nobody has asked for

- **The memory change, unique dual indexes and earlier RT-qPCR.** The last takes submissions that need RT-qPCR from 83% to 92% on time once the other three are in.

- **A look-back.** Test the 89 stored extracts, tell the affected clients and amend what is wrong. My estimate of 95 wrong results comes from the regulated targets, where 60 of 63 low-read detections with this pattern failed RT-qPCR; 96 of the 130 have it. Where the extract is gone, offer a retest. These reports may have been used for certification.

- **An interim check.** From May 4 until the new indexes are live, confirm low-read detections of the other targets by RT-qPCR before release. That is about four tests a week.

- **Cover for reviewers.** No leave of more than five days for William or Thomas from September 7 to October 30, and the extra hours from Thomas's other duties agreed now. Part of those duties is support for my group.

#### Order of work

| **Date**              | **Step**                                                                                 | **Who**                            |
|-----------------------|------------------------------------------------------------------------------------------|------------------------------------|
| **Now**               | Stop the freezer clearance                                                               | Virginia, Gloria                   |
| **April 29**          | Order index plates (4 weeks), flow cells and index PCR modules                           | Gloria                             |
| **May 5 to June 12**  | Look-back: RT-qPCR May 5, 7 and 12; clients told by May 22; amended reports by June 12   | Gloria, Virginia, Patricia, Thomas |
| **May 11**            | **Job memory live**, after the 24-sample reference set and Quality sign-off (class A)    | Tuan, Thomas                       |
| **May 15**            | CAPA-26-004 reissued with the new root cause                                             | Gloria, Virginia                   |
| **May 11 to June 5**  | 1,000 or more consecutive samples reviewed both ways (class B). Report June 19           | Thomas, William                    |
| **July 7**            | **Batch sheet and earlier RT-qPCR live**                                                 | Virginia signs off                 |
| **June 1 to July 17** | Three side-by-side index runs in the weeks of June 1, 8 and 15 (class C). Report July 17 | Gloria, William                    |
| **August 3**          | **Unique dual indexes live**, one week before the freeze                                 | Virginia signs off                 |
| **From November 16**  | Web form built and validated; live by end of February 2027                               | Patricia, William, Thomas          |
| **December**          | Decide on the third reviewer, liquid handler and LIMS                                    | Doris, Jose                        |

From April 29 to July 17, William and Thomas have about 200 hours left after client review. The three validations take 192 at QP-07 averages. Amended reports need 20 more. The other 30 hours I am asking for are margin: if samples take as long to review as they did last July and August, the index report would otherwise miss the August 7 cut-off. All eight requests together would need at least 900 hours.

#### Cost

|                                            | **2026**         | **2027**     | **2028**     | **Total**     |
|--------------------------------------------|------------------|--------------|--------------|---------------|
| Unique dual indexes: validation            | \$24,000         |              |              | \$24,000      |
| Unique dual indexes: \$1.50 more a library | \$15,600         | \$27,200     | \$28,800     | \$71,600      |
| Look-back tests and retests                | \$7,800          |              |              | \$7,800       |
| Interim RT-qPCR check                      | \$2,600          |              |              | \$2,600       |
| Web form (CR-26-08)                        | \$6,500          | \$1,200      | \$1,200      | \$8,900       |
| Job memory, batch sheet, earlier RT-qPCR   | Staff hours only |              |              | \$0           |
| **Total**                                  | **\$56,600**     | **\$28,400** | **\$30,000** | **\$114,900** |

Rows are rounded. With the \$6,900 reserve, \$26,500 of the \$90,000 is left, and I would not spend it on the other requests. Clients could also claim refunds on wrong results under clause 9: about \$14,000 if all 95 did. If Virginia wants a second full library for each validation sample, not a split one, add \$30,100. The total then fits the budget, but the reserve does not.

#### What to expect this fall, and what could upset it

My planning figure is **95% on time**. I put the chance of reaching 90% at about **nine in ten** with the cover hours agreed, and about eight in ten without them. I built a simulation that follows every sample through plates, runs, jobs, reviewers and RT-qPCR sets. Replaying last fall, it gave 53% on time against a true 50%. For this fall it gives 99% if nothing goes wrong. The gap to 95% is my allowance for that error and for the risks below. The odds I gave those risks are judgment; they are in the workbook.

| **If this happens**                             | **On time** | **What we do**                                                                                                            |
|-------------------------------------------------|-------------|---------------------------------------------------------------------------------------------------------------------------|
| **Batch sheet not approved by August 7**        | 28%         | Move 22 hours a week of other duties to review from September 7: 99%. The June 19 report date is the early warning.       |
| **William away two weeks at the peak**          | 86%         | Thomas adds 12 hours a week: 99%.                                                                                         |
| **New indexes late, and William away one week** | 69%         | Thomas adds 12 hours a week: 98%.                                                                                         |
| **One sequencing start lost at the peak**       | 96%         | Two lost gives 86%. Have the sequencer serviced before August.                                                            |
| **High forecast (two more accounts)**           | 93%         | Sequencing is then full for four weeks, and one lost start gives 66%. Book those accounts into weeks with room under 846. |

The batch sheet has the thinnest evidence: Thomas timed it on two plates, at 22 and 24 minutes. The result holds even at 45 minutes a plate. Submissions that need RT-qPCR remain the weak point, at about 92% on time against nearly 100% for the rest.

**For Virginia to confirm.** The dates and costs assume that the memory change is class A, that splitting one library before indexing counts as "side by side", and that earlier RT-qPCR can go in the batch sheet report as a linked change. They allow the full 10 business days for each Quality review. Finishing either review in five would give back a week.

## HTS\_fall\_2026\_workbook.xlsx

[Open the file](output/HTS_fall_2026_workbook.xlsx) · Excel workbook, 102 KB

**Sheet: Summary**

| HTS screening service: changes before fall 2026 |   |   |   |
|---|---|---|---|
| Figures behind the memo to Doris Hall, Jose Simmons and Virginia Dominguez, for decision April 28, 2026. The last column shows where each figure comes from. |   |   |   |
| On time, submissions accepted August 24 to October 30 | Simulation | This workbook | Where |
| Last fall (actual) | 0.4959 |   | Late causes; 183 of 369 |
| No change, base forecast | 0.1551 | 0.1522 | Scenarios, Weekly model |
| Second node or job memory alone | 0.194 | 0.2177 | Scenarios, Weekly model |
| Batch sheet alone | 0.2267 | 0.2972 | Scenarios, Weekly model |
| Memory and batch sheet | 0.8995 | 0.8995 | Scenarios, Weekly model |
| Recommended, nothing going wrong | 0.9862 | 0.9913 | Scenarios, Weekly model |
| Recommended, high forecast | 0.9281 | 0.8778 | Scenarios, Weekly model |
| Your case (Scenarios, column B) | - | 0.9913 | Scenarios, Weekly model |
| Planning figure for this fall, after allowing for risks | 0.95 |   | Judgment; see Risks |
| Money | 2026 | To end of 2028 | Where |
| Recommended spend | 56551.3 | 114901 | Costs |
| Reserve for one repeated validation run | 6916 | 6916 | Costs |
| Left of the 2026 budget after spend and reserve | 26532.7 |   | Costs |
| All eight requests as asked | 447800 | 722199 | Requests (first-year cost; cost to 2028) |
| Service credits last fall | 57631 |   | Costs |
| Service credits this fall with no change | 232000 |   | Costs |
| Service credits this fall as recommended | 3100 |   | Costs |
| Detections | Number |   | Where |
| Regulated detections RT-qPCR did not confirm | 64 |   | Unconfirmed |
| explained by index hopping | 60 |   | Unconfirmed list |
| explained by carryover between wells | 4 |   | Unconfirmed list |
| Unconfirmed this fall with no change | 39.4579 |   | Unconfirmed |
| Unconfirmed this fall as recommended | 5.9891 |   | Unconfirmed |
| Non-regulated detections released with 10 to 49 reads and no RT-qPCR | 130 |   | Look-back list |
| estimated wrong | 95.0075 |   | Unconfirmed |
| extract still in the freezer on the hold date | 89 |   | Look-back list |
| Sheets: Assumptions and Scenarios take your changes. Weekly model, Costs and Hours follow. The rest is evidence, the plan and the method. |   |   |   |

**Sheet: Assumptions**

| Assumptions |   |   |   |   |
|---|---|---|---|---|
| Blue on yellow = a figure you can change. Everything else in the workbook follows from these and the Scenarios sheet. |   |   |   |   |
| Contract and money | Value |   |   | Source or basis |
| Fee per sample | 148 |   |   | Services agreement, Schedule A, 1 |
| Credit, 1 to 5 business days late | 0.15 |   |   | Schedule A, 4 |
| Credit, more than 5 business days late | 0.3 |   |   | Schedule A, 4 |
| Left for improvements in 2026 | 90000 |   |   | Doris Hall's memo, April 14 |
| On-time target | 0.9 |   |   | Doris Hall's memo, April 14 |
| Pipeline (compute) | Value |   |   | Source or basis |
| Hours per job (mean) | 1.0927 |   |   | Job log, 2,005 jobs, September 8 to October 5, 2025 |
| Libraries per client sample (96/94) | 1.0213 |   |   | 94 client samples and 2 controls a plate (SOP-BI-014, 2) |
| Laboratory | Value |   |   | Source or basis |
| Client samples a plate | 94 |   |   | SOP-BI-014, 2 |
| Library plates a run | 3 |   |   | Planning workbook, Staffing and capacity |
| Runs in Labor Day week | 2 |   |   | No Monday start on September 7. Same as 2025 |
| Review: minutes per sample, by type (36 records left open for over an hour replaced by the mean of their type) | Value |   |   | Source or basis |
| Not detected, no on-panel reads | 3.14 |   |   | LIMS review\_open to review\_close, samples accepted Aug 25 to Oct 31, 2025 |
| Not detected, 1 to 9 on-panel reads | 9.03 |   |   | LIMS review\_open to review\_close, samples accepted Aug 25 to Oct 31, 2025 |
| Detected, other targets only | 15.75 |   |   | LIMS review\_open to review\_close, samples accepted Aug 25 to Oct 31, 2025 |
| Detected, regulated target | 16.37 |   |   | LIMS review\_open to review\_close, samples accepted Aug 25 to Oct 31, 2025 |
| QC fail | 11.65 |   |   | LIMS review\_open to review\_close, samples accepted Aug 25 to Oct 31, 2025 |
| Review: share of samples, by type, fall 2025 | Value |   |   | Source or basis |
| Not detected, no on-panel reads | 0.7286 |   |   | 3,575 of 4,907 samples |
| Not detected, 1 to 9 on-panel reads | 0.1349 |   |   | 662 of 4,907 samples |
| Detected, other targets only | 0.0587 |   |   | 288 of 4,907 samples |
| Detected, regulated target | 0.0342 |   |   | 168 of 4,907 samples |
| QC fail | 0.0436 |   |   | 214 of 4,907 samples |
| of which index artifacts: 1 to 9 reads | 0.0901 |   |   | 442 samples whose only on-panel reads sit on an index shared with a strong positive in the same run |
| of which index artifacts: other targets | 0.0082 |   |   | 40 samples |
| of which index artifacts: regulated | 0.0043 |   |   | 21 samples |
| Share of index artifacts removed by unique dual indexes | 0.95 |   |   | My estimate. Unpaired reads go to Undetermined; the validation will measure it |
| Batch-sheet samples a plate, allowing for part plates | 90 |   |   | Fall 2025 average |
| Submissions | Value |   |   | Source or basis |
| Share of submissions with a regulated detection, today | 0.186 |   |   | Simulated fall mix (2025: 19%) |
| Same, with unique dual indexes | 0.165 |   |   | Artefacts removed |
| Turnaround model constants (fitted to the simulation; see Method) | Value |   |   | Source or basis |
| Fixed business days: plating, extraction, library, sequencing, report | 4.25 |   |   | Fitted |
| Share of one run's review time that a submission waits | 0.864 |   |   | Fitted |
| Extra business days for RT-qPCR, ordered at review | 2.71 |   |   | Fitted. Tuesday and Thursday sets, result next day |
| Business days from run complete to RT-qPCR result, ordered by the pipeline | 3.05 |   |   | Fitted |
| Spread (SD), no RT-qPCR | 0.99 |   |   | Fitted |
| Spread (SD), with RT-qPCR | 0.94 |   |   | Fitted |
| 2026 price agreement PS-2026-118 | Value |   |   | Source or basis |
| Combinatorial dual index, per library (current) | 1.8 |   |   | PS-40510 |
| Unique dual index sets A to D, per library | 3.3 |   |   | PS-40526. Set A alone (PS-40522) has 96 pairs, one plate, and cannot cover a three-plate pool |
| Index PCR and clean-up, per library | 6.2 |   |   | PS-40431 |
| Full library kit, per library | 41 |   |   | PS-40420 |
| P3 flow cell, per run | 4180 |   |   | PS-41200 |
| RT-qPCR, per sample and target | 58 |   |   | PS-42015, includes technician time |
| RNA extraction, per sample | 6.9 |   |   | PS-40112 |
| Volumes | Value |   |   | Source or basis |
| Libraries, August to December 2026 | 10400 |   |   | Planning workbook, forecast |
| Libraries, 2027 | 18100 |   |   | Planning workbook, forecast |
| Libraries, 2028 | 19200 |   |   | Planning workbook, forecast |
| Samples a week, May 4 to August 21 | 295 |   |   | Planning workbook, forecast |
| Validation and look-back | Value |   |   | Source or basis |
| Side-by-side runs for unique dual indexes | 3 |   |   | QP-07 class C minimum |
| RT-qPCR for validation samples | 40 |   |   | My allowance: known positives, known negatives and every difference |
| Date the freezer clearance stops | 2026-04-15 |   |   | Change this to the real date: the look-back counts and cost follow |
| Weeks of interim RT-qPCR on low reads, May 4 to August 2 | 13 |   |   | Until unique dual indexes go live |

… (15 more rows in the original file)

**Sheet: Scenarios**

| Scenarios |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Change the "Your case" column. Columns 1 to 8 are the cases quoted in the memo. Weekly working is on the next sheet. |   |   |   |   |   |   |   |   |   |
| Setting | Your case | 1 As last fall | 2 Job memory (or second node) only | 3 Review sheet only | 4 Memory + sheet | 5 Memory + sheet + UDI | 6 Recommended | 7 Recommended, UDI not live | 8 Recommended, high case |
| Jobs the pipeline runs at once | 8 | 4 | 8 | 4 | 8 | 8 | 8 | 8 | 8 |
| Batch review sheet in use (Y/N) | Y | N | N | Y | Y | Y | Y | Y | Y |
| Unique dual indexes in use (Y/N) | Y | N | N | N | N | Y | Y | N | Y |
| RT-qPCR ordered when the run completes (Y/N) | Y | N | N | N | N | N | Y | Y | Y |
| Forecast (Base/High) | Base | Base | Base | Base | Base | Base | Base | Base | High |
| Forecast multiplier | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| William: review hours a week | 26 | 26 | 26 | 26 | 26 | 26 | 26 | 26 | 26 |
| Thomas: review hours a week | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 20 | 20 |
| Sequencing runs a week | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 |
| Batch sheet minutes a plate | 23 | 23 | 23 | 23 | 23 | 23 | 23 | 23 | 23 |
| Job time multiplier | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Results from this workbook (live) |   |   |   |   |   |   |   |   |   |
| Review minutes per sample | 2.5035 | 5.4983 | 5.4983 | 3.466 | 3.466 | 2.5035 | 2.5035 | 3.466 | 2.5035 |
| Review hours needed in the peak week | 34.6322 | 76.0594 | 76.0594 | 47.9466 | 47.9466 | 34.6322 | 34.6322 | 47.9466 | 38.8048 |
| Share of reviewer hours needed in the peak week | 0.7529 | 1.6535 | 1.6535 | 1.0423 | 1.0423 | 0.7529 | 0.7529 | 1.0423 | 0.8436 |
| On time: no RT-qPCR needed | 0.9997 | 0.1847 | 0.253 | 0.3474 | 0.9927 | 0.9997 | 0.9997 | 0.9927 | 0.9458 |
| On time: RT-qPCR needed | 0.9489 | 0.0103 | 0.063 | 0.0772 | 0.4916 | 0.8077 | 0.9489 | 0.9489 | 0.5338 |
| On time: all submissions | 0.9913 | 0.1522 | 0.2177 | 0.2972 | 0.8995 | 0.968 | 0.9913 | 0.9845 | 0.8778 |
| Service credits, 10 weeks | 1333.02 | 221427 | 206643 | 162618 | 15428.4 | 4908.68 | 1333.02 | 2372.07 | 21011.2 |
| Results from the simulation (fixed values; see Method) |   |   |   |   |   |   |   |   |   |
| On time: no RT-qPCR needed | not simulated | 0.1855 | 0.2193 | 0.2597 | 0.9936 | 1 | 1 | 0.9936 | 0.9875 |
| On time: RT-qPCR needed |   | 0.0222 | 0.084 | 0.0837 | 0.491 | 0.8262 | 0.9165 | 0.905 | 0.6302 |
| On time: all submissions |   | 0.1551 | 0.194 | 0.2267 | 0.8995 | 0.9712 | 0.9862 | 0.9771 | 0.9281 |
| Low end (5% of simulated falls below) |   | 0.1009 | 0.1447 | 0.1771 | 0.8298 | 0.951 | 0.9714 | 0.9431 | 0.8628 |
| High end (5% above) |   | 0.202 | 0.2341 | 0.2873 | 0.9491 | 0.9909 | 0.9981 | 0.9963 | 0.9731 |
| Service credits, 10 weeks |   | 232000 | 220200 | 192300 | 18700 | 5900 | 3100 | 4500 | 16000 |
| Difference, workbook minus simulation |   | -0.0029 | 0.0237 | 0.0705 | -0 | -0.0032 | 0.0051 | 0.0074 | -0.0503 |
| Use the simulation figure when quoting a case from columns 1 to 8. Use the live figure to see which way, and roughly how far, a change moves the result. The two agree to within about 10 points in the overloaded cases and 5 points in the rest. |   |   |   |   |   |   |   |   |   |
| Case 2 is the same for a memory change and for a second node: both double the jobs running at once. |   |   |   |   |   |   |   |   |   |

**Sheet: Weekly model**

| Weekly model |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One block per scenario. Work arrives each week, passes sequencing, the pipeline and review in order, and waits when a stage is full. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Your case |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Review min per sample |   | 2.5035 | Review hours a week |   | 46 | One run through the pipeline (days) |   |   |   | 1.639 | Reviewer days per run |   | 1.279 | Share of submissions with RT-qPCR |   |
| Week starting | Samples accepted | Sequencing capacity | Sequenced | Left waiting | Wait (business days) | Pipeline capacity | Processed | Left waiting | Wait (business days) | Review capacity | Reviewed | Left waiting | Wait (business days) | Days, no RT-qPCR | Days, with RT-qPCR |
| 2026-08-17 | 295 | 846 | 295 | 0 | 0 | 1204.36 | 295 | 0 | 0 | 1102.44 | 295 | 0 | 0 | 6.5258 | 8.4708 |
| 2026-08-24 | 500 | 846 | 500 | 0 | 0 | 1204.36 | 500 | 0 | 0 | 1102.44 | 500 | 0 | 0 | 6.5258 | 8.4708 |
| 2026-08-31 | 590 | 846 | 590 | 0 | 0 | 1204.36 | 590 | 0 | 0 | 1102.44 | 590 | 0 | 0 | 6.5258 | 8.4708 |
| 2026-09-07 | 745 | 564 | 564 | 181 | 0.5349 | 1204.36 | 564 | 0 | 0 | 1102.44 | 564 | 0 | 0 | 7.0607 | 9.0056 |
| 2026-09-14 | 800 | 846 | 846 | 135 | 0.9338 | 1204.36 | 846 | 0 | 0 | 1102.44 | 846 | 0 | 0 | 7.4596 | 9.4046 |
| 2026-09-21 | 830 | 846 | 846 | 119 | 0.7506 | 1204.36 | 846 | 0 | 0 | 1102.44 | 846 | 0 | 0 | 7.2764 | 9.2213 |
| 2026-09-28 | 830 | 846 | 846 | 103 | 0.656 | 1204.36 | 846 | 0 | 0 | 1102.44 | 846 | 0 | 0 | 7.1818 | 9.1268 |
| 2026-10-05 | 780 | 846 | 846 | 37 | 0.4137 | 1204.36 | 846 | 0 | 0 | 1102.44 | 846 | 0 | 0 | 6.9395 | 8.8845 |
| 2026-10-12 | 720 | 846 | 757 | 0 | 0.1093 | 1204.36 | 757 | 0 | 0 | 1102.44 | 757 | 0 | 0 | 6.6351 | 8.5801 |
| 2026-10-19 | 640 | 846 | 640 | 0 | 0 | 1204.36 | 640 | 0 | 0 | 1102.44 | 640 | 0 | 0 | 6.5258 | 8.4708 |
| 2026-10-26 | 480 | 846 | 480 | 0 | 0 | 1204.36 | 480 | 0 | 0 | 1102.44 | 480 | 0 | 0 | 6.5258 | 8.4708 |
| Aug 24 to Oct 30 | 6915 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 As last fall |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Review min per sample |   | 5.4983 | Review hours a week |   | 46 | One run through the pipeline (days) |   |   |   | 3.2781 | Reviewer days per run |   | 2.8089 | Share of submissions with RT-qPCR |   |
| Week starting | Samples accepted | Sequencing capacity | Sequenced | Left waiting | Wait (business days) | Pipeline capacity | Processed | Left waiting | Wait (business days) | Review capacity | Reviewed | Left waiting | Wait (business days) | Days, no RT-qPCR | Days, with RT-qPCR |
| 2026-08-17 | 295 | 846 | 295 | 0 | 0 | 602.178 | 295 | 0 | 0 | 501.976 | 295 | 0 | 0 | 9.0184 | 11.7284 |
| 2026-08-24 | 500 | 846 | 500 | 0 | 0 | 602.178 | 500 | 0 | 0 | 501.976 | 500 | 0 | 0 | 9.0184 | 11.7284 |
| 2026-08-31 | 590 | 846 | 590 | 0 | 0 | 602.178 | 590 | 0 | 0 | 501.976 | 501.976 | 88.0239 | 0.4384 | 9.4568 | 12.1668 |
| 2026-09-07 | 745 | 564 | 564 | 181 | 0.5349 | 602.178 | 564 | 0 | 0 | 501.976 | 501.976 | 150.048 | 1.1857 | 10.7389 | 13.4489 |
| 2026-09-14 | 800 | 846 | 846 | 135 | 0.9338 | 602.178 | 602.178 | 243.822 | 1.0123 | 501.976 | 501.976 | 250.25 | 1.9936 | 12.9581 | 15.6681 |
| 2026-09-21 | 830 | 846 | 846 | 119 | 0.7506 | 602.178 | 602.178 | 487.644 | 3.0368 | 501.976 | 501.976 | 350.452 | 2.9917 | 15.7974 | 18.5074 |
| 2026-09-28 | 830 | 846 | 846 | 103 | 0.656 | 602.178 | 602.178 | 731.466 | 5.0612 | 501.976 | 501.976 | 450.654 | 3.9898 | 18.7254 | 21.4354 |
| 2026-10-05 | 780 | 846 | 846 | 37 | 0.4137 | 602.178 | 602.178 | 975.288 | 7.0857 | 501.976 | 501.976 | 550.856 | 4.9878 | 21.5057 | 24.2157 |
| 2026-10-12 | 720 | 846 | 757 | 0 | 0.1093 | 602.178 | 602.178 | 1130.11 | 8.7408 | 501.976 | 501.976 | 651.058 | 5.9859 | 23.8544 | 26.5644 |
| 2026-10-19 | 640 | 846 | 640 | 0 | 0 | 602.178 | 602.178 | 1167.93 | 9.5405 | 501.976 | 501.976 | 751.26 | 6.984 | 25.5429 | 28.2529 |
| 2026-10-26 | 480 | 846 | 480 | 0 | 0 | 602.178 | 602.178 | 1045.75 | 9.1903 | 501.976 | 501.976 | 851.462 | 7.9821 | 26.1908 | 28.9008 |
| Aug 24 to Oct 30 | 6915 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2 Job memory (or second node) only |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Review min per sample |   | 5.4983 | Review hours a week |   | 46 | One run through the pipeline (days) |   |   |   | 1.639 | Reviewer days per run |   | 2.8089 | Share of submissions with RT-qPCR |   |
| Week starting | Samples accepted | Sequencing capacity | Sequenced | Left waiting | Wait (business days) | Pipeline capacity | Processed | Left waiting | Wait (business days) | Review capacity | Reviewed | Left waiting | Wait (business days) | Days, no RT-qPCR | Days, with RT-qPCR |
| 2026-08-17 | 295 | 846 | 295 | 0 | 0 | 1204.36 | 295 | 0 | 0 | 501.976 | 295 | 0 | 0 | 7.8476 | 10.5576 |
| 2026-08-24 | 500 | 846 | 500 | 0 | 0 | 1204.36 | 500 | 0 | 0 | 501.976 | 500 | 0 | 0 | 7.8476 | 10.5576 |
| 2026-08-31 | 590 | 846 | 590 | 0 | 0 | 1204.36 | 590 | 0 | 0 | 501.976 | 501.976 | 88.0239 | 0.4384 | 8.286 | 10.996 |
| 2026-09-07 | 745 | 564 | 564 | 181 | 0.5349 | 1204.36 | 564 | 0 | 0 | 501.976 | 501.976 | 150.048 | 1.1857 | 9.5682 | 12.2782 |
| 2026-09-14 | 800 | 846 | 846 | 135 | 0.9338 | 1204.36 | 846 | 0 | 0 | 501.976 | 501.976 | 494.072 | 3.2079 | 11.9894 | 14.6994 |
| 2026-09-21 | 830 | 846 | 846 | 119 | 0.7506 | 1204.36 | 846 | 0 | 0 | 501.976 | 501.976 | 838.096 | 6.6346 | 15.2328 | 17.9428 |
| 2026-09-28 | 830 | 846 | 846 | 103 | 0.656 | 1204.36 | 846 | 0 | 0 | 501.976 | 501.976 | 1182.12 | 10.0613 | 18.565 | 21.275 |
| 2026-10-05 | 780 | 846 | 846 | 37 | 0.4137 | 1204.36 | 846 | 0 | 0 | 501.976 | 501.976 | 1526.14 | 13.488 | 21.7494 | 24.4594 |
| 2026-10-12 | 720 | 846 | 757 | 0 | 0.1093 | 1204.36 | 757 | 0 | 0 | 501.976 | 501.976 | 1781.17 | 16.4715 | 24.4284 | 27.1384 |
| 2026-10-19 | 640 | 846 | 640 | 0 | 0 | 1204.36 | 640 | 0 | 0 | 501.976 | 501.976 | 1919.19 | 18.429 | 26.2766 | 28.9866 |
| 2026-10-26 | 480 | 846 | 480 | 0 | 0 | 1204.36 | 480 | 0 | 0 | 501.976 | 501.976 | 1897.22 | 19.0069 | 26.8546 | 29.5646 |
| Aug 24 to Oct 30 | 6915 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3 Review sheet only |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Review min per sample |   | 3.466 | Review hours a week |   | 46 | One run through the pipeline (days) |   |   |   | 3.2781 | Reviewer days per run |   | 1.7707 | Share of submissions with RT-qPCR |   |
| Week starting | Samples accepted | Sequencing capacity | Sequenced | Left waiting | Wait (business days) | Pipeline capacity | Processed | Left waiting | Wait (business days) | Review capacity | Reviewed | Left waiting | Wait (business days) | Days, no RT-qPCR | Days, with RT-qPCR |
| 2026-08-17 | 295 | 846 | 295 | 0 | 0 | 602.178 | 295 | 0 | 0 | 796.302 | 295 | 0 | 0 | 8.1214 | 10.8314 |
| 2026-08-24 | 500 | 846 | 500 | 0 | 0 | 602.178 | 500 | 0 | 0 | 796.302 | 500 | 0 | 0 | 8.1214 | 10.8314 |
| 2026-08-31 | 590 | 846 | 590 | 0 | 0 | 602.178 | 590 | 0 | 0 | 796.302 | 590 | 0 | 0 | 8.1214 | 10.8314 |
| 2026-09-07 | 745 | 564 | 564 | 181 | 0.5349 | 602.178 | 564 | 0 | 0 | 796.302 | 564 | 0 | 0 | 8.6562 | 11.3662 |
| 2026-09-14 | 800 | 846 | 846 | 135 | 0.9338 | 602.178 | 602.178 | 243.822 | 1.0123 | 796.302 | 602.178 | 0 | 0 | 10.0674 | 12.7774 |
| 2026-09-21 | 830 | 846 | 846 | 119 | 0.7506 | 602.178 | 602.178 | 487.644 | 3.0368 | 796.302 | 602.178 | 0 | 0 | 11.9087 | 14.6187 |
| 2026-09-28 | 830 | 846 | 846 | 103 | 0.656 | 602.178 | 602.178 | 731.466 | 5.0612 | 796.302 | 602.178 | 0 | 0 | 13.8387 | 16.5487 |
| 2026-10-05 | 780 | 846 | 846 | 37 | 0.4137 | 602.178 | 602.178 | 975.288 | 7.0857 | 796.302 | 602.178 | 0 | 0 | 15.6208 | 18.3308 |
| 2026-10-12 | 720 | 846 | 757 | 0 | 0.1093 | 602.178 | 602.178 | 1130.11 | 8.7408 | 796.302 | 602.178 | 0 | 0 | 16.9715 | 19.6815 |
| 2026-10-19 | 640 | 846 | 640 | 0 | 0 | 602.178 | 602.178 | 1167.93 | 9.5405 | 796.302 | 602.178 | 0 | 0 | 17.6619 | 20.3719 |

… (81 more rows and more columns in the original file)

**Sheet: Requests**

| The eight change requests |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Costs, classes and lead times from the planning workbook and QP-07. Years of annual cost are my reading of when each would start. |   |   |   |   |   |   |   |   |   |   |   |   |
| Number | Request | Requested by | QP-07 class | One-off | Annual | Annual in first year? | First-year cost | Years of annual cost to 2028 | Cost to end of 2028 | QP-07 planning hours | Decision | Why |
| CR-26-01 | Second compute node | Tuan McDonald | D | 71400 | 4900 | Yes | 76300 | 3 | 86100 | 60 | Turn down | The pipeline is short of reserved memory, not of computer. Each job reserves 60 GB and half of them use under 9.3 GB. At 30 GB the present node runs 8 jobs instead of 4, which is what the second node would give. On its own it leaves this fall at about 19% on time, because the queue moves to review. |
| CR-26-02 | Automated liquid handler for extraction | Gloria Campbell | C | 138500 | 11800 | From year 2 | 138500 | 2 | 162100 | 80 | Turn down for 2026 | Carryover between wells explains 4 of the 64 unconfirmed detections. Index hopping explains 60. Costs more than the whole 2026 budget, and 16 weeks from April 29 is August 19, inside the freeze. Extraction is not a bottleneck (9 plates at peak, capacity 10). |
| CR-26-03 | Replace the LIMS | Clyde Russell | E | 58000 | 46000 | Yes | 104000 | 3 | 196000 | 400 to 900 | Turn down for 2026 | 8 to 10 months, so after the season, and more hours than William and Thomas have all summer. A finished submission is reported in about an hour now, so automatic reports save almost nothing. The 30% claim has no data behind it. |
| CR-26-04 | Third authorized reviewer | William Holmes | - | 3500 | 104000 | Yes | 107500 | 2 | 211500 | - | Defer to December 2026 | Cannot start before January 2027; with about 10 weeks to recruit and 6 months of supervised review the person signs from about September 2027. After the changes the peak week needs about 34 of 46 hours. Decide in December on fall data. |
| CR-26-05 | Auto-release of Not detected results | Thomas Bell | B | 0 | 0 | Yes | 0 | 3 | 0 | 100 | Change, then approve | Release with no reviewer breaks clause 5 of the client terms and would have sent out 79 results that reviewers changed. Approve Thomas's one-page batch sheet instead, signed by an authorized reviewer, with set exceptions opened one by one. |
| CR-26-06 | Raise the threshold from 10 to 50 reads | Gloria Campbell | B | 0 | 0 | Yes | 0 | 3 | 0 | 100 | Turn down | It would have removed the 64 and also 37 of 393 confirmed regulated detections (9%), 18 of them X-disease. Those go out as Not detected on nursery stock. |
| CR-26-07 | Cloud overflow for the pipeline | Tuan McDonald | D | 4200 | 9600 | Yes | 13800 | 3 | 57599.2 | 60 | Turn down | Clause 7 of the client terms: client data does not go to a third party without each client's written consent. Not needed once job memory is changed. |
| CR-26-08 | Web submission form with checks | Patricia Gordon | B | 6500 | 1200 | Yes | 7700 | 2 | 8900 | 100, and 64 for the LIMS link | Defer to after the freeze | Holds end before the 10-day clock starts, so it does not change the on-time rate. It is a real client problem: 183 of 831 submissions held, median 4 business days. Build from November 16, live by end of February 2027. Until then use a checked spreadsheet form (no LIMS link). |
| All eight |   |   |   | 282100 | 177500 |   | 447800 |   | 722199 |   |   | First-year total matches the \$448,000 in the request. Planning hours for all eight: 900 to 1,400, and 64 for the LIMS link |
| CR-26-07 includes \$7.25 a sample on the fall samples above what four jobs at a time can process (about 602 a week), the least that would have to be sent. CR-26-04 and CR-26-08 annual costs are counted for 2027 and 2028. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Costs**

| What the recommendation costs |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Quantities multiply prices on Assumptions. Staff hours are not charged: they are on the Hours sheet. |   |   |   |   |   |   |   |
| Item | Quantity | Unit price | 2026 | 2027 | 2028 | Total to 2028 | Basis |
| Unique dual indexes: validation |   |   |   |   |   |   |   |
| Extra flow cells | 3 | 4180 | 12540 | 0 | 0 | 12540 | One extra pool for each side-by-side run |
| Index PCR and clean-up on the split libraries | 864 | 6.2 | 5356.8 | 0 | 0 | 5356.8 | Each routine library is split before indexing, so old and new differ only in the index. Whole packs of 96 |
| Unique dual index plates | 1152 | 3.3 | 3801.6 | 0 | 0 | 3801.6 | Whole packs of 384 |
| RT-qPCR on known samples and every difference | 40 | 58 | 2320 | 0 | 0 | 2320 | Allowance |
| Unique dual indexes: in routine use from August 3 |   |   |   |   |   |   |   |
| Extra index cost, 2026 | 10400 | 1.5 | 15600 | 0 | 0 | 15600 | August to December libraries, base forecast |
| Extra index cost, 2027 | 18100 | 1.5 | 0 | 27150 | 0 | 27150 | 2026 prices. The agreement ends December 31, 2026 |
| Extra index cost, 2028 | 19200 | 1.5 | 0 | 0 | 28800 | 28800 | 2026 prices |
| Wrong results: look-back and interim check |   |   |   |   |   |   |   |
| RT-qPCR on released low-read detections still in the freezer | 89 | 58 | 5162 | 0 | 0 | 5162 | Look-back list. Falls as extracts are destroyed |
| Retest on new tissue where the extract is gone | 41 | 64.9 | 2660.9 | 0 | 0 | 2660.9 | If every client takes the offer |
| RT-qPCR on new non-regulated detections of 10 to 49 reads, May 4 to August 2 | 45 | 58 | 2610 | 0 | 0 | 2610 | Ends when unique dual indexes go live |
| Requests |   |   |   |   |   |   |   |
| CR-26-08 web form, one-off | 1 | 6500 | 6500 | 0 | 0 | 6500 | Ordered November 16 |
| CR-26-08 web form, annual | 1 | 1200 | 0 | 1200 | 1200 | 2400 |   |
| CR-26-05 as changed, job memory, RT-qPCR order timing | 0 | 0 | 0 | 0 | 0 | 0 | Staff hours only |
| Recommended spend |   |   | 56551.3 | 28350 | 30000 | 114901 |   |
| Reserve: one validation run repeated | 1 | 6916 | 6916 | 0 | 0 | 6916 | Spend only if a run fails its criteria |
| Recommended spend and reserve |   |   | 63467.3 | 28350 | 30000 | 121817 |   |
| 2026 budget |   |   | 90000 |   |   |   |   |
| Left over in 2026 |   |   | 26532.7 |   |   |   |   |
| Not in the totals |   |   |   |   |   |   |   |
| If Quality requires a full second library instead of a split one: extra validation cost |   |   | 30067.2 |   |   |   | The spend would still fit the \$90,000. The spend and the reserve together would not |
| 2026 budget left in that case, without the reserve |   |   | 3381.5 |   |   |   |   |
| Refund exposure on the wrong released results (clause 9: refund the fee) |   |   | 14061.1 |   |   |   | Estimated wrong results x \$148, if clients claim. Clause 9 also requires the test to be repeated |
| RT-qPCR no longer spent on index artifacts in regulated targets, a year |   |   |   | -5567.41 | -5905.76 |   | Saving. 60 of 11,078 samples since June 30 |
| Service credits, fall season |   |   |   |   |   |   |   |
| Last fall, submissions accepted August 25 to October 31, 2025 |   |   | 57631 |   |   |   | Calculated from the LIMS export and the terms. Please check against what was paid |
| This fall with no change, base forecast (simulation) |   |   | 232000 |   |   |   |   |
| This fall as recommended, base forecast (simulation) |   |   | 3100 |   |   |   | Model figure. At 95% on time allow about \$8,000 |
| Credits avoided this fall |   |   | 228900 |   |   |   |   |

**Sheet: Hours**

| William's and Thomas's hours, April 29 to August 21 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Review of client samples comes first. What is left is for change work. Planned hours are blue: move them and the balance follows. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| William, hours a week for review and change work |   |   |   |   | 26 |   |   |   |   |   |   |   |   |
| Thomas, hours a week for review and change work |   |   |   |   | 20 |   |   |   |   |   |   |   |   |
| Review minutes per sample, one by one (all samples since June 30, 2025) |   |   |   |   | 5.83 |   |   |   |   |   |   |   |   |
| Review minutes per sample, batch sheet (exceptions one by one, plus 23 minutes a plate) |   |   |   |   | 3.8746 |   |   |   |   |   |   |   |   |
| Batch sheet live from |   |   |   |   | 2026-07-07 |   |   |   |   |   |   |   |   |
| Week starting | Working days | Hours available | Samples | Review hours | Left for change work | Job memory (class A) | Batch sheet (class B) | Unique dual indexes (class C) | Amended reports | Planned | Balance this week | Running balance | Note |
| 2026-04-27 | 3 | 27.6 | 177 | 17.1985 | 10.4015 | 6 | 4 | 0 | 0 | 10 | 0.4015 | 0.4015 | Decision April 28, work starts April 29 |
| 2026-05-04 | 5 | 46 | 295 | 28.6642 | 17.3358 | 6 | 11 | 0 | 0 | 17 | 0.3358 | 0.7373 | Job memory live May 11 |
| 2026-05-11 | 5 | 46 | 295 | 28.6642 | 17.3358 | 0 | 17 | 0 | 0 | 17 | 0.3358 | 1.0732 | Parallel review starts, 1,000+ consecutive samples |
| 2026-05-18 | 5 | 46 | 295 | 28.6642 | 17.3358 | 0 | 17 | 0 | 0 | 17 | 0.3358 | 1.409 |   |
| 2026-05-25 | 4 | 36.8 | 295 | 28.6642 | 8.1358 | 0 | 8 | 0 | 0 | 8 | 0.1358 | 1.5448 | Memorial Day |
| 2026-06-01 | 5 | 46 | 295 | 28.6642 | 17.3358 | 0 | 17 | 0 | 0 | 17 | 0.3358 | 1.8807 | Index run 1 |
| 2026-06-08 | 5 | 46 | 295 | 28.6642 | 17.3358 | 0 | 17 | 0 | 0 | 17 | 0.3358 | 2.2165 | Index run 2 |
| 2026-06-15 | 5 | 46 | 295 | 28.6642 | 17.3358 | 0 | 9 | 8 | 0 | 17 | 0.3358 | 2.5523 | Batch sheet report to Quality June 19. Index run 3 |
| 2026-06-22 | 5 | 46 | 295 | 28.6642 | 17.3358 | 0 | 0 | 17 | 0 | 17 | 0.3358 | 2.8882 |   |
| 2026-06-29 | 4 | 36.8 | 295 | 28.6642 | 8.1358 | 0 | 0 | 8 | 0 | 8 | 0.1358 | 3.024 | Independence Day, July 3 |
| 2026-07-06 | 5 | 46 | 295 | 19.0499 | 26.9501 | 0 | 0 | 23 | 0 | 23 | 3.9501 | 6.9741 | Batch sheet live July 7 |
| 2026-07-13 | 5 | 46 | 295 | 19.0499 | 26.9501 | 0 | 0 | 24 | 0 | 24 | 2.9501 | 9.9242 | Index report to Quality July 17 |
| 2026-07-20 | 5 | 46 | 295 | 19.0499 | 26.9501 | 0 | 0 | 0 | 14 | 14 | 12.9501 | 22.8743 | Amended reports where the extract was gone |
| 2026-07-27 | 5 | 46 | 295 | 19.0499 | 26.9501 | 0 | 0 | 0 | 0 | 0 | 26.9501 | 49.8244 | Quality sign-off by July 31 |
| 2026-08-03 | 5 | 46 | 295 | 19.0499 | 26.9501 | 0 | 0 | 0 | 0 | 0 | 26.9501 | 76.7745 | Unique dual indexes live August 3. Last week before the freeze |
| 2026-08-10 | 5 | 46 | 295 | 19.0499 | 26.9501 | 0 | 0 | 0 | 0 | 0 | 26.9501 | 103.725 | Freeze starts August 10 |
| 2026-08-17 | 5 | 46 | 295 | 19.0499 | 26.9501 | 0 | 0 | 0 | 0 | 0 | 26.9501 | 130.675 |   |
| Total |   | 745.2 |   | 408.525 | 336.675 | 12 | 100 | 80 | 14 | 206 |   |   |   |
| QP-07 average |   |   |   |   |   | 12 | 100 | 80 |   |   |   |   |   |
| Relief requested from Thomas's other duties, outside the hours above |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Amended results to write in May and June (extract still in the freezer, estimated wrong) |   |   |   |   |   |   |   | 61 |   |   |   |   |   |
| Hours at 20 minutes each |   |   |   |   |   |   |   | 20.3333 |   |   |   |   |   |
| Margin for the two validations, hours |   |   |   |   |   |   |   | 30 |   |   |   |   |   |
| Relief asked for, May 4 to July 17 (about 5 hours a week) |   |   |   |   |   |   |   | 50.3333 |   |   |   |   |   |
| Without it the amended reports wait until July 20. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Why the margin: if samples take as long to review as last July and August did (6.55 minutes, put it in F6), the running balance is about 31 hours short by July 3 and the index report would miss the August 7 cut-off. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| How it splits, April 29 to June 19: Thomas about 17 hours a week on change work and 3 on review, William 26 on review. June 22 to July 17: William leads the index validation and Thomas takes most of the review. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Plan**

| Order of work |   |   |   |
|---|---|---|---|
| Dates allow 10 business days for each Quality review (2 for class A) and the QP-07 freeze, August 10 to November 13. |   |   |   |
| When | What | Who | Done when |
| Now, before the next Friday | Stop the freezer clearance for extracts on the look-back list and all positives from June 30, 2025 on | Virginia Dominguez, Gloria Campbell | Nothing from the list is destroyed. Lasts until Quality closes the look-back |
| April 28 | Leadership meeting: decide the requests and the spend | Doris Hall, Jose Simmons, Virginia Dominguez | Decisions entered in the change register |
| April 29 | Order unique dual indexes sets A to D, index PCR modules, three flow cells | Gloria Campbell | Delivered by May 27 (4 weeks for the first order) |
| April 29 to May 11 | Job memory: request 30 GB a job, SPAdes limit from 56 to 28, automatic one-time rerun at 60 GB if a job runs out | Tuan McDonald, Thomas Bell | 24-sample reference set gives identical calls; Quality signs by May 8; live May 11; 8 jobs running at once |
| May 4 to August 2 | Interim check: RT-qPCR before release for non-regulated detections of 10 to 49 reads | Virginia Dominguez, Gloria Campbell | Entered in CAPA-26-004. Ends when unique dual indexes go live |
| May 5, 7 and 12 | RT-qPCR on the look-back extracts | Gloria Campbell | A result for every extract on the list |
| From May 14 | Notice to clients, then amended reports; offer of a retest where the extract is gone | Virginia Dominguez, Patricia Gordon, Thomas Bell | Every affected client told by May 22; amended reports out by June 12 (about 20 of the relief hours) |
| By May 15 | CAPA-26-004 reissued with index hopping as the main root cause | Gloria Campbell, Virginia Dominguez | Root cause and actions changed |
| April 29 to May 8 | Batch sheet protocol: form, exceptions, acceptance criteria. Includes ordering RT-qPCR when the run completes | Thomas Bell, Virginia Dominguez | Protocol signed |
| May 11 to June 5 | 1,000+ consecutive client samples reviewed both ways (about 1,180 expected) | Thomas Bell, William Holmes | No result the sheet passes is changed by one-by-one review; every difference explained |
| June 19 | Batch sheet report to Quality | Thomas Bell | Sign-off by July 6. Live July 7 with SOP-BI-014 rev 7 |
| Weeks of June 1, 8 and 15 | Three side-by-side index runs, full three-plate pools, with stored known positives and known false positives | Gloria Campbell | No client sample with 10 or more PvEV reads; all known positives still called; every difference tested by RT-qPCR |
| July 17 | Index validation report to Quality | William Holmes | Sign-off by July 31. Live August 3 |
| By July 17 | Stock of unique dual index plates for August to October ordered | Gloria Campbell | In the laboratory by July 31 |
| By July 31 | Leave, cover hours and the weekly sample limit for September 7 to October 30 agreed | Doris Hall, Patricia Gordon | On the calendar. No booking that takes a week over 846 samples |
| August 7 | Last day for any class B or C change to go live | Virginia Dominguez | If the batch sheet or the indexes are not live, the cover hours start September 7 |
| August 24 to October 30 | Weekly check: jobs waiting, samples waiting for review, submissions at business day 7 | William Holmes, Doris Hall | Cover starts when more than 300 samples wait for review |
| November 16 to February 2027 | CR-26-08 web form: build, validate, go live | Patricia Gordon, William Holmes, Thomas Bell | Live by February 26, 2027 |
| December 2026 | Decide on the third reviewer, the liquid handler and a LIMS from fall data | Doris Hall, Jose Simmons | Hire if the peak week needed more than 85% of reviewer hours, or forecast growth will; handler if unconfirmed detections stay at two or more a month |

**Sheet: Late causes**

| What is causing the late reports |   |   |   |   |   |
|---|---|---|---|---|---|
| From the LIMS, run and RT-qPCR exports. Stage times are calendar days, averaged over submissions. |   |   |   |   |   |
| 1. Where the time goes | Accepted Jun 30 to Aug 24 | Accepted Sep 25 to Oct 31 | Change | Accepted Nov 15 on |   |
| Accepted to start of sequencing | 5.4309 | 5.1367 | -0.2943 | 5.4784 |   |
| Sequencing and transfer | 1.9479 | 1.9545 | 0.0066 | 1.9512 |   |
| Pipeline: jobs submitted to run complete | 2.7052 | 4.4456 | 1.7405 | 2.1501 |   |
| Review: run complete to last sample closed | 2.0767 | 3.9124 | 1.8357 | 1.6134 |   |
| RT-qPCR after review (submissions that need it) | 2.715 | 3.3119 | 0.5968 | 3.3042 |   |
| Released on time | 0.8733 | 0.2166 |   | 0.927 |   |
| Submissions | 150 | 217 |   | 274 |   |
| 2. What each stage can take, client samples a week | Today | After the changes |   |   | Basis |
| Extraction | 940 | 940 |   |   | 10 plates a week |
| Sequencing | 846 | 846 |   |   | 3 runs of 3 plates |
| Pipeline | 602.178 | 1204.36 |   |   | 4 jobs at once, then 8 |
| Review | 501.976 | 1102.44 |   |   | 46 hours a week; minutes per sample from Scenarios |
| Busiest week: accepted 2025, base forecast 2026 | 604 | 830 |   |   | Review and pipeline are both below the 2026 peak today |
| 3. Last fall replayed with one thing changed | On time: all | No RT-qPCR | With RT-qPCR |   |   |
| As it ran | 0.5339 | 0.6488 | 0.0429 |   |   |
| Job memory (8 jobs at once) | 0.7696 | 0.913 | 0.1571 |   |   |
| Batch sheet | 0.832 | 0.9967 | 0.1286 |   |   |
| Unique dual indexes | 0.7995 | 0.9542 | 0.0476 |   |   |
| RT-qPCR ordered when the run completes | 0.5881 | 0.6488 | 0.3286 |   |   |
| Job memory and batch sheet | 0.9566 | 1 | 0.7714 |   |   |
| All four | 0.981 | 1 | 0.8889 |   | The replay gives 53% for last fall as it ran; the true figure is 50%. Treat the other rows as a few points high. |
| 4. Job log, September 8 to October 5, 2025 | Value |   |   |   |   |
| Jobs | 2005 |   |   |   |   |
| Median wait to start, hours | 46.7908 |   |   |   |   |
| Memory reserved per job, GB | 60 |   |   |   |   |
| Memory used, median, GB | 9.3138 |   |   |   |   |
| Memory used, 99 of 100 jobs below, GB | 25.9948 |   |   |   |   |
| Jobs over 30 GB (would rerun at 60 GB) | 13 |   |   |   |   |
| Largest job, GB | 50.0802 |   |   |   |   |
| Processor cores used, mean, of 8 reserved | 3.5079 |   |   |   |   |
| Memory on the node, MB | 250000 |   |   |   |   |
| Jobs that fit at 60 GB (61,440 MB) | 4 |   |   |   |   |
| Jobs that fit at 32 GB (32,768 MB) | 7 |   |   |   |   |
| Jobs that fit at 30 GB (30,720 MB) | 8 |   |   |   |   |
| 5. Review | Value |   |   |   |   |
| Minutes per sample in the export, as recorded | 10.6017 |   |   |   |   |
| Records left open for over an hour | 36 |   |   |   |   |
| Minutes per sample with those corrected | 5.8261 |   |   |   |   |
| Hours of review, highest week last fall | 46.6131 |   |   |   |   |
| Hours available a week | 46 |   |   |   |   |
| Weeks at 45 hours or more, September 22 to November 15 | 7 |   |   |   |   |
| Not detected calls | 9312 |   |   |   |   |
| Changed at review | 79 |   |   |   |   |
| with 1 to 9 on-panel reads | 53 |   |   |   |   |
| with no reads: dormant cherry wood, symptoms or a removed neighbor on the form | 26 |   |   |   |   |
| Not detected calls with no on-panel reads (go on the batch sheet) | 7755 |   |   |   |   |
| 6. Paperwork holds (CR-26-08) | Submissions | Samples |   |   |   |
| Duplicate sample IDs | 31 | 372 |   |   |   |
| Panel not selected | 18 | 278 |   |   |   |
| Sample count does not match form | 60 | 829 |   |   |   |
| Signature or PO missing | 10 | 109 |   |   |   |
| Tree/block IDs missing | 64 | 808 |   |   |   |
| All holds | 183 | 2396 |   |   |   |
| The 10-day clock starts at acceptance, after the hold ends (Schedule A, 2 and 3). |   |   |   |   |   |

**Sheet: Unconfirmed**

| What is causing the unconfirmed detections |   |   |   |   |   |
|---|---|---|---|---|---|
| All figures from the pipeline hits, RT-qPCR and LIMS exports, June 30, 2025 to March 2026. "Strong positive on a shared index" = 50,000 or more reads of the same target in the same run on a library with the same i7 or the same i5. |   |   |   |   |   |
| 1. Regulated detections of 10 to 49 reads | On an index shared with a strong positive | No shared strong positive | Total | Share on shared index |   |
| RT-qPCR did not amplify | 60 | 4 | 64 | 0.9375 |   |
| RT-qPCR confirmed | 3 | 34 | 37 | 0.0811 |   |
| Non-regulated, released as Detected with no RT-qPCR | 96 | 34 | 130 | 0.7385 |   |
| Failure rate in the regulated group (applied below) | 0.9524 | 0.1053 |   |   |   |
| Estimated wrong non-regulated detections already released | 91.4286 | 3.5789 | 95.0075 |   |   |
| 2. More reads on the shared index, more false reads (all on-panel targets) | Sample-targets | Share with 1 to 9 reads | Share with 10 to 49 reads | Share with 50+ reads | Reading |
| Reads of the target on libraries sharing an index: none to 100 | 22754 | 0.0126 | 0.0017 | 0.0216 |   |
| Reads of the target on libraries sharing an index: 100 to 1,000 | 2131 | 0.0122 | 0.0056 | 0.0727 |   |
| Reads of the target on libraries sharing an index: 1,000 to 10,000 | 3045 | 0.092 | 0.0056 | 0.0847 |   |
| Reads of the target on libraries sharing an index: 10,000 to 25,000 | 1015 | 0.4217 | 0.003 | 0.0887 |   |
| Reads of the target on libraries sharing an index: 25,000 to 50,000 | 529 | 0.6314 | 0.0113 | 0.0888 |   |
| Reads of the target on libraries sharing an index: 50,000 to 100,000 | 403 | 0.799 | 0.0174 | 0.1017 |   |
| Reads of the target on libraries sharing an index: 100,000 to 200,000 | 228 | 0.6974 | 0.2105 | 0.0789 |   |
| Reads of the target on libraries sharing an index: 200,000 to 400,000 | 130 | 0.4923 | 0.4385 | 0.0692 |   |
| Reads of the target on libraries sharing an index: over 400,000 | 69 | 0.058 | 0.8116 | 0.1304 | The low-read bands climb with the strength of the positive. True infections (50+) do not. |
| 3. The positive control as a tracer (PvEV is in no client plant) | Client samples | With any PvEV read | With 10+ PvEV reads | Mean PvEV reads |   |
| Share an index with a positive control | 1817 | 1810 | 1307 | 15.311 |   |
| Share no index with a positive control | 9261 | 0 | 0 | 0 |   |
| of those, next to the control on the extraction plate | 297 | 0 | 0 | 0 |   |
| No-template controls with 10+ reads: 6 of 135 plates as counted in the CAPA, 79 of 135 if PvEV is counted. |   |   |   |   |   |
| Rate: about 4 reads appear on each shared-index library for every 100,000 reads of the strong positive. |   |   |   |   |   |
| 4. What a 50-read threshold would have done (CR-26-06) | Confirmed by RT-qPCR | Of those, under 50 reads | Share lost |   |   |
| GLRaV-3 | 90 | 3 | 0.0333 |   |   |
| GRBV | 42 | 2 | 0.0476 |   |   |
| HSVd | 64 | 7 | 0.1094 |   |   |
| LChV-2 | 95 | 7 | 0.0737 |   |   |
| XDP (X-disease phytoplasma) | 102 | 18 | 0.1765 |   |   |
| All regulated targets | 393 | 37 | 0.0941 |   |   |
| 5. Unconfirmed regulated detections, expected | Last fall, actual | Fall 2026, no change | Fall 2026, unique dual indexes |   | Basis |
| Samples accepted late August to end of October | 4907 | 6915 | 6915 |   |   |
| From index hopping | 25 | 35.2303 | 1.7615 |   | Scaled by volume |
| From carryover between wells | 3 | 4.2276 | 4.2276 |   |   |
| Total | 28 | 39.4579 | 5.9891 |   |   |

**Sheet: Unconfirmed list**

| The 64 detections that RT-qPCR did not confirm |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sorted by RT-qPCR set. CAPA-26-004 looked at the first 14 from September 1 (marked). |   |   |   |   |   |   |   |   |   |   |   |   |
| RT-qPCR set | Sample | Target | HTS reads | Extraction plate | Ext. well | Library plate | Lib. well | Strongest positive on a shared index (reads) | Reads expected from index hopping | Strongest positive in a touching extraction well (reads) | Explained by | In CAPA table |
| 2025-07-24 | S060618 | GLRaV-3 | 10 | EX0124 | G2 | 038-L3 | F7 | 131839 | 5.3177 | 0 | Index hopping |   |
| 2025-07-24 | S060639 | GLRaV-3 | 10 | EX0124 | D5 | 038-L3 | F9 | 131839 | 5.2759 | 1 | Index hopping |   |
| 2025-07-24 | S060704 | GLRaV-3 | 14 | EX0124 | A9 | 038-L3 | C4 | 131839 | 5.2768 | 3 | Index hopping |   |
| 2025-07-24 | S060726 | GLRaV-3 | 16 | EX0124 | G11 | 038-L3 | A4 | 131839 | 5.2767 | 11 | Index hopping |   |
| 2025-07-29 | S060687 | HSVd | 25 | EX0125 | H9 | 039-L1 | C7 | 547000 | 22.0352 | 18 | Index hopping |   |
| 2025-07-31 | S060691 | HSVd | 15 | EX0125 | D10 | 039-L1 | C6 | 547000 | 22.0357 | 14 | Index hopping |   |
| 2025-07-31 | S060698 | HSVd | 14 | EX0125 | C11 | 039-L1 | C2 | 547000 | 22.0357 | 15 | Index hopping |   |
| 2025-07-31 | S060860 | HSVd | 19 | EX0126 | A1 | 039-L2 | C6 | 547000 | 22.0356 | 1629 | Index hopping |   |
| 2025-07-31 | S060862 | HSVd | 23 | EX0126 | C1 | 039-L2 | B5 | 547000 | 21.8852 | 1629 | Index hopping |   |
| 2025-07-31 | S060899 | HSVd | 31 | EX0126 | F10 | 039-L2 | F5 | 547000 | 22.4585 | 3 | Index hopping |   |
| 2025-07-31 | S060901 | HSVd | 42 | EX0126 | H10 | 039-L2 | C11 | 547000 | 22.0451 | 3 | Index hopping |   |
| 2025-07-31 | S060915 | HSVd | 15 | EX0126 | F12 | 039-L2 | A5 | 547000 | 22.667 | 3 | Index hopping |   |
| 2025-08-05 | S060840 | LChV-2 | 11 | EX0127 | E6 | 040-L1 | E3 | 162343 | 6.9865 | 11 | Index hopping |   |
| 2025-08-05 | S060849 | LChV-2 | 11 | EX0127 | F7 | 040-L1 | E8 | 162343 | 6.5324 | 11616 | Index hopping |   |
| 2025-08-21 | S061765 | HSVd | 10 | EX0137 | G7 | 044-L1 | D4 | 127313 | 8.4462 | 7 | Index hopping |   |
| 2025-09-09 | S062415 | LChV-2 | 12 | EX0145 | G2 | 047-L1 | B7 | 101117 | 4.0468 | 3 | Index hopping | Yes |
| 2025-09-09 | S062505 | LChV-2 | 10 | EX0146 | F1 | 047-L2 | B2 | 101117 | 4.0469 | 3 | Index hopping | Yes |
| 2025-10-07 | S064130 | HSVd | 21 | EX0163 | B7 | 053-L1 | C6 | 119071 | 4.7663 | 2 | Index hopping | Yes |
| 2025-10-07 | S064169 | HSVd | 17 | EX0163 | F11 | 053-L1 | G7 | 4 | 0.0002 | 119071 | Carryover | Yes |
| 2025-10-14 | S064736 | GRBV | 24 | EX0170 | D1 | 055-L2 | E1 | 4 | 0.0003 | 80649 | Carryover | Yes |
| 2025-10-21 | S064948 | HSVd | 15 | EX0174 | F10 | 057-L1 | B3 | 198950 | 8.4109 | 198950 | Index hopping | Yes |
| 2025-10-21 | S065015 | HSVd | 10 | EX0173 | B8 | 056-L2 | G9 | 147984 | 5.9241 | 5 | Index hopping | Yes |
| 2025-10-21 | S065113 | HSVd | 21 | EX0174 | C6 | 057-L1 | C1 | 198950 | 11.36 | 6 | Index hopping | Yes |
| 2025-10-21 | S065117 | HSVd | 19 | EX0174 | G6 | 057-L1 | E7 | 17 | 0.0012 | 84895 | Carryover | Yes |
| 2025-10-21 | S065133 | HSVd | 11 | EX0174 | G8 | 057-L1 | B12 | 198950 | 8.4109 | 7 | Index hopping | Yes |
| 2025-10-23 | S065511 | GLRaV-3 | 17 | EX0177 | F11 | 058-L1 | D4 | 182731 | 7.316 | 0 | Index hopping | Yes |
| 2025-10-23 | S065520 | GLRaV-3 | 10 | EX0178 | A1 | 058-L2 | D3 | 182731 | 7.3211 | 5 | Index hopping | Yes |
| 2025-10-28 | S065167 | LChV-2 | 11 | EX0181 | F4 | 059-L2 | D5 | 157570 | 6.3088 | 12 | Index hopping | Yes |
| 2025-10-28 | S065175 | LChV-2 | 12 | EX0181 | F5 | 059-L2 | G4 | 208774 | 8.3576 | 11 | Index hopping | Yes |
| 2025-10-28 | S065750 | LChV-2 | 12 | EX0180 | A8 | 059-L1 | G10 | 208774 | 8.3575 | 10 | Index hopping |   |
| 2025-10-28 | S065754 | LChV-2 | 24 | EX0180 | E8 | 059-L1 | D7 | 208774 | 14.6631 | 10 | Index hopping |   |
| 2025-10-28 | S065755 | LChV-2 | 10 | EX0180 | F8 | 059-L1 | G2 | 208774 | 8.3582 | 24 | Index hopping |   |
| 2025-10-28 | S065758 | LChV-2 | 10 | EX0180 | A9 | 059-L1 | E7 | 208774 | 8.3557 | 12 | Index hopping |   |
| 2025-10-28 | S065766 | LChV-2 | 15 | EX0180 | E10 | 059-L1 | G3 | 208774 | 8.4736 | 9 | Index hopping |   |
| 2025-10-30 | S065874 | LChV-2 | 11 | EX0182 | C6 | 059-L3 | G7 | 208774 | 8.3557 | 0 | Index hopping |   |
| 2025-10-30 | S065948 | XDP | 14 | EX0183 | G3 | 060-L1 | C1 | 109311 | 5.099 | 1 | Index hopping |   |
| 2025-11-04 | S066078 | HSVd | 14 | EX0186 | G7 | 061-L1 | C1 | 182620 | 7.475 | 30972 | Index hopping |   |
| 2025-11-04 | S066099 | XDP | 14 | EX0184 | A5 | 060-L2 | A12 | 109311 | 4.3731 | 0 | Index hopping |   |
| 2025-11-04 | S066287 | HSVd | 10 | EX0186 | C7 | 061-L1 | E1 | 182620 | 7.4754 | 13955 | Index hopping |   |
| 2025-11-06 | S066070 | LChV-2 | 12 | EX0188 | F11 | 061-L3 | C12 | 155812 | 6.2354 | 9 | Index hopping |   |
| 2025-11-06 | S066498 | LChV-2 | 15 | EX0188 | C8 | 061-L3 | D10 | 155812 | 6.2358 | 0 | Index hopping |   |
| 2025-11-06 | S066509 | LChV-2 | 11 | EX0188 | F9 | 061-L3 | C9 | 155812 | 6.2354 | 67 | Index hopping |   |
| 2025-11-06 | S066517 | HSVd | 11 | EX0188 | E12 | 061-L3 | H9 | 182620 | 8.5521 | 0 | Index hopping |   |
| 2026-01-06 | S068599 | HSVd | 15 | EX0216 | D10 | 073-L2 | E9 | 261270 | 10.4583 | 2 | Index hopping |   |
| 2026-01-06 | S068651 | HSVd | 18 | EX0216 | G4 | 073-L2 | B5 | 261270 | 10.541 | 31 | Index hopping |   |
| 2026-01-06 | S068653 | HSVd | 21 | EX0216 | A5 | 073-L2 | E8 | 261270 | 10.458 | 23137 | Index hopping |   |
| 2026-02-24 | S069969 | GLRaV-3 | 11 | EX0236 | B9 | 008-L2 | C3 | 126436 | 5.0583 | 10 | Index hopping |   |
| 2026-03-03 | S070374 | GLRaV-3 | 41 | EX0239 | G2 | 010-L1 | B2 | 4 | 0.0003 | 90099 | Carryover |   |
| 2026-03-10 | S070503 | LChV-2 | 12 | EX0241 | F2 | 011-L1 | H6 | 79712 | 3.1908 | 8 | Index hopping |   |
| 2026-03-17 | S070942 | HSVd | 25 | EX0247 | E1 | 013-L2 | G6 | 433809 | 17.3572 | 26 | Index hopping |   |
| 2026-03-17 | S070949 | HSVd | 13 | EX0247 | D2 | 013-L2 | H4 | 433809 | 17.3622 | 25 | Index hopping |   |
| 2026-03-17 | S070951 | HSVd | 26 | EX0247 | F2 | 013-L2 | F6 | 433809 | 17.3571 | 25 | Index hopping |   |
| 2026-03-17 | S070952 | HSVd | 19 | EX0247 | G2 | 013-L2 | H10 | 433809 | 17.362 | 433809 | Index hopping |   |
| 2026-03-17 | S070956 | HSVd | 14 | EX0247 | C3 | 013-L2 | H9 | 433809 | 17.3622 | 13 | Index hopping |   |
| 2026-03-17 | S070960 | HSVd | 17 | EX0247 | G3 | 013-L2 | E6 | 433809 | 17.3575 | 26 | Index hopping |   |
| 2026-03-17 | S070961 | HSVd | 22 | EX0247 | H3 | 013-L2 | B6 | 433809 | 17.3573 | 19 | Index hopping |   |
| 2026-03-19 | S070924 | HSVd | 14 | EX0247 | H8 | 013-L2 | D6 | 433809 | 17.3576 | 23 | Index hopping |   |

… (9 more rows in the original file)

**Sheet: Look-back list**

| Look-back: non-regulated detections of 10 to 49 reads released without RT-qPCR |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Extracts are kept 210 days from release and cleared on the first Friday past that date. "In freezer" follows the hold date on Assumptions. Status is worked out from the schedule: please check it against the freezer log. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sample | Submission | Client | Crop | Target | Reads | Library plate and well | Strong positive reads on a shared index | Reads expected from index hopping | Index artifact likely? | Result released as | Released | Cleared from freezer | Extract status |
| S060234 | SUB-0414 | C-1022 | Hop | ApMV | 10 | 037-L1 B9 | 131236 | 5.2494 | Likely | Detected | 2025-07-14 | 2026-02-13 | Destroyed |
| S060264 | SUB-0418 | C-1052 | Apple | ApMV | 12 | 037-L1 F7 | 126939 | 5.0776 | Likely | Detected | 2025-07-14 | 2026-02-13 | Destroyed |
| S060321 | SUB-0422 | C-1067 | Apple | ApMV | 14 | 037-L1 C9 | 134506 | 5.3802 | Likely | Detected | 2025-07-15 | 2026-02-13 | Destroyed |
| S060336 | SUB-0422 | C-1067 | Apple | ApMV | 10 | 037-L2 F1 | 139308 | 5.5723 | Likely | Detected | 2025-07-15 | 2026-02-13 | Destroyed |
| S060529 | SUB-0438 | C-1031 | Hop | HLVd | 35 | 038-L1 C6 | 3132 | 0.1253 | Unlikely | Detected | 2025-07-22 | 2026-02-20 | Destroyed |
| S060682 | SUB-0447 | C-1058 | Hop | HLVd | 11 | 039-L1 B7 | 38565 | 1.5426 | Unlikely | Detected | 2025-08-01 | 2026-03-06 | Destroyed |
| S060867 | SUB-0458 | C-1031 | Hop | HLVd | 11 | 039-L2 C5 | 41324 | 1.653 | Unlikely | Detected | 2025-08-01 | 2026-03-06 | Destroyed |
| S061063 | SUB-0472 | C-1014 | Cherry | PNRSV | 11 | 040-L3 C3 | 0 | 0 | Unlikely | Detected | 2025-08-04 | 2026-03-06 | Destroyed |
| S061251 | SUB-0486 | C-1031 | Hop | HLVd | 21 | 041-L1 H11 | 53901 | 2.156 | Likely | Detected | 2025-08-07 | 2026-03-06 | Destroyed |
| S061228 | SUB-0484 | C-1031 | Hop | HLVd | 12 | 042-L2 E6 | 187313 | 7.4925 | Likely | Detected | 2025-08-13 | 2026-03-13 | Destroyed |
| S061237 | SUB-0484 | C-1031 | Hop | HLVd | 19 | 042-L2 G9 | 133083 | 5.3233 | Likely | Detected | 2025-08-13 | 2026-03-13 | Destroyed |
| S061444 | SUB-0501 | C-1058 | Hop | HLVd | 18 | 041-L3 C3 | 189027 | 7.5611 | Likely | Detected | 2025-08-12 | 2026-03-13 | Destroyed |
| S061446 | SUB-0501 | C-1058 | Hop | HLVd | 10 | 042-L1 B2 | 132657 | 5.3063 | Likely | Detected | 2025-08-12 | 2026-03-13 | Destroyed |
| S061520 | SUB-0506 | C-1022 | Hop | HLVd | 19 | 042-L2 D6 | 187303 | 7.4921 | Likely | Detected | 2025-08-13 | 2026-03-13 | Destroyed |
| S061529 | SUB-0506 | C-1022 | Hop | HLVd | 15 | 042-L2 C9 | 322103 | 12.8841 | Likely | Detected | 2025-08-13 | 2026-03-13 | Destroyed |
| S061285 | SUB-0489 | C-1058 | Hop | HLVd | 24 | 043-L1 H7 | 215603 | 8.6241 | Likely | Detected | 2025-08-18 | 2026-03-20 | Destroyed |
| S061291 | SUB-0489 | C-1058 | Hop | HLVd | 17 | 043-L1 H10 | 222242 | 8.8897 | Likely | Detected | 2025-08-18 | 2026-03-20 | Destroyed |
| S061294 | SUB-0489 | C-1058 | Hop | HLVd | 16 | 043-L1 H6 | 219466 | 8.7786 | Likely | Detected | 2025-08-18 | 2026-03-20 | Destroyed |
| S061627 | SUB-0515 | C-1058 | Hop | HLVd | 10 | 043-L2 E1 | 193405 | 7.7362 | Likely | Detected | 2025-08-18 | 2026-03-20 | Destroyed |
| S061651 | SUB-0516 | C-1046 | Apple | ACLSV | 14 | 043-L1 C4 | 2 | 0.0001 | Unlikely | Detected | 2025-08-18 | 2026-03-20 | Destroyed |
| S061654 | SUB-0517 | C-1058 | Hop | HLVd | 10 | 043-L2 H5 | 215278 | 8.6111 | Likely | Detected | 2025-08-18 | 2026-03-20 | Destroyed |
| S061656 | SUB-0518 | C-1022 | Hop | HLVd | 13 | 043-L2 C1 | 189799 | 7.592 | Likely | Detected | 2025-08-18 | 2026-03-20 | Destroyed |
| S061663 | SUB-0519 | C-1031 | Hop | ApMV | 24 | 044-L2 B6 | 550490 | 22.0196 | Likely | Detected | 2025-08-21 | 2026-03-20 | Destroyed |
| S061683 | SUB-0521 | C-1014 | Apple | ApMV | 14 | 044-L1 B4 | 550500 | 22.02 | Likely | Detected | 2025-08-19 | 2026-03-20 | Destroyed |
| S061684 | SUB-0521 | C-1014 | Apple | ApMV | 41 | 044-L1 B3 | 550473 | 22.0189 | Likely | Detected | 2025-08-19 | 2026-03-20 | Destroyed |
| S061688 | SUB-0521 | C-1014 | Apple | ApMV | 32 | 044-L1 A10 | 550166 | 22.0066 | Likely | Detected | 2025-08-19 | 2026-03-20 | Destroyed |
| S061690 | SUB-0521 | C-1014 | Apple | ApMV | 21 | 044-L1 B2 | 550493 | 22.0197 | Likely | Detected | 2025-08-19 | 2026-03-20 | Destroyed |
| S061721 | SUB-0524 | C-1046 | Apple | ApMV | 28 | 044-L1 G10 | 550170 | 22.0068 | Likely | Detected | 2025-08-19 | 2026-03-20 | Destroyed |
| S061885 | SUB-0537 | C-1067 | Apple | ApMV | 13 | 044-L2 B3 | 550501 | 22.02 | Likely | Detected | 2025-08-21 | 2026-03-20 | Destroyed |
| S061766 | SUB-0529 | C-1031 | Hop | ApMV | 12 | 044-L1 B7 | 550502 | 22.0201 | Likely | Detected | 2025-08-22 | 2026-03-27 | Destroyed |
| S061767 | SUB-0529 | C-1031 | Hop | ApMV | 20 | 044-L1 B8 | 550494 | 22.0198 | Likely | Detected | 2025-08-22 | 2026-03-27 | Destroyed |
| S061987 | SUB-0542 | C-1031 | Hop | HLVd | 10 | 045-L1 D2 | 563462 | 22.5385 | Likely | Detected | 2025-08-28 | 2026-03-27 | Destroyed |
| S061988 | SUB-0542 | C-1031 | Hop | HLVd | 15 | 045-L1 E11 | 555923 | 22.2369 | Likely | Detected | 2025-08-28 | 2026-03-27 | Destroyed |
| S061993 | SUB-0542 | C-1031 | Hop | HLVd | 31 | 045-L1 H6 | 551993 | 22.0797 | Likely | Detected | 2025-08-28 | 2026-03-27 | Destroyed |
| S062052 | SUB-0549 | C-1080 | Hop | HLVd | 20 | 045-L2 D6 | 551388 | 22.0555 | Likely | Detected | 2025-08-29 | 2026-04-03 | Destroyed |
| S062078 | SUB-0552 | C-1031 | Hop | HLVd | 29 | 045-L3 A6 | 550588 | 22.0235 | Likely | Detected | 2025-09-02 | 2026-04-03 | Destroyed |
| S062079 | SUB-0552 | C-1031 | Hop | HLVd | 20 | 045-L3 E6 | 595579 | 23.8232 | Likely | Detected | 2025-09-02 | 2026-04-03 | Destroyed |
| S062081 | SUB-0552 | C-1031 | Hop | HLVd | 16 | 045-L3 H6 | 550606 | 22.0242 | Likely | Detected | 2025-09-02 | 2026-04-03 | Destroyed |
| S062117 | SUB-0555 | C-1058 | Hop | HLVd | 20 | 045-L3 F6 | 550597 | 22.0239 | Likely | Detected | 2025-09-05 | 2026-04-10 | Destroyed |
| S062128 | SUB-0555 | C-1058 | Hop | HLVd | 19 | 045-L3 B6 | 550597 | 22.0239 | Likely | Detected | 2025-09-05 | 2026-04-10 | Destroyed |
| S062616 | SUB-0585 | C-1022 | Hop | HLVd | 16 | 047-L3 F9 | 1 | 0 | Unlikely | Detected | 2025-09-10 | 2026-04-10 | Destroyed |
| S062928 | SUB-0607 | C-1067 | Apple | ApMV | 26 | 049-L1 E3 | 1 | 0 | Unlikely | Detected | 2025-09-16 | 2026-04-17 | In freezer |
| S063143 | SUB-0624 | C-1014 | Apple | ApMV | 15 | 051-L1 C1 | 278099 | 11.124 | Likely | Detected | 2025-09-25 | 2026-04-24 | In freezer |
| S063351 | SUB-0639 | C-1014 | Apple | ACLSV | 22 | 050-L2 B9 | 1511 | 0.0604 | Unlikely | Detected | 2025-09-23 | 2026-04-24 | In freezer |
| S063363 | SUB-0641 | C-1080 | Hop | HLVd | 19 | 050-L2 G9 | 2532 | 0.1013 | Unlikely | Detected | 2025-09-23 | 2026-04-24 | In freezer |
| S063536 | SUB-0652 | C-1080 | Hop | ApMV | 12 | 051-L1 C6 | 278101 | 11.124 | Likely | Detected | 2025-09-25 | 2026-04-24 | In freezer |
| S063544 | SUB-0652 | C-1080 | Hop | ApMV | 24 | 051-L1 C2 | 278088 | 11.1235 | Likely | Detected | 2025-09-25 | 2026-04-24 | In freezer |
| S063088 | SUB-0619 | C-1022 | Hop | ApMV | 12 | 051-L2 C4 | 278101 | 11.124 | Likely | Detected | 2025-09-26 | 2026-05-01 | In freezer |
| S063089 | SUB-0619 | C-1022 | Hop | ApMV | 11 | 051-L2 C5 | 278102 | 11.1241 | Likely | Detected | 2025-09-26 | 2026-05-01 | In freezer |
| S063654 | SUB-0662 | C-1080 | Hop | ApMV | 11 | 051-L2 C8 | 278102 | 11.1241 | Likely | Detected | 2025-09-26 | 2026-05-01 | In freezer |
| S063664 | SUB-0662 | C-1080 | Hop | ApMV | 13 | 051-L2 C11 | 278100 | 11.124 | Likely | Detected | 2025-09-26 | 2026-05-01 | In freezer |
| S063674 | SUB-0664 | C-1084 | Apple | ApMV | 16 | 051-L2 C12 | 278098 | 11.1239 | Likely | Detected | 2025-09-29 | 2026-05-01 | In freezer |
| S063694 | SUB-0664 | C-1084 | Apple | ApMV | 10 | 051-L3 C4 | 313987 | 12.5595 | Likely | Detected | 2025-09-29 | 2026-05-01 | In freezer |
| S063721 | SUB-0665 | C-1031 | Hop | ApMV | 12 | 051-L3 E4 | 313984 | 12.5594 | Likely | Detected | 2025-09-29 | 2026-05-01 | In freezer |
| S063734 | SUB-0666 | C-1052 | Apple | ApMV | 17 | 051-L3 A4 | 313987 | 12.5595 | Likely | Detected | 2025-09-29 | 2026-05-01 | In freezer |
| S064039 | SUB-0688 | C-1058 | Hop | ApMV | 11 | 052-L3 E1 | 73554 | 2.9422 | Likely | Detected | 2025-10-02 | 2026-05-01 | In freezer |
| S064380 | SUB-0717 | C-1052 | Apple | ApMV | 10 | 054-L1 H3 | 122168 | 4.8867 | Likely | Detected | 2025-10-07 | 2026-05-08 | In freezer |

… (73 more rows in the original file)

… (2 more sheets in the original file: Risks, Method)
