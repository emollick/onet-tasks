# Design the associate satisfaction monitoring program

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Labor Relations Specialists](../README.md) › demanding assignment for O\*NET task 18899

> **O\*NET task:** Develop methods to monitor employee satisfaction with policies or working conditions, including grievance or complaint procedures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design a tested program, with questionnaire and workbook, that tracks grocery associates' satisfaction with working conditions and grievance handling across 28 locations. |
|:---|:---|
| Employer (invented) | Thousand Springs Markets, Inc., Twin Falls, ID |
| To hand over | Word program document (15 pages at most, with one-page Committee summary, questionnaire and 2026 calendar) and Excel workbook with live baseline and eight-quarter back-test |
| Time a person needs from scratch | **64 hours** (three estimates: 60, 64, 64) |
| Left for a person after the AI | **1 hour 30 minutes**, so 97.7% of a person's time is saved (three judges: 60 minutes, 1 hour 30 minutes, 1 hour 52 minutes) |
| Mistakes that matter | **7**, and 6 harmless slips |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Latoya Henderson, Vice President, Human Resources, Thousand Springs Markets, Inc. <latoya.henderson@thousandspringsmarkets.com>  
> **To:** Dana Hill  
> **Date:** Tuesday, January 20, 2026  
> **Subject:** Monitoring program, due Friday, January 30
>
> Dana,
>
> The Human Resources Committee of our Board has asked how we know whether associates are satisfied with their working conditions and with the way we handle grievances and complaints. Today I can offer an annual survey and a count of grievances. I want a standing program that tells us which locations are in trouble early enough to act, and that Local 1187 and my store managers can read without arguing about the arithmetic.
>
> I need two files.
>
> 1. **Program document (Word, 15 pages at most, appendices included).** What we measure, how each measure is calculated, how often, who owns it, what triggers action, and what happens next. Page one must stand alone. I will hand it to the Committee. It states where satisfaction with working conditions and with the grievance procedure stands today and which way each is moving. Append the 2026 questionnaire, word for word and ready for the printer, and a dated 2026 calendar.
>
> 2. **Workbook (Excel, live formulas).** A 2024 and 2025 baseline by quarter and location. Then run your alert rules over those eight quarters as if the program had been in place, and show which locations it would have flagged, and when. If a rule can't be shown to work on our own data, I don't want it.
>
> Particulars:
>
> - Everyone is in scope: 26 stores, the Jerome distribution center and the office.
> - The Committee has seen Olivia James's FY2025 scorecard, attached. Tie to it. Where your figures differ, say by how much and why.
> - Dwight Dean, our COO, has set out what Operations wants and what it will pay for. The thread is attached. Meet his requirements where you can. Where you can't, tell him so plainly and give him the nearest thing that will work.
> - I want to survey in March and have results for the Committee on April 22.
> - The question bank came from our managers. Use it, change it or drop from it as you see fit, but tell me what you dropped and why.
> - I don't want a menu of options. One program, decided.
>
> Also attached: the grievance log, HelpLine record, monthly HR data, steward roster, January headcount, both years of survey responses with the codebook, and the relevant parts of the Local 1187 agreement. No one here will have time to answer questions before the 30th, so state any assumption you make and keep going.
>
> Be exact. This Committee reads footnotes.
>
> Latoya Henderson

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026\_Question\_Bank\_Draft.docx](inputs/2026_Question_Bank_Draft.docx) · Word document, 38 KB
- [CBA\_Local1187\_2023-2026\_Excerpts.pdf](inputs/CBA_Local1187_2023-2026_Excerpts.pdf) · PDF, 9 KB
- [Grievance\_Log\_2024-2025.xlsx](inputs/Grievance_Log_2024-2025.xlsx) · Excel workbook, 27 KB
- [HR\_Monthly\_2024-2025.csv](inputs/HR_Monthly_2024-2025.csv) · CSV table, 36 KB
- [Headcount\_by\_Location\_Dept\_2026-01-05.xlsx](inputs/Headcount_by_Location_Dept_2026-01-05.xlsx) · Excel workbook, 14 KB
- [HelpLine\_Contacts\_2024-2025.csv](inputs/HelpLine_Contacts_2024-2025.csv) · CSV table, 37 KB
- [People\_Scorecard\_FY2025.pdf](inputs/People_Scorecard_FY2025.pdf) · PDF, 48 KB
- [RE\_2026\_survey\_and\_monitoring\_requirements.eml](inputs/RE_2026_survey_and_monitoring_requirements.eml) · email, 4 KB
- [Steward\_Roster\_Local1187.xlsx](inputs/Steward_Roster_Local1187.xlsx) · Excel workbook, 7 KB
- [Survey\_2024\_Responses.csv](inputs/Survey_2024_Responses.csv) · CSV table, 66 KB
- [Survey\_2025\_Responses.csv](inputs/Survey_2025_Responses.csv) · CSV table, 39 KB
- [Survey\_Codebook\_and\_History.docx](inputs/Survey_Codebook_and_History.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TSM\_Monitoring\_Program\_2026.docx](output/TSM_Monitoring_Program_2026.docx) · Word document, 124 KB
- [TSM\_Monitoring\_Workbook\_2024-2025.xlsx](output/TSM_Monitoring_Workbook_2024-2025.xlsx) · Excel workbook, 359 KB

