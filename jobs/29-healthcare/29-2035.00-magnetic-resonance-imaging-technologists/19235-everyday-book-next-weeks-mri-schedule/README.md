# Book next week's MRI schedule

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Magnetic Resonance Imaging Technologists](../README.md) › everyday assignment for O\*NET task 19235

> **O\*NET task:** Schedule appointments for research subjects or clinical patients.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Fit a queue of clinic patients and research subjects around existing bookings on two MRI scanners for one week, and prepare the patient call list. |
|:---|:---|
| Employer (invented) | Galloway Neurology & Spine Clinic, Springfield, MO |
| To hand over | Excel workbook with schedule, call list and not-booked list |
| Time a person needs from scratch | **6 hours** (three estimates: 5, 6, 6) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Brenda Bryant <bbryant@gallowayneurospine.com>  
> **To:** Tariq Ortega <tortega@gallowayneurospine.com>  
> **Cc:** Gloria Dunn <gdunn@gallowayneurospine.com>  
> **Date:** Wednesday, June 17, 2026, 9:20 AM  
> **Subject:** MRI schedule for the week of June 22
>
> Tariq,
>
> Please book next week on both magnets, June 22 to 26. The order queue and Rosa's research visits both need to go in around the patients who are already in the book. Those patients have been called, so leave them where they are. There is room for everyone who can be scanned next week.
>
> Send me one Excel workbook with three tabs:
>
> 1. **Schedule.** The full week, old and new together, in the same columns as the book export. Drop the canceled ones. Include the add-on holds and Rosa's phantoms. Sort it by day, magnet and time so we can print it for the desk.
> 2. **Call list.** For Gloria, one line for each clinic patient you added, in date and time order: MRN, initials, day, arrival time, scan time, magnet, exam, and what to tell that patient about getting ready and what to bring. She reads it over the phone, so put it in plain words. Leave off the research subjects. Rosa calls those herself.
> 3. **Not booked.** Anyone in the queue or on Rosa's tracker who isn't going in next week, why, and what has to happen or the earliest date we can book them.
>
> Gloria starts calling first thing tomorrow and we are closed Friday, so I need it by the end of today.
>
> Attached:
>
> - MRI_book_2026-06-22_to_06-26.xlsx
> - MRI_orders_to_schedule_2026-06-17.xlsx
> - Research_MRI_visit_tracker.xlsx
> - MRI_implant_clearance_log.xlsx
> - Imaging_coverage_week_of_2026-06-22.pdf
> - MRI_scheduling_guide.docx
>
> Thanks,  
> Brenda
>
> Brenda Bryant  
> Imaging Manager  
> Galloway Neurology & Spine Clinic, Springfield, MO

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Imaging\_coverage\_week\_of\_2026-06-22.pdf](inputs/Imaging_coverage_week_of_2026-06-22.pdf) · PDF, 34 KB
- [MRI\_book\_2026-06-22\_to\_06-26.xlsx](inputs/MRI_book_2026-06-22_to_06-26.xlsx) · Excel workbook, 12 KB
- [MRI\_implant\_clearance\_log.xlsx](inputs/MRI_implant_clearance_log.xlsx) · Excel workbook, 7 KB
- [MRI\_orders\_to\_schedule\_2026-06-17.xlsx](inputs/MRI_orders_to_schedule_2026-06-17.xlsx) · Excel workbook, 12 KB
- [MRI\_scheduling\_guide.docx](inputs/MRI_scheduling_guide.docx) · Word document, 39 KB
- [Research\_MRI\_visit\_tracker.xlsx](inputs/Research_MRI_visit_tracker.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MRI\_schedule\_2026-06-22\_to\_06-26.xlsx](output/MRI_schedule_2026-06-22_to_06-26.xlsx) · Excel workbook, 26 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Brenda,
>
> The workbook is done: `output/MRI_schedule_2026-06-22_to_06-26.xlsx`, with the Schedule, Call list and Not booked tabs.
>
> I added 35 clinic patients, six research visits, two BRIO-2 phantoms and a daily add-on hold on MR1. Nobody already in the book moved, and the two canceled lines are off. I checked the finished schedule against the guide, the coverage sheet, the implant log and Rosa's windows, and found no conflicts.
>
> **Needs action this week**
> - **W.L. (331442), Brain + MRA head, TIA:** I did not book him. He has a 2021 cardiac stent that isn't on the implant log. He needs to be scanned by Fri 6/26 to have results for his 6/30 visit. Can B. Matthews review it by Thursday 6/25? Friday 1:00 to 1:45 p.m. on MR1 is open now, but I have not held it.
> - **Monday calls:** Monday has 15 of the new patients, so Gloria has to reach them all tomorrow. All four urgents are on Monday and at the top of her list. P.J. (333102, foot drop) has no slack, because Monday is his last day within the 3 business days.
> - **B. Matthews:** Please confirm her for three new device patients:
>   - A.F., Tue 8:00
>   - J.O., Tue 10:00
>   - H.N., Thu 10:00, right after the pacemaker patient already booked at 9:00
> - **J.V. (328837):** Gloria needs a Spanish interpreter for the call itself. Ours is only listed for Wednesday the 24th.
>
> **Not booked**
> - **Queue (6):**
>   - W.L.: see above.
>   - V.S.: ICD clearance is pending.
>   - O.L. and Y.M.: auths are pending. There is still room next week if they come through.
>   - Q.B.: auth starts 7/01.
>   - S.O.: out of state until 7/06.
> - **Research (3):** 0211-01, 0211-08 and 417-008 wait for Rosa's return on 7/06. Rosa should book 0211-01 first, because that window is only 7/06 to 7/08.
>
> **Please check the call wording**
> - The guide has no patient prep script. The lines on clothing, jewelry, ID, dye reactions, pregnancy and "if it gets worse" are standard MRI wording I added.
> - The guide says nothing about eating or taking medicines beforehand, so the list doesn't either. Please get an answer for S.Y., who is having oral sedation Thursday, before Gloria calls her.
>
> I added a "For Gloria" column to the call list with notes she should not read out, such as who to ask for and which times can't move.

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

