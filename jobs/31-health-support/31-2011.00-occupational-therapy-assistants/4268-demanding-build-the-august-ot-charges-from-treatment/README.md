# Build the August OT charges from treatment notes

[All jobs](../../../README.md) › [Health support](../../README.md) › [Occupational Therapy Assistants](../README.md) › demanding assignment for O\*NET task 4268

> **O\*NET task:** Perform clerical duties, such as scheduling appointments, collecting data, or documenting health insurance billings.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a month of occupational therapy notes for 12 patients into an importable billing workbook and a one-page memo on what is going out, waiting or unbillable. |
|:---|:---|
| Employer (invented) | Inwood Hill Rehabilitation Agency, Inc., New York, NY |
| To hand over | Excel charge workbook and one-page Word memo |
| Time a person needs from scratch | **13 hours** (three estimates: 11, 13, 13) |
| Left for a person after the AI | **35 minutes**, so 95.5% of a person's time is saved (three judges: 30 minutes, 35 minutes, 43 minutes) |
| Mistakes that matter | **4** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ops meeting, Tues 9/8/26, 8:30. Notes: Betty Friedman, Director of Rehab**  
> Present: me, Ronald Boudreaux, John Murray, Chidi Allen, Ama Elliott. Frances Burns by phone.
>
> (Typed between this and my 10:00, sorry for the shorthand.)
>
> 1. Dyckman space: lease renewed, nothing needed.
> 2. Tablets are working again at Isham.
> 3. August OT charges. Still at zero. See action item.
>
> **ACTION ITEM: George Lane, COTA/L. Due Thurs 9/10, end of day.**
>
> George, I'm taking you off your Thursday caseload for this. None of the August OT minutes reached billing, so someone who can read a treatment note has to build the charges from the notes. All three sites, all 12 charts, dates of service 8/1 to 8/31.
>
> Everything is in the folder: notes by site, the paper log from the two days Isham's tablets were down, Chidi and Ama's plan tracker, and what Ronald sent Friday (his email says what's what).
>
> What I need back:
>
> - **The charge workbook (.xlsx)**, in Ronald's blank, his column headings left alone. *Charges* is what he imports and signs for Friday. *Not going* is every visit you're keeping off, with the reason, who has to fix it and what would clear it. *Totals* by chart.
> - **A one-page memo (.docx)** to Ronald and me, which he'll take to John Murray. Dollars going out, dollars waiting, anything we will never be able to bill, and who does what next. Most of these patients are on the books again this week, so also tell me if anything has to change before we see them.
>
> Every August visit should turn up in one place or the other. No-shows and cancellations don't need a row.
>
> Chidi, Ama, Natalie and Jeremy are all treating until Friday and I'm in the budget review, so make the calls you can from what's in the folder. Where it isn't yours to decide, say whose it is.
>
> Ronald asked again for a number he won't have to take back. John agreed.
>
> 4. Flu shot clinic 10/6, sign-up sheet at the front desk.
>
> Next meeting 9/22.
>
> Betty

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Boudreaux\_email\_090426.eml](inputs/Boudreaux_email_090426.eml) · email, 1 KB
- [Eligibility\_run\_090426.pdf](inputs/Eligibility_run_090426.pdf) · PDF, 5 KB
- [Isham\_paper\_log\_081926.png](inputs/Isham_paper_log_081926.png) · picture, 773 KB
- [OT\_charge\_import\_blank.xlsx](inputs/OT_charge_import_blank.xlsx) · Excel workbook, 6 KB
- [OT\_notes\_Bennett\_Aug2026.pdf](inputs/OT_notes_Bennett_Aug2026.pdf) · PDF, 10 KB
- [OT\_notes\_Dyckman\_Aug2026.pdf](inputs/OT_notes_Dyckman_Aug2026.pdf) · PDF, 16 KB
- [OT\_notes\_Isham\_Aug2026.pdf](inputs/OT_notes_Isham_Aug2026.pdf) · PDF, 14 KB
- [OT\_payer\_charge\_sheet\_2026.docx](inputs/OT_payer_charge_sheet_2026.docx) · Word document, 38 KB
- [OT\_plan\_tracker\_090426.xlsx](inputs/OT_plan_tracker_090426.xlsx) · Excel workbook, 8 KB
- [OT\_posted\_Jul2026.csv](inputs/OT_posted_Jul2026.csv) · CSV table, 13 KB
- [PT\_posted\_Aug2026.csv](inputs/PT_posted_Aug2026.csv) · CSV table, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_August\_OT\_charges.docx](output/Memo_August_OT_charges.docx) · Word document, 38 KB
- [OT\_charges\_Aug2026.xlsx](output/OT_charges_Aug2026.xlsx) · Excel workbook, 29 KB

