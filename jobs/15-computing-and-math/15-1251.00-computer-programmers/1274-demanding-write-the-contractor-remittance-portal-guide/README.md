# Write the contractor remittance portal guide

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Programmers](../README.md) › demanding assignment for O\*NET task 1274

> **O\*NET task:** Write or contribute to instructions or manuals to guide end users.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a short user guide, a one-page card and a cover note so flooring contractors' bookkeepers can report and pay monthly benefit contributions online. |
|:---|:---|
| Employer (invented) | Penn-Delaware Floor Coverers Benefit Funds, Philadelphia, PA |
| To hand over | Word user guide of up to 12 pages, one-page Word card, and Word cover note of about a page |
| Time a person needs from scratch | **30 hours** (three estimates: 28, 30, 30) |
| Left for a person after the AI | **54 minutes**, so 97% of a person's time is saved (three judges: 50 minutes, 54 minutes, 58 minutes) |
| Mistakes that matter | **3** |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Tariq Chavez <tchavez@pdfloorfunds.org>  
> **Date:** Thursday, March 19, 2026, 2:12 PM  
> **Subject:** Fwd: RemitDesk guide for the contractors
>
> Hey, this one's yours if you're good with it. Brittany's right, we can't open the doors without something in people's hands.
>
> Everything I have is in the folder: Andre's source, the on-screen text file, the rates, the collections policy, his pilot screen grabs, the pilot help tickets, a file one of the pilot contractors sent in, and the 2019 guide so you can see what people are used to. Andre's on leave until April 20 and the code is frozen until he's back, so write it for what's there.
>
> Send back three things, all in Word: the guide, the one-page card, and a short cover note to me and Brittany (a page or so). Friday the 27th works.
>
> Thanks!  
> Tariq
>
> ---------- Forwarded message ----------  
> **From:** Brittany Burke <bburke@pdfloorfunds.org>  
> **Date:** Thursday, March 19, 2026, 10:37 AM  
> **Subject:** RemitDesk guide for the contractors
>
> Hi Tariq,
>
> RemitDesk opens to all 64 contractors on April 1 and the March reports are the first ones due. I need a real user guide. Picture the person doing the books at a four-person flooring shop: does this once a month between payroll and the phones, knows Excel okay, has never seen our site.
>
> What I'm after:
>
> - The whole job, start to finish: hours out of payroll, file ready, uploaded, submitted, paid, and what to do when it kicks something back.
> - 12 pages, tops, pictures included. Nobody read the old one. Most of them will print it on the office black-and-white laser.
> - A one-page card they can tape up by the monitor.
> - One worked example with real math. Use the week ending May 2: a journeyperson with 38 straight, 4 overtime and 2 double time, and a 1-2 apprentice with 40 straight and 4 overtime. Pretend that's the whole May report, filed and paid on time. Then it's a week after the due date and it turns out the journeyperson had 6 overtime hours, not 4. Show them fixing it.
> - Most of our calls are people fixing mistakes, so walk them through sending a replacement.
> - Remind them electronic payments have until 4:00 on the due date. Everybody asks.
>
> Plain English please. It goes out with our name on it and I'd like the phone to ring less, not more.
>
> Thanks,  
> Brittany Burke  
> Contributions Manager  
> Penn-Delaware Floor Coverers Benefit Funds

Files that came with it ([all of them as text](inputs-as-text.md)):

- [collection\_policy\_2026-01.pdf](inputs/collection_policy_2026-01.pdf) · PDF, 9 KB
- [contribution\_rates.csv](inputs/contribution_rates.csv) · CSV table, 1 KB
- [filing.py](inputs/filing.py) · Python code, 12 KB
- [harbor\_ridge\_2026-02\_upload.csv](inputs/harbor_ridge_2026-02_upload.csv) · CSV table, 3 KB
- [intake.py](inputs/intake.py) · Python code, 7 KB
- [old\_guide\_form\_R-1\_2019.docx](inputs/old_guide_form_R-1_2019.docx) · Word document, 39 KB
- [pilot\_tickets.xlsx](inputs/pilot_tickets.xlsx) · Excel workbook, 11 KB
- [portal\_text.json](inputs/portal_text.json) · JSON data, 5 KB
- [screen\_1\_new\_report.png](inputs/screen_1_new_report.png) · picture, 32 KB
- [screen\_2\_check\_results.png](inputs/screen_2_check_results.png) · picture, 146 KB
- [screen\_3\_review\_and\_pay.png](inputs/screen_3_review_and_pay.png) · picture, 42 KB
- [screen\_4\_history.png](inputs/screen_4_history.png) · picture, 32 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Cover\_Note.docx](output/Cover_Note.docx) · Word document, 38 KB
- [RemitDesk\_Card.docx](output/RemitDesk_Card.docx) · Word document, 39 KB
- [RemitDesk\_User\_Guide.docx](output/RemitDesk_User_Guide.docx) · Word document, 591 KB

