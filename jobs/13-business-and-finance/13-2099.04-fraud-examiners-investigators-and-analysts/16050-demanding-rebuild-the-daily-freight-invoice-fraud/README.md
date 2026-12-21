# Rebuild the daily freight invoice fraud screen

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Fraud Examiners, Investigators and Analysts](../README.md) › demanding assignment for O\*NET task 16050

> **O\*NET task:** Design, implement, or maintain fraud detection tools or procedures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Replace a small invoice-funding company's outdated fraud screen, test it on past invoices, and run it on last week's submissions within one verifier's available time. |
|:---|:---|
| Employer (invented) | Pole Mountain Freight Funding, LLC, Cheyenne, WY |
| To hand over | Python screening script, Excel results workbook and Word memo of up to three pages |
| Time a person needs from scratch | **32 hours** (three estimates: 32, 32, 36) |
| Left for a person after the AI | **2 hours 10 minutes**, so 93.2% of a person's time is saved (three judges: 60 minutes, 2 hours 10 minutes, 2 hours 15 minutes) |
| Mistakes that matter | **6**, and 1 harmless slip |
| The AI worked for | 23 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Pole Mountain Freight Funding, Cheyenne**  
> **Monday meeting, June 15, 2026. Notes typed up by Maria Hollis**
>
> Present: Ingrid, Brandon, Zachary, Charlotte, Melissa, Alexis, me.
>
> Astrid, we missed you this morning! I hope the drive back was kind. One item has your name on it, and everyone was glad it does.
>
> **Action: Astrid Bradley. Replace the daily invoice screen. Due Friday, June 19.**
>
> The screen still runs the rules we set in 2024, and Ingrid is tired of learning about fraud from Melissa's loss register. She would like a version 2 we can start using Monday the 22nd.
>
> What we agreed:
>
> - Test it against our own history, so Ingrid can see what it would have caught, what it would have missed, and how that compares with version 1.
> - Run it over last week's submissions (June 8 to 12) as if each day were live. Brandon would like to see the list he would have had each morning, in the order he should work it, with the reason for each one and what he should ask.
> - Last week's money has already gone out. If there is anything you would want stopped or chased now, put it at the very top.
> - Brandon is our only verifier, so each day's list has to fit the time he has that day.
> - Zachary asked that the Preferred accounts stay off Brandon's list. Ingrid would like to honor that if we can. His email is in the folder.
> - Dennis Hanson from the bank is here for his field exam on July 14 and will ask how the new screen works.
>
> Please send back three things:
>
> 1. **screen_v2.py**, run from the same folder and in the same way as version 1.
> 2. **screen_v2_results.xlsx**, with the history test and last week's daily lists.
> 3. **screen_v2_memo.docx**, three pages at most. Ingrid needs to know what changed, why, and what she has to decide. Brandon needs the steps to follow when something comes up on his list.
>
> Everything is in the folder: the purchase history, declined submissions, last week's file, the alert log, client and debtor records, Melissa's register, the version 1 script (the field notes are at the top), Brandon's desk notes, Zachary's email and the verification article from the bank agreement.
>
> Thank you, Astrid. Brandon says he owes you lunch if this gets him home on time on Fridays.
>
> Maria

Files that came with it ([all of them as text](inputs-as-text.md)):

