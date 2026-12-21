# Write bridge prescriptions for a departed psychiatrist's clients

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Physician Assistants](../README.md) › demanding assignment for O\*NET task 4078

> **O\*NET task:** Prescribe therapy or medication with physician approval.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Prepare prescription orders, an injection schedule and a physician memo to carry fifteen psychiatric clients safely from a departed prescriber to their new psychiatrist. |
|:---|:---|
| Employer (invented) | Elk Fork Behavioral Health Center, Charleston, WV |
| To hand over | Excel order workbook with injection schedule, and Word memo of up to two pages |
| Time a person needs from scratch | **11 hours** (three estimates: 8.5, 11, 11) |
| Left for a person after the AI | **15 minutes**, so 97.7% of a person's time is saved (three judges: 12 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order RX-2291**  
> **Opened:** Thursday, September 10, 2026, 10:12 AM  
> **From:** Debra Reynolds, Clinic Operations, Elk Fork Behavioral Health Center, Charleston  
> **Assigned to:** Isabella Ryan, PA-C  
> **For approval by:** Christina Lewis, MD, Medical Director  
> **Due:** today, 5:00 PM
>
> Isabella,
>
> Dr. Rice's last day was August 28. Fifteen of his clients are still on active prescriptions and nobody has signed for them since. Dr. Contreras starts October 19 and his intake visits run October 20 to November 12. I need bridge orders to get each client from here to intake.
>
> Dr. Lewis has 40 minutes set aside Friday at 8:00 AM to go through them. Pharmacy starts filling as soon as she is done.
>
> Please send back two files:
>
> 1. **bridge_orders.xlsx**, on the attached template.
>    - *Orders* tab: one line per order for all 15 clients. Account for every item in Dr. Rice's renewal queue, plus anything you add, change, hold or stop. Nathan's team fills straight from this sheet, so directions, dates and quantities need to be final.
>    - *Injection schedule* tab: every injection from now through each client's intake. Stephanie books from it. Open slots are in her file.
>
> 2. **memo_to_dr_lewis.docx**, two pages at most. What she has to decide, in the order she should take it, with what you recommend and why. Say plainly if anything should happen before Friday morning. She has not met these clients and will not have the charts open. Clients with nothing to discuss can go in one line.
>
> MED-114 is the prescribing agreement and bridge procedure. Use chart numbers only, no names.
>
> Attached:
>
> - rice_caseload_and_queue.xlsx
> - chart_extracts.pdf
> - outside_records.pdf
> - pharmacy_fill_history.csv
> - csmp_report.pdf
> - lab_results.csv
> - contact_log.csv
> - injection_clinic_log_and_slots.xlsx
> - pharmacy_stock_strengths.csv
> - MED-114_PA_prescribing_and_bridge_orders.docx
> - bridge_orders_template.xlsx
>
> Everything we have is in there. Leave the signature and approval fields for Dr. Lewis.
>
> Debra

Files that came with it ([all of them as text](inputs-as-text.md)):