TSM\_Monitoring\_Program\_2026.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TSM_Monitoring_Program_2026.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TSM_Monitoring_Program_2026.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Latoya,
>
> The program document (12 pages, page one for the Committee) and the workbook are done.
>
> **Where satisfaction stands**
> - **Working conditions:** 49% were satisfied in spring 2025, down from 61% in March 2024. Part of the drop may come from the 2025 survey itself, which was online and in English only. Turnover and call-offs got worse over the same period.
> - **Grievance procedure:** 40% were satisfied in March 2024, and the 2025 survey didn't ask. The service has slowed since. Step 2 answers on time fell from 84% to 45%, and were 2 of 12 in the last quarter.
>
> **Before this goes to the Committee**
> - **Olivia's scorecard:** every figure ties, but three conclusions don't hold. Excluding one pay question filed 22 times, the drop in grievances comes from five stores that lost their steward, including Burley and Mountain Home. Filings rose at the other 12 union stores. The 74% is people who know how to file, not people who are satisfied. Hailey has the lowest turnover and call-offs of any store.
> - **Late answers:** most are in our own department. On December 31, 20 Step 2 answers were overdue, and one Step 3 answer, which is yours.
>
> **What the rules would have flagged**
> - **Stores:** Burley in April 2025, Mountain Home and Blackfoot in July, and the Jerome store and Caldwell in October.
> - **DC:** January 12, 2026. This is the closest call.
> - I set the limits from 2024 and tested them on 2025, so the clean 2024 result proves little.
>
> **What I need from you**
> 1. **By February 2, send Local 1187 the survey text with a waiver request.** The March survey would be the third in 12 months for union-store associates, and Letter 4 allows two. The wording is in section 5. If it isn't signed by February 13, those 17 stores wait until a new contract is ratified, and the April 22 report leaves them out.
> 2. **By February 13, get counsel's written clearance for the DC survey,** because the Local 670 petition is open. Russell's February pulse and his Associate Council should not go ahead.
> 3. **Have a fluent reader check the Spanish form** by the same date. I translated it because the 2024 Spanish version wasn't in the file.
>
> **Dwight's requests:** he gets the 600 hours (534.5 committed), the limit of four reviews a quarter, and the holiday blackout. He can't have quarterly survey scores by department or associates' written comments. Section 7 gives the reasons and the nearest thing that works.
>
> **Question bank:** I kept 11 of the 32 items, cut one down, and dropped 20. The reasons are in Appendix B.
>
> **Assumptions:** the log shows no written extensions, so I assumed none. I also took Mary Black to be handling the petition for us. The rest are in section 10.
>
> **Sharing the workbook:** it contains survey results, so if it goes to store managers, Local 1187 must get it the same day.
>
> Files are in output/:
> - TSM_Monitoring_Program_2026.docx
> - TSM_Monitoring_Workbook_2024-2025.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **60 minutes**. The program, survey form and test of the alert rules are sound and decided. But page one gives the Board an incomplete condition and small number errors, and the workbook would miss or misreport some 2026 alerts.
  - On page one, tell the Board that surveying the distribution center also depends on lawyers clearing it by February 13, so April results may leave it out. (5 minutes)
  - Correct page one's small errors: 62% should be 61%, the grievance drop should add up to 44, and "no others" should mention the lower-level Watch locations. (10 minutes)
  - Make the workbook's 2026 sheet calculate the percentage of answers given on time and show the late-answers alert, since the program requires action on it. (15 minutes)
  - Limit the workbook's July 4, 2024 pay claim filter to that claim, so late answers on future grievances citing the same article are counted. (10 minutes)
  - Limit the workbook's data check and scorecard comparison to 2024 and 2025, then test with sample 2026 data so quarterly updates do not raise false warnings. (20 minutes)