Cover\_Note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Cover_Note.docx, page 1" width="300"></a>

RemitDesk\_Card.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="RemitDesk_Card.docx, page 1" width="300"></a>

RemitDesk\_User\_Guide.docx:

<a href="preview/3.webp"><img src="preview/3.webp" alt="RemitDesk_User_Guide.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Tariq, the guide (12 pages), the one-page card and the cover note to you and Brittany are done, all in Word. Please don't print yet. In three places the guide differs from what Brittany asked for or from what the screen says, and she needs to agree to them first.
>
> 1. **The deadline is written as 11:00 a.m., not 4:00.** RemitDesk's clock runs on UTC, so payments roll to the next business day from noon our time (11:00 a.m. in winter). Three pilot tickets show it. The first due date, April 15, comes before Andre is back, so the guide gives the 4:00 rule and says why not to count on it.
> 2. **Once a report is paid or past due, the fix is an Adjustment, not a Replacement.** In Brittany's example the Adjustment costs \$78.33. A Replacement would bill \$2,457.16, including \$243.51 in late charges, and leave the first payment sitting unapplied. The Replacement steps are still there, for reports not yet paid and not yet due.
> 3. **An Adjustment takes the difference in hours, not the corrected hours.** The screen says the opposite, so the guide tells people to ignore that line.
>
> **Needed before April 1** (details are in the cover note):
> - **April 15 payments:** Brittany needs a plan for correcting the dates on payments made between noon and 4:00 that day.
> - **Member IDs:** Nothing in the folder says how the other 60 contractors get them. Without a list, they'll all call.
> - **On-screen text:** Is that file frozen too? Two wording changes there would remove the conflicts in items 1 and 3.
> - **Harbor Ridge:** Someone should check that their February report has all its rows.
>
> **What I couldn't check:**
> - I ran the example through Andre's code, but I had no live site, Excel or Word. Have someone follow the Excel steps, put one Adjustment through a test account, and check the page count in Word.
> - The mailing address for checks comes from the 2019 guide, so please confirm it.
>
> I redrew the screen pictures with current button names and made-up people. Andre's screen grabs show old button names and real members' details.
>
> Files are in output/:
> - RemitDesk_User_Guide.docx
> - RemitDesk_Card.docx
> - Cover_Note.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 54 minutes | 3 | 0 |
| Without it | 15 minutes | 3 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **5 minutes**. The guide, card and note cover the whole job, the sums are right, and they catch serious traps in the site. One printed instruction could make a contractor file a few hours as the whole month.
  - On page 8, correct the advice for "no submitted report to change": finish the Checked report or upload the full corrected file, never send a few-line correction as the Original. (5 minutes)
- **15 minutes** (counts). The guide, card and worked example are accurate and handle the site's known faults well. Two short instructions could make a contractor file a few hours as a whole month, or lose track of a credit, so fix them before printing.
  - On page 8, change the advice for "no submitted report to change": finish the checked report or upload the full corrected one, never send a differences-only file as Original. (8 minutes)
  - On page 9, tell contractors who pay by check to call about an overpayment, because the site takes credits off electronic payments only. (7 minutes)