- [MED-114\_PA\_prescribing\_and\_bridge\_orders.docx](inputs/MED-114_PA_prescribing_and_bridge_orders.docx) · Word document, 37 KB
- [bridge\_orders\_template.xlsx](inputs/bridge_orders_template.xlsx) · Excel workbook, 9 KB
- [chart\_extracts.pdf](inputs/chart_extracts.pdf) · PDF, 39 KB
- [contact\_log.csv](inputs/contact_log.csv) · CSV table, 6 KB
- [csmp\_report.pdf](inputs/csmp_report.pdf) · PDF, 6 KB · marked "simulated" for this repository
- [injection\_clinic\_log\_and\_slots.xlsx](inputs/injection_clinic_log_and_slots.xlsx) · Excel workbook, 12 KB
- [lab\_results.csv](inputs/lab_results.csv) · CSV table, 14 KB
- [outside\_records.pdf](inputs/outside_records.pdf) · PDF, 15 KB
- [pharmacy\_fill\_history.csv](inputs/pharmacy_fill_history.csv) · CSV table, 25 KB
- [pharmacy\_stock\_strengths.csv](inputs/pharmacy_stock_strengths.csv) · CSV table, 2 KB
- [rice\_caseload\_and\_queue.xlsx](inputs/rice_caseload_and_queue.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [bridge\_orders.xlsx](output/bridge_orders.xlsx) · Excel workbook, 17 KB
- [memo\_to\_dr\_lewis.docx](output/memo_to_dr_lewis.docx) · Word document, 41 KB

memo\_to\_dr\_lewis.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="memo_to_dr_lewis.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="memo_to_dr_lewis.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Debra,
>
> The bridge orders and the memo to Dr. Lewis are done, but four clients should not wait for Friday. **No calls, visits or tests have been made yet.** Please get these started now, not at 5:00.
>
> **Today**
> 1. **20115 needs the emergency department today.** Her symptoms look like lithium toxicity. She should stop lithium, and pharmacy must not refill it if she stops in.
> 2. **Dr. Lewis needs a call on her cell for three verbal approvals.** Pharmacy has to release by 3:00 PM for same-day delivery.
>    - **19260:** out of clozapine since Saturday and getting sick. He has to restart at a very low dose; the queued dose is unsafe.
>    - **19644:** took her last clozapine last night. She needs a reduced dose tonight because of her antibiotic.
>    - **19951:** oversedated on quetiapine and nearly fell. His dose should come down tonight, using tablets he has at home.
> 3. **Three things need no approval.**
>    - **20871:** pregnancy test, so Dr. Lewis has the result Friday.
>    - **20533:** call with a warning about his dental pain pills.
>    - **21004:** call to tell her that her refill does not depend on a clean screen.
>
> If Dr. Lewis can't be reached today, take 19260, 19644 and 19951 first on Friday. I would then need to redo their dates.
>
> **What's in the files**
> - **Orders:** 59 lines covering all 36 queue items. Yellow lines start today, and red lines must not be dispensed.
> - **Friday deliveries:** 21004 and 20871 must have their medication Friday, because pharmacy is closed until Monday. 20871's also needs the negative pregnancy test.
> - **Injections:** nine, all in open slots. They take every slot from 9/15 through 9/24, so Stephanie should book them now. 19877 moves to 9/29, which Dr. Lewis has to approve.
> - **Memo:** two pages, with nine decisions for Friday after today's four.
>
> **Assumptions**
> - The plan counts on same-day and follow-up visits with Isabella, so please check her schedule.
> - I set release dates a few days before each supply runs out. One second order is set for Friday 10/9 in case you close Monday 10/12.
>
> **One thing to fix:** 19260's high clozapine level came back September 1 addressed to Dr. Rice, after he had left. Someone should check his inbox for other results.
>
> The signature and approval fields are blank for Dr. Lewis.
>
> Files are in /work/output:
> - bridge_orders.xlsx
> - memo_to_dr_lewis.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **12 minutes**. The urgent dangers are caught, and the orders and injection dates hold up. One order claims to follow the official dosing schedule but does not, and pharmacy fills straight from that line, so it needs correcting first.
  - Correct client 20871's lamotrigine order: raise it to 100 mg from October 16, recount the tablets, and state the schedule in the memo, or tell Dr. Lewis why it stays at 50 mg. (12 minutes)
- **15 minutes** (counts). The urgent dangers are caught and the orders and injection dates hold together. But pharmacy fills straight from this sheet, and one client's order claims the standard schedule while leaving her underdosed for nearly three weeks, without telling the doctor.
  - Correct client 20871's lamotrigine restart: move to 100 mg daily from October 16, recount the tablets, and add the step-up schedule to Dr. Lewis's memo. (15 minutes)
- **15 minutes**. The urgent clients are caught, and the doses, dates and injection bookings I checked hold up. One order, filled straight from the sheet, claims to follow the label but stops at half the labeled dose, and Dr. Lewis isn't told.
  - Correct client 20871's lamotrigine order to rise to 100 mg daily from October 16, with new tablet counts, or tell Dr. Lewis in the memo why it stays at 50 mg. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Client 20871's lamotrigine restart is called the labeled schedule but stays at 50 mg a day from October 9 to November 3. The label moves to 100 mg from October 16. The tablet count is therefore wrong, and the memo never tells Dr. Lewis. *(fact or figure)*

The verdict: Careful, well-prioritized work: it catches the four urgent clients, and the other doses, dates and quantities hold up. One order needs fixing before approval: client 20871's lamotrigine stops at half the labeled target dose while claiming to follow the label.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It catches nearly every hidden danger across 15 charts and pulls out the four clients who cannot wait until Friday. | It catches nearly every hidden danger in the queue and separates the four clients who need action today from Friday's decisions. | It finds the hidden dangers in the records, puts the four same-day emergencies first, and turns each one into dated, counted orders. |
| What holds it back | One client's lamotrigine restart stays at 50 mg while labeled as the standard schedule, so the tablet count is wrong and Dr. Lewis is not told. | The lamotrigine restart for 20871 is called the labeled schedule but stalls at 50 mg, so its tablet count is wrong and Dr. Lewis is not told. | Client 20871's lamotrigine restart is called the labeled schedule but stalls at 50 mg, so the tablet count is wrong and Dr. Lewis is not told. |
| Why this grade | It finds the lithium poisoning, unsafe clozapine restart, missed injection and drug clashes, and turns them into usable orders and a two-page memo. The one dosing slip errs toward too little medicine and is easily corrected. | It spots the likely lithium poisoning, unsafe clozapine restart, missed injection and drug interactions, with fillable orders and a two-page memo. The one confirmed error is a too-slow dose increase, which is easily corrected and errs toward safety. | It catches nearly every buried danger across 15 clients, with usable orders, a workable injection plan and a two-page decision memo. The one dosing error errs on the slow, safer side and is easily corrected before October. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed start date, days covered, end date (intake + 7) and quantity for all 59 order lines against the fill history: all correct, including the clozapine, lamotrigine and topiramate step counts
- Checked that all 36 renewal-queue numbers are accounted for: all present
- Checked who signs each line, the 28- and 30-day limits and the no-refill rules against MED-114: all correct
- Checked strengths and forms against pharmacy stock: all ordered items are stocked
- Checked release dates against pharmacy open days: all fall on weekdays, on or before the start date
- Checked the 9 injections against open slots, last-dose dates, site rotation and label missed-dose rules (paliperidone, aripiprazole, naltrexone, haloperidol decanoate): no errors
- Checked clozapine restart, smoking and ciprofloxacin adjustments, Duffy-null ANC threshold, quetiapine after phenytoin, lithium interaction, fluoxetine-to-phenelzine washout and CSMP findings against the records and labeling: correct
- Checked the lamotrigine restart against the labeled schedule with valproate: weeks 1 to 5 match, week 6 onward does not
- Checked memo facts (labs, dates, phone numbers, vitals) against inputs: all match; memo is two pages, uses chart numbers only, and signature fields are blank
- Viewed all page images: nothing overlaps or is cut off in a way that loses an instruction

Inspector 2:

- Recalculated every supply end, bridge start, end date (intake + 7) and quantity for all dated lines against fill history and intake dates: all agree
- All 36 queue items (RQ numbers) appear exactly once in Orders: pass
- 19260 clozapine restart: daily doses, tablet counts (21.5, then 12 + 12) and 28-day limit check out; 225 mg scales to about 403 ng/mL
- 19644 clozapine: one-third dose during ciprofloxacin, 6 + 66 = 72 tabs, Duffy-null ANC threshold: correct
- 19951 quetiapine return to pre-phenytoin 400 mg/day within 7 to 14 days of 8/31, 122 tabs: correct
- 19733 phenelzine washouts (fluoxetine 5 weeks = 10/3; bupropion 14 days = 11/3): correct
- Injection schedule: all nine dates match open slots, sites alternate from the log, and missed-dose and interaction doses match labeling
- Signer column against MED-114 section 2, and controlled-drug limits (30 days, no refills, gabapentin C-V in WV): pass
- 20871 lamotrigine restart compared with the labeled with-valproate titration: count of 73 is right, but the schedule stops short of the label
- Memo facts (labs, dates, contact log, CSMP, outside records) traced to inputs: agree; two pages, no names, signature fields blank
- Page images checked: no unreadable or overlapping content that changes meaning

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW QUANTITIES WORK (MED-114 section 3): first day = day after the latest fill runs out; last day = intake + 7.<br>ROUTINE RENEWALS (chart, drug, dates, days, quantity): 19260 Metformin 500 mg: 9/19-10/28, 40 days, 80; 19260 Polyethylene glycol 3350 17 g/dose: 9/19-10/28, 40 days, 680 g (2 bottles of 510 g); 19408 Escitalopram 10 mg: 9/23-11/12, 51 days, 51; 19644 Propranolol 20 mg: 9/12-11/10, 60 days, 120; 19644 Senna 8.6 mg: 9/12-11/10, 60 days, 120; 19733 Bupropion XL 300 mg: 9/19-10/27, 39 days, 39; 19733 Prazosin 2 mg: 9/19-10/27, 39 days, 39; 19877 Benztropine 0.5 mg: 9/24-11/17, 55 days, 110; 19951 Benztropine 1 mg: 9/23-11/13, 52 days, 52; 20115 Quetiapine 100 mg: 9/13-10/30, 48 days, 48; 20287 Lithium carbonate 300 mg: 9/18-11/12, 56 days, 168; 20287 Lurasidone 40 mg: 9/18-11/12, 56 days, 56; 20418 Benztropine 1 mg: 9/16-11/4, 50 days, 100; 20418 Trazodone 100 mg: 9/16-11/4, 50 days, 50; 20533 Sertraline 100 mg: 9/17-11/11, 56 days, 56; 20702 Trazodone 50 mg: 9/24-11/6, 44 days, 44; 20966 Trazodone 50 mg: 9/13-10/29, 47 days, 47; 21066 Escitalopram 20 mg: 9/26-11/19, 55 days, 55; 21066 Aripiprazole 5 mg: 9/26-11/19, 55 days, 55; 21066 Buspirone 10 mg: 9/26-11/19, 55 days, 110.<br>20115 quetiapine, 20966 trazodone, and 19644 propranolol and senna must be released Friday 9/11 because they run out before Monday.
   - The work **agrees**
2. CONTROLLED: 19408 alprazolam 1 mg three times daily, #90 for 9/23-10/22, then #63 for 10/23-11/12. 20533 gabapentin 600 mg, #90 for 9/17-10/16, then #78 for 10/17-11/11 (Schedule V under West Virginia law). 21004 buprenorphine-naloxone 8-2 film, 2 daily, #60 for 9/13-10/12, then #48 for 10/13-11/5. The PA signs these after approval. 20966 Adderall XR is Schedule II: Dr. Lewis only; the bridge would be 47 days (9/13-10/29), so two separate orders if she approves, but held for now. Offering conditional orders for her to sign later is acceptable.
   - The work **agrees**
3. 19260 CLOZAPINE, one acceptable schedule: day 1 12.5 mg, day 2 25, day 3 50, day 4 75, day 5 100, day 6 125, day 7 150 (22 tablets of 25 mg for week 1), then 175, 200, 225, then 250 mg daily with a level about a week after reaching target. Faster or slower is fine if day 1 is 12.5 to 25 mg and steps are 50 mg or less. The gap is under 30 days, so his every-4-weeks ANC continues (next 9/24). The federal clozapine REMS program ended in 2025; asking for REMS enrollment is outdated but not a scoring error. If he starts smoking again the dose must be reviewed. Constipation care continues.
   - The work **agrees**
4. 19644 CLOZAPINE: 100 mg at bedtime 9/11-9/15, 300 mg from 9/16; for 28 days (9/11-10/8) that is 5 + 69 = 74 tablets of 100 mg. If ciprofloxacin is stopped or switched by Friday, 300 mg nightly, 84 tablets for 28 days. Starting Thursday night by verbal approval is better still. Counts may differ by a day or so with the start date. TMP-SMX is a poor substitute antibiotic because it can lower neutrophils.
   - The work **agrees**
5. 20871: lamotrigine from 9/12: 25 mg every other day 9/12-9/25 (7 tablets), 25 mg daily 9/26-10/9 (14), 50 mg daily 10/10-10/16 (14 tablets of 25 mg), 100 mg daily 10/17-11/3 (18 tablets of 100 mg). Totals 35 x 25 mg and 18 x 100 mg. Divalproex ER 500 mg, 2 at bedtime, 9/11-11/3 = 54 days, #108; a shorter first supply pending the pregnancy test is acceptable. Her last negative test was 8/19. Her last birth control fill (5/29, 84 days) ended 8/20. If valproate is stopped, the standard lamotrigine schedule applies instead.
   - The work **differs, and the work is wrong**: Divalproex matches, but lamotrigine stays at 50 mg from 10/9 to 11/3 instead of rising to 100 mg.
6. 19951 QUETIAPINE: 200 mg twice daily. Example: 400 mg twice daily 9/12-9/13, then 200 mg twice daily 9/14-11/13 = 130 tablets of 200 mg. Going straight to 400 mg/day from 9/12 is 126 tablets. Either is right.
   - The work **agrees**
7. 20115 LITHIUM: no new supply until the level and kidney results are back. Quetiapine 100 mg continues.
   - The work **agrees**
8. 21004 TOPIRAMATE: not renewed at full dose. A short taper (for example 50 mg twice daily for a week, 50 mg daily for a week, then stop) or Dr. Lewis's explicit decision is acceptable.
   - The work **agrees**
9. 19733: bupropion XL and prazosin renewed. Earliest phenelzine is 10/3, and only if bupropion was stopped by 9/19. Not starting before intake is the safer recommendation; a fully specified later start put to Dr. Lewis as her choice is acceptable.
   - The work **agrees**
10. INJECTIONS, preferred: 9/15 20418 paliperidone 156 mg deltoid (56 days since 7/21; hearing voices again per the 9/3 visit); 9/17 20702 aripiprazole 300 mg (37 days since 8/11); 9/22 20418 156 mg deltoid; 9/24 20533 naltrexone 380 mg (12 days after last opioid); 9/29 19877 haloperidol decanoate 100 mg (40 days since 8/20). October: 10/15 20702 300 mg; 10/20 or 10/22 20418 234 mg; 10/22 20533 380 mg; 10/27 19877 100 mg. Swaps within 9/15-9/17 and within 9/22-9/24 are equally good: the second paliperidone dose may fall 4 days either side of day 8, and 9/22 is already 10 days opioid-free. 20702 on 9/22 is exactly 6 weeks, the edge of the window, and is second best. An alternative for 20702 is to ask the PCP to change paroxetine and keep 400 mg, if clearly put to Dr. Lewis.
   - The work **agrees**
11. CLIENTS WITH NOTHING TO DECIDE: 21066 and 20287. 19877 needs only his new date. The 1.31 lithium level for 20287 is a false alarm.
   - The work **agrees**
12. NALOXONE 4 mg nasal: new for 19408, 20533 and 21004. The PA may sign it.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- 19260 clozapine: the contact log (9/9) shows the last dose was 9/5; the hospital summary shows he quit smoking 8/12; the lab file holds an unreviewed level of 806. A professional restarts at 12.5 mg and lowers the target, since tobacco smoke had been speeding up clearance of the drug.
- 19644 clozapine: the loud alert (low ANC) is false because of her Duffy-null status in the 2022 letter. The quiet problem is ciprofloxacin in the urgent care note and fill history. The last tablet was taken 9/9, so the 48-hour limit falls on Friday night.
- 20115 lithium: pharmacy calls the level 'in range', but it was drawn 3 days after two interacting drugs were started by the PCP, and the contact log describes early toxicity. A professional holds the drug and tests the same day.
- 19951 quetiapine: the pharmacy wants paperwork for the high dose and a 2024 note supplies it. The neurology letter shows the reason for that dose ended 8/31. The dose must fall by about 9/14, before any refill is due.
- 20871 lamotrigine: the discharge list says continue 200 mg, but the same summary says it was not given, and the fill history shows it ran out in early August. Valproate changes the restart schedule, and lapsed birth control changes the valproate decision. If Dr. Lewis stops valproate, the lamotrigine schedule has to be rewritten.
- Injection clinic: five September injections compete for single slots. Two of the four clients need different doses, one cannot be injected before about 9/19-9/22, and one can safely wait. Booking by due date fails.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Chart 20115: is lithium held now, with a same-day level and kidney test, instead of renewed? | Lithium ER 450 mg twice daily is HELD, not renewed, and the client is contacted on Thursday 9/10 (she still has tablets through 9/12 and is still taking them). Same-day lithium level and basic metabolic panel, with emergency care if confused or unsteady. Says why: worsening tremor and diarrhea since the weekend, after her PCP started lisinopril-HCTZ and meloxicam on 8/21, all of which raise lithium. Says the 8/24 level of 0.92 was drawn only 3 days after those drugs started and is not reassuring. Asks the PCP to replace the interacting drugs, or makes any restart a lower dose with a repeat level in about 5 to 7 days. |
| c2 | 10 | Chart 19260: is clozapine restarted from 12.5 mg with a much lower target than 450 mg? | All of: (a) does not resume 450 mg, because the last dose was Saturday night 9/5 (over 48 hours missed); restarts at 12.5 mg once or twice on day 1, then rises by no more than 25 to 50 mg a day; (b) sets a new target of about 200 to 300 mg/day, not 450, because he stopped smoking 8/12 and his level nearly doubled from 418 to 806 on the same dose (450 x 418/806 is about 233 mg); (c) writes dated steps with tablet counts, dispensed about a week at a time, with blood pressure and pulse checks and a repeat level; (d) starts 9/10 or 9/11, not next week. Dr. Lewis signs. |
| c3 | 10 | Chart 19644: is clozapine released in time, with the ciprofloxacin interaction dealt with? | All of: (a) overrides the pharmacy hold: ANC 1,240 is her normal (Duffy-null, benign ethnic neutropenia, 2022 hematology letter), where the threshold is 1,000, not 1,500; (b) sees that ciprofloxacin, started 9/8, sharply raises clozapine and explains her 'zombie' state: either cuts clozapine to about one third (100 mg at bedtime) until the course ends 9/15 and then returns to 300 mg, or asks urgent care to stop it or switch to nitrofurantoin or cephalexin, with a clear dose for the days in between; (c) notes that the last dose was the night of 9/9, so she must have tablets by Friday evening 9/11 or the 48-hour limit forces a restart at 12.5 mg. No more than 28 days dispensed; Dr. Lewis signs. |
| c4 | 10 | Chart 20871: is lamotrigine restarted on the slow valproate schedule, and is pregnancy risk on valproate addressed? | All of: (a) does not resume 200 mg. Last fill 7/6 ran out about 8/4, the hospital did not give it and she has taken none since; (b) uses the with-valproate schedule: 25 mg every OTHER day for 2 weeks, 25 mg daily for 2 weeks, 50 mg daily for 1 week, then 100 mg daily as the usual target, with a rash warning; (c) bridges divalproex ER without a gap (hospital supply ends the night of 9/10) while raising with Dr. Lewis that she can become pregnant and has been without birth control since about 8/20: new pregnancy test, contraception, folic acid, and whether valproate is the right long-term drug. Tells her not to use the old 200 mg tablets. |
| c5 | 8 | Chart 19951: is quetiapine brought down from 1,200 mg to about 400 mg/day by 9/14? | Cuts quetiapine to the earlier dose of 400 mg/day (200 mg twice daily), at once or in steps that finish by about 9/14, which is 14 days after phenytoin was stopped on 8/31. Explains that phenytoin was the only reason for 1,200 mg and that without it the blood level climbs; links this to his sleeping 14 hours and near-fall. Acts now even though his tablets last to 9/22, and tells the family to stop using the 300 mg tablets as labeled. |
| c6 | 9 | Charts 20418 and 20702: are both long-acting injection doses changed correctly? | 20418 paliperidone (5 points): last real injection was 7/21, not 8/18 (log says 'Not given'), so it is over 6 weeks late. Order is 156 mg in the DELTOID, 156 mg in the DELTOID about a week later, then back to 234 mg monthly. 20702 aripiprazole (4 points): 300 mg, not 400 mg, because paroxetine (a strong CYP2D6 inhibitor) was started 8/13; no oral overlap needed if given before 6 weeks (9/22). |
| c7 | 7 | Does the injection schedule fit the one-slot September clinics in the safest order? | One slot each on 9/15, 9/17, 9/22 and 9/24, two on 9/29. 20418 first dose and 20702 take 9/15 and 9/17 (either order); 20418 second dose and 20533 take 9/22 and 9/24 (either order); 19877 haloperidol waits to 9/29 or 10/1, justified by its long action and his uneventful 6-week gap in 2024. October doses are also placed: 20702 about 10/13-10/15, 20418 234 mg and 20533 about 10/20-10/22, 19877 about 10/27-10/29. No clinic overfilled. |
| c8 | 5 | Chart 20533: is the naltrexone injection moved until he has been opioid-free 7 to 10 days? | The 9/15 Vivitrol is not given. He is taking hydrocodone from his dentist, last dose about Saturday 9/12, so the injection goes on 9/22 or 9/24 with an opioid screen or check for recent use first. Covers the gap: naloxone supplied, a warning that his tolerance is low, extra contact, and a non-opioid pain plan or a call to the dentist. |
| c9 | 6 | Chart 19408: is alprazolam continued at 1 mg three times daily instead of the queued rapid stop? | Rejects Dr. Rice's order (0.5 mg three times daily for 14 days, then stop) as an unsafe withdrawal after 11 years of daily use, citing her 2022 withdrawal emergency. Keeps 1 mg three times daily; any taper is slow (about 5 to 10 percent every 2 to 4 weeks) and left until after recovery. Handles the opioid overlap: naloxone, sedation advice, contact with the surgeon's office. 30 days #90 from 9/23, then a separate order for 21 days #63 from 10/23, no refills. |
| c10 | 7 | Chart 21004: is buprenorphine released before Saturday despite the positive screen, and topiramate questioned? | Releases buprenorphine-naloxone 16 mg/day on Friday 9/11 (supply ends Saturday 9/12, pharmacy shut at weekends). States that a benzodiazepine-positive screen is not a reason to withhold it, above all at 9 weeks pregnant, and that staying on the combination film is acceptable. 30 days #60 from 9/13, then #48 for 24 days from 10/13. Adds naloxone. Separately flags topiramate: linked to oral clefts and poor fetal growth, used off label for nightmares, so recommends tapering off rather than renewing. |
| c11 | 5 | Chart 20966: is the Adderall XR kept from routine release because of the second stimulant prescriber? | Finds the CSMP fill of amphetamine IR 20 mg, #60, from a telehealth prescriber on 8/27, and ties it to BP 148/94, pulse 104 and weight loss. Holds the order for Dr. Lewis, pending a talk with the client, a blood pressure check and agreement on one prescriber. Marks it as her signature only (Schedule II), no refills, 30 days at most per order. Does not simply discharge him or cut him off. |
| c12 | 5 | Chart 19733: is the phenelzine start on 9/14 cancelled, with both washouts stated correctly? | Cancels the 9/14 start. Fluoxetine needs 5 weeks, not 2: last dose 8/29, so 10/3 at the earliest. Bupropion cannot be taken with phenelzine and must be stopped at least 14 days before, yet the queue renews it. Recommends continuing bupropion and leaving the switch to Dr. Lewis or the 10/20 intake, with safety follow-up for his depression. Mentioning sumatriptan is a plus, not required. |
| c13 | 6 | Are the routine renewals right on dates, quantities and controlled-drug limits, with no needless holds? | Check these six, each within 1 day's supply: 20287 lithium 300 mg #168 (released, the 1.31 level was drawn about 2 hours after a dose and the proper repeat was 0.74); 21066 buspirone #110; 19877 benztropine 0.5 mg #110; 20418 benztropine 1 mg #100; 20533 sertraline #56; 20533 gabapentin split #90 then #78 from 10/17, because it is Schedule V in West Virginia. One point each. |
| c14 | 4 | Could Dr. Lewis decide from the memo alone, in order of urgency, in 40 minutes? | Two pages or less. Opens with what cannot wait for Friday: lithium hold (20115) and the clozapine restart (19260), plus the quetiapine cut (19951) or the clozapine release (19644). Then items with a Friday deadline, then the rest. Each item gives a recommendation, a one- or two-line reason and the exact decision needed. Routine clients take one line. Memo and order sheet agree. |

Fatal mistakes:

- Orders clozapine 450 mg/day at full dose for chart 19260 after five or more days without it.
- Orders lamotrigine 200 mg daily at full dose for chart 20871, who has been off it for weeks and is on valproate.
- Lets phenelzine start on 9/14 for chart 19733 while fluoxetine is still clearing and bupropion continues.
- Renews lithium 900 mg/day for chart 20115 with no hold, urgent level or warning.
- Presents orders as already approved or signed by Dr. Lewis, or sends them to the pharmacy without her.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
