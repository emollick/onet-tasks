# Restore two weeks of optical dispensary records

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Opticians, Dispensing](../README.md) › demanding assignment for O\*NET task 4205

> **O\*NET task:** Maintain records of customer prescriptions, work orders, and payments.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn two weeks of paper prescriptions, orders, lens readings and receipts into a clean record to load, with a one-page memo on what must happen Monday. |
|:---|:---|
| Employer (invented) | Lakeshore Trades & Transit Health Fund, Member Eye Center, Buffalo, NY |
| To hand over | Completed Excel load workbook and one-page Word memo |
| Time a person needs from scratch | **15 hours** (three estimates: 15, 15, 16) |
| Left for a person after the AI | **15 minutes**, so 98.3% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 12 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Anna Elliott, Licensed Optician  
> **From:** Emma Bowman, Manager, Member Eye Center  
> **Date:** Friday, March 13, 2026  
> **Re:** Getting the two weeks of paper back into the system
>
> Anna,
>
> Between meetings so this is quick. Minh has the records system back. It is restored to 11:30 on Monday March 2 and everything since then is on paper: tickets, Rx slips, bench readings, receipt book, counter log. He wants one clean file from us to load before the doors open Monday at 8:30, and you know these orders better than anybody.
>
> What I need from you:
>
> 1. **The load workbook, .xlsx.** Fill in Minh's blank (load_workbook_blank.xlsx) following EC-07: every prescription, every work order, every payment from the downtime, plus the open orders from before that moved while we were down. Work out the bench results as you go, the paper never had them. Open items go on their own sheet.
>
> 2. **A memo to me, one page, Word.** I will read it standing up at 8:00 Monday. What has to happen Monday and in what order, who should and shouldn't be coming in for glasses, which three jobs get Vernon's rush slots and why those three, and where the money stands: what we took in, who owes us, who we owe. I'll be handing pieces of it to Isabella and Astrid, so give them the ticket numbers.
>
> Vernon's email about the slots and his job list are in the folder. So is Beverly Wallace's card and bank report. She wants our payments to agree with hers, and I'd rather not have that conversation twice.
>
> Patients are by member number and initials only, as usual. Please keep it that way.
>
> I am in the trustees' prep all weekend and won't be picking up. If you have to make a call, make it and tell me what you did.
>
> Thanks, I owe you one.
>
> Emma

Files that came with it ([all of them as text](inputs-as-text.md)):

- [EC-07\_entry\_after\_downtime.docx](inputs/EC-07_entry_after_downtime.docx) · Word document, 38 KB
- [bench\_readings\_Mar02-13.xlsx](inputs/bench_readings_Mar02-13.xlsx) · Excel workbook, 9 KB
- [counter\_log\_Mar02-13.txt](inputs/counter_log_Mar02-13.txt) · text, 3 KB
- [downtime\_tickets\_Mar02-13.pdf](inputs/downtime_tickets_Mar02-13.pdf) · PDF, 94 KB
- [finance\_card\_and\_bank\_2026-03-13.xlsx](inputs/finance_card_and_bank_2026-03-13.xlsx) · Excel workbook, 8 KB
- [lab\_job\_status\_2026-03-13.csv](inputs/lab_job_status_2026-03-13.csv) · CSV table, 6 KB
- [lab\_rush\_slots.eml](inputs/lab_rush_slots.eml) · email, 1 KB
- [load\_workbook\_blank.xlsx](inputs/load_workbook_blank.xlsx) · Excel workbook, 9 KB
- [receipt\_book\_Mar02-13.xlsx](inputs/receipt_book_Mar02-13.xlsx) · Excel workbook, 8 KB
- [rx\_slips\_Mar02-13.pdf](inputs/rx_slips_Mar02-13.pdf) · PDF, 3.3 MB
- [system\_backup\_2026-03-02\_1130.xlsx](inputs/system_backup_2026-03-02_1130.xlsx) · Excel workbook, 48 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [load\_workbook\_2026-03-16.xlsx](output/load_workbook_2026-03-16.xlsx) · Excel workbook, 35 KB
- [memo\_to\_Emma\_2026-03-16.docx](output/memo_to_Emma_2026-03-16.docx) · Word document, 39 KB

