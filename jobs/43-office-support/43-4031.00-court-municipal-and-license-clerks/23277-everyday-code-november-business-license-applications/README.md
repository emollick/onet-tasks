# Code November business license applications for loading

[All jobs](../../../README.md) › [Office support](../../README.md) › [Court, Municipal, and License Clerks](../README.md) › everyday assignment for O\*NET task 23277

> **O\*NET task:** Code information on license applications for entry into computers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Code 36 accepted business license applications from five small towns into a system load file and balance the batch on its control sheet. |
|:---|:---|
| Employer (invented) | Murray Run Municipal Services, LLC, Roanoke, VA |
| To hand over | CSV load file (B2622.csv) and completed Excel batch control sheet |
| Time a person needs from scratch | **6 hours** (three estimates: 6, 6, 6.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Christina Yang <cyang@murrayrunmuni.com>  
> **To:** Guadalupe Warren <gwarren@murrayrunmuni.com>  
> **Cc:** Andre Wong <awong@murrayrunmuni.com>  
> **Date:** Monday, November 23, 2026, 10:52 AM  
> **Subject:** B2622 coding, need it by end of day tomorrow
>
> Guadalupe,
>
> Between the Bent Fork call and the Laurel Depot call, so quick.
>
> Batch B2622 is ready to code. 36 applications, all five towns, received Nov 2 through 20. Frances scanned them in number order behind her transmittal sheet. James has been through every one and they're all accepted, so no need to re-review, just code.
>
> What I need from you:
>
> 1. B2622.csv, the load file, all the applications, same layout as last time
> 2. the batch control sheet filled in (keep it .xlsx), balanced to Frances's transmittal
>
> Andre is loading first thing Wednesday so the towns have their new accounts before we close for Thanksgiving. He can't start a load on a partial file, so please send both together.
>
> Attached: the scans, the coding manual (still the January one, nothing has changed), Friday's account master extract for the moves and ownership changes, last batch B2621 the way it loaded, and a blank control sheet.
>
> If you had to make a call on how to class somebody, one line in Remarks is plenty. I'll have the towns asking me about it, not you.
>
> Have to run, they're dialing in.
>
> Christina
>
> Christina Yang  
> Operations Manager  
> Murray Run Municipal Services, LLC  
> 312 Luck Avenue SW, Suite 4, Roanoke, VA 24016

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Account\_Master\_Extract\_2026-11-20.xlsx](inputs/Account_Master_Extract_2026-11-20.xlsx) · Excel workbook, 22 KB
- [Applications\_B2622.pdf](inputs/Applications_B2622.pdf) · PDF, 232 KB
- [B2621.csv](inputs/B2621.csv) · CSV table, 4 KB
- [BL\_Coding\_Manual\_2026.pdf](inputs/BL_Coding_Manual_2026.pdf) · PDF, 330 KB
- [Batch\_Control\_Sheet.xlsx](inputs/Batch_Control_Sheet.xlsx) · Excel workbook, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [B2622.csv](output/B2622.csv) · CSV table, 7 KB
- [Batch\_Control\_Sheet\_B2622.xlsx](output/Batch_Control_Sheet_B2622.xlsx) · Excel workbook, 7 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Christina,
>
> B2622 is coded and ready for Andre: the load file and the control sheet, to go to him together. All 36 applications are in, making 40 records. Applications and fees match Frances's transmittal in every town, \$1,040.00 in total.
>
> **Load totals**
>
> | Item | Total |
> |---|---|
> | Records | 40 |
> | BASIS_AMT | 1,169,250 |
> | FEE | 1,040 |
> | NAICS hash | 21,892,399 |
> | LATE = Y | 3 |
>
> There are four more records than applications because Copper Comb Salon, Foothill Produce, Ridge & Furrow and Janney Upholstery each have two license lines.
>
> **What the towns may ask about** (all but the last are in Remarks)
> - **Bent Fork, Ashe Highlands Tree (26-0898):** I classed it as an itinerant merchant, not retail. They sell Christmas trees from Nov 25 to Dec 23 and then leave. The tax is a flat \$500; at the retail rate, their \$22,000 estimate would come to about \$44. This is the one most likely to bring a call.
> - **Tinker Gap, Gap Computer Center (26-0895):** They checked the one-license box, so all \$21,000 is taxed at the higher repair and service rate.
> - **Peaks Crossing, Black Walnut Cabinet (26-0886):** Not taxable. They make the cabinets and sell only to dealers.
> - **Laurel Depot, Reyes Smoke Wagon (26-0879):** Retail, not itinerant, because the food trailer is based in town.
> - **Peaks Crossing, Holland Books & Tax (26-0880):** Business services, not professional, because she isn't a CPA.
> - **Late filers:** Reyes Smoke Wagon (26-0879), Mundy's Mobile Detail (26-0902) and Patel Fuel & Food (26-0905) each filed more than 30 days after starting.
> - **Tinker Gap, The Fern Cabin (26-0885):** The trade name is coded FERN CABIN. I applied the manual's rule on dropping a leading "The" to trade names too.
>
> **For Andre:** Little Steps Day Care (26-0889) and Garst & Painter (26-0891) open in January, so their license year is 2027. That is correct, not a typo.
>
> I dated the control sheet 11/23/2026. "Loaded by" and "Date loaded" are blank for Andre.
>
> Guadalupe
>
> Files are in output/:
> - B2622.csv
> - Batch_Control_Sheet_B2622.xlsx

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

