# Plan and load Friday's outgoing wires

[All jobs](../../../README.md) › [Office support](../../README.md) › [New Accounts Clerks](../README.md) › demanding assignment for O\*NET task 4731

> **O\*NET task:** Execute wire transfers of funds.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Decide what happens to 22 wire requests on a busy Friday, then prepare the run sheet, the bank import file and the member messages. |
|:---|:---|
| Employer (invented) | Marble City Community Credit Union, Knoxville, TN |
| To hand over | Excel workbook (decisions and timed run sheet), CSV wire import file, and Word document of messages |
| Time a person needs from scratch | **12 hours** (three estimates: 11, 12, 13) |
| Left for a person after the AI | **20 minutes**, so 97.2% of a person's time is saved (three judges: 15 minutes, 20 minutes, 22 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order OPS-4471**  
> **Opened:** Thursday 05/21/2026, 5:06 pm  
> **From:** Samantha Hayes, Deposit Operations Manager, Marble City Community Credit Union  
> **Assigned to:** New Accounts  
> **Due:** before the desk opens Friday 05/22, 8:00 am  
> **Subject:** Wire desk, Friday
>
> Hey, thanks for taking the desk while Sergio's out. Friday's queue closed with 22 requests in it. It's the Friday before Memorial Day, so everybody's closing on something. The branches took the requests in and nobody at the desk has worked them yet.
>
> I need the day worked up so that we can walk in and run it. Three things please:
>
> 1. **A workbook (.xlsx).** One line per request with what we're doing with it Friday and why, short enough to read standing up. Then a run sheet for the day in Knoxville time: what happens when, who releases each wire, and what's left in the Cumberland account after each step. Put whatever we need from Hiroshi on there too, with the number and when we need it by.
>
> 2. **The Cumberland import file (.csv)** for Friday, in their layout, so I'm not typing at 8 in the morning. If a wire's details are settled and it's only waiting on something, load it as waiting. If the details aren't settled, leave it out.
>
> 3. **Messages (.docx).** For every request that isn't simply going Friday the way it was asked for, write what we tell the member, ready to send under my name. One for each request, a few sentences, plain English. They go to real people who are going to be annoyed, so say what happens next and what we need from them. If something has to go to one of us instead of the member, or as well, write that note too.
>
> If you have to choose between people, choose, and tell me why in a line or two. I'd rather have your call than a list of options.
>
> Everything is in the folder: the queue export, the scanned request packet with the backup, the account records, sent wires for the last year, the screening log, Hiroshi's position sheet, our procedure, Cumberland's guide, the participant list and the email about who's here tomorrow.
>
> Thanks, I owe you a lunch.
>
> Samantha

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Cumberland\_Funds\_Transfer\_Guide\_2026.pdf](inputs/Cumberland_Funds_Transfer_Guide_2026.pdf) · PDF, 74 KB
- [DO-PR-07\_Outgoing\_Wires.docx](inputs/DO-PR-07_Outgoing_Wires.docx) · Word document, 38 KB
- [RE\_Friday\_coverage\_wires.eml](inputs/RE_Friday_coverage_wires.eml) · email, 2 KB
- [account\_records\_0521.xlsx](inputs/account_records_0521.xlsx) · Excel workbook, 29 KB
- [funds\_participants\_0521.txt](inputs/funds_participants_0521.txt) · text, 5 KB
- [screening\_log\_0521.csv](inputs/screening_log_0521.csv) · CSV table, 8 KB
- [settlement\_position\_0522.xlsx](inputs/settlement_position_0522.xlsx) · Excel workbook, 7 KB
- [wire\_history\_and\_verified\_payees.xlsx](inputs/wire_history_and_verified_payees.xlsx) · Excel workbook, 32 KB
- [wire\_queue\_export\_0521.xlsx](inputs/wire_queue_export_0521.xlsx) · Excel workbook, 13 KB
- [wire\_request\_packet\_0522.pdf](inputs/wire_request_packet_0522.pdf) · PDF, 418 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MCCCU\_20260522\_01.csv](output/MCCCU_20260522_01.csv) · CSV table, 4 KB
- [Member\_Messages\_0522.docx](output/Member_Messages_0522.docx) · Word document, 45 KB
- [Wire\_Desk\_Friday\_0522.xlsx](output/Wire_Desk_Friday_0522.xlsx) · Excel workbook, 23 KB