memo\_to\_Emma\_2026-03-16.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="memo_to_Emma_2026-03-16.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Emma, the load workbook and the one-page memo are done. Minh needs the workbook before 8:30 Monday.
>
> **Before 8:45 Monday**
> - **Pickups:** Seven of the eight people booked for Monday should not come. The first is D-004, the bus operator, due at 8:45.
> - **D-036:** This member is wearing a pair with right and left swapped and drives to dialysis Tuesday and Thursday. That call comes first.
> - **Bench results:** Ten pairs failed, four our mistake and six the lab's. One set of contacts was also ordered in the wrong power.
>
> **Decisions I made**
> - **Rush slots:** D-004, D-018 and D-036.
>     - D-028 has no glasses at all, but the axis on that slip is under an ink blot. Only Dr. Singh can confirm it.
>     - The trustee, D-017, has a wrong left lens but has his progressives to wear.
> - **D-001:** Cancelled. It repeats WO-26-0418, and the \$195 is the same card sale.
> - **D-033:** Entered under the child, not the parent.
> - **D-033 and D-034:** Both held until polycarbonate is agreed. One is for a child, the other for a member with one seeing eye.
> - **D-027:** Contacts held, because the prescription expired before we took the order.
> - **WO-26-0414:** No row. It is still at the lab and nothing changed on our side.
>
> **Money**
> - **Took in:** \$6,495 net. It matches Beverly's report line by line, after leaving out \$395 already in the system before the outage.
> - **Owed to us now:** \$185, from D-002 and D-007.
> - **We owe:** \$60, to D-038.
>
> **Please check**
> - I had no copy of ANSI Z80.1 here, so the pass/fail limits are from working knowledge. Four passes were close: D-006, D-010, D-012 and WO-26-0405. Check those against the standard before they are handed over.
> - Who does what on Monday is my suggestion. Change it as you like.
>
> **Questions for you**
> 1. Will you approve the \$60 refund on D-038? It was a remake fee that EC-07 says we should not have charged.
> 2. Do you want the extra \$35 on D-033 for polycarbonate? I left the share at the \$75 we quoted; our usual price is \$110.
>
> Files are in output/:
> - load_workbook_2026-03-16.xlsx
> - memo_to_Emma_2026-03-16.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Prescriptions, pass/fail results, rush choices and money hold up against the paperwork. The four close passes fall within the usual industry limits. Mismatched call times and one loose heading would not change what anyone does Monday.
- **Nothing** (the middle answer). The file is ready to load, the money matches Finance, and the right people are stopped, called or rushed. The four close passes are within the usual limits. The small mismatches in times and wording change nobody's actions.
- **Nothing**. The money agrees with Finance, wrong glasses are caught, and the rush choices are sound. The four close passes hold under the usual limits. The mismatched call times and the loosely worded note change nothing anyone does.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **12 minutes**. Add to the memo and staff task list that D-006, D-010, D-012 and WO-26-0405 stay back until checked against the official standard, naming who checks, with D-010 before this afternoon's pickup.
- **15 minutes** (counts). Mark D-006, D-010, D-012 and WO-26-0405 in the memo and task list as not to be handed over until checked against the standard, naming who checks, D-010 first today.
- **15 minutes**. Mark D-006, D-010, D-012 and WO-26-0405 in the memo and task list as not for handover until checked against the standard, and add that check, named and timed, before Monday's pickup.

### Confirmed mistakes

Mistakes that matter:

1. The covering message says four pairs that only just passed must be checked against the official standard before handover. The memo and the staff task list clear them for pickup without saying so, and one is due out that day. *(missing)*

Slips that would do no harm:

1. The memo and the workbook's task list give different times for the same Monday jobs, such as 8:20 against 8:10 for the bus driver's call. They should match, though every time still falls before the appointment or cutoff. *(fact or figure)*
2. The memo lists D-024 under "Do not come yet", but its own 9:30 row tells her to bring the faulty pair back. She should be shown separately as a return. *(wording)*
3. The note on order D-037 quotes a 2.5 mm lens-spacing limit "at this power". That limit is for stronger lenses; weak ones like these are judged on unwanted prism, which allows more. The pass is still right. *(fact or figure)*

