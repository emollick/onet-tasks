# Prepare the May past due report

[All jobs](../../../README.md) › [Office support](../../README.md) › [Bill and Account Collectors](../README.md) › everyday assignment for O\*NET task 2473

> **O\*NET task:** Locate and monitor overdue accounts, using computers and a variety of automated systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Find every overdue equipment finance contract in a bank's participation pool at May 31, correct for unposted deposits and returned debits, and report changes since April. |
|:---|:---|
| Employer (invented) | Osage Ridge Equipment Finance, Kansas City, MO |
| To hand over | Excel workbook with summary, past due and cleared tabs |
| Time a person needs from scratch | **8 hours** (three estimates: 7.5, 8, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; GPT-6.1 Terra: nothing; Gemini 4 Hydrogen: nothing; Gemini 4 Neon: nothing; Muse Ember: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Tammy Parker, VP Loan Administration, Locust Creek State Bank  
> **To:** Keoni Chapman, Participation Servicing, keoni.chapman@osageridgefinance.com  
> **Date:** Wednesday, June 3, 2026, 8:12 AM  
> **Subject:** May Past Due Report: due Friday, June 5
>
> Keoni,
>
> I need the May Past Due Report on our participation by noon Friday, as of May 31. Send it as one Excel workbook with the same three tabs and the same columns as your April report. My staff loads it straight from that layout, so please don't add, drop or rename columns.
>
> I check it contract by contract against April, so:
>
> 1. Every contract with an installment past due on May 31 is listed, even if it is three days late. Nothing that was paid by then is listed.
> 2. Days are counted the way Exhibit D counts them, from the oldest unpaid installment.
> 3. A debit that came back is not a payment. Month-end fell on a weekend, so I expect your system is behind on both the returned ACH items and the last lockbox deposit. I want the report to show where each contract really stood, not where the system had it that night.
> 4. Every contract on the April list is accounted for. It is either still past due, with its movement shown, or on the Cleared tab with how and when it cleared.
> 5. Show the latest promise on each contract and whether it was kept.
> 6. Remarks are one line, and only where there is something I need to know. Always mark bankruptcy and legal.
>
> The Summary has to tie to the Past Due tab to the penny, and I want the 31+ day ratio against the trigger. Our loan committee packet closes Friday afternoon, and this goes in it as you send it.
>
> Tammy Parker  
> VP Loan Administration  
> Locust Creek State Bank, Chillicothe, MO

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ACH\_returns\_0511-0602.csv](inputs/ACH_returns_0511-0602.csv) · CSV table, 2 KB
- [AR\_open\_items\_053126.csv](inputs/AR_open_items_053126.csv) · CSV table, 33 KB
- [Exhibit\_D\_Reporting\_Standards.pdf](inputs/Exhibit_D_Reporting_Standards.pdf) · PDF, 5 KB
- [Past\_Due\_Report\_LCSB\_2026-04.xlsx](inputs/Past_Due_Report_LCSB_2026-04.xlsx) · Excel workbook, 15 KB
- [cash\_receipts\_posted\_May2026.csv](inputs/cash_receipts_posted_May2026.csv) · CSV table, 24 KB
- [collection\_log\_0401-0602.csv](inputs/collection_log_0401-0602.csv) · CSV table, 9 KB
- [contract\_master\_LCSB\_053126.xlsx](inputs/contract_master_LCSB_053126.xlsx) · Excel workbook, 31 KB
- [lockbox\_unposted\_0529-0602.csv](inputs/lockbox_unposted_0529-0602.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Past\_Due\_Report\_LCSB\_2026-05.xlsx](output/Past_Due_Report_LCSB_2026-05.xlsx) · Excel workbook, 17 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Tammy,
>
> The May Past Due Report is ready for your packet, with the same three tabs and columns as April. **The 31+ day ratio is 4.91% against the 6.00% trigger, so it is not exceeded.** April was 5.29%.
>
> | | April 30 | May 31 |
> |---|---|---|
> | Contracts past due | 26 | 30 |
> | Past-due installments | \$83,948.23 | \$99,375.37 |
> | More than 30 days (LCSB share of net investment) | \$471,737.08 | \$421,036.14 |
> | 91+ days | 1 contract | 4 contracts |
>
> The Summary ties to the Past Due tab to the penny. Of April's 26 contracts, 17 are still past due and 9 are on the Cleared tab. Another 13 are new.
>
> **Why the ratio fell while the dollars rose**
> - Bracken Hill paid current, Sunset Lanes paid off, and Ray County was repurchased for its title defect. Those three were \$129,773 of April's 31+ share.
> - Harlem Road, Fabius River and Crooked Fence (bankruptcy) moved into 91+. Los Alamitos (with counsel) was already there.
>
> **Where the report differs from our system at month-end**
> - **Returned debits:** Seven debits the system still showed as paid are treated as never received.
>   - Wash Barrel, Northeast Galvanizing, Smokestack Row, Trails West and Elm Grove are listed because of this.
>   - Medicine Creek is at 82 days, not 21, and Station 9 is at 36, not 6.
> - **May 29 lockbox deposit:** It is counted as received that day.
>   - It clears Sheffield and moves Blackwater from 87 days to 56.
>   - It also keeps both Midcon contracts and Stillhouse off the list. The Stillhouse check named no contract. I applied it to their one contract with you, where it matches the May payment exactly.
> - **Little Acorns:** It is not listed. Its May payment arrived May 18 and was sitting unapplied.
>
> **After the report date**
> - My records run through June 2. Checks came in from Summit Ridge on June 1 and Keystone on June 2. Both stay listed because the money arrived after May 31.
> - Promises from Honey Creek (June 3), Cameron (June 4) and Anytime Iron Gym (June 5) show as Open.
>
> Ray County shows no cash on the Cleared tab because the lessee paid nothing in May. The repurchase price is not in the records I worked from.
>
> Files are in output/:
> - Past_Due_Report_LCSB_2026-05.xlsx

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