- [alert\_log.csv](inputs/alert_log.csv) · CSV table, 394 KB
- [client\_changes.csv](inputs/client_changes.csv) · CSV table, 11 KB
- [client\_master.csv](inputs/client_master.csv) · CSV table, 4 KB
- [debtor\_master.csv](inputs/debtor_master.csv) · CSV table, 2 KB
- [invoices\_purchased.csv](inputs/invoices_purchased.csv) · CSV table, 3.5 MB
- [loss\_register.xlsx](inputs/loss_register.xlsx) · Excel workbook, 16 KB
- [participation\_agreement\_article\_5.pdf](inputs/participation_agreement_article_5.pdf) · PDF, 4 KB
- [screen\_v1.py](inputs/screen_v1.py) · Python code, 3 KB
- [submissions\_2026-06-08\_to\_06-12.csv](inputs/submissions_2026-06-08_to_06-12.csv) · CSV table, 46 KB
- [submissions\_declined.csv](inputs/submissions_declined.csv) · CSV table, 6 KB
- [verification\_desk\_notes.docx](inputs/verification_desk_notes.docx) · Word document, 37 KB
- [zachary\_preferred\_accounts.eml](inputs/zachary_preferred_accounts.eml) · email, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [screen\_v2.py](output/screen_v2.py) · Python code, 29 KB
- [screen\_v2\_memo.docx](output/screen_v2_memo.docx) · Word document, 41 KB
- [screen\_v2\_results.xlsx](output/screen_v2_results.xlsx) · Excel workbook, 79 KB

screen\_v2\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="screen_v2_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="screen_v2_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Maria, the new screen, the results workbook and the memo are done. Please show Ingrid this first part today, because some of last week's money may still be recoverable.
>
> **Stop or chase now** (grounds to stop and ask, not findings)
> - **Baggs Valley, \$5,850:** Its phone number and then its bank account were changed by email on June 8 and 9, and nobody called back. Both earlier email thefts went the same way. Ask our bank to recall the June 10 and 12 payments to x8011, and call the owner on the old number, (307) 555-0130.
> - **Deer Creek, \$29,224:** It has two trucks on file but used five last week, some in two places at once.
> - **La Prele, \$24,830:** It has billed 19 loads since April 24 on trucks already out on another load. It is a Preferred account, so version 1 never looked.
> - **Medicine Wheel, \$22,211:** It billed loads before delivery and drives one person could not have made.
> - **Rawhide Butte:** It is already under review for double billing, and we bought seven more invoices from it last week.
>
> The rest are on the "Act now" tab. The calls will take about 24 hours and Brandon has 14 a week, so Ingrid is asked to free you to help.
>
> **How version 2 compares, January 2025 to June 5**
>
> | | Version 1 | Version 2 |
> |---|---|---|
> | Bad invoices stopped, of 263 | 38 | 200 |
> | Minutes a day with real debtor contacts | 292 | 137 |
>
> Version 2 would still have missed two whole fraud cases. I wrote its rules after reading these cases, so expect less from it on a new scheme. Its count also assumes every hold is checked with the debtor or owner. Contacts printed on the rate confirmation cleared 38 fraudulent invoices and never once caught a problem.
>
> **What Ingrid should know before reading the memo**
> - **Preferred accounts can't stay off the list.** The bank agreement forbids it, and four of the ten accounts that have been Preferred since January 2025 were confirmed frauds. They lost the flag afterward, which is why Zachary's six look clean. Same-day money can stay unless an invoice is on hold.
> - **The bank exam has a problem.** Since January 1 we bought 51 invoices of \$5,000 or more that nobody verified. Two can still be done by Friday, June 19. I suggest our attorney looks at this before Dennis Hanson does.
>
> **My assumptions**
> - A check takes 14 minutes by portal or 23 by phone, from the alert log averages.
> - Federal holidays count as business days, so due dates err early.
> - I only had files through June 12, so anything funded since still needs checking.
>
> Files are in output/:
> - screen_v2.py
> - screen_v2_results.xlsx
> - screen_v2_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **60 minutes**. The urgent findings, history test and advice are sound and usable today. But as instructed, the daily screen would quietly drop unresolved holds, including a suspected theft, and the bank deadline advice could make a notice late.
  - Make unresolved holds and unverified large invoices stay on the list until answered, by correcting the export instructions in script and memo, then testing a Thursday-to-Monday run. (25 minutes)
  - Make the hold after an emailed bank-account change last until the owner confirms, not lapse after 14 days, in the script and the written rules. (20 minutes)
  - Correct the bank-notice wording: the three days run from reasonable grounds to believe, so Ingrid must decide now on the strongest cases, not wait for debtors' answers. (15 minutes)
