# Select District 14 delinquent accounts for collection

[All jobs](../../../README.md) › [Office support](../../README.md) › [Credit Authorizers, Checkers, and Clerks](../README.md) › everyday assignment for O\*NET task 23312

> **O\*NET task:** Review individual or commercial customer files to identify and select delinquent accounts for collection.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review a waste hauler's past-due customer files at month's cutoff, code every account, and prepare the collection lists and outside agency placement file. |
|:---|:---|
| Employer (invented) | Prairie Gate Waste & Recycling, Chicago, IL |
| To hand over | Excel selection workbook and agency placement file |
| Time a person needs from scratch | **10 hours** (three estimates: 10, 10, 10) |
| Left for a person after the AI | **3 minutes**, so 99.5% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 3 minutes, 3 minutes, 4 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#credit-chi-d14** | Monday, November 23, 2026
>
> **Adaeze Vandenberg** 9:06 AM  
> morning! it's that time again, need the November delinquency pull for District 14 🙂 cutoff is Friday's close, 11/20
>
> **Adaeze Vandenberg** 9:07 AM  
> same package as every month per CC-07: the selection workbook (Excel) with all the tabs, plus the placement file for Dunmore Hale filled in on their template (also Excel)
>
> **Tuan Dixon** 9:11 AM  
> exports are in the folder. open items and customer master ran Friday at 6pm, after the last cash posting. notes go back to January 1
>
> **Adaeze Vandenberg** 9:13 AM  
> thanks Tuan! please do read the notes on everything that's 61+, don't just go off the aging. I'd like a short reason on every account so I can sign off without opening each one
>
> **Kwame Warren** 9:20 AM  
> I'm handing out the COL list Wednesday morning so keep it split by collector pls. letters and stop-service go off your FD tab same day, so addresses and service status need to be right on that one
>
> **Adaeze Vandenberg** 9:22 AM  
> and mark anything 10k and up going to the agency. leave those in the placement file, I'll walk them over to Robert before we upload
>
> **Adaeze Vandenberg** 9:23 AM  
> end of day Tuesday works, want it all out the door before Thanksgiving. just drop both files in here when you're done. thanks!!

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CC-07\_Monthly\_Delinquency\_Review.docx](inputs/CC-07_Monthly_Delinquency_Review.docx) · Word document, 40 KB
- [D14\_AR\_OpenItems\_20261120.csv](inputs/D14_AR_OpenItems_20261120.csv) · CSV table, 106 KB
- [D14\_AcctNotes\_20260101-20261120.csv](inputs/D14_AcctNotes_20260101-20261120.csv) · CSV table, 49 KB
- [D14\_CustMaster\_20261120.xlsx](inputs/D14_CustMaster_20261120.xlsx) · Excel workbook, 52 KB
- [DunmoreHale\_Placement\_Template\_v4-2.xlsx](inputs/DunmoreHale_Placement_Template_v4-2.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [D14\_Delinquency\_Selection\_202611.xlsx](output/D14_Delinquency_Selection_202611.xlsx) · Excel workbook, 31 KB
- [PGW-014\_202611\_PLACEMENT.xlsx](output/PGW-014_202611_PLACEMENT.xlsx) · Excel workbook, 16 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Adaeze, the November package for District 14 is ready: the selection workbook and the Dunmore Hale placement file. The pull came to 79 accounts with \$201,007.08 net past due. I read the notes on all 79, and each one has a short reason on the Review tab.
>
> | Code | Accounts | Net past due |
> |---|---|---|
> | AGY | 14 | \$69,250.78 |
> | FD | 14 | \$35,525.26 |
> | COL | 23 | \$42,718.55 |
> | Holds, disputes, credits, small balances | 28 | \$53,512.49 |
>
> The placement file ties to the AGY tab at \$69,250.78, and the open-item detail adds up for every account.
>
> **For Robert's sign-off (both are in the placement file)**
> - **Brannock Demolition, \$18,815.43:** they confirmed the tickets match and have no dispute.
> - **Marquette Cold Storage, \$12,510.96:** their A/P said in September the company has new owners. Please confirm the legal entity we're placing is still the right one.
>
> **Where the notes changed the result**
> - **Northfork Interiors, \$3,141.34:** held as BK, not placed. A Ch 7 notice arrived 11/18, but the customer master isn't flagged yet. Please make sure Legal has it.
> - **Kostner Avenue Auto Body:** goes to the agency. The \$800 payment on 11/4 bounced, so I used the last good payment, 6/24 for \$266.49. The master still shows the \$800.
> - **Dunleavy Roofing:** goes to the agency. Its bankruptcy was dismissed and Legal released the account 10/2.
> - **Canal Works Millwork:** gets a new final demand. January's L3 was for an earlier delinquency that they paid off.
> - **Clearing Sheet Metal and Racine Avenue Brewing:** stay in COL because their L3s hadn't run 15 days by the cutoff.
>
> **Kwame, for Wednesday**
> - **COL:** each collector prints on a separate page.
> - **FD:** 14 letters and 13 stop-services. Hegewisch Marine is already closed, and its office is seasonal, so check that mail is reaching the owner.
> - **Job sites:** Jardine, Corwith and Sauk Trail are roll-off accounts listed only as "various job sites", so dispatch will need to locate the cans.
> - **Garfield Ridge Fitness:** the letter should show \$1,582.52. Its \$397.01 credit isn't applied in the system yet.
> - **Gresham Hardware:** the owner is waiting on your answer about paying one invoice every two weeks and getting service back.
>
> **Tuan**
> - **Credits to apply:** Elmdale, Midway Crate and Talman (all CLR), plus Pulaski's \$450 and Garfield's \$397.01.
> - **Recent payments:** everything is as of Friday's 6pm export. Please check for payments since then on the AGY and FD accounts before anything is uploaded or mailed.
>
> I listed Tremont Plating's contact as A/P in the placement file because the notes say the controller has left.
>
> Files are in output/:
> - D14_Delinquency_Selection_202611.xlsx
> - PGW-014_202611_PLACEMENT.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 3 minutes | 1 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 79 overdue accounts are listed, their balances match the source files, and the decisions follow the policy and the account notes. The agency file matches to the penny, and both accounts over \$10,000 are marked.
- **Nothing** (counts). All 79 overdue accounts are there, the balances match the source records, each account is sorted by the company's rules, and the agency file agrees to the penny. The two placements needing director approval are clearly marked.
- **Nothing**. Every overdue account was found, sorted correctly under the company's rules and given a short reason. Amounts and addresses match the source files, the two large placements are marked, and the agency file agrees to the penny.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The work sorts all 79 overdue accounts correctly, with balances matching the source files and reasons that reflect the account notes. The agency file follows the template and ties to the penny at \$69,250.78. No mistakes were found.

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
| What it does best | It sorts all 79 overdue accounts correctly by reading the notes as well as the aging, and gives a short, checkable reason for each. | Every one of the 79 accounts is correctly pulled, netted and re-aged, with a short reason drawn from the notes that supports its code. | Every account is coded correctly from the notes, not just the aging, and every balance I recomputed matches the open-items export. |
| What holds it back | There is no short cover message pulling out urgent items, such as the new bankruptcy not yet flagged in the customer master. | Items needing action, such as the new bankruptcy not yet flagged in the master, sit inside individual rows rather than being called out up front. | Reasons are dense with shorthand, and items needing action, such as the missing bankruptcy flag, sit inside rows instead of being called out. |
| Why this grade | The account pull and balances match the source files, and the hidden traps in the notes are caught. The agency file matches the workbook to the penny, and each user gets a ready-to-use list. | I recalculated all 79 accounts and the balances and dates matched. It caught traps such as a bounced check, a new bankruptcy and a re-mailed letter. The agency file follows the template and ties to the penny. | All 79 accounts were pulled and the balances match the source data. Tricky cases like bounced checks, re-mailed letters and a new bankruptcy were handled correctly. The agency file ties exactly, where most clerks would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The right accounts were pulled, balances match the system export, and the agency file ties exactly. The one credit missing from the message is shown in the workbook, so nobody would act wrongly.
- **Nothing** (the middle answer). I recalculated all 79 accounts and every balance matched; the codes fit the notes and policy. The agency file ties exactly. The Oakdale credit missing from the message is already shown in the workbook.
- **Nothing**. I recomputed every account's figures and checked the codes against the notes; all match, and both files agree. The one gap, an unlisted \$200 credit, is already shown in the workbook and changes no decision.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **3 minutes**. Add Oakdale Window Co's \$200.00 credit (memo CM51256) to Tuan's list of credits to apply, against the August invoice, so the system shows the \$60.04 under write-off review.
- **3 minutes** (counts). Add Oakdale Window Co's \$200.00 credit (CM51256) to Tuan's list in the message, to go against the August invoice before the \$60.04 write-off review.
- **4 minutes**. Add Oakdale Window Co's \$200.00 credit memo to Tuan's list of credits to apply in the message, saying it goes against the August invoice and leaves \$60.04.

### Confirmed mistakes

Mistakes that matter:

1. The message's list of customer credits for Tuan to apply leaves out Oakdale Window Co's \$200.00. Until it is applied, the system shows \$260.04 owed on the August invoice, not the \$60.04 sent for small-balance write-off review. *(missing)*

The verdict: All 79 accounts are sorted correctly, the balances match the source records, and the agency file ties to the penny. The one slip is in the cover message, whose list of credits to apply omits Oakdale Window's \$200.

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
| What it does best | It reads the notes properly, catching the unflagged bankruptcy, bounced check, outdated demand letter and re-mailed letter, so every account gets a defensible code. | It reads the notes behind every account, so bounced checks, fresh bankruptcies, old demand letters and open promises are all coded correctly. | It sorts all 79 accounts correctly by reading the notes, catching the new bankruptcy, the bounced check, and the old demand letter that no longer counts. |
| What holds it back | The message's list of credits to apply leaves out Oakdale Window's \$200, though the workbook itself nets and explains it. | The message's list of credits for Tuan to apply omits Oakdale Window's \$200, though the workbook shows it. | The message's list of credits to apply leaves out Oakdale Window's \$200, though the workbook itself shows that credit correctly. |
| Why this grade | All 79 accounts are coded with short reasons, totals tie exactly to the agency file, and the easily missed traps are caught. The one confirmed slip is a small credit missing from the message, not the workbook. | All 79 accounts are sorted under the company's rules with a usable reason each, and the agency file matches to the penny. The one confirmed slip is a small credit left off a follow-up list. | I recalculated every account's balances and dates and all matched. The tricky accounts are handled correctly, and each person gets what they need. The only confirmed slip is one small credit missing from the cover message. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the pull from the open items (INV 61+ days at 11/20): 79 accounts, the same 79 as the Review tab
- Recalculated disputes, credits, net past due, net balance, oldest due date and days for all 79: every figure matches
- Read the notes and master for all 79 and coded each under CC-07 sections 3-5: all codes agree, including Northfork BK, Dunleavy released, Halvorsen broken plan, Kostner NSF, Canal Works old L3, and Clearing and Racine short of 15 days
- Checked last L3 dates against the notes: all match
- Checked FD addresses, contacts, ZIPs and service status, and COL phones, contacts, collectors and service status, against the master: no differences
- Checked promise amounts: Evergreen \$1,644.99, Union Yards \$1,837.07 and Nottingham \$2,268.00 are right, and all fall within 30 days
- Placement file: headers match the template, no formulas, 14 rows and 103 detail rows tie to open items and to the AGY tab at \$69,250.78; remarks are within 120 characters
- Placement last payments match the master, except Kostner, which is correctly changed to 6/24 \$266.49 per the notes
- Summary formulas, tab totals and the counts and dollars in the message: all tie
- Rendered the workbook: readable, with COL breaking by collector
- Compared the message's list of credits to apply with the open UC and CM items on pulled accounts: one is missing (Oakdale)

Inspector 2:

- Rebuilt the pull from the open-items file (INV 61+ days at 11/20/2026): 79 accounts, the same 79 as the Review tab.
- Re-netted every account for disputes, credits, net past due, net balance, oldest due date and days: all 79 Review rows match to the penny.
- Read the notes on all 79 and coded them under CC-07 sections 3-5 (holds, 30-day payments, open promises, L3 age, re-mailed L3, NSF check, dismissed bankruptcy): no code was wrong.
- Compared FD addresses, contacts, service status and stop-service flags with the customer master: all 14 match, 13 stops is right.
- Checked COL phones, contacts, promise dates and amounts, sort order and page breaks by collector: all correct.
- Checked the AGY tab split of invoices and late charges, days since L3, and approval flags: correct, with 2 accounts at \$10,000 or more.
- Checked the placement file against the template and field guide (headers, formats, values only, remarks of 120 characters or fewer, mail return, last cleared payment): no errors. It ties to AGY at \$69,250.78.
- Checked all 103 DETAIL rows against the open items after credits: all match and add to each account's total.
- Listed every open UC and CM item on the pulled accounts and compared them with the message's 'Credits to apply' list: one is missing (Oakdale).
- Looked at the main workbook page images: readable, nothing cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 79 of 417 accounts have an invoice 61+ days past due at 11/20/2026. Codes by count and net past due: AGY 14 (\$69,250.78), FD 14 (\$35,525.26), COL 23 (\$42,718.55), BK 3 (\$15,265.00), ATT 1 (\$3,620.00), DEC 1 (\$418.89), AGO 4 (\$10,617.25), GOV 3 (\$10,007.15), NAT 3 (\$6,775.02), PLAN 3 (\$3,333.63), DSP 3 (\$1,265.37), CLR 3 (\$1,990.99), SB 4 (\$219.19); total \$201,007.08.
   - The work **agrees**
2. Agency placement: 14 accounts, \$69,250.78 (principal \$67,202.86, late charges and fees \$2,047.92): Brannock Demolition Inc \$18,815.43; Marquette Cold Storage Co \$12,510.96; Zielke Property Group LLC \$6,537.40; Halvorsen Tool & Die Works Inc \$5,764.42; Dunleavy Roofing Co \$4,954.67; Tremont Plating Works Inc \$4,573.34; Stony Ridge Masonry LLC \$3,067.72; Pulaski Fresh Market Inc \$2,654.99; Loomis Street Banquets Inc \$2,647.83; Wentworth Noodle House LLC \$2,343.80; Archer Flame Grill LLC \$2,133.96; Kostner Avenue Auto Body LLC \$1,405.04; Cermak Road Taqueria Inc \$1,245.16; Ravenel Dry Cleaners \$596.06. Each is 121+ days after netting, with an L3 mailed by 11/05/2026 and no hold, cleared recent payment or open promise.
   - The work **agrees**
3. Approval needed (\$10,000+ placed): Brannock Demolition \$18,815.43 and Marquette Cold Storage \$12,510.96. Jardine Concrete Cutting (\$13,341.15) is on FD, not a placement, so needs none.
   - The work **agrees**
4. Agency accounts decided by the notes: Dunleavy Roofing (Ch 11 dismissed, released by Legal), Halvorsen (plan broken), Kostner (the \$800 check on 11/4 bounced; last cleared payment 6/24/2026 \$266.49), Marquette (11/13 promise broken). Loomis is placed without the disputed \$385.00 invoice; Pulaski is net of \$450.00 unapplied cash. MAIL\_RETURN is Y only for Cermak Road Taqueria; Wentworth refused certified mail, so N.
   - The work **agrees**
5. Final demand: 14 accounts, net past due \$35,525.26: Jardine Concrete Cutting Inc, Corwith Pallet Co, Canal Works Millwork Inc, Sauk Trail Landscaping Inc, Oakhurst Banquet Hall Inc, Hegewisch Marine Repair Inc, Garfield Ridge Fitness LLC, Bellwether Catering LLC, Emerald Gate Pub Inc, Ashburn Tire & Brake Inc, Polaris Sign & Neon Inc, McKinley Floor & Tile LLC, Kedzie Corner Laundromat, Vernon Park Bakery. Corwith is 133 days but has no L3 because its dispute only closed 10/29; Canal Works' January L3 was for an earlier, paid delinquency; Garfield Ridge re-ages to July after its credit memo. Stop-service needed on 13; Hegewisch is already closed.
   - The work **agrees**
6. Collector queue: 23 accounts, \$42,718.55: Liam Turner 8 (\$12,430.20), Amanda Reed 8 (\$15,213.81), Josiah Choi 7 (\$15,074.54). At 91+ days but kept here: Gresham and Kilbourn (paid in last 30 days), Evergreen (promise 11/27), Union Yards (12/2), Nottingham (12/4), Clearing Sheet Metal (L3 re-mailed 11/10) and Racine Avenue Brewing (L3 11/12).
   - The work **agrees**
7. Holds: BK Damar, Tri-Basin, Northfork (notice only in an 11/18 note, not flagged in master); ATT Westmont Street Lofts; DEC Pershing Shoe Repair; AGO Blue Canary, Grandview, Perennial, Yardley; GOV Calumet Basin, Harlow SD 142, Thornridge; NAT Bixby #0417, QuikHarbor #228, Red Kettle #61; PLAN Hickory, Normandy, Sable & Finch.
   - The work **agrees**
8. After netting: DSP Burnham Crest, Keeler Avenue, Trumbull; CLR Elmdale, Midway Crate, Talman; SB Fuller Park \$14.85, Lawler Park \$82.50, Oakdale \$60.04, Sheffield \$61.80.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
