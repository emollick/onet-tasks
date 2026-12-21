# Choose ten fields for a member risk score: what the team of AIs handed in

[The task itself, and the first try](../../../jobs/15-computing-and-math/15-2051.00-data-scientists/21824-demanding-choose-ten-fields-for-a-member-risk-score/) · [the team of AIs](../../README.md) · [all the folders](../README.md)

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work, revised it and graded it, and no person has checked it.

This is the work as it stood after the first round of reviewers. The first try, the request and the files that came with it are on [the page of the task](../../../jobs/15-computing-and-math/15-2051.00-data-scientists/21824-demanding-choose-ten-fields-for-a-member-risk-score/). What the reviewers asked for, and what the AI said it did about each point, are in [the tables](../../../data/factory_points.csv).

## The files

Files ([all of them as text](handed-in-as-text.md)):

- [code/README.md](output/code/README.md) · text, 4 KB
- [code/build\_workbook.py](output/code/build_workbook.py) · Python code, 28 KB
- [code/reasons.py](output/code/reasons.py) · Python code, 12 KB
- [code/requirements.txt](output/code/requirements.txt) · text, 1 KB
- [code/riskfields.py](output/code/riskfields.py) · Python code, 9 KB
- [code/run\_analysis.py](output/code/run_analysis.py) · Python code, 16 KB
- [risk\_score\_fields\_2027.xlsx](output/risk_score_fields_2027.xlsx) · Excel workbook, 48 KB
- [risk\_score\_memo\_trustees.docx](output/risk_score_memo_trustees.docx) · Word document, 40 KB

## The covering note the AI wrote with it

Denise,

Attached are the workbook, the two-page trustee memo and the code. Two of your three points are met; the c-statistic is not.

| Your point | Result |
|---|---|
| Ten fields at most | Met: ten |
| $25,000 a year at most | Met: $24,585, plus $3,500 one-off set-up from reserves |
| c-statistic no worse than 0.93 | **Not met: 0.83 on the January 2025 file; 0.82 and 0.74 in two earlier years** |

**Why not 0.93.** The pilot was tested on records that had been updated after the events it was predicting. On the real January 2025 file it scored 0.73. The memo explains this in words you can repeat to trustees. Please don't promise them 0.83 every January. Roughly 0.74 to 0.83 is what to expect.

**Ann's calls.** On the January 2025 file, 100 of my 200 people went on to have an event, against 64 for the pilot. Another 92 had no event, and 8 had lost eligibility. Two earlier years gave 95 and 83, so I would plan on 80 to 115.

**What the limits cost.** Going past them found one to three more people in 200. The best cheaper choice is hospital messages alone, at $14,385. It found 87, so the pharmacy file adds 13 people for $10,200. In the two earlier years it added about 7 a year.

**The questionnaire.** It has not earned a place in this score. Adding it breaks the budget. Using it instead of the hospital messages drops the list from 100 to 85. One question, on general health, does predict events, but seven in ten adults do not return the form.

**Before November 10**
1. **Contracts.** The memo asks trustees to approve the pharmacy and hospital message contracts. The pharmacy contract must be in force on January 1.
2. **Late December hospital messages.** The state grant ends December 31, and the score runs on January 5. Please ask Sanjay or Two Rivers whether messages for the last days of December will still be delivered in January under the grant. If not, the hospital contract must also start on January 1. The $24,585 already allows for a full year.
3. **Budget margin.** It is only $415. We would pass the limit at 6,436 covered lives; you average 6,243.
4. **Legal question, not in the memo.** Item 7 of the questionnaire asks about family medical history, and the Fund pays $5 for the form. As I understand it, federal genetic-information law (GINA) restricts health plans from rewarding people for that. Please ask Fund counsel before the next mailing.
5. **Privacy.** Sheet 4 of the workbook lists members with their health details. Keep it out of the trustees' packet.

**Two things to know**
- The weights come from the 2022 and 2023 records only, so January 2025 is a fair test. Load them exactly as shown on sheet 2.
- Please ask Sanjay to keep a dated copy of every January file. The free chronic condition count could then be tested fairly later.

Wei

Attached:
- risk_score_fields_2027.xlsx
- risk_score_memo_trustees.docx
- code folder (start with README.md)
