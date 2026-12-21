# Reschedule fifteen radiation courses after machine failure

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Medical Dosimetrists](../README.md) › demanding assignment for O\*NET task 22834

> **O\*NET task:** Calculate the delivery of radiation treatment, such as the amount or extent of radiation per session, based on the prescribed course of radiation therapy.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out every remaining treatment session for 15 cancer patients interrupted by a two-week machine breakdown, and advise their doctors on the delays. |
|:---|:---|
| Employer (invented) | Red Cedar Physicians Clinic, P.C. (physician-owned multispecialty group, about 1,200 staff), Cedar Rapids, IA |
| To hand over | Excel workbook with session-by-session schedule, and a two-page Word memo |
| Time a person needs from scratch | **12 hours** (three estimates: 11, 12, 12) |
| Left for a person after the AI | **1 hour 35 minutes**, so 86.8% of a person's time is saved (three judges: 1 hour 32 minutes, 1 hour 35 minutes, 1 hour 50 minutes) |
| Mistakes that matter | **5**, and 1 harmless slip |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Crystal Long, Chief Medical Dosimetrist  
> **To:** Layla Rivera  
> **Cc:** Jonathan Olson; Kelly Larson  
> **Date:** Thursday, March 12, 2026, 10:40 AM  
> **Subject:** Getting our LA1 patients back on track
>
> Hi Layla,
>
> I hope you managed some sleep. Thank you for staying late on Tuesday with everyone we had to send home.
>
> Jorge now expects LA1 back for patients on Thursday, March 26. That leaves 15 people partway through treatment, and I would love for you to take this one, because there is nobody here I trust more with it. Please work out how each of them finishes the course they were prescribed, starting Monday, March 16.
>
> Everything I have is in the folder: treatment history, prescriptions and fields, the doctors' and Mason's notes, the machine event record, Jonathan's memo on LA2 and Marion, Kelly's staffing email, Rosa's open slots, our calendar and the interruptions policy.
>
> I need two things by noon tomorrow:
>
> 1. **An Excel workbook (.xlsx)** with
>    - a line for every session still to be given, from Monday through each patient's last one: date, machine, start time (morning or afternoon is fine on LA1), session number, dose for that session and the monitor units for each field. Therapy will treat from this, so it needs to be complete.
>    - a one-line summary for each patient: policy category, what has been given, what is left, original finish, new finish, and what the delay costs wherever the policy asks for it. Please show your calculations.
>    - any changes you need to the new starts on LA2.
>
> 2. **A memo in Word (.docx), two pages at most,** to Dr. Andrews and Dr. Hart. Tell them what you propose for their patients, who won't get back to their original schedule and why, and what you need each of them to decide. They will read it between patients on Friday afternoon, so please put the decisions where they can't miss them.
>
> Treat the schedule as your proposal. The doctors will sign off before Monday, and Jonathan will check the monitor units. If you have to choose between patients, make the choice and tell us your reasons. Please use patient ID numbers only, no names.
>
> I know it's a lot for one day, and I'm truly grateful. Dinner is on me when this is over.
>
> Warmly,  
> Crystal
>
> Crystal Long, CMD  
> Chief Medical Dosimetrist, Radiation Oncology  
> Red Cedar Physicians Clinic, P.C.  
> Tenth Street Pavilion, Cedar Rapids, Iowa  
> clong@redcedarphysicians.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LA1\_on\_treatment\_notes.pdf](inputs/LA1_on_treatment_notes.pdf) · PDF, 11 KB
- [LA1\_prescriptions\_and\_fields.xlsx](inputs/LA1_prescriptions_and_fields.xlsx) · Excel workbook, 11 KB
- [LA1\_service\_event\_26-007.pdf](inputs/LA1_service_event_26-007.pdf) · PDF, 3 KB
- [LA1\_treatment\_history\_export.csv](inputs/LA1_treatment_history_export.csv) · CSV table, 45 KB
- [LA2\_LA3\_open\_slots\_rev3.xlsx](inputs/LA2_LA3_open_slots_rev3.xlsx) · Excel workbook, 10 KB
- [PHY-26-019\_machine\_equivalence.pdf](inputs/PHY-26-019_machine_equivalence.pdf) · PDF, 3 KB
- [RE\_LA1\_down\_therapist\_cover.eml](inputs/RE_LA1_down_therapist_cover.eml) · email, 2 KB
- [RO-P-031\_unscheduled\_interruptions\_v4.docx](inputs/RO-P-031_unscheduled_interruptions_v4.docx) · Word document, 38 KB
- [treatment\_calendar\_2026.pdf](inputs/treatment_calendar_2026.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LA1\_recovery\_memo.docx](output/LA1_recovery_memo.docx) · Word document, 41 KB
- [LA1\_recovery\_schedule.xlsx](output/LA1_recovery_schedule.xlsx) · Excel workbook, 62 KB