- **Nothing**. Existing appointments are untouched, every order is either booked or explained, and the new bookings I checked fit the clinic's safety, staffing and deadline rules. The phone instructions are plain enough for Gloria to start calling tomorrow.
- **Nothing** (counts). Everyone who can be scanned is booked on a suitable machine and time, existing patients were not moved, and no bookings overlap. The phone script is plain, and the unbooked list gives correct reasons and dates.
- **Nothing**. Every order and research visit is either booked or explained. Existing patients stay put, nothing overlaps, and the safety, timing and insurance rules are met. The call list matches the schedule and can be read aloud as written.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The schedule is ready to use: every new booking fits the magnet, staffing, contrast and deadline rules, and no existing patient was moved. It rightly holds back one patient whose heart stent has not been cleared, and the phone instructions are plain and specific.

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
| What it does best | Every bookable patient is placed within all the magnet, nurse, contrast, insurance and deadline rules, without moving anyone already called. | Fits every bookable patient around fixed appointments while meeting the magnet, nurse, contrast, shunt, dialysis, deadline and research-window rules, with no overlaps. | Every bookable patient and research subject fits around the existing book while meeting magnet, nurse, contrast, deadline and authorization rules. |
| What holds it back | Call scripts are long and repeat the same clothing and jewelry wording on every line, which makes them slower to read aloud. | Call scripts are dense and repetitive blocks of text, so Gloria must hunt for each patient's special instructions while on the phone. | Call list entries are dense paragraphs with repeated wording, which makes them slower to read aloud and leaves print pages crowded. |
| Why this grade | The bookings I checked follow the clinic's rules, including traps such as a heart stent missing from the clearance log. The phone scripts are tailored and plain. Most experienced schedulers would slip somewhere on a puzzle this tight. | This puzzle has dozens of interlocking safety and timing rules, and most people would slip on one or two. This schedule breaks none I could find, and the call list and not-booked reasons are ready to use. | My check found no booking conflicts across dozens of interlocking rules, where most people would slip once or twice. The phone instructions fit each patient, and the unbooked list gives reasons, next steps and correct dates. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every patient who can be scanned is booked within the clinic's safety, staffing and timing rules. Existing appointments are untouched, the call list is ready to read aloud, and those left out have sound reasons and next steps.
- **Nothing** (counts). Every new booking fits the clinic's safety, staffing, insurance and timing rules. No existing patient moved, and everyone left out has a sound reason and date. The call list is clear enough to read over the phone.
- **Nothing**. Everyone who can be scanned is booked within the clinic's rules. Existing patients were not moved, and all times agree between the tabs. The call scripts are plain and usable, and each unbooked person has a correct reason and date.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The week is fully booked with no clashes, nobody already scheduled was moved, and device, contrast, deadline and research rules are all met. It rightly holds back one patient whose heart stent has not been cleared. No mistakes were found.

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
| What it does best | Every new patient and research visit fits the magnet, nurse, contrast, authorization and deadline rules, without moving anyone already booked. | It fits every bookable patient around fixed appointments without breaking the magnet, nurse, contrast, shunt, dialysis or research-window rules. | Every bookable patient fits into a full week without breaking any magnet, nurse, contrast, authorization or research-window rule, and the unlogged stent is caught. |
| What holds it back | The sedation patient's eating, drinking and medicine instructions are left open, and the repeated clothing wording makes the call scripts long. | The call scripts are long and repeat the same clothing and ID lines, and fifteen new patients land on Monday. | Call scripts are dense repeated paragraphs, and fifteen new patients are loaded onto Monday, which makes Gloria's one calling day tight. |
| Why this grade | The schedule has no conflicts, catches the unlogged heart stent and tight research windows, and gives the caller plain, patient-specific scripts. Most experienced technologists would miss at least one of these rules in an afternoon. | No booking errors were found in a puzzle where most schedulers would slip at least once. It catches the unlogged heart stent, gives each patient tailored plain-word instructions, and flags what the manager must settle before calls start. | The schedule follows all the clinic's overlapping rules, where most people would slip at least once. The call wording is plain and specific to each patient, and the unbooked list gives reasons, dates and next steps. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared every booked line in the book export with the Schedule tab: all non-canceled lines are unchanged, and only the two CANC lines were dropped.
- Checked the Schedule by code: sorted by day, magnet and time. No overlaps, none across lunch, and all minutes match start and end times.
- Reconciled the queue: 45 orders make 41 patients, 35 booked and 6 not booked. MRN, initials, exam and contrast match the orders, and scan dates fall inside the auth dates.
- Checked slot lengths for the new patients, including two-exam visits and the device, sedation, lift and interpreter extras: all correct.
- Checked magnet rules (392 lb, claustrophobia, seizure protocol, pacemakers, spine hardware, pregnancy, MS/ARIA/glioma same magnet): all met.
- Checked that contrast slots fall inside the covering physician's hours and that the dialysis patient ends well before chair time: all met.
- Checked device nurse hours with no double booking, the shunt clinic margin, the interpreter window, X-ray room hours and the nursing home van: all met.
- Checked the 3-business-day urgent limit with the June 19 closure, and the 2-business-day read times before visits and infusions: all met.
- Recomputed the research windows: six visits due next week are booked within Rosa's hours, with a phantom before the first BRIO-2 subject on both days. The three deferred subjects are right.
- Checked the daily MR1 add-on holds: 45 minutes each, starting between 11:00 and 3:00 on all five days.
- Matched the Call list to the Schedule for all 35 patients: MRN, day, arrival, scan time, magnet and exam all agree. Arrival lead times follow the guide.
- Checked Not booked reasons, earliest dates and scan-by dates against the orders, implant log and tracker: correct. Holding W.L. for an unlogged stent follows the guide.
- Checked the counts and claims in the message (35 patients, 15 on Monday, Friday 1:00 to 1:45 open on MR1): true.
- Looked at all 11 printed pages: readable, headers repeat, no text cut off.

