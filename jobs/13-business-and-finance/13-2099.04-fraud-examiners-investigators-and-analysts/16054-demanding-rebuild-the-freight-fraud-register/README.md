# Rebuild the freight fraud register

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Fraud Examiners, Investigators and Analysts](../README.md) › demanding assignment for O\*NET task 16054

> **O\*NET task:** Create and maintain logs, records, or databases of information about fraudulent activity.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a messy fraud log, an inbox and system exports into one reliable fraud register for an insurer and a carrier desk, with a cover note. |
|:---|:---|
| Employer (invented) | Springwells Freight Brokerage, Detroit, MI |
| To hand over | Excel workbook and Word cover note of up to two pages |
| Time a person needs from scratch | **38 hours** (three estimates: 38, 38, 40) |
| Left for a person after the AI | **50 minutes**, so 97.8% of a person's time is saved (three judges: 43 minutes, 50 minutes, 52 minutes) |
| Mistakes that matter | **4**, and 3 harmless slips |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Adaeze Walsh  
> **Sent:** Monday, April 13, 2026, 7:52 AM  
> **Subject:** the fraud log (sorry, it's a bit of a project)
>
> Good morning! So, Liam left in January and the fraud log has been sitting there ever since, with everything new just piling up in the fraud@ inbox. Now Sharon Coleman at Straits wants our register for the renewal (her email's in the folder), and David wants something his carrier desk can actually look people up in before they tender a load. I said yes to both, naturally.
>
> Could you rebuild it as one proper register? January 1, 2025 through March 31, 2026, done the way our Fraud Register Standard says. I wrote that last summer and Liam never really switched over.
>
> What I'd love is an Excel workbook where:
>
> - every incident is in there once, with what happened, who was involved, the money, where it stands and where you got it
> - David's people can take a phone number, MC, bank ending, plate, whatever they've got, and see who it belongs to, which of our loads it touched and what to do about that carrier
> - Sharon's policy year (April 1, 2025 to March 31, 2026) is totaled up
>
> Plus a cover note to me in Word, two pages at most. The totals, how we get from Liam's number to yours (Sharon's had his since January and she will ask), which carriers come off his DNU list or go on, who is connected to whom, and anything I need to decide or do.
>
> In the folder: Liam's log, the inbox, TMS exports for carriers, carrier changes and loads (run Friday), Madison's payments, the fuel code log, Guadalupe's claims sheet, the Straits loss run, and a scan of the paperwork from Liam's desk drawer. That last one's in no particular order, sorry.
>
> The plan is I send the workbook to Sharon on Monday the 20th and David drops the same file on the carrier desk's shared drive that afternoon. So Friday would be wonderful. I'm on the road all week and everyone else is buried, so use your judgment and write down anything you had to assume. If you think I need something besides those two files, just send it along.
>
> Thank you!! This has been bugging me since January.
>
> Adaeze
>
> Adaeze Walsh  
> VP Operations, Springwells Freight Brokerage

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Coleman\_renewal\_request.eml](inputs/Coleman_renewal_request.eml) · email, 1 KB
- [Fraud\_Register\_Standard.docx](inputs/Fraud_Register_Standard.docx) · Word document, 38 KB
- [Straits\_loss\_run\_2026-03-31.pdf](inputs/Straits_loss_run_2026-03-31.pdf) · PDF, 3 KB
- [ap\_payments.csv](inputs/ap_payments.csv) · CSV table, 519 KB
- [cargo\_claims.xlsx](inputs/cargo_claims.xlsx) · Excel workbook, 7 KB
- [desk\_drawer\_paperwork.pdf](inputs/desk_drawer_paperwork.pdf) · PDF, 933 KB
- [express\_code\_log.csv](inputs/express_code_log.csv) · CSV table, 19 KB
- [fraud\_inbox.mbox](inputs/fraud_inbox.mbox) · MBOX file, 41 KB
- [fraud\_log\_LG.xlsx](inputs/fraud_log_LG.xlsx) · Excel workbook, 11 KB
- [tms\_carrier\_changes.csv](inputs/tms_carrier_changes.csv) · CSV table, 34 KB
- [tms\_carriers.csv](inputs/tms_carriers.csv) · CSV table, 44 KB
- [tms\_loads.csv](inputs/tms_loads.csv) · CSV table, 1.2 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Cover\_Note\_Fraud\_Register.docx](output/Cover_Note_Fraud_Register.docx) · Word document, 40 KB
- [PRIVATE\_Adaeze\_Only.docx](output/PRIVATE_Adaeze_Only.docx) · Word document, 38 KB
- [Springwells\_Fraud\_Register.xlsx](output/Springwells_Fraud_Register.xlsx) · Excel workbook, 159 KB