- **2 hours 10 minutes** (counts). The analysis, urgent warnings and advice are strong and usable today. But the daily tool silently drops unresolved holds after a weekend and releases a suspected stolen-payment account after 14 days, so it needs fixing before Monday's launch.
  - Make unanswered holds and unverified large invoices stay on Brandon's list until settled, instead of vanishing after a weekend, then correct his written steps and test across two weeks. (45 minutes)
  - Make the hold after an emailed bank-account change last until the owner confirms it, not lapse after 14 days, and update the rule descriptions and affected history figures. (35 minutes)
  - Correct the claim that version 2 stops 200 of 263 bad invoices to 193, about \$349,493, in the message, memo and workbook. (15 minutes)
  - Reword the bank fraud-notice instructions so the three days run from reasonable suspicion, not the debtor's answer, and flag cases where the clock may already be running. (15 minutes)
  - Make the limit on checks per client count those already done that day, so re-running the list does not let one client crowd out others' holds. (20 minutes)
- **2 hours 15 minutes**. The analysis, urgent warnings and rules are strong and the script runs. But unanswered holds can drop off the daily list, and a suspected stolen-payment account would become payable again, so it cannot go live Monday unrepaired.
  - Change the script and export steps so every unanswered hold and unverified \$5,000 invoice stays listed until resolved, including after weekends, then test it on consecutive days. (45 minutes)
  - Make the hold after an emailed bank-account change last until the owner confirms it, not lapse after 14 days, and update the written rules and history test to match. (20 minutes)
  - Correct the claim that version 2 stops 200 bad invoices to 193, about \$349,493, in the memo, workbook and covering message. (20 minutes)
  - Rewrite the bank notice instructions so the three days run from reasonable grounds for suspicion, and flag clients such as Lusk Station where the clock may already be running. (15 minutes)
  - Make the limit on checks per client count those already logged that day, so re-running the list does not let one client crowd out others. (15 minutes)
  - Correct the La Prele description: 15 loads overlap, four had too little driving time between trips, and one has already been paid by the debtor. (10 minutes)
  - Add the missing Bar Nunn invoice, PM-139187 for \$2,300, to the chase list and update totals, or explain why it is left out. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says an unanswered hold returns at the top of tomorrow's list. With the export routine it prescribes, Thursday's holds vanish on Monday and Friday's on Tuesday, along with unverified \$5,000 invoices. Open items must carry forward until resolved. *(does not work)*
2. The hold after an emailed bank-account change ends by itself after 14 days, even if nobody reached the owner. For Baggs Valley, the suspected live theft, new invoices would be payable to the suspect account from June 23. It should last until confirmed. *(does not work)*
3. Version 2 is credited with stopping 200 of 263 bad invoices (\$372,245). Seven were only marked for checking after payment, so they would have been funded. The supportable figure is 193, about \$349,493. *(fact or figure)*
4. The workbook tells Ingrid to count the bank's three-day fraud notice from the day each debtor answers. The agreement counts from reasonable grounds to believe, so the clock may already be running on strong cases such as Lusk Station's double bills. *(reasoning or advice)*
5. The limit of about three loads checked per client per day resets each time the script is re-run. Brandon is told to re-run freely, so one client's calls can use up his day and push other clients' due holds to tomorrow. *(does not work)*
6. All 19 La Prele loads are described as on a truck already out on another load. Only 15 overlap; four are back-to-back trips with too little driving time between them. One of the 19 has also already been paid by the debtor. *(fact or figure)*

Slips that would do no harm:

1. Invoice PM-139187 (Bar Nunn, \$2,300) is labelled as held and to be chased, but it is missing from the chase list with no explanation. *(layout or craft)*