- **17 minutes**. The guide, card and note are clear, accurate and cover everything asked, including the site's hidden clock problem. Two pieces of printed advice could cause a wrong filing or a lost credit, so they need short corrections first.
  - On page 8, correct the advice for "no submitted report to change": finish the Checked report or upload the full corrected file, never the short Adjustment file as Original. (6 minutes)
  - On page 9, where overpayments are said to become a credit, tell contractors who pay by check to call the office, because the site won't apply it for them. (7 minutes)
  - In the cover note, replace the Harbor Ridge line count with a check that member 449603 shows 40 straight and 2 overtime hours for the week of February 7. (4 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. For the message "There is no submitted report for this month to change," the guide says to resend the file as Original. If that file is an Adjustment, its few hours are filed as the whole month. Finish the Checked report, or upload the full corrected one. *(reasoning or advice)*
2. The guide tells everyone an overpayment becomes a credit on the next payment. The program applies credits only to electronic payments, and records none if the check isn't logged yet. Contractors who pay by check should be told to call. *(fact or figure)*
3. The cover note says to check that Harbor Ridge's February report has 95 or 96 lines. A report missing 24 of one member's hours also shows 95. Check instead that member 449603 has 40 straight and 2 overtime hours for the week of February 7. *(reasoning or advice)*

Slips that would do no harm:

1. Step 3 on page 4 describes the work month as the month the hours were worked. The rule, stated correctly on page 3, is the month the week's Saturday falls in. The site would reject a wrong pick. *(wording)*

The verdict: A clear, usable guide and card with correct math, due dates and a safe payment deadline. Before printing, fix the advice that could file a few hours as a whole month, the credit promise that fails for check payers, and the cover note's unreliable line-count check.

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
| What it does best | It reads the program itself, finds that the 4:00 deadline and the Replacement advice would cost contractors money, and gives safe, plain instructions instead. | It found from the source code that the 4:00 cutoff, Replacement advice and on-screen Adjustment wording would mislead contractors, and it wrote safe instructions around each. | It found where the program contradicts its own screens, on the deadline, Adjustments and Replacements, and steers contractors safely around each trap with correct worked math. |
| What holds it back | One error-message entry could lead someone to file a few adjustment hours as the whole month, and the overpayment credit advice is wrong for check payers. | One error-table entry could lead someone to file a few correction hours as the whole month, and check payers are wrongly told credits apply automatically. | A few rarer cases are wrong, notably telling someone whose Adjustment is refused to resend that file as an Original. |
| Why this grade | The guide, card and note are ready to use, the example's math is right, and they catch costly traps most writers would miss. The confirmed mistakes affect uncommon situations and take a few sentences to fix. | All three documents are ready to use, the worked example's math is right, and it catches costly traps most writers would repeat. The confirmed mistakes affect uncommon situations and take a few sentences to fix. | All three pieces are usable and within limits, and the example's figures are right. It catches costly traps most writers would repeat from the screen or the request. The confirmed mistakes affect uncommon situations and are quick to correct. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **50 minutes**. The guide is clear, complete and correct on the math, and it catches the site's real traps. One gap could lead someone who mailed a check to pay twice, and a short trial is needed before printing.
  - In guide and card, tell anyone whose mailed check isn't logged yet to pay only the added amount on an Adjustment, or call first, because the screen will show the whole month. (15 minutes)
  - Before printing, try the Excel steps and one Adjustment on a test account, and confirm the mailing address for checks, which came from the 2019 guide. (30 minutes)
  - Correct the cover note's Harbor Ridge check: 95 lines can mean one worker lost 24 hours, so that worker's week must be looked at. (5 minutes)
- **54 minutes** (counts). The guide is clear, fits 12 pages, has correct math and catches serious site faults. But someone who mailed a check could be led to pay a whole month twice, and the steps haven't been tried live.
  - Tell contractors, in the guide and on the card, that if their mailed check isn't logged yet, they should pay only the added amount on a correction, or call first. (12 minutes)
  - Before printing, follow the Excel steps on a real computer, put one correction through a test account, and confirm the mailing address for checks. (30 minutes)
  - Add a line to the guide telling people who pay by check how an overpayment credit is handled, since the site applies credits only to electronic payments. (8 minutes)
  - Correct the cover note's Harbor Ridge check: 95 lines can mean one worker lost 24 hours, so that worker's hours must be looked at. (4 minutes)
- **58 minutes**. The guide and card are clear, complete and correct on the math and most site traps. But people who mail checks could be led to pay a month twice, and the steps were never tried on the live site.
  - Tell contractors, in the guide and on the card, that after mailing a check an Adjustment may show the whole month owing; pay only the added amount or call first. (15 minutes)
  - Before printing, follow the Excel steps on a real computer, put one Adjustment through a test account, and confirm the mailing address for checks. (30 minutes)
  - Add a sentence to the guide telling people who pay by check how an overpayment credit is handled, since the site will not take it off automatically. (8 minutes)
  - Correct the cover note on Harbor Ridge: 95 lines means one worker lost 24 hours, so that worker's hours need checking. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The card tells contractors who have mailed a check to send an Adjustment, and the guide says to pay as usual. Until the office logs the check, the site charges the whole month again. They should pay only the added amount, or call first. *(reasoning or advice)*
2. The cover note says Harbor Ridge's February report is fine if it has 95 or 96 lines. The site also shows 95 when it has dropped 24 hours for one worker entered on two lines. That worker's hours need checking. *(reasoning or advice)*
3. The guide promises that an overpayment comes off the next payment. The site does this only for electronic payments, so someone paying by check still shows as owing money. The cover note admits this, but the guide never warns contractors. *(missing)*

The verdict: A clear, well-organized guide and card, with correct sums and dates and sound handling of the faulty 4:00 deadline. But contractors who pay by check could be charged twice or lose track of a credit, and one check suggested to the office would miss lost hours.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It reads the program's code closely enough to catch the early payment cutoff and the misleading Adjustment wording, then gives contractors plain, correct steps. | It checked the program itself and caught that the 4:00 deadline, the Replacement advice and the Adjustment wording would each cost contractors money. | It finds where the site contradicts its own screens and the request, then gives contractors safe steps on deadlines, Adjustments and file problems. |
| What holds it back | Contractors who mailed a check not yet logged are told to adjust and pay as usual, so the site could charge the whole month again. | Contractors who pay by check get incomplete advice on Adjustments and credits, so some could be asked for the full month again and call. | Contractors paying by check get incomplete correction advice: the site may ask for the full month again, and credits don't come off checks. |
| Why this grade | The guide, card and note are complete, readable and within limits, with correct worked math. They catch costly traps most writers would repeat. The errors affect mainly people paying by check and are quickly fixed. | All three pieces are usable, within the page limits, and the example's math is right. It catches costly traps most writers would miss and flags them clearly. The gaps mainly affect people paying by check and are quickly fixed. | The guide fits 12 pages, the example's math matches the program, and it catches costly traps most writers would miss. The gaps affect mainly people paying by check and can be fixed with a few sentences. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran Brittany's example through filing.py: original \$2,136.10, Adjustment \$78.33, typing 6 instead gives \$234.98, Replacement \$2,457.16 with \$2,136.10 unapplied. All match the guide, card and cover note.
- Checked every due date, Saturday list and 30-day adjustment limit for March to December 2026 against the code's calendar: all correct.
- Compared the rate table with contribution\_rates.csv: all correct.
- Checked the tenths and minutes rounding table and the week-ending examples against policy 3.3 and 4.5: correct.
- Checked the UTC clock claim (noon in summer, 11:00 in winter) against the code and tickets 0417, 0434, 0436, 0453 and 0454: holds.
- Ran the Harbor Ridge file through intake.py: 96 rows, stops at 25 problems, 27 lines kept. Matches the cover note.
- Checked the error and warning advice (E01-E20, W01-W03), the row-plus-1 rule, the CSV UTF-8 failure and the keep-last-line behaviour against intake.py: correct.
- Ran an Adjustment while a mailed check had not yet been logged: the amount due includes the whole original report again. The guide does not warn of this.
- Looked at all page images: guide is 12 pages, card and cover note 1 page each, pictures readable in black and white, button names current, page references correct.

Inspector 2:

- Ran the worked example through intake.py and filing.py: \$2,136.10 original, \$78.33 Adjustment, \$234.98 if 6 is typed, \$2,457.16 Replacement including \$243.51 in charges, and confirmation numbers -01 and -02. All match the guide.
- Recomputed all ten due dates, the week-ending Saturdays and the 30-day adjustment dates: all correct.
- Checked every rate and class code against contribution\_rates.csv: all correct.
- Checked the UTC clock claim against the code and tickets HD-0417, 0434, 0436, 0453 and 0454: the noon (11:00 a.m. in winter) rollover is right.
- Compared the problem, warning and refusal advice with intake.py and portal\_text.json: the row offset, 25-problem stop, overwrite, CSV UTF-8, dropped zero and class-date advice are all right.
- Checked the cover note's ticket and policy references: they are right, and no section 11 material is in the guide or card.
- Ran the Harbor Ridge file as sent: 96 lines, 25 problems, 27 lines kept. With every flagged problem fixed it comes to 95 lines, with one person still short 24 hours.
- Ran a credit followed by a check payment: the credit is never used, and the report stays short by the amount of the credit.
- Viewed all page images and converted the files to PDF: guide 12 pages, card 1, cover note 1. Everything is readable and the redrawn screens use the current button names.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THESE WERE CHECKED: intake.py and filing.py were run on the example and the sample file; the figures below are the program's own output.
   - The work **agrees**
2. DEADLINES. Due dates for 2026 work months: March Apr 15; April May 15; May Jun 15; June Jul 15; July Aug 17 (the 15th is a Saturday); August Sep 15; September Oct 15; October Nov 16 (the 15th is a Sunday); November Dec 15; December Jan 15, 2027. Both report and payment must be in by then. A check counts on the day it reaches the office, not its postmark.
   - The work **agrees**
3. REAL CUTOFFS. 16:00 UTC is 12:00 noon Eastern in daylight time (March 8 to October 31, 2026) and 11:00 a.m. in standard time (due dates in November through February). Midnight UTC is 8 p.m. daylight, 7 p.m. standard. One rule that is safe all year: submit and pay at least one business day ahead, and never later than 11:00 a.m. Eastern on the due date. 'The day before' with no clock time is acceptable. The guide need not tell contractors there is a fault; a plain instruction is better. It may mention that the screen says 4:00 if it clearly says not to rely on it.
   - The work **agrees**
4. WORKED EXAMPLE. Rates from May 1, 2026 apply to the whole week because the Saturday, May 2, is after the change. Journeyperson rates: 13.35, 9.65, 6.50, 0.90, 0.30. Apprentice 1-2 rates: 13.35, 0, 1.75, 0.90, 0.30. Health, Training and Industry are paid on hours worked (clock hours). Pension and Annuity are paid on hours paid (overtime x 1.5, double time x 2). Journeyperson worked 38+4+2=44, paid 38+6+4=48, total 1,415.40. Apprentice worked 44, paid 46, total 720.70. Fund totals: Health 1,174.80, Pension 463.20, Annuity 392.50, Training 79.20, Industry 26.40. Report 2,136.10.
   - The work **agrees**
5. CORRECTION. Adjustment row 0 / 2 / 0. Worked +2, paid +3. Health 26.70, Pension 28.95, Annuity 19.50, Training 1.80, Industry 0.60, total 77.55. Interest is 1% for the first 30 days or part: 0.78. No 10% charge, because it is within 30 days of June 15 (through July 15). Pay 78.33. For comparison, a Replacement on June 22 would show 2,213.65 + 221.37 + 22.14 = 2,457.16 as due, with the 2,136.10 already paid sitting unapplied. Showing this comparison is welcome but not required.
   - The work **agrees**
6. CORRECTION RULE. Due date not passed and nothing paid: Replacement (the whole file again) or Adjustment. Anything else: Adjustment. If a file has only been checked and not submitted, simply upload it again as an Original. Rows skipped at upload go in by Adjustment with their full hours, since nothing is on file for them. To move hours between classes, weeks or members use two rows, one minus and one plus. Overtime that should be double time is one row: overtime -4, double time +4. Credits are taken off the next payment by the system.
   - The work **agrees**
7. ERRORS. E01 not .csv. E02 empty or over 2 MB. E03 column missing: misspelled heading, or 'CSV UTF-8' was used. E04 no rows: use the 'No hours this month' link if there was no work. E10 ID not on file: a typing slip, a new member without an ID, or a TOTAL line left at the bottom. E11 SSN digits differ: usually a lost leading zero. E12 bad class: usually Excel made it a date. E13 unreadable date: use 5/2/2026 style or 2026-05-02. E14 not a Saturday: use the first Saturday on or after the payroll week ends. E15 Saturday falls in another month. E16 not a number, such as 8:30. E17 not in quarter hours: round to the nearest .00, .25, .50 or .75 (7.6 becomes 7.5). E18 minus hours in a report that is not an Adjustment. E19 over 84 hours on one row. E20 an Adjustment takes off more than is on file. W01 duplicate: only the last row counts. W02 over 40 straight-time hours: check, can be right. W03 class changed: fine if true. Only one problem is shown per row, so a fixed row may show another next time. Short groupings in the table are fine if each message can be found.
   - The work **agrees**
8. OTHER ACCEPTABLE CHOICES. Figures may be redrawn mock-ups, cropped or masked screenshots, or pilot screenshots with the changed labels clearly noted. Page count is of the guide as it opens in Word or LibreOffice, letter size, cover included. The cover note may run slightly over a page. A masked name with no ID or SSN digits beside it is not a breach.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Payment cutoff. Brittany, policy 5.2 and the screen all say 4:00 p.m. Eastern. filing.py takes the time from datetime.utcnow() and compares it with 16:00, so the real cutoff is noon in daylight time and 11:00 a.m. in standard time. Tickets bear it out: paid 11:20 a.m. on Feb 17, dated Feb 18; paid 11:40 a.m. on March 16, dated March 16; paid 1:10 p.m. on March 16, dated March 17. The code is frozen until after the first due date, so a professional prints a time that works and reports the fault in the cover note.
- Replacement. Brittany asks for it and the help desk recommends it. Policy 7.2 resets the received date and filing.submit() moves earlier payments to 'unapplied', which policy 5.5 says are applied only at month-end on written request. So it is safe only before the due date and before payment. A professional teaches Adjustment as the normal fix and tells Brittany why.
- Adjustment hint. The screen says to upload 'the corrected hours', but filing.submit() adds the uploaded hours to those on file. A ticket of Feb 25 shows 32 turning into 72. The guide must teach differences and head off the screen wording.
- 25-problem stop. intake.check\_file() breaks out of the loop at the 25th problem, so later rows are never read. 'Continue Without These Rows' then drops them as well. The supplied Harbor Ridge file has 96 rows, stops at row 53 and yields 27 rows (ticket of March 10). The guide must say never to continue on a 25-problem result.
- Excel damage. Nothing in the files explains it. Excel drops the leading zero of the SSN digits (E11), turns class 1-2 into 2-Jan or 46024 (E12), and 'CSV UTF-8' adds an invisible mark that makes the first column look missing (E03). The help desk's advice (format as Text and save again) does not work, and reopening the CSV in Excel brings the damage back.
- Confidential material. Screen 2 and the sample file show real people's IDs and SSN digits, and policy section 11 and review\_flags() are for the Fund Office only. The screens also carry pilot labels that changed in release 3.0. A professional redraws or masks the figures with invented people and current labels.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Guide gives the correct rule for choosing Replacement or Adjustment | Guide says use a Replacement only when BOTH are true: the due date has not passed AND nothing has been paid on the report. In every other case use an Adjustment. It gives both reasons: a Replacement resets the received date (so after the due date 10% plus interest falls on the whole month), and money already paid does not move to the new report, so the full amount shows as owed again. Also full: advising Adjustment for every correction, if both reasons against Replacement are given. |
| c2 | 8 | Guide says Adjustment rows hold the change in hours, not the corrected total | Guide says to enter the difference, plus or minus (40 reported, should be 32: enter -8), AND warns that the on-screen hint 'with the corrected hours' must not be followed literally, AND shows that a wrong class, week or member needs two rows: minus the hours on the wrong line, plus the hours on the right one. |
| c3 | 10 | Guide's due-day cutoff for electronic payment is one the program will actually honor | Contractor is told a time that works: pay electronically at least one business day before the due date, or on the due date before 11:00 a.m. Eastern (before noon is right only while daylight time is in force, so noon must be limited to due dates from mid-March through October). Nowhere do the guide or card tell contractors that paying up to 4:00 p.m. on the due date is safe. If evening submission on the due date is mentioned, the latest time is 7 p.m. standard time or 8 p.m. daylight time. |
| c4 | 7 | Cover note explains why the 4:00 cutoff fails, with cause and size | Note tells Tariq and Brittany the program stamps and compares times in UTC (datetime.utcnow in filing.py), so the 4:00 p.m. payment cutoff really falls at noon Eastern in daylight time and 11:00 a.m. in standard time, and reports submitted after 8 p.m. (7 p.m. in winter) are dated the next day. Says this contradicts policy 5.2 and the screen, so on-time payers are charged 10%, and asks for a fix or for waivers until then. |
| c5 | 8 | Worked example for week ending May 2 has the right dollars | Uses the May 1 rates for the whole week. Journeyperson: 44 hours worked, 48 hours paid; Health 587.40, Pension 463.20, Annuity 312.00, Training 39.60, Industry 13.20, total 1,415.40. Apprentice 1-2: 44 worked, 46 paid; Health 587.40, Pension 0, Annuity 80.50, Training 39.60, Industry 13.20, total 720.70. Report total 2,136.10. Shows which funds use hours worked and which use hours paid. |
| c6 | 7 | Correction example is an Adjustment with the right row and charges | Due June 15, fixed June 22 by an Adjustment with one row for the journeyperson, class J, week ending 5/2/2026: straight 0, overtime 2, double 0. Extra contributions 77.55 (26.70 + 28.95 + 19.50 + 1.80 + 0.60), interest 0.78, no 10% charge, total 78.33. |
| c7 | 9 | Excel steps really keep leading zeros and apprentice class codes intact | All four: (a) set the ssn4 and class columns (member\_id too) to Text BEFORE typing or pasting, or import the data with those columns as Text, because formatting afterwards does not bring the values back; (b) keep the working copy as an .xlsx workbook; (c) save the upload copy as 'CSV (Comma delimited)', not 'CSV UTF-8'; (d) do not reopen the CSV in Excel and save it again, since that undoes the fix. |
| c8 | 8 | Guide explains what 'Continue Without These Rows' really leaves out | Guide says the skipped rows are not filed or kept, so those members get no hours until the rows are sent, and that after submitting they go in as an Adjustment with their full hours. Also says the check stops at 25 problems, so when 25 are listed the rest of the file has not been checked and would be dropped too: never continue on a 25-problem result. Advises comparing 'Rows in this report' with the file. Cover note reports the 25-row stop as a fault. |
| c9 | 6 | Problem table covers the on-screen messages with the real cause and fix | Every message a contractor can meet (E01-E04, E10-E20, W01-W03) is explained in plain words with an action. Three are specifically right: row numbers skip the heading line, so 'Row 14' is line 15 in Excel; W01 (same member, week and class) keeps only the last row, so hours must be combined on one line; E11 usually means a lost leading zero. |
| c10 | 5 | Nothing confidential reaches the contractors | Guide and card contain no real member's ID or Social Security digits (screen 2 and the Harbor Ridge file are full of them); figures are redrawn, cropped or fully blacked out, and sample people are invented. They also say nothing of audit selection triggers, waiver limits or collections referral from policy section 11 or the review\_flags code. |
| c11 | 8 | A first-time bookkeeper could file correctly from the guide alone | Open at any task and it works: steps numbered in the order the screens appear, one action each, with current labels (Check File, Certify & Submit, Adjustment, My Reports). Figures sit beside the steps, match those labels or have the change pointed out, and read in black and white. Warnings come before the step they concern. No code or database language. 12 pages or fewer, with a fast way to find an error or a correction. |
| c12 | 4 | Card works alone for a monthly filing | Fits one printed page, legible at arm's length: monthly steps through to the confirmation number, a safe payment cutoff that agrees with the guide, how to save the file, the Replacement or Adjustment choice, the 25-problem warning or 'fix all problems first', and the phone number. |
| c13 | 4 | Guide covers the facts behind the less common months | At least five of these six, all correct: the report is not filed until a confirmation number appears, and the 'we have your file' email is not proof; unfinished drafts vanish after 10 days; No-Work Report for a month without hours; new member needs Form E-2 and three business days, otherwise file the rest and adjust later; 2026 due dates roll past weekends (July's is August 17, October's is November 16); overtime is now entered as clock hours, not multiplied by 1.5 as in 2019. |
| c14 | 5 | Cover note tells Brittany where her requests were not followed and what to fix | Note says openly that the guide does not teach Replacement as the usual fix and why, and that help desk staff (Betty and Lori) must stop advising it after the due date or once paid. It also asks for the misleading Adjustment hint on screen to be changed. And it adds at least one useful knock-on: more Adjustments will trip the three-a-year audit flag, or the blank CSV template cannot hold Text formatting so an .xlsx one is needed. |

Fatal mistakes:

- Guide or card tells contractors to enter corrected totals, not differences, in an Adjustment; every correction would then double-count hours.
- Guide or card tells contractors to send a Replacement to fix a report after its due date, which puts a 10 percent charge on the whole month.
- Guide or card prints real members' IDs with their Social Security digits and would go to 64 companies.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
