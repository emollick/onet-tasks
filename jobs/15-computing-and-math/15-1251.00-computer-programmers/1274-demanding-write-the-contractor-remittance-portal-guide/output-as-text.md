# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Cover\_Note.docx

[Open the file](output/Cover_Note.docx) · Word document, 38 KB

**To:** Tariq Chavez and Brittany Burke **Date:** March 27, 2026

**Re:** RemitDesk guide and card for the contractors

The guide (12 pages) and the one-page card are ready for you to read. In three places they differ from what Brittany asked for or from what the screen says. **Please agree on these before anything is printed.**

1.  **The deadline is written as 11:00 a.m., not 4:00.** RemitDesk checks the 4:00 cutoff against a clock set to UTC. Electronic payments roll to the next business day from noon our time (11:00 a.m. in winter). That’s what happened on tickets HD-0417, 0434 and 0454. A report sent at 7:40 p.m. got the next day’s date the same way (HD-0436). April 15 comes before Andre is back, so it will still be happening. The guide gives the 4:00 rule and says why not to count on it. Once the clock is fixed, change pages 1 and 6 and the card.

2.  **After payment or the due date, the fix is an Adjustment, not a Replacement.** A Replacement cancels the first report, leaves its payment unapplied and, after the due date, charges the whole month as late. In Brittany’s example, the Adjustment costs **\$78.33**. A Replacement would bill **\$2,457.16**, including \$243.51 in late charges. Tacony and Manayunk were both caught by this after our desk told them to send one (HD-0438 and 0439; HD-0431, 0432 and 0437). The Replacement steps are in the guide, for reports not yet paid and not yet due.

3.  **An Adjustment takes the difference, not the corrected hours.** The screen says “corrected hours,” but the program adds whatever is typed (HD-0441).

**What I need from you before April 1**

- **Brittany: the 11:00 wording, and a plan for April 15.** Payments made from noon to 4:00 that day will need their dates corrected by hand. They’re on time under Policy 5.2, so they shouldn’t use up a waiver. Tacony’s open ticket (HD-0454) is the same problem, and waivers already went to HD-0417 and 0434.

- **Brittany: the audit list.** Three Adjustments in 12 months puts a contractor on it (Policy 11.2). The guide now sends people to Adjustments, including for new hires. Is three still the right number?

- **Brittany: Member IDs.** Form R-1 used Social Security numbers. Nothing in the folder says how the other 60 contractors get their people’s Member IDs. If they don’t have them, send each one a list with the guide.

- **Tariq: is the on-screen text file frozen too?** Two wording changes there would end both contradictions. Adjustment: “Upload only the rows that need correcting, with the difference in hours, such as 2 or -8.” Payment: “On the due date, pay by 11:00 AM Eastern.”

- **Betty and Lori** need to give the same answers as the guide, above all on Replacements and on CSV UTF-8.

- **Harbor Ridge’s February report.** The file they sent has 96 lines, and the site was about to take only 27 (HD-0448). Please check that the one on file has 95 or 96.

**For Andre on April 20**

The UTC clock. Checking stops at 25 problems, and “Continue Without These Rows” then drops every line after that. Two lines for the same person, week and class overwrite instead of adding. CSV UTF-8 files are refused. Adjustments don’t show in My Reports. Credits come off electronic payments but not checks. The guide warns about the first five.

**What I assumed and couldn’t check**

I worked from the source and ran the example through it, but had no live site or copy of Excel. Before printing, have someone follow the Excel steps and put one Adjustment through a test account, to see how Review & Pay shows it. The pictures are redrawn with current button names and made-up people, because the pilot screen grabs show old names and real members’ details. The mailing address for checks comes from the 2019 guide; please confirm it. I left waivers and Policy section 11 out of the guide, since section 11 is for our office only.

## RemitDesk\_Card.docx

[Open the file](output/RemitDesk_Card.docx) · Word document, 39 KB

**remit.pdfloorfunds.org** Stuck? Contributions Desk **(215) 555-0148**, Mon–Fri 8:00–4:30

[TABLE]

[TABLE]

| **If it says**                   | **Do this**                                                       |
|----------------------------------|-------------------------------------------------------------------|
| **SSN last four does not match** | Put back the 0 Excel dropped from the front. Column must be Text. |
| **2-Jan is not a class code**    | Set the column to Text first, then retype 1-2.                    |
| **Column member_id is missing**  | You saved as CSV UTF-8. Save as CSV (Comma delimited).            |
| **Same member, week and class**  | Put the hours on one line. Only the last line counts.             |
| **25 problems found**            | There may be more. **Don’t** click Continue Without These Rows.   |