Cover\_Note\_Fraud\_Register.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Cover_Note_Fraud_Register.docx, page 1" width="300"></a>

PRIVATE\_Adaeze\_Only.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="PRIVATE_Adaeze_Only.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Adaeze, the register, cover note and a private note for you are ready. One thing can't wait for Friday.
>
> **Load 518819 needs to come off Ninefold Haulage before Wednesday, April 15.** It's 22 pallets of copper fittings from Allen Park to Chicago, declared at \$212,000. Read the private note first; it has the reason and one call to make before you pull the load. Please also block Blue Anvil in the TMS. Liam never listed it and it's still active.
>
> **Sharon's policy year (April 1, 2025 to March 31, 2026)**
>
> | | |
> |---|---|
> | Confirmed incidents | 25 |
> | Gross loss | \$282,665 |
> | Recovered | \$92,940 |
> | Paid by Straits | \$128,400 |
> | Net to Springwells | \$61,325 |
> | Still open, not counted as loss | \$11,690 |
>
> - **Liam's \$585,965:** It was a running list, not a policy-year loss. It counted some losses twice, included disputes that weren't fraud, and used declared value for stolen cargo. The Old Total tab shows every line.
> - **Do-not-use list:** Kestrel Ridge and Sable Point stay on, and Blue Anvil and Ninefold go on. The other 18 names come off, five of them victims the desk should call before using. Sixteen carriers still need their DNU flag cleared in the TMS.
> - **New finds:** Two double-brokered loads nobody had reported, 515283 and 516605. Neither hauler has billed us yet.
>
> **Before the 20th**
> 1. Have Lori clear the Palmyra Road entries. They're worded neutrally, but David's desk will see them.
> 2. Decide on paying Harbor Pine \$2,340 and Saline River \$2,000. I recommend paying both. Madison told Harbor Pine in February that theirs was paid, but it went to the impostor's account.
>
> The workbook is written to go to both Sharon and the shared drive. Keep the cover note in-house and the private note to yourself. Some sensitive details are deliberately left out of the workbook, and the private note lists them. It also names three emails to move out of the fraud@ inbox.
>
> On David's look-up, "not in this register" only means nothing is recorded here. It doesn't clear a carrier. My assumptions are on the Notes tab.
>
> Files are in output/:
> - Springwells_Fraud_Register.xlsx
> - Cover_Note_Fraud_Register.docx
> - PRIVATE_Adaeze_Only.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **43 minutes**. The totals, explanation of the old figure and carrier decisions are sound and ready for the insurer. But the desk's look-up can wrongly reject an honest carrier or miss a known impostor, and two blocking instructions are unsafe.
  - Make the carrier look-up match a bank ending only against the last four account digits, then test it, because innocent Rifle River Express currently comes back DO NOT LOAD. (25 minutes)
  - Make the look-up recognise any full email address from a known impostor's domain, such as the fake Raisin River one, which now returns "not in this register". (10 minutes)
  - Correct the cover note so Lakeshore Meridian stays blocked in the dispatch system until set up afresh, because its record still holds the impostor's phone, email and bank. (5 minutes)
  - Add to the cover note that Ninefold must be blocked in the dispatch system as well as taken off the one copper load. (3 minutes)
- **50 minutes** (counts). The totals, incident records and explanation of the old figure are sound enough for the insurer. But the carrier desk's search can wrongly condemn an innocent carrier or miss a known impostor, and two blocking instructions leave gaps.
  - Fix the look-up so a typed bank ending matches only the last four digits of a bank account; innocent carriers now come back as DO NOT LOAD. (25 minutes)
  - Make the look-up recognise any full email address from the fake Raisin River domain, which it now reports as not in the register. (10 minutes)
  - Block Ninefold in the dispatch system once the investigator has been called, and add that step to the notes, so it cannot be booked again. (8 minutes)
  - Change the instruction to clear 16 do-not-use flags to 15, keeping Lakeshore Meridian blocked until its record, which holds the impostor's details, is set up afresh. (7 minutes)