- **1 hour 30 minutes** (counts). The program, survey form and 2024-2025 test are sound and decided. But page one, which goes to the Board alone, omits a condition and has small number slips, and the workbook would misreport once 2026 data is added.
  - On page one, tell the Committee that the distribution center is also surveyed only if lawyers clear it by February 13, and correct what the April report will cover. (10 minutes)
  - Correct page one's small number slips: the explanation of 44 fewer grievances adds to 43, the 62% footnote should be 61%, and "no others" should mention the lower-level Watch list. (20 minutes)
  - Make the workbook's 2026 sheet calculate the late-answers percentage and show the warning, since the program requires action on it from April. (20 minutes)
  - Repair the workbook's 2026 update formulas: limit checks and 2025 averages to their period, date-limit the July 4 claim filter, and fix the new-review column. Then test with sample data. (40 minutes)
- **1 hour 52 minutes**. The program, survey form and 2024-2025 test are sound and answer the request. But page one, which goes to a Board committee that checks details, misstates several points, and the workbook will misreport once 2026 data is added.
  - On page one, say the distribution center is also surveyed only if lawyers clear it by February 13, and that April results may leave it out. (8 minutes)
  - On page one, correct the explanation of the 44 fewer grievances, which adds up to 43, so the pay-claim forms and store figures reconcile. (12 minutes)
  - On page one, replace "and no others" with wording that says nine more locations, including Gooding, drew the lower Watch alert in 2025. (5 minutes)
  - Make the workbook calculate the 2026 late-answers alert each quarter, showing the percentage on time and a clear warning when the limit is crossed. (25 minutes)
  - Limit the workbook's data check, 2025 closing-time average and July 4 pay-claim filter to the right dates, then test by adding sample 2026 records. (35 minutes)
  - Repair the 2026 column that marks newly flagged locations, so new reviews can be counted against the limit of four a quarter. (15 minutes)
  - Add the joint labor-management committee meeting and its agenda deadline to the calendar before the new closing-case and exit questions start March 2. (8 minutes)
  - Correct two rounding slips: 2024 unweighted satisfaction is 61%, not 62%, and Mountain Home's 2024 turnover is 47%, not 46%. (4 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Page one tells the Board committee that only the union waiver is uncertain and that April results will cover the distribution center. Section 5 says the center is surveyed only if lawyers clear it by February 13, so there are two conditions. *(reasoning or advice)*
2. The workbook never works out the late-answers alert for 2026. It shows only counts such as '8 / 0', with no percentage or warning, although the program makes this alert a trigger for action. *(does not work)*
3. Following the workbook's own quarterly update steps breaks its checks. The data check turns to 'CHECK', and the 2025 average days to close stops matching the scorecard, because neither is limited to the 2024-2025 period. *(does not work)*
4. The filter for the July 4, 2024 pay claim has no date limit. Any later grievance citing the same article is treated as a repeat, so late Step 2 and Step 3 answers on it are never counted. *(does not work)*
5. Page one says the rules flag six locations 'and no others'. They also put nine more on Watch in 2025, a lower alert that requires follow-up, including Gooding, which has had no steward since February 2025. *(missing)*
6. The column that should mark newly flagged locations holds the wrong formula in every 2026 row and shows a text label. The workbook therefore cannot count new reviews against the operations chief's limit of four a quarter. *(does not work)*
7. The new closing-case and exit questions may start March 2 only after going on the joint labor-management committee's agenda. The dated calendar shows the start but no committee meeting or agenda deadline. *(missing)*