- **Nothing**. All 36 applications are coded as the manual requires. Names, accounts, classes, dates and fees match the forms, the control sheet totals agree with the file and transmittal, and judgment calls are briefly explained. It can be loaded.
- **Nothing** (counts). All 36 applications are coded as the manual says, account numbers match the master list, totals agree with the file and the intake sheet, and the judgment calls are explained briefly. It can be loaded as it stands.
- **Nothing**. All 36 applications are coded as the manual requires. The record count, amounts, fees and check totals match the file and the intake sheet, and the judgement calls are explained briefly. It can be loaded as it is.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 36 applications are coded correctly into 40 records, following the manual. The control sheet's totals match the load file and the intake fees in every town, and brief remarks explain the main judgment calls. No mistakes were found, and it is ready to load.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | All 36 applications are coded into 40 records with no error found, and every control total matches the file and the transmittal. | All 40 records follow the coding manual, including the tricky classes, account lookups, late flags and split lines, and every control total agrees. | All 40 records follow the coding manual, including the tricky classifications, moves and ownership changes, and every control total matches the file. |
| What holds it back | Remarks skip a few calls the towns may ask about, such as the produce distributor split between wholesale and retail. | Remarks skip a few class calls the towns might ask about, such as the produce distributor's wholesale and retail split. | Remarks skip a few calls towns might ask about, such as the wholesaler taxed on purchases and the applications split into two records. |
| Why this grade | The file should load first time: names, dates, account numbers, tax classes and fees follow the manual, including the tricky cases. Most experienced clerks keying this many fields would leave a slip or two. | I checked the file against the forms, manual and account list and found no coding errors. Totals balance to the transmittal, so it should load Wednesday. Most experienced clerks would slip on at least one of these records. | The load file can go in as it stands: fees balance by town, totals match, and the traps were coded correctly. Most experienced clerks would slip on at least one of some 1,500 fields. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 36 applications are coded by the manual, and record counts, fees and check totals agree with the file and the intake transmittal. Judgment calls are noted in Remarks, so both files can go to the loader.
- **Nothing** (counts). All 36 applications are coded in the required layout. Entries match the forms and the manual, fees balance in every town, and the control totals agree with the file. The judgment calls are explained, so it can be loaded.
- **Nothing**. All 36 applications are coded as the manual requires, the totals match the file and the fees match the intake sheet. The judgment calls are explained briefly, so both files can go to the loader now.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 36 applications are coded correctly into 40 records. The totals and fees balance to the intake sheet in every town, and the judgment calls are briefly explained. No mistakes were found; the two files are ready to load.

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
| What it does best | All 36 applications are coded correctly into 40 records, with the tricky classes right and every control total matching the file and transmittal. | All 40 records follow the manual, including the tricky classifications and account lookups, and every total balances to the transmittal. | All 40 records follow the coding manual, including the tricky class, split-line and account-lookup cases, and every total ties to the file and transmittal. |
| What holds it back | The choice to drop "The" from The Fern Cabin's trade name is explained only in the message, not on the control sheet. | The Fern Cabin trade-name call appears only in the message, not in the control sheet Remarks. | The choice to drop "The" from The Fern Cabin's trade name is explained only in the message, not in the control sheet Remarks. |
| Why this grade | The file can be loaded as it stands. Most clerks would slip on at least one trap among 40 detailed records; this has no mistake that matters and prepares the manager for the towns' questions. | The file would load first time with no coding errors found, where most clerks would slip on a field or two among 36 forms. The notes also prepare the manager for the calls towns are likely to make. | The load file can go in as is, with no coding errors found and totals that balance. The short notes give the manager ready answers for the towns. Most clerks would slip somewhere in a batch this detailed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Viewed all 36 scanned applications and compared the checkboxes with the file (type, form of organization, home, one-license election): all match, including 26-0900, an LLC 'taxed as S corp' correctly coded 03.
- Checked every EIN/SSN, phone, house number, credential number, receipt number, received date and effective date against the scans by script: no mismatches.
- Recomputed LATE from received date minus effective date: only 26-0879 (36 days), 26-0902 (51) and 26-0905 (36) are late. 26-0892 at 28 days is correctly N.
- Checked NAICS, class and basis for each line against manual sections 5 and 6 and Appendix A: all supported, including the itinerant, class 90, wholesale-purchases and one-license cases.
- Looked up the account references for types A, L, T and O in the master extract: 1500187, 1300064, 1400152, 1100093, 1500021, 1300211 and 1100038 are all active and correct. The closed third Janney line is rightly left out.
- Checked names and addresses against section 3 and Appendix B: correct, including the 40-character cut on 26-0874 and the dropped c/o line on 26-0881. Dropping 'The' from the trade name Fern Cabin is a defensible reading and is disclosed.
- Checked fees by application against the stamped amounts, and by town against the transmittal: 210/240/240/240/110, total 1,040, all agree.
- Recomputed the load totals: 40 records, BASIS\_AMT 1,169,250, FEE 1,040, NAICS hash 21,892,399, LATE=Y 3. All agree with the control sheet and the message.
- Recomputed the town and class counts and amounts on the control sheet: all agree. The template formulas are intact, and 'Loaded by' and 'Date loaded' are properly blank.
- Checked the file layout: header, field order and field count match B2621.csv, with no stray spaces, N/A entries or over-length names.
- Checked the statements in the message, including the \$44 retail-tax comparison, the four extra records and which items are in Remarks: all true.

