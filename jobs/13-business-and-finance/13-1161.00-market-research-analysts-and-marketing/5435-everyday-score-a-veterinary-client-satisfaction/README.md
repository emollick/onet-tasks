# Score a veterinary client satisfaction survey wave

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Market Research Analysts and Marketing Specialists](../README.md) › everyday assignment for O\*NET task 5435

> **O\*NET task:** Measure and assess customer and employee satisfaction.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Clean, weight and test a quarterly pet-owner satisfaction survey for five veterinary hospitals, code the comments, and build the results workbook with a plain-language readout. |
|:---|:---|
| Employer (invented) | Lark Bunting Research LLC, Fort Collins, CO |
| To hand over | Excel workbook |
| Time a person needs from scratch | **13 hours** (three estimates: 12, 13, 14) |
| Left for a person after the AI | **6 minutes**, so 99.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 6 minutes, 6 minutes, 8 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket LBR-1187**  
> **Project:** 2614, Larimer-Weld Veterinary Partners (LWVP) client satisfaction tracker  
> **Type:** Wave scoring  
> **Opened by:** Svetlana Fowler, Monday, June 15, 2026, 10:05 am  
> **Assigned to:** Josiah Tran  
> **Due:** Wednesday, June 17, 2026, 3:00 pm
>
> **Q2 2026 results book**
>
> Q2 fieldwork closed Friday. Clean, weight, score and test the wave, code the comments, and build the Q2 results book. It goes to Dennis Nelson, LWVP's director of operations, who takes it into his meeting with the five hospital managers on Thursday, June 18.
>
> Requirements:
>
> 1. Follow the scoring spec, version 4, at every step.
> 2. Use the same seven tabs, in the same order and layout, as the Q1 book Anita built. The previous wave for all tests is Q1 2026. Carry the Trend tab forward one wave.
> 3. Code every comment from a valid respondent by reading it. Do not code by keyword search alone.
> 4. Write the Readout for Dennis and the managers. It is the tab they read first, and for some of them the only one. It has to be ready to send as written.
> 5. Keep unrounded values in the cells and format them to whole numbers. No links to other files.
> 6. The Data tab must reproduce the Results tab. I will recalculate several figures from it before this goes out.
>
> **Hand over:** one Excel file, `LWVP_Q2-2026_results_book.xlsx`.
>
> **Attached:**
> - LWVP_Q2-2026_raw_export.csv
> - LWVP_Q2-2026_client_counts_and_sends.xlsx
> - LWVP_Q2-2026_questionnaire_data_map.docx
> - LWVP_scoring_spec_v4.docx
> - LWVP_Q1-2026_results_book.xlsx
> - Field_close_note_2026-06-15.eml
>
> S. Fowler

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Field\_close\_note\_2026-06-15.eml](inputs/Field_close_note_2026-06-15.eml) · email, 2 KB
- [LWVP\_Q1-2026\_results\_book.xlsx](inputs/LWVP_Q1-2026_results_book.xlsx) · Excel workbook, 58 KB
- [LWVP\_Q2-2026\_client\_counts\_and\_sends.xlsx](inputs/LWVP_Q2-2026_client_counts_and_sends.xlsx) · Excel workbook, 6 KB
- [LWVP\_Q2-2026\_questionnaire\_data\_map.docx](inputs/LWVP_Q2-2026_questionnaire_data_map.docx) · Word document, 38 KB
- [LWVP\_Q2-2026\_raw\_export.csv](inputs/LWVP_Q2-2026_raw_export.csv) · CSV table, 108 KB
- [LWVP\_scoring\_spec\_v4.docx](inputs/LWVP_scoring_spec_v4.docx) · Word document, 41 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LWVP\_Q2-2026\_results\_book.xlsx](output/LWVP_Q2-2026_results_book.xlsx) · Excel workbook, 67 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Svetlana,
>
> The Q2 results book is ready: seven tabs in the Q1 order and layout, values only, no links to other files.
>
> **What it says**
> - **Goals:** LWVP missed all three. Overall satisfaction was 83% against a goal of 88%. Net Promoter Score (NPS) was 63 against 70. Windsor's NPS was 30, below the hospital floor of 60.
> - **Change from Q1:** both group scores fell significantly. Windsor is the only hospital where either one did.
> - **Windsor:** getting an appointment fell to 50%, and 16 of its 37 usable comments are about availability.
> - **Other hospitals:** Boyd Lake's weak spot is cost. West Greeley rose significantly on explaining cost, to 88%. Drake Road trails the others on follow-up, and Wellington's NPS of 86 is the best in the group.
>
> **Sample:** 648 records came in and 563 are valid. Removed, in spec order:
>
> | Reason | Records |
> |---|---|
> | Preview or test | 7 |
> | Visit outside the window | 11 |
> | Screened out | 9 |
> | Incomplete | 38 |
> | Under 45 seconds | 6 |
> | Repeat client | 14 |
>
> FTC records are counted as Drake Road.
>
> **Checks:** my scoring code reproduced Q1's scores, importance figures and hospital-against-the-others flags from Anita's Data tab. Recalculating every Q2 score and base from the new Data tab matched the Results tab.
>
> **Please look at these**
> 1. **New comment code:** I opened code 15, "Booking app (NEW)". It has 11 comments, from all five hospitals.
> 2. **Coding calls:** "Hire more vets!!" is under Other, because the client doesn't mention availability. The comment about online booking showing nothing for three weeks is under availability and phone, not the app.
> 3. **Windsor's vet:** the Readout says the drop came in the quarter Windsor lost a vet, not that the loss caused it. Satisfaction there was 88% for visits before April 17 (34 responses) and 60% from then on (87 responses). That split isn't in the book, but you can get it from the Data tab.
> 4. **Close call:** Boyd Lake's gain on the vet's explanation only just passes the test (z = 2.00 against 1.96).
> 5. **Byline:** the Readout says "Prepared by Josiah Tran, June 17, 2026". Change it if that's wrong.
> 6. **Client comments:** the Data tab has them word for word, as the spec requires, and some could identify a client. Keep that in mind if Dennis forwards the whole file.
>
> The file is `output/LWVP_Q2-2026_results_book.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 6 minutes | 1 | 1 |
| Without it | 15 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I recalculated the scores and tests from the raw survey file and they match. The summary skips a few declines, but Windsor's serious drop and its cause are plain, the advice stands, and the tables show the rest.
- **Nothing** (the middle answer). I recalculated the cleaning, scores and significance marks from the raw survey, and they match. The summary skips some declines at Windsor, but its main message and advice are right, and the other tabs show them.
- **Nothing**. The scores and significance marks I recalculated match the raw survey data, and the summary's main message and advice are right. It skips a few further declines, but the Results tab shows them and they change no priority.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **12 minutes**. Add Windsor's three missing significant changes and the group's drop in being seen on time to their Readout paragraphs, trimming other wording to stay within 90 words each.
- **15 minutes** (counts). Add the missing significant declines to the Windsor and group paragraphs, checking figures against the Results tab, and trim other wording so each stays within 90 words.
- **15 minutes**. Rewrite the Readout's Windsor and group paragraphs to report the missing significant declines, using figures from the Results and Trend tabs, trimming other wording to stay within 90 words each.

**Confirmed mistakes**

Mistakes that matter:

1. The Readout omits significant declines. Windsor's paragraph leaves out likely to return (94% to 76%), visits with a problem (13% to 26%) and technician handling (97% to 89%). The group paragraph leaves out being seen on time (84% to 76%). *(missing)*

The verdict: The cleaning, weights, scores, significance marks and priorities all reproduce from the raw data, and the comment coding is sound. The one weakness is the Readout, which omits several significant declines, mostly at Windsor, that managers reading only that page would miss.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | about the same | better |
| Clarity | about the same | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Cleaning, weights, scores and significance marks all reproduce exactly from the raw export, and the comments are carefully hand-coded, including a new booking-app code. | Cleaning counts, scores and significance marks all matched when recalculated from the raw export, and the comments are sensibly coded, including a new booking app code. | Cleaning, weights, percentage scores and their significance marks all reproduce exactly from the raw export, and comments are sensibly coded, including a new booking-app code. |
| What holds it back | The Readout leaves out several significant declines, notably Windsor's drop in likely to return and rise in problems, and the group's fall in being seen on time. | The Readout leaves out Windsor's significant falls in likely to return and technician handling, its rise in problems, and the group's drop in being seen on time. | The Readout leaves out significant declines, notably Windsor's fall in likely to return and its doubled problem rate, which managers reading only that tab would miss. |
| Why this grade | I recalculated the figures from the raw data and they matched. The summary is plain, within the word limits and points to the right fixes. It skips some significant declines, but those are marked on the Results tab. | The numbers can be trusted and the summary is plain, within length and points to the right priorities. It skips a few significant declines, but Windsor's trouble is still unmistakable and the missing figures are on other tabs. | My recalculation matched the figures, and the book follows the required layout. The summary gets the main story and priorities right. It omits some significant declines, but these are marked on the Results tab and don't change the advice. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The significant changes I recalculated match the book, and the summary gives the right message and priorities. The changes it leaves out are on the Results tab, and the summary paragraphs were already near their word limit.
- **Nothing** (the middle answer). The scores I recalculated match, the layout follows last quarter's book, and the summary gives the right message and priorities. The changes it leaves out are marked on the Results tab and would not alter what managers do.
- **Nothing**. Recalculating the scores and significance marks from the data matched the results tables. The summary is clear and its advice sound. The few changes it leaves out appear in the Results tab and would not alter anyone's priorities.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **6 minutes**. Add a sentence to the Readout's group paragraph saying being seen on time fell significantly to 76%, and trim other wording to stay within the 90-word limit.
- **6 minutes** (counts). Add to the Readout's group paragraph that being seen on time fell significantly, to 76%, and trim other wording to stay within the 90-word limit.
- **8 minutes**. Add to the Readout's group paragraph that being seen on time fell significantly to 76%, the only visit rating to change, and trim other wording to stay within 90 words.

### Confirmed mistakes

Mistakes that matter:

1. The Readout's group paragraph never says that the rating for being seen on time fell significantly, from 84% to 76%. It was the only one of eight visit ratings to change for the group, and some managers read only this tab. *(missing)*

Slips that would do no harm:

1. The Readout's Windsor paragraph lists several significant falls but omits two other significant changes: clients reporting a problem doubled from 13% to 26%, and those likely to return fell from 94% to 76%. Its main message and advice still hold. *(missing)*

The verdict: The cleaning, weighting, scores and significance tests are all correct, and the comment coding is sound. The summary page is clear and usable, but it leaves out a significant group-wide fall in being seen on time and two of Windsor's significant declines.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Cleaning, weighting, scoring and comment coding follow the spec closely, and the new booking app complaint is spotted and given its own code. | Cleaning matches the spec exactly, the comments are carefully read and coded, and the new booking-app theme is correctly spotted. | The cleaning matches the raw export exactly, and comments are coded by careful reading, including a new code for the booking app. |
| What holds it back | The group summary never says that being seen on time fell significantly, from 84% to 76%, which readers of that tab alone will miss. | The group summary never says that being seen on time fell significantly, from 84% to 76%, though some managers read only that tab. | The group paragraph managers read first leaves out the significant fall in being seen on time, from 84% to 76%. |
| Why this grade | The sample and answers match the raw survey, comments are sensibly coded, and the summary gives each manager a clear first step. One group-level drop is missing from the summary, but one added sentence fixes that. | The cleaning is exact, the confirmed faults include no wrong figures, and comments are coded thoughtfully. The summary names the right priorities in plain words. One group-level decline is missing from it but shown in the Results tab. | The numbers hold up, the comments were properly read, and the summary is plain, with sensible advice for each hospital. One group-level decline is missing from the summary, but it shows in the results table and is quickly added. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Cleaning re-run from the raw export in spec order: 7/11/9/38/6/14 removed and 563 valid, matching for every hospital with FTC counted as Drake Road
- Weights, shares, response rates and effective bases recalculated: all match the Sample tab
- Data tab against the raw export: all 563 rows, answers, dates, weights and comments identical
- All 13 measures for the group and five hospitals, with bases, vs-Q1 arrows and H/L flags, recalculated: every cell matches, including n&lt;30 and c marks
- Trend tab: earlier waves unchanged from the Q1 book; Q2 column and flags match Results
- Priorities: eight weighted correlations, averages and all 48 labels recalculated: match
- Comments: read every coded comment and found no clear miscoding; counts, percentages and Q1 percentages match the Data tab; code 15 has 11 comments from all five hospitals
- Readout: every figure, rank and significance claim checked against the tabs: correct; paragraphs are 81 to 90 words; checked for omitted significant changes
- Message claims checked: Windsor split 88% (34) and 60% (87), Boyd Lake z = 2.00, and Q1 scores and hospital-against-the-others flags reproduced: all true
- Layout, number formats, column widths and tab order compared with the Q1 book, and page images viewed: consistent, no formulas or external links

Inspector 2:

- Re-cleaned the 648 raw records in spec order: removals of 7, 11, 9, 38, 6 and 14 leave 563 valid. Every hospital count matches the Sample tab.
- Recomputed clients seen, weights, response rates and effective base (538.05): all match.
- Recomputed all scores, bases and effective bases on the Results tab: all match to rounding error, and the n&lt;30 and 'c' marks are right.
- Re-ran every z test against Q1 2026 and against the other four hospitals for the 13 measures: every arrow and every H/L mark matches. Promoter and detractor sub-rows are left unmarked, as in the Q1 book.
- Recomputed weighted importance, column averages and all 48 priority labels: all match.
- Compared the Trend tab with the Q1 book: earlier waves carried over unchanged, and the Q2 column and arrows are correct.
- Compared the Data tab with the raw export: same 563 ResponseIDs, with answers, dates, weights and comments identical.
- Read all 194 comments against their codes and recounted: counts, the base of 162 usable comments and the Q1 percentages match. Found no coding outside the code frame, and new code 15 is justified with 11 comments.
- Checked every number and significance claim in the Readout against the other tabs: all are correct. Each paragraph is 81 to 90 words and no client is identifiable.
- Checked the Readout against the significant changes on the Results tab: some are left out (see mistakes).
- Checked the message's claims (Windsor 88% of 34 before April 17 and 60% of 87 after, z = 2.00 for Boyd Lake, Q1 figures reproduced): all hold.
- Checked for formulas and external links: none. Tab order and layout match Q1.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Valid base is 563 of 648 records. Removed in the spec's order: 7 previews, 11 visits outside April 1 to May 31, 9 screened out, 38 incomplete, 6 under 45 seconds, 14 repeat clients. Valid by hospital, with FTC counted as Drake Road: DRK 142, BOY 127, WIN 121, GRW 114, WEL 59.
   - The work **agrees**
2. Weights from unique clients seen (2,437 / 1,874 / 1,163 / 1,611 / 572, total 7,657) against valid responses: DRK 1.262, BOY 1.085, WIN 0.707, GRW 1.039, WEL 0.713. Group effective base 538.1. Response rate 563 / 2,827 = 19.9%.
   - The work **agrees**
3. Group results: overall satisfaction 83% (goal 88%, missed; Q1 90%, z = -3.23, significantly down). NPS 63 (goal 70, missed; Q1 71, z = -2.24, significantly down). Being seen on time 76%, significantly down from 84%. No other group measure changed significantly; likely to return is 86% (z = -1.82, not significant).
   - The work **agrees**
4. Windsor Commons drives the drop: overall satisfaction 68% (Q1 93%), NPS 30 (Q1 74), likely to return 76% (94%), getting an appointment 50% (72%), seen on time 61% (80%), cost explained 66% (84%), problem rate 26% (13%), all significantly worse than Q1 and than the other four. Technician handling 89% (97%) is also significantly down on Q1. Windsor is the only hospital below the NPS floor of 60.
   - The work **agrees**
5. Other hospitals, overall satisfaction and NPS: Drake Road 87% and 70, Boyd Lake 82% and 61, West Greeley 88% and 69, Wellington 92% and 86, none significantly changed from Q1. West Greeley's cost explained rose from 60% to 88% (up, and above the other four). Boyd Lake's vet explanation rose from 83% to 92% (z = 2.00). Boyd Lake is below the others on value (51%) and cost explained (67%); Drake Road is below on follow-up (61%).
   - The work **agrees**
6. Importance (weighted correlation with Q1, average 0.486): value 0.558, getting an appointment 0.553, follow-up 0.508, technicians 0.504, cost explained 0.474, vet's explanation 0.466, seen on time 0.427, front desk 0.397. Group Fix first: value, getting an appointment, follow-up. Windsor, West Greeley and Wellington have the same three; Drake Road and Boyd Lake have value and follow-up only.
   - The work **agrees**
7. Comments: 194 from valid respondents, about 162 usable after about 29 'nothing to add' and 3 unusable. A new code (15) is needed for the booking app, about 12 comments across all five hospitals. Appointment availability leads with about 23 (14%), about 17 of them at Windsor; then price about 17 (about 9 at Boyd Lake) and praise only about 17. Coding is a judgment, so allow a few either way on each code.
   - The work **agrees**
8. Small bases: problem fully resolved is shown for the group (38% of 94) and for Windsor with a caution mark (29% of 31, no test against Q1 because the Q1 base was 15). It prints n&lt;30 for the other four hospitals. Wellington's follow-up score (80%, base 45) also carries the caution mark.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