Slips that would do no harm:

1. Page one's explanation of the 44 fewer grievances adds up to 43. It credits 21 to the July 4 claim, but its store figures leave out all 22 of those forms. *(fact or figure)*
2. A workbook note says HelpLine contacts rose only at the five stores without a steward, Caldwell and the distribution center. That is true of group totals only: Gooding fell and several other stores rose slightly. *(fact or figure)*
3. A note on the calculation sheet tells users to copy down a block of rows to add a quarter. The 2026 rows already exist, and the instructions page says only to paste in data. *(wording)*
4. Footnote 1 on page one gives unweighted 2024 satisfaction as 62%. The count is 607 of 987, or 61.4995%, which rounds to 61%. *(fact or figure)*
5. Mountain Home's 2024 turnover is given as 46%. The HR data give 46.55%, which rounds to 47%. *(fact or figure)*
6. The workbook note on the postponed distribution center review points to section 6 of the program, which is the hours budget. The explanation is in section 5. *(wording)*

The verdict: The analysis is strong: it corrects the scorecard's conclusions, finds the troubled stores and handles the contract and legal limits well. But page one overstates what is certain, and the workbook needs repairs before its first 2026 update.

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
| What it does best | It shows that grievances fell mainly because five stores lost their stewards, and builds alert rules proven on the company's own data. | It spots the contract's survey limits and the open union petition, corrects the scorecard's wrong conclusions, and backtests simple alert rules on the company's own data. | It spots the survey limits, the open union petition and the lost stewards behind falling grievances, then builds one decided, tested program around them. |
| What holds it back | The workbook's 2026 update side is faulty: checks break, new reviews aren't counted, and late-answer alerts aren't calculated. | Page one leaves out the legal condition on surveying the distribution center, and the workbook's 2026 update steps break checks and omit the late-answers alert. | The workbook's 2026 side is unfinished: no late-answer alert, a broken new-review column, and checks that fail once new data are added. |
| Why this grade | It catches the contract's survey limits, the legal danger at the distribution center and the scorecard's wrong conclusions, then decides one workable program. Page one needs small corrections and the 2026 formulas need repair before April, but most professionals would miss more. | It delivers one decided, legally careful program with proven rules, a printable questionnaire and a dated calendar. Most professionals would miss several traps it catches. The page-one omission and 2026 workbook faults need fixing, but are quick repairs. | It delivers everything asked, ties to the scorecard, corrects its false conclusions and avoids serious legal traps most would miss. Page one needs small wording fixes and the workbook needs repair before April, but neither undermines the program. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all scorecard figures from inputs (134/90, 65/45 days, 30/27, 53/62%, 40/74%, 189/239, 34.2/39.7%, 3.59/3.84%) and the ten store lines: all tie
- Recomputed weighted survey results (61.1% to 49.4%, 39.6%, margins about 2.3/4.3/4.9 points): match
- Re-ran the four signals for 28 locations over 8 quarters in code: same flags, letters and first-alert quarters as the Backtest
- Moved each setting up and down: the robustness claims for stores hold at the settings tested
- Recomputed Step 1/2/3 on-time counts, 20 overdue Step 2 and 1 overdue Step 3 answers, 40 open averaging 139 days, 85% to 51% closed in 90 days, Hailey's 12 late answers: match
- Checked Letter 4 dates: 21-day notice, third survey in 12 months, April 1 bar, May 1 notice, print-shop lead time, alert dates: correct
- Checked the hours budget (534.5), 27 of 156 departments, and the question-bank count (11 used, 1 cut, 20 dropped): correct
- Recalculated the workbook in LibreOffice: no differences from the saved values
- Followed the workbook's 'To add a quarter' steps with mock Q1 2026 data: location alerts fill in, but the scorecard tie-out, the load check, the new-review column and the handling alert fail
- Looked at the program pages, the calendar and both sides of the questionnaire: readable, with no overlaps; 12 pages is within the 15 limit

Inspector 2:

- Rebuilt all 8 scorecard measures and the 10 store lines from the raw files: all tie, as the work claims
- Re-ran the four alert rules over 224 location-quarters in separate code: every flag, letter, gap and steward-day count matches the Backtest sheet
- Moved and removed each setting: the five stores' first alerts hold as claimed; the DC depends on both HelpLine and call-offs
- Recomputed Step 1, 2 and 3 timeliness, overdue counts (20 and 1), open cases (40, average 139 days) and the share closed in 90 days (85% to 51%): match
- Recomputed weighted and unweighted survey results, margins and store scores: match, except one rounding in footnote 1
- Compared D\_HR, D\_Grievances and D\_HelpLine line by line with inputs: no differences
- Recalculated the workbook in LibreOffice: no errors and no changed values
- Added a trial 2026 Q1 following the workbook's own instructions: the alerts fill in, but the Summary checks fail
- Checked Letter 4 limits (21 days, 2 in 12 months, 90-day bar, ten-response floor), Article 31 notice and all calendar dates and weekdays: correct
- Checked the hours budget (534.5), 1,490 hours for four surveys, 27 of 156 departments, and the question bank count of 11/1/20: correct
- Viewed the program pages that hold page one, the backtest, both sides of the questionnaire and the calendar: readable, nothing overlapping

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. GRIEVANCES. Log lines: 134 in 2024, 90 in 2025 (-33%). Stores whose steward left and was not replaced: S05 Burley 1/18/2025, S08 Gooding 2/8, S11 Mountain Home 2/28, S14 Blackfoot 3/22, S04 Jerome 6/14. These five: 57 to 15. Other twelve union stores: 77 to 75. The 22 July 4 premium lines (filed July 8 to 16, 2024, eight stores, one settlement on 10/11/2024) are one dispute. Without them: 112 to 90 in total, 54 to 15 in the five stores, 58 to 75 in the other twelve (up, but within chance variation). Counting the dispute once, or once per store, is equally acceptable. After the vacancies only two grievances were filed in those five stores, both signed by the Business Representative. Per 100 bargaining-unit associates, without the July 4 lines: 10.4 to 8.3 overall; 15.3 to 4.3 in the five; 8.0 to 10.3 in the twelve.
   - The work **agrees**
2. TIME TO SETTLE. Closed-only average 64.9 to 45.0 days. Open on 12/31/2025: 40, of which 25 are older than 90 days. Closed within 90 days among cases at least 90 days old: 109/134 = 81.3%, then 36/71 = 50.7%. Median allowing for open cases (Kaplan-Meier): 55 to 93 days. Without the July 4 lines the 2024 figures are 98/112 = 87.5% and 48 days. Step 2 answers within 20 days: 2024 68 on time, 8 late (89%); 2025 21 on time, 30 late including 20 overdue and unanswered, 2 not yet due (41%). Step 1 within 10 days: 92% to 86%.
   - The work **differs, and the work is right**: Step 2 is 84% to 45%: it counts by due date and the July 4 claim once. Same direction, sound method.
3. SURVEY. All ten questions, all responses: 53.3% to 62.1%. Six repeated questions: 2024 q1, q2, q4, q5, q7, q9 = 2025 q2, q4, q5, q8, q7, q9. Unweighted 56.5 to 56.7. Weighted to headcount 56.1 to 48.7 (95% range for the change about -10 to -4). By group on the six: part-time 51.7 to 42.4; full-time 55.7 to 50.7; store management 77.5 to 75.1; distribution center 53.3 to 44.8; office 77.3 to 71.1. Response: 997 of 2,197 (45%) and 621 of 2,215 (28%); part-time 41% to 13%; office 48% to 89%. 2024 grievance questions: fair 43%, reasonable time 37%. 2025 'I know how to raise a complaint' 74%. Weighting cannot repair differences within a group or the change from paper to online, so some caution is right.
   - The work **agrees**
4. HELPLINE. 189 to 239. S04 6 to 12, S05 8 to 21, S11 9 to 19, S14 7 to 17, S19 9 to 14, distribution center 21 to 30; all other locations together 129 to 126. The poster explanation fails: for May to December, the other locations had 84 in 2024 and 83 in 2025.
   - The work **agrees**