Inspector 2:

- Existing book: all 85 non-canceled lines appear unchanged in the Schedule; the two CANC lines (M.S., J.N.) are gone.
- Schedule mechanics: no overlaps, minutes equal end minus start, sorted by day/magnet/time, nothing runs across lunch, past 5:30 or into the MR2 PM block.
- Queue: every order is accounted for, 35 patients booked and 6 not booked; order number, MRN, initials, exam and contrast all match the queue.
- Slot lengths (two-exam rule, pacemaker, stimulator, sedation, lift, interpreter) and arrival lead times recomputed for all new patients: all correct.
- Magnet rules checked (seizure, over 350 lb, claustrophobic, pacemakers, spinal cord stimulator, hardware spine, pregnancy, MS/ARIA/tumor same magnet): all correct.
- Every W/WO slot, including research, falls inside the covering physician's hours.
- Device nurse: A.F. Tue 8:00-9:15, J.O. Tue 10:00-11:00 and H.N. Thu 10:00-11:15 are within her hours with no double booking.
- Shunt (L.P. ends 11:15 Mon), dialysis (T.R. ends 8:45, chair 12:30), orbit films (N.D.), interpreter (J.V.) and nursing home van (E.H.) constraints: all met.
- Urgent 3-business-day limits, results-needed deadlines and auth dates, counting 6/19 as a holiday: all met, and P.J.'s last day is 6/22 as stated.
- Research windows and the 28-day steroid rule recomputed: the right six subjects are booked and the right three deferred; Rosa's hours and the BRIO-2 start times are met, with a phantom before the first BRIO-2 subject each day.
- One 45-minute MR1 HOLD each day, starting between 11:00 and 3:00.
- Call list: 35 lines in date and time order, matching the Schedule on day, arrival, scan time, magnet and exam; patient-specific prep agrees with the queue and implant log.
- Not booked tab: reasons, earliest dates, scan-by dates and weekdays recomputed and correct; Fri 6/26 1:00-1:45 on MR1 is open as stated.
- Message claims (35 patients, 6 research visits, 2 phantoms, 15 new on Monday, 2 canceled) match the workbook.
- All 11 printed pages viewed: readable, header rows repeat, no text cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 36 of 41 clinic patients (40 of 45 order lines) can be booked June 22 to 26. D.H., M.E., W.L. and H.C. each have two orders that become one visit (75, 45, 45 and 75 min). A full schedule with no moved patients exists; about 2,220 minutes of new work and holds goes into 2,895 open minutes, counting the two canceled slots as open.
   - The work **differs, and the work is right**: Books 35: W.L.'s stent isn't on the implant log, and the guide bars booking uncleared implants. Other combined visits match.