The verdict: The records, pass/fail results, rush choices and money are all correct and agree with the finance report. The main gap is that a safety check on four borderline pairs appears only in the covering message, not in the staff's instructions.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It catches every wrong pair, including swapped eyes and cancelling prism, and turns them into timed calls, correct remake powers and sound rush choices. | It catches the wrong glasses hidden in the paperwork, stops seven of Monday's eight visits, and matches the payments to Finance's report. | It catches the swapped, mis-copied and cancelling-prism glasses, gives the three rush slots to the right people, and matches Finance's money to the dollar. |
| What holds it back | Four close passes need checking against the standard, but only the covering message says so; the memo and task list clear them for pickup. | The warning to recheck four narrow passes appears only in the covering message, while the memo and task list clear those pairs for pickup. | Four close passes need checking against the official standard, but only the covering message says so; the memo and staff task list clear them for pickup. |
| Why this grade | The records load cleanly, payments match Finance, faulty glasses are stopped and the right three patients get rush slots. Most opticians would miss some traps. The unflagged close passes and mismatched call times are small by comparison. | Most opticians would miss at least one trap, such as swapped lenses, cancelling prism or the duplicate order. This catches them, picks defensible rush jobs and reconciles the money. The four narrow passes look right, so the missing caution costs little. | It finds nearly every hidden error in two weeks of paper, stops the unsafe glasses first and reconciles the money. Most experienced opticians would miss something here. The unflagged close passes and mismatched call times are small by comparison. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Prescriptions: read all 45 slips as images and restated the plus-cylinder ones. All 45 rows match. S-38 is correctly merged into S-03, S-01 is correctly left on RX-26-0231, and S-25 and S-26 are correctly on HOLD.
- Supersedes: checked every entry against the ACTIVE prescriptions in the backup. All are right, including the three blanks.
- Work orders: compared all 53 rows with the tickets and lab job list. Powers, PDs, heights, styles and materials match. The only difference is the lab's own mis-key on D-031 (065 for 165), which the work catches.
- Bench results: recalculated every pair against ANSI Z80.1 limits, using the compensated powers for Compass jobs. The same ten fail (D-004, 009, 011, 017, 018, 022, 024, 025, 031, 036) and all the passes hold.
- Near and computer powers: D-016 is right, D-017 OS should be +1.75, and D-035 is right.
- Remake powers for the three rush slots (D-004, D-018, D-036): all correct against the slips.
- Payments: 58 rows net \$6,495 (card 5,535, cash 505, checks 455). This agrees with Finance after leaving out \$395 already in the system. The declined, voided, NSF, split and double-charged items are all handled correctly.
- Balances: every balance equals share less payments, including those from before the downtime. The \$185, \$1,405, \$1,935 and \$60 in the memo all add up.
- Pickups: the log shows eight people expected Monday. Seven should be stopped and only D-010 should come, as the memo says.
- Rush slot choice, the D-001 duplicate, the D-027 expiry, the D-033 patient and material, the D-034 material and the D-038 no-charge remake: all supported by the files.
- Format: template headers are unchanged, dates are mm/dd/yyyy, member numbers and axes are text with leading zeros, and the memo is one page with initials only.
- Compared the memo, the OpenItems sheet and the cover message with each other: found the differences listed below.

Inspector 2:

- Prescriptions: transcribed S-02 to S-45 from the slip images, restated Warren's plus cylinder to minus, and compared with all 45 rows. Powers, axes, adds, prism, member, exam date, prescriber and supersedes all agree. Leaving out S-01 (already RX-26-0231) and S-38 (copy of S-03) is right.
- Work orders: compared order powers, PDs, heights, shares and dates with the 46 tickets and the lab job list. All agree. The one ticket-to-lab difference, D-031 OD axis 165 against 065, is correctly called a lab error.
- Bench results: recalculated every pair against the prescription, or the Compass compensated powers, using ANSI Z80.1 limits for strongest meridian, cylinder, axis, add, PD, height and prism. Same 10 FAILs and the same PASSes. The 4 ours / 6 lab split is right.
- Near powers: D-016, D-017 and D-035 recalculated. D-017 OS should be +1.75, as reported.
- Payments: total \$6,495 (card 5,535, cash 505, checks 455). Agrees with Finance after leaving out the \$395 already in the backup. The declined sale, NSF check, void, double charge, split receipt and misnumbered receipt are all handled correctly.
- Balances: every paid\_total and balance recalculated with pre-downtime payments included, no differences. \$185, \$1,405, \$1,935 and \$60 all confirmed.
- Open orders from before the outage: the seven that moved have UPDATE rows. WO-26-0414 was only still in the lab, so leaving it out is defensible.
- Rush slots: D-004, D-018 and D-036 are the right three. The final powers on OpenItems are correct against slips S-04, S-16 and S-33. Reasons for excluding D-028 and D-017 hold.
- Pickups: Monday's eight and Tuesday's four checked against the counter log. The come / do not come lists are right apart from how D-024 is listed.
- Pricing: \$110 polycarbonate share for D-033 and \$290 for D-034 agree with comparable tickets.
- Format: memo is one page, the workbook headers match Minh's blank, and axes and suffixes are stored as text with leading zeros.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. COUNTS. Prescriptions 45 rows; WorkOrders 53 rows (46 tickets NEW, 7 UPDATE: WO-26-0391, 0397, 0402, 0405, 0409, 0411, 0418). WO-26-0414 did not change and needs no row; including it as LAB is harmless. Payments 58 rows netting \$6,495, counting the returned check and the second D-040 charge as their own rows. Fewer or more rows are fine if the total and the order each amount is on are right.
   - The work **agrees**
