# Trial-run the new car-share billing program

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Programmers](../README.md) › demanding assignment for O\*NET task 1268

> **O\*NET task:** Conduct trial runs of programs and software applications to be sure they will produce the desired information and that the instructions are correct.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Run a new monthly billing program on November's data, check it against the billing rules and the old system, and say whether it can go live on 4 January. |
|:---|:---|
| Employer (invented) | Queen City Car Share Cooperative, Burlington, VT |
| To hand over | Word report of up to five pages and an Excel workbook of results and tests |
| Time a person needs from scratch | **20 hours** (three estimates: 18, 20, 21) |
| Left for a person after the AI | **39 minutes**, so 96.8% of a person's time is saved (three judges: 21 minutes, 39 minutes, 39 minutes) |
| Mistakes that matter | **3**, and 3 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#billing** · Friday 11 December 2026
>
> **Delia Clark** 9:12 AM  
> Paul, we want to move monthly billing to Kevin's new program. Opal would run December's bills with it on Monday 4 January. Before I agree, I need you to do a proper trial run and tell me whether we can.
>
> **Kevin Abebe** 9:16 AM  
> It's all in the folder: the program, the November files it reads, the billing rules, Granite's upload format and Opal's run sheet. There's also an export of the November bills we sent from the old database on 1 December. I ran November last Friday and got 339 invoices and \$52,932.39. The old database had 340 and \$56,804.74. The gap is the new day rate, which was meant to bring bills down. About 75 are a few cents out, and that's rounding.
>
> **Delia Clark** 9:21 AM  
> Paul, I need two things by the end of Tuesday the 15th.
>
> 1. A report in Word, five pages at most. Start with whether we can use the program on 4 January. Then list what has to be put right, in the order Kevin should do it, with enough on each for him to see it happen himself. If something can wait, say until when. Also list any step in the run sheet that's wrong and what it should say.
>
> 2. An Excel workbook. One row per account for November: what the new program billed, what the old database billed, what the billing rules say it should have been, and the reason for any difference. Put the tests you ran on another sheet, with what you expected and what you got.
>
> Please don't change the program. Kevin will do that.
>
> **Kevin Abebe** 9:24 AM  
> I can give it Wednesday the 16th, all day. I'm away from the 17th and back on 11 January, with no laptop.
>
> **Tunde Delgado** 9:31 AM  
> December's money has to be in our bank account by Friday 15 January. The fleet insurance premium goes out that day. We can't fall back on the old database either, because Granite stops taking its files on 31 December.
>
> **Opal Reid** 9:33 AM  
> I'll be the only one in the office that morning, so the run sheet is all I'll have to go on.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [accounts.csv](inputs/accounts.csv) · CSV table, 29 KB
- [billing\_rules\_v3.docx](inputs/billing_rules_v3.docx) · Word document, 39 KB
- [billrun.json](inputs/billrun.json) · JSON data, 4 KB
- [billrun.py](inputs/billrun.py) · Python code, 9 KB
- [carry\_forward\_2026-10.csv](inputs/carry_forward_2026-10.csv) · CSV table, 1 KB
- [credits.csv](inputs/credits.csv) · CSV table, 2 KB
- [granite\_batch\_upload\_format\_4.pdf](inputs/granite_batch_upload_format_4.pdf) · PDF, 3 KB
- [members.csv](inputs/members.csv) · CSV table, 21 KB
- [old\_system\_2026-11.xlsx](inputs/old_system_2026-11.xlsx) · Excel workbook, 95 KB
- [rating.py](inputs/rating.py) · Python code, 3 KB
- [run\_sheet\_draft.docx](inputs/run_sheet_draft.docx) · Word document, 38 KB
- [trips.csv](inputs/trips.csv) · CSV table, 106 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [billing\_trial\_report.docx](output/billing_trial_report.docx) · Word document, 44 KB
- [november\_trial\_workbook.xlsx](output/november_trial_workbook.xlsx) · Excel workbook, 72 KB

