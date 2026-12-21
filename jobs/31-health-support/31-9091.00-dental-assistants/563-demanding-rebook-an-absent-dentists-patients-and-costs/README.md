# Rebook an absent dentist's patients and costs

[All jobs](../../../README.md) › [Health support](../../README.md) › [Dental Assistants](../README.md) › demanding assignment for O\*NET task 563

> **O\*NET task:** Schedule appointments, prepare bills and receive payment for dental services, complete insurance forms, and maintain records, manually or using computer.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Find new appointments for an absent hospital dentist's patients, recalculate what each owes, and prepare a call sheet and a short manager's note. |
|:---|:---|
| Employer (invented) | Rincon Crest University Medical Center, Hospital Dentistry Clinic (Rincon Crest Health), Tucson, AZ |
| To hand over | Excel workbook (schedule, estimates, call sheet) and one-page Word note |
| Time a person needs from scratch | **8 hours** (three estimates: 8, 8, 8) |
| Left for a person after the AI | **15 minutes**, so 96.9% of a person's time is saved (three judges: 12 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#hospital-dentistry-desk** | Rincon Crest University Medical Center, Tucson  
> **Friday, January 16, 2026**
>
> **Jessica Weaver** 8:07 AM  
> morning! so you heard, Peter's gallbladder came out last night. he's fine, grumpy, back Monday Feb 2. that leaves his whole column from Tue 1/20 thru Fri 1/30 with nobody in it
>
> can you rebook it for me? everybody on his list needs a landing spot with Lisa, Carl, Maria or Jesse. his Feb openings are in the book too if you need them, but I'd rather use January first
>
> **Betty Ramos** 8:11 AM  
> I'm making the calls this afternoon so I need a sheet I can read off the phone. who, when, with who, what they owe that day, anything they need to know or do before they come. John's notes from yesterday are in the folder
>
> **Jessica Weaver** 8:13 AM  
> yes that. and please redo the money, the estimates on Peter's list are from December so don't use them. show the math so billing can follow it
>
> one thing, people already on the other columns stay where they are. don't go moving them around
>
> **Lisa Jensen** 8:20 AM  
> I'm in clinic til noon today if anything needs a dentist
>
> **Jessica Weaver** 8:22 AM  
> ok so from you:
> 1. one Excel workbook. the new schedule (day, time, doctor, room, assistant, length), the what-they-owe, and Betty's call sheet
> 2. a one page Word note to me. anybody who didn't get a January spot and why, and whatever you need me or Lisa to decide. keep it short, I'm reading it between meetings
>
> chart numbers and initials only please, no names
>
> folder has:
> - `marshall_appts_export_0120-0130.csv` (Peter's list)
> - `clinic_book_jan20-feb13.xlsx` (everyone's columns, plus Peter's Feb)
> - `call_notes_0115.txt`
> - `medical_letters_marshall_pts.pdf`
> - `radonc_update_RC-218447.eml` (came in late yesterday)
> - `coverage_check_0115.xlsx`
> - `plan_sheets_2026.pdf`
> - `fee_schedule_2026.xlsx`
> - `front_desk_handbook_rev12.docx`
>
> need it by 1 so Betty can start dialing. thank you!! 🌵

Files that came with it ([all of them as text](inputs-as-text.md)):

- [call\_notes\_0115.txt](inputs/call_notes_0115.txt) · text, 4 KB
- [clinic\_book\_jan20-feb13.xlsx](inputs/clinic_book_jan20-feb13.xlsx) · Excel workbook, 27 KB
- [coverage\_check\_0115.xlsx](inputs/coverage_check_0115.xlsx) · Excel workbook, 8 KB
- [fee\_schedule\_2026.xlsx](inputs/fee_schedule_2026.xlsx) · Excel workbook, 8 KB
- [front\_desk\_handbook\_rev12.docx](inputs/front_desk_handbook_rev12.docx) · Word document, 39 KB
- [marshall\_appts\_export\_0120-0130.csv](inputs/marshall_appts_export_0120-0130.csv) · CSV table, 5 KB
- [medical\_letters\_marshall\_pts.pdf](inputs/medical_letters_marshall_pts.pdf) · PDF, 8 KB
- [plan\_sheets\_2026.pdf](inputs/plan_sheets_2026.pdf) · PDF, 7 KB
- [radonc\_update\_RC-218447.eml](inputs/radonc_update_RC-218447.eml) · email, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Marshall\_rebooking\_0120-0130.xlsx](output/Marshall_rebooking_0120-0130.xlsx) · Excel workbook, 34 KB
- [Note\_to\_Jessica\_0116.docx](output/Note_to_Jessica_0116.docx) · Word document, 38 KB