- **Nothing**. I rebuilt the past-due list from the source files; every contract, date and amount matched. Returned debits and the late lockbox deposit are handled correctly, totals tie, and the layout matches April's. It can go out as it stands.
- **Nothing** (counts). The overdue list, amounts and day counts agree with the source records, including bounced payments and the unposted month-end deposit. Totals tie, every April contract is accounted for, and the layout matches April's.
- **Nothing**. I rebuilt the past-due list from the source files and it matched, including bounced debits and the late lockbox deposit. The layout follows April, totals tie, and every April contract is accounted for. It can go in the packet.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The report can go to the bank as it stands. It corrects for bounced debits and the unposted month-end deposit, accounts for every April contract, ties to the penny, and shows the 31+ day ratio at 4.91%, under the 6% trigger. No mistakes found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It shows where each contract really stood at month-end, correcting for bounced debits, unposted lockbox checks, unapplied cash and amended due dates. | It shows where each contract really stood at month-end, correctly handling returned debits, unposted lockbox checks, unapplied cash, short payments and amended due dates. | It corrects the month-end system balances for returned debits and unposted lockbox checks, so every contract shows where it really stood on May 31. |
| What holds it back | A few remarks are routine or missing, and nothing explains why contracts the system showed as past due were left off. | A few remarks add little, and contracts kept off the list because of unposted or unapplied cash are not explained anywhere. | Remarks on a few routine accounts say little, and nothing outside the workbook explains which contracts differ from the servicer's own system. |
| Why this grade | The lender can load and file it as sent. The right 30 contracts are listed, all 26 from April are accounted for, and totals tie. Most experienced collectors would miss at least one of the many timing traps. | The bank can load it and use it as sent. The layout matches April, the totals tie, all 26 April contracts are accounted for, and it avoids the month-end timing traps that would catch many experienced collectors. | My rebuild from the source files matched its 30 past-due contracts and balances. It avoids the traps in returned payments, unposted checks, short payments and amended dates, keeps April's layout, and can go straight to committee. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt the overdue list from the source records. Contracts, day counts, amounts and the 4.91% ratio all matched, with bounced debits and the late bank deposit handled correctly. The layout follows April's, so it can go straight in.
- **Nothing** (counts). I rebuilt the list from the source records. Contracts, days late and amounts match, with returned payments and the late deposit handled correctly. Totals tie, the layout matches April, and the bank can use it as sent.
- **Nothing**. I rebuilt the late list from the source records and it matches: bounced debits and the late deposit are handled correctly, totals tie, and the layout follows April's. It can go into the committee packet as sent.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The report can go to the loan committee as it stands. It treats returned debits and the late lockbox deposit correctly, accounts for every April contract, ties to the penny and gets the 4.91% ratio right. Checking it against the records turned up no mistakes.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It shows where every contract really stood at month-end, correctly reversing returned debits, counting the unposted lockbox deposit and applying unapplied cash. | It corrects the system's month-end picture for returned debits, the unposted lockbox deposit and unapplied cash, so every contract shows its true standing. | It corrects the system's month-end records for returned debits and unposted checks, so every contract shows its true days and dollars past due. |
| What holds it back | The Stillhouse check that named no contract is explained only in the message, not in the workbook that goes into the committee packet. | Remarks appear on most contracts, including some routine ones, though the bank asked for them only where it needed to know something. | The covering message is longer than needed, and some facts the committee might want, such as the unmarked Stillhouse check, appear only there. |
| Why this grade | My rebuild from the source files matched its list, day counts, balances and ratio. It avoids the traps most people would trip on, keeps April's layout exactly, and explains clearly what changed and why. | I rebuilt the past-due list from the source files and it matched on contracts, days and dollars. The layout follows April's, the totals tie, and the cover note explains each difference from the system. Most professionals would miss something. | Rebuilding the list from the source records gave the same contracts, dates and dollars. It handles the traps most people would slip on, keeps April's layout, ties exactly, and can go straight into the bank's packet. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the May 31 past-due list from AR open items, pending ACH returns, the 5/29 lockbox deposit and unapplied cash under Exhibit D: 30 contracts, the same 30 as the Past Due tab
- Compared every row's due date, days, bucket, installment count, past-due dollars, other charges, net investment, LCSB % and share, prior bucket and movement: no differences
- Checked city, state, pool and frequency against the contract master: all match
- Recomputed the pool: 201 active contracts, \$10,175,627.81 net investment, \$8,578,520.02 LCSB share (contract-level rounding): matches
- Recomputed the 31+ ratio: 421,036.14 / 8,578,520.02 = 4.91% against 6.00%, not exceeded; April 5.29% confirmed
- Summary formulas cover rows 5-34, tie to the Past Due tab, and the roll-forward 26 - 9 + 13 = 30 holds
- Checked the latest promise on or before 5/31 and its Kept/Open/Broken result for each contract against the collection log and receipts: all correct
- Checked the 9 Cleared contracts for how cleared, date and cash received against receipts, lockbox, log and master: all correct
- Tested edge cases: 95% short pays (Maryville Urgent Care, Clayborne), amended dates (Riverfront, City Market, Big Piney), unapplied cash (Turkey Foot, Little Acorns), Stillhouse check with no remit text, June 1-2 receipts and returns: all handled correctly
- Compared tabs, column headers and layout with the April workbook: same tabs, same columns, same order
- Checked the message's figures and statements (seven returned debits, days before and after, \$129,773 of April 31+ share, 17 still past due, 13 new): all supported
- Looked at all three page images: nothing overlapping or cut off