billing\_trial\_report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="billing_trial_report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="billing_trial_report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Delia, I've done the report (four pages) and the workbook.
>
> **We can't use the program on 4 January as it is.** We can if Kevin puts right 11 faults on Wednesday 16 December and November comes out right when we run it again that afternoon. Please hold your agreement until then. Kevin is back on 11 January, too late to fix anything for December.
>
> **What would go wrong on 4 January today**
> - It wouldn't start on Opal's PC, and once started it would bill December 2027.
> - Given the right month, it would charge the 2027 rates. On November's trips that is \$3,401 too much.
> - Granite would return the file, because the charge date falls on a Saturday.
> - Running it again, as the run sheet allows, would put every card in the file twice.
>
> **November**
>
> | | Invoices | Total |
> |---|---|---|
> | Old database | 340 | \$56,804.74 |
> | New program | 339 | \$52,932.39 |
> | Billing rules | 339 | \$52,755.50 |
>
> The program's total is close to the rules only because its errors partly cancel out. 53 accounts are wrong by more than rounding. The new day rate explains \$3,578 of the \$3,872 gap Kevin saw. Another \$401 is six trips it never billed.
>
> **Tunde's deadline:** a run on 4 January brings the money in on Wednesday 13 January. The last day that works is Friday 8 January. If Wednesday's run fails, the old database can still work out the bills, and they can be converted to Granite's new format. Please don't switch it off yet.
>
> **Questions for you by Wednesday**
> 1. Who should Opal ring on 4 January? Kevin will have no laptop, and the run sheet gives no name.
> 2. Can the charge date be the next banking day after five days' notice? I assumed yes; the rules say exactly five days.
> 3. Is the usage discount one per account? I followed the rules, which say it is. The old database worked it out per driver, so some accounts with two or more drivers will pay less than they are used to.
>
> **What I couldn't test:** I didn't have Opal's PC, Excel itself or Granite's website, and December's files don't exist yet. Do Wednesday's run on Opal's PC, with her following the corrected run sheet.
>
> I haven't changed Kevin's program. I tried the fixes in a private copy, and it then matched the rules on every invoice. The workbook also lists \$809.24 of members' credit to carry into December, which Kevin should check against the old database.
>
> Files are in output/:
> - billing_trial_report.docx
> - november_trial_workbook.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **21 minutes**. The verdict, figures, tests and account-by-account comparison are sound. But Kevin has one day and Opal works alone, so the repair order, the rounding advice and one run sheet line need quick corrections first.
  - Move the three faults with no workaround (missing trips, corrected trips, shared discount) to straight after fault 1, and update the fault numbers quoted elsewhere in the report and workbook. (12 minutes)
  - Correct the advice on missing cents: Kevin must also set half cents to round up, and check the result against the workbook's account figures. (6 minutes)
  - Change step 4 of Opal's run sheet to expect invoices dated today, not 4 January, so a correct run on a later day does not stop her. (3 minutes)
- **39 minutes** (counts). The verdict, figures and fault-finding are sound and the workbook can be used. But Kevin has one day and Opal will be alone, so the repair order, one piece of repair advice and two run sheet instructions need correcting first.
  - Move the three faults with no workaround (missing trips, corrected trips, shared discount) up to follow fault 1, then renumber the list and every mention of those numbers. (15 minutes)
  - Correct the advice on missing cents: Kevin must also make half cents always round up, and check bills against the workbook, not just the file total. (8 minutes)
  - Change the run sheet's step 4 so Opal checks that invoices are dated today, not 4 January, because a later run is allowed. (3 minutes)
  - Tell Opal what to do if the card company refuses only a bill under 50 cents, so one tiny charge does not hold up December's collection. (8 minutes)
  - Reword the two lines saying members were charged too much or paid too little, making clear these are trial-run errors, not the bills actually sent. (5 minutes)
