# Plan the phone system software upgrade

[All jobs](../../../README.md) › [Repair](../../README.md) › [Telecommunications Equipment Installers and Repairers, Except Line Installers](../README.md) › everyday assignment for O\*NET task 11675

> **O\*NET task:** Install updated software and programs that maintain existing software or provide requested features, such as time-correlated call routing.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the step-by-step procedure for a weekend phone system upgrade that adds time-of-day call routing, and schedule firmware updates for every phone, adapter and gateway. |
|:---|:---|
| Employer (invented) | Prairie Bend Public Power District, Grand Island, NE |
| To hand over | Method of procedure (Word) and firmware rollout workbook (Excel) |
| Time a person needs from scratch | **16 hours** (three estimates: 15, 16, 16) |
| Left for a person after the AI | **30 minutes**, so 96.9% of a person's time is saved (three judges: 28 minutes, 30 minutes, 36 minutes) |
| Judges from other companies say | Muse Ember: 60 minutes; GPT-6.1 Terra: 1 hour 40 minutes |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kenneth Payne <kpayne@prairiebendppd.org>  
> **To:** Communications Technician  
> **Date:** Tue, Aug 11, 2026, 10:52 AM  
> **Subject:** FW: After-hours outage calls - new schedule
>
> Between meetings so this is quick. What Kayla wants is the Schedule Routing module, and that only runs on 8.2, so we're finally doing the NX upgrade. 7.4.2 to 8.2.1, both nodes, module on, her schedule loaded.
>
> Russell gave us Sat 8/22 22:00 to Sun 8/23 04:00. You run it from HQ, Billy's at OPS on NX-B.
>
> Need two things from you by noon Thursday 8/13 for change review:
>
> 1. The MOP, Word, on our COM-107 form. Number is MOP-2026-014. Write it so Billy could run it if you're out sick.
> 2. The firmware rollout, Excel. One row per phone, ATA and gateway: what it's on, what it goes to, every load it needs in order, which night, which batch, start time and how long. Shelf spares and the dead ones too.
>
> Evening work is 18:00-22:00, Mon-Thu, week of 8/17 before the window and week of 8/24 after. I want everything finished by Thursday 8/27. State Fair starts the 28th and half of us are working the booth.
>
> Lauren already staged the files. Yesterday's status capture, the phone export, vendor docs, site sheet and Kayla's schedule are attached. I checked her schedule, load it as is.
>
> KP
>
> ---------- Forwarded message ----------  
> **From:** Kayla Hanson <khanson@prairiebendppd.org>  
> **To:** Kenneth Payne  
> **Date:** Mon, Aug 10, 2026, 4:37 PM  
> **Subject:** After-hours outage calls - new schedule
>
> Kenneth,
>
> In the July 30 storm everybody who called the outage line after five got the after-hours menu and had to press their way to the Control Center. We heard about it at the counter for a week. After hours and holidays, that number needs to go straight to the Control Center.
>
> Schedule for all nine numbers is attached, with holidays and the irrigation line's season. I need it working before Labor Day weekend.
>
> Thanks,  
> Kayla

Files that came with it ([all of them as text](inputs-as-text.md)):

- [COM-107\_MOP\_form.docx](inputs/COM-107_MOP_form.docx) · Word document, 39 KB
- [NX-400\_Upgrade\_Guide\_Ch5.pdf](inputs/NX-400_Upgrade_Guide_Ch5.pdf) · PDF, 10 KB
- [Norvane\_NX\_R8.2.1\_Release\_Notes.pdf](inputs/Norvane_NX_R8.2.1_Release_Notes.pdf) · PDF, 9 KB
- [comm\_site\_info.xlsx](inputs/comm_site_info.xlsx) · Excel workbook, 11 KB
- [endpoint\_inventory\_2026-08-10.csv](inputs/endpoint_inventory_2026-08-10.csv) · CSV table, 17 KB
- [nx\_status\_2026-08-10.txt](inputs/nx_status_2026-08-10.txt) · text, 5 KB
- [schedule\_routes.csv](inputs/schedule_routes.csv) · CSV table, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MOP-2026-014\_Firmware\_Rollout.xlsx](output/MOP-2026-014_Firmware_Rollout.xlsx) · Excel workbook, 50 KB
- [MOP-2026-014\_NX\_Upgrade\_8.2.1.docx](output/MOP-2026-014_NX_Upgrade_8.2.1.docx) · Word document, 55 KB