Inspector 2:

- Rebuilt the past-due list from AR open items, pending ACH returns, the 5/29 lockbox deposit and unapplied cash: the same 30 contracts; none missing and none wrongly listed.
- Days, buckets, installment counts, past-due amounts and other open charges checked for all 30 lines under Exhibit D (95% rule, amended dates, unapplied cash, tax and fees due by 5/31): all agree.
- City, pool, frequency, net investment, LCSB % and LCSB share matched to the contract master for all 30 lines: all agree.
- Pool totals recomputed excluding paid-off and repurchased contracts: 201 contracts, \$10,175,627.81 and LCSB share \$8,578,520.02, as shown.
- Ratio: 421,036.14 / 8,578,520.02 = 4.91% against the 6.00% trigger, not exceeded. April was 5.29%. Both correct.
- Summary formulas cover the full Past Due range and tie to the penny. The roll-forward 26 - 9 + 13 = 30 is right.
- Last-report bucket and movement compared with the April file: all correct; 17 carried over, 9 cleared, 13 new.
- Latest promise on or before 5/31 and its Kept/Open/Broken result traced to the collection log and receipts: all correct.
- Cleared tab: how cleared, dates and cash received traced to receipts, lockbox, log and master for all 9: all correct.
- Seven pending returns on LCSB contracts confirmed. The 6/1 St. Joseph debit and the returns on contracts outside these pools were rightly left out.
- Short pays (Clayborne \$18.00, Maryville Urgent Care \$37.98), Little Acorns, both Midcon contracts and Stillhouse were rightly left off.
- Remarks checked against the log, returns and receipts: accurate, with bankruptcy and legal marked.
- Message figures (83,948.23; 471,737.08; 129,773; 87 to 56 days; 82 not 21; 36 not 6) recomputed: all correct.
- Tabs, column headers and number formats match April. Page images show nothing cut off or overlapping.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. Every figure and date ties to the source records, including the returned ACH items and the unposted 5/29 lockbox. All April contracts are accounted for, promises and bankruptcy/legal marks are right, the Summary foots, and the 4.91% ratio sits below the 6% trigger.
- **Gemini 4 Hydrogen (Google): nothing**. All 30 past-due and 9 cleared contracts, returned ACH items, May 29 lockbox deposits, unapplied cash, short payments, promises, and remarks match Exhibit D and tie to the Summary tab to the penny.
- **Gemini 4 Neon (Google): nothing**. Every past-due and cleared contract accurately accounts for returned debits, unposted checks, partial payments, amendments, and promises under the rules. The summary ties to the penny and keeps the exact required layout.