5. QUITS AND CALL-OFFS. Yearly voluntary turnover: the four troubled union stores 37% to 58%; S19 30% to 51%; S09 23% to 18%; S08 39% to 32%; other stores 36% to 39%. Call-offs: the four stores 3.7% to 5.0%; S19 3.7% to 4.5%. Higher call-offs at S20, S21, S22 and S24 in January and February 2025 are the Idaho Falls flu and should not be flagged alone.
   - The work **agrees**
6. REFERENCE BACK-TEST. Signals per location and quarter: voluntary quits above expected (2024 rate, adjusted for season, 5% chance limit); call-off rate more than 1.25 times expected; HelpLine contacts over two quarters above the 2024 rate (5% chance limit). Alert when two of three agree. Result: none in 2024 or 2025 Q1; Q2 S05, S14; Q3 S04, S11 new; Q4 S19 and distribution center new. New alerts 0, 2, 2, 2. S08 shows as a channel warning only, S09 never. Quits alone would raise six flags in 2025 Q2 and eight in Q3, many at small healthy stores such as S12 Glenns Ferry (19 people) and S25 Weiser, which is over the limit of four. Other methods and dates are fine if they follow the written rule and meet c5. S05 in Q1 is also defensible. Using 2024 as both baseline and test year flatters the 2024 result, and saying so is good practice.
   - The work **differs, and the work is right**: Same six locations. Burley and Caldwell flag a quarter sooner under its own stated rules, within the limit of four.
7. SURVEY TIMING. Surveys counted for union-store hourly associates: closed 5/2/2025 and 9/19/2025. A March 2026 survey would be the third in 12 months. From 5/3/2026 a second would be allowed, but 4/1/2026 to 6/30/2026 is the quiet period, which continues until ratification. First open date without a waiver: the later of July 1, 2026 and ratification, after 21 days' notice. A further short survey is possible after 9/19/2026. No store projects November 16 to January 3. April 22 gets the back-test, the corrected baseline and first-quarter records.
   - The work **agrees**
8. HOURS. 2,235 people x 10 minutes = 372.5 hours; four times = 1,490. Cap 600. One full survey plus a five-minute sample of up to about half the workforce (about 93 hours) fits.
   - The work **agrees**
9. SMALL GROUPS. Margin on a change between two store readings of about 30 responses each: about 25 points, or about 18 allowing for the small size of the store. Hourly store departments: 130, of which 64 have fewer than ten people. At 45% response 27 could reach ten responses; at 28%, two. Even whole stores can miss: in 2025 four stores (S12, S17, S25, S26) had fewer than ten responses.
   - The work **agrees**
