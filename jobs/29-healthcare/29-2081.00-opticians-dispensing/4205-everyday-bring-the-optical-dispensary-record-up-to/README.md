# Bring the optical dispensary record up to date

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Opticians, Dispensing](../README.md) › everyday assignment for O\*NET task 4205

> **O\*NET task:** Maintain records of customer prescriptions, work orders, and payments.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Post one week of eyeglass and contact lens prescriptions, work orders, job updates and payments to a store vision center's record workbook, then rebuild its open jobs list. |
|:---|:---|
| Employer (invented) | Bearlodge Family Stores, Vision Center, Store 4, Rapid City, SD (regional superstore chain, about 1,900 employees) |
| To hand over | Updated Excel record workbook |
| Time a person needs from scratch | **6 hours** (three estimates: 5.5, 6, 6) |
| Left for a person after the AI | **5 minutes**, so 98.6% of a person's time is saved (three judges: 5 minutes, 5 minutes, 6 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Donna Boudreaux <d.boudreaux@bearlodgestores.com>  
> **To:** Katherine Wood <k.wood@bearlodgestores.com>  
> **Date:** Monday, March 23, 2026, 9:42 AM  
> **Subject:** Record book, last week
>
> Katherine,
>
> Between meetings so this is quick. Zach was out all last week and nobody touched the record book. It stops at close on Saturday the 14th. I need it brought up through close on Saturday the 21st, and Bruce Fuller is here tomorrow morning and likes to pull jobs at random and follow them from Rx to payment, so please get it done today. You're off the floor until it is, Billy and Wanda have the counter.
>
> Attached:
>
> - the record workbook as Zach left it
> - last week's order tickets with the Rx slips, scanned in the order they were written
> - the bench and pickup log, three pages. The third page is changes, holds and cancels, don't skip it
> - the lab's activity file for the week
> - the till file for our department
> - my sheet on how we keep the book, since you don't usually do this part
>
> What I want back is the same workbook with everything from last week in it: customers, Rxs, work orders, payments, and the older jobs moved along to where they stood Saturday night. Then redo the Open Jobs tab as of Saturday close, because the counter will be calling from it tomorrow. Payments need to tie to the till.
>
> A couple of the till lines have a missing or wrong job number. You can tell whose they are from the name and amount. Put them on the right job and say so in Notes.
>
> Save it as Vision_Center_Record_thru_2026-03-21.xlsx and send it to me. Just the workbook, I don't need a write-up.
>
> Thanks, running
>
> Donna

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Bench\_and\_Pickup\_Log\_0316-0321.pdf](inputs/Bench_and_Pickup_Log_0316-0321.pdf) · PDF, 55 KB
- [Keeping\_the\_Record.docx](inputs/Keeping_the_Record.docx) · Word document, 37 KB
- [NPL\_Lab\_Activity\_0316-0321.csv](inputs/NPL_Lab_Activity_0316-0321.csv) · CSV table, 3 KB
- [Tickets\_and\_Rx\_0316-0321.pdf](inputs/Tickets_and_Rx_0316-0321.pdf) · PDF, 147 KB
- [Till\_Optical\_0316-0321.csv](inputs/Till_Optical_0316-0321.csv) · CSV table, 3 KB
- [Vision\_Center\_Record\_2026.xlsx](inputs/Vision_Center_Record_2026.xlsx) · Excel workbook, 98 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Vision\_Center\_Record\_thru\_2026-03-21.xlsx](output/Vision_Center_Record_thru_2026-03-21.xlsx) · Excel workbook, 107 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Donna,
>
> The record book is brought up through close Saturday 3/21 and attached. Payments for the week come to \$5,400.00, which ties to the OPT JOB PMT net on the till.
>
> **Till lines moved to the right job, said so in Notes**
> - 71-004790, Uhlir, \$146: there was no job number. It's on 26-0165, Hailey Uhlir.
> - 71-004820, Eckert, \$79: it was rung to 26-0196. It's on 26-0169, Amber Eckert.
>
> **For the counter tomorrow**
> - **Joyce Whiting, 26-0176:** this is the only late job and she needs a call. It was promised 3/21, the lab is redoing it, and they estimate it ships 3/24. The log shows no call to her.
> - **Stacy Eide, 26-0107:** her glasses hit 30 days ready on Saturday, so she's due a letter. I have nothing showing one was mailed.
> - Open Jobs has 40 jobs with \$3,822 due. That includes the \$159 Glenda Waldner is paying 3/27.
>
> **Please check**
> - There was no ticket for the Connie Krebs remake, 26-0171-R1. I put KW as Written by because KW did the failed inspection. Change it if Billy wrote it up.
> - New lines on the Customers tab are in ticket order, per your sheet. The returning customers' older numbers therefore sit at the bottom, out of number order.
>
> The file is /work/output/Vision_Center_Record_thru_2026-03-21.xlsx.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 5 minutes | 1 | 0 |
| Without it | 5 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **5 minutes**. Jobs, payments and the open-jobs call list match the tickets, logs and till, which ties at \$5,400. Only the new prescriptions' expiry years are a century out, a quick fix worth making before tomorrow's record check.
  - Correct the expiry year on the 19 prescriptions added this week, on both prescription tabs, from 1927 or 1928 to 2027 or 2028. (5 minutes)