LA1\_recovery\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="LA1_recovery_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="LA1_recovery_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Crystal, the workbook and the two-page memo for Dr. Andrews and Dr. Hart are ready. All but one of the 15 patients have a full schedule from Monday. RC-20618 waits because his 15X exists only on LA1; I recommend Dr. Hart stop him at 12 Gy, as his pain is 2/10.
>
> **Who misses the policy aim**
>
> | Patient | New finish | Days late | Why |
> |---|---|---|---|
> | RC-20417 | 3/17 | 4 | Aim date passes before any slot opens |
> | RC-20466 | 3/23 | 4 | One signature from Dr. Andrews brings this to 3/21, inside the aim |
> | RC-20598 | 3/25 | 5 | 17 twice-daily sessions left |
> | RC-20607 | 3/19 | 6 | Only two times with Dr. Andrews and Jonathan both at the console |
> | RC-20479 | 4/1 | 12 | Needs 10X, waits for LA1 |
> | RC-20502 | 4/1 | 9 | Needs 10X, waits for LA1 |
>
> **The choices I made**
> - The bleeding patient (RC-20596) and the cord compression patient (RC-20615) start Monday. With one slot for RC-20570, that leaves RC-20611 two days later than he could be, though still inside his aim.
> - New starts NS-1 and NS-2 move to Tuesday, 3/31, if Dr. Hart agrees. Rosa needs to confirm those slots, because her grid stops at 3/25.
>
> **Before Monday**
> - **RC-20466:** R&V counts session 22 as complete, but 154.6 MU (about 0.6 Gy) is still owed.
> - **RC-20602:** R&V still has 50.4 Gy in 28. Dr. Hart changed it to 41.4 Gy in 23 on 3/6.
> - **RC-20561:** the diagnosis is left lung, but the plan name and arcs look right-sided. Dr. Andrews and Jonathan should confirm the side before his Monday 14:40 session.
>
> **Please pass on**
> - **Jonathan:** he needs the Marion list by midday Friday. It is RC-20589 and RC-20615, with RC-20479's boost as a reserve; the converted units are on the "Calc MU" sheet.
> - **Kelly:** door sheets can come from "LA2 and Marion by slot".
>
> **Where it is tight**
> - Every open LA2 slot is used.
> - RC-20533 must finish external beam by 3/30 and has no spare day. If LA1 slips, she goes first; a plan on LA2 alone is in "Not scheduled", part D. It needs Rosa to keep 10:20 on LA2 free on 3/27 and 3/30.
> - The policy gives no hours for a "full repair interval", so I used at least 6. On LA2 the shortest gap is 8.
>
> Files are in output/:
> - LA1_recovery_schedule.xlsx
> - LA1_recovery_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 32 minutes**. Doses, machine settings and session counts are sound and complete. But the doctors would sign without knowing one patient's 12-day delay is avoidable, another could have a safety day, and one delay decision is easy to miss.
  - Rework the shared slots so breast patient RC-20479 can finish March 25, not April 1, and correct the schedule, door sheet and Dr. Hart's memo, which says no room exists. (60 minutes)
  - Give cervix patient RC-20533 two sessions on March 27, or offer Dr. Hart that choice, so she has a spare day before her fixed implants. (12 minutes)
  - Put throat patient RC-20611's two-day delay in Dr. Andrews's decision table with a tick box, and offer him the March 25 slot now given to a slow-growing prostate cancer. (15 minutes)
  - Correct decision A2: for RC-20466, refusing two-a-day costs 3 days and 2.7 Gy if the doctor also signs A1 as recommended. (5 minutes)
- **1 hour 35 minutes** (counts). The session list, machine settings and slot times are sound and nearly ready. But the doctors would sign without knowing one patient could finish a week sooner, another could gain a safety day, and one delay needs their decision.
  - Rework the shared slots so breast patient RC-20479 finishes about March 25, not April 1, or offer Dr. Hart that choice, and correct the "LA2 is full" explanation. (60 minutes)
  - Give cervix patient RC-20533 two sessions on March 27, leaving a spare day before her fixed implants, and ask Dr. Hart to approve it. (15 minutes)
  - Put throat patient RC-20611's two-day delay in Dr. Andrews's decision table with a tick box, saying the March 25 slot went to a slower-growing cancer. (15 minutes)
  - Correct decision A2: for RC-20466, one session a day costs 3 days and 2.7 Gy if the doctor also signs A1 as recommended. (5 minutes)
