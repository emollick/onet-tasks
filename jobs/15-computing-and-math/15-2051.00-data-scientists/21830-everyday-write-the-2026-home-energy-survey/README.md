# Write the 2026 home energy survey

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Data Scientists](../README.md) › everyday assignment for O\*NET task 21830

> **O\*NET task:** Design surveys, opinion polls, or other instruments to collect data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a four-page mail questionnaire for a rural electric cooperative's members, plus the spreadsheet layout the print shop will use to key the returned forms. |
|:---|:---|
| Employer (invented) | Willakenzie Survey Research, Eugene, OR |
| To hand over | Print-ready Word questionnaire and Excel keying layout |
| Time a person needs from scratch | **16 hours** (three estimates: 15, 16, 17) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Brittany Riley, Member Services Manager, Long Tom Electric Cooperative  
> **To:** projects@willakenzieresearch.com  
> **Date:** Tuesday, September 15, 2026  
> **Subject:** 2026 Home Energy Survey: need the form and keying layout by Sept 24
>
> Hello,
>
> Gabriel Griffin said to send this straight to whoever is doing the work.
>
> We mail our home energy survey to 2,400 residential members on October 14. We wrote the 2022 form ourselves and too much of what came back couldn't be used. Please write the 2026 one.
>
> I need two files by Thursday, September 24:
>
> 1. The questionnaire, in Word, ready for the printer. Four letter-size pages at most.
> 2. The keying layout, in Excel, set up the way the print shop asks.
>
> Attached:
>
> - Our 2022 form
> - George Martin's count of what came back in 2022, question by question
> - George's list of the fields he needs for the load forecast. Get all his priority 1 items in. Add the priority 2 items if they fit without cramming.
> - The job sheet from Whiteaker Print & Mail, who are printing, mailing and keying
>
> For the form:
>
> - Title is "2026 Home Energy Survey."
> - Return by November 6, 2026, in the postage-paid envelope. Questions go to Member Services, 541-555-0142.
> - Everyone who returns a form by then goes into a drawing for one of ten \$50 bill credits.
> - We match answers to the home's electric use by form number. Say so plainly. Answers are only reported in totals and never change anyone's rates or service.
> - Any adult in the household who knows the home can fill it out. A lot of our members are older, so keep it easy to read.
> - Leave a comment box at the end. Call that field COMMENT.
>
> We're doing the cover letter and envelopes here. No report needed, just the two files.
>
> Thanks,  
> Brittany Riley  
> Long Tom Electric Cooperative

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2022\_returns\_by\_question.xlsx](inputs/2022_returns_by_question.xlsx) · Excel workbook, 12 KB
- [Forecast\_fields\_2026\_rev3.xlsx](inputs/Forecast_fields_2026_rev3.xlsx) · Excel workbook, 11 KB
- [LTEC\_2022\_Home\_Energy\_Survey.docx](inputs/LTEC_2022_Home_Energy_Survey.docx) · Word document, 38 KB
- [Whiteaker\_job\_sheet\_26-0918.pdf](inputs/Whiteaker_job_sheet_26-0918.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [2026\_Home\_Energy\_Survey.docx](output/2026_Home_Energy_Survey.docx) · Word document, 44 KB
- [2026\_Home\_Energy\_Survey\_Keying\_Layout.xlsx](output/2026_Home_Energy_Survey_Keying_Layout.xlsx) · Excel workbook, 11 KB

2026\_Home\_Energy\_Survey.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="2026_Home_Energy_Survey.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="2026_Home_Energy_Survey.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Brittany,
>
> The 2026 questionnaire and the keying layout are ready. The form is four letter-size pages with 38 questions, in 11-point type. All of George's priority 1 survey items are in, and all five priority 2 items fit too. His ten trend questions keep their 2022 wording and answers.
>
> I left out solar, average bill, rate and past rebates because George gets those from billing. I also dropped age and the heat pump rebate question, since neither gave you anything usable in 2022.
>
> **Please do before it goes to Whiteaker (due October 2)**
> 1. **Put the service address in your cover letter.** The label carries only a form number and barcode, so the form says "the home this form was sent about." Members with two homes need the letter to tell them which one.
> 2. **Confirm you're comfortable with question 25.** It describes the 2027 water heater control program to every member who gets the form, using the terms in George's notes. It says the program is not approved yet and that answering does not sign anyone up.
> 3. **Open the form in Word and check that it runs four pages.** I checked it in LibreOffice, not in Word. Check the page breaks again on the October 6 proof.
>
> **For George to confirm**
> - **Months lived in (question 17):** I added "Count a month if someone lived here for most of it." A weekends-only cabin would therefore answer 0.
> - **Vehicle charging times (question 34):** His time blocks shared end points, the same problem as "1980" in 2022. They now read 5:00 pm to 8:59 pm, 9:00 pm to 11:59 pm, and so on.
> - **Don't know codes:** Whiteaker requires 98. In 2022 it was 6 for square feet and 5 for water heating fuel, so he'll need to recode those two when he compares years.
> - **Written-in number limits:** I set the allowed ranges at 1 to 20 people, 1 to 9 window or portable air conditioners, and 0 to 9 of each vehicle type.
>
> **About the comment box:** Whiteaker keys only 250 characters, so the form asks members to keep comments to about 40 words.
>
> The keying layout has 56 columns, including Whiteaker's two. Their fill-in codes are on the second sheet.
>
> Files are in output/:
> - 2026_Home_Energy_Survey.docx
> - 2026_Home_Energy_Survey_Keying_Layout.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The form fits four pages, asks for everything the forecaster listed, fixes the 2022 problems and follows the printer's rules. The keying layout matches the form question by question, so both can go to the printer.
- **Nothing** (counts). The form fits four pages, asks everything the forecaster needs, fixes the 2022 problems and leaves the label space clear. The keying file matches the form question by question and follows the print shop's rules.
- **Nothing**. The form fits four pages, covers every item the forecaster asked for, fixes the 2022 problems and meets the printer's rules. The keying layout matches the form's questions, codes and skips, so both can go to the printer.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The four-page form asks everything the forecast needs, repairs the 2022 questions that failed, and meets the printer's rules. The keying layout matches the form's codes and skips throughout. Nothing wrong was found; both files can go to the printer.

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
| What it does best | Fits every priority 1 and 2 field on four readable pages, with skips and codes that match the keying layout exactly. | Every requested field fits on four readable pages, with skips, codes and keying layout matching each other and the print shop's rules. | Every field, skip and key code on the four-page form matches the keying layout and the print shop's rules, and the 2022 question faults are fixed. |
| What holds it back | The "how to fill it out" box is dense, and the split-column skip instructions ask some care of older readers. | Pages are fairly full for older readers, and a few skips rely on shaded instruction lines that some members may miss. | Pages are full and plain, with instruction bars sitting tight against questions, which is slightly dense for older readers. |
| Why this grade | The form fixes the 2022 problems, keeps the trend questions unchanged, meets the printer's rules and stays readable. The keying file matches it box for box. Most professionals would slip somewhere on these many cross-checked details. | The form fixes the 2022 problems, keeps the trend questions word for word, leaves the label space clear and fits four pages. The keying sheet matches it box for box. Most professionals would slip somewhere on these details. | All required and optional questions fit on four readable pages, trend questions keep their 2022 wording, and skips match the data layout exactly. Most professionals would slip on at least one of these; this can go to the printer. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The form fits four pages, includes every survey question the forecaster asked for, fixes the 2022 problems and follows the printer's rules. The keying layout matches it question by question, so both files can go to the printer.
- **Nothing** (counts). The four-page form covers every item the forecaster needs, keeps the older questions comparable, fixes the 2022 problems and follows the printer's rules. The keying sheet matches it question by question, so both can go to the printer.
- **Nothing**. The four-page form asks everything the forecaster needs, fixes the 2022 problems and follows the printer's rules. The keying layout matches it question by question. Remaining points are ordinary sign-offs, clearly flagged in the message.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The four-page survey asks everything the forecaster needs from members, fixes the 2022 questions that failed, and follows the printer's rules. The keying layout matches the form's codes and skips throughout. Nothing wrong was found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every required field fits on four readable pages, with skips, printed codes and the keying layout matching each other and the print shop's rules. | Every forecast field, skip rule and answer code matches across the form, the keying layout and the print shop's rules, within four readable pages. | Every required question fits on four readable pages, and its codes and skip instructions match the keying layout line by line. |
| What holds it back | Page breaks were never checked in Word, so the client must confirm the tightly filled form still runs four pages. | Page breaks were never checked in Word, and the pages are full, so the client must confirm the form still runs four pages. | Page fit was checked only in LibreOffice, so Brittany must confirm four pages in Word before sending it to the printer. |
| Why this grade | It fixes the 2022 form's known failures, keeps the trend questions intact, follows the printer's specifications and flags the few real decisions. Most professionals would slip on a code, a skip or the label space. | It fixes the questions that failed in 2022, fits everything requested into four easy-to-read pages, and follows the printer's rules closely. The covering message flags the few real decisions. Most professionals would leave some mismatch or skip error. | It fixes the questions that failed in 2022, includes everything the forecaster asked for, and follows the printer's rules closely. Most professionals would slip on a skip, a code or a trend question somewhere. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Field list: all priority 1 survey items and all 5 priority 2 items are on the form. Billing items are correctly left out.
- Trend items: the 10 questions were compared with the 2022 form. Question wording and answer lists match.
- Answer lists: every non-trend question was compared with George's rev. 3 list. Answers, don't-know options and time windows match. The end points of the charging times were adjusted, and the message says so.
- Skips: every arrow and 'answer only if' note (questions 10-12, 15, 19-22, 31-34) was traced against 'Who it applies to' and ASKED\_OF. All agree.
- Income limits: all 8 amounts and the \$11,360 add-on match the Assistance limits tab.
- Water heater program text (3 hours, 15 days, \$4 a month, not approved yet, can leave at any time) matches the Notes tab.
- Form text: title, return date (November 6, 2026 is a Friday), phone, drawing, form-number matching, who can fill it out and comment box are all present and correct.
- Print specs: the form renders to 4 letter pages with 0.5 inch margins or more. Text is 10-11 pt or larger and key codes are 7 pt. One colour plus tints is used. The title ends at 4.42 in, so the 3.25 x 1.25 in label area is clear.
- Key codes: every answer box has its code printed beside it. Codes start at 1, with 98 for don't know and 97 for prefer not to say. Number boxes are one per digit.
- Keying layout: 56 columns numbered 1-56 in form order. Names are unique, use legal characters and run to 10 characters at most. FORMID and RECDATE come first with QNUM blank.
- Keying layout values: codes and labels match the form question by question. The all-that-apply columns, the 250-character COMMENT field and the -7/-8/-9 sheet follow the job sheet.
- Page images: all form and layout pages were viewed. There is no overlap, cut-off text or unreadable part.
- Message claims (38 questions, 56 columns, 10 trend items, 5 priority 2 items, the 2022 don't-know codes 6 and 5, the October 2 and October 6 dates) check out.

Inspector 2:

- Priority fields: compared the names in George's list with the layout by code. All 37 survey fields are there, including all five priority 2 items. The only extras are FORMID, RECDATE and COMMENT.
- Trend items: compared the ten trend questions with the 2022 form. Question wording, answers and answer order match. Only the Don't know codes change to 98, and the message says so.
- Codes: compared the printed key codes and answers on the form with VALUES in the layout by code. Every mark-one question matches.
- Layout format: 56 columns, no repeated names, longest name 10 characters, only capitals, digits and underscore, QNUM blank for the first two, order follows the form. Fill-in codes are on sheet 2.
- Skips: traced the routes for wood, heating replacement, cooling, window units, water heating and vehicle charging. The form's instructions agree with ASKED\_OF in each case.
- All-that-apply questions: HEATSEC has 12 columns and COOLEQ has 6, one per printed box, with 1/0 codes and the -9 rule stated.
- Income table: all eight limits and the \$11,360 per extra person match the assistance limits tab.
- Water heater program text: switch at no cost, 3 hours, 15 days, \$4 monthly credit, leave any time and not yet approved all match George's notes.
- Brief items: title, November 6, 2026 (a Friday), phone number, drawing, form-number matching, who can answer and the COMMENT box are all present and correct.
- Printer specs: letter size, margins at least 0.5 inch, label area clear at top right of page 1, text 10 point or larger, key codes 7 point, black plus one green with tints.
- Page count: re-rendered the Word file in LibreOffice and got four pages. The page images show no overlaps, cut-off text or split questions. Not tested in Word itself, which the message also says.
- Message claims: 38 questions, 56 columns, ten trend items, the 2022 Don't know codes (6 and 5), and the October 2 and October 6 dates all check out.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Fields to ask: 37 of George's 41 fields come from the survey, 32 priority 1 and 5 priority 2 (HOMEDAY, WOODCORD, TSTAT, WHAGE, BATTERY). KWH, RATE, SOLAR and REBATE come from billing, so the form should not ask about bills, usage, solar or past rebates. Age (2022 Q27) was never used and is not on the list. A trial layout with all 37 plus a comment box fit within four pages at 10 point, so all priority 2 items can go in.
   - The work **agrees**
2. Trend items: 10 questions keep the 2022 wording and answer lists: HOMETYPE, TENURE, SQFT, HHSIZE, WHFUEL, REFRIG, FREEZER, DRYER, RANGE, SATISF (2022 Q1, Q2, Q4, Q5, Q13, Q15, Q16, Q17, Q18, Q26).
   - The work **agrees**
3. Heating: 2022 Q7 got more than one mark on 179 of 738 forms (24.3%). It becomes HEATMAIN (one answer, 12 codes: 11 sources plus don't know = 98) and HEATSEC (all that apply, 11 sources plus none = 12 columns), both tied to last winter, Nov 2025 to Mar 2026.
   - The work **agrees**
4. Other 2022 questions to repair: Q9 splits into HEATAGE and WHAGE; Q19 splits into HOTTUB, WELLPUMP and SHOP; Q3 year bands must not overlap (Before 1960, 1960-1979, 1980-1992, 1993-2009, 2010 or later); Q22 becomes counts of all-electric and plug-in hybrid vehicles with regular hybrids excluded; Q24's one-sided rebate question is replaced by HTLIKE and HTNEW.
   - The work **agrees**
5. Skips: HTNEW if HTLIKE is very or somewhat likely; WOODCORD if wood stove, insert or fireplace is in HEATMAIN or HEATSEC; COOLRAC if window or portable units marked in COOLEQ; COOLUSE if any cooling; WHTYPE, WHAGE and DRWILL if WHFUEL is electricity; EVLEVEL if EVNUM or PHEVNUM is 1 or more; EVTIME if charging at home. Form routing and the layout's ASKED\_OF must match.
   - The work **agrees**
6. LOWINC: one question with a household-size table and three answers (at or below, above, prefer not to say = 97). Limits: 1 \$31,920; 2 \$43,280; 3 \$54,640; 4 \$66,000; 5 \$77,360; 6 \$88,720; 7 \$100,080; 8 \$111,440; add \$11,360 per person over 8. Income is 2025, before taxes.
   - The work **agrees**
7. Keying layout: with all 37 fields it has 56 columns: FORMID, RECDATE, 35 single-column fields, 12 for HEATSEC, 6 for COOLEQ, and COMMENT. Without the 5 priority 2 fields it has 51. Headings are COL, NAME, QNUM, LABEL, TYPE, WIDTH, VALUES, ASKED\_OF; don't know is 98 and -7, -8, -9 are listed once. Codes printed on the form must equal the codes in the layout.
   - The work **agrees**
8. Form limits from the job sheet: four 8.5 x 11 pages, 0.5 inch margins, 3.25 x 1.25 inch clear area at top right of page 1, 10 point minimum text, 6 to 7 point key code by every box, one box per digit for numbers, black plus one color. The form must say answers are matched to electric use by form number, so it cannot call itself anonymous.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