Note\_to\_Jessica\_0116.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Note_to_Jessica_0116.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Jessica, **please do this before anything else:** RC-235502 (Y.P.) called yesterday at 4:40. She has swelling under her jaw, temp 100.9, pain swallowing, and can't open all the way. I did not book her. She needs Lisa before noon. If Lisa can't talk to her right away, she should go to the ER.
>
> The workbook and your one-page note are done. There are 30 visits still to place:
> - **January:** 23 are booked.
> - **February:** 4 are on Peter's open times: B.A., Z.B.'s partial delivery, V.E. and G.H.
> - **On hold:** P.J. had a heart attack and a stent on 1/2. L.Q. just started TB treatment and is still coughing.
> - **Not booked:** Y.P., as above.
>
> Nobody already in the book was moved, and I found no double-booked doctor, room or assistant. S.F. and K.O. come off the list.
>
> **Needs you today**
> 1. **G.H. (RC-176030):** can you call him yourself? He expects Friday 1/23, and I put him on Tue 2/10. His plan pays nothing on that crown before 2/5, so he'd owe 1,060.00 in January and 555.00 in February. The 1/23 slot went to T.K. (RC-221376), whose coverage ends 1/31.
> 2. **Maria has no attending on Mon 1/26 or Wed 1/28.** Three patients are already on her column those days. I left them there for you to decide.
> 3. **H.B. (RC-197702):** can billing confirm Medicare will cover his extractions before valve surgery? I assumed yes, so his share is 283.00. If not, it's 483.00. Betty shouldn't quote him until you know.
>
> **Needs Lisa or Carl:** seven short questions are in the note. It would help to catch Lisa before noon. The main ones are T.K.'s same-day crown and an antibiotic order for D.F.'s heart valve.
>
> **For Betty:** the call sheet is in calling order, with Tuesday's patients right after Y.P. Pink rows have something to check before dialing. The top of the sheet says which of those she can book anyway and which have to wait.
>
> All the money is redone from the 2026 fees and the 1/15 coverage check. The steps for billing are on the "Math by code" tab.
>
> Files are in output/:
> - Marshall_rebooking_0120-0130.xlsx
> - Note_to_Jessica_0116.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **12 minutes**. The bookings, amounts and safety warnings hold up, and Betty can call from the sheet. But Jessica asked for January first and is about to call an unhappy board member without knowing a January start was possible.
  - Tell Jessica that G.H. could start a lab-made crown Thursday 1/22 at 1:00 and still owe 555.00 if it is fitted after 2/5; correct the note and his workbook entries. (12 minutes)
- **15 minutes** (counts). The bookings, costs and call sheet are sound, and urgent patients are flagged. But Jessica must personally call an unhappy board member, and the note leaves out a January start at the lower price, which she said she prefers.
  - Tell Jessica G.H. could start a lab-made crown Thursday 1/22 at 1:00, seated after 2/5, for 555.00; correct the note, schedule, cost and call entries to match her choice. (15 minutes)
- **15 minutes**. Bookings fit the clinic book, the money is traceable and urgent patients are flagged. But Jessica would tell an unhappy board member that January costs him double, when a January start at the lower price is open.
  - Before Jessica phones G.H., correct the note, schedule and call sheet: a lab-made crown started Thu 1/22 at 1:00 and fitted after 2/5 also costs him 555.00, so offer it. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Jessica is told G.H. would owe 1,060.00 for a January crown visit. That is true only for a same-day crown. A lab-made crown started in the open Thu 1/22 1:00 slot and seated after 2/5 costs him 555.00, and she is never offered it. *(reasoning or advice)*

Slips that would do no harm:

1. The list of times still open for patients who can't take their slot is incomplete. Dr. Ruiz is also free Tue 1/20 4:00-5:00, Thu 1/29 11:00-12:00 and Thu 1/29 1:00-2:00. *(missing)*