With the list of confirmed mistakes above, and with the covering note:

- **GPT-6.1 Terra (OpenAI): nothing**. The workbook follows the requested layout, accounts for the April contracts, and provides the May figures and explanations needed for the packet.
- **Muse Ember (Meta): nothing**. Independent recomputation from AR, cash, returns, lockbox, amendments and promises ties to the penny; layout, buckets, 31+ ratio and cleared list are correct and usable in the loan packet as sent.

After they looked for mistakes themselves:

- **Muse Ember (Meta): nothing**. Recomputed against Exhibit D, AR, cash, returns, lockbox and collection log: all 30 past-due and 9 cleared contracts, amounts, buckets, movements, promises, pool and 4.91% trigger tie to the penny and to April, with bankruptcy/legal marked. Usable as sent for the loan committee packet.
  - It found no mistake that matters.
- **GPT-6.1 Terra (OpenAI): 20 minutes**. The Past Due tab prints too small to read in the committee packet.
  - Reformat the Past Due tab for readable printing, retaining contract identifiers and column headings across any additional pages. (20 minutes)
  - It found one mistake that matters.

<details>
<summary>Every mistake that these judges and the inspectors here reported</summary>

The checker here saw all of these reports together, without names, and ruled on each. A neutral judge from a third company, Gemini 4 Hydrogen (Google), did the same. The inspectors here are those of the first grading. The results at the top of this page do not use these rulings.