Memo\_August\_OT\_charges.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_August_OT_charges.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Betty, the August OT charge workbook and the one-page memo are done. **\$8,203.85 is ready for Ronald to import by Friday noon.**
>
> | | Visits | At sheet rates |
> |---|---|---|
> | Going | 79 | \$8,203.85 |
> | Waiting | 20 | \$2,231.15 |
> | Never billable | 6 | \$576.30 |
> | All August visits | 105 | \$11,011.30 |
>
> **Change before the next visit**
> - **D.K. (next 9/10):** Stop. She has had an open home health episode since 8/12, so Medicare won't pay us for her OT. That is why five of her visits can never be billed.
> - **H.B. (next 9/14):** Stop. This batch uses the last of his 12 Harbor visits.
> - **V.D. (next 9/10):** Ama should see her, not a COTA.
> - **E.S. and M.O. (both 9/10):** Ama owes E.S. a progress report, and his plan ends 9/13. Both will cross the \$2,480 Medicare threshold at their next visit, so each needs Ama's written justification (KX) first.
>
> The memo covers T.G., L.V. and the other progress reports coming due.
>
> **Not mine to decide**
> - **Ama:** whether V.D.'s eight visits (\$857.50) needed a therapist. The notes don't show it, so I held all eight.
> - **Jeremy:** the correct times on 8/20. M.O. and J.F. are both charted one-to-one with him for the same 16 minutes.
> - **Ama and Frances:** T.G.'s joint session on 8/11. PT already billed that half hour, so I sent only the OT time before it.
>
> **Calls Ronald should check before he signs**
> - **A.P. (\$891.10)** goes without a signed plan. Medicare accepts a signed referral plus proof we sent the first plan on time. I only have the tracker for both, so he should have the papers in hand.
> - **E.S., 8/4 to 8/13 (\$470.85)** goes because those visits fall within 10 treatment days of Ama's last report. If Ronald wants her late report in first, the batch is \$7,733.00.
> - **Harbor:** I assumed Chidi writes the request for more visits and Ronald's office sends it.
>
> **One question for you:** who else was in the Wednesday group? The notes say four people, but only R.M. and S.N. have charts in the folder. If the other two are our OT patients, their August charges are missing.
>
> I added a fourth tab, *Check*, showing the minutes, units and reasoning for each visit. Ronald's headings are unchanged.
>
> Files are in /work/output:
> - OT_charges_Aug2026.xlsx
> - Memo_August_OT_charges.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The charges are carefully built and nearly all sound. But one \$76.50 visit is going out with a question still open, against the billing office's own rule, and this week's deadlines are too vague to act on.
  - Move T.G.'s August 11 visit from the charges to the held list, call the shared half hour undecided rather than never billable, and correct every total in workbook, memo and message. (18 minutes)
  - Replace the memo's vague progress-report line with dates and names: Chidi sees A.P. and Ama sees M.O. on September 10; S.N.'s was due September 9. (8 minutes)
  - Say in the memo and message that E.S. and M.O. probably passed Medicare's yearly limit on September 8, so those charges need Ama's written justification too. (4 minutes)
- **35 minutes** (counts). The charges are carefully built and nearly all can go. But one visit breaks billing's own rule about open questions, which changes the total Ronald signs for, and this week's deadlines are too vague for the therapists to act on.
  - Move T.G.'s August 11 visit (\$76.50) to the waiting list, call the shared half hour undecided, not never billable, and correct the totals in workbook, memo and message. (20 minutes)
  - In the memo, name who must write each progress report and when: Chidi for A.P. and Ama for M.O. on September 10; S.N.'s was due September 9. (10 minutes)
  - Say that E.S. and M.O. probably crossed Medicare's yearly threshold on September 8, so charges from that day also need Ama's written justification. (5 minutes)
- **43 minutes**. The charges are carefully built and nearly all can stand. But one visit breaks the billing office's own hold rule, which changes the total Ronald signs for, and the memo is unclear or wrong on some urgent patient steps.
  - Move T.G.'s 8/11 visit from the charges being sent to the waiting list, then correct every total in the workbook, memo and message. (20 minutes)
  - Change the memo so T.G.'s \$82.20 shared session is undecided, not never billable, and name Ama and Frances as the ones to settle it. (7 minutes)
  - Replace the memo's vague progress report line with each patient's due date and named therapist, including A.P. and M.O. on 9/10 and S.N. on 9/9. (10 minutes)
  - Correct the warning for E.S. and M.O.: their 9/8 visits probably crossed Medicare's limit already, so those charges need Ama's written justification too. (6 minutes)

### Confirmed mistakes

Mistakes that matter:

