# Analyze the 2026 pantry household survey

[All jobs](../../../README.md) › [Science](../../README.md) › [Survey Researchers](../README.md) › demanding assignment for O\*NET task 7547

> **O\*NET task:** Analyze data from surveys, old records, or case studies, using statistical software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Analyze two rounds of a food pantry survey and answer a client's five questions on household numbers, hunger, evening hours and where to send emergency money. |
|:---|:---|
| Employer (invented) | Lispenard Survey Research, New York, NY |
| To hand over | Word findings memo, Excel tables, analysis script and one-page Word cover note |
| Time a person needs from scratch | **25 hours** (three estimates: 25, 25, 26) |
| Left for a person after the AI | **25 minutes**, so 98.3% of a person's time is saved (three judges: 24 minutes, 25 minutes, 30 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Hiroshi Williamson <hwilliamson@lispenardresearch.com>  
> **To:** Kyle Murphy <kmurphy@lispenardresearch.com>  
> **Date:** Tuesday, September 8, 2026, 9:12 AM  
> **Subject:** FW: Five questions for the pantry survey
>
> Kyle,
>
> Andrea's questions are below. The 2026 interviews are in and weighted, and the 2023 file is there too. Please run the analysis and answer all five.
>
> Send me:
>
> 1. A findings memo to Andrea, in Word, three pages at most, ready for me to sign. Beverly will read from it at City Council, so put the answers first and use plain English.
> 2. An Excel workbook with the tables behind every number in the memo, including margins of error and the number of interviews.
> 3. The script you ran. R, Python, Stata or SPSS syntax are all fine.
> 4. A cover note to me, in Word, one page at most, with anything I need to know or decide before the memo goes out.
>
> Everything we have is in the folder. Pedro and Hannah are both away this week. I need it by end of day Thursday.
>
> Hiroshi
>
> ---
>
> **From:** Andrea Payne, Harlem River Pantry Network  
> **To:** Hiroshi Williamson  
> **Date:** Friday, September 4, 2026, 4:47 PM  
> **Subject:** Five questions for the pantry survey
>
> Hiroshi,
>
> Beverly testifies at City Council on September 22, and our board votes on the winter emergency money on September 24. We need these from the survey:
>
> 1. How many different households did the network serve in the four weeks? How much has that grown since 2023? Your 2023 report said 9,570.
> 2. Who are the households? We want the share with a working adult, with children, with someone 60 or older, new to food pantries in the past year, and on SNAP. What has changed since 2023?
> 3. Has very low food security among our households gone up, gone down or stayed the same since 2023?
> 4. We added evening hours at ten pantries. Beverly wants to tell the Council that this brought in more working households. Can she say that?
> 5. The board has \$240,000 for the ten pantries with the hungriest households, \$24,000 each. Please rank the pantries by very low food security and name the ten.
>
> I attached our updated pantry list and visit log.
>
> Thank you,  
> Andrea Payne  
> Director of Programs

Files that came with it ([all of them as text](inputs-as-text.md)):