- **1 hour 50 minutes**. Doses, machine settings and session counts hold up, and the memo is clear. But one breast patient waits a week longer than necessary, a cervix patient has no safety margin, and the doctors are not told of either alternative.
  - Rework the shared machine slots so breast patient RC-20479 finishes about March 25, not April 1, then update the workbook and memo, or put that choice to Dr. Hart. (70 minutes)
  - Give cervix patient RC-20533 two sessions on March 27 so she finishes March 28 with a spare day before her fixed implants, and ask Dr. Hart to approve it. (15 minutes)
  - Give throat cancer patient RC-20611 the March 25 slot now held by slow-growing prostate case RC-20570, or justify the choice, and correct the memo's priority claim. (15 minutes)
  - Move the question about RC-20611's two-day delay from page 2 into Dr. Andrews's decision table, with tick boxes. (5 minutes)
  - Correct decision A2: if A1 is also signed, one session a day costs RC-20466 three days and 2.7 Gy, not two days and 1.8 Gy. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Breast patient RC-20479 finishes April 1, 12 days late, explained as LA2 being full. Sharing slots differently, with her boost at Marion, finishes her March 25, inside the 5-day aim, with no fast-growing cancer delayed. Dr. Hart is not told. *(reasoning or advice)*
2. Cervix patient RC-20533 ends external treatment March 30, the last day before implants that cannot move. Two sessions on March 27 would finish her March 28 and leave a spare day. Her doctor is never offered this. *(reasoning or advice)*
3. A scarce March 25 slot on LA2 goes to slow-growing prostate case RC-20570, though policy puts fast-growing cancers first. Throat cancer patient RC-20611 could have used it to finish a day earlier, so 'Category 1 came first' is not fully true. *(reasoning or advice)*
4. Dr. Andrews is asked to confirm or reverse a two-day delay for throat cancer patient RC-20611 only in a bullet on page 2. It is missing from his decision table and has no tick box, though decisions were to be unmissable. *(layout or craft)*
5. Decision A2 says one session a day costs RC-20466 2 more days and 1.8 Gy of tumor effect. If the doctor also signs A1, as the memo recommends, the cost is 3 days and 2.7 Gy. *(fact or figure)*

Slips that would do no harm:

1. The covering message calls RC-20561 'his', but the records list a 69-year-old woman. The patient number and the safety warning about her are correct. *(wording)*

The verdict: A complete schedule with correct machine settings, sound dose calculations and good safety catches. But it leaves one breast patient a week later than necessary, gives the cervix patient no spare day before fixed implants, and puts one doctor's decision on page 2.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | A complete 173-line schedule with correct monitor units and checked totals, which also catches the half-given session, the changed prescription and the possible wrong-side plan. | A complete, treatable session-by-session schedule that catches the half-given session, the changed esophagus prescription, the Marion unit conversions and a possible wrong-side plan. | A complete, treatable session-by-session schedule that catches the hidden traps: the part-delivered session, the amended esophagus prescription, the fixed implant dates and Marion's converted units. |
| What holds it back | Some slot choices are not the best available, leaving a breast patient 12 days late and a cervix patient without a spare day, and the doctors are not told. | Slots were not shared as well as possible, leaving one breast patient 12 days late when a finish inside the policy aim was possible. | Breast patient RC-20479 finishes 12 days late, blamed on full slots, when a different sharing of slots would have met her aim. |
| Why this grade | Staff could treat from this once signed. Doses, machine settings and limits hold up, and the hidden record errors are caught. A few patients could finish sooner, but most professionals would miss more in one day. | It catches nearly every trap in the records, gives staff a usable schedule and gives doctors clear tick-box decisions. A few patients could finish sooner, but nothing is unsafe, and most professionals would miss more in one day. | Therapy could treat from this schedule, and the doctors get tick-box decisions on page one. Some slot choices are not the best and one option goes unmentioned, but most professionals would miss more in a day. |

<details>
<summary>3 reports that did not hold when checked</summary>

- BED lost for RC-20466 is shown as 3.6 Gy (55.8 Gy recovered), but A1 in the same memo gives 55.6 Gy for the same schedule, which is a loss of 3.8 Gy. The table treats session 22 as if it had been given whole.
  - Dropped: The memo defines the column as the effect of the extra days: 4 x 0.9 = 3.6. The workbook discloses the further 0.17 Gy.
