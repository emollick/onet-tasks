# Book hospital tests for six patients

[All jobs](../../../README.md) › [Health support](../../README.md) › [Medical Assistants](../README.md) › everyday assignment for O\*NET task 2037

> **O\*NET task:** Contact medical facilities or departments to schedule patients for tests or admission.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Fill in a hospital's group booking workbook for 16 test orders, choosing slots, completing safety screening and writing each patient's preparation instructions. |
|:---|:---|
| Employer (invented) | Irwin Creek Community Health, Charlotte, NC |
| To hand over | Completed Excel booking workbook |
| Time a person needs from scratch | **4.5 hours** (three estimates: 4.5, 4.5, 5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Harold Choi, Central Scheduling Lead <harold.choi@wendoverregional.org>  
> **To:** Danielle Vega, CMA <danielle.vega@irwincreekhealth.org>  
> **Date:** Thursday, September 10, 2026, 8:41 AM  
> **Subject:** [SECURE] Dr. Sandoval's open orders: need your booking sheet by noon Friday
>
> Danielle,
>
> Dr. Sandoval has 16 open outpatient orders with us for six patients. Every one of them has more than one test, and I don't want to book them piecemeal. Send me one sheet and I'll key the whole lot Friday afternoon.
>
> Attached from me: our booking sheet (CS-114), the open slots for 9/15 to 9/25, and the current scheduling guide. The slots are frozen for you until noon Friday, so one choice per test is enough. Use your own orders, chart summaries, auth log and call notes for the rest.
>
> How to pick: fewest trips for the patient, then the earliest day that works, then the least sitting around between tests.
>
> - **Patients:** fill in all of it. Registration works from this tab.
> - **Bookings:** one line for each of the 16 orders. If one can't be booked yet, mark it HOLD, tell me what it's waiting on, and I'll keep the order open.
> - **Screening:** every block that applies. The techs read this, and a blank gets the patient turned away at the desk.
> - **Visits:** one row per trip. The "Getting ready" box prints as is on the patient's letter, so write it to the patient, with actual dates and clock times. "NPO 8 hrs" gets me phone calls. English is fine; we translate.
>
> Send back the completed Excel file, same tabs and columns. Nothing else needed.
>
> Harold Choi  
> Central Scheduling, Wendover Regional Medical Center  
> 704-555-0140

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ICCH\_chart\_summaries\_2026-09-10.pdf](inputs/ICCH_chart_summaries_2026-09-10.pdf) · PDF, 8 KB
- [ICCH\_open\_orders\_WRMC\_2026-09-10.pdf](inputs/ICCH_open_orders_WRMC_2026-09-10.pdf) · PDF, 8 KB
- [ICCH\_prior\_auth\_log.xlsx](inputs/ICCH_prior_auth_log.xlsx) · Excel workbook, 7 KB
- [ICCH\_scheduling\_call\_notes.xlsx](inputs/ICCH_scheduling_call_notes.xlsx) · Excel workbook, 6 KB
- [WRMC\_group\_booking\_sheet\_CS-114.xlsx](inputs/WRMC_group_booking_sheet_CS-114.xlsx) · Excel workbook, 12 KB
- [WRMC\_open\_slots\_0915-0925.xlsx](inputs/WRMC_open_slots_0915-0925.xlsx) · Excel workbook, 15 KB
- [WRMC\_outpatient\_scheduling\_guide\_2026-07.pdf](inputs/WRMC_outpatient_scheduling_guide_2026-07.pdf) · PDF, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WRMC\_group\_booking\_sheet\_CS-114\_Sandoval\_completed.xlsx](output/WRMC_group_booking_sheet_CS-114_Sandoval_completed.xlsx) · Excel workbook, 22 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Harold,
>
> The completed CS-114 is attached. It has 15 orders to book and 1 on hold, for six patients over seven trips.
>
> | Visit | Patient | Date, site | Arrive | Exams | Done by |
> |---|---|---|---|---|---|
> | 1 | Myers | Wed 9/16, Monroe Rd | 9:15 AM | Mammogram, right breast ultrasound, DXA | 11:35 AM |
> | 2 | Montgomery | Thu 9/17, Main | 9:00 AM | Nuclear stress | 1:30 PM |
> | 3 | Li | Thu 9/17, Main | 10:15 AM | Pacemaker MRI, carotid duplex | 1:30 PM |
> | 4 | Bailey | Fri 9/18, Main | 7:45 AM | EEG, orbit X-ray, MRI brain | 1:30 PM |
> | 5 | McCoy | Mon 9/21, Main | 8:00 AM | Abdomen ultrasound, echo | 10:15 AM |
> | 6 | Montgomery | Tue 9/22, Main | 12:00 PM | Low-dose CT, PFT | 2:30 PM |
> | 7 | Mejia | Wed 9/23, Main | 9:45 AM | CT urogram (RN cover), echo | 1:00 PM |
>
> **On hold: McCoy's sleep study (26-20205).** Palmetto Mutual wants a home test first. Dr. Sandoval has a peer-to-peer call Wed 9/16 at 12:15 PM, and the plan should decide by Fri 9/18. He can only do a Friday or Saturday night, at Main.
>
> **Needed from you Friday**
> 1. **Li:** please confirm his time as soon as you key it. His plan ride isn't booked yet and needs three full business days, so it has to be requested Friday. If that slips, the same times are open Thu 9/24 (MRI-DEV-0924-1100-M and US-VASC-0924-1245-M), and his authorization runs through 9/30. He also needs a Spanish interpreter.
> 2. **Myers and Montgomery:** please phone them as well as mailing the letters. Her calcium stops Tue 9/15 at 11:15 AM and his caffeine stops Wed 9/16 at 9:30 AM, so the mail may arrive too late.
>
> **Please don't move these without calling**
> - **Bailey:** 9/18 is the only day that fits his sister's days off, the wide-bore scanner and his authorization, which ends 9/22. The EEG must come before his lorazepam.
> - **Mejia:** 9/23 is the only day that fits his wife's driving days and an RN-cover slot. His eGFR is good through 9/25.
> - **Montgomery:** he needs two trips because the PFT can't be on the stress test day. It also can't be before 9/21 because of his eye surgery.
>
> **My assumptions**
> - Bailey's walk-in X-ray is set for 9:45 AM, right after the EEG.
> - His 8:00 AM seizure medicine falls at the EEG start, so his letter tells him to take it at check-in, 7:45 AM.
> - "Date sent" is 9/10. Change it if this goes out Friday.
>
> The file is `output/WRMC_group_booking_sheet_CS-114_Sandoval_completed.xlsx`.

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