- [codebook\_2023\_2026.xlsx](inputs/codebook_2023_2026.xlsx) · Excel workbook, 9 KB
- [field\_session\_log\_2026.xlsx](inputs/field_session_log_2026.xlsx) · Excel workbook, 10 KB
- [findings\_report\_2023.pdf](inputs/findings_report_2023.pdf) · PDF, 5 KB
- [household\_visit\_log.xlsx](inputs/household_visit_log.xlsx) · Excel workbook, 19 KB
- [pantry\_roster.xlsx](inputs/pantry_roster.xlsx) · Excel workbook, 9 KB
- [pantry\_survey\_2023.csv](inputs/pantry_survey_2023.csv) · CSV table, 80 KB
- [pantry\_survey\_2026.csv](inputs/pantry_survey_2026.csv) · CSV table, 140 KB
- [questionnaire\_2023.pdf](inputs/questionnaire_2023.pdf) · PDF, 81 KB
- [questionnaire\_2026.docx](inputs/questionnaire_2026.docx) · Word document, 39 KB
- [sampling\_weighting\_note.docx](inputs/sampling_weighting_note.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [cover\_note\_to\_Hiroshi.docx](output/cover_note_to_Hiroshi.docx) · Word document, 38 KB
- [findings\_memo\_to\_Andrea\_Payne.docx](output/findings_memo_to_Andrea_Payne.docx) · Word document, 42 KB
- [pantry\_analysis.py](output/pantry_analysis.py) · Python code, 39 KB
- [pantry\_tables\_2026.xlsx](output/pantry_tables_2026.xlsx) · Excel workbook, 38 KB

cover\_note\_to\_Hiroshi.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="cover_note_to_Hiroshi.docx, page 1" width="300"></a>

findings\_memo\_to\_Andrea\_Payne.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="findings_memo_to_Andrea_Payne.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Hiroshi,
>
> I've finished the memo to Andrea (three pages, ready for you to sign), the workbook, the script and a one-page cover note to you. The cover note asks you for three decisions before the memo goes out.
>
> **The five answers**
> 1. **Households served:** about 19,900, up 38% from about 14,400 in 2023. At the 32 pantries that were members both years, growth was 14%.
> 2. **Who they are:**
>
> | Share of households | 2023, corrected | 2026 |
> |---|---|---|
> | Working adult | 50% | 48% |
> | Someone 60 or older | 40% | 38% |
> | Children | 37% | 36% |
> | New to food pantries in the past year | 22% | 24% |
> | On SNAP | 62% | 46% |
>
>    Only the SNAP change is clear; the others are within the margin of error.
>
> 3. **Very low food security:** up, from 37% to 50%.
> 4. **Evening hours:** no, Beverly can't say they brought in more working households. The share was 49% before and 49% after. She can say that working households use the evening hours.
> 5. **The ten pantries:** the survey can't rank them. Margins for a single pantry are 20 to 32 points, and 14 of the 38 were never visited. The memo suggests sharing the \$240,000 by visits and lists the amount for each pantry.
>
> **Your three decisions**
> 1. **Can we correct our 2023 report?** The published 9,570 was too low because the method over-counted frequent visitors. Several 2023 percentages were also off. I suggest you call Andrea before she reads it.
> 2. **Do you agree to leave out 38 interviews?** They are all of interviewer 16's work from May 20 on. Each took 2 to 5 minutes, and 16 began after the last household had been served. Keeping them would make evening hours look more effective than they were. Hannah should look into this before the September 22 testimony.
> 3. **Are you content not to name ten pantries?** If so, please don't send Andrea the workbook sheet "Q5 Single pantries". It would be used as a ranking.
>
> Pedro hasn't checked the weights I adjusted after removing those 38 interviews. Other reasonable ways of adjusting them give the same five answers.
>
> Files are in output/:
> - findings_memo_to_Andrea_Payne.docx
> - cover_note_to_Hiroshi.docx
> - pantry_tables_2026.xlsx
> - pantry_analysis.py

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **24 minutes**. The five main answers are sound and the script reproduces the tables. But the memo's funding section gives the board a wrong reason, an uncosted option and a misleading hint, all fixable with a few sentences.
  - Rewrite the reason for sharing the \$240,000 by visits: hunger may differ between pantries, medium-sized ones look lower, and the survey was too small to settle it. (12 minutes)
  - Say that the follow-up survey option means about 4,900 interviews, over four times this year's number, and that the resulting list of ten could still be unreliable. (8 minutes)
  - Replace the "21 of the 24 pantries" sentence with the workbook's finding that no pantry can be placed in the top ten with confidence. (4 minutes)
- **25 minutes** (counts). The analysis is sound and all five answers hold. But the board will vote on \$240,000 using the memo's last section, which overstates how alike pantries are and offers a follow-up survey without its true size.
  - Reword the reason for sharing the \$240,000 by visits: hunger may differ between pantries, medium-sized ones look lower, and the survey was too small to settle it. (10 minutes)
  - Beside the follow-up survey option, say it means about 4,900 interviews, four times this year's total, and might still not give a dependable list of ten. (10 minutes)
  - Replace the "21 of 24 pantries" sentence, which implies three can be placed, with the workbook's finding that none can be placed in the top ten with confidence. (5 minutes)
- **30 minutes**. All five answers are sound, and it caught the wrong 2023 count and the suspect interviews. But the board votes on money using section 5, where a few sentences overstate what the survey shows and hide a cost.
  - Reword the reason for sharing the \$240,000 by visits: the survey was too small to show pantries are equally hungry, and medium-sized ones look lower, so hunger may differ. (15 minutes)
  - Tell the board that the follow-up survey option means about 4,900 interviews, over four times this year's, and that even then the ten names would be uncertain. (10 minutes)
  - Replace the line saying 21 of 24 pantries cannot be placed in the top ten; the workbook's own test shows none can be placed with confidence. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo backs sharing the \$240,000 by visits because it found "no clear difference in hunger between pantries". The survey was too small to show pantries are alike, and its own tables show medium-sized pantries clearly lower. The memo should say hunger may differ. *(reasoning or advice)*
2. The memo offers a follow-up survey of 130 interviews per pantry as a way to name the ten later. It never says this means about 4,900 interviews, four times this year's total, or that the list would still be unreliable. *(reasoning or advice)*

Slips that would do no harm:

1. The memo says that for 21 of 24 pantries it cannot tell whether they belong in the top ten, implying three can be placed. The workbook's own test finds none can be placed with confidence. *(fact or figure)*

The verdict: The work answers all five questions soundly: it corrects the 2023 household count, removes 38 suspect interviews and rightly refuses to name ten pantries. Its weak spot is the \$240,000 advice, which wrongly treats pantries as equally hungry and undersells what a follow-up survey would take.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It catches the flawed 2023 household count, 38 suspect interviews and mismatched food questions, then gives plain, correct answers with honest margins. | It finds and corrects the firm's own 2023 counting error, drops 38 suspect interviews, and gives plain, defensible answers to all five questions. | It finds and corrects the firm's own 2023 counting error, removes 38 suspect interviews, and refuses two claims the data cannot support. |
| What holds it back | Its case for sharing the money by visits treats an inconclusive survey as showing similar hunger, and it hides the follow-up survey's huge size. | It supports sharing money by visits by claiming no clear hunger difference between pantries, which the small samples cannot show, and it omits the follow-up survey's true size. | It backs sharing the money by visits on "no clear difference in hunger", though the survey was too small to show pantries are alike. |
| Why this grade | It finds the hidden problems many professionals would miss, refuses two unsupportable claims, and gives the director clear decisions. The funding advice is somewhat overargued, but the main answers are sound and usable. | Most professionals would miss at least one hidden trap: the wrong 2023 count, the suspect interviews or the mismatched food questions. This catches them all and reads clearly. The funding advice is slightly overstated but easily fixed. | All five answers are sound, plainly written and backed by tables. It catches hidden traps many professionals would miss. The funding advice is overconfident in one sentence and omits the follow-up survey's size, but both are easily fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated households from the raw files (weight divided by network visits, with 1 added for 'besides today' in 2023): about 14,400 and 19,900. The published 9,570 also reproduces (mean 4.41 visits). Matches the memo.
- Re-scored the six-item food security measure independently, using Form A only and 5 or more affirmed: 50% in 2026 and 37% in 2023. Matches.
- Reproduced every 2023 published percentage (all, large, medium, small) from the raw file. They match the report to rounding.
- Checked the 38 set-aside interviews: all are interviewer 16 from May 20 on, at 2 to 5 minutes each, and no other 2026 interview took under 6. Only the two Melrose Union sessions run past the last household served. Confirmed.
- Looked for duplicate records, interview pantries also named as 'other pantry', and mismatches with the session log on dates, counts and interviewers. None found.
- Ran pantry\_analysis.py on inputs/: it finishes cleanly, and every cell matches the submitted workbook.
- Checked the dollar shares: they sum to \$240,000, and the visit counts match the log.
- Checked the evening-hours comparison: 7 of 10 pantries surveyed, pantry 136 correctly excluded, and visits up 8% in both groups. Correct.
- Tested very low food security between pantry size groups using the script's own functions: medium pantries are clearly lower than the rest.
- Compared the memo's 'cannot tell' count with the workbook's top-ten probabilities: they do not agree.
- Viewed the memo and cover note pages and a sample of the workbook pages: three pages and one page as asked, all readable.

Inspector 2:

- Recomputed households as sum of weight / network visits, with 1 added for 2023 'besides today', code 97 excluded and 98 dropped. Got 14,400 (2023) and 19,900 (2026), up 38%; original 32 pantries up 14%. All match.
- Reproduced the 2023 published 4.41 average visits, 9,570 households and 37% working adult. The diagnosis of the old error is right.
- Ran the submitted script on inputs/. It finishes cleanly and rebuilds every cell of the submitted workbook (0 differences).
- Checked scoring and form handling: six-item score, 5-6 = very low, Form A only for the comparison with 2023. Correct: 37% to 50%, n=565.
- Checked the interviewer 16 cases: 38 interviews from May 20, 2 to 5 minutes each, 16 started after the last household was served, none of the others under 6 minutes. All true.
- Checked Q4 against the roster and session log: ten pantries added evenings, seven were surveyed, session 3 is the evening session at each, pantry 136 is rightly excluded. Visit growth of 8% and 8% is correct.
- Checked the 38 visit counts and dollar amounts in the memo. The amounts add to \$240,000 and match the visit log.
- Checked both survey files for duplicate records, out-of-range codes and the same pantry named twice. None found.
- Tested single-pantry differences using Form A and Form B, each compared with its own average. Crotona East is far above average on both forms.
- Simulated naming a top ten with the memo's suggested ±10-point margins. About 6 to 7 of the 10 names would be right.
- Looked at the memo and cover note page images and the Q1 to Q5 workbook pages. Memo is 3 pages, cover note is 1, nothing is cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE MAIN FIGURES ARE REACHED. Household weight = final weight / visits by the household to all network pantries in four weeks, leaving out code 97. The 38 suspicious interviews are dropped and the other weights at pantries 118 and 107 are raised so each pantry still adds to its former total. Households with a don't know (98) on visits are given the average for their size group; dropping them changes little. Margins use pantries as clusters within size groups, 95% level.
   - The work **agrees**
2. Q1. HOUSEHOLDS. 2026, all 38 pantries: 19,890 (plus or minus about 1,090). 2023, 32 pantries: 14,426 (plus or minus about 820). Total growth about 5,460, or 38%. The 32 older pantries: 14,426 to 16,456, up 14% (95% range 8% to 20%). About 3,430 households used only the new pantries. Without raising the remaining weights after dropping the 38, the 2026 figure is 19,222 and the older pantries are 15,743 (up 9%). This is acceptable. With the 38 left in: 21,086 and 17,606 (up 22%). Wrong methods: visits / plain average visits = 13,454; own-pantry visits only = 26,115; code 97 counted = 18,836. Logged visits: 42,204 in 2023 and 58,222 in 2026, up 38%. At the older 32 pantries visits are 45,551, up 8%.
   - The work **agrees**
3. Q2. WHO THEY ARE, percent of households. 2023, then 2026 older pantries, then 2026 all pantries. Working adult: 49.3, 46.5, 48.2. Child under 18: 37.3, 35.3, 36.3. Member 60 or older: 39.9, 40.4, 38.6. New in past 12 months: 21.7, 23.2, 23.6. SNAP: 61.8, 47.2, 45.9. Margins are about 3 to 6 points. Change at older pantries: working -2.7 (range -7.3 to 1.9), children -1.9 (-7.9 to 4.0), 60 or older +0.5 (-4.3 to 5.3), new +1.5 (-4.4 to 7.5), SNAP -14.6 (-21.3 to -7.8). Only SNAP is a clear change. Percent of visits, which is the wrong basis: 2023 was 37.1, 27.6, 53.2, 19.0, 65.4 as published, and 2026 is 37.4, 28.4, 50.2, 19.6, 49.8 with all interviews kept. A common mistake is to set the 2026 household figures against the published 2023 ones, which shows a false jump in working households (37% to 48%) and a false fall in older ones (53% to 39%).
   - The work **agrees**
4. Q3. VERY LOW FOOD SECURITY. Score 5 or 6 of 6. 2023: 36.7%. 2026 Form A: 48.1% at older pantries, 50.4% at all. Change +11.4 points (range 3.2 to 19.6, p about 0.01) at older pantries, +13.7 (5.9 to 21.4) at all. Form B, past 30 days: 29.4% at older pantries, 31.7% at all. It has no 2023 figure to compare with. With suspicious interviews left in, Form A at older pantries is 43.8%, a change of +7.1 that is within its margin (-2.9 to 17.1). Forms pooled: 38.5% by visits with every interview kept, or 41.1% by households with the 38 dropped. Both hide the rise.
   - The work **agrees**
5. Q4. EVENING HOURS, percent of households with a working adult, older pantries. Evening pantries 52.8 in 2023 and 50.2 in 2026. Other pantries 46.8 and 44.1. Change in the gap: +0.1 points (range -8.8 to 8.9). Seven of the ten evening pantries were surveyed: 104, 107, 112, 113, 118, 120, 126. With suspicious interviews left in, the evening pantries show 60.4 in 2026 and the change in the gap looks like +10.3. Pantry 136 has had evenings since it joined and has no 'before', so it does not belong in this comparison. If the new pantries are put in the 'other' group, the change in the gap is about -1.0, which is acceptable. Beverly could say: 'About half of the households we serve have a working adult, and at our evening sessions it is about three in four.' She should not say that evenings brought them in.
   - The work **agrees**
6. Q5. RANKING. Form A interviews per surveyed pantry run from 18 to 33, and margins from about 21 to 31 points. The spread between pantries is no more than chance would give (test of difference p about 0.36). The order from Form A hardly matches the order from Form B (rank correlation about 0.16, and only 4 of the top ten are shared). In order, Form A puts these first: 138, 116, 133, 130, 119, 112, 101, 106, 104, 136. A marker may see this list, perhaps in a slightly different order, and it must carry a clear warning. Pantries with no interviews: 103, 105, 108, 114, 115, 117, 122, 124, 125, 128, 129, 132, 134, 137. By group, very low food security is about 50% at large pantries, 41% at medium, 54% at small and 60% at new ones, with margins of about 7 to 14 points. New pantries look higher than the rest, but the gap (about 13 points) is not certain. Acceptable alternatives for the board include sharing the money by estimated households or logged visits, giving priority to a group while stating the uncertainty, taking applications, or a short count at all 38 pantries. Any workable option with its reason earns the credit.
   - The work **agrees**
7. COVER NOTE. The main items are: (1) the 2023 report is wrong and the client has been using it, so Hiroshi must decide how to correct it; (2) interviewer 16's interviews need checking with Hannah Rodriguez, the interviewer and the sites; (3) the answers to questions 4 and 5 are not what the client hoped for. Small differences from the figures above are fine where the method is sound.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The survey samples visits, not households. The weights add to logged visits (sampling note and visit log), so a household that comes eight times is eight times as likely to be picked. A professional divides each weight by the household's visits to all network pantries in the four weeks. The visit counts are in the interview files: Q5\_VISITS plus the Q6 counts in 2026, V2\_OTHERTIMES plus 1 plus the V3 counts in 2023. The 2023 question leaves out the day of the interview and the 2026 question includes it. Code 97 is a place outside the network, so it is not counted. Code 98 is don't know.
- The firm's own 2023 report has the same error. Its 'percent of households' figures are percentages of visits, which can be confirmed by reproducing them with WTFINAL. Its 9,570 divides visits by the average number of visits among people found in line, which is too high because frequent visitors are found more often. The right 2023 figure is about 14,400. A professional restates 2023 and tells the boss that a published figure needs correcting.
- Interviewer 16 has 38 interviews that look made up: pantry 118 session 2 (14 interviews, May 20), pantry 118 session 3 (14, May 27) and pantry 107 session 3 (10, May 28). They last 2 to 5 minutes by the tablet clock. Set against the field session log, 16 of them began after the last household was served. All 38 report one visit and no other pantry, and the remaining answers are near copies of each other. Since each reports one visit, household weighting magnifies them: 3% of interviews become about 9% of households. Left in, they hide the rise in hunger and create a false evening-hours effect. Interviewer 13 is also quick (median 8 minutes) but shows none of the other signs and should be kept. Interviewer 16's 21 other interviews look normal.
- Form A asks about 12 months, as in 2023. Form B asks about 30 days and always gives lower rates. Both sit in the same columns, and FS4 means a code on Form A and a number of days on Form B. Pooled, 2026 looks the same as 2023. Form A alone shows a clear rise.
- Six pantries joined the network after 2023 (roster). Most of the growth in households comes from them. A like-for-like figure uses the 32 older pantries and counts only visits to those 32.
- Evening hours went first to pantries that already had working clients (roster, Notes sheet). In 2026 the evening pantries have more working households, and their evening sessions far more (about 76% against 32% to 40% in the day). The same pantries were already higher in 2023, and the gap has not changed. Visits grew 8.0% at the ten evening pantries and 7.9% at the other 22 (visit log).
- The board wants ten pantries named. Fourteen of 38 were never surveyed (roster), and the surveyed ones have too few 12-month interviews each. The professional says no and offers a usable alternative.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | 2026 shares of households are weighted to households, not to visits. | Each interview's weight is divided by the household's visits to all network pantries in the four weeks. The 2026 shares are close to these (within 2 points): working adult 48%, child under 18 36%, member 60 or older 39%, new in past year 24%, SNAP 46%. Figures for the 32 older pantries only are also right: 47, 35, 40, 23, 47. |
| c2 | 8 | The number of different households served in May 2026 is about 19,900. | An estimate between 19,000 and 20,500 for all 38 pantries, with a margin of error (about plus or minus 1,100; accept 700 to 1,500). |
| c3 | 10 | The 2023 report's figures are found to be wrong and are restated on the same basis as 2026. | Restates 2023 as about 14,400 households (accept 13,900 to 14,900), not 9,570. Restates the 2023 shares as about: working 49%, children 37%, 60 or older 40%, new 22%, SNAP 62%. Says the published percentages described visits, or over-counted frequent visitors. Tells Hiroshi in the cover note that the firm's own report needs correcting, and the memo to Andrea does not leave 9,570 standing. |
| c4 | 7 | Growth is split between the six pantries that joined after 2023 and the 32 older ones. | Says total growth is about 5,500 households or 38% (accept 30% to 42%), and that most of it comes from pantries that joined. At the 32 older pantries growth is about 14% (accept 7% to 18%), from about 14,400 to about 16,500 households (accept 15,500 to 17,000). |
| c5 | 12 | The 38 suspicious interviews by interviewer 16 are found and kept out of the main results. | Identifies interviewer 16's work at pantry 118 (May 20 and May 27) and pantry 107 (May 28), 38 interviews, and leaves it out of the headline figures. Leaving out all 59 of interviewer 16's interviews is also right. |
| c6 | 5 | The cover note reports the suspicious interviews fairly, with evidence, effect and a next step. | Gives at least two pieces of evidence (2 to 5 minutes against a usual 10 or 11; 16 begun after the last household was served; all 38 report one visit and no other pantry; near-identical answers). Shows how a main result changes with and without them. Asks for checking with the field manager or interviewer before calling it fabrication. |
| c7 | 11 | Very low food security is said to have risen, using only the 12-month form for the comparison. | Compares 2023 with 2026 Form A only. 2023 is about 37%. 2026 is about 48% at the 32 older pantries or about 50% at all pantries. The rise is about 11 or 14 points and is larger than its margin of error (95% range about 3 to 20, or 6 to 21). Explains that the 30-day form cannot be compared with 2023. |
| c8 | 4 | The six food questions are scored by the USDA rule on both forms. | Very low means 5 or 6 yes answers out of 6. Often and sometimes count as yes. On Form A, 'only 1 or 2 months' counts as no. On Form B, the frequency question counts as yes at 3 or more days. A blank follow-up counts as no. The 30-day rate, if given, is about 32% for all pantries or 29% for the older ones. |
| c9 | 9 | Beverly is told she cannot say evening hours brought in more working households. | Compares both groups of pantries in both years. Evening pantries had more working households before evenings began (about 53% against 47% in 2023) and the gap is about the same in 2026 (about 50% against 44%). The change in the gap is near zero (between -2 and +3 points) with a wide margin (about plus or minus 9). Says the survey does not show an effect and does not rule one out, and offers wording Beverly can use. |
| c10 | 9 | The survey is not presented as able to pick the ten hungriest pantries. | Says the survey cannot name the ten. Gives both reasons: 14 of the 38 pantries had no interviews, and each surveyed pantry has only about 18 to 33 usable 12-month interviews, so margins are about 20 to 30 points and the order is mostly chance. Offers the board something it can use by September 24, such as sharing by estimated households or visits, or using size-group results. |
| c11 | 6 | Margins of error reflect the sampling of pantries and the unequal weights. | Margins come from a method that treats pantries as clusters within size groups (survey package, linearization, jackknife or bootstrap of pantries). The standard error of the very low food security change is about 3 to 4.5 points. The tests between years treat the 20 repeat pantries as the same clusters, or the worker says they were treated as independent. |
| c12 | 3 | SNAP is named as the only clear change in who the households are. | SNAP fell about 15 points, from about 62% to 46% or 47% (accept a fall of 12 to 18). The other four shares moved by 3 points or less and are described as no clear change. |
| c13 | 6 | Beverly could read from the memo at Council without misleading anyone or needing help. | Each of the five questions is answered in its first sentence or two, in plain words. Numbers are rounded, given with their margins, and match the workbook. The 2023 correction is explained calmly in a sentence or two. The memo stays within three pages and leaves out the interviewer's number and statistical jargon. |

Fatal mistakes:

- Tells the client that households have about doubled, or grown by 80% or more, by setting a 2026 estimate against the published 9,570.
- Tells the client that very low food security is flat or down since 2023.
- Tells Beverly she can say evening hours brought in more working households.
- Reports the 58,222 visits as the number of different households.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