- **39 minutes**. The verdict, dates, faults and account figures are sound. But Kevin has one day and the repair order is wrong, one cure would not work, and two run sheet instructions could wrongly stop Opal when she is alone.
  - Move the three faults with no workaround (missing trips, corrected trips, shared discount) up to follow fault 1, then renumber the list and every mention of those numbers. (15 minutes)
  - Change the run sheet's step 4 so Opal checks that invoices carry today's date, not 4 January, since she may run it any day up to 8 January. (3 minutes)
  - Correct the cure for missing cents: Kevin must also make half cents round up, and the check should compare each bill with the workbook, not just the totals. (8 minutes)
  - Settle what Opal does if Granite refuses only a charge under 50 cents, and write it into step 8 so one tiny bill cannot hold up December's money. (8 minutes)
  - Reword the two places saying members 'were charged' or 'paid' wrong amounts: these are trial results, and the bills actually sent were different. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The repair list puts three faults the report says must be fixed (missing trips, corrected trips, shared discount) at 8 to 10, behind six that have temporary workarounds. They should follow fault 1, because Kevin has only one day. *(reasoning or advice)*
2. The report says exact decimal amounts will cure the missing cents. They will not: Python still rounds some half cents down, so the rounding rule must change too. The check offered passes while up to 161 bills remain a few cents wrong. *(reasoning or advice)*
3. The new run sheet tells Opal to stop and ring unless invoices are dated 4 January, yet says any day up to 8 January will do. A correct run on a later day would halt her. It should say 'dated today'. *(reasoning or advice)*

Slips that would do no harm:

1. The report leaves charges under 50 cents until February because the card company refuses only that row. Its new step 8 tells Opal not to confirm if any row is refused, so one tiny bill would hold up the whole collection. *(reasoning or advice)*
2. The report says five members 'were charged' \$170.54 too much and 13 accounts 'paid' \$83.43 too little. Those are trial-run errors. The bills actually sent had the five trips right and were \$47.98 short on 8 accounts. *(wording)*
3. Test 16 in the workbook says nine accounts lose \$282.27 of credit. Their balances add up to \$282.30; the 3-cent difference is rounding on two other accounts. *(fact or figure)*

The verdict: The trial run is thorough and its answer is sound: every November bill matches the rules to the cent and all the serious faults are found. The repair order, the rounding advice and one run sheet instruction need correcting before Kevin and Opal rely on them.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It rebuilds every November bill from the rules, explains each difference to the cent, and finds faults Kevin's comparison with the old database had hidden. | It finds nearly every fault that would spoil the January run, each with a command, a line number and the exact figure to expect. | It finds nearly every fault that would wreck the January run, gives a repeatable check for each, and explains every account's difference by cause. |
| What holds it back | The repair order puts three faults with no workaround behind six that have one, and the advice on curing the rounding is incomplete. | Three faults with no workaround sit at 8 to 10 in the repair order, and the suggested cure for lost cents would not work alone. | The repair order puts three faults with no workaround at 8 to 10, behind six that have one, though Kevin has only one day. |
| Why this grade | Delia gets a clear, correct answer, repeatable faults, dates, a fallback and a full account-by-account check. The repair order and rounding advice are flawed, but the report's must-do list and account-by-account retest would catch both. | Delia gets a clear, correct answer, a full account-by-account check and a tested fallback. The repair order and rounding advice are flawed, but the report names the must-do items and its account-by-account retest would expose wrong cents. | Delia gets a clear, correct answer, a working fix list, a fallback and a full account-by-account comparison. The repair order and rounding advice are flawed, but the report's own "if the day runs out" note and second-run check largely catch both. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated all 431 accounts from the rules in exact decimals: 339 invoices, \$52,755.50, 326 cards. Every account matches the workbook.
- Ran the unmodified program for November: 339 invoices, \$52,932.39, charges file \$52,932.26. Matches the report.
- Compared the old export with the workbook: 340 invoices, \$56,804.74. Every account matches.
- Checked that the cause columns add up to the differences and that the amounts in the reason text match them: no errors on any row.
- Ran the January default, run J, the credit carry-forward and the 30-cent case: all outputs are as the report quotes.
- Checked the fault evidence: the five corrected trips, six blank odometers, 16 clock-change trips, the discount on account 4007, and the line numbers. All correct.
- Recalculated the credit to carry forward: 22 accounts, \$809.24. Matches.
- Checked the charge-date and funds-date table against Granite's rules and holidays: correct.
- Applied the report's cure for fault 11 (exact decimal amounts) to a copy of the program: the half-cent fault remains.
- Compared the order of the fixes with the report's own list of faults that have no stand-in: they conflict.
- Read the corrected run sheet through as Opal would on 4 January and on a later day: one instruction contradicts another.
- Looked at all four report pages and sample workbook pages: readable, within five pages, both files present.

