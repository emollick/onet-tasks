# Write malfunction notices for the maintenance engineer

[All jobs](../../../README.md) › [Production](../../README.md) › [Chemical Equipment Operators and Tenders](../README.md) › everyday assignment for O\*NET task 12343

> **O\*NET task:** Notify maintenance engineers of equipment malfunctions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a week of kettle-room logs, rounds and trend data into a set of equipment malfunction notices for the visiting maintenance engineer. |
|:---|:---|
| Employer (invented) | Shingle Creek Paste & Adhesive Co., Minneapolis, MN |
| To hand over | Word file with a one-page visit list and six malfunction notices |
| Time a person needs from scratch | **5 hours** (three estimates: 5, 5, 5.5) |
| Left for a person after the AI | **6 minutes**, so 98% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 5 minutes, 6 minutes, 6 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Carol Stewart, Plant Manager  
> **To:** Wei Hicks  
> **Date:** Monday, November 16, 2026, 6:52 AM  
> **Subject:** FW: Wednesday visit, send me your notices  
> **Attachments:** shift log, operator rounds, kettle trend, equipment list, notice register, this week's schedule, Form M-3
>
> Wei,
>
> See Priya's note below. Write up last week's faults for her from the log, the rounds and the trend file, not from memory. I want one Word file by 1:00 today. I will send it on to her myself.
>
> - Page 1: one page listing the faults in the order she should take them Wednesday, each with its priority and when we can hand the equipment over, going by this week's schedule.
> - After that, one Form M-3 per fault. Two faults on one kettle is two notices. Number on from the register.
> - Every box above the heavy line filled in. Below the line is hers.
> - Readings with dates and times, and the normal next to them. "Runs slow" is not a reading. Pull the heat-up times from the trend file.
> - What was seen goes in one box, what you think is wrong goes in another.
> - Only equipment Priya services, and only what is still wrong. She already has the EF-1 belt.
>
> Carol
>
> ---
>
> **From:** Priya Simmons, Camden Process Maintenance  
> **To:** Carol Stewart <cstewart@shinglecreekpaste.com>  
> **Date:** Friday, November 13, 2026, 4:48 PM  
> **Subject:** Wednesday visit
>
> Carol,
>
> I'm with you Wednesday the 18th, 8:00 to 3:30. Please get me your malfunction notices by end of day Monday so I can load the truck. Make, model and size on each one, please, and what your people have already tried, so I don't repeat it.
>
> If anything won't last until Wednesday, put it at the top of the first page and say why. I can give you two hours Tuesday after 11:00 if it's needed.
>
> I'll have the EF-1 belt with me.
>
> Priya

Files that came with it ([all of them as text](inputs-as-text.md)):

- [equipment\_list\_rev11.xlsx](inputs/equipment_list_rev11.xlsx) · Excel workbook, 9 KB
- [form\_M-3\_malfunction\_notice.docx](inputs/form_M-3_malfunction_notice.docx) · Word document, 37 KB
- [kettle\_trend\_2026-11-09\_to\_11-13.csv](inputs/kettle_trend_2026-11-09_to_11-13.csv) · CSV table, 154 KB
- [malfunction\_notice\_register\_2026.xlsx](inputs/malfunction_notice_register_2026.xlsx) · Excel workbook, 8 KB
- [operator\_rounds\_wk\_2026-11-09.xlsx](inputs/operator_rounds_wk_2026-11-09.xlsx) · Excel workbook, 6 KB
- [production\_schedule\_wk\_2026-11-16.xlsx](inputs/production_schedule_wk_2026-11-16.xlsx) · Excel workbook, 6 KB
- [shift\_log\_wk\_2026-11-09.pdf](inputs/shift_log_wk_2026-11-09.pdf) · PDF, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Malfunction\_Notices\_MN-26-031\_to\_036.docx](output/Malfunction_Notices_MN-26-031_to_036.docx) · Word document, 46 KB

