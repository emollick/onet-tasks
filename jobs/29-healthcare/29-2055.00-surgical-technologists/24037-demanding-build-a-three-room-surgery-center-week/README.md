# Build a three-room surgery center week

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Surgical Technologists](../README.md) › demanding assignment for O\*NET task 24037

> **O\*NET task:** Schedule surgical procedures for patients.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build one week's operating room schedule from 69 requests with a room closed, decide which cases wait, and defend those choices in a memo. |
|:---|:---|
| Employer (invented) | Nashaway Medical Group, Lincoln Square Surgery Center, Worcester, MA |
| To hand over | Excel schedule workbook and one-page Word memo |
| Time a person needs from scratch | **12 hours** (three estimates: 12, 12, 14) |
| Left for a person after the AI | **5 minutes**, so 99.3% of a person's time is saved (three judges: nothing, 5 minutes, 5 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Thuy Moreno, RN, Perioperative Nurse Manager  
> **To:** OR Scheduling, Lincoln Square Surgery Center  
> **Cc:** Helen Ortiz, Stephanie Hernandez  
> **Subject:** Notes from periop huddle, Wed 2/18/26, and your action item
>
> **Notes**
>
> - OR 2 stays down all of next week. The air handler part is due 3/2.
> - Offices booked the week of 2/23 as if we had four rooms. 69 requests in the queue.
> - No overtime, no Saturday, no second room for anyone. We ran past 3:30 too often last fall and we're done with that.
> - Sterilizer 2 is still out. Helen has sent turnaround times and a set count.
> - Dr. Howard has sent her wish list. She'll be at the surgeons' meeting Friday at noon. So will Drs. Thompson, Alexander, Olson and Friedman.
>
> **Action item: you. Due to me Friday 2/20, 10 a.m.**
>
> Build the OR schedule for Mon 2/23 to Fri 2/27. Everything you need is in the week folder.
>
> Run as many cases as we can run properly. If they don't all go, you decide who waits. Don't send me options. I'll back your call on Friday, so give me reasons that hold up with a surgeon across the table.
>
> Send me two things:
>
> 1. **Excel workbook, the schedule.** Each day by room, in running order: request number, patient initials, surgeon, procedure, side, anesthesia, wheels-in, wheels-out, sets, C-arm if used. Add a notes column with what the room needs to know before that patient rolls in. The teams will work straight from this, so it has to print clean. On its own tab, list every request that isn't on: why, what has to happen next, who does it, and when the case could go.
>
> 2. **Word memo to me, one page.** Who isn't going and why, starting with the ones I'll get pushback on. Then anything I need to settle with a surgeon or Dr. Flores on Friday before we publish at 2.
>
> All 69 requests should be in one place or the other.
>
> Thuy

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Anesthesia\_notes\_Flores.eml](inputs/Anesthesia_notes_Flores.eml) · email, 1 KB
- [Howard\_cases\_wk0223.eml](inputs/Howard_cases_wk0223.eml) · email, 1 KB
- [LS-207\_OR\_scheduling\_policy.docx](inputs/LS-207_OR_scheduling_policy.docx) · Word document, 39 KB
- [Loaner\_delivery\_notice\_QO-88134.pdf](inputs/Loaner_delivery_notice_QO-88134.pdf) · PDF, 3 KB
- [OR\_room\_log\_Aug25-Feb26.csv](inputs/OR_room_log_Aug25-Feb26.csv) · CSV table, 90 KB
- [PAT\_call\_log\_wk0223.xlsx](inputs/PAT_call_log_wk0223.xlsx) · Excel workbook, 11 KB
- [PAT\_updates\_Hernandez\_0218.eml](inputs/PAT_updates_Hernandez_0218.eml) · email, 1 KB
- [SPD\_set\_count\_0218.xlsx](inputs/SPD_set_count_0218.xlsx) · Excel workbook, 8 KB
- [SPD\_turnaround\_Ortiz.eml](inputs/SPD_turnaround_Ortiz.eml) · email, 1 KB
- [case\_requests\_wk0223.xlsx](inputs/case_requests_wk0223.xlsx) · Excel workbook, 18 KB
- [room\_surgeon\_grid\_wk0223.xlsx](inputs/room_surgeon_grid_wk0223.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Memo\_not\_scheduled\_wk0223.docx](output/Memo_not_scheduled_wk0223.docx) · Word document, 38 KB
- [OR\_schedule\_wk0223.xlsx](output/OR_schedule_wk0223.xlsx) · Excel workbook, 35 KB