MOP-2026-014\_NX\_Upgrade\_8.2.1.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="MOP-2026-014_NX_Upgrade_8.2.1.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="MOP-2026-014_NX_Upgrade_8.2.1.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Kenneth,
>
> The MOP is on COM-107 and the firmware rollout is in Excel, both ready for Thursday's change review. The servers fit the window, and the phones finish Wednesday 8/26 with Thursday 8/27 as a spare night. I checked the plan against the vendor docs and Monday's capture. Nothing has been run on the NX.
>
> **Saturday night**
> - **Outage:** outside trunks drop about 5 minutes around 22:35. Every phone drops for up to 10 minutes at 00:45.
> - **Outage line cover:** the carrier forwards 0111 to the Control Center copper line from 22:20 to 02:00.
> - **Accept or back out:** the call is at 01:30.
> - **Last back-out starts:** 03:25 if NX-A hasn't been touched, 02:38 once we start loading it.
> - **Finish:** servers done 02:30, everything done 03:35.
>
> **Kayla's schedule:** it does what she asked, so it loads as is. Her holiday list stops at New Year's Day 2027.
>
> **Won't reach current firmware:** 17 older N410s (hardware rev A) stop at 5.12.4. They work on 8.2.1, but Norvane support ends 3/31/2027, so they need replacing by then.
>
> **What I need from you**
> 1. Will Russell accept all four consoles down at once at 00:45? His rule is one at a time, and switchover can't do that.
> 2. Will you sign off 8.2.1 before 18:00 Monday 8/24? After that the phones get 6.2.3 and can't go back to 7.4.
> 3. Who covers OPS if I'm out and Billy runs it from HQ?
> 4. Can someone bring in the four dead phones by 17:00 Wednesday 8/19? One each is at HQ, the pole yard, Doniphan and Ravenna. I planned to load them on the Comm Shop bench.
> 5. Will Olga want a fire watch? The OPS panel is on test until about 01:45 and Central City until about 03:35. Billy drives to Central City to test that one, so he needs the key.
>
> **Still open**
> - There's no 4.5.1 file staged to put BG-60 back on. I'll ask Norvane when I open the case, by Tuesday 8/18.
> - Both servers are short on disk space. I'll clear the old releases Monday 8/17.
> - Lauren needs to put Kayla's file on stage01 and give both servers write access there for the backups.
> - I left "Prepared by" and the cell numbers blank to fill in.
>
> Files are in output/:
> - MOP-2026-014_NX_Upgrade_8.2.1.docx
> - MOP-2026-014_Firmware_Rollout.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 30 minutes | 4 | 2 |
| Without it | 30 minutes | 4 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **28 minutes**. The upgrade sequence, timings, file details and device plan are sound and follow the vendor's guide. A few short corrections are needed so nobody is locked out, no alarm line drops unannounced and no messages vanish without warning.
  - Get the Central City office key by Tuesday 8/18, not Friday 8/21, in both the pre-work list and the contact list, so the technician can get in. (4 minutes)
  - In the late reversal steps, put the Operations Center fire alarm account on test before phones drop, and put the elevator sign back up in both after-switchover reversals. (6 minutes)
  - State that voicemail and call records from about 22:45 to 00:45 are lost even if all goes well, warn Customer Service, and add a step to save them before the first server is erased. (12 minutes)
  - Move the Monday 8/24 batch containing the Control Center wall phone, and its call to the operator, to after the 18:30 shift change. (6 minutes)
- **30 minutes** (counts). The upgrade plan and device schedule are complete and follow the manufacturer's rules. A few steps would still leave a live fire alarm line dropping, a technician locked out, or messages lost without warning. All are quick corrections.
  - In the late reversal steps, put the Operations Center fire alarm account back on test, and the elevator out-of-service sign back up, before the phones drop. (6 minutes)
  - Warn that voicemail and call records from about 22:45 to 00:45 will be lost even if all goes well, and tell Customer Service and the managers beforehand. (12 minutes)
  - Move collection of the Central City office key, and the call asking for it, from Friday 8/21 to before Tuesday evening 8/18. (4 minutes)
  - Reschedule the Control Center wall phone update on Monday 8/24 so that it and the call beforehand fall after the 18:30 shift change. (8 minutes)