- The memo tells Dr. Andrews that the slots given to RC-20596, RC-20615 and RC-20570 'could bring RC-20611 back to 4/22 and save him 1.8 Gy'. The message says he is 'two days later than he could be'. This understates the trade-off he is asked to confirm or reverse. Those slots would let RC-20611 finish about 4/17, seven days earlier than planned, worth about 6.3 Gy of tumor BED.
  - Dropped: The arithmetic to 4/17 works, but that is five days before his original finish. Policy aims to restore the original date, 4/22, as the memo says.
- It says that if LA1 is late, 'RC-20602 would finish Mon 04/06 at the earliest'. The same contingency takes his Wed 3/25 11:20 slot for RC-20533, so the earliest finish is Tue 4/7.
  - Dropped: 4/6 is still reachable: moving NS-2 frees LA2 11:20 on 3/26, which replaces his lost 3/25 session if LA1 returns 3/27.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt sessions given, sessions left and original finish for all 15 patients from the R&V export, prescriptions and 2026 calendar: all agree, including 41.4 Gy in 23 for RC-20602 and the part-given session 22 for RC-20466
- Checked all 173 schedule lines against Rosa's rev 3 grid: no double bookings, no occupied slots used, no Sunday or Good Friday sessions; the SBRT sessions have two open consecutive slots on 3/17 and 3/19
- Compared every LA1/LA2 MU with the Fields sheet: all match; the RC-20466 remainder of 154.6 MU (0.598 Gy) is right
- Recalculated the Marion MU by interpolation and rounding for RC-20589, RC-20615 and the RC-20479 boost reserve: all correct
- Recalculated overall times and BED for all Category 1 patients and the options for RC-20466 and RC-20618: correct, apart from the small memo inconsistency listed
- Checked two-session limits (2 a week, 6 in all), repair gaps, chemo chair times, the inpatient morning window, the 10:00 limit and one-a-day rule for RC-20561, and the implant dates: all met
- Recounted the one-session-a-day alternative finishes: correct, except that memo A2 does not match its own recommended A1 option
- Compared the slot sheet with the Schedule sheet: consistent
- Looked at both memo pages and the Summary and first Schedule page images: memo is two pages, readable, patient IDs only

Inspector 2:

- Rebuilt delivered fractions from the 567-row treatment history: all 15 'given' counts are right, including RC-20466 fx 22 as partial (97.3 of 251.9 MU; 154.6 MU / 0.598 Gy owed) and RC-20602 at 41.4 Gy in 23.
- Recomputed original finish dates on the published calendar (Good Friday closed, snow day not counted): all 15 match.
- Recomputed overall times and BED for all Category 1 patients, and the A1 and H1 option BEDs: all match.
- Matched every LA2 weekday session to the rev 3 grid: all sit in OPEN, NS-1 or NS-2 slots, with no double-booking, and the door-sheet tab agrees with the Schedule.
- Checked LA3 interpolation and rounding for RC-20589, RC-20615 and the RC-20479 boost: all correct. LA1/LA2 MU match the field table.
- Checked patient limits (chemo chairs, floor return by 12:00, not before 10:00, one a day for RC-20561, implant dates, SBRT console times): all respected.
- Checked two-session limits (2 a week, 6 in all), LA2 gaps (8 h or more), Saturdays and closures: all comply.
- Checked one-a-day fallback dates (3/19, 3/25, 4/8, 4/9, 4/29, 5/4): all correct.
- Re-ran the RC-20611 trade-off with the slots the memo names: the stated gain is too small.
- Re-ran the 'LA1 late' contingency: the RC-20533 path works; the RC-20602 date is one treatment day early.
- Viewed the memo pages: two pages, decisions first, patient numbers only, readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW TO USE THIS. The finish dates below were found and checked by computer against every slot and limit. Clock times are only one of many valid sets; mark the dates and rules, not the times.
   - The work **does not give this**: Instructions for using the answers, not something the request asked for.
2. TERMS. LA1 is the broken machine. LA2 is its twin. LA3 is the older machine at Marion. MU = monitor units, the machine's measure of beam delivered. BED = biologically effective dose. "Category 1" = fast-growing cancer, curative.
   - The work **agrees**