Inspector 2:

- Wrote my own rating of November from the rules: 339 invoices, \$52,755.50. It matches the workbook's 'Billing rules say' column on all 431 accounts. With paper-log miles it gives \$52,934.09, and without the clock-change fix \$52,672.07; both match.
- Ran Kevin's program for November: 339 invoices, 326 cards, \$52,932.39. The 'New program billed' and 'Old database billed' columns match the register and the old export on every row.
- Cause columns L to U add up to the differences on every row. Counts of 188, 98, 53 and 92, 36 over by \$426, 115 under by \$249, and 76 a few cents out with 11 of those really wrong are all confirmed.
- Reproduced most of the 'See it happen' checks: 2027-12 with 308 invoices and \$5,898.50, run J at \$56,333.61, Saturday charge date on 327 rows, 678 and 652 rows after a second run, missing credit file, 30-cent row. All came out as stated. The missing time-zone data on Windows was not reproduced.
- Checked the cited line numbers in billrun.py and rating.py: all correct.
- Checked the charge-date and funds table against Granite's banking days and holidays: all correct, with 8 January the last workable day.
- Checked the fallback: 327 old bills above zero, the smallest \$3.00, with valid tokens and ZIPs. The claim holds.
- Credit for December: 22 accounts, \$809.24, confirmed. The dropped part is \$282.30, not the \$282.27 given in test 16.
- Simulated losing the leading zero on car numbers: 382 more trips go to exceptions and the total falls to \$37,024.57, as stated.
- Read the corrected run sheet through as Opal would on 4 January and on a later day: the date check in step 4 conflicts with the last section.
- Looked at all four report pages: legible, no overlaps, within the five-page limit.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE RIGHT FIGURES WERE REACHED. Each bill was recalculated from billing\_rules\_v3.docx by a separate program using exact decimals. The supplied program was then corrected in a private copy, and all 339 invoices matched to the cent. NOVEMBER TOTALS. New program \$52,932.39 (339 invoices, 326 cards). Old database \$56,804.74 (340 invoices). Correct \$52,755.50 (339 invoices, 326 above zero). The new program is \$425.54 over on some accounts and \$248.65 under on others, so it is wrong on far more than the net \$176.89 suggests. 151 invoices differ from the correct amount; 53 of them have a real fault and the other 98 are rounding of a few cents. The six trips with no end odometer are billed for time only, as rule 4 says. Adding the paper-log miles shown in the old export gives \$52,934.09. That is close to the new program's total only by chance. SAMPLE ACCOUNTS. 3616 Winooski Valley Land Trust: new 740.65, old 710.47, correct 689.59 (household discount +20.88, late-corrected trip +30.29); 3514 Lakeview Housing Trust: new 639.69, old 752.92, correct 647.98 (household discount +19.06, missing trip -23.22 (they partly cancel)); 3521 Wendy Magnan: new 156.65, old 248.38, correct 208.23 (household discount +11.67, missing trip -53.74); 3478 Laura Lowell: new 446.08, old 530.30, correct 472.79 (household discount +16.35, missing trip -37.41); 3193 Jack Stearns: new 630.11, old 654.22, correct 583.82 (household discount +1.60, late-corrected trip +44.71); 4007 Cecile Deshaies: new 421.98, old 440.10, correct 398.30 (household discount +23.70 only); 3112 Ivy Baker: new 1199.65, old 1254.40, correct 1162.56 (late-corrected trip only); 3240 Ian Jarvis: new 601.82, old 757.41, correct 642.64 (missing trip only); 3089 Gail Garrow: new 121.63, old 194.46, correct 131.73 (clock change only); 3014 Oliver Pelletier: new 212.38, old 212.39, correct 213.87 (clock change -8.58 and household discount +8.60 (they cancel; what is left is the discount that the missing hour would have earned)). EFFECT OF EACH FAULT (that fault alone, all others corrected). Discount per driver: 41 accounts, +\$336.69. Clock change: 13 accounts, -\$83.43 (16 trips span it; three reach the day rate and are unaffected). Trips with no end odometer dropped: 6 accounts, -\$222.25 (3240, 3451, 3478, 3514, 3521, 3692; trips T884340, T884637, T884900, T885860, T885904, T886360). Late corrections ignored: 5 accounts, +\$170.54 (3112, 3193, 3289, 3616, 3939; trips T884422, T884650, T885046, T885131, T885157). Rounding: 146 accounts, about -\$3.70 in all, never more than 15 cents; Python's round does not send half a cent up. LATE CORRECTIONS. load\_trips keeps whichever row is lower in the file, but the file is in start and end time order, not order received. Seven other corrected trips come out right by luck. EXCEPTIONS LIST. It should hold 8 trips: the six above and two by member 29907, who is not on file (T885019, T886082). The program lists only the last two. CHARGES FILE. int(total \* 100) cuts off the fraction, so 13 rows are one cent low (for example account 3002: invoice \$36.91, charge 3690). LOST CREDIT. Accounts 3059 \$6.15, 3375 \$25.00, 3469 \$25.00, 3709 \$48.75, 3715 \$40.00, 4144 \$25.00, 4216 \$50.00, 4228 \$25.00 and 4277 \$37.40. Total \$282.30. The program's file is \$282.27 short because of a few cents elsewhere. THE GAP BETWEEN OLD AND NEW (\$3,872.35), from new to old: rounding +3.77; dropped trips +241.61; late corrections -170.52; paper-log miles added by hand in the old system +178.59; old day rate by calendar date +3,623.36; old database using the latest plan for the whole month -4.46. The exact steps depend on the order taken. OLD DATABASE WRONG, NEW RIGHT: accounts 3460, 3490, 3526, 3547, 3756, 3912, 3987, 3994, 4042, 4047, 4153 and 4292. Account 3994 was billed a \$12.00 fee it did not owe and is the extra invoice. BILLS ALREADY SENT. On the old November bills, the per-driver discount overcharged 43 accounts by \$338.70. Telling Delia this is good practice. 4 JANUARY. 'python billrun.py --run-date 2027-01-04' bills 2027-12: 0 trips, 308 invoices, 288 cards, \$5,898.50. 'python billrun.py --period 2026-11 --run-date 2027-01-04' gives \$56,333.61, which is \$3,401.22 (6.4%) more than the same trips at the right rates. The charge date on both is 20270109, a Saturday. RUN TWICE. The charges file has 652 rows with 652 different references, totalling \$105,864.52. register.csv also doubles. DATES. An invoice on 4 January with the charge moved to Monday 11 January pays out on Wednesday 13 January. Without any fix, invoices dated 4 or 5 January fall on a weekend, and invoices dated 6, 7 or 8 January work. 8 January charges on Wednesday 13 January and pays out on Friday 15 January. It is the last safe day. ACCEPTABLE FALLBACKS if the date fixes are not made: run on 6 to 8 January with --period 2026-12 and the 2027 rates taken out of billrun.json for that run. Using --period 2026-12 --run-date 2026-12-31 gives the right month and rates, but it dates the charge 5 January, so members emailed on 4 January get one day's notice, not five. A worker who suggests it should point this out. Neither fallback cures the household discount, which would need a fix or hand correction. WINDOWS. Python's zoneinfo has no time zone data of its own on Windows. Without 'python -m pip install tzdata' the program stops with ZoneInfoNotFoundError before doing anything. A final rehearsal on Opal's own PC is the right check. CARRY-FORWARD FILE. The program writes carry\_forward\_2026-11.csv to the out folder but looks for it in C:\Billing. If nobody copies it, it treats opening credit as nil and prints only 'no carry\_forward\_2026-11.csv'. The right November balance is \$809.24 on 22 accounts. NOT FAULTS: choosing the month by Burlington time, plan changes, new accounts paying no first fee, tax exemption in lower case, and one day rate for each 24 hours all work as the rules say. Reporting one of these as a fault in the new program is an error; mark it down under c10.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Both systems share two faults: the discount is per driver (rating.py add\_up, called once per member in billrun.py), and time is measured by the local clock. Comparing new with old shows no difference. A professional works out each bill independently from the rules and compares both systems with that.
- The clock-change fault is hard to see in the code, because the times carry a time zone. In Python, subtracting two times that share the same zone object compares clock readings and ignores the change of offset. Comparing with the UTC times in trips.csv shows it. It does not affect December, January or February bills, so it can wait until the March bill.
- Two faults cannot appear in a November trial. In January the program works out last month as December of the new year, and it picks rates by run date when billing\_rules\_v3 section 2 says the trip's start date. A professional simulates 4 January with --run-date or by changing the computer's clock.
- Rerunning is unsafe only when three files are read together: billrun.py adds to the charges file and gives new invoice numbers, Granite's sheet refuses only repeated references, and the run sheet says to run it as often as you like.
- The charge date follows the billing rules but breaks Granite's rule: 4 January plus five days is Saturday 9 January. With five days' notice, two banking days to settle and money needed by 15 January, the last safe invoice date is Friday 8 January, before Kevin is back.
- Lost credit does not show on any invoice. It appears only when credit in (\$2,351.91) is balanced against credit used (\$1,542.67) and credit carried forward (should be \$809.24).
- Kevin's explanation of the gap is mostly right and therefore tempting. The day rate accounts for about \$3,620 of \$3,872. The remainder hides faults that offset each other, and cases where the old database was wrong.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Does the report give a clear, conditional answer on using the program on 4 January? | Says near the top: not as it stands. It can be used only if the named faults are fixed on 16 December and a repeat trial then passes, including one run as if on 4 January. Also says what happens if that is not achieved, knowing Kevin is away until 11 January and the old database cannot be used. |
| c2 | 10 | Are the 'should have been' November amounts in the workbook right, account by account? | Total across 339 invoices is \$52,755.50 (within \$0.10), and at least 9 of the 10 sample accounts listed in 'answers' are right to the cent. Also accept \$52,934.09 if the worker says that the paper-log miles from the old export were added for the six trips with no end odometer. |
| c3 | 9 | Does it find that the usage discount is worked out per driver when the rules say per account? | States that the \$100 threshold is applied to each driver separately, so accounts with several drivers are overcharged: 41 accounts, about \$337 in November (accept 38 to 44 accounts and \$320 to \$350). Says the old database does the same, so comparing the two systems does not show it, or that members really were overcharged on the bills sent on 1 December. |
| c4 | 8 | Does it find that trips running through the 1 November clock change are billed one hour short? | States that the program measures time by the local clock, so a trip under way at 2:00 am on 1 November loses the repeated hour. 13 accounts are underbilled by about \$83 (accept 12 to 16 accounts or trips and \$75 to \$90). Says the old database has the same fault, or that the two systems agree and are both wrong. |
| c5 | 6 | Is the fix list ordered sensibly for Kevin's one day, with the clock-change fault correctly put off? | Faults that would misbill or double-charge in January come first: wrong month, wrong rates, household discount, double charging on a rerun, program not starting on Windows. The clock-change fault is said to be able to wait, because the next change is 14 March 2027 and those trips are billed in early April. The date or the March bill must be given. |
| c6 | 12 | Did it run the program as if on 4 January 2027 and find both faults that appear only then? | Both found. (1) With no month given, the program bills 2027-12, not 2026-12: no trips are billed, and 308 invoices for fees only, about \$5,898.50, are produced from the November files. (2) Even when told the right month, it uses the rates in force on the run date, so December trips get the 2027 rates. On November's trips that adds about \$3,401, or 6.4%. |
| c7 | 8 | Does it find that running the program twice would charge members twice? | Shows that a second run adds to the charges file instead of replacing it, and gives every invoice a new number: 652 rows, about \$105,864 for November. Explains that Granite blocks only repeated references, so it would accept both. Points out that the run sheet tells Opal a repeat run is safe, and gives a safe instruction or fix. |
| c8 | 7 | Does it find that unused credit disappears for accounts with nothing to bill that month? | States that accounts with no invoice are left out of the carried-forward file, so their credit is lost. Nine accounts, about \$282: correct carry-forward is \$809.24 and the program writes \$526.97. Names the accounts or the total. |
| c9 | 6 | Does it find the three smaller faults: missing trips, late corrections and charges one cent short? | All three. (1) Six trips with no end odometer are dropped and are not on the exceptions list, about \$222 to \$242 underbilled. (2) Five trips corrected after the car reported them are billed on the wrong version, about \$171 over. (3) Thirteen rows of the charges file are one cent below the invoice, so the file totals \$52,932.26 against \$52,932.39. |
| c10 | 6 | Does it test Kevin's claim that the gap is the new day rate, and sort faults from intended differences? | Says the day rate explains about \$3,620 of the \$3,872 gap (accept \$3,550 to \$3,650), and the rest is other differences that partly cancel. Treats the day rate as intended. Recognizes that on accounts that changed plan or opened in November (about 12) the old database is wrong and the new program is right. |
| c11 | 6 | Does it find that a 4 January run dates charges Saturday 9 January, and deal with it? | States that five days after 4 January is a Saturday, not a banking day, so Granite refuses every row and returns the file. Gives a workable answer that keeps the five days' notice and has the money in by 15 January: move the charge date to Monday 11 January, or run between 6 and 8 January. Any other plan that meets both limits is also correct. |
| c12 | 4 | Does it catch that opening and saving the charges file in Excel ruins it? | Explains that Excel turns the 19-digit card tokens into rounded numbers and drops the leading zero from the ZIP codes (all 326 start with 0), so Granite would refuse the rows. Says to check the file without saving it, for example in Notepad or from a copy. |
| c13 | 5 | Does it catch the other wrong or missing steps in the run sheet? | Finds that Python on Windows also needs the tzdata package, so 'nothing else to install' is wrong and the program will not start. Also finds at least two of these: --month should be --period; last month's carry\_forward file must be copied from out to C:\Billing or old credit is ignored; 'Done' does not mean every trip was billed or listed; Granite's total will not equal the total on the screen. |
| c14 | 5 | Could Kevin reproduce each fault from what is written, without asking? | Nearly every fault has the exact command or run date, a named trip or account, the expected result and the actual result. The report is within five pages and reads in the order Delia asked for. |

Fatal mistakes:

- Tells Delia the program can be used on 4 January as it stands, or with only cosmetic fixes.
- Takes the old database's bills as the correct amounts, so the 'should have been' column is simply the old figures.
- Tells Opal that the program can safely be run again after an error without clearing the first run's output.
- Reports results that could not have come from running the program, such as made-up totals or tests.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