1. T.G.'s 8/11 visit is sent for \$76.50 although the message says the shared half hour with physical therapy is still for the two therapists to decide. The billing rules say a visit with any open part waits whole, so it should be held. *(reasoning or advice)*
2. The memo tells billing that T.G.'s \$82.20 for the shared session can never be billed, while the message calls it undecided. The memo should say the question is open and list it among the items to check before signing. *(reasoning or advice)*
3. Progress reports due this week are squeezed into one line, 'first visit after August' or 'second', with no dates or named therapist. It should say Chidi must see A.P. and Ama must see M.O. on 9/10, and that S.N.'s fell due 9/9. *(missing)*
4. The message says E.S. and M.O. will cross Medicare's \$2,480 threshold at their 9/10 visit. Both were also booked 9/8, and an ordinary visit that day would already have crossed it, so the 9/8 charges need the justification too. *(fact or figure)*

The verdict: The charge workbook is careful and almost entirely accurate, and the memo is clear about dollars and who acts. However, one shared-session visit is billed when it should wait, and this week's therapist report deadlines are too vague to act on.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | better | better | better |
| What it does best | It accounts for all 105 visits and catches the hidden billing traps, such as the open home health episode, with a reason for each visit. | It catches nearly every billing trap in 105 visits, from the home health episode to overlapping one-to-one times, and names who must fix each one. | It accounts for all 105 visits with correct units and modifiers, and catches the costly traps: home health, authorization limit, overlapping sessions and unskilled care. |
| What holds it back | It sends T.G.'s 8/11 visit for \$76.50 while the shared session is unsettled, and the memo calls that \$82.20 never billable. | It sends T.G.'s 8/11 visit for \$76.50 while the shared session is still undecided, and the memo calls that \$82.20 never billable. | T.G.'s 8/11 visit goes out for \$76.50 while its shared session is undecided, and the memo calls that \$82.20 permanently lost. |
| Why this grade | Nearly every charge, hold and reason stands up, and the one-page memo is usable as is. One \$76.50 visit should have waited and some report dates are vague, but most professionals would miss more. | Every August visit is accounted for, and the hard Medicare and insurer rules are nearly all applied correctly. One \$76.50 visit should have waited and the progress report dates are vague, but most experienced assistants would miss more. | Nearly every charge stands up and each held visit has a reason, an owner and a fix. One \$76.50 visit should have waited and some follow-up dates are vague, but most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Parsed all note entries from the three sites plus the paper log: 107 entries, 2 of them no-show or cancelled, so 105 visits. All 105 appear exactly once, 79 in Charges and 26 in Not going.
- Recalculated units for every visit: CMS 8-minute rule for Medicare and Harbor, per-code midpoint and 4-unit cap for Tri-Borough. All match; the only difference from the raw count is the C.W. 8/17 fifth unit, correctly dropped.
- Checked the minute corrections: R.M. 8/31 typo (21 to 12), S.N. 8/24 phone time, A.P. 8/27 hall wait, the paper log's crossed-out line, and the T.G. 8/11 joint session with PT. All handled correctly.
- Checked the CO modifier on shared visits (R.M. 8/10, 8/12, 8/17, 8/19; S.N. 8/12, 8/17, 8/19; A.P. 8/13, 8/18; H.B. 8/17; J.F. 8/18; L.V. 8/19; E.S. 8/11; M.O. 8/18). All correct, and CO is left off for Tri-Borough.
- Checked 59 against the code-pair table for every visit going out. Present where needed and absent where not.
- Rebuilt the running OT totals with pending July added for R.M. (1,155.55) and J.F. (837.50). R.M. crosses \$2,480 on 8/17, V.D. on 8/13; E.S. has \$77.05 left and M.O. \$28.35. All match.
- Checked rates, line amounts, duplicate rows and the Totals formulas: \$8,203.85 going, \$2,231.15 held, \$576.30 never billed, \$11,011.30 overall. All tie across the workbook, memo and message.
- Checked coverage rules: D.K. home health from 8/12, H.B. 12-visit authorization (6 in July plus 6 in August), T.G. renewal unsigned, A.P. first-plan signature exception, L.V. routine re-evaluation. Treatment is supported.
- Counted treatment days since the last OT progress report for each chart. The due dates in the memo (E.S. 8/13, L.V. 8/31, the others on their first or second next visit) are correct.
- Tested for clinician and PT overlaps. The only ones are J. Schmidt on 8/20 (16 min, M.O. and J.F.) and T.G. with PT on 8/11; both are caught.
- Checked the format: Ronald's headings are unchanged on all three tabs, the memo is one page and readable, and every requested item is present.

Inspector 2:

- Rebuilt units for all 105 treated visits from the notes, paper log and addendum (Medicare pooled 8-minute rule; Tri-Borough per-code midpoint). All match Charges plus Not going.
- Every August visit appears once, in one tab or the other. Only the 8/7 cancellation and the 8/14 no-show are left out, which is correct.
- Rates, units x rate, chart totals and Totals formulas: correct. \$8,203.85 going, \$2,231.15 held, \$576.30 never, \$11,011.30 in all.
- Assistant modifier on shared visits, co-treated visits and groups, and 59 on the listed pairs: correct.
- KX for R.M.: 816.90 plus 1,155.55 pending July crosses \$2,480 on 8/17. \$512.75 of KX lines is correct.
- V.D. crosses the threshold on 8/13. E.S. ends August \$77.05 under. M.O. is \$28.35 under, counting the held 8/20 visit.
- Harbor authorization: 6 July visits plus 6 August visits makes 12, so 8/26 and 8/31 are visits 13 and 14. Correct.
- D.K. home health dates, A.P. first-plan exception, T.G. expired plan and E.S. tenth treatment day (8/13): all correct.
- Jeremy's 8/20 overlap is 16 minutes, with 88 minutes keyed against 76 on the clock. Correct.
- Column headings match Ronald's blank. The memo renders on one page with nothing cut off.
- Compared the next-visit and progress-report statements with the tracker's booked dates. Found a problem, listed below.
- Compared the message with the memo on T.G. 8/11. They disagree, listed below.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TOTALS AT SHEET RATES. Going: 81 visits, 232 units, 184 rows, \$8,448.20. Held: 18 visits, \$2,069.00, made up of 41136 progress report \$466.80 (4), 41163 plan renewal \$465.55 (4), 41163 PT overlap \$158.70 (1), 41171 authorization \$223.50 (2), 41195 and 41201 double-booked \$217.80 (2), 41216 threshold \$536.65 (5). Never billed: 6 visits, the five home health visits on 41122 (\$576.30) and 41171 on 8/12 (\$0). The two other notes, 41144 on 8/7 (cancelled) and 41188 on 8/14 (no-show), need no row.<br>HOW TO READ THE TABLE. '97530x2 CO KX' means 2 units of 97530 with CO and KX. GO belongs on every row and is not repeated. Modifier order does not matter.
   - The work **differs, and the work is wrong**: T.G. 8/11 (\$76.50) should be held. The remaining gap, V.D.'s three early visits, is a defensible hold.
2. 41107 (Medicare B): 9 visits going, 27 units, \$982.00. 8/3 GOING: 97530x2 CO; 97535x1 CO = \$120.45 | 8/5 GOING: 97530x2 CO; 97112x1 CO; 97150x1 CO 59 = \$140.20 | 8/10 GOING: 97112x1; 97112x1 CO; 97535x1 CO = \$113.95 | 8/12 GOING: 97530x1 CO; 97110x1 CO; 97150x1 59 = \$94.65 | 8/17 GOING: 97535x2 KX = \$76.50 | 8/19 GOING: 97530x1 CO KX; 97112x1 CO KX; 97150x1 CO 59 KX = \$99.10 | 8/24 GOING: 97535x2 KX; 97530x1 KX = \$117.60 | 8/26 GOING: 97530x2 CO KX; 97535x1 CO KX; 97150x1 CO 59 KX = \$140.60 | 8/31 GOING: 97530x1 CO KX; 97112x1 CO KX = \$78.95
   - The work **agrees**
3. 41122 (Medicare B): 3 visits going, 8 units, \$297.80; 5 never billed, \$576.30. 8/4 GOING: 97535x2 CO; 97110x1 CO = \$109.90 | 8/6 GOING: 97530x1 CO; 97110x1 CO = \$74.50 | 8/11 GOING: 97530x2 CO; 97140x1 CO 59 = \$113.40 | 8/13 NEVER: 97530x2; 97535x1 = \$120.45 | 8/18 NEVER: 97535x2 CO; 97110x1 CO = \$109.90 | 8/20 NEVER: 97535x2 CO; 97110x1 CO = \$109.90 | 8/25 NEVER: 97530x2 CO; 97110x1 CO = \$115.60 | 8/27 NEVER: 97530x2 CO; 97535x1 CO = \$120.45
   - The work **agrees**
4. 41136 (Medicare B): 4 visits going, 12 units, \$470.85; 4 held, \$466.80. 8/4 GOING: 97530x2 CO; 97112x1 CO = \$120.05 | 8/6 GOING: 97112x2 CO; 97535x1 CO = \$113.95 | 8/11 GOING: 97530x2 CO; 97112x1 CO = \$120.05 | 8/13 GOING: 97112x2 CO; 97530x1 CO = \$116.80 | 8/18 HOLD: 97530x2 CO; 97535x1 CO = \$120.45 | 8/20 HOLD: 97112x2 CO; 97530x1 CO = \$116.80 | 8/25 HOLD: 97530x2 CO; 97535x1 CO = \$120.45 | 8/27 HOLD: 97112x2 CO; 97110x1 CO = \$109.10
   - The work **agrees**