[TABLE]

## RemitDesk\_User\_Guide.docx

[Open the file](output/RemitDesk_User_Guide.docx) · Word document, 591 KB

**Penn-Delaware Floor Coverers Benefit Funds**

RemitDesk User Guide

How to report your hours and pay your contributions each month

RemitDesk is the website where you report your crew’s hours and pay the benefit contributions on them. It takes the place of Form R-1. The first report due is **March 2026, due Wednesday, April 15, 2026**. The address is **remit.pdfloorfunds.org**.

##### The month in five steps

1.  **Get the hours out of payroll.** Straight time, overtime and double time, for each person, for each week. (page [3](#step-1.-get-the-hours-out-of-payroll))

2.  **Put them in your hours workbook** and save a CSV copy. (page [3](#step-2.-fill-in-the-workbook-and-save-a-csv))

3.  **Upload the copy** and fix anything RemitDesk kicks back. (pages [4](#step-3.-upload-and-check) and [8](#when-it-kicks-something-back))

4.  **Check the total, choose how to pay, and click Certify & Submit.** (page [6](#steps-4-and-5.-pay-submit-get-your-number))

5.  **Write down the confirmation number.** If you don’t have one, you haven’t filed.

[TABLE]

##### Where to find it

| What’s different from Form R-1              | [2](#whats-different-from-form-r-1)               | When it kicks something back          | [8](#when-it-kicks-something-back)          |
|---------------------------------------------|---------------------------------------------------|---------------------------------------|---------------------------------------------|
| Before your first report                    | [2](#before-your-first-report)                    | Fixing a report you already submitted | [9](#fixing-a-report-you-already-submitted) |
| Step 1. Get the hours out of payroll        | [3](#step-1.-get-the-hours-out-of-payroll)        | A worked example, start to finish     | [10](#a-worked-example-start-to-finish)     |
| Step 2. Fill in the workbook and save a CSV | [3](#step-2.-fill-in-the-workbook-and-save-a-csv) | No hours, new hires, older months     | [11](#no-hours-new-hires-older-months)      |
| Step 3. Upload and check                    | [4](#step-3.-upload-and-check)                    | Dates, class codes and rates          | [12](#dates-class-codes-and-rates)          |
| Steps 4 and 5. Pay, submit, get your number | [6](#steps-4-and-5.-pay-submit-get-your-number)   |                                       |                                             |

**Stuck? Contributions Desk:** (215) 555-0148, contributions@pdfloorfunds.org, Monday to Friday, 8:00 to 4:30.

#### What’s different from Form R-1

|                  | **Form R-1**                   | **RemitDesk**                                              |
|------------------|--------------------------------|------------------------------------------------------------|
| **Due**          | The 20th, or the Friday before | The 15th, or the next business day                         |
| **Lines**        | One per person for the month   | One per person **for each week**                           |
| **Overtime**     | You multiplied by 1.5          | Clock hours; RemitDesk multiplies                          |
| **Part hours**   | Tenths                         | Quarters: .25, .5, .75                                     |
| **Who it is**    | Full Social Security number    | Member ID and last four of the SSN                         |
| **Class**        | JRN, FOR, APP1 to APP4         | J, F, 1-1 to 4-2 (page [12](#dates-class-codes-and-rates)) |
| **Checks**       | Postmark counted               | The day it **reaches our office** counts                   |
| **Late charges** | 5%, plus ½% a month            | 10%, plus 1% for each 30 days or part of 30 days           |
| **Mistakes**     | Send a whole corrected form    | Usually an Adjustment: only the difference                 |
| **Overpaid**     | You deducted it next time      | We hold a credit; don’t deduct it yourself                 |
| **New rates**    | By the first of the month      | By the Saturday the week ends on                           |

#### Before your first report

You do this part once.

##### Sign in

Open your invitation email and use its link to set a password of at least 12 characters. **The link works for 7 days.** If yours has run out, call us for another. After that, sign in with your 4-digit employer number, your email address and your password. Too many wrong tries locks you out for 30 minutes. Twenty minutes without activity signs you out.

##### Set up electronic payment

To pay online we need your signed Bank Authorization, Form B-3. Call us if you need the form. **Allow five business days**, so for the April 15 due date get it to us by Tuesday, April 7. If your bank account has a debit block or filter, give your bank our ACH company number, **9231047718**, before your first payment, or the bank will bounce it. You can always mail a check instead.

##### Make your hours workbook

Excel likes to “help.” It turns apprentice class 1-2 into January 2 and drops the zero from the front of 0417. Setting up the columns first stops that.

1.  On the **New Report** page, click **Download blank template (.csv)** and open it in Excel.

2.  Select columns A, B and C (member_id, ssn4 and class). On the Home tab, click the box that says **General** and choose **Text**. Do this **before** you type anything in them.

3.  In cell H1, type **name**. This column is just for you. RemitDesk ignores it.

4.  Choose File \> Save As, pick **Excel Workbook (\*.xlsx)**, and call it “RemitDesk hours.” This is the file you keep and work in.

5.  Type in your people. Small green triangles in the corners of cells are fine. If you paste from another file, use **Paste Values** so the columns stay Text.

Missing someone’s Member ID? Call the Contributions Desk. New hire? See page [11](#no-hours-new-hires-older-months).

#### Step 1. Get the hours out of payroll

Run an hours report from payroll by person and **by week**. If you pay every two weeks, you still need each week separately. Include covered work only. For each person and week you want three figures: straight time, overtime and double time.

##### Four rules for the hours

1.  **Hours by the clock.** Enter overtime and double time as the hours worked. Don’t multiply.

2.  **One line per person per week.** If someone worked two jobs in a week, add the hours together. Two lines for the same person, week and class don’t add up: RemitDesk keeps only the last one. Use two lines only if the person worked in two different classes.

3.  **Date every week by its Saturday.** If your payroll week ends on another day, use the first Saturday **on or after** the day it ends. Never use the Saturday before.

4.  **Quarter hours only.** If your time clock uses tenths or minutes, round each figure to the nearest quarter. So 7.6 becomes 7.5, and 8.3 becomes 8.25.

| **Tenths**  | **.1**  | **.2 or .3** | **.4, .5 or .6** | **.7 or .8** | **.9**              |
|-------------|---------|--------------|------------------|--------------|---------------------|
| **Minutes** | 0–7     | 8–22         | 23–37            | 38–52        | 53–59               |
| **Enter**   | **.00** | **.25**      | **.50**          | **.75**      | **next whole hour** |

##### Which weeks go in which month

A week belongs to the month its Saturday falls in, even if some of the days were in the month before.

| **Your payroll week ends** | **Enter** | **Goes on this report** |
|----------------------------|-----------|-------------------------|
| Saturday, March 28         | 3/28/2026 | March                   |
| Sunday, March 29           | 4/4/2026  | **April**               |
| Tuesday, March 31          | 4/4/2026  | **April**               |

For March 2026 the Saturdays are the 7th, 14th, 21st and 28th. The rest of the year is on page [12](#dates-class-codes-and-rates).

#### Step 2. Fill in the workbook and save a CSV

(picture: Excel sheet with column headings in row 1 and four rows of hours. RemitDesk Row 1 is Excel row 2.)

Your hours workbook. RemitDesk doesn’t count the heading line, so **its row number is always one less than Excel’s**.

| **Column**                 | **What goes in it**                                                                                |
|----------------------------|----------------------------------------------------------------------------------------------------|
| **member_id**              | The person’s Member ID. You can leave off zeros at the front.                                      |
| **ssn4**                   | Last four digits of the Social Security number. **All four**, even if the first is 0.              |
| **class**                  | J, F, or the apprentice code, such as 1-2. The list is on page [12](#dates-class-codes-and-rates). |
| **week_ending**            | The Saturday, with a four-digit year: 5/2/2026                                                     |
| **hrs_st, hrs_ot, hrs_dt** | Straight, overtime and double-time hours. 0 or blank for none.                                     |

##### Save the copy you’ll upload

1.  Check that the headings are unchanged and there’s no total line at the bottom. Save your workbook as usual.

2.  Choose File \> Save As. For the type, pick **CSV (Comma delimited) (\*.csv)**. Scroll down to it. Don’t pick “CSV UTF-8,” which comes earlier in the list. (On a Mac, pick “Comma Separated Values (.csv).”)

3.  If Excel warns that some features will be lost, go ahead. That’s normal.

4.  Close the file. If Excel asks to save again, say no.

(picture: Save as type list in Excel with CSV (Comma delimited) marked as the right choice and CSV UTF-8 marked as wrong.)

[TABLE]

**Next month:** save last month’s workbook under a new name, change the dates and hours, and check whether any apprentice has moved up a class.

#### Step 3. Upload and check

(picture: New Report page with numbered callouts on Work month, Report type, Choose File and Check File.)

The New Report page. The grey wording beside Adjustment is misleading; see page [9](#sending-an-adjustment).

1.  Click **New Report** and pick the **work month**: the month the hours were worked, not the month you’re in.

2.  Leave the report type on **Original**.

3.  Click **Choose File** and pick your CSV.

4.  Click **Check File**. This only checks it. Nothing has been filed yet.

(picture: Check Results page with nine problems, one warning, and the buttons Upload a Corrected File and Continue Without These Rows.)

The Check Results page for a file that has problems.

1.  **Problems** must be fixed. Look each one up on page [8](#when-it-kicks-something-back). If you see “No problems found,” you’re in good shape.

2.  **Warnings** won’t stop you, but read them. “Same member, week and class” means hours are being dropped.

3.  **Upload a Corrected File** is the button you want. Fix your workbook, save a new CSV, and upload that.

4.  **Continue Without These Rows** leaves those people’s hours off your report. Hours you leave off can cost someone their health coverage. Stay away from this button, **above all if the screen says 25 problems**. RemitDesk stops reading at 25, so every line after that is left out too.

With no problems, click **Continue**.

#### Steps 4 and 5. Pay, submit, get your number

(picture: Review and Pay page for May 2026 showing two rows, contributions by fund, amount due \$2,136.10, payment choices, certification box and Certify & Submit button.)

The Review & Pay page. The numbers are from the worked example on page [10](#a-worked-example-start-to-finish).

1.  **Rows in this report** should match the number of lines in your workbook, not counting headings. If it’s lower, stop. Hours are missing.

2.  **Amount due** is what you pay. If it’s a few cents off your own figure, go with the screen. RemitDesk rounds each fund on each line.

3.  Choose **Pay electronically** or **Mail a check**. Electronic payment is always for the full amount due.

4.  Tick the box that says the report is true and complete.

5.  Click **Certify & Submit**. Write down the **confirmation number** and click **Print Receipt**. Keep it with your payroll records. You need to hold those for six years.

[TABLE]

##### If you mail a check

A check counts on the day it **reaches our office**. The postmark doesn’t matter, so allow time for the mail. Submit the report first, then write the confirmation number on the check. Make it out to Penn-Delaware Floor Coverers Benefit Funds and send it to 4120 Rhawn Street, Suite 210, Philadelphia, PA 19136.

##### If you’re late

A month is late if **either** the report **or** the payment comes in after the due date. The charge is 10% of the contributions, plus 1% interest for each 30 days or part of 30 days. On a \$2,000 report, one day late costs \$220.

##### Did it go through? Look at My Reports

(picture: My Reports page listing reports with status Checked, Submitted and Replaced, confirmation numbers, and Open and Pay Now links.)

| **Status**    | **What it means**                                                                                          |
|---------------|------------------------------------------------------------------------------------------------------------|
| **Checked**   | **Not filed.** You uploaded a file and stopped. Click **Open** and finish. It’s cleared out after 10 days. |
| **Submitted** | Filed. It has a confirmation number. If **Pay Now** shows next to it, it still needs to be paid.           |
| **Replaced**  | An earlier report that a Replacement took the place of.                                                    |

The email that says “we have your file” comes when the file is **checked**. It doesn’t mean you’ve filed. The one to wait for says **“report submitted”** and has a confirmation number in it.

#### When it kicks something back

**Add 1 to the row number to find the line in Excel.** If RemitDesk says Row 14, look at row 15. Fix your workbook, save a new CSV (page [4](#save-the-copy-youll-upload)), and upload it.

It may take more than one round. RemitDesk shows one problem per line and no more than 25 at a time, so fixing the first batch can bring up others.

[TABLE]

#### Fixing a report you already submitted

Fix mistakes as soon as you find them. Which way depends on where you are:

| **Where you are**                                                                           | **What to send**                                                                |
|---------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------|
| You haven’t clicked Certify & Submit                                                        | The corrected file, as **Original**. It takes the place of the one you checked. |
| You submitted, but you **haven’t paid** or mailed a check, **and** it’s before the due date | A **Replacement**: the whole report again, corrected.                           |
| You’ve **paid**, or the **due date has passed**                                             | An **Adjustment**: only the lines that are wrong, and only the difference.      |

If you’re not sure, send an Adjustment.

##### Sending an Adjustment

1.  Save your workbook under a new name, such as “May adjustment.” Keep the headings. Delete every line that was right.

2.  On the lines that are left, change the hours to **the difference**. Put 0 for hours that don’t change. Keep the same week and class as on the report. Put all the month’s fixes in this one file if you can.

3.  Save a CSV. Click **New Report**, pick the same work month, choose **Adjustment**, and upload it.

4.  Go through Check Results and Review & Pay as usual. Pay, tick the box, and click **Certify & Submit**.

5.  **Print the receipt.** An Adjustment doesn’t get its own line in My Reports, so the receipt and the email are your record of it.

| **On the report**       | **Should be**    | **Type on the Adjustment**                               |
|-------------------------|------------------|----------------------------------------------------------|
| 4 overtime              | 6 overtime       | **2** in hrs_ot                                          |
| 40 straight             | 32 straight      | **-8** in hrs_st                                         |
| Person or week left off | 40 straight      | **40** in hrs_st                                         |
| 40 straight as J        | 40 straight as F | Two lines: **-40** with class J, and **40** with class F |

[TABLE]

**What it costs.** Nothing extra if it’s in and paid by the due date. After that, you pay 1% interest on the **added** amount for each 30 days or part of 30 days. If you send it more than 30 days after the due date, you also pay 10% of the added amount. If you paid too much, the difference becomes a credit toward your next payment. Don’t subtract it yourself.

##### Sending a Replacement

Only when you **haven’t paid and it’s before the due date**.

1.  Correct the wrong lines in your workbook and keep **all the others**. Anything you leave out is gone from the report.

2.  Save a CSV. Click **New Report**, pick the same work month, choose **Replacement**, and upload it.

3.  Go through Check Results and Review & Pay. Click **Certify & Submit**. You’ll get a new confirmation number, and the first report will say Replaced.

4.  **Submit and pay by the due date.** The new report carries the day you sent it, not the day you sent the first one.

[TABLE]

#### A worked example, start to finish

Sample Flooring is made up. It has two people and one week to report for May: the week ending **Saturday, May 2, 2026**. That Saturday is in May, so the whole week goes on the May report at the rates that start May 1, even though most of the days were in April.

##### The report

| **member_id** | **ssn4** | **class** | **week_ending** | **hrs_st** | **hrs_ot** | **hrs_dt** | **name** |
|---------------|----------|-----------|-----------------|------------|------------|------------|----------|
| 900001        | 0417     | J         | 5/2/2026        | 38         | 4          | 2          | Cole     |
| 900002        | 8830     | 1-2       | 5/2/2026        | 40         | 4          | 0          | Reyes    |

Some funds are paid on **hours worked** (the clock). Pension and Annuity are paid on **hours paid**, where overtime counts as 1½ and double time as 2. RemitDesk works this out. Here is how:

- **Cole, journeyperson:** worked 38 + 4 + 2 = **44**. Paid 38 + (4 × 1.5) + (2 × 2) = **48**.

- **Reyes, apprentice 1-2:** worked 40 + 4 = **44**. Paid 40 + (4 × 1.5) = **46**. First-year apprentices have no pension contribution.

| **Fund**             | **Paid on** | **Cole**   |                | **Reyes**  |              | **Both**       |
|----------------------|-------------|------------|----------------|------------|--------------|----------------|
| Health & Welfare     | Worked      | 44 × 13.35 | 587.40         | 44 × 13.35 | 587.40       | 1,174.80       |
| Pension              | Paid        | 48 × 9.65  | 463.20         | none       | 0.00         | 463.20         |
| Annuity              | Paid        | 48 × 6.50  | 312.00         | 46 × 1.75  | 80.50        | 392.50         |
| Training             | Worked      | 44 × 0.90  | 39.60          | 44 × 0.90  | 39.60        | 79.20          |
| Industry Advancement | Worked      | 44 × 0.30  | 13.20          | 44 × 0.30  | 13.20        | 26.40          |
| **Total**            |             |            | **\$1,415.40** |            | **\$720.70** | **\$2,136.10** |

May is due **Monday, June 15**. Sample Flooring submits and pays \$2,136.10 on the morning of Friday, June 12. The confirmation number is R-2026-05-9999-01.

##### The mistake

On **Monday, June 22**, a week after the due date, the bookkeeper finds that Cole had **6** overtime hours, not 4. The report is paid and the due date has passed, so this takes an Adjustment. The file has one line, with the **2 missing hours**:

| **member_id** | **ssn4** | **class** | **week_ending** | **hrs_st** | **hrs_ot** | **hrs_dt** | **name** |
|---------------|----------|-----------|-----------------|------------|------------|------------|----------|
| 900001        | 0417     | J         | 5/2/2026        | 0          | **2**      | 0          | Cole     |

Two overtime hours are 2 hours worked and 3 hours paid (2 × 1.5):

| **What’s owed**                                    |             | **Amount**  |
|----------------------------------------------------|-------------|-------------|
| Health & Welfare                                   | 2 × 13.35   | 26.70       |
| Pension                                            | 3 × 9.65    | 28.95       |
| Annuity                                            | 3 × 6.50    | 19.50       |
| Training                                           | 2 × 0.90    | 1.80        |
| Industry Advancement                               | 2 × 0.30    | 0.60        |
| **Added contributions**                            |             | **77.55**   |
| Interest: 7 days late counts as one 30-day period  | 1% of 77.55 | 0.78        |
| 10% late charge: none, because it’s within 30 days |             | 0.00        |
| **Total to pay**                                   |             | **\$78.33** |

She uploads the file as an Adjustment for May 2026, pays the \$78.33 the same morning, clicks Certify & Submit, and prints the receipt. The number is R-2026-05-9999-**02**. Cole now shows 38 straight, 6 overtime and 2 double time. May contributions come to \$2,213.65.

| **If she had done this instead**                      | **What would have happened**                                                                                                                                   |
|-------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Typed **6** on the Adjustment, as the screen suggests | Cole would show 10 overtime hours, and the bill would be \$234.98.                                                                                             |
| Sent a **Replacement** with 6 overtime hours          | The screen would ask for **\$2,457.16**: all \$2,213.65 again, plus \$243.51 in late charges. Her first \$2,136.10 would sit on account until she wrote to us. |

#### No hours, new hires, older months

**No hours this month.** You still have to file by the due date. On the New Report page, pick the month, click **No hours this month**, certify, and click **File No-Work Report**. Use it only if **nobody in the company** had covered hours. If one crew was off and another worked, send a regular report.

**New hire without a Member ID.** Send us an Enrollment Card, Form E-2, when the person starts or before. Call us if you need one. We issue the ID within three business days of getting a complete card. **If the report is due first, don’t hold it.** Leave the new person’s lines out, then send an Adjustment with their full hours when the ID comes. Contributions count from the first hour worked, so interest can apply after the due date. The site’s member list updates overnight, so a new ID may not work until the next day.

**Months before March 2026.** If you filed a month on Form R-1 and need to fix it, call us. RemitDesk doesn’t have that report. Form R-1 isn’t accepted by fax, mail or email after March 31, 2026.

#### Dates, class codes and rates

| **Work month** | **Week-ending Saturdays** | **Due**                   | **Last day to adjust without the 10% charge** |
|----------------|---------------------------|---------------------------|-----------------------------------------------|
| March 2026     | 7, 14, 21, 28             | **Wed, April 15**         | May 15                                        |
| April          | 4, 11, 18, 25             | **Fri, May 15**           | June 14                                       |
| May            | 2, 9, 16, 23, 30          | **Mon, June 15**          | July 15                                       |
| June           | 6, 13, 20, 27             | **Wed, July 15**          | August 14                                     |
| July           | 4, 11, 18, 25             | **Mon, August 17**        | September 16                                  |
| August         | 1, 8, 15, 22, 29          | **Tue, September 15**     | October 15                                    |
| September      | 5, 12, 19, 26             | **Thu, October 15**       | November 14                                   |
| October        | 3, 10, 17, 24, 31         | **Mon, November 16**      | December 16                                   |
| November       | 7, 14, 21, 28             | **Tue, December 15**      | January 14, 2027                              |
| December       | 5, 12, 19, 26             | **Fri, January 15, 2027** | February 14, 2027                             |

**Rates per hour.** RemitDesk picks the rate for you. These are here so you can check its math. For **every class**: Health & Welfare 12.85 (then 13.35), Training 0.85 (then 0.90), Industry Advancement 0.30. “Then” means weeks ending May 2, 2026 or later.

[TABLE]