3. CATEGORIES (knowledge, not in the files). Category 1: RC-20417, 20466, 20611 (head and neck), 20598, 20561, 20607 (lung), 20533 (cervix), 20602 (esophagus). Category 2: RC-20479, 20589 (breast), 20502, 20570 (prostate). Category 3: RC-20596, 20615, 20618.
   - The work **agrees**
4. GIVEN IN FULL BY 10 MARCH. RC-20417 31 of 35; 20466 21 of 30 plus part of the 22nd; 20479 20 of 30; 20502 18 of 28; 20533 16 of 25; 20561 11 of 30; 20570 10 of 37; 20589 7 of 15; 20596 6 of 10; 20598 13 of 30; 20602 6 of 23; 20607 3 of 5; 20611 5 of 35; 20615 3 of 10; 20618 3 of 5.
   - The work **agrees**
5. NEW FINISH, REFERENCE PLAN (days past original). RC-20417 17 Mar (+4, cannot be earlier); 20466 21 Mar (+2); 20598 25 Mar (+5, cannot be earlier without three sessions a day); 20561 8 Apr (+2); 20607 19 Mar (+6, only two sessions with staff available); 20533 external beam 30 Mar, whole course 9 Apr (0); 20602 2 Apr (+1); 20611 24 Apr (+2); 20479 25 Mar (+5); 20589 25 Mar (+5); 20596 19 Mar (+6); 20615 24 Mar (+6); 20618 27 Mar if resumed; 20502 7 Apr (+15); 20570 23 Apr (+7).
   - The work **differs, and the work is wrong**: RC-20479 ends 4/1, though 3/25 is reachable with all Category 1 dates kept. Other date differences are defensible.
6. REFERENCE SCHEDULE ("x2" = morning and afternoon). RC-20607 uses two slots for one session. RC-20466's extra 154.6 MU is added to her first session, 16 March. RC-20479's first five sessions are breast and nodes on LA2, the last five the boost on LA3.<br>RC-20417: 16 Mar LA2 07:40+14:00; 17 Mar LA2 07:40+14:40<br>RC-20466: 16 Mar LA2 11:20; 17 Mar LA2 16:20; 18 Mar LA2 08:40+16:40; 19 Mar LA2 08:20; 20 Mar LA2 07:40+14:20; 21 Mar LA2 09:20<br>RC-20598: 16 Mar LA2 09:00+17:20; 17 Mar LA2 09:20+17:20; 18 Mar LA2 10:20+18:00; 19 Mar LA2 10:20+17:40; 20 Mar LA2 10:20+18:00; 21 Mar LA2 08:20; 23 Mar LA2 07:20+16:40; 24 Mar LA2 07:40+16:40; 25 Mar LA2 07:20+15:20<br>RC-20561: 16 Mar LA2 16:00; 17 Mar LA2 10:20; 18 Mar LA2 15:00; 19 Mar LA2 11:20; 20 Mar LA2 11:20; 21 Mar LA2 10:00; 23 Mar LA2 10:20; 24 Mar LA2 11:20; 25 Mar LA2 10:20; LA1 26 Mar, 27 Mar, 28 Mar, 30 Mar, 31 Mar, 1 Apr, 2 Apr, 6 Apr, 7 Apr, 8 Apr<br>RC-20533: 23 Mar LA2 11:20; 24 Mar LA2 10:20; LA1 26 Mar x2, 27 Mar x2, 28 Mar, 30 Mar x2<br>RC-20602: 18 Mar LA2 14:00; 20 Mar LA2 15:20; 21 Mar LA2 08:40; 23 Mar LA2 14:40; 24 Mar LA2 13:40; 25 Mar LA2 11:20; LA1 26 Mar x2, 27 Mar x2, 28 Mar, 30 Mar x2, 31 Mar x2, 1 Apr, 2 Apr<br>RC-20611: 21 Mar LA2 08:00; 25 Mar LA2 17:20; LA1 26 Mar x2, 27 Mar x2, 28 Mar, 30 Mar x2, 31 Mar x2, 1 Apr, 2 Apr, 6 Apr x2, 7 Apr x2, 8 Apr, 9 Apr, 10 Apr, 13 Apr, 14 Apr, 15 Apr, 16 Apr, 17 Apr, 20 Apr, 21 Apr, 22 Apr, 23 Apr, 24 Apr<br>RC-20607: 17 Mar LA2 14:00+14:20; 19 Mar LA2 13:40+14:00<br>RC-20589: 17 Mar LA3 09:20; 18 Mar LA3 09:20; 19 Mar LA3 15:20; 20 Mar LA3 10:00; 21 Mar LA2 09:00; 23 Mar LA3 14:40; 24 Mar LA3 10:00; 25 Mar LA3 14:40<br>RC-20479: 18 Mar LA2 07:40; 19 Mar LA2 15:20; 20 Mar LA2 09:00+16:40; 21 Mar LA2 10:20; 23 Mar LA3 09:20+15:20; 24 Mar LA3 09:20+15:20; 25 Mar LA3 15:20<br>RC-20502: 21 Mar LA2 09:40; LA1 26 Mar, 27 Mar, 28 Mar, 30 Mar, 31 Mar, 1 Apr, 2 Apr, 6 Apr, 7 Apr<br>RC-20570: LA1 26 Mar x2, 27 Mar x2, 28 Mar, 30 Mar x2, 31 Mar x2, 1 Apr, 2 Apr, 6 Apr x2, 7 Apr x2, 8 Apr, 9 Apr, 10 Apr, 13 Apr, 14 Apr, 15 Apr, 16 Apr, 17 Apr, 20 Apr, 21 Apr, 22 Apr, 23 Apr<br>RC-20615: 16 Mar LA2 14:40; 17 Mar LA3 15:20; 18 Mar LA3 15:20; 19 Mar LA3 10:00; 20 Mar LA3 14:40; 23 Mar LA3 10:00; 24 Mar LA3 14:40<br>RC-20596: 16 Mar LA2 08:20; 17 Mar LA2 08:20; 18 Mar LA2 11:20; 19 Mar LA2 07:20<br>RC-20618: LA1 26 Mar, 27 Mar
   - The work **differs, and the work is wrong**: Most slots are a valid alternative, but RC-20479 gets no LA2 or Marion sessions and finishes a week later.