Inspector 2:

- Read all 36 scanned applications and compared names, IDs, phones, addresses, dates, receipts and credentials with the 40 CSV records: all agree under the manual's rules
- Measured the checkboxes on the page images for application type, form of organization, home and item 14: all 36 match the codes, and only 26-0895 has item 14 checked
- Checked NAICS, class, basis and amount for each record against manual sections 5 and 6 and Appendix A: all supported, including itinerant, wholesale purchases, not taxable and one-license cases
- Looked up ACCT\_REF for the 7 change, added-activity and new-owner applications in the account master: all are the correct active accounts, and Janney's two active lines are carried in order with the closed line left out
- Recomputed LATE from received and effective dates: only 26-0879, 26-0902 and 26-0905 are over 30 days; 26-0892 is 28 days
- Recomputed load totals: 40 records, BASIS\_AMT 1,169,250, FEE 1,040, NAICS hash 21,892,399, all as stated
- Recomputed control sheet sections by town and by class and compared with the transmittal: applications, records, fees and amounts all agree
- Checked file layout: header identical to B2621, 38 fields per row, no field over its maximum, SEQ and application order correct, no filler or stray spaces
- Compared the control sheet with the blank: labels and formulas intact, remarks readable, loader fields left blank
- Checked the message's statements (four extra records, \$44 versus \$500, late filers, 2027 license years, what is in Remarks): all true

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Record count is 40 from 36 applications: 26-0878, 26-0883 and 26-0894 each report two activities in different classes without the one-license election, and 26-0897 moves an account with two active lines; every other application makes one record.
   - The work **agrees**
2. Load totals: BASIS\_AMT 1,169,250; FEE 1,040; NAICS hash 21,892,399 (plain sum of the NAICS column over 40 records); LATE = Y on 3 records.
   - The work **agrees**
3. By town (applications/records/fees): Tinker Gap 8/8/\$210, Bent Fork 7/9/\$240, Catawba Mills 8/8/\$240, Laurel Depot 7/8/\$240, Peaks Crossing 6/7/\$110. Fees agree with the transmittal, difference zero in every town.
   - The work **agrees**
4. By class (records/BASIS\_AMT): 10 5/232,400; 20 12/379,900; 30 4/322,250; 40 15/150,100; 50 1/84,600 (purchases); 60 1/0; 90 2/0.
   - The work **agrees**
5. NAICS/class calls: 0871 238210/10; 0872 561790/40; 0873 722515/20; 0874 621210/30; 0876 238140/10; 0877 459510/20; 0878 812112/40 14,000 and 456120/20 2,600; 0879 722330/20; 0880 541219/40 combined 7,000; 0881 531311/30; 0882 444140/20; 0883 424480/50 84,600 and 445230/20 6,400; 0884 441120/20; 0885 721199/40; 0886 337110/90; 0887 611620/40; 0888 238220/10; 0889 624410/40; 0891 541211/30; 0892 459110/20; 0893 624210/90; 0894 238910/10 21,000 and 561730/40 3,200; 0895 449210/40 21,000 under the one-license election; 0896 722511/20; 0898 459999/60; 0899 812199/40; 0900 541350/40; 0901 722320/20; 0902 811192/40; 0903 541330/30; 0904 624120/40; 0905 457110/20; 0906 238320/10.
   - The work **agrees**
6. Account references from the master extract: 0875 = 1500187 (812910/40); 0882 = 1300064 (Agee Hardware, the active account, not closed 1300012); 0884 = 1400152; 0890 = 1100093 (812111/40); 0897 = 1500021 (lines 811420/40 and 459130/20, not the closed 459510 line); 0901 = 1300211; 0905 = 1100038.
   - The work **agrees**
7. LATE = Y only for 26-0879 (began 10/1, received 11/6, 36 days), 26-0902 (began 9/28, received 11/18, 51 days) and 26-0905 (effective 10/15, received 11/20, 36 days).
   - The work **agrees**
8. LIC\_YEAR is 2027 for 26-0889 (begins 1/4/2027) and 26-0891 (begins 1/2/2027) and 2026 for all others. FEE is 0 with no receipt number on 26-0886, 26-0890 and 26-0893; the \$10 move fee on 26-0897 sits on line 1 only.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