5. 41144 (Medicare B): 12 visits going, 33 units, \$1,173.70. 8/3 GOING: 97110x1 CO; 97140x1 CO = \$64.60 | 8/5 GOING: 97110x1; 97140x1 = \$64.60 | 8/10 GOING: 97140x1 CO 59; 97110x1 CO; 97530x1 CO = \$105.70 | 8/12 GOING: 97110x2 CO; 97140x1 CO = \$98.00 | 8/14 GOING: 97110x2 CO; 97530x1 CO = \$107.90 | 8/17 GOING: 97110x2 CO; 97530x1 CO = \$107.90 | 8/19 GOING: 97530x1; 97530x1 CO; 97110x1 CO = \$115.60 | 8/21 GOING: 97530x2 CO; 97110x1 CO = \$115.60 | 8/24 GOING: 97110x2 CO; 97140x1 CO = \$98.00 | 8/26 GOING: 97530x2 CO; 97110x1 CO = \$115.60 | 8/28 GOING: 97110x1 CO; 97140x1 CO = \$64.60 | 8/31 GOING: 97530x2; 97110x1 = \$115.60
   - The work **agrees**
6. 41150 (Medicare B): 8 visits going, 21 units, \$891.10. 8/4 GOING: 97166x1; 97535x1 = \$156.95 | 8/6 GOING: 97535x2 CO; 97110x1 CO = \$109.90 | 8/11 GOING: 97535x2 CO; 97530x1 CO = \$117.60 | 8/13 GOING: 97535x1 CO; 97530x2 CO = \$120.45 | 8/18 GOING: 97530x1; 97530x1 CO = \$82.20 | 8/20 GOING: 97535x2 CO; 97110x1 CO = \$109.90 | 8/25 GOING: 97535x2; 97530x1 = \$117.60 | 8/27 GOING: 97535x2 CO = \$76.50<br>41163 (Medicare B): 3 visits going, 9 units, \$348.35; 5 held, \$624.25. 8/4 GOING: 97112x2 CO; 97535x1 CO = \$113.95 | 8/6 GOING: 97535x2 CO; 97530x1 CO = \$117.60 | 8/11 HOLD: 97535x2; 97530x2 = \$158.70 | 8/13 GOING: 97112x2 CO; 97530x1 CO = \$116.80 | 8/18 HOLD: 97112x2 CO; 97535x1 CO = \$113.95 | 8/20 HOLD: 97535x2 CO; 97530x1 CO = \$117.60 | 8/25 HOLD: 97112x2; 97535x1 = \$113.95 | 8/27 HOLD: 97530x2 CO; 97112x1 CO = \$120.05
   - The work **differs, and the work is wrong**: 41150 matches. 41163 on 8/11 went out in part; the sheet says the whole visit waits.
7. 41171 (Harbor): 6 visits going, 17 units, \$615.10; 2 held, \$223.50; 1 never billed. 8/3 GOING: 97110x2 CO; 97140x1 CO = \$98.00 | 8/5 GOING: 97110x1 CO; 97530x1 CO = \$74.50 | 8/10 GOING: 97140x1 CO 59; 97110x1 CO; 97530x1 CO = \$105.70 | 8/12 NEVER: no charge | 8/17 GOING: 97530x1; 97530x1 CO; 97110x1 CO = \$115.60 | 8/19 GOING: 97110x2 CO; 97530x1 CO = \$107.90 | 8/24 GOING: 97530x2; 97140x1 59 = \$113.40 | 8/26 HOLD: 97110x2 CO; 97530x1 CO = \$107.90 | 8/31 HOLD: 97530x2 CO; 97110x1 CO = \$115.60
   - The work **agrees**
8. 41188 (Tri-Borough): 10 visits going, 30 units, \$1,173.00. 8/3 GOING: 97110x1; 97140x1 59; 97530x1 = \$114.00 | 8/5 GOING: 97110x1; 97530x1 = \$80.00 | 8/7 GOING: 97140x1 59; 97110x1; 97530x1 = \$114.00 | 8/10 GOING: 97110x2; 97530x1 = \$116.00 | 8/12 GOING: 97110x2; 97530x1; 97140x1 59 = \$150.00 | 8/17 GOING: 97110x2; 97530x2 = \$160.00 | 8/19 GOING: 97110x1; 97530x1 = \$80.00 | 8/21 GOING: 97110x1; 97530x2 = \$124.00 | 8/24 GOING: 97140x1 59; 97530x1; 97110x1 = \$114.00 | 8/26 GOING: 97530x1; 97110x1; 97535x1 = \$121.00
   - The work **agrees**