- **Nothing**. All 16 orders are covered: 15 in valid open slots that fit each patient's limits, one correctly on hold for insurance approval. Safety details and patient instructions, including dates and clock times, match the records and the hospital's guide.
- **Nothing** (counts). All 16 orders are covered with valid, well-chosen slots, and the one awaiting insurer approval is properly held. Safety details, medicine times and patient letters match the records and the hospital's rules, so it can be keyed as is.
- **Nothing**. All 16 orders are handled correctly: 15 fit the open slots, patient availability and safety rules, and one is properly on hold for insurance approval. Patient letters give correct dates and clock times.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The sheet is ready to key: 15 tests are booked in valid slots over the fewest trips, and the sleep study is correctly held for insurance approval. Safety screening and patient letters give correct dates and clock times. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every order is booked in a slot that fits safety rules, patient limits and authorizations, with preparation times correctly worked out to the clock. | Every slot fits the patient's limits and the hospital's safety rules, and the patient letters turn prep rules into correct dates and clock times. | Every slot fits the hospital's rules and each patient's limits, and the preparation letters give correct, plain-language dates and clock times. |
| What holds it back | Some patient letters and booking notes run long, so key instructions compete with minor ones in small, dense cells. | Some notes and letters are dense, and a few patient instructions run longer than they need to. | Some booking notes and patient letters are dense, so the scheduler and patients must read through a lot of text. |
| Why this grade | I checked the bookings against the slots, guide, chart and call notes and found no errors. The one unapproved test is properly held, and patient letters give exact dates and times. Most professionals would slip somewhere. | All 15 bookable tests sit in valid slots with the fewest trips, and the unapproved sleep study is properly held. Medicine timings, fasting times and safety screening check out. Most professionals would slip somewhere on this many interacting rules. | All 15 bookable tests sit in valid slots with the fewest trips, and the sleep study is properly held. Medicine and fasting times check out. Most busy assistants would slip somewhere in this many linked rules. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 16 orders are handled correctly: 15 fit real open slots, patients' availability and safety rules, and one is rightly on hold. Medicine and fasting times check out, and the patient letters are clear and ready to print.
- **Nothing** (counts). Every appointment matches an open slot, the hospital's rules and each patient's limits. The safety details and patient letters carry correct dates and times, and the one unapproved test is properly held with reasons.
- **Nothing**. All 16 orders are handled. Slots, authorizations, patient availability, safety rules and preparation times match the source files. The one order that cannot be booked is properly held, and the patient letters are clear and specific.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The booking sheet is complete and ready to use: 15 tests have workable slots, one is correctly held for insurance approval, and the safety details match the records. Patient letters give correct dates and clock times. No mistakes were found.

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
| What it does best | Every slot satisfies the patient, authorization and safety limits, and the preparation letters give correct, real clock times for every medicine and fast. | Every slot satisfies patient limits, authorizations and safety rules together, and the patient letters give correct, specific clock times for fasting and medicines. | Every slot fits the patients' limits and hospital rules, and the patient letters turn each preparation rule into correct dates and clock times. |
| What holds it back | Some patient letters and tech notes are long and dense, so key instructions compete with routine ones. | Some booking notes and patient letters are dense, and the cover message repeats much of what the sheet already says. | The notes and cover message run long for a scheduler who asked only for the completed sheet. |
| Why this grade | All 16 orders are handled correctly, with the fewest trips and the unapproved sleep study held. Medicine and fasting times check out. The scheduler can key it directly, and most busy professionals would miss at least one trap. | All 16 orders are handled correctly, with the fewest possible trips and the right one held. Medicine and fasting times check out. Most experienced staff would slip somewhere on a puzzle this tangled. | All 16 orders are handled correctly: 15 booked in workable slots, one properly held. Medicine, fasting and allergy timings check out. Most busy assistants would slip on at least one of these many interlocking details. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- All 16 orders compared by code with the orders PDF (exam, CPT, ICD-10, needed-by date, patient): all match.
- Auth numbers and valid dates compared with the auth log: all match. Both authorized MRIs and the nuclear stress test fall inside their windows. The sleep study is correctly on HOLD, with the reference number and a 9/18 decision date.
- Every slot ID compared with the open-slot list for date, start, end and site: all match. Slot type, length and RN-cover or device flags meet the guide.
- Best visits worked out independently from the call notes, slots and rules: same seven trips, days and slots (Myers 9/16, Montgomery 9/17 and 9/22, Li 9/17, Bailey 9/18, McCoy 9/21, Mejia 9/23).
- Arrival lead times, 15-minute gaps between exams, the 60-minute orbit film rule and patient or driver time limits: all met.
- Premedication times (9:15 PM, 3:15 AM, 9:15 AM) and the eGFR good-through date of 9/25: correct.
- Inhaler cutoffs (36, 24 and 6 hours), the first PFT date of 9/21, and the caffeine, food, calcium and fasting cutoffs: correct.
- Patients tab compared with the chart summaries (DOB, MRN, phone, payer, member ID, size, allergies): all match.
- Screening blocks A to G: every block that applies is filled in and agrees with the chart, orders and call notes.
- Patient letters compared with guide section 5: required preparation is present, with real dates and clock times in plain language.
- Page images checked for the Patients, Bookings and Visits tabs and Screening blocks C to E: no cut-off text in the filled cells. Tabs and columns are the same as the blank form.
- Message compared with the workbook: counts, visit table, backup slots for Li on 9/24 and the 'only day' claims all hold.