Malfunction\_Notices\_MN-26-031\_to\_036.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Malfunction_Notices_MN-26-031_to_036.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Malfunction_Notices_MN-26-031_to_036.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Carol,
>
> The notices for Priya are in one Word file: page 1 is the fault list, then six Form M-3s, MN-26-031 to 036. Below the heavy line is blank for her.
>
> **DC-1 needs the Tuesday slot. Please confirm 11:00 to 13:00 with her when you send this.**
> - Pulse valve 3 is not firing. The bag differential was 5.4 Friday afternoon (normal 2.0 to 4.0), rising 0.3 a reading.
> - At that rate it reaches the 6.0 stop limit this afternoon. Nothing can be charged after that.
> - I don't have today's reading. Someone should check the gauge before every dump.
>
> | Order | Fault | Priority | Hand-over |
> |---|---|---|---|
> | 1 | DC-1 dust collector, valve 3 not firing | 2 | Tue 11:00 to 13:00 |
> | 2 | ZS-3 lid switch, K-3 locked out | 1 | Wed 08:00 to 15:30 |
> | 3 | ST-2 trap, K-2 heat-up 97 min (normal 50 to 60) | 2 | Wed 08:00 to 14:30 |
> | 4 | TCV-1 steam valve, K-1 overheats on the hold | 2 | Wed 10:30 to 15:30 |
> | 5 | P-2 seal, 52 drips/min (normal 10 or less) | 2 | Wed 08:00 to 15:30 |
> | 6 | AG-1 gearbox, noisy, 158°F and climbing | 3 | Wed 10:30 to 15:30 |
>
> AG-1 is still inside normal, but at 5°F a day it passes its 180°F stop limit Friday. I asked her not to leave without looking at it.
>
> **Your decisions**
> 1. If DC-1 reaches 6.0 before Priya comes, do Tuesday's two dumps (06:00 and 10:15) move to after 13:00? By the schedule's batch times, both kettles would still be washed before the boiler goes down at 22:00.
> 2. Does your OK to run K-2 on the trap bypass cover today and Tuesday? The log only shows it for Friday. Without it, expect a heat-up of 97 minutes or longer.
>
> **Check before you send**
> - "Written" says "Mon 11/16/2026, by 13:00" on every notice. Put in the actual time if you want it exact.
> - I left out B-1 (Lake Street closed it), FS-1 (Gopher State has it), the S-2 gasket (fixed) and the EF-1 belt.
> - I did not touch your register. It needs these six numbers added.
>
> The file is output/Malfunction_Notices_MN-26-031_to_036.docx.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 6 minutes | 1 | 2 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The right six faults, readings, priorities and hand-over times match the plant's records. The loose leak-growth wording sits beside the correct readings, and the vague writing time changes nothing the engineer will do.
- **Nothing** (counts). The faults, readings, priorities and hand-over times match the plant's records, and the urgent job is flagged first. The loose leak-rate phrase sits under the correct readings, and the vague writing time changes nothing the engineer does.
- **Nothing**. All six faults, readings, hand-over times and the urgent Tuesday job match the plant's records. The loose wording on the pump leak sits beside the correct figures, and the vague writing time changes nothing the engineer will do.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The pump P-2 notice says the seal leak is "up by about half each day". Its own readings (6, 11, 20, 34, 52 drips a minute) show it nearly doubling on the first two days and averaging about 70% a day. *(fact or figure)*
2. On all six forms the "Written (date, time)" box says "by 13:00", which is the manager's deadline. It should give the actual time each notice was written. *(fact or figure)*

The verdict: The notices cover the right six faults, with accurate readings, sound priorities and workable hand-over times, and rightly put the failing dust collector first for Tuesday. Only two small slips: one understated leak trend and a deadline entered as the time written.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It spots that the dust collector will hit its stop limit before Wednesday and puts it first, with the figures and a workable Tuesday slot. | It spots that the dust collector will not last until Wednesday, books the Tuesday slot for it, and backs every fault with dated readings beside normals. | It spots that the dust collector will not last until Wednesday, proves it with the readings, and books the engineer's Tuesday slot for it. |
| What holds it back | The "Written" box on every form gives the manager's deadline instead of a real time, and the pump leak's growth rate is understated. | The "Written" box on every form gives the 13:00 deadline, not a real time, and the pump leak's daily growth is understated. | The "Written" box repeats the manager's 13:00 deadline instead of an actual time, and the pump leak's growth rate is understated. |
| Why this grade | All six open faults are found, correctly numbered and ranked, with dated readings beside normals and repair windows that fit the schedule. The mechanic could load her truck from it. Only two harmless slips were found. | All six real faults are there, correctly numbered, ordered and timed to the schedule, with heat-up times that match the trend file. The two slips change nothing the maintenance engineer would do. Most operators would miss something here. | All six right faults are reported, with dated readings beside normal ones, correct hand-over times and a sensible repair order. The manager could forward it as it stands; the two slips change nothing the engineer would do. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The right six faults are listed, with correct readings, hand-over times and urgent Tuesday request. The loose wording on page 1 and the pump, and the approximate writing time, would not change what the contractor brings or does.
- **Nothing** (the middle answer). The readings, priorities and hand-over times I checked match the plant's records, and the urgent fault is at the top. The loose wording on page 1 is clarified by the detailed forms and changes nothing the contractor does.
- **Nothing**. The faults, readings, equipment details and hand-over times match the plant's records, and the urgent job is at the top. The few loose phrases sit beside correct figures and wouldn't change what the contractor brings or does.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **5 minutes**. On page 1, reword the K-2 and K-1 entries to say each workaround was used once, on Friday 11/13, and check the detailed notices say the same.
- **6 minutes** (counts). Reword both page 1 entries to say each workaround was used on Friday 11/13's batch only, then match K-1's notice and check page 1 still fits one page.
- **6 minutes**. Reword both page 1 entries to say each workaround was used on Friday 11/13's batch only, with K-2 otherwise slow on its trap, and match the K-1 notice's wording.