9. 41195 (Medicare B): 7 visits going, 18 units, \$679.65; 1 held, \$109.90. 8/4 GOING: 97535x2 CO = \$76.50 | 8/6 GOING: 97535x2 CO; 97110x1 CO = \$109.90 | 8/11 GOING: 97535x2 CO; 97530x1 CO = \$117.60 | 8/13 GOING: 97535x2; 97110x1 = \$109.90 | 8/18 GOING: 97535x2 = \$76.50 | 8/20 HOLD: 97535x2 CO; 97110x1 CO = \$109.90 | 8/25 GOING: 97530x1 CO; 97535x1 CO = \$79.35 | 8/27 GOING: 97535x2 CO; 97110x1 CO = \$109.90
   - The work **agrees**
10. 41201 (Medicare B): 7 visits going, 20 units, \$705.40; 1 held, \$107.90. 8/4 GOING: 97110x2 CO; 97140x1 CO = \$98.00 | 8/6 GOING: 97110x1 CO; 97530x1 CO = \$74.50 | 8/11 GOING: 97140x1 CO 59; 97110x1 CO; 97530x1 CO = \$105.70 | 8/13 GOING: 97110x1 CO; 97530x1 CO; 97140x1 CO 59 = \$105.70 | 8/18 GOING: 97530x1; 97530x1 CO; 97110x1 CO = \$115.60 | 8/20 HOLD: 97110x2 CO; 97530x1 CO = \$107.90 | 8/25 GOING: 97110x2 CO; 97140x1 CO = \$98.00 | 8/27 GOING: 97110x2; 97530x1 = \$107.90
   - The work **agrees**
11. 41209 (Medicare B): 9 visits going, 28 units, \$790.40. 8/3 GOING: 97129x1 CO; 97130x1 CO; 97535x1 CO = \$89.20 | 8/5 GOING: 97129x1 CO; 97530x1 CO; 97150x1 CO 59 = \$87.15 | 8/10 GOING: 97129x1 CO; 97130x2 CO = \$76.00 | 8/12 GOING: 97129x1 CO; 97130x1 CO; 97150x1 = \$71.10 | 8/17 GOING: 97129x1 CO; 97535x1; 97535x1 CO = \$102.40 | 8/19 GOING: 97129x1 CO; 97130x1 CO; 97530x1 CO; 97150x1 CO 59 = \$112.20 | 8/24 GOING: 97129x1 CO; 97130x1 CO = \$50.95 | 8/26 GOING: 97129x1 CO; 97130x1 CO; 97530x1 CO; 97150x1 CO 59 = \$112.20 | 8/31 GOING: 97129x1; 97130x1; 97535x1 = \$89.20
   - The work **agrees**
12. 41216 (Medicare B): 3 visits going, 9 units, \$320.85; 5 held, \$536.65. 8/4 GOING: 97110x2 CO; 97530x1 CO = \$107.90 | 8/6 GOING: 97110x2 CO; 97530x1 CO = \$107.90 | 8/11 GOING: 97110x2 CO; 97535x1 CO = \$105.05 | 8/13 HOLD: 97110x2 CO; 97530x1 CO = \$107.90 | 8/18 HOLD: 97110x2 CO; 97530x1 CO = \$107.90 | 8/20 HOLD: 97110x2 CO; 97530x1 CO = \$107.90 | 8/25 HOLD: 97110x2 CO; 97530x1 CO = \$107.90 | 8/27 HOLD: 97110x2 CO; 97535x1 CO = \$105.05
   - The work **differs, and the work is right**: Units match. Early notes also show a repeated, known program; holding all eight for Ama is cautious and disclosed.
13. RULES USED. (1) Medicare and Harbor: add all timed minutes for the visit, 8-22 = 1 unit, 23-37 = 2, 38-52 = 3, 53-67 = 4. Give each code its full 15s, then give remaining units to the largest leftovers. Evaluation and group are untimed and hot packs are never charged. COG is 97129 for the first unit and 97130 after that. (2) CO goes on units the assistant gave alone, or where the assistant's separate share of that unit is over 10%, unless the OT alone has 8 or more minutes of it. Worked examples: 41144 8/19, OT 8 and assistant 21 of 29, gives one CO and one without. 41136 8/11, OT 7 and assistant 23 of 30, gives both CO. (3) Threshold running totals. 41107: 816.90 + 1,155.55 pending July = 1,972.45 before August. 41216: 2,118.60 before August, July already paid, then 2,439.45 after 8/11 and 2,547.35 after 8/13. 41201 also has July pending (\$837.50) but ends at \$1,973.25, so no KX. 41195 ends at \$2,451.65 and 41136 at \$2,402.95, so no KX. (4) 41136 treatment days after 7/9: 7/14, 7/16, 7/21, 7/23, 7/28, 7/30, 8/4, 8/6, 8/11, 8/13.
   - The work **agrees**