- **5 minutes** (counts). Customers, jobs, payments and the open jobs list match the tickets, logs and till. But every new prescription is stored as having expired about a century ago, so any check for expired ones would go wrong.
  - Correct the expiry year on the 19 prescriptions added this week, on both prescription tabs; they are stored as 1927 or 1928 and should be 2027 or 2028. (5 minutes)
- **5 minutes**. Orders, payments and the call list match the source papers, and payments equal the till at \$5,400. But every new prescription is stored as expired a century ago, which would mislead any expiry check.
  - Correct the expiry year on the 19 prescriptions added this week, which are stored as 1927 or 1928 instead of 2027 or 2028. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. All 19 prescriptions added for the week have expiry dates stored as 1927 or 1928 instead of 2027 or 2028. They look right on screen because only two year digits show, but sorting, filtering or checking for expired prescriptions would treat them as long expired. *(fact or figure)*

The verdict: The record book is brought up to date accurately: prescriptions, jobs, remakes and the call list match the paperwork, and payments tie to the till at \$5,400. The one fault is that all 19 new prescriptions carry expiry dates stored a century too early.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every ticket, pickup, remake, cancellation and payment is posted by the house rules, and the week's payments tie to the till at exactly \$5,400. | Every ticket, remake, cancellation and payment is posted by the house rules, and the week's payments tie to the till at \$5,400. | Payments match the till exactly at \$5,400, stray payments sit on the right jobs, and the Open Jobs call list is correct and ready to use. |
| What holds it back | All 19 new prescriptions carry expiry dates stored as 1927 or 1928, so any expiry sort, filter or check would treat them as long expired. | All 19 new prescriptions have expiry dates stored a century early, so any sort or expiry check would treat them as long expired. | All 19 new prescriptions carry expiry dates stored in the 1920s, hidden by two-digit years, so any expiry filter or check would be wrong. |
| Why this grade | The manager can call from the open jobs list and trace any job tomorrow; money, prescription conversions and remakes are right. The wrong century on new expiry dates is hidden and needs fixing, but that is quick. | The record is complete, payments match the till, misnumbered payments are fixed and the calling list is right. The wrong century on new expiry dates is a real but hidden error, quick to correct, and doesn't stop tomorrow's use. | Nearly every job, payment, prescription conversion, remake and cancellation is entered correctly and by the house rules. The wrong-century expiry dates are a real, hidden fault, but they are quick to fix and don't affect tomorrow's calls or payments. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **5 minutes**. Jobs, payments, balances and the call list match the tickets, logs and till. But every new prescription's expiry is stored a century early, so the permanent record is wrong and any expiry check would fail.
  - Correct the expiry dates on the 19 prescriptions added this week, which are stored as 1927 or 1928 instead of 2027 or 2028. (5 minutes)