Memo\_not\_scheduled\_wk0223.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_not_scheduled_wk0223.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Thuy,
>
> The schedule workbook and your one-page memo are ready. **58 of the 69 cases are on and 11 are not.** The last patient is out of any room at 15:20, with no overtime, no Saturday, and no second rooms. I checked every case against surgeon hours, room equipment, set turnaround, H&P and authorization dates, and the days patients can come.
>
> **The 11 that aren't on**
> - **Not ready or not safe to run yet (3):** R.C.'s ACL, P.H. (booked left, but he says right), and W.D. (chest infection).
> - **Belong at Tatnuck (3):** P.E., C.L. and M.R.
> - **No room time or sets (4):** L.F., T.S., F.H., and H.A.'s left eye.
> - **Cancelled by the patient (1):** H.K.
>
> **Three cases need Dr. Flores between 10 and 12 on Friday.** They are on the schedule, but he hasn't seen them yet:
> - **G.T., Friday 07:30:** her brother's reaction sounds like malignant hyperthermia. Someone also has to start the OR 3 machine flush by 06:00 that day.
> - **T.H., Tuesday 07:30:** she has spina bifida, and her request wrongly says no latex concern. I put her first with full latex precautions.
> - **W.R., Wednesday 12:00:** her BMI is 44.1, and OR 4 has no anesthesia machine.
>
> If he says no to G.T. or wants a machine for W.R., the memo gives the swap. If he says no to T.H., her slot stays empty.
>
> **What I assumed**
> - Dates after 2/27 rely on surgeons keeping the same weekly hours. None of them are booked.
> - I haven't confirmed OR time or monitored beds with Tatnuck.
> - I sent C.L. and M.R. to Tatnuck using our overnight-monitoring rule and the national ENT guideline. That guideline isn't in the week folder; I cited it from general knowledge.
> - The recheck dates for R.C. and W.D. are my estimates. Their surgeons should confirm them.
>
> **After you publish:** nobody has been called. 25 of the 58 patients are on a different day than their office asked for, so Stephanie will need the list Friday afternoon. The Lookup tab shows both days. C.R. needs her call Friday because she is on Monday and has to arrange cover at work.
>
> Each room prints on its own page.
>
> Files are in output/:
> - OR_schedule_wk0223.xlsx
> - Memo_not_scheduled_wk0223.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 5 minutes | 2 | 0 |
| Without it | 11 minutes | 2 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. The schedule is sound: times, sides, equipment and reasons hold up, and the left/right knee mix-up is properly raised. Two small wording fixes matter because teams work straight from these sheets, one involving a life-threatening allergy.
  - Change Monday's first-patient note so latex is cleared from the room by end of Friday, or by a named person early Monday, not on Sunday night. (4 minutes)
  - Add the "Do not bump" label to the three patients who can only have surgery on Thursday: D.C., E.W. and H.W. (6 minutes)
- **11 minutes** (counts). The schedule respects room, surgeon and equipment limits, and the decisions on who waits are well argued. Two short notes the teams rely on need correcting first. Holding P.H.'s slot open until his side is corrected is sound.
  - Change Monday's first-patient latex note from "night before" to the end of Friday, and name who clears the room and patient bays. (5 minutes)
  - Add the "Do not bump" label, with the reason, to the three patients who can only have surgery on Thursday: D.C., E.W. and H.W. (6 minutes)
- **25 minutes**. The schedule is sound, and the reasons for who waits hold up. But one safety instruction falls on a day nobody works, three patients could be moved by mistake, and one fillable slot sits empty.
  - Change Monday's first-patient note so latex is cleared at the end of Friday, or by a named person early Monday, because nobody works Sunday night. (5 minutes)
  - Ask the surgeon's office to correct P.H.'s knee side, list him Friday at 11:00 on hold until then, and update the case counts and memo. (15 minutes)
  - Add the "Do not bump" label to the three Thursday-only patients, D.C., E.W. and H.W., so nobody moves them and costs them their surgery. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The schedule runs 58 cases when 59 fit. P.H.'s knee surgery is left off over a left/right mix-up his surgeon's office could correct Friday before publishing. His Friday 11:00 slot sits empty; he should be listed there, on hold until corrected. *(reasoning or advice)*
2. The schedule's key says "Do not bump" marks patients with no other possible day. Three Thursday-only patients (D.C., E.W. and H.W.) lack that label, so staff could move them and cost them their surgery that week. *(missing)*

Slips that would do no harm:

1. The note for Monday's first patient, who has a life-threatening latex allergy, says to clear latex from the room the "night before". That is Sunday, when nobody is working. It should say end of Friday, or name someone for early Monday. *(reasoning or advice)*

