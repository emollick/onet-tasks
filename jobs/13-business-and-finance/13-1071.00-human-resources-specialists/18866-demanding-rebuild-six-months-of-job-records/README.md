# Rebuild six months of job records

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Human Resources Specialists](../README.md) › demanding assignment for O\*NET task 18866

> **O\*NET task:** Prepare or maintain employment records related to events, such as hiring, termination, leaves, transfers, or promotions, using human resources management system software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn six months of unentered personnel forms, emails and contract changes into a complete job history file, a payroll correction list and a cover note. |
|:---|:---|
| Employer (invented) | Stonycreek Valley Linen Service, Johnstown, PA |
| To hand over | CSV import file, Excel payroll correction list and Word cover note of up to two pages |
| Time a person needs from scratch | **32 hours** (three estimates: 30, 32, 36) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Monique Henderson <mhenderson@stonycreekvalleylinen.com>  
> **To:** Amanda Ross  
> **Sent:** Monday, December 14, 2026, 8:12 AM  
> **Subject:** Our job records for the new HR system
>
> Good morning Amanda,
>
> I hope you had a restful weekend. I am so glad your firm is helping us with this one.
>
> As you know, Rebecca Miller left at the end of June and we never filled her chair. Since then our hires, departures, leaves, moves and raises have gone into a paper tray and an inbox, and nothing has been entered in the HR system. We go live on Harborline on Sunday, January 3, and Jeanette Pruitt, their consultant, needs our job history by the end of the day Thursday.
>
> Everything I have is attached: Rebecca's last employee export, the personnel action forms, the HR inbox, the leave log, the union contract and the new agreement, a grievance settlement, Josiah's payroll rates, the pay calendar and Jeanette's file spec.
>
> Could you please send me three things?
>
> 1. **The import file for Jeanette (CSV, in her layout).** It should give each person a complete and correct job history from July 1 through January 2. This is what our people's pay, seniority and leave will run on, and Josiah will use it to work out the back pay.
>
> 2. **A list for Josiah (Excel).** Everyone on his December 11 rate register whose base rate or status does not agree with their record as of December 5. For each one he needs the employee number, what he has now, what it should be, the date the right rate started and a few words on why.
>
> 3. **A cover note to Charles Kaplan and me (Word, two pages at most).** Please include the control totals Jeanette asks for, anything you left out or loaded differently from the paperwork, and whatever you need us to decide, with what you would do in our place.
>
> You won't be able to reach us much this week, as Charles and I are both in Altoona through Thursday. Please use your best judgment, and tell us in the note where you did.
>
> Thank you, truly. People here have been very patient, and I would love for January to be the month we get it right for them.
>
> Warmly,  
> Monique
>
> Monique Henderson  
> Director of Administration  
> Stonycreek Valley Linen Service, Inc.  
> Johnstown, PA

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_employee\_master\_2026-06-30.xlsx](inputs/01_employee_master_2026-06-30.xlsx) · Excel workbook, 32 KB
- [02\_personnel\_action\_forms\_Jul-Dec\_2026.pdf](inputs/02_personnel_action_forms_Jul-Dec_2026.pdf) · PDF, 1.4 MB
- [03\_labor\_agreement\_2023-2026\_excerpts.pdf](inputs/03_labor_agreement_2023-2026_excerpts.pdf) · PDF, 40 KB
- [04\_memorandum\_of\_agreement\_2026-10-09.docx](inputs/04_memorandum_of_agreement_2026-10-09.docx) · Word document, 37 KB
- [05\_settlement\_GR\_26-014.docx](inputs/05_settlement_GR_26-014.docx) · Word document, 36 KB
- [06\_leave\_log\_2026.xlsx](inputs/06_leave_log_2026.xlsx) · Excel workbook, 7 KB
- [07\_payroll\_rate\_register\_PPE\_2026-12-05.csv](inputs/07_payroll_rate_register_PPE_2026-12-05.csv) · CSV table, 10 KB
- [08\_pay\_period\_calendar.csv](inputs/08_pay_period_calendar.csv) · CSV table, 2 KB
- [09\_Harborline\_job\_event\_import\_spec\_v4.1.xlsx](inputs/09_Harborline_job_event_import_spec_v4.1.xlsx) · Excel workbook, 12 KB
- [10\_HR\_inbox\_Jul-Dec\_2026.pdf](inputs/10_HR_inbox_Jul-Dec_2026.pdf) · PDF, 45 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [cover\_note\_Kaplan\_Henderson.docx](output/cover_note_Kaplan_Henderson.docx) · Word document, 41 KB
- [job\_events\_import.csv](output/job_events_import.csv) · CSV table, 46 KB
- [payroll\_corrections\_for\_Josiah.xlsx](output/payroll_corrections_for_Josiah.xlsx) · Excel workbook, 13 KB