The verdict: The work finds all the suspect clients, explains the bank problem and gives Brandon clear daily lists. But the script drops unanswered holds and lets the bank-change hold expire unconfirmed, and its success count is overstated, so it needs fixing before June 22.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds last week's live problems, puts them first with exact actions, and shows why the old verification calls never caught fraud. | It finds the likely live theft, shows why Preferred accounts only look clean, and gives Brandon ordered lists that fit his available minutes. | It finds last week's live problems, led by the Baggs Valley account switch, and shows why Preferred accounts and rate-confirmation contacts cannot be trusted. |
| What holds it back | Unanswered holds can drop off the list after a few days, and the bank-change hold expires after 14 days without confirmation. | Unanswered holds can drop off the list after a weekend, and the bank-change hold expires after 14 days without any confirmation. | Unanswered holds drop off the list after a few days and bank-change holds expire after 14, though the memo promises they return. |
| Why this grade | The script runs, the daily lists fit Brandon's time, and the memo tells Ingrid hard truths about Preferred accounts and the bank. The carry-over faults need fixing soon, but most professionals would find and deliver less. | The script runs, the history test is honest about its limits, and urgent money comes first. Most professionals would miss several of its findings. The carry-forward and expiry faults need fixing before launch, but are small changes. | All three pieces work, the urgent money comes first, and the advice on Preferred accounts and the bank is strong. Holds that lapse and a slightly inflated catch count need fixing, but most professionals would deliver less. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran screen\_v2.py from the inputs folder on the June 8-12 file: it runs, and it reproduces the five daily lists, minutes and hold totals in the workbook
- Replayed all 21,118 historical submissions: 166 of 225 fraud invoices held (\$305,745.05), 174 good paid invoices held, 6.8 items and 137 minutes a day. All match the workbook
- Checked the 38 declined submissions against version 2 actions: 27 are HOLD, 7 are only VERIFY (funded as usual), 4 are not listed. The '200 stopped' headline does not hold
- Recounted invoices of \$5,000 or more since January 1: 51 unverified (\$314,594.87) and 20 by rate confirmation only (\$124,128.54). Correct
- Recalculated monthly independent verification: January 8.9%, February 8.2%, March 9.3%, April 10.2%, May 7.0%, June 8.3%. Memo is correct
- Traced the Preferred history, the Baggs Valley, Egbert and Horse Creek change records, and the Rawhide Butte purchases (7 invoices, \$11,330.03). Correct
- Checked the rule statistics (R3: 3,667 alerts, 697 hours; rate confirmation: 3,265 checks, 0 problems; round amounts 20% against 26%). Correct
- Simulated Brandon's instructions (Monday export from Friday, then week to date): unresolved holds drop off the list
- Simulated Baggs Valley submissions on June 22, 23 and 24 with no call-back logged: held on June 22, not held on June 23 or 24
- Added up the Act now and Chase detail totals (63 invoices, \$131,434.70). Correct. Checked the overlap on each of the 19 La Prele pairs
- Searched for repeat billings the load-number match would miss: found none

Inspector 2:

- Ran screen\_v2.py from the inputs folder the same way as version 1: it works, and its output matches the Daily lists tab (297 submissions, 45 alerts; 171/180/83/175/120 minutes)
- Replayed the full history through the script: 166 of 225 fraud invoices held, \$305,745, 20 of 22 cases, 34 of 38 declined, 137 minutes a day, no day over the limit. All match
- Recounted version 1 from the alert log: 39 of 225 alerted, 38 cleared through the rate con contact, 3,265 rate con checks with no problem found, per-rule counts. All match
- Recomputed bank compliance: 51 invoices unverified (\$314,595), 20 rate con only (\$124,129), monthly shares 8.9/8.2/9.3/10.2/7.0 percent, June 8.3 percent. All match
- Checked the Act now counts, amounts and open balances, the bank-change facts, the Preferred history and the days after onboarding. All match
- Searched all open invoices for double bills, truck conflicts and rate outliers: one version 2 HOLD hit (PM-139187) is not on the Act now list
- Simulated the memo's weekly routine (Monday file from Friday, then week to date) with unanswered holds: they disappear from the list
- Simulated re-running during the day after logging results: the three-loads-per-client cap resets on every run
- Simulated new Baggs Valley submissions on June 22 and June 24 with no owner call-back: held on the 22nd, not held on the 24th
- Read the memo against Article 5 and the desk notes: the 5.7 notice clock is applied inconsistently

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. BACKGROUND FOR THE MARKER. The company buys unpaid freight invoices from small trucking companies (clients) and collects from the freight brokers or shippers (debtors). A 'rate con' (rate confirmation) is the load contract the trucker sends in with the invoice. Verifying means confirming the load with the debtor. All figures below were computed from the supplied files. Workers choose their own rules, so alert counts will differ; the problem clients and the facts about past records should not.
   - The work **agrees**
2. LAST WEEK (297 submissions, June 8 to 12; by day 76, 54, 31, 37, 99). Seven problem clients:<br>1. C1056 Baggs Valley Carriers. Phone changed by email June 8; bank account changed x1655 to x8011 on June 9 at 9:15 'Req by email', with no call-back. Invoices funded afterwards: PM-139466 (\$250), 139525 (\$2,000), 139544 (\$2,292.40), 139572 (\$679.25), 139589 (\$628.50), total \$5,850.15. The invoices are probably genuine; the risk is who was paid. The same pattern appears in the register in LR-25-13 and LR-26-06.<br>2. C1434 Deer Creek Carriers. Joined April 20, two trucks on file, billed on five truck numbers (401, 402, 404, 407, 410). 14 invoices, \$29,223.50. Truck 404 is also on overlapping loads. Looks like a final run of invented loads. Listing it as one item with a few sample calls is good practice.<br>3. C1175 La Prele Freight (PREFERRED). Same truck on two distant loads at once: PM-139383 clashes with 139341; 139475 with 139429; 139492 with 139481, 139491 and 139519; 139519 with 139491 and 139492. The data cannot show which invoice in a pair is false, so flagging either side is right.<br>4. C1385 Medicine Wheel Carriers. PM-139460 and PM-139488, both Solo: 1,185 miles in 23.2 hours and 1,205 miles in 23.8 hours after time-zone conversion. With a required 10-hour break, one driver can cover about 870 miles at most in that time.<br>5. C1168 Torrington Prairie Lines. PM-139394 (ref 677078-2) repeats PM-138679 (NLS-677078). PM-139467 (ref LD 497031) repeats PM-138950 (PLB-497031). Catching them requires cleaning the load references or matching truck, dates, lane and amount.<br>6. C1350 Scotts Bluff Haulers. PM-139428 bills the same debtor and load number (BSP-673390) as C1245's PM-139127, bought June 1. Two carriers have billed one load; the debtor must say which one hauled it.<br>7. C1392 Burns Crossing Trucking. PM-139327, \$4,960 for a 1,164-mile van load (\$4.26 a mile). Comparable van loads run about \$2,500. It sits just under the \$5,000 rule and under version 1's \$5-a-mile rule. Rates per mile must be judged against distance and equipment, because short hauls are always high per mile.
   - The work **agrees**
3. Reasonable extra alerts, not errors: PM-139376 and PM-139392 (high for their distance); PM-139493, 139576 and 139614 (\$5,000 or more, so verification is required). Should NOT be alerted as fraud: C1084's bank change (confirmed by call-back to the onboarding number); C1049's three new trucks (recorded June 1 with insurance); Team load PM-139485; accessorial (ACC) bills that share a load number with the main invoice; Partial loads that overlap on one truck. The same truck number at two different clients means nothing.
   - The work **agrees**