2. Not booked, clinic: V.S. (ICD make, model and leads still pending), O.L. and Y.M. (auth pending), Q.B. (auth starts July 1, so July 1 to July 10 to have reads for the 7/14 visit), S.O. (out of state, so July 6 to July 14 for the 7/16 visit).
   - The work **agrees**
3. Device patients are nearly fixed by nurse hours and openings. H.N. pacemaker brain w/wo is 75 min and fits only MR1 Thu 6/25, start 10:00 to 10:45. J.O. pacemaker L-spine is 60 min and so must be MR1 Tue 6/23 10:00 to 11:00. A.F. vagus nerve stimulator seizure protocol is 75 min on MR2 Tue, start 8:00 to 8:45, so as not to overlap J.O.
   - The work **agrees**
4. Urgent deadlines, with June 19 not a business day: P.J. (ordered 6/16) by Mon 6/22. M.E., I.C. and F.A. (ordered 6/17) by Mon or Tue 6/23. M.E. is pregnant, so MR1 without contrast.
   - The work **agrees**
5. Results deadlines at 2 business days ahead: R.M. by Tue 6/23 on MR2, E.T. by Wed 6/24 on MR1 after 10:00, N.S. by Wed 6/24 on MR2, W.B. by Fri 6/26 on MR2, D.H. by Thu 6/25 on MR2, H.N. by Thu 6/25, H.C. and W.L. by Fri 6/26. R.D. must also be in by Wed 6/24 because the auth ends that day.
   - The work **agrees**
6. Other fixed placements: B.K. (392 lb), S.Y. (claustrophobic, 60 min, Thu or Fri in contrast hours) and C.G. (60 min, Fri) on MR2. G.W., B.T. and C.N. (45 min, after 12:30) on MR1. T.R. Mon, Wed or Fri ending by 11:00. J.V. 45 min Wed 9:00 to 1:00. E.H. 45 min Tue to Thu between 10:15 and 2:00. L.P. ends Mon or Thu by 11:30, or Wed 1:00 to 4:00. N.D. starts 8:45 or later for orbit films. No contrast slot Fri after 12:00.
   - The work **agrees**
7. Research to book, all on MR2 and Mon to Thu 8:00 to 3:00: BRIO-2 417-005 Tue 6/23 (window 6/9 to 6/23), 417-006 Wed 6/24 (6/18 to 7/2, no Thu morning opening), 417-003 (6/17 to 7/1), TERN 0211-02 (6/12 to 6/26), 0211-04 Mon or Wed (6/21 to 6/27), 0211-07 Tue or later (6/23 to 6/29). A 15 min phantom goes before the first BRIO-2 subject on each BRIO-2 day.
   - The work **agrees**
8. Research not booked: 0211-01 (window 6/24 to 7/8, steroid rule clears 7/1, coordinator back 7/6, so July 6 to 8), 417-008 (6/30 to 7/14, so from July 6), 0211-08 (7/12 to 7/18, so July 13 to 16). MR1 also carries five 45 min add-on holds, one a day, starting 11:00 to 3:00.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