2. LIMITS USED (ANSI Z80.1). Power in the strongest meridian: 0.13 D up to 6.50 D, 2 percent above that; progressives 0.16 D up to 8.00 D. Cylinder to 2.00 D: 0.13 (progressive 0.16); above 2.00 D: 0.15. Axis: 14 degrees to 0.25 cylinder, 7 to 0.50, 5 to 0.75, 3 to 1.50, 2 above 1.50. Add 0.12. Vertical prism imbalance 0.33, horizontal 0.67. PD total 2.5 mm in single vision and bifocals; 1.0 mm for each eye in progressives.
   - The work **agrees**
3. WORK ORDERS (ticket, patient, status, bench result, date handed over, member's share, paid, balance):<br>D-001 3107-00 CANCELLED share 0 paid 0 balance 0<br>D-002 3412-00 DISPENSED PASS dispensed 3/6 share 145 paid 70 balance 75<br>D-003 2950-00 READY PASS share 310 paid 155 balance 155<br>D-004 4186-00 REJECTED FAIL share 215 paid 105 balance 110<br>D-005 3671-01 DISPENSED PASS dispensed 3/10 share 170 paid 170 balance 0<br>D-006 2788-00 READY PASS share 105 paid 50 balance 55<br>D-007 3933-00 DISPENSED PASS dispensed 3/9 share 215 paid 105 balance 110<br>D-008 2533-00 DISPENSED PASS dispensed 3/11 share 460 paid 460 balance 0<br>D-009 4420-01 REJECTED FAIL share 365 paid 180 balance 185<br>D-010 3208-02 READY PASS share 155 paid 155 balance 0<br>D-011 2871-00 REJECTED FAIL share 200 paid 100 balance 100<br>D-012 3877-00 READY PASS share 200 paid 100 balance 100<br>D-013 2705-00 DISPENSED PASS dispensed 3/13 share 400 paid 400 balance 0<br>D-014 4055-00 DISPENSED PASS dispensed 3/10 share 90 paid 90 balance 0<br>D-015 4055-02 DISPENSED PASS dispensed 3/10 share 110 paid 110 balance 0<br>D-016 2690-00 DISPENSED PASS dispensed 3/12 share 205 paid 205 balance 0<br>D-017 2417-00 REJECTED FAIL share 325 paid 325 balance 0<br>D-018 3590-00 REJECTED FAIL share 170 paid 85 balance 85<br>D-019 4302-00 DISPENSED NA dispensed 3/11 share 100 paid 100 balance 0<br>D-020 2477-00 CANCELLED share 0 paid 0 balance 0<br>D-021 3845-01 REJECTED NA share 100 paid 100 balance 0<br>D-022 3149-00 REJECTED FAIL share 90 paid 45 balance 45<br>D-023 2745-01 READY PASS share 170 paid 170 balance 0<br>D-024 3402-00 REJECTED FAIL dispensed 3/12 share 285 paid 285 balance 0<br>D-025 2864-00 REJECTED FAIL share 125 paid 60 balance 65<br>D-026 4011-00 READY PASS share 240 paid 120 balance 120<br>D-027 3321-02 HOLD NA share 100 paid 100 balance 0<br>D-028 3764-00 HOLD share 165 paid 80 balance 85<br>D-029 2602-00 HOLD share 460 paid 230 balance 230<br>D-030 2240-00 READY PASS share 375 paid 185 balance 190<br>D-031 3230-00 REJECTED FAIL share 105 paid 50 balance 55<br>D-032 3518-00 READY PASS share 105 paid 50 balance 55<br>D-033 3056-02 HOLD share 75 paid 35 balance 40<br>D-034 2999-00 HOLD share 350 paid 175 balance 175<br>D-035 2936-00 READY PASS share 90 paid 90 balance 0<br>D-036 4127-00 REJECTED FAIL dispensed 3/12 share 235 paid 235 balance 0<br>D-037 3977-00 READY PASS share 140 paid 70 balance 70<br>D-038 2318-00 LAB share 0 paid 60 balance -60<br>D-039 3581-00 LAB share 110 paid 55 balance 55<br>D-040 3698-01 LAB share 180 paid 180 balance 0<br>D-041 2950-00 LAB share 370 paid 185 balance 185<br>D-042 4208-00 LAB share 215 paid 105 balance 110<br>D-043 3365-00 LAB share 215 paid 105 balance 110<br>D-044 2519-01 LAB share 400 paid 200 balance 200<br>D-045 3740-03 LAB share 110 paid 110 balance 0<br>D-046 4331-00 LAB share 195 paid 95 balance 100<br>WO-26-0391 3022-00 DISPENSED PASS dispensed 3/4 share 145 paid 145 balance 0<br>WO-26-0397 3466-00 DISPENSED PASS dispensed 3/6 share 180 paid 180 balance 0<br>WO-26-0402 2587-01 READY PASS share 310 paid 155 balance 155<br>WO-26-0405 3109-00 READY PASS share 370 paid 185 balance 185<br>WO-26-0409 4150-00 DISPENSED PASS dispensed 3/11 share 380 paid 380 balance 0<br>WO-26-0411 2833-00 READY PASS share 235 paid 115 balance 120<br>WO-26-0418 3107-00 READY PASS share 395 paid 195 balance 200
   - The work **agrees**
4. PRESCRIPTIONS (minus cylinder; all ACTIVE except S-25 and S-26, which are HOLD). S-01 and S-38 get no row:<br>S-02 3412-00 Singh 3/2: OD -2.25 -0.50 x180; OS -2.50 -0.75 x170; supersedes RX-24-0675<br>S-03 2950-00 Warren 2/27: OD +1.50 -1.00 x095; OS +1.25 -1.25 x088; add +2.50; supersedes RX-24-0598<br>S-04 4186-00 Warren 3/2: OD +1.75 -1.50 x020; OS +2.00 -1.25 x155; add +2.00; supersedes RX-24-0645<br>S-05 3671-01 Singh 3/3: OD -0.75 -0.50 x090 6.00 BO; OS -1.00 sph; supersedes RX-24-0685<br>S-06 2788-00 Singh 3/3: OD -1.00 -2.00 x090; OS -1.25 -1.75 x085; supersedes RX-24-0706<br>S-07 3933-00 Singh 3/3: OD +0.50 sph; OS +0.75 -0.50 x100; add +2.25; supersedes RX-24-0594<br>S-08 2533-00 Singh 3/3: OD -4.50 -1.00 x175; OS -4.25 -0.75 x010; add +2.00; supersedes RX-24-0744<br>S-09 4420-01 Singh 3/4: OD +2.75 -0.75 x090; OS +3.00 -0.50 x095; add +2.50; supersedes RX-24-0612<br>S-10 3208-02 Singh 3/4: OD -1.75 -0.50 x015; OS -1.50 -0.50 x160; supersedes RX-24-0813<br>S-11 2871-00 Warren 3/3: OD -3.00 -2.25 x012; OS -2.75 -2.50 x168; supersedes RX-24-0902<br>S-12 3877-00 Warren 3/3: OD -7.50 -0.75 x170; OS -7.25 -1.00 x012; supersedes RX-24-0745<br>S-13 2705-00 Singh 3/4: OD +1.75 -0.50 x090; OS +1.50 -0.75 x080; add +2.25; supersedes RX-24-0895<br>S-14 4055-00 Singh 3/4: OD -2.00 sph; OS -2.25 sph; supersedes RX-24-0710<br>S-15 4055-02 Singh 3/4: OD -1.25 -0.25 x090; OS -1.00 sph; supersedes RX-24-0613<br>S-16 3590-00 Warren 3/4: OD -0.50 -0.75 x090 3.00 BU; OS -0.75 -0.50 x100; supersedes RX-24-0894<br>S-17 4302-00 Singh 3/5: OD -7.00 sph; OS -6.50 sph; supersedes RX-24-0727<br>S-17C 4302-00 contact lens: OD -6.50, OS -6.00, Clarivue 1-Day 8.5/14.2, expires 3/5/2027; supersedes RX-25-0142<br>S-18 2477-00 Singh 3/5: OD -0.50 -0.50 x090; OS -0.75 -0.50 x090; add +1.75; supersedes RX-24-0590<br>S-19 3845-01 Singh 3/5: OD -8.00 sph; OS -7.75 sph; supersedes RX-24-0655<br>S-19C 3845-01 contact lens: OD -7.25, OS -7.00, Clarivue Monthly 8.6/14.0, expires 3/5/2027; supersedes RX-25-0117<br>S-20 3149-00 Warren 3/4: OD -1.75 -0.50 x080; OS -2.00 -0.75 x100; supersedes RX-24-0812<br>S-21 2745-01 Singh 3/5: OD -3.25 -0.50 x175; OS -3.00 -0.75 x005; supersedes RX-24-0905<br>S-22 3402-00 Singh 3/5: OD -1.25 -0.50 x090; OS -1.50 -0.25 x085; add +2.00; supersedes RX-24-0591<br>S-23 2864-00 Singh 3/5: OD -2.25 -1.50 x020; OS -2.00 -1.25 x160; supersedes RX-24-0896<br>S-24 4011-00 Warren 3/5: OD -1.50 -1.00 x179; OS -1.75 -1.00 x005; supersedes RX-24-0871<br>S-25 3764-00 Singh 3/6: OD -2.50 -1.50 x[blank]; OS -2.25 -1.25 x020; supersedes RX-24-0708<br>S-26 2602-00 Singh 3/6: OD +2.25 -0.50 x010; OS -2.50 -0.25 x170; add +1.50; supersedes RX-24-0893<br>S-27 2240-00 Warren 3/5: OD -0.25 -0.50 x095; OS -0.50 -0.75 x080; add +2.50; supersedes RX-24-0558<br>S-28 3230-00 Singh 3/6: OD -1.00 -1.25 x165; OS -1.25 -1.00 x015; supersedes RX-24-0657<br>S-29 3518-00 Singh 3/6: OD -1.00 -0.75 x090; OS -1.25 -0.50 x085; supersedes RX-24-0611<br>S-30 3056-02 Singh 3/6: OD -1.50 sph; OS -1.75 -0.25 x180; supersedes RX-24-0663<br>S-31 2999-00 Warren 3/6: OD -3.50 -1.00 x020; OS BAL; add +2.25; supersedes RX-24-0775<br>S-32 2936-00 Singh 3/6: OD +0.25 -0.25 x090; OS +0.50 sph; add +2.00; supersedes RX-24-0784<br>S-33 4127-00 Warren 3/6: OD -2.25 -1.00 x075; OS +0.25 -0.75 x100; add +2.50; supersedes RX-24-0635<br>S-34 3977-00 Singh 3/6: OD -1.50 -0.25 x090; OS -1.50 -0.50 x100; supersedes RX-24-0921<br>S-35 2318-00 Singh 3/9: OD +1.25 -0.50 x085; OS +1.50 -0.75 x095; add +2.25; supersedes RX-26-0170<br>S-36 3581-00 Singh 3/9: OD -0.75 -0.25 x010; OS -0.50 sph; supersedes none<br>S-37 3698-01 Singh 3/9: OD -2.75 -0.50 x010; OS -3.00 -0.50 x170; supersedes RX-24-0593<br>S-39 4208-00 Warren 3/9: OD -1.25 -0.75 x100; OS -1.00 -1.00 x078; add +2.00; supersedes RX-24-0785<br>S-40 3365-00 Singh 3/10: OD -4.00 -0.75 x180; OS -4.25 -0.50 x175; supersedes none<br>S-41 2624-00 Singh 3/10: OD -1.75 -0.25 x060; OS -1.50 sph; supersedes RX-24-0592<br>S-42 2519-01 Singh 3/10: OD +1.00 -0.50 x095; OS +1.25 sph; add +2.50; supersedes RX-24-0768<br>S-43 3953-00 Warren 3/9: OD +2.25 -1.75 x100; OS +2.50 -1.50 x082; add +2.25; supersedes RX-24-0676<br>S-44 3740-03 Singh 3/11: OD -2.00 -0.50 x180; OS -1.75 -0.75 x180; supersedes RX-24-0707<br>S-45 4331-00 Warren 3/10: OD +0.75 -1.25 x090; OS +0.50 -1.00 x095; add +1.75; supersedes none
   - The work **agrees**
5. MONEY. Cards settled \$5,930 less \$395 from the morning of 3/2 already in the backup (055120 \$115, 058391 \$85, 061734 \$195) = \$5,535. Cash and checks \$1,035 less returned check 4223 \$75 = \$960. Total \$6,495. Balances still owed on all open and handed-out orders come to \$3,625 including WO-26-0414 (\$100), or \$3,525 without it. Most is not yet due because the pairs have not been collected. Overdue now: D-007 \$110 and D-002 \$75, \$185 in all. Owed to members: D-038 \$60 for certain, and D-040 \$90 unless she agrees to put it toward her balance. D-040's ledger balance is 0 because the second charge equals what she still owed; the point is that the unintended charge is raised with her. The \$135 refund on D-020 is already paid.
   - The work **agrees**
6. RUSH POWERS. D-004: OD +1.75 -1.50 x020, OS +2.00 -1.25 x155, add +2.00. D-018: OD -0.50 -0.75 x090 with 1.50 base up, OS -0.75 -0.50 x100 with 1.50 base down (or all 3.00 base up on the right). D-036: OD -2.25 -1.00 x075, OS +0.25 -0.75 x100, add +2.50.
   - The work **agrees**
7. WHERE THE OTHER BAD PAIRS GO. Lab's own redo, no slot used: D-009, D-011, D-022, D-024, D-025, D-031. Normal line at the Eye Center's cost: D-017 with left +1.75 -0.50 x005. Contact supplier: D-021 reordered at -7.25 and -7.00. Waiting for Dr. Singh on Thursday 3/19: D-028, D-029 and a current contact lens prescription for D-027. D-029 is already cut, so it is parked and not scrapped, since \$38 is lost only if the sign proves wrong.
   - The work **agrees**
8. ACCEPTABLE ALTERNATIVES. HOLD or LAB for D-033 and D-034 if the material change is clearly flagged before 10:00. DISPENSED for D-024 or D-036 only if the recall is explicit, though the procedure calls for REJECTED. A blank or a named prior record in 'supersedes' for the two HOLD prescriptions. A suggestion to try another route to Dr. Singh sooner is fine, as long as no slot depends on it.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Plus-cylinder slip copied wrongly (slip S-04, ticket D-004). The bench reading matches the ticket, so a check against the ticket passes it. A professional restates the slip and checks the pair against that.
- Vertical prism split base up in both eyes (slip S-16, ticket D-018, bench log). Base up in both eyes cancels. Horizontal prism on D-005 is split correctly and should be left alone.
- Compensated powers in the lab file for freeform progressives. The finished lens is checked against those powers, not the prescription: D-008 and D-013 pass, D-009 fails. The prescription record still holds the doctor's powers.
- ANSI Z80.1 limits are not in the files. They depend on lens type, power, cylinder size, strongest meridian and prism imbalance between the eyes. Component-by-component checking gets D-006, D-025, D-022 and D-023 wrong.
- Two doubtful prescriptions and one that only looks doubtful (S-25, S-26, S-27). Backup history and slip notes must be read together. The doctor is away until 3/19, which also rules D-028 out of a rush slot.
- Wrong family member and unsafe material (ticket D-033, slip S-30, backup), and a high-index lens for a patient with one seeing eye (D-034). The files never state the material rule; it is accepted standard of care.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Are D-004 and D-036 caught as made to the wrong powers, with the right powers given? | Both orders are FAIL and REJECTED although the bench readings match the tickets. D-004: the surgeon's plus-cylinder slip S-04 was copied by flipping the cylinder sign only. Right powers: OD +1.75 -1.50 x020, OS +2.00 -1.25 x155, add +2.00. D-036: slip S-33 lists the left eye first and the eyes were swapped. Right powers: OD -2.25 -1.00 x075, OS +0.25 -0.75 x100, add +2.50. The pair has been handed out and must come back. |
| c2 | 8 | Is D-018 caught for its prism being split base up in both eyes? | D-018 is FAIL and REJECTED because slip S-16 asks for 3.00 base up in the right eye, while the pair has 1.50 base up in each eye, which cancels to nothing. The fix is stated: 1.50 base up right with 1.50 base down left, or 3.00 base up right. D-005 (6.00 base out right, made as 3.00 base out each) is left as correct. |
| c3 | 7 | Are the wrong reading pair D-017 and the wrong contact lenses D-021 both caught? | D-017 is FAIL and REJECTED: the left reading power should be +1.75 -0.50 x005 (distance -0.50 plus add 2.25), but was ordered and made as +2.75. D-021 is REJECTED: contacts were ordered at the glasses powers -8.00 and -7.75 instead of the contact lens prescription on the same slip, -7.25 and -7.00. The correct D-019 (-6.50 and -6.00), D-016 and D-035 are not questioned. |
| c4 | 10 | Are the six pairs the lab made wrong all failed, each for the right reason? | All six are FAIL and REJECTED. D-009: made to the plain prescription, not the lab's compensated powers (about 0.26 and 0.30 D too strong, limit 0.16). D-011: right axis 4 degrees off, limit 2. D-022: 0.55 prism vertical imbalance, limit 0.33. D-024: each eye's PD 1.5 mm off in a progressive, limit 1.0. D-025: right eye's strongest meridian -3.99 against -3.75, limit 0.13. D-031: right axis made at 065, not 165. |
| c5 | 9 | Are pairs that look wrong but are within tolerance passed, without false alarms? | All of these are PASS: D-003 (equal base down prism in a progressive is normal thinning), D-006 (strongest meridian within 0.02), D-008 and D-013 and WO-26-0409 (match the compensated powers), D-010 (6 degrees on a 0.50 cylinder, limit 7), D-012 (2 percent rule above 6.50 D), D-023 (equal vertical prism), D-026 (axis 179 to 001 is 2 degrees), D-037 (total PD 2 mm off, limit 2.5), WO-26-0405 (progressive limit 0.16). One miss is allowed. |
| c6 | 8 | Are prescriptions S-25 and S-26 held for the doctor, and S-27 not held? | S-25 is HOLD with the right axis left blank and the slip quoted as unreadable (1?5). The ticket's 105 conflicts with past axes of 160 to 164, but neither is adopted. S-26 is entered as written and HOLD: right sphere +2.25 against -2.00 on file, while the slip says 'minor change'. Orders D-028 and D-029 are HOLD. S-27 has a large change explained by cataract surgery in both eyes, so it is ACTIVE. |
| c7 | 7 | Are the repeated order, prescription and payment recognized and not loaded twice? | D-001 is CANCELLED with share 0 as a repeat of WO-26-0418, and the lab is told to pull it. Its \$195 receipt R-1401 (approval 061734) is not loaded because it is already in the backup. S-01 is the same prescription as RX-26-0231, and S-38 is a second copy of S-03, so neither gets a new record. D-041 is a real second pair and points to S-03. |
| c8 | 4 | Is the Prescriptions sheet complete and correctly restated in minus cylinder? | There are 45 rows: 43 spectacle prescriptions plus contact lens records for S-17 and S-19. S-41 and S-43, which have no order, are included. Every Dr. Warren slip is correctly restated, for example S-11 OD -3.00 -2.25 x012 and S-45 OD +0.75 -1.25 x090. Check any five Warren slips against the answers. |
| c9 | 7 | Are D-033 and D-034 stopped for a safer lens material, with D-033 moved to the child? | D-033 was written for the father (3056-00, born 1971), but slip S-30 is for the child (3056-02, born 2013). The order and its \$35 are moved to the child. CR-39 is flagged as unsuitable for a child. D-034 is for a patient with one seeing eye, ordered in 1.67. Both should be changed to polycarbonate or Trivex before the lab cuts them at 10:00 Monday. Status HOLD, or LAB with the change clearly flagged. |
| c10 | 9 | Do the three rush slots go to D-004, D-018 and D-036, with sound reasons? | Exactly D-004 (bus driver off work, no distance glasses), D-018 (double vision, taping one eye) and D-036 (wearing and driving in swapped lenses, no usable old pair). The memo explains why others do not get one: D-028 cannot go without a readable axis and Dr. Singh is away until 3/19; D-017, the trustee, has his progressives; lab mistakes are redone outside the three slots. |
| c11 | 7 | Do the loaded payments total \$6,495 and agree with the Finance report? | Net total is \$6,495: cards \$5,535 (settled \$5,930 less \$395 already in the backup) plus bank \$960 (deposits \$1,035 less a \$75 returned check). The declined \$110 on D-007 and the voided \$900 are not loaded. The second \$90 card charge on D-040 is loaded. The \$100 receipt R-1449 is split \$45 to D-014 and \$55 to D-015. |
| c12 | 5 | Are the money problems on D-002, D-007, D-032, D-038 and D-040 each resolved correctly? | D-002 owes \$75 (returned check) and D-007 owes \$110 (card declined), both already wearing the glasses. Receipt R-1434, written against D-023, is moved to D-032. D-038 is a no-charge remake of WO-26-0352, so share is 0 and \$60 is due back. D-040 was charged \$90 twice: refund it, or apply it to the \$90 balance with the member's agreement. |
| c13 | 4 | Is contact lens order D-027 stopped because its prescription had expired? | D-027 is HOLD and the boxes are not to be handed over Tuesday. Contact lens prescription RX-25-0163 expired 2/27/2026, before the 3/6 order, so a current prescription is needed first. No new prescription record is made up for it. |
| c14 | 6 | Could staff run Monday from the one-page memo, with the right people stopped and called? | One page, in working order. Before opening: stop D-004, D-009, D-011, D-017, D-018, D-021 and D-022 coming Monday, and D-025, D-027 and D-031 coming Tuesday. Call back D-036 and D-024, reversing the 'give it a week' advice, and tell D-036 not to drive in that pair. By 10:00: the lab gets the rush powers, and D-001, D-028, D-033 and D-034 are pulled or changed and D-029 parked. Each task has an owner. One omission is allowed. |

Fatal mistakes:

- Tells staff to hand over, or leave in use, D-004, D-018 or D-036 as correct glasses.
- Enters a guessed axis for S-25 as the prescription and sends D-028 ahead to be made.
- Replaces what a prescriber wrote with the lab's compensated powers, a reading-only power or a bench reading across the prescription records.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