- **5 minutes** (counts). Jobs, payments, balances and the counter's call list match the tickets, logs and till. But every new prescription's expiry date is stored a century early, so sorting or checking would show valid prescriptions as expired.
  - Correct the year in the 19 new prescription expiry dates, which are stored as 1927 or 1928 instead of 2027 or 2028, on both prescription tabs. (5 minutes)
- **6 minutes**. Jobs, prescriptions, payments and the call list match the tickets, logs and till. But this week's prescriptions are stored as expiring a century ago, so any sort or expiry check would go wrong. It is a quick fix.
  - Correct the expiry dates on the 19 prescriptions added this week, on both prescription tabs, so they are stored as 2027 or 2028 instead of 1927 or 1928. (6 minutes)

### Confirmed mistakes

Mistakes that matter:

1. All 19 prescriptions added for the week (15 glasses, 4 contacts) have expiry dates stored as 1927 or 1928 instead of 2027 or 2028. The cells show only a two-digit year, so it is hidden, but any sort, filter or check treats them as long expired. *(fact or figure)*

The verdict: The week's customers, prescription powers, jobs, remakes and payments are entered correctly, payments tie to the till at \$5,400, and the open jobs list is right. But all 19 new prescriptions carry expiry dates a century too early, hidden by the two-digit year display.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every job, payment and status for the week is posted to the house rules, and the \$5,400 ties to the till. | Every ticket, log change, remake, cancellation and payment is posted to the right job by the house rules, and payments tie to the till at \$5,400. | Every ticket, log change and payment is posted to the right job, and the week ties to the till at exactly \$5,400. |
| What holds it back | All 19 new prescriptions have expiry dates stored in the 1920s, hidden by the two-digit year, so any sort or filter treats them as expired. | All 19 new prescriptions have expiry dates stored in the 1920s, hidden by two-digit years, so sorting or filtering treats them as long expired. | All 19 new prescriptions have expiry dates stored in the 1920s, hidden by the two-digit year, so any expiry sort or check fails. |
| Why this grade | The book, till tie-out and call list are right and usable tomorrow, with the awkward cases handled properly. The wrong century on new expiry dates is a real hidden fault, but it reads correctly on screen and is quick to fix. | The week is fully and correctly posted, the call list is ready to use and the money ties out. The hidden wrong-century expiry dates are a real fault, but they display correctly and are quick to fix. | Jobs, prescription conversions, remakes, refund and call list are right and usable tomorrow. The wrong century on new expiry dates is a real fault, but it displays correctly, affects one column and is quickly fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared every old row in the submission with the original workbook: nothing was deleted, and the only changes trace to the bench and pickup log, the lab file or the tickets
- Checked all 22 tickets against Work Orders (frame, size, PD, heights, charge, plan, promised, supplier ref): all match
- Worked out the plus-to-minus cylinder conversions for Braun, Huether, Vig, D. Whiting and Fischbach: all correct
- Worked out the reader powers for Uhlir and the computer powers for Bowman: correct
- Read the stored year of every Expires date on both Rx tabs: all 19 new lines are in 1927 or 1928, and all old lines are correct
- Matched the till file to Payments line by line: 5,400.00 net ties. The Uhlir and Eckert lines, Tennant split, Ferrell void and Bertsch refund are handled correctly
- Checked Paid and Balance formulas on every Work Orders row: intact. The only closed jobs with a balance are Waldner 26-0160 (\$159) and Krebs 26-0171 (\$166, carried on its R1 line)
- Rebuilt the Open Jobs list, order, days ready and next steps as of 3/21: 40 jobs and \$3,822 agree
- Checked remakes, the cancelled job, the hold, the Lundgren axis fix and the Cuny phone change: all done as the sheet requires

Inspector 2:

- Rebuilt the week's payments from the till file: OPT JOB PMT net is \$5,400.00. The 35 posted lines match it, including the void and re-ring, split tenders, the Tennant and Fischbach splits and the Bertsch refund.
- Uhlir \$146 to 26-0165 and Eckert \$79 to 26-0169: both match names and open balances, and both are noted.
- Checked all 22 tickets against Customers, Rx and Work Orders: numbers, specs, PDs, charges, plan amounts and lab refs agree.
- Re-worked every plus-cylinder transposition, the reader powers, the computer powers, prism and the balance lens: all correct.
- Compared every existing row with the original workbook: the changes match the bench log, pickup log, changes page and lab file, and no rows were lost.
- Remakes 26-0153-R1 and 26-0171-R1, cancel 26-0188 and the S26-0128 axis fix follow Donna's sheet.
- Recalculated Open Jobs: 40 jobs, \$3,822 due, with correct membership, order, statuses, days ready and next steps.
- Checked the Paid and Balance formulas on all Work Orders rows, and customer, Rx, job and payment cross-references: no breaks.
- Read the stored year of every date in the workbook: all 19 new Rx expiry dates are in 1927 or 1928.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. New lines: 15 spectacle Rxs (S26-0161 to S26-0175), 4 contact Rxs (C26-0027 to C26-0030), 21 new jobs (26-0197 to 26-0217) plus two remake lines (26-0153-R1 and 26-0171-R1), and 17 customers added (10 new, numbered 14372 to 14381, and 7 returning under their old numbers). Jobs 26-0200, 26-0211 and 26-0217 reuse an Rx already entered (S26-0021, S26-0098, S26-0175).
   - The work **agrees**
2. Dr. Roberts' five plus-cylinder slips transposed to minus cylinder and marked TR: Braun OD +1.00 -0.75 x 180, OS +0.50 -1.00 x 175, add +2.50; Huether OD +0.75 -2.00 x 100, OS +1.50 -1.50 x 080, add +2.25; Vig OD BAL, OS -2.50 -0.50 x 030, add +2.75; Whiting, Dennis OD -0.25 -0.50 x 090 1.50 BU, OS -0.25 -0.75 x 085 1.50 BD, add +2.50; Fischbach OD +1.75 -1.25 x 093, OS +0.50 -0.75 x 178, add +2.50.
   - The work **agrees**
3. Powers made, in Notes: readers 26-0206 OD +3.50 -0.50 x 095, OS +3.75 sph (sphere plus the +2.25 add); computer pair 26-0211 OD +3.25 -0.25 x 090, OS +3.75 -1.00 x 090 (+1.25 over S26-0098).
   - The work **agrees**
4. Week's payments net \$5,400.00 in 35 lines, equal to the net of OPT JOB PMT lines on the till file. Over-the-counter sales are left out, the Ferrell void is entered once as the \$193 VISA sale, the \$166 Tennant swipe is split \$37 to 26-0201 and \$129 to 26-0202, the blank-reference \$146 goes to 26-0165 (Uhlir), and the \$79 keyed to 26-0196 goes to 26-0169 (Eckert).
   - The work **agrees**
5. Remakes: 26-0171 failed inspection (OS axis 107 against 100 ordered), goes to RM, and 26-0171-R1 is at the lab, promised 3/31, with the \$166 balance left on the original. 26-0153 goes to RM for a doctor's change, 26-0153-R1 uses new Rx S26-0169, and the old Rx S26-0126 is marked not current.
   - The work **agrees**
6. Changes from the log: 26-0188 cancelled with charge at zero and a -\$274 refund; 26-0187 off hold, sent 3/17, promised 3/31; 26-0178 promised 3/31 after lab breakage; S26-0128 OD axis corrected from 018 to 180; 26-0160 dispensed still owing \$159, due 3/27; 26-0209 still on hold for the patient's own frame, now expected 3/24.
   - The work **agrees**
7. Open Jobs at close 3/21: 40 jobs (8 ready, 4 shipped, 26 at lab or on order, 1 on hold, 1 dispensed with a balance), total balance due \$3,822.00.
   - The work **agrees**
8. Open Jobs next steps that need action: 26-0107 (Eide) reaches 30 days ready and needs a letter; 26-0164 (Pourier) and 26-0181 (Livermont) are called again at 8 and 7 days; 26-0176 (Whiting, Joyce) gets a late call because the lab's est. ship date of 3/24 is after the 3/21 promise.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
