# Review the residential peak demand study: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/15-computing-and-math/15-2041.00-statisticians/8958-demanding-review-the-residential-peak-demand-study/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the second round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/15-computing-and-math/15-2041.00-statisticians/8958-demanding-review-the-residential-peak-demand-study/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [LR-2026-03\_Review\_Workbook.xlsx](output/LR-2026-03_Review_Workbook.xlsx) · Excel workbook, 2.0 MB
- [Memo\_Willis\_LR-2026-03\_Review.docx](output/Memo_Willis_LR-2026-03_Review.docx) · Word document, 152 KB

## The covering note the AI wrote with it

I have finished the review of LR-2026-03: a four-page memorandum to Mr. Willis and a supporting workbook. My advice is that the twelve demands and their average should not be filed.

**Send one request now, ahead of the memo.** January 2025 hourly meter data are reduced to daily totals on 1 August, and a hold takes five working days. The written hold should go to AMI Operations at once. Friday, 24 July is the last possible day and leaves no slack. The wording is in the workbook, sheet "Dates", and asks for written confirmation by 30 July. Load Research should check that it arrives.

| 12-month average | Report | Supported by this review |
|---|---|---|
| Demand | 410.6 MW | 390.7 MW |
| Margin at 90% confidence | ±2.0% | ±13.7% (±54 MW) |

- **Precision:** the program treated 272 accounts at only 14 substations as if they were independent, and the twelve months as separate samples. By my calculation no month meets the ±10% standard.
- **Level:** my best estimate is that the report is 20 MW too high (90% range about 4 to 36), or about $6 million a year (about $1 to $11 million). The errors are certain; their size is an estimate from the same 14 substations. Most of it (16.5 MW) comes from reading the wrong hour at five substations on Central time. The rest comes from discarding genuine zero readings and from faulty weights.
- **Mr. Harris's proposal:** I advise against it. Ten more accounts at each of the same 14 substations would only move ±13.7% to ±13.4%.
- **A better course:** draw 1,500 existing meters at random across the whole system. The extract has no internal charge and can be back before the cost model closes on 28 August. I expect about ±2% on the average and ±3% in each month. The memo asks Mr. Willis to approve this by Monday, 27 July, so that the list can go out on 29 July.
- **What the draw needs first:** a current billing list of every Rate RS account, because the folder holds only 2023 counts. The memo has Mr. Novak request it by 24 July, for delivery by 28 July. The papers do not say who keeps the billing system or how long a list takes. If it is late, the draw can slip to 7 August at the latest.

**Points to know before it goes out**
- The papers do not state the county time zones; I took them from the federal rules. The January substation load records confirm them directly. The July records, read alone, would not show the shift. The corrections for May to October (3.3 of the 16.5 MW) therefore rest on the county time zones and the metering notes, and the witness should expect a question on this.
- The files hold no 2025 demands for the 75 accounts passed over in 2023. The memo gives a range for the 18 seasonal accounts (3.4 MW either way). For the other 57 it gives only a rate, 5.1 MW for each 10% difference in their peak use per kWh; their actual effect is unknown.
- Bronston accounts for about half the spread between substations, and its peak-day readings look unusually high. I found no error and kept it. The memo has Mr. Novak ask AMI Operations on 29 July to check Bronston and Greensburg, with a reply due 12 August; the wording is on sheet "Dates".
- The testimony paragraph describes the present sample and its corrected figures. If the new sample is used, the paragraph must be rewritten, not just renumbered. The sample description, every figure, the statement on the 10% standard and the account of who was left out would all change.

**For you to complete:** the memo is dated 22 July 2026, and the "From" line is blank for the reviewer's name. The action table commits that reviewer to checking the new sample and estimates.

The workbook reproduces every figure in the report's results tables. Its "Memo trace" sheet links the memo's calculated numbers to their cells and names the paper behind each quoted one.

Files are in output/:
- Memo_Willis_LR-2026-03_Review.docx
- LR-2026-03_Review_Workbook.xlsx