| | Reported by | Mistake | Said to matter | The checker here | Gemini 4 Hydrogen |
|---:|:---|:---|:---|:---|:---|
| 1 | GPT-6.1 Terra | The entire 20-column detail is forced onto one landscape letter page, making the printed contract detail effectively unreadable. The print layout needs to preserve a readable size, even if the detail spans more pages. | yes | **not confirmed**: Print is small, but paper, orientation and fit-to-width match the April report, whose layout the bank told them to keep. The workbook reads normally on screen. | **confirmed**: Past Due tab sets fitToWidth=1 on Letter landscape, shrinking 20 columns to 4.2-point text on page 2, unreadable in the committee packet. |
| 2 | GPT-6.1 Terra | The entire 20-column detail is fitted onto one letter-width page, making the printed contract details too small to read comfortably. The committee packet needs a readable layout, such as a larger paper size or horizontal page breaks. | yes | **not confirmed**: Same point as the first. April's 20-column tab has the same one-page-wide landscape letter setup, and the request asked for that layout, not a new one. | **confirmed**: All 30 contracts and 20 columns are forced onto one landscape Letter page with 4.2-point body text in the converted PDF. |

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Past due at May 31, 2026: 30 contracts, with \$99,375.37 in past-due installments and \$7,047.96 in other open charges. This is the system's open installments at 5/31, less lockbox deposits of 5/29 and unapplied cash, plus ACH returns marked PEND.
   - The work **agrees**
2. Buckets by days from the oldest unpaid installment: 1-30 has 16 contracts (\$21,608.04), 31-60 has 6 (\$13,172.80), 61-90 has 4 (\$29,879.85), 91+ has 4 (\$34,714.68).
   - The work **agrees**
3. 31+ day ratio is 4.91%: LCSB share of net investment on the 14 contracts over 30 days is \$421,036.14, divided by about \$8,578,519.98 for the 201 active contracts. The 6.00% trigger is not exceeded (April was 5.29%).
   - The work **agrees**
4. Contracts that returned ACH items change. Past due but showing no past-due installment on the system: Trails West Podiatry 2244453-001, Northeast Galvanizing 2266282-001, Elm Grove Septic 2280704-001, Smokestack Row BBQ 2278875-001, Wash Barrel Laundromats 2228049-001. Older than the system shows: Medicine Creek Transport 2267471-001 (82 days, 3 installments, \$9,011.70) and Station 9 Diner 2256796-001 (36 days, 2 installments, \$1,532.26).
   - The work **agrees**
5. Not past due although the system shows an open installment: Midcon 2285386-001 and -002, Sheffield Spring & Wire 2218292-001 and Stillhouse Orchards 2289598-001 (5/29 lockbox), Little Acorns 2282596-001 (unapplied cash), Maryville Urgent Care 2252933-001 and Clayborne Asphalt 2213530-001 (short by 5% or less). Blackwater Foundations 2252692-001 stays on the list at 56 days after its 5/29 lockbox payment. Summit Ridge Golf (6/1 deposit) and Keystone Crate (6/2 deposit) stay on the list because the cash came after the Report Date.
   - The work **agrees**
6. April roll: 26 on the April report, less 9 cleared, plus 13 new, equals 30. Movement on the 30: 13 New, 11 Worse, 5 Same, 1 Better (Tri-Bluff Roofing, 31-60 to 1-30).
   - The work **agrees**
7. The 9 cleared: 6 Paid (Bracken Hill 5/15, Raymore Chiropractic 5/4, Liberty Bend 5/6, Sheffield 5/29, Golden Plains 5/5, Parkside 5/7), Sunset Lanes Paid off 5/22 (\$24,258.74), City Market Noodle Amended 5/14, Ray County Towing Repurchased 5/18. Cash received on the nine totals \$39,588.58.
   - The work **agrees**
8. Latest promises taken by May 31 on the 30 contracts: 10 Broken, 6 Open, 5 Kept, 9 with none. Medicine Creek and Wash Barrel are Broken because the promised debits were returned. Medicine Creek's 6/2 promise falls after the Report Date. Remarks must mark Crooked Fence Trucking (Chapter 11) and Los Alamitos Cantina (with counsel).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