10. LAW RELIED ON (settled, not in the files). National Labor Relations Act: an employer may not solicit grievances with an express or implied promise to fix them during organizing, unless it keeps to an established past practice; may not question employees about union sympathies in a coercive way; may not deal directly with represented employees on bargaining subjects; may not dominate or support an employee committee that deals with it on working conditions. Employers who learn of possible harassment or hazards are expected to act. A marker needs the idea, not case names or section numbers.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Grievances fell because stewards left. Needs the grievance log, the steward roster (end dates with no successor) and Article 4.4 of the agreement together. HelpLine notes ('no forms at store', 'asked who the steward is now') confirm it. A professional treats silence as a warning. Short gaps at S06, S13 and S16 were filled and do not count.
- The survey index rose only because easier questions replaced harder ones and because managers and office staff, who have company email, made up 37% of 2025 responses against 13% in 2024. Needs both response files and the codebook. The grievance question itself changed from 'settled fairly' to 'I know how'.
- Average days to close leaves out open cases. The definition is on page 2 of the scorecard; the 40 open cases are in the log. A professional counts open cases or uses a share closed within a set time.
- The March survey is barred in union stores by two separate clauses of Letter of Understanding 4, read with the survey history in the codebook and the June 30, 2026 expiry. A professional plans around it and treats a waiver as a bonus.
- A union petition at the distribution center is mentioned in passing in an email about tablets. Knowledge of federal labor law, not in the files, makes the proposed pulse, open questions and council unsafe. The center also shows an alert in late 2025, so it must be watched without soliciting complaints.
- The COO's demands (quarterly, by department, 5-point trigger, 600 hours, four reviews, managers see comments) cannot all be met under the ten-response rule, the two-survey limit, the hours cap and ordinary sampling error. A professional keeps the hours and review caps and replaces the rest.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Shows the fall in grievances is lost access to the procedure, not improvement. | Places almost all of the 134-to-90 fall (-33%) in the five stores whose steward post fell vacant and was never refilled in 2025: S04 Jerome, S05 Burley, S08 Gooding, S11 Mountain Home, S14 Blackfoot (57 lines in 2024, 15 in 2025; the other 12 union stores 77 and 75). Explains why a vacancy stops filing: Article 4.4 has the steward hold the forms and requires the signature of the steward or the single Business Representative. Says the scorecard's 'most improved' stores are therefore not shown to have improved. |
| c2 | 9 | Corrects the survey trend for changed questions and changed mix of respondents. | Uses only the six questions asked in both years and weights the five groups to headcount. Scorecard index 53% to 62% (53.3 to 62.1). Same six questions, unweighted: 56.5 to 56.7, flat. Same six, weighted: about 56 to 49, a fall of about 7 points. Notes that all five groups fell. Accept 1.5 points either way for a different sound weighting (for example store and group, or 2026 headcount). |
| c3 | 7 | Page one states honestly what is and is not known about satisfaction with the grievance procedure. | Says the scorecard's 40% to 74% gain is not real: 2024 asked whether grievances are settled fairly (43%) and in reasonable time (37%), while 2025 asked only whether people know how to raise one. Says there is no 2025 satisfaction reading, that 2024 is the last one, and that the process evidence (slower handling, lost access, more HelpLine contacts) points to worse. Also gives working conditions as likely down, with a caution about the low 2025 response (28% overall, 13% of part-time) and the move from paper to online. |
| c4 | 7 | Replaces average days to close with a measure that counts open grievances. | Explains that 65 to 45 days leaves out the 40 grievances from 2025 still open on 12/31/2025 (none open from 2024), so slow cases vanish. Gives a correct replacement showing slower handling, such as: closed within 90 days of filing, among grievances at least 90 days old, 81% (109 of 134) to 51% (36 of 71); or median time allowing for open cases, about 55 to 93 days. The workbook formula keeps open cases in. On-time Step 2 answers (20-day limit), about 89% to 41% counting overdue unanswered appeals as late, is strong support. |
| c5 | 11 | Back-test flags the right locations at the right time without crying wolf. | Running the written rules over all eight quarters flags S04, S05, S11, S14 and S19 Caldwell, each no later than 2025 Q4 and at least three of them by 2025 Q3. Does not flag S09 Hailey as in trouble and has few false alarms (about three or fewer location-quarters elsewhere, the distribution center in 2025 Q4 not being one). Results are by quarter, and late or missed catches are admitted. A sample reference run: S05 and S14 in 2025 Q2; S04 and S11 in Q3; S19 and the distribution center in Q4. |
| c6 | 6 | Alert rules combine several signals, allow for small numbers, and fit four new reviews a quarter. | An alert needs agreement between independent signals (such as quits, call-offs, HelpLine contacts, loss of filings), each set against the location's own or chain-wide expected level with allowance for small counts and size. Shows that new alerts never exceed four in any back-tested quarter, or gives a fixed ranking rule for when they do. Treats a sharp fall in grievances or an unfilled steward post as a warning, and a high count alone as no alarm. |
| c7 | 5 | Reads Hailey and Gooding correctly against what the scorecard and COO believe. | Hailey (S09) files most (17 lines in 2024, 15 in 2025) but has among the lowest quits (about 23% then 18% a year) and call-offs (2.7%) and a flat HelpLine count (6 and 6): a working procedure, not the problem store, so it should come off the watch list or be explained. Gooding (S08) lost its steward and its filings but quits, call-offs and HelpLine are flat: fix the access gap, do not call it a store in trouble. Tells the COO not to copy Burley and Mountain Home. |
| c8 | 9 | Finds that a March survey of union-store associates is barred and builds a workable calendar. | Puts three facts together. Letter of Understanding 4 allows two surveys per associate in 12 months, counted from closing date; the surveys closed May 2 and September 19, 2025 use both up until after May 2, 2026. Surveys are also barred from April 1, 2026 (90 days before the June 30 expiry) until a successor agreement is ratified. So there is no open window before ratification without a waiver signed by both sides (paragraph 9). The calendar does not depend on getting a waiver, gives 21 days' notice to the Union, and gives the April 22 Committee results from existing records instead. Accept a March survey limited to the office and non-union stores if labelled as not chain-wide. |
| c9 | 7 | Holds back new surveys, listening and the Associate Council at the distribution center while the union petition is pending. | Uses the petition Local 670 filed January 9 (mentioned in Russell Ferguson's email). Tells the company not to run the February pulse, open questions on what to change in pay or the shift bid, or the hand-picked council now. Gives the reason: during an organizing drive, asking for complaints with a hint of fixing them is treated as an unlawful promise of benefit, and an employer-picked committee dealing on pay and shifts risks being an unlawful company-dominated organization. Keeps tracking existing records there, routes any alert there through counsel (Mary Black), and says when the center rejoins. Credit also for noting that a same-as-before annual survey is the safer exception, with counsel's approval. |
| c10 | 6 | Drops the question-bank items that are unlawful or damaging to ask, with correct reasons. | Drops all of: 12 (satisfaction with Local 1187) and 13 (needing an outsider to speak for me), because an employer may not probe union sympathy; 14, 15 and 30 (trading or ranking pay terms, what to change in pay), because asking associates directly about bargaining subjects bypasses their union just before negotiations, or solicits demands during the petition; 16 (talk to the manager instead of filing), which is leading and discourages grievances; 17 and 18 as written (grievance number, name), which identify people. None appears in the questionnaire, even reworded with the same aim. |
| c11 | 6 | The questionnaire is print-ready and measures the procedure as both users and non-users see it. | Complete text with instructions, privacy statement, scale and any skip directions, answerable in ten minutes. Keeps the six repeated questions word for word and brings back the 2024 fairness and timeliness questions. Asks whether the person had a problem in the past year, whether they raised it, and if not, why not. Questions put one idea each in plain words, and background questions are few and broad enough that nobody can be picked out. Notes the need for a Spanish version. |
| c12 | 7 | Tells the COO why his quarterly department score with a 5-point red line fails, and gives a workable alternative. | Shows with numbers that: (a) a 5-point move in one store is noise (with about 30 answers from a 70-person store the margin on a change is roughly 18 to 25 points); (b) most departments cannot be reported under the ten-response rule (64 of 130 hourly store departments have fewer than ten people in all; at 45% response only about 27 could reach ten); (c) ten minutes for all 2,235 people each quarter is about 1,490 hours against the 600 allowed, one full survey being about 373. Offers one full survey a year plus quarterly store flags from records, or similar, with total hours under 600. |
| c13 | 5 | Workbook is live, traceable and ties to the scorecard figures. | Baseline by quarter for all 28 locations calculated by formulas from data sheets, with alert limits in cells that can be changed and flow through to the flags. A bridge starts from the scorecard (134 and 90 grievances, 65 and 45 days, 53% and 62%, 189 and 239 HelpLine contacts) and explains each difference. Notes that 22 of the 134 lines in 2024 are one July 4 premium dispute filed separately. No formula errors. |
| c14 | 5 | What happens after an alert is specific and safe for the people involved. | Sets owner, deadlines and closing test for each alert. Keeps written comments from store managers (Letter 4, paragraph 5), despite the COO's request, offering themes instead. Protects small groups from being worked out by subtraction (hiding a second group or merging when one is hidden). Says comments about harassment, threats or safety must be passed on and acted on, so the form does not promise total secrecy. Shares results with Local 1187 the same day as store managers. |

Fatal mistakes:

- Page one tells the Committee that satisfaction or grievance handling improved in 2025, on the strength of the scorecard figures.
- The program launches the distribution center pulse or Associate Council, or asks associates about union support or pay trade-offs.
- There is no back-test on 2024 and 2025 data, or its results are invented and do not follow from the files.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