### Confirmed mistakes

Mistakes that matter:

1. Page 1 tells the contractor that kettle K-2 "runs only on the bypass" and that K-1's steam is "shut by hand every batch". The log shows each workaround was used on one batch only, Friday 11/13. K-2 otherwise ran on its trap, slowly. *(fact or figure)*

Slips that would do no harm:

1. The pump P-2 notice says the seal leak is "up by about half each day". Its own readings (6, 11, 20, 34, 52 drips a minute) show rises of about 80%, 80%, 70% and 50%, so the leak is growing faster than stated. *(fact or figure)*
2. The "Written (date, time)" box on all six forms says "by 13:00", which is the manager's deadline and not the time the notice was written. The actual time still has to be put in on each form. *(missing)*

The verdict: A thorough, usable set of notices: the right six faults, accurate readings, sound priorities and hand-over times, and the urgent dust collector flagged for Tuesday. Its main fault is that page 1 describes two one-day workarounds as if they were used all the time.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It spots that the dust collector will not last until Wednesday, books it for Tuesday, and backs all six faults with dated readings beside the normal. | It spots that the dust collector will not last until Wednesday, puts it first with reasons, and backs every fault with dated readings beside normals. | It spots that the dust collector will hit its stop limit before Wednesday and puts it first, in the contractor's Tuesday slot, with reasons. |
| What holds it back | Page 1 says the kettle workarounds are used all the time, when the log shows each was used for one batch on Friday. | Page 1 says kettle workarounds are used every batch or always, when the log shows each was used only once, on Friday. | Page 1 says two kettles run only on workarounds every batch, when the log shows each workaround was used once, on Friday. |
| Why this grade | The right six faults are listed, correctly numbered, prioritised and fitted to the schedule, with seen facts kept apart from opinion. The overstated workarounds on page 1 are put right in the forms and would not mislead the repair. | All six right faults are there, correctly numbered, prioritised and fitted to the schedule, with nothing extra. The overstated workarounds on page 1 are corrected by the forms behind it and would not mislead the repair. | All six faults are found, ordered sensibly and fully written up with dated readings, normals and correct hand-over times. The overstated workarounds on page 1 are corrected by the notices' own tables and would not change the repairs. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- K-2 heat-up, 70 to 185°F, recalculated from the trend file: 57, 66, 80, 97 and 56 min. Times and jacket pressures match MN-26-033.
- K-1 heat-up, 70 to 180°F: 44, 46, 45, 46 and 44 min. Hold times, end-of-hold temperatures and late-hold PI-1 readings all match MN-26-034.
- DC-1, P-2 and AG-1 readings checked against the rounds and shift log: all match. The projections to 6.0 in. w.c. Monday 2nd shift and over 180°F Friday hold at the stated rates.
- ZS-3 lid-lift count: 4 failures in 6 lifts, confirmed from the log.
- Make, model, serial, size, location, normal readings, stop limits and isolation points for all six tags match equipment list rev. 11.
- Notice numbers run on correctly from MN-26-030. Earlier notices quoted match the register.
- Hand-over windows checked against this week's schedule: all correct, including the Tuesday DC-1 slot and the Wednesday fallback.
- Scope: the six faults are the right ones. B-1, FS-1, the S-2 gasket and the EF-1 belt are correctly left out. K-3 heat-up is 29 min, which is normal.
- Priorities checked against the Form M-3 definitions: all supportable.
- All seven page images viewed: one page per notice, nothing cut off or overlapping, and the area below the heavy line is blank.
- AG-1 amps at 45 Hz from the trend file: average 3.0 and flat all week. The 2.7 A low is one minute on Monday and one on Tuesday only.

Inspector 2:

- Recalculated all five K-2 heat-ups (70 to 185°F) from the trend file: 57, 66, 80, 97 and 56 min, with matching clock times. All agree with the notice.
- Recalculated K-1 heat-ups (44 to 46 min), end-of-hold temperatures (187.1, 190.5, 193.9, 182.4), PI-1 late in hold, and AG-1 amps (2.7 to 3.2, average 3.0). All agree.
- Checked every DC-1, P-2 and AG-1 reading, with its date and time, against the rounds and the shift log. All agree.
- Projected DC-1 at +0.3 a reading: 6.0 on Monday's 2nd shift. Projected AG-1 at +5°F a day: 173 Wed, 178 Thu, 183 Fri. Both are right.
- Counted the ZS-3 lid lifts in the log: 4 failures in 6. Right.
- Compared make, model, serial, size, location, normals, stop limits and isolation points with equipment list rev 11. All match.
- Checked notice numbers and earlier notices against the register: 030 is the last used, so 031 to 036 is right, and the histories are quoted correctly.
- Checked hand-over windows against the week's schedule (K-1 10:30, K-2 until 14:30, DC-1 Tue 10:50 to Wed 06:00, K-3 until Thu 15:00). All right.
- Checked scope: B-1, FS-1, the S-2 gasket and the EF-1 belt are correctly left out, and all six open Camden faults are included.
- Checked the priorities against the Form M-3 key. Supported.
- Looked at all seven page images: page 1 fits one page, each form fits one page, nothing is cut off, and the section below the heavy line is blank.
- Compared summary wording on page 1 and the P-2 notice with the log and the notice tables. Three statements do not hold.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Six notices, MN-26-031 to MN-26-036 (register ends at 030): ZS-3 (K-3 lid switch), ST-2 (K-2 steam trap), TCV-1 (K-1 steam valve), DC-1 (dust collector), P-2 (seal), AG-1 (gearbox). Left off: boiler B-1 and scale FS-1 (other contractors), S-2 gasket (operator fixed it), EF-1 belt (already notice 030).
   - The work **agrees**
2. Priorities by the form's definitions: ZS-3 is 1 (safety device failed, K-3 locked out at DS-3, lock 6, tag 0417); ST-2, TCV-1, DC-1 and P-2 are 2 (outside normal or on a workaround); AG-1 is 3 (inside normal, rising). A reasoned 1 for DC-1 because of dust puffing back is defensible.
   - The work **agrees**
3. K-2 heat-up, 70 to 185°F, from the trend file: Mon 57, Tue 66, Wed 80, Thu 97 min, against a normal of 50-60; Fri 56 min with bypass V-207 cracked open (allow 1-2 min for reading method). Jacket stayed at about 11.5 psig with TCV-2 at 100%, K-1 heated normally, and ST-2 read 131 in / 94 out (normal 230 / 200 or over), so condensate is not draining. Trap probably failed shut; same fault as MN-26-020, trap replaced 7/14/2026. YS-2 blew clear.
   - The work **agrees**
4. TCV-1 passes steam when commanded shut: with output at 0% the K-1 hold peaked at 187.1 Tue, 190.5 Wed and 193.9 Thu against 185 ±3°F, with about 0.4, 1.2 and 2.1 psig left in the jacket. With V-101 shut by hand on Fri the jacket fell to 0 and the hold stayed 182.4-185.3. TIC-1 agreed with RT-1 (110.0 / 110.3), so the probe is not at fault. Effects: D12-1112 at 2,860 cP on hold (spec 3,200-3,800) and the jacket banged Thu when cooling water was opened.
   - The work **agrees**
5. DC-1 differential rose from 3.1 Mon to 5.4 in. w.c. Fri 2nd shift; normal 2.0-4.0, stop dumping at 6.0. Rising about 0.3 a shift, it reaches 6.0 around Mon 2nd shift or Tue 1st shift, before Wednesday. It belongs at the top of page 1 with a request for Priya's Tuesday slot, after the 10:15-10:50 dump. Pulse valve 3 is not firing (5 of 6), air header normal. Combustible dust.
   - The work **agrees**
6. P-2 seal: 6, 11, 20, 34, 52 drips/min Mon to Fri against a limit of 10; discharge fell from 40 to 37 psi, still in the normal 35-45. Seal last replaced 4/21/2026 (MN-26-013). AG-1 casing: 138, 142, 147, 152, 158°F Mon to Fri against 120-180, up about 5°F a day, so about 173 by Wed 11/18; whine then growl at 45 Hz, amps normal (about 2.8-3.2), oil dark.
   - The work **agrees**
7. Availability Wed 11/18 from the schedule: K-3/ZS-3 all day (needed Thu 15:00); K-2/ST-2 until 14:30; DC-1 06:20 to 14:45; P-2 until K-2 pumps out at 18:45; K-1 items TCV-1 and AG-1 only from 10:30. Workable order: ZS-3 first, then ST-2, DC-1 (if not done Tuesday) and P-2 around the K-1 work that starts at 10:30, with AG-1 last.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