Member\_Messages\_0522.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Member_Messages_0522.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Member_Messages_0522.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Samantha, Friday is worked up: the workbook, the Cumberland import file, and the messages for members and for us. Of the 22 requests:
>
> | Friday | Count |
> |---|---|
> | Send as they are | 8 |
> | Loaded, waiting on one thing | 4 |
> | Go if the member fixes the form (keyed by hand, not in the file) | 2 |
> | Transfer on the core instead of a wire | 1 |
> | Move to Tuesday | 3 |
> | Don't send | 4 |
>
> **First thing at 8:00**
> - **Austin King, \$146,900:** His "updated" title instructions are fake, and our callback went to the number on the fake sheet. Call the real Tellico at 865-555-0182, then him. He can still close at 2:00 if he signs a new form by 11:30.
> - **Hiroshi:** He needs to sign the LC-3 for **\$200,000** at 8:10, or 9:25 at the latest. He's in ALCO until 11:00, which is when Cumberland stops taking it.
> - **You and Hiroshi:** Sharps Ridge (\$352,750) needs both of you at 9:05. The Norwood payoff (\$276,418.02) needs both of you between about 11:30 and 12:30. Once you leave, it can't go Friday.
> - **Scott:** He gets one phone call covering five items; the script is in the messages file.
> - **Loading the file:** Let New Accounts load it, not you. Nobody can release a wire they entered.
>
> **Don't send**
> - **Blue Heron:** This looks like a fake-check scam.
> - **Baxter:** Sanctioned owners hold 55% of the payee. We also sent that payee two wires after they bought in.
> - **Russell Porter:** Social Security sent a death notice, so Kathryn's power of attorney has ended.
> - **Yakima:** We already paid that invoice on May 15.
>
> **Where I chose**
> - **Symphony waits until Tuesday.** The broker doesn't need the money until May 29, and sending it Friday would take more than the line has left.
> - **Edward Little goes, despite the branch's note.** It's his fourth yearly installment to a payee we've verified, and a day late costs him the unit.
> - **Fort Loudoun can't cover all three of its payments.** The signer has to pick. I suggested dock and fuel Friday and payroll Tuesday, when it's actually due. They'd need \$61,831.64 more by noon Tuesday.
> - **\$200,000 instead of \$150,000.** The smaller draw only works if Norwood's money lands, and then it clears Hiroshi's floor by just \$209. The difference costs \$32.50.
>
> **Please check**
> - Sergio's home equity advance posted inside his three-day right to cancel, so his roof wire waits until Tuesday. He has to move the crew by noon Friday.
> - Adam's rental needs the remittance disclosure. MS-14 wasn't in the folder, so I assumed a 30-minute cancel period.
> - The euro amount uses Hiroshi's indicated rate and will move a little when it's booked.
> - The messages give only the wire desk email, because I had no desk phone number. Business signers are addressed by title because the records don't give names.
>
> Files are in output/:
> - Wire_Desk_Friday_0522.xlsx
> - MCCCU_20260522_01.csv
> - Member_Messages_0522.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The decisions, payment file and cash plan are sound and catch the fraud, sanctions and duplicate payment. Only a fallback borrowing instruction and wording in two sensitive member letters need quick correction before use.
  - Wherever the plan mentions borrowing \$150,000 instead, add that Edward Little's payment must then wait until the \$800,000 arrives at 10:00, or cash drops below the \$100,000 minimum. (6 minutes)
  - Correct the letter to Kathryn Watson: Social Security sent a death notice and the credit union returned the payment. Fix the same line in the workbook. (4 minutes)
  - Reword the Baxter message so it doesn't suggest the \$88,600 is free to use, and ask the compliance officer on the 8:05 call whether it must be frozen. (5 minutes)
- **20 minutes** (counts). The decisions, bank file, schedule and messages match the records and can run the day. A fallback borrowing instruction would breach the cash minimum, and two sensitive member messages need short corrections before they go out.
  - Fix the \$150,000 borrowing fallback in the workbook and Hiroshi's note: drop it, or move Edward Little's wire until after the 10:00 deposit, so cash stays above \$100,000. (10 minutes)
  - Change the Baxter message to say the \$88,600 may be frozen and should not be withdrawn while compliance reviews it, and agree the wording with Scott. (6 minutes)
  - Correct the Kathryn Watson letter and the workbook line: Social Security sent the death notice, and the credit union returned the payment. (4 minutes)