- **30 minutes**. The upgrade order, commands, timings and phone-by-phone schedule are sound. A few short corrections are needed first, because as written it could trip a live fire alarm account, disturb shift change and lose messages without warning.
  - In the late back-out steps, put the Operations Center fire alarm account on test before the phones drop, and put the elevator's out-of-service sign back up. (6 minutes)
  - Move the Control Center wall phone's Monday 8/24 update out of the 18:20 batch to after 18:30, correcting the phone list, batch counts and operator call. (9 minutes)
  - Change the Central City key pickup from Friday 8/21 to before Tuesday evening 8/18, in both the preparation list and the notification list. (3 minutes)
  - State that voicemail and call records from about 22:45 to 00:45 are lost even if all goes well, warn those affected, and add a step to save what can be saved. (12 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. If the upgrade is reversed late, the plan puts the Operations Center fire alarm account back on test only after the phones have been dropped. It should come before, or the alarm line fails on a live account. The elevator's out-of-service sign is never put back up. *(reasoning or advice)*
2. The rollout needs a technician inside the Central City office on Tuesday 8/18 at 18:20, after it closes, to test the fire panel. The procedure does not collect the key until Friday 8/21. It is needed by Tuesday. *(reasoning or advice)*
3. The procedure says voicemail and call records are lost only if a backup is restored. Even when all goes well, anything recorded from about 22:45 to 00:45 is erased when the first server is reloaded. Nobody is warned and no step saves it. *(missing)*
4. The Control Center wall phone is scheduled for its update at 18:20 on Monday 8/24, with a call to the shift operator just before. The site rules say to leave the Control Center alone from 17:45 to 18:30 for shift change. *(reasoning or advice)*

The verdict: The upgrade path, timings, settings, route tests and device-by-device loads are right and clearly laid out. Four gaps need fixing first: late fire-alarm and elevator precautions in the back-out, a key collected too late, an unannounced voicemail loss, and work during shift change.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | A colleague could run the night from it: exact commands, timed steps, worked-out last back-out times, and every device scheduled with its correct loads in order. | A timed, command-by-command procedure with clear decision points and worked-out back-out deadlines, matched to a full device-by-device schedule that respects the upgrade order. | A timed, command-by-command procedure with correct upgrade path, back-out deadlines and tests, matched to a complete 167-device schedule that respects link speeds. |
| What holds it back | A few coordination slips: late back-out alarm order, the Central City key collected too late, and no warning that some voicemail will be lost. | Several site details slip: the Central City key comes too late, late back-out handles the fire alarm account out of order, and voicemail loss goes unmentioned. | Several site-coordination slips: late back-out alarm handling, the Central City key, a Control Center phone during shift change, and unwarned voicemail loss. |
| Why this grade | It catches nearly every trap in the vendor papers and site rules, and accounts for all 167 devices. The confirmed mistakes are real, but each is a one-line fix at change review. Most technicians would miss more. | It catches nearly every trap in the vendor documents and gives a stand-in technician a plan he could run. The mistakes are real, but each is a short fix at change review, and most peers would miss more. | The hard parts are right: upgrade order, hidden settings, back-out times and every device scheduled. Billy could run it. The four mistakes are real, but each is a short edit at change review, and most technicians would leave more. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **28 minutes**. The upgrade sequence, timings, tests and phone list are sound and match the vendor documents. But crews follow this plan literally, and a few gaps could leave building fire alarms on test or disturb the Control Center's shift change.
  - Add steps for a cancelled or early-stopped night: tell the alarm company to take both fire alarm accounts off test, after a signal test where needed, and remove the elevator sign. (8 minutes)
  - In the late back-out, put the Operations fire alarm account back on test and the elevator sign back up before the phones drop, not after. (4 minutes)
  - For Monday's Central City gateway restart, add warning the alarm company and safety coordinator beforehand, and decide how the fire panel gets tested afterwards with someone on site. (8 minutes)
  - Ask for the Central City office key before Tuesday 8/18, or Monday if a panel test is added then, and correct the date in both places it appears. (3 minutes)
  - Move the Monday 8/24 batch containing the Control Center wall phone to after 18:30, and adjust the following start times and typed commands. (5 minutes)
- **30 minutes** (counts). The upgrade sequence, timings, file choices and phone lists are sound. But a cancelled night could leave two buildings' fire alarms on test, and a few dates and notices break site rules. These are short fixes before approval.
  - Add steps to the called-off and early-stop instructions: take both fire alarm accounts off test, with a panel check where needed, and remove the elevator sign. (8 minutes)
  - In the late back-out, put the Operations fire alarm account on test and the elevator sign back up before step C5 drops every phone. (5 minutes)
  - Add an alarm company and safety coordinator notice, and a fire panel check afterwards, to Monday's Central City gateway restart, or move it to Tuesday's visit. (8 minutes)
  - Change the Central City key request so the key is in hand before Tuesday 8/18 evening, everywhere the plan mentions it. (4 minutes)
  - Move the Monday 8/24 batch containing the Control Center wall phone to after 18:30, swapping it with the next batch and correcting both typed commands. (5 minutes)
- **36 minutes**. The upgrade sequence, timings, device list and main back-out are sound and usable. But a few gaps could leave buildings' fire alarms unmonitored, lock a technician out, or disturb the Control Center's shift change. All are quick fixes.
  - Add steps for a cancelled or early-stopped night: test both fire alarm accounts, put them back in service, and take down the elevator sign. (10 minutes)
  - In the late back-out, put the Operations fire alarm on test and the elevator sign up before the phones drop, not after. (5 minutes)
  - Ask for the Central City office key by Tuesday 8/18 instead of Friday 8/21, in both the preparation list and the notification list. (4 minutes)
  - For Monday 8/17's Central City gateway restart, add warnings to the alarm company and safety coordinator, and a fire panel test afterwards or another safe arrangement. (10 minutes)
  - Move the Monday 8/24 batch that includes the Control Center wall phone to after 18:30, and correct its typed command and any neighbouring times. (7 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If the job is called off at the start or stopped before switchover, no step tells the crew to take the two fire alarm accounts off test or remove the elevator sign. Two buildings' fire alarms could stay on test. *(missing)*
2. In the late back-out, every phone line drops at step C5, but the Operations fire alarm account goes back on test only at C6. It should go on test first, and the elevator out-of-service sign should go back up. *(reasoning or advice)*
3. The plan asks for the Central City office key by Friday 8/21, for Saturday night. A technician must be inside that closed office at 18:20 on Tuesday 8/18 to test the fire panel, so the key is needed by then. *(reasoning or advice)*
4. Monday's restart of the Central City phone gateway cuts calls for about 5 minutes, and the fire alarm dialer is at that site. The plan does not say to warn the alarm company or safety coordinator, or to test the panel afterwards. *(missing)*

Slips that would do no harm:

1. On Monday 8/24 at 18:20 the plan calls the Control Center operator and takes down its wall phone. The site sheet says to leave the Control Center alone from 17:45 to 18:30 for shift change; this should start after 18:30. *(reasoning or advice)*
2. The load commands in the workbook have their date and time typed in. If a batch is pushed back by changing its start time, the command to copy still shows the old time and must be corrected by hand. *(does not work)*

The verdict: The upgrade path, timings, back-out limits and all 167 device entries are right, and a second technician could follow the steps. Fix the fire alarm and elevator steps for a cancelled or reversed job, the Central City key date and one missing alarm-company call before use.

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
| What it does best | Every device gets the right firmware in the right order, and the Saturday procedure gives exact commands, timed decision points and calculated back-out deadlines. | A timed, command-by-command plan with correct load paths, reset settings caught, worked-out back-out deadlines and every device scheduled around site restrictions. | A timed, command-by-command procedure with correct load paths, reset settings, decision points and back-out deadlines that a second technician could actually run. |
| What holds it back | If the job is stopped early or backed out late, fire alarm accounts and the elevator sign are not properly handled. | Fire alarm handling has gaps: called-off or backed-out work has no clear step to restore or re-protect the alarm accounts. | Fire alarm handling has holes: calling off or stopping early never takes the two accounts off test, and the late back-out re-tests too late. |
| Why this grade | A colleague could run the upgrade from this, and it catches nearly every trap in the vendor and site documents. The fire alarm and key-date gaps matter but need only a few added lines at review. | A colleague could run the upgrade from this, and all 167 devices are scheduled correctly. The fire alarm and key-date gaps are real but take a few added lines at review. Most professionals would miss more. | The upgrade sequence, timings and all 167 devices are planned correctly, and hidden traps are caught. The fire alarm and key-date gaps are real but take a few added lines at review; most technicians would leave more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- All 161 phones, ATAs and spares in the Devices sheet checked against the 8/10 export (ext, site, model, HW rev, MAC, firmware): all match and none are missing. All 6 gateways match the status capture.
- Load path for every unit recalculated from Release Notes section 4, including rev A stopping at 5.12.4 and LC taking two gateway loads: all correct. No 6.x is loaded before 8/24.
- Device count, MB and minutes recalculated for every phone and ATA list batch from the Guide 5.11 formula: all match. Every list is 25 devices or fewer and single-site, apart from phones brought to the bench.
- Batch times checked against site rules (LC after 20:00, CC not on 8/20, HQ after 19:00, one console at a time, shift change): all hold, except that the Control Center wall phone is loaded during shift change on 8/24.
- Window timeline and last back-out times recalculated from Guide 5.12 with a 2.0 GB database (01:40, 02:33, 02:38, 03:04, 03:25): correct.
- All 27 route tests run through a model of the schedule rules: all expected results are correct. The file has 7 holidays and 35 rows, as the MOP says.
- Checksums, file sizes, schedule file SHA-256, disk space after package removal, and go/no-go registration counts: correct.
- Release note workarounds (keepalive 30, time zone, nightservice disable, N450 second restart): all present and in the right order.
- Phone numbers, alarm accounts, county 911 assignments and site addresses checked against the site sheet: correct.
- Site access needs compared with the pre-work dates: the CC key is not obtained until after the first after-hours visit to CC.
- COM-107 form header, footer and all 12 sections are present. Page images are readable.

Inspector 2:

- Rebuilt the load path for all 161 exported devices from model, HW rev and firmware: target, loads and order all match the Devices sheet, with no missing devices and no wrong MACs, sites or firmware
- Checked gateways: LC takes two loads, STP none, BG-60 is only in the Saturday window. All correct
- Recalculated every list time from MB and Mbps, the 25-device limit, one site per list and the N450 extra 4 min: all match
- Checked batches against site limits (LC after 20:00, no CC on 8/20, consoles one at a time outside shift change, 18:00-22:00): all met
- Re-added Plan totals (167 units, 259 loads, 42 batches, nightly spare): all correct
- Rebuilt the MOP timeline from guide 5.12: step release, 2.0 GB conversion, clean load, sync, and the 03:25, 02:38 and 02:33 back-out limits are correct
- Evaluated the R1-R27 route tests and M1-M6 against schedule\_routes.csv: expected schedule, priority and destination all correct
- Compared file names, sizes and SHA-256 values with the release notes and capture, and hashed schedule\_routes.csv: all match
- Checked phone numbers, account numbers, addresses and contract number against the site sheet: all match
- Walked back-out paths A, B and C for what state the fire panels and elevator are left in: gaps found
- Checked whether the Batches command text follows the Start cell: it does not
- Looked at a sample of page images from the MOP and workbook: readable, COM-107 layout kept

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **Muse Ember (Meta): 60 minutes**. Work is otherwise complete and usable; four dated/safety sequencing errors would leave a tech without access, breach shift-change rules, or lose records/alarm cover if run as written.
  - In late back-out C, put fire account 40-2217 back on test and elevator sign back up before C5 drops phones; remove them only after the retests. (15 minutes)
  - Move Central City key collection from Friday 8/21 to before Tuesday 8/18 18:20 in MOP sections 5 and 10, and note it in rollout batch 0818-02. (10 minutes)
  - Warn that voicemail/call records from 22:45-00:45 are lost on success, and add a verified save/export from NX-A before its clean load at step 38. (20 minutes)
  - Move Control Center wall phone ext 2007 from Monday 8/24 18:20 batch to a batch starting after 18:30, and update its device, batch and operator-call entries. (15 minutes)
- **GPT-6.1 Terra (OpenAI): 1 hour 40 minutes**. The plan is detailed, but its rollback safety measures, site access, data-loss treatment and shift-change timing need correction before it can be used.
  - Put the Operations Center fire account back on test before the late rollback drops phones, and retain the post-rollback signal test. (15 minutes)
  - Add the elevator out-of-service sign before rollback interrupts its phone again, and remove it only after a successful test. (10 minutes)
  - Move Central City key collection and its notification to before the Tuesday evening panel test. (10 minutes)
  - Correct the data-loss warning and add a verified way to preserve the voicemail and call records made between split and switchover, or obtain informed acceptance. (40 minutes)
  - Reschedule the Control Center wall phone and operator call outside shift change, updating the affected batch, device entries and timings. (25 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Server path: NX-B (standby) first, 7.4.2 to 7.4.6 to 8.2.1, because 7.4.0-7.4.4 cannot go direct; NX-A is then loaded clean with 8.2.1 only. Before the window, remove inactive packages 7.2.0 and 7.3.1 on both nodes: free /var is 6.1 GB and 6.4 GB against 8 GB required; removing both gives 9.8 GB and 10.1 GB, and removing only one leaves NX-A at 7.9 or 8.0 GB, so remove both.
   - The work **agrees**
2. Window time from the guide with a 2.0 GB database: BG-60 15 + backup 20 + split 5 + 7.4.6 load 25 + 8.2.1 load 55 + Schedule Routing 15 + switchover 10 + clean load of NX-A 35 + rejoin 16 = 196 minutes of the 360 available, before prechecks and tests.
   - The work **agrees**
3. Back-out: before NX-A is loaded, about 15 min plus 20 min test calls. After NX-A loading begins, 40 + 12 + 10 + 20 test = 82 min, so the latest back-out start is 02:38 to be done by 04:00. The decision to accept 8.2.1 must come before NX-A is loaded.
   - The work **agrees**
4. Settings to put right on NX-B after the 8.2.1 load and before switchover: time zone to America/Chicago (NX-2326), trunk 1 keepalive to 30 s (NX-2304), and Night Service disabled once the schedule is enabled (NX-2291).
   - The work **agrees**
5. Before the window, week of 8/17: 117 registered devices are below the 8.2.1 minimum and must be loaded first: 106 N4-series phones to 5.12.4, 4 N60C to 3.4.1 and 7 A4 to 2.8.0. With the two N60C on 3.2.2 (above minimum, can go either week) the total is 119. No N4-series phone gets 6.2.3 before the window because 6.x will not register with 7.4.
   - The work **agrees**
6. After the window, week of 8/24: 119 registered phones go from 5.12.4 to 6.2.3 (HQ 52, OPS 31, CC 10, DON 6, STP 6, RAV 7, LC 7). N410 hardware rev A (15 registered, 17 with the RAV unregistered phone and one spare) stops at 5.12.4. The 11 N450s need a second restart, 4 minutes. Eight registered devices need no load at all: 1037, 1046, 1063, 2017, 2024, 2039, 2042, 3210.
   - The work **agrees**
7. Gateways: CC, DON and RAV go 4.5.1 to 4.6.2 on a weeknight before the window; LC goes 4.3.0 to 4.4.2 to 4.6.2; STP is already on 4.6.2; the HQ BG-60 goes 4.5.1 to 4.6.2 inside the Saturday window, before the server switchover. Four unregistered phones (1058, 2033, 3208, 3405) and six shelf spares are handled individually on the bench; two spare N420s on 5.12.4 need only 6.2.3, after the window.
   - The work **agrees**
8. Schedule limits and times: no work at CC on Thu 8/20; LC starts after 20:00 both weeks; Control Center consoles 2001-2004 one at a time and not 17:45-18:30; lists of 25 or fewer, one site each, one at a time. Example list times: LC first pass 358 MB at 3 Mbps is about 24 min, LC 6.2.3 pass 434 MB is about 27 min. Route test results: outage line 10:00 Mon 8/24 to 6110, 17:00 to 6200, Labor Day 10:00 to 6200; irrigation line Labor Day 10:00 to 6250, 9/16 10:00 to 6990; Loup City Tue 10:00 to 6100, Wed 10:00 to 6350.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