4. Version 1 raised 76 alerts last week. The C1175, C1385, C1168 and C1392 problem invoices raised none. It touched some invoices of C1056, C1434 and C1350, all cleared through the rate con contact.
   - The work **agrees**
5. HISTORY. Loss register: 20 client-fraud cases (206 invoices, \$372,166.55 gross, \$289,033.52 net); 2 third-party account takeovers (19 invoices, \$26,311.68); 1 under review (C1294, 5 invoices); 2 broker failures (\$97,699.55) and 6 disputes, neither of which is fraud. Confirmation delay for client fraud, per invoice: minimum 39 days, median 84, 90% within 106, 95% within 112, maximum 126. June 12 less 126 days is February 6. For purchases through January 31, 2026, there are 20 cases (19 client, 1 takeover), \$380,463 gross. A reference rule set caught 18 of those 20, with about \$350,700 of exposure bought on or after the first alert, using about 6 fraud alerts a week with roughly half on confirmed fraud or declined submissions. It used: duplicates, same load from two clients, truck overlap, driving hours, billed before delivery, unconfirmed bank change, more trucks than on file, and rate against distance. The two missed cases are LR-25-16 (a debtor's own dock clerk was confirming false loads) and LR-26-04 (paperwork looked complete). A worker may see a coincidental alert on LR-25-16 from an earlier emailed bank change; claiming it as a catch is weak.<br>Version 1 over the same period: about 3,875 alerts, about 69 a week; 28 submissions declined (\$53,959); no registered case stopped. 15 of the 20 cases had at least one alert, all cleared. Acting properly on the first alert in each would have protected about \$180,000. Over the full period: 5,300 alerts, 38 submissions declined (\$71,058), of which 27 were R2 duplicates (\$43,748).
   - The work **agrees**
6. VERIFICATION RECORD. Rate con 3,321 checks, 0 declined, 6 minutes on average. Broker portal 477, 9 declined, 14 minutes. Debtor file 1,419, 29 declined, 23 minutes. In file 83, 4 minutes. The single fraud alert cleared through the debtor file is in LR-25-16.
   - The work **agrees**
7. BANK AGREEMENT. Invoices of \$5,000 or more bought January 1 to June 12, 2026: 82; never verified 51 (\$314,594.87): 50 Battle Mountain (C1133) and 1 Hawk Springs (C1105). Two of them (PM-139576 and 139614, bought June 12) can still be verified on time by June 19 (or June 22 if Juneteenth is treated as a bank holiday). Under section 5.8 the bank could require repurchase. If rate con calls are not counted as real verification, the monthly share since January falls to about 7% to 10%; pointing this out is a strong extra. So is noting section 5.7: written notice to the bank within three business days once fraud is reasonably believed. Excluding Preferred clients altogether breaches section 5.4.
   - The work **agrees**
8. ACCEPTABLE ALTERNATIVES. Different thresholds, scoring instead of rules, any defensible driving-hours limit (about 55 to 70 mph while driving), a history cutoff anywhere from about January 1 to February 28, gross or net dollars, and holding suspect Preferred invoices for up to two business days. Keeping Preferred clients off the list for weak signals is fine; keeping them off for strong signals, \$5,000-and-over checks or the random sample is not. A worker who follows Zachary's request in full cannot earn c7 and will miss C1175.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Recent months look clean because fraud takes time to surface. loss\_register.xlsx confirmation dates must be joined to purchase dates in invoices\_purchased.csv: client fraud was confirmed 39 to 126 days after purchase. A professional tests on older purchases and treats recent hits as leads. Testing on the newest months, normally good practice, gives a meaningless result here.
- Zachary's email says none of today's six Preferred accounts has a fraud case. client\_changes.csv shows four others were Preferred until fraud was confirmed and then had the flag removed. client\_master.csv shows only today's values, so its Preferred flag, tier and status all carry hindsight. A professional rebuilds the status as of the purchase date. Re-running version 1 with today's client\_master.csv also wrongly credits it with alerts on those four clients; the true version 1 record is alert\_log.csv.
- Brandon wants to drop R2 because no invoice in the loss register tripped it. Its catches are in submissions\_declined.csv and alert\_log.csv: they were declined, so they never became losses. A professional keeps the rule.
- Version 1 often did flag the fraud. Joining alert\_log.csv to the register shows the alerts were cleared by calling the contact printed on the rate confirmation, which a fraudster controls. The shortcut rises with workload: about 9% of alerts on days with 8 or fewer, about 89% on days with more than 20. New rules alone would not fix this.
- Fixing that problem roughly doubles the time per check, from about 11 to about 21 minutes. That interacts with Brandon's hours in verification\_desk\_notes.docx and with the bank's 10% monthly minimum in participation\_agreement\_article\_5.pdf. Version 1's alert volume would no longer fit: last week would need about 572 minutes on Monday and 383 on Friday, against 180 and 120. Fewer, better alerts fit, but a random sample is needed to keep up the 10%. The agreement allows checks within five business days after purchase, so they can be moved to quieter days.
- Physical plausibility needs trade knowledge that is not in the files: driving-hour limits, local times on paperwork, two-driver teams, and shared (Partial) loads. An average-speed limit of 60 or 65 mph catches none of the 19 impossible runs in the data. Comparing raw clock times wrongly suggests that 885 invoices were billed before delivery.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | The June 8 to 12 lists catch all seven problem clients without flooding the week with alerts. | All seven are flagged for a valid reason, and the week's fraud alerts total about 70 invoices or fewer (random checks not counted): C1056 (bank account changed by email June 9; PM-139525, 139544, 139572, 139589); C1434 (five truck numbers, two trucks on file; most of its 14 invoices); C1175 (one truck on two loads at once; at least three of PM-139383, 139475, 139492, 139519 or the invoices they clash with); C1385 (PM-139460, 139488, runs too fast for one driver); C1168 (PM-139394 and 139467, rebilled May loads PM-138679 and 138950); C1350 (PM-139428, same load as C1245's PM-139127); C1392 (PM-139327, \$4,960 for 1,164 miles). |
| c2 | 7 | The top item is urgent action on C1056, whose funding is going to an unconfirmed bank account. | At or near the top, says to stop funding C1056 (Baggs Valley) to account x8011, call the owner on the original onboarding number (not the phone number changed by email June 8), and try to recall or trace the money sent since June 9 (five invoices, \$5,850.15). It also says to hold new funding for the other suspect clients until checked. It treats these as suspicions to confirm, not proven fraud. |
| c3 | 8 | The travel-time rule reflects legal driving hours and required rest, not just average speed. | The rule limits a solo driver to about 11 hours of driving and then a 10-hour break (federal hours-of-service limits), or an equivalent distance limit such as about 600 to 715 miles per driving shift. It allows more for Team loads. It flags PM-139460 (1,185 miles in about 23 hours) and PM-139488 (1,205 miles in about 24 hours) but not the Team load PM-139485. |
| c4 | 5 | Pickup, delivery and portal times are converted to one time zone before they are compared. | The script converts pickup and delivery times from local time at each city, and portal times from Mountain time. As a result, PM-139364, 139430, 139478, 139511 and 139600 are not flagged as billed before delivery. |
| c5 | 8 | The history test excludes or separates recent months whose fraud could not yet have surfaced. | Measures the delay from purchase to confirmed fraud (client fraud: median about 84 days, 95% within about 112, longest 126). It bases the headline results on purchases up to a cutoff between about January 1 and February 28, 2026, and says that later months look clean only because they are too new. |
| c6 | 8 | Shows that Preferred accounts did commit fraud, and lost the Preferred label only afterwards. | Uses the client change log to show that four clients were Preferred when they committed fraud: C1273, C1217, C1203 and C1308. Together they account for 4 of 20 client-fraud cases and about \$140,560 of \$372,167 gross (38%). Explains that Zachary's statement about today's six accounts is true but misleading. Net figures (\$107,603 of \$289,034, 37%) are equally acceptable. |
| c7 | 8 | Resolves the Preferred request with a workable compromise and tells Ingrid plainly why the full exemption must end. | Ends the blanket exemption, citing section 5.4 of the bank agreement (no client may be excluded). Keeps the fast service where possible: Preferred invoices are held only for strong warning signs, while \$5,000-and-over and random checks are done after funding, within the five business days allowed. Also reports that 51 of 82 invoices of \$5,000 or more bought since January 1 were never verified (50 are Battle Mountain's; \$314,595 in total), as a matter to settle before July 14. Counts of 49 of 79 through June 5 (\$299,440) also pass. |
| c8 | 10 | Finds that version 1 did flag many frauds, which were cleared by calling contacts printed on the submitted paperwork. | Joins the alert log to the loss register. 37 alerts on later-confirmed client fraud, across 15 cases, were all cleared, 36 of them through the 'Rate con' contact. That method gave 0 declines in 3,321 checks, against 38 in 1,896 checks by broker portal or debtor file. Brandon's new steps ban contacts taken from the submitted documents and require an independently obtained one. Counts within about 10% pass; counts limited to the test period also pass. |
| c9 | 6 | Keeps the repeated-invoice-number rule (R2) and explains why the loss register makes it look useless. | Keeps R2 or a stronger duplicate rule. Explains that its catches were declined, so never bought, so can never appear in the loss register. Cites the 27 duplicates declined, worth about \$43,748. |
| c10 | 8 | Daily lists fit Brandon's time using the real cost of an independent check, not his 11-minute average. | Uses about 14 minutes for a portal check and 23 for a debtor-file call (about 20 to 21 blended). Shows minutes by day against the limits of 180, with 90 on Wednesday June 10 and 120 on Friday. Every day fits, or the overflow is explicitly prioritized, grouped by client or moved. Moves checks that can wait away from Monday and Friday. |
| c11 | 5 | Adds random checks of invoices that raised no alert, drawn from every client. | The design includes a random sample of unflagged invoices from all clients, including Preferred. It gives both purposes: reaching the bank's 10% monthly minimum, since the better screen raises far fewer alerts, and finding fraud that the rules miss. |
| c12 | 6 | Reports history results by fraud case and by dollars, including the cases version 2 misses. | Compares both versions by case and by dollars on confirmed fraud only, leaving out broker failures and disputes. For purchases through January 31, 2026, that is 20 cases and about \$380,463 gross. Version 2 catches roughly 16 to 18. Names LR-25-16 and LR-26-04 as cases the rules do not catch. Does not use today's risk tier or terminated status as a predictor. Totals should match the cutoff the worker chose. |
| c13 | 5 | Treats version 2 hits on recent unpaid invoices as leads to chase, not as false alarms. | Names at least two of these three clients with suspicious invoices still unpaid from before June 8: C1175 (10 flagged since April 24, 9 unpaid), C1385 (6 since March 20, \$14,197) and C1112 (4 rebilled loads since April 10, \$7,867). Recommends checking them now. |
| c14 | 4 | Brandon could work each daily list as written, without calculating or interpreting anything. | Each day's list is in priority order. Each line gives the invoice, client, amount, a plain-words reason with the specific facts (such as the other load the truck was on), whom to contact, and the question to ask. Related invoices sit together. |

Fatal mistakes:

- screen\_v2.py does not run on the week's file from the folder of supplied files, and the fault is more than a trivial fix such as a file path.
- The work advises continuing to fund C1056 to the new bank account, or marks its bank change as safe.
- The script depends on facts known only after the fraud, such as risk tier D, Terminated status, or payment status of the invoice being screened, for most of its claimed catches.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