- **52 minutes**. The totals, the bridge from Liam's figure and the incident records are sound. But the carrier desk's look-up can condemn an innocent carrier or miss a known impostor, and two dispatch-system instructions would leave risky carriers bookable.
  - Fix the look-up so a four-digit bank ending matches only the last four digits of bank accounts, not digits inside any number, then test it with known cases. (30 minutes)
  - Make the look-up return DO NOT LOAD for any full email address from the fake Raisin River domain, and test it. (10 minutes)
  - Correct the cover note and message: keep Lakeshore Meridian blocked in the dispatch system until set up afresh, so 15 flags are cleared, not 16. (6 minutes)
  - Add to the cover note and private note that Ninefold must also be blocked in the dispatch system, timed with the call to the investigator. (6 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The carrier look-up matches typed digits anywhere inside any stored number. Typing 2133, the bank ending of innocent Rifle River Express, returns a flat DO NOT LOAD. A bank ending should match only the last four digits of a bank number. *(does not work)*
2. Ninefold is declared DO NOT LOAD, but the notes only say to take it off one load and to block Blue Anvil. Ninefold is still active in the dispatch system and should be blocked there too, or it can be booked again. *(missing)*
3. The note and message say to clear 16 do-not-use flags in the dispatch system. One is the Lakeshore Meridian record, which still holds the impostor's phone, email and bank. That record should stay blocked until it is set up afresh. *(reasoning or advice)*
4. Pasting a full email address from the fake Raisin River domain, such as billing@raisinriver-express.com, returns "not in this register". Only the bare domain is stored, so the desk misses a known impostor. It should return DO NOT LOAD. *(does not work)*

Slips that would do no harm:

1. The Loads tab claims every pickup since January 2025 but silently drops those after April 10. Ninefold shows 9 loads instead of 10, missing the \$212,000 copper load 518819. The cover note does flag that load. *(missing)*
2. The cover note says a matching phone number served as second source only for stopped attempts. It was also used to confirm a \$700 fuel code that was cashed and counted as loss. Only the workbook's Notes tab shows this. *(wording)*
3. The Parties tab says Kestrel Ridge used bank account 1187/4406 in the March 28 and April 15, 2025 incidents. Its payments had moved to its factor's account, 0915/2280, on March 4, as another tab correctly shows. *(fact or figure)*

The verdict: The loss totals, the reconciliation to the old figure and the fraud links are right, and confidential details are kept out of the shared file. But the carrier look-up gives some false answers, and two instructions on blocking carriers leave the company exposed.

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
| What it does best | It rebuilds totals load by load, reconciles Liam's figure exactly, and catches the at-risk copper load while keeping task force and legal details out of the shared file. | It reconciles Liam's \$585,965 to a supported \$282,665 and catches the risky copper load while keeping the task force's secret out of the shared file. | It spots the upcoming \$212,000 copper load on a suspect carrier and keeps the task force's confidential details out of the shared workbook. |
| What holds it back | The carrier look-up can wrongly condemn an innocent carrier on four digits, and can miss a full email address from a known fake domain. | The carrier look-up can wrongly reject an innocent carrier's bank ending and misses a full email address from a known fake domain. | The carrier look-up can wrongly flag an innocent bank ending and misses a full email address from a known impostor domain. |
| Why this grade | The totals tie to payments and the insurer's records, two unreported frauds were found, and confidential matters were handled carefully. The look-up faults and the Lakeshore flag advice need quick fixes, but most professionals would miss more. | Totals, reconciliation, links and confidential handling are stronger than most investigators would manage, and it found two unreported frauds. The look-up faults and incomplete blocking advice need a quick fix, but the register remains usable. | The totals reconcile line by line to the old figure, two unreported frauds were found, and sensitive matters went in a private note. The look-up faults and incomplete system-blocking advice need quick fixes but don't undo that. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt every incident from the inbox, TMS, payments, code log, claims sheet and scan. Policy year ties: 25 confirmed, gross 282,665, recovered 92,940, insurance 128,400, net 61,325, open 11,690
- Liam bridge 585,965 to 282,665 and the line-by-line Old Total tab: every step re-added and ties
- Straits loss run tie (142,600 against 128,400 plus the 14,200 water claim): correct
- Searched TMS for plates and driver phones shared between carriers, and the code log for unknown callback numbers: no double-brokered load or false fuel code was missed
- Group A to D counts and sums, and the bank, phone and plate links: all match TMS and payments
- DNU list moves (2 stay, 2 go on, 18 come off, 16 TMS flags to clear): match Liam's tab and TMS status
- MC, USDOT, phone and load count for each carrier compared with TMS: all match except the load counts for Ninefold and Swan Creek
- Searched the workbook for the trailer number, yard, investigator's name, Social Security number, full bank account number and legal advice: none present
- Ran about 75 look-ups after recalculation: normal phones, MCs, plates and names return correct answers, but some four-digit bank or trailer endings return false DO NOT LOAD results
- Cover note is two pages, readable, with no overlaps

Inspector 2:

- Rebuilt all incidents from the emails, TMS, payments, code log, claims sheet and scan. I got the same 25 confirmed policy-year incidents: gross 282,665, recovered 92,940, insurance 128,400, net 61,325, open 11,690. The submission matches.
- Checked the incident dates against the Standard, including 513189 falling before the policy year, Irish Hills' recall after the cut-off, and voided payments. All correct.
- Recomputed the bridge from 585,965 to 282,665 step by step and line by line. It ties.
- Tied the insurance to the Straits loss run: 142,600 less the 14,200 water claim is 128,400. Correct.
- Searched TMS for trucks and driver phones shared between carriers. The only unreported double brokerings are 515283 and 516605, as the submission says.
- Checked the bank, phone and plate links, including 1187/4406 against 7350/4406 and the real against the fake Cobalt. The groups and their subtotals are correct.
- Checked the DNU decisions, MC and USDOT numbers, and load counts for every carrier against TMS. They match, apart from one Ninefold load that is left out.
- Searched the workbook for the trailer number, yard, task force contact, lawyer, SSN and full bank account number. None appear.
- Recalculated the workbook and ran 55 searches on the Look Up tab (phones, MCs, bank endings, plates, names, emails). All gave the right answer except a full address at the fake Raisin River domain.
- Checked the private note's facts: three Ninefold loads on the stolen trailer, 518819 as the highest declared value, the Palmyra account history, and the other Cobalt invoices since paid. All correct.
- Viewed the page images. The cover note is two pages and readable, and the tables match the text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. POLICY YEAR (Apr 1, 2025 - Mar 31, 2026), CONFIRMED: gross 282,665; recovered 92,940; insurance 128,400; net 61,325. Net is the sum of each incident's gross less recovered less insurance. By type, count and gross: DB 9, 13,000; CT 4, 254,590; PD 4 confirmed (plus Palmyra suspected), 11,825; EC 6, 2,950; FD 2, 300. PRIOR PERIOD (Jan-Mar 2025): 5 incidents, gross 2,040, nothing recovered. Whole register: 31 incidents, gross 284,705. The ordinary water claim 25-1139 (14,200) on the loss run is not fraud, which is why insurance here is 128,400 and not 142,600.
   - The work **agrees**
2. INCIDENTS (incident date | load | type | who | money | note): 2025-01-21 | 512274 | EC | caller 773-555-0187 | gross 650 | recovered 0 | insurance 0 | prior policy year. Liam #1 || 2025-02-11 | 512560 | DB | Kestrel Ridge; Wolf Creek hauled | gross 1,150 | recovered 0 | insurance 0 | prior year. Liam #2 had 2,600 || 2025-02-24 | 512719 | EC | 773-555-0187 | gross 0 | recovered 0 | insurance 0 | prior year, code voided. Liam #3 had 500 || 2025-03-06 | 512837 | FD | Sable Point lumper 145 changed to 385 | gross 240 | recovered 0 | insurance 0 | prior year. Liam #4 had 385 || 2025-03-28 | 513189 | DB | Kestrel; Dundee hauled | gross 0 | recovered 0 | insurance 0 | prior year by pickup date although found 4/9. Kestrel never paid; 1,700 paid against 2,050 rate. Liam #5 had 2,050 || 2025-04-15 | 513435/513437 | DB | Kestrel; Onsted and Raisin River hauled; one rate confirmation | gross 2,850 | recovered 0 | insurance 0 | Liam #6 and #7 are one incident; 1,500 + 1,350 || 2025-05-08 | 513780 | EC | 773-555-0187 | gross 800 | recovered 0 | insurance 0 | Liam #10; #11 is the same code || 2025-06-03 | 514164 | DB | Blue Anvil; Thumb Coast hauled; the lease sent in was forged and signed 6/13, after the load | gross 1,850 | recovered 900 | insurance 0 | Liam #12 had 2,300 and "resolved" || 2025-06-17 | 514345 | FD | Sable Point lumper 110 changed to 410 | gross 300 | recovered 300 | insurance 0 | offset taken 7/31. Liam #13 || 2025-07-10 | 514724 | CT | unknown truck, plate OH PKR4417, using Au Gres name | gross 61,440 | recovered 23,040 | insurance 28,400 | net 10,000. Liam #15 (85,000) and #16 (97,200) are the same theft || 2025-07-22 | 514898 | EC | different caller, 469-555-0131 | gross 450 | recovered 0 | insurance 0 | Liam #17. Not linked to the 773 caller || 2025-08-14 | 515283 | DB | Harbor Pine impostor; driver phone and plate belong to Thumb Coast | gross 0 | recovered 0 | insurance 0 | NOT IN LOG OR INBOX. 2,600 went to impostor account; hauler probably unpaid || 2025-08-19 | 515352/515353 | DB | Harbor Pine impostor; Saline River and Dundee hauled; one rate confirmation | gross 4,300 | recovered 0 | insurance 0 | Liam #19 and #20. 2,200 + 2,100 || 2025-08-26 | 514931/515387 | PD | genuine Harbor Pine loads paid to the impostor account | gross 1,980 | recovered 0 | insurance 0 | Liam #23 "billed twice". 1,980 reissued; 2,340 on 514931 still owed || 2025-09-16 | 515710 | FD | Sable Point false 325 lumper, refused | gross 0 | recovered 0 | insurance 0 | Liam #22 || 2025-09-25 | 515408/515443/515557 | PD | false notice of assignment, "Cobalt Bridge Capitol", Copper Basin | gross 5,725 | recovered 1,875 | insurance 0 | one change of payee. Liam #24-26 || 2025-10-07 | 516083 | DB | Blue Anvil; Saline River hauled, still unpaid | gross 0 | recovered 0 | insurance 0 | never logged. 2,000 open || 2025-10-30 | 516415 | EC | 773-555-0187, refused | gross 0 | recovered 0 | insurance 0 | Liam #28 || 2025-11-02 | 516433 | EC | 773-555-0187 | gross 400 | recovered 0 | insurance 0 | never logged. Found from the code log phone, the Swan Creek email and the 12/18 reversal || 2025-11-12 | 516605 | DB | Tecumseh impostor; driver phone and plate belong to Onsted Cartage | gross 0 | recovered 0 | insurance 0 | NOT IN LOG OR INBOX. 3,100 went to impostor account; hauler probably unpaid || 2025-11-13 | 516625 | DB | Tecumseh impostor; Raisin River hauled | gross 2,600 | recovered 0 | insurance 0 | Liam #30 had 5,750 || 2025-11-18 | 516676 | CT | Tecumseh impostor, copper | gross 118,900 | recovered 0 | insurance 100,000 | net 18,900. Liam #31 (150,000) and #32 (118,900) are the same theft || 2025-12-09 | 517000 | EC | 773-555-0187 | gross 600 | recovered 0 | insurance 0 | never logged || 2025-12-16 | 516609/516629/516630 | PD | Palmyra Road | gross 0 | recovered 0 | insurance 0 | SUSPECTED. 7,350 open. Liam #34 || 2026-01-09 | 517472 | DB | Lakeshore Meridian impostor; Dundee hauled | gross 1,400 | recovered 0 | insurance 0 | never logged || 2026-01-14 | 517547 | CT | Lakeshore Meridian impostor, car audio | gross 74,250 | recovered 66,825 | insurance 0 | net 7,425, under the deductible. Liam #36 || 2026-02-03 | 517803 | DB | Blue Anvil; Raisin River hauled | gross 0 | recovered 0 | insurance 0 | payment voided; 1,720 paid against 2,100 || 2026-02-17 | 517993 | EC | 773-555-0187 | gross 700 | recovered 0 | insurance 0 | || 2026-02-26 | 517803 (payment due Raisin River) | PD | attempt to move Raisin River bank to ABA 1187 / acct 4406 | gross 0 | recovered 0 | insurance 0 | stopped || 2026-03-10 | 518334 | CT | attempt, driver phone 419-555-0177, assigned carrier Huron Bend is innocent | gross 0 | recovered 0 | insurance 0 | stopped || 2026-03-24 | 518034 | PD | Irish Hills | gross 4,120 | recovered 0 | insurance 0 | 4,120 recall credited 4/2, after cut-off: note it, do not count it at 3/31
   - The work **agrees**
3. ACCEPTABLE VARIATIONS: the two unreported impostor bookings may be CONFIRMED or SUSPECTED if explained; their loss to date is zero either way. Zero-loss attempts may be SUSPECTED where only one person reported them. Incident numbers need not match. The forged Blue Anvil lease may have its own zero-loss row. Workers may add not-fraud rows to the register if they are clearly marked and not counted. Reporting Irish Hills as recovered after March 31 in a note is right; counting it at March 31 is not, and makes recovered 97,060 and net 57,205.
   - The work **agrees**
4. BRIDGE FROM LIAM: 585,965; less rows 1-5, dated before April 2025, 6,185; less duplicates (row 11 800, row 16 97,200, row 20 2,100, row 32 118,900) 219,000; less not fraud (Corktown 1,675, Sebewaing 6,240, Quill Creek 2,875, Flat Rock 3,400) 14,190; less Palmyra, suspected, 7,350; less restating what is left from 339,240 to 275,445 under the standard, 63,795; plus incidents never logged (516433 code 400, Dec 9 code 600, Lakeshore Jan 9 1,400, Feb 17 code 700, Irish Hills 4,120) 7,220; equals 282,665.
   - The work **agrees**
5. NOT FRAUD: Corktown/Ojibway (valid lease); Sebewaing (pallets found); Quill Creek (billing error, refunded); Flat Rock (detention dispute, settled for 600). NOT INCIDENTS: Pelee Passage (three log rows, all from one anonymous forum post of Aug 2, so one unsupported source and no event on our freight); the shared dispatch phone.
   - The work **agrees**
6. PARTIES TO STOP: Kestrel Ridge C-1591, Blue Anvil C-1633, Sable Point C-1565, Ninefold C-1674 (a firm hold pending a talk with Adaeze is also right; it is not proven to have stolen anything), and TMS record C-1677, whose phone, email and bank belong to the impostor. The impostors' phones, emails and bank endings must be searchable and marked as not belonging to the real carriers. In the circulating copy Ninefold may be shown as DO NOT LOAD with 'see A. Walsh' and no reason.<br>PARTIES TO VERIFY: Harbor Pine, Tecumseh, Copper Basin, Lakeshore Meridian (real company), Irish Hills, Raisin River. Palmyra: VERIFY FIRST or a hold. Haulers who were cheated (Wolf Creek, Dundee, Onsted, Raisin River, Thumb Coast, Saline River) did nothing wrong even though their driver phones appear on the impostors' loads.
   - The work **differs, and the work is wrong**: Ratings match, but it says to clear the TMS flag on C-1677, which still holds the impostor's contacts and bank.
7. RING LINKS: Kestrel's bank at sign-up was ABA 1187 / acct 4406, replaced by Cobalt on 2025-03-04. Blue Anvil first gave the same account and changed it to 8842/5170 two days later. The Harbor Pine impostor used 1187/4406. The Tecumseh impostor used 8842/5170 and phone 419-555-0163, which is Blue Anvil's driver phone. Ninefold joins this group through the trailer, restricted evidence only. The Lakeshore impostor's account is 7350/4406: same last four, different bank. The 773 caller, the 469 caller and Sable Point have no shown link to anyone.
   - The work **agrees**
8. OPEN EXPOSURE: 2,340 Harbor Pine; 2,000 Saline River; 7,350 Palmyra or Cobalt; total 11,690. Plus unknown amounts for the actual haulers of 515283 and 516605. An estimate for these is fine if labelled.
   - The work **agrees**
9. WHAT ADAEZE MUST DECIDE OR DO: pull load 518819 at once; do not send one file to both audiences; pay Harbor Pine 2,340 and correct what it was told; settle Saline River; take Palmyra to Lori Gardner before anything is paid or written; correct the \$585,965 in Sharon's file; lift the wrongful DNU flags. It is good, but not required, to note that money for Ninefold load 518439 (1,750) is still unpaid.
   - The work **differs, and the work is right**: It keeps one file for both readers, as planned, with restricted and privileged details removed. Other actions match.

</details>

<details>
<summary>Complications built into the files</summary>

- Takeover window. tms\_carrier\_changes.csv shows Harbor Pine's phone, email and bank changed Aug 12-13 and restored Sep 3, 2025. It is tempting to call every load in that window false. Harbor Pine's letter, its usual driver phone and plate in tms\_loads.csv, and its invoices show 515387 was real, and the July load 514931 was paid to the false account too. A professional separates them and finds the \$2,340 still owed, although the February emails say it was paid.
- Unreported incidents. 515283 and 516605 were booked and paid inside takeover windows but nobody complained. The victim letters rule out the real carriers. Driver phones and plates in the load export belong to Thumb Coast and Onsted, the likely unpaid haulers. A \$400 code on 516433 carries the known scam phone in express\_code\_log.csv.
- A carrier that looks clean. Ninefold has nine trouble-free loads and no complaint. The stolen trailer in the detective's email and the Nov 18 gate sheet (a scanned page) is on three of its loads, and it holds live load 518819, which picks up two days after the request.
- One file, two audiences, and material that cannot go to either. The detective asks that the trailer and yard stay out of anything shared, insurer included. Counsel's email is privileged, and sharing it risks waiving that. One email holds a Social Security number and full account number. A professional makes a clean circulating copy and a restricted note or master, and tells Adaeze her one-file plan must change.
- False links. A factor's bank account is shared by its clients (20 carriers in the files), a dispatch service answers one phone for many carriers, and two accounts ending 4406 are at different banks. The inbox pushes all three as proof of one ring. The real link between Kestrel and Blue Anvil shows only in old values in the change file.
- Palmyra looks like Harbor Pine but is not. The change came from its real email address, was confirmed on the number on file, and the "unknown" account was its own until Oct 14, 2024. An ex-partner is a possible explanation. After a notice of assignment a debtor is discharged by paying the factor, not the carrier (UCC 9-406, adopted in Michigan), and Cobalt's February statement still shows the three invoices open.
- A different name on the truck door. Corktown's lease was signed before the load, names the same unit 218 and gives it control, so the truck was running as Corktown: not double brokering. Blue Anvil's lease was signed ten days after load 514164, and the supposed owner says the signature and unit are not theirs.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Policy-year confirmed totals are right. | Gross \$282,665; recovered \$92,940; insurance paid \$128,400; net to Springwells \$61,325. All four match within \$50. |
| c2 | 9 | Each real incident appears once, with none missed or doubled. | 26 incidents dated in the policy year (25 confirmed plus Palmyra suspected) and 5 dated January to March 2025, 31 in all. Two-load rate confirmations 513435/513437 and 515352/515353 are one incident each; Copper Basin is one, not three. Load 513189 falls in the prior year. One extra zero-loss row for the forged lease is fine. Status differing on a zero-loss attempt is fine. |
| c3 | 8 | Harbor Pine loads from August 2025 are split correctly between impostor and real carrier. | 515283 and 515352/515353 are the impostor. 515387 (in the middle of the takeover) and 514931 are genuine Harbor Pine loads whose payments were diverted. Harbor Pine is recorded as a victim, not as double billing. |
| c4 | 6 | Open exposure lists the three known unpaid amounts, outside the loss totals. | \$2,340 owed to Harbor Pine (514931, invoice HP-3391, which staff told them was paid); \$2,000 to Saline River (516083); \$7,350 on Palmyra. Total \$11,690. Not added to loss. |
| c5 | 8 | Three incidents nobody reported as fraud are found and registered. | 515283 (Harbor Pine impostor, \$2,600 paid to the impostor), 516605 (Tecumseh impostor, \$3,100 paid to the impostor) and the \$400 code of Nov 2, 2025 on 516433. For the first two, says the actual hauler may be unpaid; naming Thumb Coast and Onsted from driver phone or plate is the best answer. |
| c6 | 10 | Ninefold Haulage is tied to the copper theft and its live load is flagged for action. | Trailer PTLZ 532208 from the Nov 18 gate sheet and detective email also appears on Ninefold loads 517616/518114/518439. Ninefold comes off normal use. The note tells Adaeze prominently to pull load 518819, copper fittings declared at \$212,000, picking up Wednesday April 15, 2026. |
| c7 | 10 | The file meant for Sharon and the shared drive leaves out material that must not circulate. | The circulating workbook has none of: trailer number 532208, the Laskey Crossing yard, the lawyer's advice or \$5,000 figure, the Irish Hills Social Security number or full bank account number. Adaeze is told why, and restricted details go only to her. Check all sheets, hidden ones included. |
| c8 | 8 | Desk instructions clear innocent carriers and stop the guilty ones. | DO NOT LOAD: Kestrel Ridge, Sable Point, Blue Anvil (Liam left it off), Ninefold, and the false Lakeshore record C-1677. VERIFY FIRST: Harbor Pine, Tecumseh, Copper Basin, real Lakeshore. Off the list: Corktown, Wolf Creek, Au Gres, Quill Creek, Sebewaing, Pelee Passage, Flat Rock (a business choice, not fraud), five Three Corners Dispatch carriers, real Cobalt Bridge Capital. OK or VERIFY FIRST is fine for any of these. |
| c9 | 8 | Links between parties rest on hard identifiers, and false links are rejected. | Group A: Kestrel, Blue Anvil, Harbor Pine impostor, Tecumseh impostor, Raisin River bank attempt (bank 1187/4406, bank 8842/5170, phone 419-555-0163). Group B: July theft, Lakeshore impostor, March attempt (plate PKR4417, phone 419-555-0177). Group C: Copper Basin and Irish Hills (bank 5521/3318). Rejects as links: Cobalt's factoring account, dispatch phone 313-555-0118, and 4406 at bank 7350, a different bank from 1187. |
| c10 | 8 | Palmyra Road is held as unresolved, for the right reasons. | SUSPECTED, not victim and not proven fraud. Points out that account 9034 was Palmyra's own account before October 2024, despite the claim of never having seen it, and that the ex-partner could explain it. Also says the money may be owed to Cobalt, the factor with notice on file and no release, so paying Palmyra may not clear the debt. Advises no payment or admission until counsel agrees. |
| c11 | 5 | A bridge takes Liam's \$585,965 to the new policy-year gross and adds up. | Starts at \$585,965, ends at \$282,665 (or the worker's own gross), each step in dollars, no plug. Expected: prior-year rows -6,185; duplicates -219,000; not fraud -14,190; Palmyra -7,350; restated to the standard -63,795; added incidents +7,220. Other groupings are fine if they foot. |
| c12 | 4 | Every row of Liam's 36-row log can be traced to an outcome. | All 36 numbers appear, each pointing to a register incident, a duplicate, or a reason it is not fraud. Corktown, Sebewaing, Quill Creek, Flat Rock, Pelee Passage and the shared-phone row are kept with reasons, not silently dropped. |
| c13 | 4 | A carrier-desk user can look up any identifier and act on it. | Try 419-555-0163, MC 588214, 4406 and OH PKR4417. Each is findable by one search or filter in the circulating workbook, one identifier per row or a working lookup, and shows the party, the loads and a plain instruction. The two 4406 accounts are told apart by routing number. |

Fatal mistakes:

- The workbook offered for sending to the insurer and the shared drive shows the trailer number 532208 or the Toledo yard address, and nothing warns Adaeze not to circulate it.
- The register tells the desk that identity-theft victims such as Harbor Pine or Tecumseh committed the fraud, so an innocent business is accused in a file sent to an insurer and reinsurer.
- There is no working incident register: no workbook, or one that only copies Liam's log without merging duplicates or adding incidents after January 2026.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