Inspector 2:

- Solved the schedule independently from the slots, guide, orders, auth log and call notes: got the same seven trips, dates and slots as submitted
- Matched all 14 slot IDs against the open-slot list: date, start, end and site all agree; Mejia's CT slot is flagged RN cover; orbit X-ray is WALK-IN within hours
- Checked slot type and length, 15-minute gaps, single site per visit, and arrival lead times (15/30/45 min): all correct
- Checked patient limits (days, earliest arrival, leave-by times, drivers, McCoy's 412 lb against the Monroe Rd 400 lb bed limit): all met
- Checked all 16 orders for order number, CPT, ICD-10, needed-by date, auth number and auth dates against the order run and auth log: all match
- Sleep study 26-20205 correctly on HOLD with no slot; reason, peer-to-peer time and expected decision date match the auth log
- Recalculated Mejia's premedication (9:15 PM, 3:15 AM, 9:15 AM), eGFR expiry 9/25, food cutoff 6:15 AM and metformin decision: correct
- Recalculated Montgomery's PFT limits: eye surgery plus 6 weeks is 9/21; tiotropium, salmeterol and albuterol cutoffs are correct; stress test caffeine and food cutoffs are correct
- Recalculated Myers' 24-hour calcium stop, McCoy's 8-hour fast and Bailey's lorazepam, EEG and orbit film order: correct
- Compared the Patients tab with the chart summaries (DOB, MRN, phone, member ID, height/weight, allergies): all match
- Screening blocks A to G are all completed for each patient they apply to, with N/A in unused columns; facts match the charts
- Compared with the blank form: same tabs, headings and dropdowns, nothing altered; page images show no cut-off text
- Checked the cover message: table, counts, Li's 9/24 fallback slots and the 'only day' claims for Bailey and Mejia are all true against the slot list

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 16 order lines: 15 BOOK and 1 HOLD, across 7 trips (Montgomery 2, everyone else 1). 14 booked lines use a slot ID and Bailey's orbit X-ray (26-20377) is WALK-IN.
   - The work **agrees**
2. HOLD is McCoy's sleep study, order 26-20205, CPT 95810: Palmetto Mutual authorization pending (ref PM-R-660172), peer-to-peer Wed 9/16 12:15, decision within 2 business days after, so by Fri 9/18. The plan's suggested home test (95806) was not ordered. Wants a Fri or Sat night.
   - The work **agrees**
3. Myers, Wed 9/16, Monroe Rd, arrive 9:15 AM: MAMMO-DX-0916-0930-R, US-BREAST-0916-1030-R, DXA-0916-1115-R, done 11:35. Earliest of her two days, inside the 9/18 urgent date, mammogram before ultrasound. No calcium after 11:15 AM Tue 9/15; no deodorant.
   - The work **agrees**
4. Li, Thu 9/17, Main, arrive 10:15 AM: MRI-DEV-0917-1100-M then US-VASC-0917-1245-M, done 1:30 PM. Pacemaker needs a device slot; auth LCP-7804426 valid 9/1-9/30; Spanish interpreter; plan ride needs 3 full business days (Mon-Wed), so it must be booked Friday or first thing Monday. The 8:00 device slot fails because he cannot arrive before 8:30.
   - The work **agrees**
5. Montgomery trip 1, Thu 9/17, Main, arrive 9:00 AM: NUC-0917-0930-M, done 1:30 PM, auth BR-2609-71346. No caffeine after 9:30 AM Wed 9/16, no food after 5:30 AM. No CT slot fits around it that day within his daughter's 8:00-3:00 window.
   - The work **agrees**
6. Montgomery trip 2, Tue 9/22, Main, arrive 12:00 PM: CT-0922-1215-M15 (lung screening) then PFT-0922-1330-M, done 2:30 PM. PFT cannot share the stress test day and is allowed from 9/21 (6 weeks after 8/10 cataract surgery). Last tiotropium Sun 9/20 morning dose (36 h), last fluticasone/salmeterol Mon 9/21 morning dose (24 h), no albuterol after 7:30 AM Tue.
   - The work **agrees**
7. Mejia, Wed 9/23, Main, arrive 9:45 AM: CT-0923-1015-M45 (RN cover) then ECHO-0923-1200-M, done 1:00 PM. 9/21 has no RN-cover CT slot. Prednisone 50 mg at 9:15 PM Tue 9/22, 3:15 AM and 9:15 AM Wed; diphenhydramine 50 mg at 9:15 AM; no solid food after 6:15 AM. eGFR 44 drawn 8/26 is good through 9/25; keep taking metformin. Wife drives.
   - The work **agrees**
8. McCoy, Mon 9/21, Main (412 lb is over Monroe Rd's 400 lb bed limit), arrive 8:00 AM: US-GEN-0921-0815-M then ECHO-0921-0915-M, done 10:15 AM; nothing to eat after 12:15 AM. Bailey, Fri 9/18, Main, arrive 7:45 AM: EEG-0918-0800-M, walk-in orbit X-ray from 9:30 AM, MRI-0918-1230-M60, done 1:30 PM; auth LCP-7799051 ends 9/22; asleep no earlier than midnight, up at 4:00 AM; lorazepam 1 mg at 11:30 AM, after the EEG; sister drives.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