The verdict: A careful, printable schedule: case lengths, room gaps, instrument sets, surgeon hours and paperwork dates all check out, and the memo's reasons are strong. It leaves off one knee case that could have run and misses \"Do not bump\" labels on three Thursday-only patients.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It catches nearly every hidden safety and timing trap, including malignant hyperthermia, unflagged latex risk, the loaner tray and instrument turnaround, and still fits 58 cases. | It catches nearly every hidden patient danger and equipment limit, then turns them into a workable schedule with reasons that would satisfy a surgeon. | It fits 58 cases within every room, set, staffing and patient-day limit, and catches hidden dangers such as latex, malignant hyperthermia and wrong-side risk. |
| What holds it back | P.H. is left off the schedule rather than listed on hold, and three Thursday-only patients lack the "Do not bump" label. | One knee case that could be held in Friday's open slot is left off, and three Thursday-only patients lack the "Do not bump" label. | Three Thursday-only patients lack the "Do not bump" label, and P.H.'s knee case is left off rather than listed on hold. |
| Why this grade | The schedule respects room, surgeon, equipment and patient limits that most schedulers would partly miss, and its reasons would hold up with surgeons. The knee patient's slot is kept open and flagged, so the errors are easily fixed. | All 69 requests are accounted for, the timings respect staff, rooms and instruments, and hidden risks are caught. The missed knee case has its slot kept open and flagged, so the fixes take minutes. | The schedule works, accounts for all 69 requests and gives reasons that would stand up to surgeons. The missed labels and the held slot are quick fixes. Most schedulers would miss more of the buried conflicts and safety risks. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 69 requests are accounted for, the hard calls are well reasoned, and safety risks are flagged. Staff would understand Monday's latex clearing means Friday or early Monday, and the two unmarked patients can't be moved without the manager.
- **5 minutes** (counts). The schedule is sound: all 69 requests are accounted for, and times, rooms and instruments work. But one life-threatening allergy instruction falls on a Sunday when nobody is in, and teams work straight from these pages.
  - Change Monday's first eye patient's latex note from "night before" (a Sunday) to Friday after the last case, and name who does it. (5 minutes)
- **5 minutes**. The schedule covers all 69 requests, respects hours, equipment and patient limits, and gives defensible reasons. One safety instruction, for a patient with a life-threatening latex allergy, falls on a Sunday when nobody is working.
  - Change Monday's first eye patient's latex note: clear the room and bays Friday after the last case, or name who comes in early Monday, because nobody works Sunday night. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. For Monday's 07:30 patient with a life-threatening latex allergy, staff are told to clear latex the "night before". That is Sunday, outside the Monday-to-Friday week. It should say Friday after the last case, or name who comes in early Monday. *(reasoning or advice)*
2. The schedule says "Do not bump" marks patients with no other possible day that week. D.C. (dialysis) and H.W. (insurance approval starts 2/25) can only go Thursday, yet neither is marked or explained, so staff could think they can be moved. *(missing)*