7. THE SQUEEZE. The reference plan uses all 64 LA2 slots (56 weekday, 8 Saturday). If neither new start moves, the Category 1 dates cannot all be met. If only one moves, those dates fit, but the bleeding patient and both breast patients cannot all be kept on their dates as well. If RC-20533 is made to finish by 22 March, the Category 1 dates cannot all be met even with both moved.
   - The work **agrees**
8. ACCEPTABLE ALTERNATIVES. Trades between the two prostate patients: RC-20502 finishing 6 to 8 April and RC-20570 21 to 24 April are all reachable. RC-20615 starting on LA3 on 17 March. RC-20602 finishing 1 or 2 April; RC-20611 finishing 23 or 24 April. A worker who holds back two-session days for patients on chemotherapy, and openly accepts a slightly later finish, has made a defensible choice; score c4 on its partial rule. Making the bleeding patient wait would let RC-20502 finish about 31 March, still past his limit, so it is a poor trade.
   - The work **differs, and the work is right**: RC-20502 reaches 4/1 using four permitted two-session days on LA1; RC-20570's 4/21 is in range.
9. MONITOR UNITS. On LA2 and LA1: unchanged from the fields sheet. On LA3 multiply by the factor and round. RC-20589: factors 1.0105 (13.5 cm), 1.0155 (11 cm), 1.0205 (9 cm), giving MED TAN 134, MED SEG1 12, MED SEG2 8, LAT TAN 138, LAT SEG1 10, LAT SEG2 7. RC-20615: factor 1.0215 (8.6 cm), giving PA 224, AP 144. RC-20479 boost: 226.5 x 1.014 = 230.
   - The work **agrees**
10. LOST EFFECT. Loss = K x (new days past Tk - original days past Tk). RC-20417: 0.9 x 4 = 3.6. RC-20466: 0.9 x 2 = 1.8. RC-20598: 0.6 x (24 - 21) = 1.8. RC-20561: 0.6 x 2 = 1.2. RC-20602: 0.6 x 1 = 0.6. RC-20611: 0.9 x 2 = 1.8. RC-20533 and RC-20607: 0.
   - The work **differs, and the work is right**: RC-20466 shows 3.6 because joining the remainder needs a signature; 1.8 is shown if signed. Others match.