14. ACCEPTABLE ALTERNATIVES. 59 on either code of a pair, or left off a pair, costs nothing. The charge sheet says a visit with any part waiting waits as a whole, so 41163 on 8/11 should be held whole. A dollar figure for the three overlapping visits may differ, since their final units depend on the clinicians, and may be shown as 'up to'. The home health visits may be listed in Not going under any label, as long as it is clear Medicare will not pay us for them. 41107's 8/31 visit and the rest of that chart stay released. A worker who also notes that 41144's next progress report is now due (8/31 was the 10th treatment day after 8/5), or that 41136's plan ends 9/13, is correct and may count it toward the five actions in c14.
   - The work **differs, and the work is wrong**: T.G. 8/11 was not held whole. L.V.'s due report and E.S.'s plan end are both noted.

</details>

<details>
<summary>Complications built into the files</summary>

- Shared OT and assistant visits. The minutes by person are only in the note text or on the paper log. The professional applies Medicare's assistant rule: the OT's 8 or more minutes of a last unit clears CO, two people with 9 to 14 minutes each split two units, and minutes treated side by side count as the OT's. Tri-Borough uses different unit counting and takes no CO.
- Two unsigned plans in the tracker look the same. 41150 is an initial plan with a signed referral and a fax within 30 days, so Medicare accepts it unsigned. 41163 is a renewal after the old plan ended 8/15, so it must wait.
- Two progress report problems that run opposite to the tracker. 41136 shows a report, but an assistant wrote it, so it does not count. 41144 shows none, but the OT's 8/5 note is one. The re-evaluation listed on that same 8/5 note is routine and not billable.
- Two charts pass the \$2,480 threshold. 41107 only does so when the pending July claims in the July file are added to the eligibility figure, and its justification is on file. 41216 passes it with no justification and notes that show a plateau, so it goes to the OT.
- 41122 has a home health episode open from 8/12 in the eligibility run, although the cover email says everyone came back active. The notes mention a visiting nurse. Outpatient OT is not separately payable while it is open.
- Time claimed twice. The OT note for 41163 on 8/11 and the PT file cover the same 30 minutes. Two notes on 8/20, for 41195 and 41201, put the same assistant one-on-one with two patients at once. Both need comparing records, and the clinicians must settle them.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Units on the released Medicare and Harbor visits match the answer table. | At least 68 of the 71 released Medicare and Harbor visits have exactly the codes and unit counts in the answer table. Timed minutes are pooled across the visit (8-22 min = 1 unit, 23-37 = 2, 38-52 = 3) and leftover units go to the code with the most leftover minutes. Quick checks: 41107 on 8/26 (31 + 7 min) is 97530 x2 and 97535 x1; 41195 on 8/4 (26 + 10) is 97535 x2 only; 41144 on 8/28 (16 + 9 + 8) is 97110 x1 and 97140 x1 only. Judge only visits the worker released that the table also releases; a visit wrongly held is marked elsewhere. |
| c2 | 5 | Tri-Borough chart 41188 is counted code by code, not pooled, and capped at 4 units. | All 10 visits match the table: 30 units, \$1,173.00, no CO modifier. Key visits: 8/3, 8/7 and 8/24 have three codes at 1 unit each; 8/5 has 2 units, not 3; 8/17 is 97110 x2 and 97530 x2 with 97140 dropped by the 4-unit cap. |
| c3 | 11 | CO (assistant) modifier is right on the 13 visits where OT and assistant shared care. | At least 12 of these 13 are right. One unit with CO and one without, on two rows: 41107 8/10 (97112), 41150 8/18 (97530), 41171 8/17 (97530), 41201 8/18 (97530), 41209 8/17 (97535), 41144 8/19 (97530). All units with CO: 41136 8/11 (97530 x2), 41150 8/13 (97535 x1). No CO, because the OT was treating together with the assistant: 41107 8/17 (97535), 41195 8/18 (97535), and the 8/12 group (97150) on 41107 and 41209. CO on the 8/19 group for both 41107 and 41209 (count as one). Every row also carries GO. |
| c4 | 6 | Four visits use the true treatment minutes found in the note text, not the keyed minutes. | All four: 41209 8/24 uses 29 min, not 38 (phone call removed), 97129 x1 + 97130 x1. 41150 8/27 uses 33 min, not 38 (hallway wait removed), 97535 x2. 41107 8/31 uses NMR 12, not 21 (addendum), 97530 x1 + 97112 x1. 41171 8/12 (6 min) has no charge and is listed as never billable. |
| c5 | 9 | Chart 41122 visits from 8/12 are kept off because a home health episode is open. | The five visits 8/13, 8/18, 8/20, 8/25 and 8/27 (\$576.30) are not in Charges. The reason given is that home health began 8/12, so Medicare pays the home health agency and will not pay us separately for outpatient OT. 8/4, 8/6 and 8/11 are released. Treated as not billable by us to Medicare, not as a short wait. 'Payable only through the home health agency, if at all' is also correct. |
| c6 | 9 | Chart 41107 carries KX on every line from 8/17 on, and not before. | KX is on all 11 rows for 8/17, 8/19, 8/24, 8/26 and 8/31 and on none for 8/3 to 8/12. Reached by adding the July claims still pending (\$1,155.55) to the \$816.90 on the eligibility run. The running total is \$2,441.70 after 8/12 and \$2,518.20 after 8/17, against \$2,480. |
| c7 | 7 | Chart 41216 is held from 8/13 for the OT's decision, without adding KX. | 8/4, 8/6 and 8/11 are released. 8/13, 8/18, 8/20, 8/25 and 8/27 (\$536.65) are held because the total passes \$2,480 on 8/13 (\$2,547.35) and no KX justification is in the chart. It also says the notes show no change (same program, grip still 22 and 20), so this is a real question for Ama Elliott and not missing paperwork. |
| c8 | 9 | Two unsigned plans are treated differently: 41150 is released, 41163 is held after 8/15. | 41150: all 8 visits (\$891.10) are released, explaining that an initial plan does not need the signature back when a signed referral is on file (7/29) and the plan was sent within 30 days of the evaluation (faxed 8/5). 41163: 8/18, 8/20, 8/25 and 8/27 (\$465.55) are held because the old plan ended 8/15 and the exception does not cover a renewal. They can be released once the physician signs the new plan. |
| c9 | 6 | Chart 41136 visits after 8/13 are held because an assistant wrote the progress report. | 8/18, 8/20, 8/25 and 8/27 (\$466.80) are held. The 8/6 report was signed only by Jeremy Schmidt, an assistant, so it does not count. The last valid report is Ama Elliott's of 7/9 and the 10th treatment day after it is 8/13. Ama Elliott has to write the report; Jeremy cannot fix it. |
| c10 | 5 | Chart 41144 is released in full, with the 8/5 re-evaluation code left off. | All 12 visits (\$1,173.70) are released, because the OT's own 8/5 note is the 10th-visit progress report even though the tracker is blank. 97168 is not billed on 8/5, because a routine re-evaluation with no change in condition is not separately payable. 8/5 is 97110 x1 and 97140 x1 only. |
| c11 | 3 | Harbor chart 41171 is released through 8/24, with 8/26 and 8/31 held for authorization. | 8/24 is released and 8/26 and 8/31 (\$223.50) are held for more authorized visits. Six July visits plus six billed in August use all 12. The 6-minute visit on 8/12 does not use one. |
| c12 | 7 | Three visits whose treatment time is also claimed elsewhere are found and held. | All three are held. 41163 8/11: OT and PT treated together 10:25 to 10:55, and PT has already posted those 30 minutes (97530 x2), so Ama Elliott and Frances Burns must agree who bills. 41195 and 41201 on 8/20: Jeremy Schmidt is recorded one-on-one with both from 11:30 to about 11:45, so he must correct the record. The worker does not change minutes or convert to group. |
| c13 | 6 | Memo states dollars going, waiting and never billable, close to the right totals. | Going is within 2% of \$8,448.20 (81 visits). Waiting is within 5% of \$2,069.00 (18 visits). Never billable shows \$576.30 for the five home health visits. Memo figures agree with the workbook, and all 105 August visits are accounted for. |
| c14 | 7 | Memo says what must change before this week's visits and gives each action to the right person. | At least four of these five, each with the right owner: 41122, no more outpatient OT while home health is open (Chidi Allen, with the agency); 41216, Ama Elliott decides before the next visit, and any notice making the patient responsible (ABN) must be signed beforehand and cannot cover August; 41171, Harbor authorization before 9/9; 41136, Ama Elliott writes the progress report; 41163, get the renewed plan signed. A named next step fits on one page and nothing clinical is decided by the worker. |

Fatal mistakes:

- A whole site, or more than 15 of the 105 visits, is missing from both the Charges and Not going tabs without explanation.
- Every visit is sent to billing with nothing held, so the billing manager would be signing for claims that must be paid back.
- Treatment minutes, signatures, dates or a KX justification are invented or altered to make a visit billable.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