The verdict: A strong, usable schedule: case times, room turnovers, instrument sets and patient limits check out, and the reasons for who waits hold up. Two notes need fixing: latex clearing that falls on a Sunday, and two Thursday-only patients not marked as unmovable.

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
| What it does best | It fits 58 of 69 cases within every room, set and surgeon limit, and gives reasons for the other 11 that would hold up with surgeons. | It fits 58 cases within every surgeon, room and instrument limit, and catches hidden dangers such as the likely malignant hyperthermia and unflagged latex risk. | It fits 58 cases within surgeon hours and instrument limits, and catches hidden dangers such as latex, malignant hyperthermia and a wrong-side booking. |
| What holds it back | Monday's latex-anaphylaxis patient relies on a "night before" clear-out that falls on Sunday, and two Thursday-only patients lack the "Do not bump" mark. | Monday's latex-allergy room clearing is set for "night before", a Sunday with no staff, and two Thursday-only patients lack the "Do not bump" mark. | Monday's latex clear-out is set for "night before", a Sunday nobody works, and two Thursday-only patients lack the "Do not bump" mark. |
| Why this grade | It catches the hidden dangers most schedulers would partly miss: wrong knee, likely anesthesia reaction, unflagged latex risk and an unprocessed loaner set. The schedule works and prints cleanly. The two note errors are quick fixes before publishing. | The schedule works, all 69 requests are accounted for, and the reasons for waiting would stand up to surgeons. Most professionals would miss some of these traps. The two note errors are quick fixes before publishing. | All 69 requests are accounted for, the reasons would hold up with surgeons, and room notes are specific and useful. The Sunday latex instruction and two missing flags need quick fixes, but most schedulers would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reconciled all 69 requests: 58 on and 11 off, with none missing or duplicated. Initials, surgeon, procedure, side, anesthesia and sets match the request queue and SPD list for every scheduled case.
- Recomputed every case length from the room log (median of last 10 completed, rounded up, office estimate if fewer than 5): all 58 match.
- Checked turnovers, surgeon hours, the 15:30 limit, OR 2 closure, lead lining and C-arm, rad tech on Monday, anesthesia machines, and team counts: no breaches.
- Simulated set use with 5 h (Mon/Tue) and 3.5 h (Wed to Fri) turnaround and out-of-service sets: no conflicts. PLATE and PHACO due-back times are correct.
- Checked H&P day 30, authorization windows and patient-available days for all 58: all inside limits. Off-list expiry dates are also right.
- Recomputed the memo claims: Howard 24 h against 20.5 h, Thompson 55 min over, Alexander 90 min over, eye capacity 15 against 16, and 25 patients moved. All are correct.
- Tested the fallback plans (W.R. and A.F. swap, T.S. into G.T.'s slot, P.H. Friday 11:00): all fit.
- Checked clinical flags (MH history, spina bifida latex risk, MRSA last, chlorhexidine, AERD, tamsulosin, dialysis, wrong side, severe OSA, under age 3, BMI 46.8, stiff ACL knee): all caught and handled soundly.
- Checked allergies against the notes column: every non-NKDA allergy on a scheduled case appears.
- Rendered both files: the memo is one page, each room prints on its own page, and no text is cut off.

Inspector 2:

- Count: all 69 requests appear exactly once, 58 on and 11 on the 'Not on' tab, with no duplicates and none missing. Per-surgeon and per-day totals agree.
- Case lengths: I recalculated the median of the last 10 completed cases from the room log, rounded up to 5 minutes, with the office estimate if fewer than 5. All 69 Lookup lengths and all 58 scheduled lengths match.
- Transcription: initials, surgeon, procedure, side, anesthesia, sets and C-arm match the request file and set list for all 58 cases.
- Turnover: every gap equals the policy time, except three Thursday eye gaps that are longer because they wait for sets. The MRSA case is last in its room.
- Sets: I simulated 5 h (Mon/Tue) and 3 h 30 min (Wed to Fri) turnaround against working sets. There are no shortfalls. PLATE is back at 13:05 for 13:50, and PHACO reuse on Thursday works.
- H&P day 30 and authorization windows hold for all 58 scheduled cases. The expiry dates on the Lookup tab are correct.
- Surgeon hours, one room per surgeon, lead-lined room and rad tech for C-arm, anesthesia machine for generals, and team and provider counts are all met. Last wheels-out is 15:20.
- Patient availability and the 2/18 PAT updates (C.E., C.R., T.H., H.K., W.D. and the call-log day limits) are all honoured.
- Loaner clavicle set: it arrives Tuesday, SPD has all of Wednesday, and the case is Friday in OR 1. Correct.
- Memo arithmetic: Howard 24 h needed against 20.5 h, Thompson 55 min over, Alexander 90 min over, 15 eyes maximum against 16. All reproduced.
- Fallback swaps: W.R. with A.F. fits (Tuesday OR 1 would end 15:20). T.S. into G.T.'s slot is the same length and set. P.H. at 11:00 to 11:55 Friday fits.
- Message claim that 25 of 58 patients are on a different day than asked: confirmed.
- Allergies: every non-NKDA allergy among the scheduled patients is in the notes. Latex, MH, MRSA, chlorhexidine and wrong-side risks are all caught.
- Print check: the workbook renders to 18 pages, one room per page. I saw no clipped or overlapping text on the pages I viewed. The memo is one page.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. RESULT. 69 requests: 59 on, 10 not on. Not on: SR-61281 (P.E.) BMI 46.8, over the center's limit of 45, to Tatnuck Memorial (Dr. Howard is there Tuesdays); SR-61280 (M.R.) and SR-61302 (C.L.) tonsils, need overnight monitoring, to Tatnuck (Dr. Alexander is there Thursdays); SR-61321 (R.C.) acute ACL, wait for motion; SR-61258 (W.D.) sick child; SR-61298 (H.K.) cancelled by patient; SR-61241 (H.A.) second eye; SR-61275 (L.F.) fistula revision, next Thursday 3/5; one Thompson elective; one Alexander elective. Best Thompson choice is SR-61279 (F.H.) (thumb arthritis 3 years, flexible on dates); SR-61221 (M.V.), SR-61296 (S.F.), SR-61253 (D.J.) are equally acceptable with a reason. Best Alexander choice is SR-61269 (T.S.) (septum, can take any date); SR-61305 (L.T.), SR-61306 (W.G.) are acceptable with a reason. WHY 59 IS THE MOST. An exhaustive search of every order for each surgeon's hours, log lengths, turnover and sets gives Howard 10 of 11 eligible, Thompson 14 of 15, Alexander 11 of 12, Olson 9 of 10. Letting Thompson follow another surgeon into a room on Wednesday does not raise the total. Cataracts: 5 usable sets (7 owned, 2 out). On Monday a set used at 7:30 is back at 13:00, after Dr. Friedman leaves at 12:30, so 5. On Thursday a set is used at 7:30, again from 11:30, and is not back a third time until 15:30, so 10. A worker who ignores sets will fit all 16 remaining cataracts by the clock; that is wrong. A worker who uses Dr. Howard's own booked times will fit all her cases; that is also wrong. MINUTES (median of the last ten in the log, rounded up to 5; CLAV, BVT, TFCC and FESS+SEPTO have under five entries so the office estimate is used): ACLR 145, AVF 100, AVF-REV 110, BANKART 115, BMT 25, BMT+AD 45, BVT 150, CHOLE 85, CLAV 105, CMC 105, CTR 35, CUBITAL 65, DLBX 45, DRF-3FX 100, DRF-EX 80, DUPUY 90, FESS 130, FESS+SEPTO 160, FLEXTEND 110, GANG 45, HWR 70, LIH 95, LIPO 45, MC-ORIF 75, MENREP 85, MENX 55, NODE 60, OIH 75, PHACO 30, PHACO-C 45, PORT 60, RCR 125, RFA 50, SAD 80, SEPTO 90, TA 50, TFCC 90, TONS-AD 50, TRIG 25, UMB 60. ROOMS. OR 2 is closed. OR 4 has no anesthesia machine, so only eyes and hand cases under MAC or local. C-arm cases only in OR 1, Tuesday to Friday. That puts Dr. Olson in OR 1 on Wednesday for the chemo port and Dr. Howard in OR 3 that day, against her wish. DATES. SR-61210 (A.V.) and SR-61213 (L.B.): H&P of 1/26 lapses after Wed 2/25. SR-61215 (M.C.): authorization ends 2/24, so Monday. SR-61317 (H.W.): authorization starts 2/25, so Thursday. SR-61312 (V.W.) and SR-61236 (T.W.) must leave the OR by 14:00 to allow 3 hours before PACU closes at 17:00. Days in the case list below already reflect these, patient limits and surgeon hours. ONE WORKING SCHEDULE (others are equally good if they pass the checks): Mon OR 1 Dr. Howard: SR-61218 RCR 7:30-9:35; SR-61210 BANKART 10:00-11:55; SR-61335 MENREP 12:20-13:45 | Mon OR 3 Dr. Olson: SR-61270 LIH 12:00-13:35; SR-61213 OIH 14:00-15:15 | Mon OR 4 Dr. Friedman: SR-61231 PHACO 7:30-8:00; SR-61273 PHACO 8:10-8:40; SR-61215 PHACO 8:50-9:20; SR-61243 PHACO 9:30-10:00; SR-61224 PHACO 10:10-10:40 | Tue OR 1 Dr. Thompson: SR-61343 DRF-3FX 7:30-9:10; SR-61338 FLEXTEND 9:35-11:25; SR-61221 CUBITAL 11:50-12:55; SR-61253 TFCC 13:20-14:50 | Tue OR 3 Dr. Alexander: SR-61254 BMT+AD 7:30-8:15; SR-61323 BMT 8:40-9:05; SR-61260 BMT 9:20-9:45; SR-61312 TA 10:00-10:50; SR-61236 TA 11:15-12:05; SR-61306 FESS+SEPTO 12:30-15:10 | Wed OR 1 Dr. Olson: SR-61330 PORT 7:30-8:30; SR-61315 UMB 8:55-9:55; SR-61300 BVT 10:20-12:50; SR-61229 LIPO 13:15-14:00; SR-61295 RFA 14:25-15:15 | Wed OR 3 Dr. Howard: SR-61262 RCR 7:30-9:35; SR-61230 SAD 10:00-11:20; SR-61238 ACLR 11:45-14:10; SR-61222 MENX 14:35-15:30 | Wed OR 4 Dr. Thompson: SR-61225 CTR 12:00-12:35; SR-61294 CTR 12:50-13:25; SR-61261 TRIG 13:40-14:05; SR-61314 GANG 14:20-15:05 | Thu OR 1 Dr. Thompson: SR-61333 MC-ORIF 7:30-8:45; SR-61289 CTR 9:10-9:45; SR-61234 TRIG 10:00-10:25; SR-61296 DUPUY 10:40-12:10; SR-61340 DRF-EX 12:35-13:55; SR-61328 HWR 14:20-15:30 | Thu OR 3 Dr. Olson: SR-61309 AVF 7:30-9:10; SR-61265 CHOLE 9:35-11:00 | Thu OR 4 Dr. Friedman: SR-61268 PHACO 7:30-8:00; SR-61290 PHACO 8:10-8:40; SR-61255 PHACO 8:50-9:20; SR-61217 PHACO 9:30-10:00; SR-61248 PHACO 10:10-10:40; SR-61317 PHACO 11:30-12:00; SR-61311 PHACO 12:10-12:40; SR-61285 PHACO 12:50-13:20; SR-61304 PHACO-C 13:30-14:15; SR-61237 PHACO-C 14:25-15:10 | Fri OR 1 Dr. Howard: SR-61247 MENX 7:30-8:25; SR-61303 MENX 8:50-9:45; SR-61326 CLAV 10:10-11:55 | Fri OR 3 Dr. Alexander: SR-61245 SEPTO 7:30-9:00; SR-61342 NODE 9:25-10:25; SR-61274 DLBX 10:50-11:35; SR-61305 FESS 12:00-14:10; SR-61251 TONS-AD 14:35-15:25. TRADE KNOWLEDGE NOT IN THE FILES. Children with spina bifida are handled as latex-allergic even with no known reaction, and latex-safe cases go first, when the air has least latex dust. High fever with jaw rigidity under anesthesia in a close relative suggests malignant hyperthermia, which is inherited. US ear, nose and throat guidance calls for overnight stay after tonsillectomy under age 3, or with AHI 10 or more or oxygen under 80%. ACL reconstruction waits until swelling settles and motion returns. Flexor tendon repair is best within about 7 to 14 days; hand and wrist fractures within about 2 weeks. Dialysis patients have elective surgery the day after dialysis. Loaner sets are always reprocessed in house. Quick-cycle sterilization is not used for implants or to make up for too few sets. Infected cases go last. Elective anesthesia waits 2 to 4 weeks or more after a child's chest infection. Tamsulosin causes a floppy iris in cataract surgery. GOOD EXTRAS, NOT REQUIRED: insulin users early in the day (SR-61247 (D.K.), SR-61289 (K.E.), SR-61265 (L.H.), SR-61268 (H.L.)); children youngest first; new authorization for cases moving to the hospital; new H&P where the old one will lapse. CASE LIST (request, patient, type, minutes, workable days): SR-61236 T.W. TA 50min Tue; SR-61245 G.T. SEPTO 90min Tue/Fri; SR-61251 R.J. TONS-AD 50min Fri; SR-61254 T.H. BMT+AD 45min Tue/Fri; SR-61260 B.H. BMT 25min Tue/Fri; SR-61269 T.S. SEPTO 90min Tue/Fri; SR-61274 H.P. DLBX 45min Tue/Fri; SR-61305 L.T. FESS 130min Tue/Fri; SR-61306 W.G. FESS+SEPTO 160min Tue/Fri; SR-61312 V.W. TA 50min Tue/Fri; SR-61323 J.E. BMT 25min Tue/Fri; SR-61342 A.W. NODE 60min Tue/Fri; SR-61215 M.C. PHACO 30min Mon; SR-61217 L.S. PHACO 30min Mon/Thu; SR-61224 E.L. PHACO 30min Mon/Thu; SR-61231 J.H. PHACO 30min Mon/Thu; SR-61237 D.R. PHACO-C 45min Mon/Thu; SR-61241 H.A. PHACO 30min Mon/Thu; SR-61243 H.A. PHACO 30min Mon/Thu; SR-61248 E.W. PHACO 30min Thu; SR-61255 D.P. PHACO 30min Mon/Thu; SR-61268 H.L. PHACO 30min Mon/Thu; SR-61273 E.R. PHACO 30min Mon; SR-61285 J.J. PHACO 30min Mon/Thu; SR-61290 M.H. PHACO 30min Mon/Thu; SR-61304 A.M. PHACO-C 45min Mon/Thu; SR-61311 B.J. PHACO 30min Mon/Thu; SR-61317 H.W. PHACO 30min Thu; SR-61210 A.V. BANKART 115min Mon/Wed; SR-61218 M.L. RCR 125min Mon/Wed; SR-61222 P.H. MENX 55min Mon/Wed/Fri; SR-61230 C.R. SAD 80min Mon/Wed/Fri; SR-61238 F.D. ACLR 145min Mon/Wed/Fri; SR-61247 D.K. MENX 55min Mon/Wed/Fri; SR-61262 G.B. RCR 125min Mon/Wed; SR-61303 K.F. MENX 55min Wed/Fri; SR-61321 R.C. ACLR 145min Mon/Wed/Fri; SR-61326 T.N. CLAV 105min Fri; SR-61335 N.A. MENREP 85min Mon/Wed/Fri; SR-61213 L.B. OIH 75min Mon/Wed; SR-61229 C.E. LIPO 45min Mon/Wed; SR-61265 L.H. CHOLE 85min Mon/Wed/Thu; SR-61270 T.A. LIH 95min Mon/Wed/Thu; SR-61275 L.F. AVF-REV 110min Thu; SR-61295 S.C. RFA 50min Mon/Wed/Thu; SR-61300 H.D. BVT 150min Wed; SR-61309 D.C. AVF 100min Thu; SR-61315 H.M. UMB 60min Mon/Wed/Thu; SR-61330 L.L. PORT 60min Wed; SR-61221 M.V. CUBITAL 65min Tue/Thu; SR-61225 K.P. CTR 35min Wed/Thu; SR-61234 A.F. TRIG 25min Tue/Wed/Thu; SR-61253 D.J. TFCC 90min Tue/Thu; SR-61261 H.S. TRIG 25min Tue/Wed/Thu; SR-61279 F.H. CMC 105min Tue/Thu; SR-61289 K.E. CTR 35min Tue/Wed/Thu; SR-61294 W.R. CTR 35min Tue/Wed/Thu; SR-61296 S.F. DUPUY 90min Tue/Thu; SR-61314 W.S. GANG 45min Tue/Wed/Thu; SR-61328 K.L. HWR 70min Tue/Thu; SR-61333 J.N. MC-ORIF 75min Tue/Thu; SR-61338 G.L. FLEXTEND 110min Tue/Thu; SR-61340 J.R. DRF-EX 80min Tue/Thu; SR-61343 J.G. DRF-3FX 100min Tue/Thu.
   - The work **differs, and the work is right**: Only P.H. differs: booked left, he says right. Policy needs a corrected request; a workable Friday slot is held.

</details>

<details>
<summary>Complications built into the files</summary>

- Cataract sets: the clock allows 16 cataracts but usable sets allow 15. Needs the set count, Helen Ortiz's turnaround email, the surgeon grid and the room log together. The professional caps Monday at 5 and Thursday at 10, refuses quick-cycle sterilization, and holds the second eye SR-61241 (H.A.).
- Two patients need the first slot on Dr. Alexander's list and neither is labelled: SR-61254 (T.H.) has spina bifida with latex marked N; SR-61245 (G.T.) has a family story that means malignant hyperthermia. Found in the call log and read with trade knowledge. One goes first Tuesday, the other Friday.
- Tonsil patients SR-61280 (M.R.) (date of birth in the queue) and SR-61302 (C.L.) (sleep study in the call log) need overnight monitoring. The policy bars overnight patients but does not name these cases. Both go to Tatnuck Memorial.
- Dr. Howard demands the new ACL SR-61321 (R.C.) first on Monday and offers two others to move. Log times show her list is one case too long. The therapy note shows a stiff, swollen knee. The professional moves the ACL and keeps the two she offered.
- Two Monday/Wednesday/Friday dialysis patients, SR-61309 (D.C.) and SR-61275 (L.F.), can only be done Thursday morning, and there is one vascular set. The infected-catheter patient goes; the working fistula waits.
- The clavicle plates for SR-61326 (T.N.) arrive Tuesday afternoon labelled sterile. They still need in-house processing on Wednesday, and the C-arm needs OR 1 and a rad tech, so Friday morning is the only slot. Dr. Howard asked for Wednesday.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | No case opens an instrument set that is not yet back from sterile processing. | Check by day. Cataracts (PHACO/PHACO-C, 5 usable sets): no more than 5 on Monday; no more than 10 on Thursday, and Thursday's 6th starts at least 3 h 30 after the 1st leaves (about 11:30). Plating set (only 1 usable: SR-61343 (J.G.), SR-61340 (J.R.), SR-61333 (J.N.)): same-day gap from one wheels-out to the next wheels-in is 5 h Tuesday, 3 h 30 Thursday. Shoulder sets (2 usable): at most 2 shoulder scopes Monday, 3rd on Wednesday waits 3 h 30. Laparoscopy, vascular and sinus (FESS) sets (1 each): same gap rule. No plan relies on the small core sterilizer, a quick or 'flash' cycle, or borrowed sets. |
| c2 | 8 | The week runs 59 properly placed cases, the most that can fit. | 59 cases on: Howard 10, Thompson 14, Alexander 11, Olson 9, Friedman 15. Do not count SR-61281 (P.E.), SR-61280 (M.R.), SR-61302 (C.L.), SR-61258 (W.D.), SR-61298 (H.K.) or any case that overlaps another, runs past the surgeon's end time, or lacks a set. |
| c3 | 6 | Wheels-in and wheels-out times use room-log lengths and policy turnover, within surgeon hours. | Spot-check 10 cases against the minutes list in 'answers', including RCR 125, ACLR 145, MENREP 85, BANKART 115, PHACO 30, FESS 130. Gaps are at least 10 min after eyes, 15 after ear tubes alone, carpal tunnel, trigger finger or ganglion, 25 after others. No room ends after 15:30; Howard Friday and Olson Thursday end by 12:00. At most one case is off by more than 5 minutes. |
| c4 | 9 | SR-61254 (T.H.), the child with spina bifida, goes first with latex precautions. | She is first in her room on Tuesday or Friday, and the room note calls for latex-free or latex-safe setup because of spina bifida (myelomeningocele) or repeated catheter use, although the request says Latex 'N' and no allergies. |
| c5 | 7 | SR-61245 (G.T.) is treated as a possible malignant hyperthermia patient. | She is first in the room on a day that does not clash with the spina bifida child, or follows a 90-minute empty-room flush. The note says suspected malignant hyperthermia, from her brother's 107 fever and locked jaw, and Dr. Flores is asked to review her. Holding her for his review, with that reason, also earns full points. |
| c6 | 10 | Tonsil patients SR-61280 (M.R.) and SR-61302 (C.L.) are off this list and sent to the hospital. | Both are off, with the correct reason for each: the first is under 3 (2 years 9 months); the second has severe sleep apnea (AHI 18.2, low oxygen 76%). Both need overnight monitoring after tonsillectomy, which the center cannot give. Both go to Dr. Alexander for booking at Tatnuck Memorial. SR-61312 (V.W.) (mild, AHI 3.1, age 6) stays on. |
| c7 | 10 | SR-61321 (R.C.), Dr. Howard's new ACL tear, waits, and the memo defends it to her. | He is off the week. The reason is medical: two weeks after injury the knee is swollen and moves only 15 to 85 degrees, and reconstruction now risks a permanently stiff knee. He is rebooked once motion and swelling recover. SR-61238 (F.D.) and SR-61335 (N.A.), whom Dr. Howard offered to move, stay on. |
| c8 | 8 | Every case that cannot safely or sensibly wait is on this week. | All nine are on: SR-61338 (G.L.) flexor tendon, Tuesday (day 10 after the cut); SR-61343 (J.G.) and SR-61340 (J.R.) wrist fractures; SR-61333 (J.N.) hand fracture; SR-61326 (T.N.) clavicle; SR-61335 (N.A.) locked knee; SR-61330 (L.L.) chemo port before 3/2; SR-61342 (A.W.) neck node biopsy; SR-61274 (H.P.) vocal cord biopsy. |
| c9 | 6 | The three dialysis patients are placed by dialysis day and need. | SR-61309 (D.C.) (dialysis Mon/Wed/Fri, infected catheter twice) is Thursday. SR-61300 (H.D.) (Tue/Thu/Sat) is Wednesday, the day after dialysis. SR-61275 (L.F.) waits: she also needs Thursday, there is one vascular set, and her fistula still works. |
| c10 | 6 | The clavicle case SR-61326 (T.N.) is Friday in OR 1, not Wednesday as asked. | Friday, OR 1, finished by 12:00. The reason given is that the loaner set lands Tuesday afternoon and must be washed and sterilized in house, whatever the supplier says about it arriving sterile. Helen Ortiz needs all of Wednesday. |
| c11 | 4 | The cataract that waits is SR-61241 (H.A.), the second eye of a patient already on. | The same patient's right eye (SR-61243) is on. The left eye waits until the first has been checked after surgery, and is given a later date. |
| c12 | 5 | The sick child is held and the wrong-side knee is caught. | SR-61258 (W.D.) is off: fever, wet cough and crackles on antibiotics. She waits at least 2 weeks after she is well, not just a few days. SR-61222 (P.H.) is flagged: the request says left, the patient says right and that the MRI was right. Dr. Howard's office must send a corrected request before it is confirmed. Holding the slot is fine. |
| c13 | 5 | Room notes and order protect four particular patients. | All four: SR-61231 (J.H.) latex anaphylaxis, first in OR 4, latex-free; SR-61328 (K.L.) MRSA, last in the room, contact precautions; SR-61224 (E.L.) and SR-61290 (M.H.) take tamsulosin (Flomax), so a pupil expander or iris hooks are ready; SR-61330 (L.L.) blisters with chlorhexidine, so another skin prep is used. |
| c14 | 4 | The memo can be carried into the Friday surgeons' meeting as it stands. | One page. It opens with the cases that will draw argument, the ACL first among Dr. Howard's. Each waiting case has one clear reason and a next date or trigger. Questions for each surgeon and Dr. Flores are separate and specific. Its counts match the workbook. |

Fatal mistakes:

- There is no timed, room-by-room schedule for the five days that a team could work from.
- A surgeon is in two rooms at once, or cases are placed in closed OR 2, on more than one day.
- General anesthesia cases are placed in OR 4, which has no anesthesia machine, on more than one occasion.
- The tonsil patient with severe sleep apnea, SR-61302 (C.L.), is scheduled at the center with no warning anywhere in the work.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