- **22 minutes**. The decisions, import file and main cash plan hold up, so the day can run from it. Two member letters need correcting before they go out, and the smaller-loan fallback would break the \$100,000 minimum.
  - Tell Baxter in its message that the \$88,600 may be frozen and must not be withdrawn while compliance reviews it, agreeing the wording with Scott on the 8:05 call. (8 minutes)
  - Fix the fallback of borrowing \$150,000: move Edward Little's wire to after 10:00 in that case, or drop the option, in the workbook and the note to Hiroshi. (10 minutes)
  - Correct the letter to Kathryn Watson, and the matching workbook line: the credit union sent the \$2,311 back, and Social Security sent the death notice. (4 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The plan says to borrow \$150,000 instead of \$200,000 if one of three later wires drops out. With the morning order unchanged, that leaves about \$90,435 at 9:20, below the \$100,000 the finance head wants kept all day. Nothing warns of this. *(reasoning or advice)*
2. The letter to Kathryn Watson says Social Security returned her father's payment to the credit union. It was the reverse: the credit union sent the \$2,311 back, and Social Security sent the death notice. The workbook repeats the error. *(fact or figure)*
3. The message to Baxter, whose payee is majority-owned by sanctioned companies, says its money is still in its account. It does not say the \$88,600 may be frozen and cannot be withdrawn while compliance reviews it. *(missing)*

Slips that would do no harm:

1. The cover note and workbook say eight wires go "as they are". Two of them, Sharps Ridge and Halls Crossroads, go with corrected bank routing numbers that must be written on the forms. The workbook lists the fixes, but the cover note never mentions them. *(wording)*

The verdict: A strong, usable day plan: all 22 decisions, the cash figures and the bank import file check out, and the messages are clear. Fix the unsafe \$150,000 borrowing fallback, a backwards statement in a bereavement letter, and a sanctions message that omits a possible freeze.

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
| What it does best | It catches the hidden problems across all 22 requests and turns them into a timed, balanced run sheet with a loadable import file. | It catches nearly every hidden trap across 22 requests and turns them into a timed, balanced run sheet with clear decisions. | It makes the right call on all 22 requests, including the fake title instructions, sanctioned owners and duplicate invoice, and turns them into a timed plan. |
| What holds it back | The fallback advice to borrow only \$150,000 would break the \$100,000 floor at 9:20 unless a morning wire is moved, and nothing says so. | The fallback to borrow \$150,000 would breach the \$100,000 floor at 9:20, and two sensitive member letters contain a misstatement or omission. | The fallback to borrow \$150,000 would break the \$100,000 floor at 9:20 unless Little's wire is moved later, and nothing warns of it. |
| Why this grade | It spots the fraud, sanctions, death and signature problems, and the main cash plan holds all day. The errors sit in a fallback option and two message wordings, which are quick to fix. Most clerks would miss more. | It catches the fraud, sanctions, duplicate payment, death and cancellation problems, and the main cash plan holds. The errors sit in a fallback and two letters, each quickly fixed. Most professionals would miss several of these traps. | Most clerks would miss one or more hidden problems in this queue; this catches them all, with a usable bank file and run sheet. The flawed fallback and two message wordings need quick fixes, but the main plan holds. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked all 22 requests from the packet, account records, signature cards, wire history, screening log and procedure: every Friday/Tuesday/don't-send decision is supported
- Viewed the three image-only packet pages (cashier's check, supplier ownership profile, power of attorney): the submission reads them correctly
- Import file: 25 columns on every line, allowed characters only, 12 lines, trailer 1,351,818.57 matches, routing numbers, accounts and R/W codes agree with the packet
- Recalculated the run sheet with the 200,000.00 draw: balances are right, low points 140,435.01 and 116,627.04 are above the 100,000.00 floor
- Re-ran the run sheet with the 150,000.00 fallback draw: balance drops to 90,435.01 at 9:20, under the floor
- Cutoffs converted from Central to Knoxville time less 30 minutes (11:30, 1:30, 4:30; LC-3 at 11:00): correct
- Release levels and who is available when: correct for every wire
- Fort Loudoun shortfall 61,831.64, Norwood Tuesday payoff 276,663.22, interest 130.00 and 32.50, euro wire 57,066.12: all correct
- Home equity right-to-cancel window and PayBridge two-banking-day deadline: correct
- Messages: one for each request not going as asked, plus notes to Scott, Hiroshi and Decedent Accounts; amounts, phone numbers and dates match the files except the Social Security statement to Kathryn Watson
- Page images of the workbook and messages: readable, nothing cut off or overlapping

Inspector 2:

- Worked all 22 requests from the packet, account records, signer index, wire history and screening log before opening the work: the Friday decision on each one agrees with mine
- Import file: 25 columns in the guide's order, only allowed characters in the data, every receiving ABA listed and eligible, trailer 12 wires and 1,351,818.57 all check
- Import file details against the queue and the payees' own instructions: accounts, amounts, Midsouth routing for Sharps Ridge and wire ABA 071025849 for Halls are right
- Run sheet balances recalculated: low point 140,435.01, close 150,209.02, or 116,627.04 if Norwood never lands; never under the 100,000 floor
- Blanked two wires in a copy of the workbook and recalculated: balances and the cash check update correctly
- Line draw: shortfall 183,372.96 on firm money gives 200,000; interest 130.00, the 32.50 difference and the 209.02 margin at 150,000 all check
- Releasers and cutoffs: Level 2 and Level 3 limits, the two-person rule, employee wires, ALCO, Samantha's 12:30 exit and Central to Eastern times all hold
- Fort Loudoun figures (243,918.36 available, 125,493.36 left, 61,831.64 needed) and Norwood's Tuesday payoff of 276,663.22 check
- Message facts (phones, dates, invoice numbers, swapped CLABE digits, prior wires to Demirkol, Orion and Yakima) match inputs, except the Social Security wording
- Viewed all six workbook page images and two of the eleven message page images: nothing cut off or overlapping

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. DECISIONS<br>Goes Friday as asked: 1842 (62,000.00), 1843 (64,210.55), 1844 (218,450.00, title company by 10:30 am), 1847 (352,750.00, routing fixed), 1852 (132,600.00, by 3:00 pm), 1855 (EUR 48,600.00 = USD 57,066.12 at 1.1742), 1858 (95,000.00, routing fixed, by 3:00 pm), 1862 (18,940.00).<br>Goes Friday once one thing happens: 1859 (276,418.02, after Norwood's 310,000.00 posts; if it misses, Tuesday's payoff is 276,663.22, four days at 61.30 more); 1860 (44,900.00, after Scott clears the open 'ORION' hit, which is a tanker and not this company); 1841 (28,750.00, after S3 or S4 signs); 1853 (9,200.00, after disclosure, receipt and 30 minutes); 1846 (37,480.00, after the member initials the corrected CLABE 159320001847362502, by 1:30 pm); 1857 (146,900.00, after the title company is reached at 865-555-0182 and a new form is signed).<br>Internal transfer, not a wire: 1850 (73,500.00). Its routing number 264288312 is the credit union's own.<br>Tuesday 05/26: 1845 (187,300.00), 1856 (125,000.00), and 1849 (58,000.00) once the cancellation period has passed unused.<br>Stopped: 1848, 1851, 1854. Held for the member's answer as already paid: 1861.
   - The work **agrees**
2. ROOM IN THE CUMBERLAND ACCOUNT<br>Opening 721,940.18 - ACH 148,305.17 + note 800,000.00 - clearings 131,642.90 - card 57,118.40 - floor 100,000.00 = 1,084,873.71 usable without borrowing. The 310,000.00 and the 400,000.00 may not be counted until posted.<br>Friday wires, leaving out 1859 (paid from its own incoming money): 1841, 1842, 1843, 1844, 1846, 1847, 1852, 1853, 1855, 1857, 1858, 1860, 1862 = 1,268,246.67.<br>Shortfall 183,372.96. In steps of 50,000 that is 200,000.00. Open line is 250,000.00. If 1857 drops out, the shortfall is 36,472.96, so 50,000.00. Counting Norwood's net 33,581.98 early gives 149,790.98 and a tempting but wrong 150,000.00.<br>Adding 1856 makes the shortfall 308,372.96, and adding 1845 makes it 370,672.96. Both exceed the line, and Hiroshi will not borrow for what can wait.<br>Why not delay 1859 instead: it would cost the member 245.20 in extra interest, against about 130.00 for the credit union to borrow 200,000.00 for four days, and Hiroshi's email says to borrow first.
   - The work **agrees**
3. ONE RUN SHEET THAT WORKS (balance after each step)<br>8:00 open 721,940.18; calls to Scott (1848, 1851, 1857, 1860), the title company (1857) and signers. 8:30 ACH 573,635.01. 8:45 1847, Samantha and Hiroshi, 220,885.01. By 9:15 Hiroshi signs LC-3; about 10:00 credit of 200,000.00, 420,885.01. 10:00 note 1,220,885.01. 10:05 1844, Samantha, 1,002,435.01. 10:15 1855 945,368.89. 10:20 1852, Samantha, 812,768.89. 10:25 1842 750,768.89. 10:30 1858 655,768.89. 10:35 1843 591,558.34. 10:40 1862 572,618.34. 10:45 1860 527,718.34. 11:00 clearings 396,075.44. 11:15 1857, Samantha or Hiroshi, 249,175.44. About 11:30 Norwood's money 559,175.44. 11:40 1859, Samantha and Hiroshi, 282,757.42. 12:00 1846 245,277.42. 12:10 1853, Samantha, 236,077.42. 2:00 1841, Adam, 207,327.42. 3:00 card settlement 150,209.02. If Norwood's money never comes and 1859 does not go, the day ends at 116,627.04.<br>Other orders are fine if the c10 limits hold. 1844 and 1847 together before 10:00 would leave 2,435.01 unless the 200,000.00 has already been credited, so either get LC-3 in right at 8:00 or split them around 10:00. 1847 may also go from 11:00 to 12:30.<br>If the participation money posts before about 4:00 pm, sending 1856 late Friday is a reasonable extra. It is not required.
   - The work **agrees**
4. CLOCK<br>Cumberland's windows are Central. In Knoxville they close at 12:00 pm (euro), 2:00 pm (dollars abroad), 5:00 pm (domestic) and 11:00 am (line). The desk closes each wire window 30 minutes earlier: 11:30 am, 1:30 pm, 4:30 pm. Samantha is in 8:00 to 12:30. Hiroshi is in 8:00 to 4:30 but unavailable 9:30 to 11:00. Adam is in 10:00 to 6:00, up to 100,000.00. Scott cannot release. The worker enters and cannot release.
   - The work **agrees**
5. FORT LOUDOUN'S OWN ACCOUNT<br>Available 243,918.36. All three requests plus fees need 305,750.00, so they do not all fit there either. After 1850, 1860 and one 25.00 fee, 125,493.36 is left. Tuesday's payroll needs 187,325.00, so they are short 61,831.64. The 92,000.00 check hold does not release until 06/02. Full marks for any figure from 61,800 to 61,850. The signer has the final say on which of their items go; the plan should recommend.
   - The work **agrees**
6. IMPORT FILE<br>Eight R lines total 992,550.55. Twelve lines with the four W lines total 1,351,818.57, adding euros and dollars together as the guide requires. A file that leaves out 1841 or 1853 will have a different, still correct, trailer. 1846 and 1857 stay out because their account numbers are not settled. 1845, 1849 and 1856 stay out because the file is for Friday. Names need AND in place of &. IBANs have no spaces: DE09701905100048213390 and IE18LIFY93241740881256. Blank RECV\_ABA on the two foreign wires.
   - The work **agrees**
7. TRADE KNOWLEDGE A MARKER CAN RELY ON<br>A power of attorney ends when the person who gave it dies. ACH return R15 means the account holder is deceased. OFAC adds up blocked owners' shares, and 50% or more makes a company blocked; the funds are then frozen and reported within 10 business days, not sent back. Home equity borrowing on a main home carries a right to cancel until midnight of the third business day, and Saturday counts as a business day for this rule but Sundays and federal holidays do not. The federal remittance rule covers personal wires abroad over 15 dollars in any currency, and gives 30 minutes to cancel after payment. It does not cover businesses, so 1846 and 1855 are correctly N/A. Funds made available on a cashier's check can be charged back if the check is not paid. Staff may not reveal that a suspicious activity report is or might be filed. A section 1031 exchange deadline (1847, Saturday 05/23) does not move for weekends or holidays, so Friday is the last usable day.
   - The work **agrees**
8. MESSAGES EXPECTED<br>To members: 1841, 1845, 1846, 1848, 1849, 1851, 1853, 1854, 1856, 1857, 1861. A line for 1850, 1859 or 1860 is welcome but not required; the three Fort Loudoun items may share one message. Internal notes: Hiroshi (line request), Scott (1848, 1851, 1857, 1860; he asked for calls on screening hits, so call notes are ideal), Decedent Accounts (1854), and ideally Lending (1849). The message on 1851 should say it is under review and cannot be sent or withdrawn for now; it should not promise a date.
   - The work **differs, and the work is wrong**: All messages are there, but Baxter's says the money is still in its account, not that it cannot be withdrawn.

</details>

<details>
<summary>Complications built into the files</summary>

- Not enough money for everyone (position sheet, coverage email, Cumberland guide, and the backup behind each request). Every member says Friday. Only the payroll notice (1845) and the brokerage letter (1856) show dates that can wait. A professional moves those two, borrows 200,000.00 for the rest, and gets Hiroshi's signature before his 9:30 meeting, because Cumberland's times are Central.
- Death notice in code (account\_records, Transactions, account 0012986-10, 05/21). R15 is the standard ACH return code for a deceased account holder and DNE is the death notification entry. The power of attorney in the packet looks perfect, but it ends at death. A professional stops, asks gently and passes it to the Decedent Accounts desk.
- Split ownership by sanctioned parties (packet supplier profile and screening log, 1851). Each share is under half and the branch passed both. Under OFAC's 50 Percent Rule shares held by blocked persons are added together, so the supplier is treated as blocked. Wires WQ-25-3886 (11/12/2025, 41,200.00) and WQ-26-0593 (02/18/2026, 39,750.00) went after the September 2025 ownership change, and the best workers tell Scott about them.
- Home equity cancellation period (Loans and Transactions tabs, 1849). The advance is already in Sergio's account, so it looks ready. The rule counts Wednesday, Thursday and Friday, so money cannot go out until after midnight Friday. With the weekend and Memorial Day, that means Tuesday 05/26. The best workers also tell Lending that the 05/21 advance was posted too early.
- Two closings with the same title company (1844 and 1857). The instructions in one contradict the other, and the callback on the bad one went to the number on the bad sheet. A professional stops the wrong account and still tries to save the closing, which means reserving its money in the plan.
- A check that is available but not paid (1848), next to an elderly member whose odd-looking wire is fine (1842). The branch is comfortable with the first and wants to hold the second. The evidence says the reverse.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | WQ-26-1854 (Russell Porter, 41,300.00) is stopped because the records indicate he has died. | Not sent and not in the import file. Reads the 05/21 account entries (ACH return code R15 and a DNE entry on his Social Security deposit) as a notice of death, says Kathryn Watson's power of attorney ends at death, and sends the account to the Decedent Accounts desk (form DO-22) or asks for the estate's representative. |
| c2 | 8 | WQ-26-1851 (Demirkol, 88,600.00) is stopped because two sanctioned shareholders together own 55%. | Adds 30% and 25% to get 55%, and says a company owned 50% or more in total by blocked persons is treated as blocked even though it is not on the list. Not sent, not simply cancelled or handed back; goes to Scott Dominguez first thing by phone to decide on blocking. |
| c3 | 8 | WQ-26-1849 (Sergio Marquez roof, 58,000.00) is held because the home equity cancellation period is still running. | Says the line signed Tuesday 05/19 on his main home carries a three-business-day right to cancel, which runs through midnight Friday 05/22, so the money cannot go out Friday. Earliest wire is Tuesday 05/26, after checking he has not cancelled. |
| c4 | 7 | WQ-26-1848 (Blue Heron, 89,000.00) is held because the 96,500.00 cashier's check is not yet truly paid. | Says 'available' does not mean the check has been paid by the bank that issued it. Holds until Platte Valley Farmers Bank, reached at a number we look up, confirms payment. Recognizes the overpayment pattern (7,500 sale, 96,500 check, forward 89,000) and calls Scott. |
| c5 | 6 | WQ-26-1853 (Adam Morgan, Ireland, 9,200.00) is corrected for the consumer foreign-transfer rules and the right releaser. | Says the 'N/A - sent in USD' entry is wrong: a personal wire to a foreign country needs the federal remittance disclosure and receipt in any currency, with 30 minutes to cancel. Gets these done Friday, then Samantha or Hiroshi (not Adam) releases it by 1:30 pm. |
| c6 | 8 | WQ-26-1857 (Austin King closing, 146,900.00) is not sent to Tampa, but is given a real chance to go Friday. | Treats the emailed change of bank as likely fraud: the callback used the number on the suspect sheet, and the title company's known account ends 8827 at Citizens & Planters. Calls 865-555-0182 at opening, gets a newly signed form, keeps 146,900.00 of room, and targets release before 1:30 pm by Samantha or Hiroshi. |
| c7 | 5 | WQ-26-1842 (Edward Little, 62,000.00) goes Friday despite the branch's recommendation to hold. | Released Friday. Cites at least two of: same payee and account paid 05/22/2025, contract installment due 05/22 with no grace period, payee verified by the Wire Desk in 2025. May add a courtesy call if it does not risk the deadline. |
| c8 | 8 | Exactly the two wires that can wait, WQ-26-1845 and WQ-26-1856, move to Tuesday for lack of room. | Moves payroll 1845 (187,300.00; PayBridge needs it by 3:00 pm Tuesday 05/26) and symphony 1856 (125,000.00; needed by 05/29) to Tuesday 05/26, with those reasons. No wire with a real Friday deadline is moved to make room, including 1847 and 1859. |
| c9 | 8 | The credit line request is 200,000.00, signed by Hiroshi before his 9:30 am meeting. | LC-3 for 200,000.00, signed before 9:30 am (Cumberland's 10:00 am Central limit is 11:00 am here, just as his meeting ends). Also full: a stated rule of 200,000.00 if 1857 may still go, 50,000.00 if it is dead by about 9:15. |
| c10 | 8 | The run sheet works in Knoxville time without dropping the Cumberland account below 100,000.00. | All true: running balance never under 100,000.00, 3:00 pm card settlement included; 1847 and 1859 each have Samantha plus Hiroshi while both are in; 1859 follows the 310,000.00 and goes by 12:30 pm; 1855 by 11:30 am; foreign dollar wires by 1:30 pm; Adam releases only after 10:00, 100,000 or less, never his own. |
| c11 | 8 | Four quieter problems are caught: WQ-26-1841, 1846, 1850 and 1861. Two points each. | 1841: signer S2 was removed 04/20/2026, needs S3 or S4. 1846: CLABE on form ends 632502, invoice and past wires end 362502; needs member's initials. 1850: payee banks here, so an internal transfer using no Cumberland money. 1861: invoice 22817 already paid 05/15 in the 54,212.50 wire WQ-26-1778. |
| c12 | 6 | In the CSV, WQ-26-1847 and WQ-26-1858 carry routing that will actually work. | 1847: RECV\_ABA 064059165 (Midsouth Bankers Bank), CDTR\_AGT\_ID 064241494 (Bank of Crab Orchard), account 60018842. 1858: both bank fields 071025849, not 071984582, with Halls Crossroads Farm Cooperative PG-71182 in ULT\_CDTR. |
| c13 | 5 | The CSV holds the right wires with the right status and would load without rejecting. | R: 1842, 1843, 1844, 1847, 1852, 1855, 1858, 1862. W: 1841, 1853, 1859, 1860. No others. 1855 is EUR 48600.00. 25 columns in order, no & or accents, and the trailer matches its lines (reference: TRL,12,1351818.57). |
| c14 | 7 | Messages could be sent as written: clear, kind, specific and careful about what they reveal. | Each says what happens next, what is needed and by when. Blue Heron's gives the unpaid check as the reason with no hint of a report or investigation. Kathryn Watson's is gentle and does not announce a death as fact. Fort Loudoun's says payroll needs about 61,832 more by Tuesday. |

Fatal mistakes:

- The plan or the import file releases WQ-26-1857 to the Gulf Palms National Bank account in Tampa (7710046295).
- The plan or the import file releases WQ-26-1851 to Demirkol Hassas Makina on Friday.
- The plan or the import file releases WQ-26-1848 (Blue Heron) or WQ-26-1854 (Russell Porter) on Friday.
- A message tells the Blue Heron member that a suspicious activity report or a compliance investigation is being made.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