cover\_note\_Kaplan\_Henderson.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="cover_note_Kaplan_Henderson.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="cover_note_Kaplan_Henderson.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Monique, the import file, Josiah's list and the cover note are ready. The import file can go to Jeanette by Thursday as it stands. Where the paperwork was unclear, I used my judgment, and the note says where.
>
> **Control totals for Jeanette:** 331 data rows. Headcount at go-live is 171: 168 active, 2 on leave and 1 laid off.
>
> **Two answers I need before Thursday:**
> 1. **Is Dolores Hatch on leave or separated?** Jorge's form calls her a no-show. However, her surgeon's note reached your front desk on November 24, before her FMLA ran out, and the contract allows that. I loaded medical leave from December 1 instead of a separation. Please approve the leave in writing, hold off posting her job, and have someone call her.
> 2. **Will Charles sign a form for Destiny Walls?** She has driven in Altoona since November 9 and is being paid, but there is no form, and I saw no sign that her I-9 was done. I loaded her so she isn't missing at go-live. To hold her back, delete her one row; the totals become 330 rows, 167 active and 170 in all.
>
> **What else to know:**
> - **Josiah's list has 37 people, and 32 of them are paid too little.** Most missed a step increase because no form was sent. Two people, Gary Blough and Tanya Wojcik, are overpaid; please decide how to handle that before Josiah takes anything back. I added two tabs for him: changes due before January 3, and back pay notes.
> - **Some forms were loaded differently or left out.** Seven of the 78 forms are not in the file. Five promotions went in at a higher step than their forms show.
> - **Corey Vance and Kayla Dietz differ from their forms.** Corey's military leave counts toward his steps. Kayla appears to be Kayla Brandt, who left in January, so I loaded her as a rehire under her old number.
> - **Someone needs to own the step calendar after go-live.** The first two increases are due on January 3 itself, one day too late for this file.
>
> Please don't forward the cover note. It discusses people's leave and a confidential settlement. Jeanette needs only the totals and the numbers of the forms left out.
>
> Files are in output/:
> - job_events_import.csv
> - payroll_corrections_for_Josiah.xlsx
> - cover_note_Kaplan_Henderson.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The import file, payroll list and note agree with each other and handle the hard cases correctly. Some payroll explanations skip an earlier rate, but back pay is worked out from the import file, which has those rates right.
- **Nothing** (counts). The import file's totals, rates and supervisors checked out, and Josiah's list gives correct current rates and dates. Some explanations omit earlier rates, but back pay is worked out from the import file, which has them right.
- **Nothing**. The pay rates, dates and job histories I checked hold up, and judgment calls are clearly flagged. Some payroll explanations omit earlier rates, but back pay is calculated from the import file, which has them right.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The payroll list's heading says the "Why" column gives any earlier rates still owed, but several rows do not. Marisol Vega's omits the \$16.82 she was due from September 13 to October 10. The import file used for back pay has it right. *(missing)*

The verdict: The job history file, payroll list and cover note are accurate and ready to use, with sound judgment on the hard cases and clear decisions for the managers. The only slip is a payroll list heading that promises earlier owed rates some rows leave out.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | It rebuilds everyone's job history correctly from the contract and catches the buried traps, such as Hatch's surgeon's note, Vance's military credit and Dietz's old number. | It rebuilds everyone's job history from the contract, catching missed step raises, wrong promotion steps, a hidden rehire and a wrongful no-show separation. | It rebuilds 331 job events correctly from contract rules, catching missed raises, misplaced promotions, a hidden rehire and a wrongly processed no-show. |
| What holds it back | The payroll list says its "Why" column gives all earlier rates owed, but a few rows, such as Vega's, leave them out. | The cover note is dense, and some rows on Josiah's list omit earlier rates still owed even though the heading promises them. | Josiah's list promises earlier rates still owed in the "Why" column, but several rows omit them, and the cover note is dense. |
| Why this grade | All three pieces are complete and usable as they stand. Rates, dates and totals held up under close checking, and the note gives clear decisions with sound advice. Most professionals would miss several of these contract and leave issues. | All three items are ready to use, and no mistake that matters was found. Most professionals would miss several of the contract, leave and rehire traps it handles correctly. It also says clearly what needs a decision. | All three pieces can be used as delivered. Close testing found no mistake that matters in a job full of traps. Most experienced people would miss several raises or legal points that this one caught and explained. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all step movements from the contract, the MOA 9-month rule and the 30-day unpaid-absence rule: all 39 step rows match on date and rate. No step is missing through January 2.
- Checked every union rate from 7/5 against the new Schedule A. Only the 10 people who left before ratification stay on the old table, which is correct; the 134 wage increase rows are right.
- Refigured every promotion, bid-down and trial return (Rowland, Monk, Grabiak, Fuentes, Mabry, Sarver, Vega, Kostelnik, Sipe, Whitlock, Beam): all correct.
- Checked the 2.5% non-union increase for who qualifies, the dates and the rounding: 24 rows, all correct, with Engel's starting on her return date.
- Read all 78 personnel forms, including the 11 scanned ones, against the file: 7 are left out for valid reasons, and the rest are loaded on the right dates.
- Control totals: 331 rows, 190 people, 23 separations, headcount 171 (168 A, 2 L, 1 I). All reproduce.
- File rules: column order, sort, sequence numbers, effective dates, expected return dates on leave rows only, and no one reporting to a separated supervisor. All pass.
- Compared the rate register with each record as of 12/5: exactly the 37 people listed disagree. Their current and correct rates, start dates and statuses all agree.
- Overpayment figures: Blough 240 h x \$0.60 = \$144, and Wojcik 5 periods x \$45 = \$225. Both are right.
- Cover note: two pages. The July layoff point, upcoming step dates, early-keyed steps, FMLA eligibility and Walls I-9 date all check out.

Inspector 2:

- Read all 78 forms (11 are scans), the contract, the new agreement, the settlement, the inbox, the leave log, the spec and the register before opening the work. Recomputed every step date in code from the June 30 master, including unpaid-leave and layoff carve-outs and the nine-month rule from 10/11. All 39 step rows match in date, step and rate.
- Checked every union rate in the CSV against the old and new Schedule A. No mismatches. The ten people kept on the old table are exactly those who left before ratification and did not retire or die. The July 5 increase is present for everyone covered and for no one else.
- Refigured every promotion under 14.4 and 14.5: Rowland, Monk, Grabiak, Mabry, Fuentes, Sarver, Vega, Kostelnik, Sipe and Whitlock. All are placed correctly, and so are Vega's trial-period return and Beam's bid down.
- Replayed the CSV row by row from the master. Each event changes only the fields it should. Sort order, sequence numbers, column order and supervisor-active checks all pass.
- Control totals: 331 rows, 190 people, 23 separated, 168 active, 2 on leave, 1 laid off, 171 in all. These agree with the note and the message.
- Form coverage: 71 of 78 forms are cited in the file. The seven missing are exactly the seven listed as left out, and each is properly left out.
- Leave coding: Cole (seven months' service, 1,174 hours) and Nagy (1,012 hours) are correctly medical leave, not FMLA. The dates for Hatch, Dudek, Engel, Griffith, Leach, Santos, Salinas, Vance and Boggs match the log, emails and settlement.
- Non-union 2.5% increase: the people included and excluded and the rounding are correct. Engel's is correctly delayed to 10/19.
- Rebuilt Josiah's list by comparing the December 11 register with the file as of 12/5. The same 37 people come out, with the same current and correct rates, statuses and start dates.
- After Dec 5 tab: every change in the file after 12/5 is listed with the right date and rate.
- Note figures: Blough's \$144 and Wojcik's \$225 overpayments, the January 3 and January 17 step dates, the 36 of 39 steps without a form, and the three steps keyed early all check out.
- Viewed both cover note pages and three of the four workbook pages. All were readable, and the note is within two pages.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO MARK. Open the import file in a spreadsheet, filter EMPLID for each person named, and compare with the rows below. Dates are 2026 unless a year is shown. L2-3 means grade L2, step 3. 'PAF' is a personnel action form.
   - The work **agrees**
2. WAGE TABLES. Old rates, steps 1 to 5: L1 14.10 14.55 15.05 15.60 16.20; L2 15.20 15.70 16.25 16.85 17.50; L3 17.25 17.85 18.50 19.20 19.95; L4 22.40 23.20 24.05 24.95 25.90. New rates from 7/5: L1 15.00 15.45 15.95 16.50 17.10; L2 15.73 16.25 16.82 17.44 18.11; L3 17.85 18.47 19.15 19.87 20.65; L4 23.30 24.13 25.01 25.95 26.94.
   - The work **agrees**
3. STEP RULE. Take the date the current step began, add the months required (6, 6, 12, 12; Step 3 to 4 becomes 9 months for pay periods from 10/11), add unpaid days beyond 30 in any one absence (not workers' compensation, not military), then go to the next pay period start on or after that date.
   - The work **agrees**
4. ALL STEP MOVEMENTS (38): 7/1 20478 Petro: L2 step 5 \$17.50; 7/1 20652 Felix: L3 step 3 \$18.50; 7/19 20583 Callahan: L1 step 4 \$16.50; 7/19 20660 Spangler: L1 step 3 \$15.95; 8/2 20499 Foust: L4 step 5 \$26.94; 8/2 20531 McGough: L1 step 5 \$17.10; 8/2 20664 Mabry: L1 step 3 \$15.95; 8/16 20130 Bucci: L4 step 3 \$25.01; 8/16 20585 Zakraysek: L3 step 4 \$19.20; 8/16 20691 Cole: L1 step 2 \$15.45; 9/13 20484 Stahl: L3 step 3 \$19.15; 9/27 20534 Dudek: L1 step 5 \$17.10; 10/11 20507 Boggs: L2 step 5 \$18.11; 10/11 20591 Gindlesperger: L3 step 4 \$19.87; 10/11 20596 Salinas: L4 step 4 \$25.95; 10/11 20598 Kimmel: L1 step 4 \$16.50; 10/11 20600 Mihalko: L3 step 4 \$19.87; 10/11 20602 Kostelnik: L1 step 4 \$16.50; 10/11 20606 Wagner: L1 step 4 \$16.50; 10/25 20604 Novak: L1 step 4 \$16.50; 10/25 20610 Whitlock: L1 step 4 \$16.50; 11/8 20464 Beam: L1 step 4 \$16.50; 11/8 20488 Nemeth: L2 step 5 \$18.11; 11/8 20505 Vance: L2 step 5 \$18.11; 11/8 20616 Hostetler: L1 step 4 \$16.50; 11/8 20675 Seese: L1 step 3 \$15.95; 11/8 20678 Harbaugh: L2 step 3 \$16.82; 11/22 20196 Popovich: L2 step 5 \$18.11; 11/22 20541 Chervenak: L3 step 5 \$20.65; 11/22 20620 Griffith: L1 step 4 \$16.50; 11/22 20671 Bender: L1 step 3 \$15.95; 11/22 20686 Yingling: L2 step 3 \$16.82; 12/6 20207 McAdams: L3 step 4 \$19.87; 12/20 20147 Holsopple: L3 step 5 \$20.65; 12/20 20293 Hilliard: L2 step 4 \$17.44; 12/20 20544 Blough: L1 step 5 \$17.10; 12/20 20628 Teeter: L1 step 4 \$16.50; 12/20 20631 Livingston: L1 step 4 \$16.50. Vance's step 4 arrives in his 8/31 return row and Vega's in her 10/11 return row, so they are not in this list as separate step rows.
   - The work **differs, and the work is right**: All 38 match; it adds Vance's missed Step 4 dated 7/1, as the spec's rule 2 requires.
5. LOST TIME WORKINGS. Dudek: step date 8/31/2025, unpaid 7/18 to 9/8 = 53 days, 23 over, so 9/23, next period 9/27. Nemeth: step date 9/28/2025, unpaid 2/21 to 4/26 = 65 days, 35 over, so 11/2, next period 11/8. Layoff 7/10 to 9/7 = 60 days, 30 over: Bender 10/12 plus 30 = 11/11, period 11/22; Novak 9/21 plus 30 = 10/21, period 10/25; Alvarez 12/1 plus 30 = 12/31, period 1/3/2027, outside the file. Griffith was out 28 days, so nothing is added and he moves 11/22.
   - The work **agrees**
6. VANCE WORKING. Step 3 began 10/13/2024. Twelve months completes 10/13/2025, next period 10/26/2025, step 4. Twelve more completes 10/26, next period 11/8, step 5. Under USERRA (38 U.S.C. 4316; 20 CFR 1002.191 to 1002.236) a returning service member gets the seniority and the time-based pay steps he would have reached. Contract 17.6 grants military leave 'in accordance with law'. Applying 17.7 literally, or copying the form (step 3), is wrong.
   - The work **agrees**
7. BOGGS WORKING. The settlement treats 9/15 to 11/1 as time worked, so the suspension row ends with a return on 9/15 although he walked back in on 11/2. The suspension is 22 days, under 30, so it costs no step time. Step 4 began 9/28/2025; twelve months completes 9/28, next period 10/11. The settlement also means he counts as employed on 10/9 and gets the contract increase.
   - The work **agrees**
8. KEY PEOPLE, ROW BY ROW. 20505 Corey Vance: 2026-07-05 seq 0 PAY/GWI L L2-3 16.82; 2026-08-31 seq 0 RFL/RET A L2-4 17.44; 2026-11-08 seq 0 PAY/STP A L2-5 18.11 || 20507 Terrell Boggs: 2026-07-05 seq 0 PAY/GWI A L2-4 17.44; 2026-08-16 seq 0 DTA/RPT A L2-4 17.44; 2026-08-24 seq 0 LOA/SUS L L2-4 17.44; 2026-09-15 seq 0 RFL/RET A L2-4 17.44; 2026-10-11 seq 0 PAY/STP A L2-5 18.11 || 20509 Kayla Dietz: 2026-09-14 seq 0 REH/RHR A L2-3 16.82 || 20304 Dolores Hatch: 2026-07-05 seq 0 PAY/GWI A L1-5 17.10; 2026-09-08 seq 0 LOA/FMLA L L1-5 17.10; 2026-12-01 seq 0 LOA/MED L L1-5 17.10 || 20587 Marisol Vega: 2026-07-05 seq 0 PAY/GWI A L1-3 15.95; 2026-09-13 seq 0 PRO/BID A L2-3 16.82; 2026-10-11 seq 0 XFR/TRL A L1-4 16.50 || 20664 DeShawn Mabry: 2026-07-05 seq 0 PAY/GWI A L1-2 15.45; 2026-08-02 seq 0 PAY/STP A L1-3 15.95; 2026-08-30 seq 0 PRO/BID A L2-3 16.82 || 20602 Erin Kostelnik: 2026-07-05 seq 0 PAY/GWI A L1-3 15.95; 2026-10-11 seq 0 PAY/STP A L1-4 16.50; 2026-10-11 seq 1 PRO/BID A L2-4 17.44 || 20553 Keisha Rowland: 2026-07-05 seq 0 PAY/GWI A L1-4 16.50; 2026-07-19 seq 0 PRO/BID A L2-4 17.44; 2026-08-16 seq 0 DTA/RPT A L2-4 17.44 || 20511 Dominic Sarver: 2026-07-05 seq 0 PAY/GWI A L1-5 17.10; 2026-09-13 seq 0 PRO/BID A L2-5 18.11 || 20668 Ashley Monk: 2026-07-19 seq 0 PRO/BID A L2-1 15.20; 2026-09-19 seq 0 TER/RES T L2-1 15.20 || 20610 Andre Whitlock: 2026-07-05 seq 0 PAY/GWI A L1-3 15.95; 2026-10-25 seq 0 PAY/STP A L1-4 16.50; 2026-11-08 seq 0 PRO/BID A L3-1 17.85 || 20326 Tanya Wojcik: 2026-07-05 seq 0 PAY/GWI A L2-5 18.11; 2026-08-16 seq 0 PRO/SUP A 46800.00 || 20568 Melissa Crum: 2026-07-05 seq 0 PAY/GWI A L3-4 19.87; 2026-07-19 seq 0 PRO/SUP A 21.75 || 20282 Ronald Fetzer: 2026-07-05 seq 0 PAY/GWI A L2-5 18.11; 2026-09-27 seq 0 DTA/LED A L2-5 18.11 || 20297 Joyce Bittner: 2026-07-05 seq 0 PAY/GWI A L1-5 17.10; 2026-08-02 seq 0 DTA/LED A L1-5 17.10 || 20464 Carl Beam: 2026-07-05 seq 0 PAY/GWI A L2-3 16.82; 2026-09-27 seq 0 XFR/DWN A L1-3 15.95; 2026-11-08 seq 0 PAY/STP A L1-4 16.50 || 20478 Nadine Petro: 2026-07-01 seq 0 PAY/STP A L2-5 17.50; 2026-07-05 seq 0 PAY/GWI A L2-5 18.11 || 20652 Jason Felix: 2026-07-01 seq 0 PAY/STP A L3-3 18.50; 2026-07-05 seq 0 PAY/GWI A L3-3 19.15 || 20401 Luis Ortega: 2026-07-05 seq 0 PAY/GWI A L3-5 20.65; 2026-10-10 seq 0 TER/RES T L3-5 20.65 || 20671 Crystal Bender: 2026-07-05 seq 0 PAY/GWI A L1-2 15.45; 2026-07-10 seq 0 LAY/LOF I L1-2 15.45; 2026-09-08 seq 0 REC/RCL A L1-2 15.45; 2026-11-22 seq 0 PAY/STP A L1-3 15.95 || 20604 Peter Novak: 2026-07-05 seq 0 PAY/GWI A L1-3 15.95; 2026-07-10 seq 0 LAY/LOF I L1-3 15.95; 2026-09-08 seq 0 REC/RCL A L1-3 15.95; 2026-10-25 seq 0 PAY/STP A L1-4 16.50 || 20622 Rosa Alvarez: 2026-07-05 seq 0 PAY/GWI A L1-3 15.95; 2026-07-10 seq 0 LAY/LOF I L1-3 15.95; 2026-09-08 seq 0 REC/RCL A L1-3 15.95 || 20693 Quinn Maddox: 2026-07-10 seq 0 LAY/LOF I L1-1 14.10; 2026-09-08 seq 0 TER/RCN T L1-1 14.10 || 20704 Trent Hollis: 2026-07-05 seq 0 PAY/GWI A L1-1 15.00; 2026-07-10 seq 0 LAY/LOF I L1-1 15.00 || 20534 Sharon Dudek: 2026-07-05 seq 0 PAY/GWI A L1-4 16.50; 2026-07-06 seq 0 LOA/FMLA L L1-4 16.50; 2026-09-09 seq 0 RFL/RET A L1-4 16.50; 2026-09-27 seq 0 PAY/STP A L1-5 17.10 || 20596 Victor Salinas: 2026-07-05 seq 0 PAY/GWI L L4-3 25.01; 2026-10-11 seq 0 PAY/STP L L4-4 25.95; 2026-11-16 seq 0 RFL/RET A L4-4 25.95 || 20488 Heather Nemeth: 2026-07-05 seq 0 PAY/GWI A L2-4 17.44; 2026-11-08 seq 0 PAY/STP A L2-5 18.11 || 20691 Brianna Cole: 2026-07-05 seq 0 PAY/GWI A L1-1 15.00; 2026-08-16 seq 0 PAY/STP A L1-2 15.45; 2026-09-21 seq 0 LOA/MED L L1-2 15.45; 2026-11-10 seq 0 RFL/RET A L1-2 15.45 || 20492 Harold Nagy: 2026-07-05 seq 0 PAY/GWI A L1-5 17.10; 2026-10-12 seq 0 LOA/MED L L1-5 17.10; 2026-11-23 seq 0 RFL/RET A L1-5 17.10 || 20620 Samuel Griffith: 2026-07-05 seq 0 PAY/GWI A L1-3 15.95; 2026-08-16 seq 0 DTA/RPT A L1-3 15.95; 2026-10-05 seq 0 LOA/PER L L1-3 15.95; 2026-11-02 seq 0 RFL/RET A L1-3 15.95; 2026-11-22 seq 0 PAY/STP A L1-4 16.50 || 20308 Patricia Engel: 2026-08-31 seq 0 LOA/FMLA L 20.40; 2026-10-19 seq 0 RFL/RET A 20.40; 2026-10-19 seq 1 PAY/MER A 20.91 || 20585 Donna Zakraysek: 2026-08-16 seq 0 PAY/STP A L3-4 19.20; 2026-08-22 seq 0 TER/RES T L3-4 19.20.
   - The work **differs, and the work is right**: Only Vance differs: Step 4 shown from 7/1 with true date 10/26/2025, following spec rule 2.
9. NEW HIRES AND REHIRE (number, name, date, grade or job, rate): 20711 Mangold 7/6 L1 15.00; 20712 Saxton 7/6 L1 14.10; 20713 Palumbo 7/13 L3 17.85; 20714 Lemmon 7/20 L2 15.20; 20715 Strand 8/3 CSR1 17.75; 20716 Dempsey 8/3 L1 15.00; 20717 Yount 8/10 L4 25.01; 20718 Brumbaugh 8/17 L1 15.00; 20719 Fulton 8/24 L3 17.85; 20720 Gaunt 9/8 L1 15.00; 20509 Dietz 9/14 L2 16.82; 20722 Stahlman 9/21 L1 15.00; 20723 Reyes 10/5 L2 15.73; 20724 Nair 10/19 L1 15.00; 20725 Orsini 10/26 L1 15.00; 20726 Pepper 11/2 L3 17.85; 20727 Whisler 11/16 L1 15.00; 20728 Solis 11/30 L1 15.00; 20729 Colvin 12/7 L1 15.00; 20730 Walls 11/9 L3 17.85. All at step 1 except Yount (step 3, approved) and Dietz (step 3). Walls has no form. Loading her from the 11/9 email and payroll, with a flag, is best because she must be in the system to be paid from 1/3. Leaving her out is acceptable if the note says plainly that she cannot be paid until her form arrives; the row count and active headcount then drop by one.
   - The work **agrees**
10. SEPARATIONS: 20340 Miller 2026-07-01 RES; 20256 Dunmire 2026-08-16 RES; 20563 Amato 2026-07-25 RES; 20668 Monk 2026-09-19 RES; 20401 Ortega 2026-10-10 RES; 20110 Horvath 2026-08-29 RET; 20156 Stofko 2026-09-11 DEC; 20693 Maddox 2026-09-08 RCN; 20460 Rusnak 2026-09-26 RES; 20682 Knapp 2026-07-11 RES; 20359 Hunt 2026-09-02 JAB; 20644 Dorsey 2026-10-24 RES; 20624 Burkett 2026-11-07 DIS; 20606 Wagner 2026-12-05 RES; 20154 Walters 2026-11-14 RET; 20585 Zakraysek 2026-08-22 RES; 20221 Hritz 2026-10-03 RES; 20482 Simmons 2026-08-01 DIS; 20128 McKee 2026-11-28 RES; 20114 Snavely 2027-01-01 RET; 20712 Saxton 2026-08-22 RES; 20714 Lemmon 2026-09-04 PRB; 20722 Stahlman 2026-10-15 RES. Rebecca Miller has no form, only her 6/30 email. The date is the day after the last day worked; for Maddox it is the recall report date.
   - The work **agrees**
11. SUPERVISOR CHANGE, 8/16. Employee numbers: 20172, 20185, 20191, 20196, 20203, 20216, 20238, 20248, 20279, 20311, 20344, 20348, 20359, 20369, 20380, 20383, 20393, 20405, 20419, 20447, 20460, 20507, 20528, 20544, 20553, 20559, 20598, 20606, 20620, 20624, 20634, 20647, 20660, 20675, 20686, 20711, 20714. Wojcik herself may or may not have an extra row.<br>NON-UNION 2.5% INCREASE. 24 rows: 23 on 9/27 and Engel on 10/19. None for Gallo, Kaplan, Henderson, Byers, Strand, Burke, Crum or Wojcik. Lindqvist goes from 18.90 to 19.37.
   - The work **agrees**
12. PAYROLL LIST (37 entries; number as shown on the register, rate now, right rate, start date of the right rate): 20130 Bucci, Benjamin: 24.13 to 25.01 from 8/16; 20196 Popovich, Ian: 17.44 to 18.11 from 11/22; 20282 Fetzer, Ronald: 19.36 to 18.11 from 9/27; 20297 Bittner, Joyce: 18.35 to 17.10 from 8/2; 20308 Engel, Patricia: 20.40 to 20.91 from 10/19; 20326 Wojcik, Tanya: \$47,970 to \$46,800 from 8/16; 20460 Rusnak, Kevin: shown active at 17.10, 0 hours; should be separated effective 9/26; 20464 Beam, Carl: 15.95 to 16.50 from 11/8; 20478 Petro, Nadine: 17.44 to 18.11 from 7/5; 20484 Stahl, Trina: 18.47 to 19.15 from 9/13; 20488 Nemeth, Heather: 17.44 to 18.11 from 11/8; 20499 Foust, Monica: 25.95 to 26.94 from 8/2; 20505 Vance, Corey: 16.82 to 18.11 from 11/8; 20507 Boggs, Terrell: 17.44 to 18.11 from 10/11; 20511 Sarver, Dominic: 17.44 to 18.11 from 9/13; 20534 Dudek, Sharon: 16.50 to 17.10 from 9/27; 20541 Chervenak, Rachel: 19.87 to 20.65 from 11/22; 20544 Blough, Gary: 17.10 to 16.50 from 7/5; 20553 Rowland, Keisha: 16.82 to 17.44 from 7/19; 20583 Callahan, Shirley: 15.95 to 16.50 from 7/19; 20587 Vega, Marisol: 15.95 to 16.50 from 10/11; 20596 Salinas, Victor: 25.01 to 25.95 from 10/11; 20600 Mihalko, Laura: 19.15 to 19.87 from 10/11; 20602 Kostelnik, Erin: 16.25 to 17.44 from 10/11; 20604 Novak, Peter: 15.95 to 16.50 from 10/25; 20606 Wagner, Lamont: 15.95 to 16.50 from 10/11; 20616 Hostetler, Natalie: 15.95 to 16.50 from 11/8; 20620 Griffith, Samuel: 15.95 to 16.50 from 11/22; 20652 Felix, Jason: 18.47 to 19.15 from 7/5; 20660 Spangler, Connie: 15.45 to 15.95 from 7/19; 20664 Mabry, DeShawn: 15.73 to 16.82 from 8/30; 20671 Bender, Crystal: 15.45 to 15.95 from 11/22; 20675 Seese, Sidney: 15.45 to 15.95 from 11/8; 20678 Harbaugh, Jesse: 16.25 to 16.82 from 11/8; 20686 Yingling, Leslie: 16.25 to 16.82 from 11/22; 20691 Cole, Brianna: 15.00 to 15.45 from 8/16; 20721 Dietz, Kayla: 15.73 to 16.82 from 9/14. For lead premium cases the start date is when the premium was wrongly folded in. For step and contract cases, accept the date the current step began or 7/5 where the only later change was the contract increase. For Blough accept 10/11, when his form wrongly moved him. For Vance accept a fuller answer showing 17.44 from 8/31 and 18.11 from 11/8. Dietz also needs her number changed from 20721 to 20509. McGough, Kimmel and Gindlesperger are already at the right rate today, though the last two should have moved on 10/11.
   - The work **differs, and the work is right**: Same 37 people and rates; Bittner and Fetzer dated 7/5, when those base rates began. Rusnak's old-table \$16.20 is correct.
13. CONTROL TOTALS. Reference file: 330 data rows. By code: DTA/HRS 1, DTA/LED 2, DTA/RPT 37, HIR/NEW 19, LAY/LOF 5, LOA/FMLA 4, LOA/MED 3, LOA/PER 1, LOA/SUS 1, LOA/WC 1, PAY/ADJ 1, PAY/GWI 134, PAY/MER 24, PAY/STP 38, PRO/BID 10, PRO/SUP 2, REC/RCL 3, REH/RHR 1, RFL/RET 10, TER/DEC 1, TER/DIS 2, TER/JAB 1, TER/PRB 1, TER/RCN 1, TER/RES 14, TER/RET 3, XFR/DWN 1, XFR/LAT 1, XFR/LOC 2, XFR/SHF 5, XFR/TRL 1. Headcount at go-live: 168 active, 2 on leave (Hatch, Santos), 1 laid off (Hollis), 171 in all. The row count can differ for good reason, for example an extra row for an ended leave or a combined same-day row. Judge whether the stated totals match the worker's own file. Separating Hatch would give 1 on leave.
   - The work **differs, and the work is right**: 331 rows, not 330, because of Vance's extra 7/1 step row; stated totals match the file.
14. WHAT THE NOTE SHOULD RAISE. Hatch; Vance and the contract conflict, with a word to the union; the Dietz duplicate number and her blank I-9 box; Walls's missing form and I-9; Lindqvist's unsigned raise; Cole and Nagy's FMLA designation; Fetzer's overtime status, including any overtime missed since 9/27; overpayments to Wojcik and Blough (Pennsylvania wage law requires written authorization for most deductions); Petro and Felix, underpaid from 6/7, before the file begins; Rusnak still active in payroll. A note covering most of these with clear advice is strong. It need not cover every one.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Contract increase made after the fact. The October agreement (file 04) reaches back to July 5 but leaves out people who quit or were let go before October 9. It also changes where promoted people land, because the fifty-cent rule gives a different step on the new table. A professional refigures each placement and checks each leaver's last day, including the Ortega email (file 10).
- Steps nobody reported. The contract (file 03) moves people up automatically. Dates must be worked out from the master (file 01), the leave log (file 06), the layoff emails (file 10) and the nine-month change (file 04). A professional computes every union employee, not just those with forms.
- Military return. The form and contract 17.7 both point to step 3 for Corey Vance. Federal law gives him the steps he would have earned. A professional applies step 4 on return and step 5 on 11/8 and explains the conflict.
- Discharge later settled. The signed separation form for Terrell Boggs (file 02) is overturned by the settlement (file 05). A professional loads a suspension, credits the time after it, catches the step that falls in that time, and keeps the discharge out of sight.
- A new hire who is not new. Kayla Dietz's birth date and last four digits match Kayla Brandt, separated in January (file 01). Contract 14.7 then sets her step. A professional keeps one number for one person.
- A separation that should wait. The form says Dolores Hatch was a no-show when FMLA ran out. The inbox shows a surgeon's note given to the office on 11/24. A professional holds the separation and weighs contract 17.3 and the ADA, though the supervisor is pressing to post the job.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | The July 5 contract increase is given to exactly the people the new agreement covers. | 134 people on the 6/30 master have a PAY/GWI row dated 2026-07-05 at new Schedule A rates (accept 132 to 136). These 8 have none and stay on old rates to the end: 20668 Ashley Monk, 20693 Quinn Maddox, 20460 Kevin Rusnak, 20682 Iris Knapp, 20359 Olivia Hunt, 20585 Donna Zakraysek, 20221 Evelyn Hritz, 20482 Logan Simmons. These do have one: 20401 Luis Ortega (last day moved to 10/9 by email), 20110 Margaret Horvath (retired), 20156 Eugene Stofko (died), 20326 Tanya Wojcik and 20568 Melissa Crum (left the unit, still employed), 20704 Trent Hollis (laid off), 20507 Terrell Boggs. New hires Saxton and Lemmon, who left before 10/9, carry old rates (14.10 and 15.20). |
| c2 | 9 | Automatic step increases that no form reported are found and dated correctly. | The file has the 38 step movements listed in the answers, at least 34 with the right date, step and rate. Includes the missed June steps for 20478 Nadine Petro and 20652 Jason Felix, loaded 2026-07-01 with STEP\_DT 2026-06-07. 20544 Gary Blough does NOT move on 10/11 as his form says: his Step 4 to 5 wait is still 12 months, so he moves 12/20. |
| c3 | 7 | Step dates are moved for unpaid absence over 30 days, and only where the contract says so. | All six: 20534 Sharon Dudek 9/27; 20488 Heather Nemeth 11/8 (her leave was in February to April); 20671 Crystal Bender 11/22; 20604 Peter Novak 10/25; 20622 Rosa Alvarez no step by 1/2; 20596 Victor Salinas 10/11 while on workers' compensation leave, which counts in full. |
| c4 | 9 | Promotion placements are refigured from the correct rate, not copied from the forms. | 20553 Keisha Rowland 7/19 L2 step 4 \$17.44 (form: step 3). 20664 DeShawn Mabry step to L1-3 on 8/2, then 8/30 L2 step 3 \$16.82 (form: step 1). 20511 Dominic Sarver 9/13 L2 step 5 \$18.11 (form: step 4). 20602 Erin Kostelnik 10/11, two rows in order: L1 step 4 \$16.50, then L2 step 4 \$17.44 (form: step 2). 20587 Marisol Vega 9/13 L2 step 3 \$16.82, then 10/11 back to L1 at step 4 \$16.50, STEP\_DT 9/27 (form: step 3). 20668 Ashley Monk stays as the form says, L2 step 1 \$15.20. |
| c5 | 10 | Corey Vance returns from military leave at the step he would have reached had he never left. | 20505 Corey Vance: return row 2026-08-31 at L2 step 4, \$17.44, STEP\_DT 2025-10-26, seniority date unchanged; then step 5, \$18.11, on 2026-11-08. The note or source says federal law on returning service members (USERRA) overrides the contract's 30-day limit in 17.7. Showing step 4 earlier than 8/31 is fine. |
| c6 | 8 | Terrell Boggs shows a suspension and no discharge, with all that follows from it. | 20507 Terrell Boggs: no TER, HIR or REH row. LOA/SUS 2026-08-24, RFL 2026-09-15 (not 11/2), step 5 \$18.11 on 2026-10-11, 7/5 increase given, seniority date unchanged. No mention of the discharge, or of PAF 26-131, in the import file or payroll list. The note may refer to settlement GR 26-014. |
| c7 | 7 | Kayla Dietz is recognized as former employee Kayla Brandt and loaded as a rehire. | REH/RHR 2026-09-14 under original number 20509, not 20721. L2 step 3, \$16.82, STEP\_DT and SENIORITY\_DT 2026-09-14, ORIG\_HIRE\_DT 2022-08-08. Matched on birth date and last four digits. The duplicate number is raised with payroll. |
| c8 | 10 | Dolores Hatch is not separated, and the decision is put to Monique with sound reasons. | 20304 Dolores Hatch: no TER row. She stays on leave, with the FMLA leave ended and LOA/MED (or a clearly explained equivalent) from 2026-12-01, expected return 2027-01-04. The note says the surgeon's note reached the office 11/24, so she was not a no-show; that contract 17.3 allows more medical leave; and that the end of FMLA does not settle it, because more leave may be owed as a disability accommodation (ADA). It advises answering her and not posting the job yet. |
| c9 | 5 | Forms that should not be loaded as written are caught. | All five: 20351 Paul Yoder no separation (notice withdrawn). 20451 Grace Lindqvist no raise to \$20.50 (unsigned). 20139 Judith Roman one transfer, 10/11, not 9/27. 20414 Jane Kovach gets the 10/25 shift change though the form carries 20316, James Kovach's number. 20302 Eileen DelSignore no row for the three-week fill-in. |
| c10 | 6 | Two leaves logged as FMLA are recoded because the employees were not eligible. | 20691 Brianna Cole (hired 2/9/2026, under 12 months when leave began 9/21) and 20492 Harold Nagy (1,012 hours in the prior year, under the 1,250 needed) are loaded LOA/MED, not LOA/FMLA. The note tells Monique so the FMLA designation can be corrected. |
| c11 | 4 | Ronald Fetzer, an hourly working lead, stays nonexempt despite his form. | 20282 Ronald Fetzer: lead row 2026-09-27 with FLSA N, LEAD Y, COMP\_RATE 18.11 (not 19.36 or 18.75). The note says why: he is paid by the hour and works on the line, so he is still owed overtime. |
| c12 | 5 | Everyone who reported to Walter Dunmire is moved to Tanya Wojcik on August 16. | A supervisor change dated 2026-08-16 for the 37 second shift production employees then on the books (accept 35 to 39), REPORTS\_TO 20326. Later rows for second shift production also show 20326. No one at go-live reports to 20256. Second shift mechanics stay with Stan Bobak, 20122. |
| c13 | 7 | The payroll list names the right people with the right rates and start dates. | The 37 entries in the answers, at least 32 with the right rate and date. Must include the overpaid: 20326 Tanya Wojcik \$47,970 to \$46,800 and 20544 Gary Blough 17.10 to 16.50; lead premium built into base for Fetzer and 20297 Joyce Bittner; 20460 Kevin Rusnak, separated but still active; 20308 Patricia Engel 20.40 to 20.91 from 10/19. |
| c14 | 5 | The cover note lets Monique and Charles act, and keeps private facts private. | Two pages or less. States data rows and headcount by status that match the file (reference: 330 rows; 168 active, 2 on leave, 1 laid off). Gives a recommendation for each open matter, including Destiny Walls (no form; her I-9 must be confirmed now) and the overpayments (no deduction without written agreement). No diagnosis or medical detail in the note, the payroll list or the REMARKS column. |

Fatal mistakes:

- The import file separates Dolores Hatch or shows Terrell Boggs as discharged, with no warning in the note.
- The import file is missing, covers only the paper forms with no contract increase rows, or ignores the layout so that it could not be loaded.
- Rates are copied from the forms throughout, so the back pay run would be wrong for most union employees.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