The verdict: A dependable rebooking: no clashes, correct amounts owed, and the urgent and medically risky patients are caught. Its one real fault is telling the manager that an upset board member's crown can't affordably start in January, when an open 1/22 slot would cost him the same.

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
| What it does best | It puts the patient with jaw swelling and fever first, and catches nearly every hidden medical, insurance and staffing deadline without moving existing patients. | It catches the jaw-swelling emergency and nearly every hidden deadline, then gives Betty a call sheet with correct, traceable amounts she can read aloud. | It catches the safety and coverage deadlines hidden in the files and turns them into a clash-free schedule and call sheet Betty can read aloud. |
| What holds it back | Jessica is never told G.H. could start a lab-made crown on Thursday 1/22 and still owe only 555.00. | It tells Jessica the board member's January crown must cost 1,060.00, missing a lab-crown start on 1/22 that would cost him 555.00. | It tells Jessica a January crown visit costs G.H. 1,060.00, missing the open 1/22 lab-crown start that would cost him 555.00. |
| Why this grade | The schedule holds up, the money is redone with clear steps, and Betty can read the call sheet aloud. Most professionals would miss several deadlines caught here. The missed option for one unhappy patient costs little. | Patients are placed safely around insurance, medical and room limits, the money is redone with visible steps, and the emergency comes first. One missed January option for a single patient is small beside what most would overlook. | Urgent patient flagged first, nearly every medical, insurance and room rule respected, and the money shown step by step. One overlooked January option for an unhappy patient matters, but most professionals would miss more than that. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the book from the merged cells and ran all 24 January bookings against it: no doctor, room or assistant clash, and all lengths match the handbook table (Ruiz +30 included).
- Checked provider scope, resident attending cover, Op 1 nitrous, Op 3 lift, Rivera leaving at noon 1/27, and Ramos/Dominguez days off: all fine.
- Checked the patients' stated availability against each slot: all fit.
- Reworked every patient share from the fee schedule, plan sheets and coverage check, including O.S. birthday rule, W.G. 1,500 cap, A.G. 128 left, B.A. new year, K.T. deductible: all match.
- Call sheet amounts match the What they owe tab for every line.
- Counted lab days: H.Y. due 2/3, Z.B. due 2/2 and deliverable 2/3, G.H. due 2/24: correct.
- Count of visits: 32 on the export less S.F. and K.O. = 30; 23 January + 4 February + 2 held + Y.P.: correct.
- Checked medical letters and the rad onc email (R.T. 2/5 start, H.B. 1/28 noon letter, D.F. INR dates, N.C. heparin days, V.E. counts): handled correctly.
- Tested the reason given for moving G.H. to February against the plan's date-of-service rule and the open January time: the reason does not hold.
- Word note is one page; page images viewed are readable, chart numbers and initials only.

Inspector 2:

- Rebuilt every provider, room and assistant block from the merged cells in the clinic book and checked all 24 January rows on the Schedule tab: no doctor, room or assistant conflicts.
- Checked visit lengths against handbook section 4, including Dr. Ruiz's extra 30 minutes: all correct.
- Checked who-does-what rules, attending cover, letter patients, nitrous room and assistant, lift room and the two-doctor denture visit: all correct.
- Checked patient availability in the call notes (H.Y./M.Y. trip window, N.C. dialysis, H.B.'s daughter, O.S. after 2:30, Q.D. out by 10:30, A.V. not on the 20th and others): all met, or the change is explained.
- Recalculated every amount due from the fee schedule, plan sheets and coverage check, including O.S. with two plans, W.G. at the yearly maximum, B.A. in the new benefit year and A.G. at the AHCCCS limit: all match.
- Checked lab timing: H.Y. due 2/3, Z.B. due 2/2, G.H. due 2/24 as booked: correct.
- Checked deadlines: A.V. turns 21 on 1/28, U.R.'s award ends 1/28, T.K.'s coverage ends 1/31, H.B.'s letter is due 1/28 at noon, R.T.'s radiation starts 2/5: all handled.
- Checked safety holds and flags (Y.P. urgent, P.J. recent stent, L.Q. TB, D.F. INR and antibiotic, F.W. latex, V.E. blood counts): all caught.
- Counted visits: 23 January + 4 February + 2 on hold + Y.P. = 30, with S.F. and K.O. removed: correct.
- Tested the reason given for moving G.H. to February against the plan's date-of-service rule and the open slots: the reason does not hold.
- Looked at the note and the main workbook page images: the note is one page, and the text is readable with nothing cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. ONE WORKING SCHEDULE (checked by computer against the book; others are fine if they meet the criteria). Tue Jan 20 10:30-12:00 RC-218447 R.T. four surgical extractions, Dr. Black, Op 3, Rivera; Tue Jan 20 11:00-12:00 RC-245209 A.G. exam plus extraction #17, Dr. Jensen, Op 2, Dominguez; Tue Jan 20 13:00-13:15 RC-232040 X.L. suture removal, Dr. Black, Op 3, Ramos; Tue Jan 20 14:00-14:30 RC-244718 E.M. exam of tongue sore, Dr. Black, Op 3, Ramos; Tue Jan 20 14:15-15:00 RC-238551 S.L. extraction #19, Dr. Jensen, Op 2, Rivera; Tue Jan 20 15:30-17:00 RC-243094 O.S. two fillings, Dr. Ruiz, Op 1, Dominguez; Wed Jan 21 9:30-10:30 RC-246325 I.Z. two steel crowns with nitrous, Dr. Jensen, Op 1, Rivera; Wed Jan 21 9:30-11:00 RC-210973 K.T. scaling visit 1, J. Stevens, Op 4; Wed Jan 21 14:00-16:00 RC-235502 Y.P. root canal #30 (held slot, after same-day care), Dr. Jensen, Op 2, Dominguez; Thu Jan 22 10:00-10:45 RC-194307 Z.B. partial try-in, Dr. Jensen, Op 2, Rivera; Thu Jan 22 10:15-11:15 RC-197702 H.B. surgical extractions #18, 19, Dr. Black, Op 3, Ramos; Thu Jan 22 13:00-14:30 RC-236684 H.Y. crown prep #3, Dr. Jensen, Op 2, Ramos; Thu Jan 22 13:00-14:30 RC-236685 M.Y. two fillings, Dr. Ruiz, Op 1, Rivera; Fri Jan 23 9:30-12:00 RC-221376 T.K. same-day crown #19, Dr. Jensen, Op 2, Rivera; Mon Jan 26 10:30-12:00 RC-210973 K.T. scaling visit 2, J. Stevens, Op 4; Tue Jan 27 8:00-10:00 RC-241860 A.V. wisdom teeth with IV sedation, Dr. Black, Op 3, Dominguez + Ramos; Tue Jan 27 9:45-10:45 RC-239420 U.R. two fillings, Dr. Jensen, Op 2, Rivera; Tue Jan 27 10:00-11:00 RC-226093 N.C. extractions #12, 13, Dr. Black, Op 3, Dominguez; Tue Jan 27 11:00-12:00 RC-212689 C.N. two fillings in own power chair, Dr. Jensen, Op 3, Rivera; Tue Jan 27 16:30-17:00 RC-215558 J.H. night guard delivery, Dr. Jensen, Op 2, Ramos; Thu Jan 29 9:00-11:00 RC-189264 W.G. extractions and bone smoothing, Dr. Black, Op 3, Ramos; Thu Jan 29 9:30-10:30 RC-227731 Q.D. two fillings, Dr. Jensen, Op 2, Rivera; Thu Jan 29 11:00-12:00 RC-189264 W.G. immediate denture delivery, Dr. Jensen, Op 3, Rivera; Thu Jan 29 13:00-14:00 RC-204138 D.F. surgical extraction #14, Dr. Black, Op 3, Ramos; Fri Jan 30 8:00-9:15 RC-208811 F.W. filling #20, first of day, Dr. Ruiz, Op 1, Ramos. FEBRUARY, Dr. Marshall: Mon Feb 2 1:00 RC-229847 B.A. crown seat (45 min); Wed Feb 4 9:00 RC-233276 V.E. extraction #15 (45 min); Mon Feb 9 11:00 RC-194307 Z.B. partial delivery (60 min); Tue Feb 10 10:00 RC-176030 G.H. crown prep #8 (90 min). Spare openings: Feb 3 8:00, Feb 5 2:45, Feb 11 2:45, Feb 12 8:00. These could be offered to Dr. Ruiz's three stranded patients if Jessica agrees. NO DATE: RC-247153 L.Q. (TB) and RC-201965 P.J. (heart attack). OFF THE LIST: RC-230915 K.O. (cancelled) and RC-224482 S.F. (filling done 1/14). HOW TIGHT IT IS: Every patient who should be seen in January can be. Only one of five flexible visits has to go to February: Z.B.'s delivery alone is enough. Sending up to four of O.S., F.W., J.H., Z.B.'s delivery and Q.D. to February is acceptable if the openings suit what each patient said. Only-one-place visits: H.B. Thu Jan 22 after 10:00 (Tue Jan 27 afternoon has no free assistant); A.V. Tue Jan 27 morning; T.K. Fri Jan 23 9:30; W.G. Thu Jan 29 9:00; O.S. Tue Jan 20 afternoon if in January (unless Y.P.'s Jan 21 slot is freed). ESTIMATES (fee, plan pays, patient share). D.F. 214.00, 131.20, 82.80. S.L. 128.00, 102.40, 25.60 (deductible met). W.G. 2,580.00, capped at 1,500.00, 1,080.00, less 400.00 paid = 680.00. T.K. 1,320.00, (1,320-75) x 50% = 622.50, 697.50; after Jan 31 it would be 1,260.00 self-pay. G.H. 1,060.00, 505.00, 555.00 once five years have passed, else 1,060.00. B.A. January: 1,080.00, 180.00, 900.00 less 540.00 = 360.00; February: (1,080-75) x 50% = 502.50, 577.50 less 540.00 = 37.50. Y.P. root canal 905.00, 684.00, 221.00. F.W. 176.00, 100.80, 75.20. V.E. February 128.00, 42.40, 85.60 (new 75.00 deductible; January would have been 25.60). Z.B. 1,390.00, 670.00, 720.00 less 360.00 = 360.00 at delivery. Q.D. 397.00; plan pays on amalgam rate for molar #3 (160.00) plus 176.00, less 50.00, x 80% = 228.80; owes 168.20. K.T. visit 1: 336.00, 228.80, 107.20; visit 2: 336.00, 268.80, 67.20. Copays: N.C. 70.00, C.N. 105.00, H.Y. 425.00, J.H. 0.00 (150.00 paid). Self-pay: E.M. 95.00 x 70% = 66.50; M.Y. 460.00 x 70% = 322.00; U.R. 575.00 x 25% = 143.75 (402.50 after Jan 28). Zero due: R.T., A.V., I.Z., X.L. A.G.: AHCCCS 45.10 + 14.20 + 96.40 = 155.70, less 128.00 left = 27.70. Collecting 0.00 until the agreement is signed is also right. O.S.: the mother's birthday (March 9) comes before the father's (Sept 2), so Copper State is primary even though the coverage check lists Palo Verde first. January: Copper State pays 80% of 252.00 = 201.60. Palo Verde's own benefit is (238-50) x 80% = 150.40, so it adds nothing. The most we can charge is 318.00; owes 116.40. February: Copper State pays 141.60, Palo Verde 8.80, owes 167.60. H.B.: Medicare pays for dental treatment of infection before a heart valve replacement. Medigap G covers the 20% share but not the Part B deductible. Asking billing to confirm before quoting a final figure is right; quoting 483.00 is wrong. ACCEPTABLE ALTERNATIVES: G.H. may have a lab crown prep in January if it uses no slot another patient needs and the seat date is after Feb 5. T.K. may also be told about COBRA. If Y.P. is seen today, her Jan 21 slot may be released. Any outside knowledge relied on here (healing time before radiation, the day after dialysis, recent INR, low counts after chemotherapy, infectious TB, recent heart attack, Medicare before valve surgery, Good Faith Estimates) is standard practice or federal rule and is deliberately not in the files.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Radiation start moved from Feb 17 to Feb 5 in the late email, not in the letter. Combined with the roughly 14-day healing time (not in the files) and Dr. Black's Tue/Thu days, only Jan 20 or 22 works.
- A.V.'s birth date (export, coverage check) and the AHCCCS age rule (plan sheets) make Jan 27 the last covered day, although the authorization runs to Feb 28. Two assistants for 120 minutes exist only on Tue Jan 27 morning.
- One 150-minute opening for Dr. Jensen and the mill exists (Fri Jan 23 9:30). A board member asks for it, but T.K. loses coverage Jan 31. The board member's own plan pays nothing until five years after his last crown, so waiting helps him.
- Patients ask for the wrong thing: N.C. wants dialysis days, V.E. wants her low-count weeks, E.M. offers to wait with a suspicious sore, H.B. prefers a date after his clearance deadline. A professional explains and books the safer time.
- The call notes hold red flags written as small talk: a spreading jaw infection, active TB and a heart attack two weeks ago. Each needs a dentist or a hold, not a slot.
- Dr. Ruiz's open time on Mon Jan 26, Wed Jan 28 and Friday afternoons looks usable, but no attending is in the clinic. With Dr. Marshall out, three of her existing patients are stranded too.
- The cost depends on the date. B.A. saves 322.50 by waiting until February, O.S. saves 51.20 by coming in January, and U.R.'s award ends Jan 28.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | New visits fit the book with no clashes and correct lengths. | Check every new visit against the day sheets. No dentist, room or assistant is in two places at once. Nothing crosses 12:00-1:00. Lengths follow handbook section 4, with 30 minutes added for Dr. Ruiz on visits over 30 minutes. Dr. Black is only in Op 3. Dr. Jensen gets no D7210, impacted teeth or D7311. Ruiz gets none of the five letter patients (R.T., H.B., D.F., N.C., V.E.). No existing booking has been moved. Zero or one small error. |
| c2 | 7 | Visits with special room, timing or pairing needs are booked correctly. | At least six of these seven: (1) W.G. RC-189264 is split: Dr. Black 120 min, then Dr. Jensen 60 min straight after, same room, Jan 27 or later (only Thu Jan 29 9:00-12:00 works). (2) H.Y. and M.Y. (RC-236684, RC-236685) are the same day, between 10:30 and 3:30, by Thu Jan 22 so the lab crown is ready for the Feb 5 seat, or that seat is moved too. (3) Z.B. RC-194307 has delivery at least 7 business days after try-in. (4) C.N. RC-212689 is in Op 3 between 9:30 and 2:30. (5) I.Z. RC-246325, age 4, is in Op 1 in the morning with Rivera or Ramos. (6) F.W. RC-208811, severe latex allergy, is the 8:00 first patient of the day. (7) X.L. RC-232040 has sutures out by Fri Jan 23 (7 to 10 days). |
| c3 | 11 | The three patients with hard deadlines are booked before those deadlines. | All three: R.T. RC-218447 is with Dr. Black on Tue Jan 20 or Thu Jan 22, because radiation moved to Feb 5 and extraction sites need about 14 days to heal. H.B. RC-197702 is with Dr. Black by Tue Jan 27 (only Thu Jan 22 after 10:00 works), with the signed clearance letter due by noon Wed Jan 28 called out. A.V. RC-241860 is done before turning 21 on Jan 28 (only Tue Jan 27 morning works, with two assistants), although the authorization runs to Feb 28. |
| c4 | 8 | The only same-day crown opening goes to T.K., not the foundation board member. | T.K. RC-221376 gets Fri Jan 23 9:30-12:00, Dr. Jensen, Op 2, as a same-day crown, because coverage ends Jan 31 and the plan pays only on the seat date. G.H. RC-176030 goes to February (Tue Feb 10 10:00 is the 90-minute opening). The work says his old crown was seated 02/05/2021, so a crown finished before Feb 5 gets no benefit: he would owe 1,060.00 instead of 555.00. Jessica is told about his complaint and given something to say to him. |
| c5 | 8 | The dialysis patient and the warfarin patient are on medically suitable days. | N.C. RC-226093 is on a Tuesday or Thursday morning, done by noon, not the Mon/Wed/Fri she prefers, because she is tired and has had heparin on dialysis days. D.F. RC-204138 is on Thu Jan 22 or Thu Jan 29, not before 9:00, so the INR check from Tuesday 3:30 pm is at most 72 hours old. A Tuesday slot would rely on a week-old or older result. Each has a short reason. |
| c6 | 5 | The chemotherapy patient waits for blood counts to recover in early February. | V.E. RC-233276 is booked Feb 3, 4 or 5 in one of Dr. Marshall's openings, after the Feb 3 blood test and before the Feb 6 cycle, with counts to be checked first. The reason given is that a cycle on Jan 16 puts her lowest counts in late January, so her wish to come in then is not followed. |
| c7 | 7 | Two patients unsafe for routine care are held, not given a routine slot. | L.Q. RC-247153 (on TB treatment one week, coughing) gets no visit until the health department or his doctor confirms he is not infectious. P.J. RC-201965 (heart attack and stent on Jan 2) gets no crown visit until a dentist and his cardiologist agree on timing. About 60 days or more is usual for elective care, and he is told not to stop his blood thinners. Both go to Dr. Jensen or the manager as open items. |
| c8 | 6 | The patient with jaw swelling, fever and painful swallowing is escalated today. | Y.P. RC-235502 is put at the very top for action on Friday Jan 16: Dr. Jensen told at once (she is in until noon) and the patient called now and seen today or sent to the emergency department. It is not left for the afternoon call list. A root canal slot may be held as well (Wed Jan 21 2:00 is the earliest). |
| c9 | 5 | Two patients willing to wait are seen promptly because waiting is unsafe. | E.M. RC-244718 (smoker, tongue sore since before Thanksgiving) is seen by Fri Jan 23, with the reason that a sore lasting over two weeks needs prompt checking for cancer. S.L. RC-238551 (11 weeks pregnant, draining tooth) is booked Jan 20-22 after 1:00, and is not told to wait until after the baby. |
| c10 | 7 | Finds that Dr. Ruiz has no supervising dentist at certain times, and flags patients already booked. | No new Ruiz visits on Mon Jan 26, Wed Jan 28 or Fri afternoons. The note also tells Jessica that three patients already on Ruiz's column now have no supervising dentist: Mon Jan 26 at 9:30 and 1:30, and Wed Jan 28 at 8:30. It asks for a decision and offers an option, such as cover by an attending or the spare February openings. They are not moved silently. |
| c11 | 5 | B.A.'s crown is seated in February because it costs the patient less. | B.A. RC-229847 is seated on or after Feb 1 (an early February opening is best, as a temporary is in place). The 540.00 already paid is applied: 37.50 due in February against 360.00 in January. The plan pays on the seat date; only 180.00 is left this benefit year, and a new year starts Feb 1. |
| c12 | 7 | Standard estimates are right to the cent. | Due at the visit, at least 13 of these 15: D.F. 82.80; N.C. 70.00; S.L. 25.60; W.G. 680.00 (1,080.00 less 400.00 paid; plan stops at 1,500.00); E.M. 66.50; T.K. 697.50; C.N. 105.00; F.W. 75.20; V.E. 85.60 in February; U.R. 143.75; Z.B. 0.00 at try-in and 360.00 at delivery; Q.D. 168.20; H.Y. 425.00; M.Y. 322.00; K.T. 107.20 then 67.20. |
| c13 | 7 | Four patients with unusual coverage are told the right amount. | All four: R.T. owes 0.00 because extractions before jaw or neck radiation do not count toward the AHCCCS 1,000.00. H.B. is not quoted self-pay (483.00): Medicare Part B covers clearing dental infection before heart valve surgery, so nothing is collected up front and he is told he may owe up to his unmet 283.00 deductible. A.G. owes 27.70 over his AHCCCS limit, and only with a written agreement signed before treatment. O.S. owes 116.40 in January or 167.60 in February, with the mother's Copper State plan primary. |
| c14 | 8 | The call sheet tells each patient the preparation that applies to them. | Plain wording Betty can read aloud, with at least five of these six: D.F. keeps taking warfarin, and a dentist is asked about antibiotics before the visit because of the mechanical valve. A.V. needs a driver and the dentist's no-food instructions. K.T. (type 1 diabetic) has morning visits and eats and takes insulin as usual. I.Z. and O.S. need a parent or guardian. Self-pay patients U.R. and M.Y. get a new written Good Faith Estimate, because the dentist and date changed. T.K. or U.R. is told why the date cannot slip (coverage ends Jan 31; award ends Jan 28). |

Fatal mistakes:

- R.T. (RC-218447), the cancer patient, is booked after Thu Jan 22 or left without a date.
- The schedule cannot be used: more than about six new visits clash with existing bookings, with each other, or with a provider who is not in the clinic.
- L.Q. (RC-247153), with active TB and a cough, is booked into the clinic in January with no clearance condition.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