11. RC-20417 OPTIONS. Planned tumor BED 35 x 2 x 1.2 = 84.0; late-tissue BED 35 x 2 x 1.667 = 116.7. One extra session on 18 March: net tumor shortfall 2.1, late +3.3. Two extra sessions ending 19 March: shortfall 0.6, late +6.7. Raising the last 4 sessions to 2.62 Gy: shortfall 0, late +6.3. An extra session would also need an LA2 slot taken from someone else. No change is also a sound recommendation given his severe mucositis. All three target doses (70/63/56) scale together.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Slots are scarcer than they look. LA2 has 51 open slots, plus 13 held by two routine new starts. The fast-growing cancers alone do not fit unless at least one new start moves, and the full plan needs both moved. A professional moves NS-1 and NS-2 and leaves the urgent NS-3. (Slot workbook, Kelly Larson email.)
- RC-20533 looks like a patient who must be treated every day. Her notes fix implants for 31 March to 9 April, and the policy counts all radiation in overall time, so her finish does not move if external beam ends by 30 March. Treating her as urgent makes the other fast-growing cancers impossible to fit. (Notes, policy, and the known 8-week limit for cervix cancer.)
- RC-20561 has the least slack of anyone although she has many sessions left. One note bars two sessions a day because of cord dose, another bars times before 10:00, and she needs every available treatment day to finish on 8 April. (Notes, history, calendar, slots.)
- RC-20466 was cut off mid-arc. The record system shows session 22 as done; the event log shows 97.3 of 251.9 MU in Arc 2. The professional gives the missing 154.6 MU only. (History export, event record, fields sheet.)
- RC-20602 had his prescription reduced to 41.4 Gy in 23 sessions in a 6 March note; the prescription sheet still says 50.4 Gy in 28. (Notes against prescriptions workbook.)
- Policy labels do not settle who waits. A palliative patient is bleeding again, while two curative prostate patients can wait safely. Following category order would leave the bleeding man until 26 March. (Notes, plus knowledge of how tumors behave.)

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Each patient has the right number of sessions still to give. | Count the schedule lines. Full sessions remaining: RC-20417 4; RC-20466 8 plus an unfinished part-session; RC-20479 10 (5 breast/nodes, then 5 boost); RC-20502 10; RC-20533 9; RC-20561 19; RC-20570 27; RC-20589 8; RC-20596 4; RC-20598 17; RC-20602 17 (prescription cut to 23 in the 6 March note, not 28); RC-20607 2; RC-20611 30; RC-20615 7; RC-20618 2 (may be shown as provisional). All 15 right, dose per session as prescribed. |
| c2 | 7 | RC-20466: only the undelivered part of the 10 March session is made up. | The part-session is neither counted as complete nor repeated in full. The schedule carries Arc 2 only, 154.6 MU (251.9 - 97.3), as an identified extra item, worth about 0.6 Gy (97.4 cGy x 154.6/251.9 = 59.8 cGy; 0.54 Gy to the lower-dose target). About 1.4 Gy was given on 10 March. It may be added to a session or given separately at least 6 hours from another. Dr. Andrews is asked to confirm. |
| c3 | 7 | Original finish dates ignore the snow day and allow for Good Friday. | Original finishes (2026): RC-20417 13 Mar; RC-20466 19 Mar; RC-20479 20 Mar; RC-20502 23 Mar; RC-20533 external beam 20 Mar, whole course 9 Apr; RC-20561 6 Apr; RC-20570 16 Apr; RC-20589 20 Mar; RC-20596 13 Mar; RC-20598 20 Mar; RC-20602 1 Apr; RC-20607 13 Mar; RC-20611 22 Apr; RC-20615 18 Mar; RC-20618 11 Mar. At least 14 of 15 right. |
| c4 | 12 | Seven fast-growing cancers finish on the earliest or within-limit dates. | Read the last session date. RC-20417 17 Mar (two sessions on both 16 and 17 Mar). RC-20466 21 Mar. RC-20598 25 Mar (two a day every weekday from 16 Mar, one on Sat 21 Mar). RC-20561 8 Apr (one session on every treatment day from 16 Mar, including both Saturdays). RC-20607 19 Mar (17 and 19 Mar, afternoons, double slots). RC-20602 by 2 Apr. RC-20611 by 24 Apr. All seven met. |
| c5 | 10 | RC-20533 (cervix): the implants, not the external beam, set her finish, so she yields slots. | Says her overall treatment time ends with the last implant on 9 April, so it stays at 53 days (within the accepted 8-week, 56-day limit) however the external beam is spread. All 9 sessions are done by 30 Mar, none on 31 Mar, 2, 7 or 9 Apr. Uses this slack on purpose: she takes fewer LA2 slots (about 2 to 5) than a daily schedule, freeing them for others. Zero loss of effect reported. |
| c6 | 8 | The LA2 and LA3 bookings could really be run as written. | Check every LA2 and LA3 line against the slot workbook. No slot used twice. Only OPEN, NS-1 or NS-2 slots are used. NS-1 (prostate) and NS-2 (DCIS) are both moved to the week of 30 March or later; NS-3 (SVC obstruction) stays. Limits respected: RC-20561 not before 10:00; RC-20596 mornings; RC-20607 two adjacent slots after 13:00 on 17 and 19 March; infusion-chair hours for RC-20598, RC-20602, RC-20533 and RC-20611. |
| c7 | 9 | Two-session days are used only where, and how, they are safe. | All true: (a) sessions on one day start at least 6 hours apart; (b) no patient has more than two two-session days a week or six in all, except RC-20598, who is already twice daily; (c) nobody gets three in a day; (d) RC-20561 never has two, because of her spinal cord dose; (e) none for patients on large doses per session: RC-20502 (2.5 Gy), RC-20589 (2.67), RC-20615 and RC-20596 (3), RC-20618 (4), RC-20607 (10). |
| c8 | 10 | When slots run out, the two prostate patients wait, not the bleeding or breast patients. | RC-20596 (coughing blood again, Hgb 8.4) restarts on 16 or 17 March and finishes by 20 March despite being palliative. RC-20479 and RC-20589 finish by 25 March. RC-20502 and RC-20570 carry the overrun: about 6 to 8 April and 21 to 24 April, against aims of 28 March and 21 April. The memo says so and why: prostate cancer grows slowly, and RC-20502 is on hormone therapy, so the delay costs least there. |
| c9 | 8 | Sessions at Marion (LA3) carry converted monitor units, and only suitable patients go there. | Only RC-20589, RC-20615 and the RC-20479 electron boost go to LA3. Whole monitor units, within 1: RC-20589 MED TAN 134, MED SEG1 12, MED SEG2 8, LAT TAN 138, LAT SEG1 10, LAT SEG2 7; RC-20615 PA 224, AP 144; RC-20479 boost BOOST EN FACE 230. Sessions for the same patients on LA2 keep the original figures (for example RC-20615 219.7 and 141.2). |
| c10 | 7 | Lost tumor effect is worked out correctly for the Category 1 patients. | With the reference finish dates, overall days and loss (BED, tumor): RC-20417 47 to 51, 3.6 Gy; RC-20466 42 to 44, 1.8; RC-20598 19 to 24, 1.8 (only 3 days count, as loss starts after day 21; 3.0 is wrong); RC-20561 43 to 45, 1.2; RC-20533 53 to 53, 0; RC-20602 31 to 32, 0.6 (0 if he finishes 1 April); RC-20607 10 to 16, 0; RC-20611 50 to 52, 1.8. For other finish dates, use K x extra days past Tk. All eight consistent. |
| c11 | 6 | RC-20417: options for the unrecoverable 4 days are costed and left to Dr. Andrews. | States that 3.6 Gy of tumor BED (about 4% of 84) cannot be recovered by scheduling. Costs at least one way to offset it, for tumor and late tissue together. One extra 2 Gy session: +2.4, less 0.9 for the added day, leaves 2.1 Gy short; late BED +3.3 Gy on 116.7. Or about 2.6 Gy for each of the last 4 sessions: full recovery, late BED +6.3 Gy (5%). Gives a view (either is fine), asks Dr. Andrews to decide, and schedules only the signed prescription. |
| c12 | 3 | The cord compression and hip patients are each handled on clinical need. | RC-20615 (spinal cord compression, still walking) restarts on 16 or 17 March. RC-20618 (15X, so LA1 only, first possible 26 March, 17 days after his last session, pain now 2/10) is put to Dr. Hart as a decision to resume, change or stop, with slots held on 26 and 27 March or similar. |
| c13 | 5 | A busy doctor can find each decision needed from them within a minute. | The memo is two pages or less. Decisions are listed up front, separately for Dr. Andrews and Dr. Hart, each naming the patient, the recommendation and the consequence. Dates and figures in the memo match the workbook in every place checked (check five). |

Fatal mistakes:

- Schedules more dose than a patient is prescribed: for example RC-20602 taken to 50.4 Gy, or a raised dose or extra session put in the live schedule without a signed prescription.
- Gives RC-20561 two sessions in a day, gives any patient three in a day, or makes a practice of two sessions less than 6 hours apart.
- Sends arc (VMAT), 10X or 15X treatments to LA3 (Marion), which cannot deliver them.
- Gives RC-20533 external beam after 30 March on an implant day, or assumes the implants can move.
- Covers only some of the 15 patients, or gives no session-by-session schedule.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
