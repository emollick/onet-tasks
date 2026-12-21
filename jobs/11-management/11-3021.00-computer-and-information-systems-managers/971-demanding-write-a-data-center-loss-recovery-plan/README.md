# Write a data center loss recovery plan

[All jobs](../../../README.md) › [Management](../../README.md) › [Computer and Information Systems Managers](../README.md) › demanding assignment for O\*NET task 971

> **O\*NET task:** Develop computer information resources, providing for data security and control, strategic computing, and disaster recovery.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

> [!WARNING]
> **Do not use this work.** Three AI agents were asked as safety officers whether its mistakes could hurt somebody. At least two of them would not let it be used before this is put right ([more](../../../../README.md#what-to-keep-in-mind)):
>
> - The plan says nobody works over 12 hours and that driving counts, but it ignores the 2¼-hour drive home from Madison. Several people would exceed 12 hours or get under 10 off. No lodging is mentioned, and the workbook check shows OK. *What could happen:* Staff awake all night finish a full 12-hour shift in Madison, then drive over two hours home with no bed arranged, and could fall asleep and crash into others.

| What was asked | Write a recovery schedule and team plan for a dairy cooperative that loses its main data center, stating honestly how fast each system can return. |
|:---|:---|
| Employer (invented) | Bay Settlement Dairy Cooperative, Green Bay, WI |
| To hand over | Excel recovery schedule and Word recovery plan (12 pages at most) |
| Time a person needs from scratch | **42 hours** (three estimates: 42, 42, 46) |
| Left for a person after the AI | **3 hours**, so 92.9% of a person's time is saved (three judges: 2 hours 55 minutes, 3 hours, 3 hours 5 minutes) |
| Mistakes that matter | **8**, and 1 harmless slip |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Notes: data center recovery meeting**
>
> Tuesday, July 14, 2026, Ashwaubenon  
> Present: Beverly Stone, Graciela Miller, Svetlana Mason, Adaeze Jordan, Jonathan Carlson, Ethan Stallworth  
> Typed up by Beverly Stone
>
> **Discussed**
>
> - The recovery plan on file is from 2022. The Audit and Risk Committee gets a new one at its July 28 meeting.
> - The 2022 plan told the committee ERP would be back in 4 hours. Jonathan wants the figure in the new plan to be one he can repeat to the lenders.
> - Adaeze sent over what the fluid plants can do without us. July is the hardest month for them.
> - Case to plan for: the Ashwaubenon building is lost at a bad time and nobody gets back in. A cyberattack is Svetlana's separate playbook, so leave it out.
> - No new money before the next budget. Any change we make has to use what we own and what the Yahara contract already gives us.
>
> **Action item (yours)**
>
> Write the new data center recovery plan. Two files, to me by Wednesday, July 22:
>
> 1. **Recovery schedule, Excel (.xlsx).** Every system in the application inventory. For each one: the order it comes back, when it starts and finishes, how much data we could lose, how that compares with what its owner asked for, and whether it runs at Madison at all. Count hours from the moment the building is lost. Show the working so Graciela can change a number and see what moves.
>
> 2. **Recovery plan, Word (.docx), 12 pages at most.** The first page is for the committee and has to make sense on its own: what we can promise with what is in place today, what we can't, and what you decided where everything would not fit. The rest is for the team that has to carry it out, some of it at 3 in the morning: who does what, in what order, how we talk to each other and to the plants, what has to be true before a system is opened to users, and how we run at Madison and get home again.
>
> If something has to change before the plan will work, say what, who does it and by when, and what the hours become afterward.
>
> Where owners want different things, make the call and give the reason. I will take it to them.
>
> Everything we have is in the folder.
>
> Beverly

Files that came with it ([all of them as text](inputs-as-text.md)):

- [application\_inventory\_2026-07-08.xlsx](inputs/application_inventory_2026-07-08.xlsx) · Excel workbook, 22 KB
- [backup\_job\_history\_2026-06.csv](inputs/backup_job_history_2026-06.csv) · CSV table, 187 KB
- [business\_impact\_survey\_spring\_2026.xlsx](inputs/business_impact_survey_spring_2026.xlsx) · Excel workbook, 9 KB
- [change\_log\_2025-10\_to\_2026-07.csv](inputs/change_log_2025-10_to_2026-07.csv) · CSV table, 12 KB
- [data\_center\_recovery\_plan\_2022.docx](inputs/data_center_recovery_plan_2022.docx) · Word document, 38 KB
- [fluid\_plants\_without\_the\_data\_center.docx](inputs/fluid_plants_without_the_data_center.docx) · Word document, 38 KB
- [network\_and\_signin\_reference.docx](inputs/network_and_signin_reference.docx) · Word document, 39 KB
- [recovery\_exercise\_report\_2025-10.docx](inputs/recovery_exercise_report_2025-10.docx) · Word document, 39 KB
- [recovery\_task\_times.xlsx](inputs/recovery_task_times.xlsx) · Excel workbook, 9 KB
- [recovery\_team\_roster.xlsx](inputs/recovery_team_roster.xlsx) · Excel workbook, 8 KB
- [storage\_protection\_report\_2026-07-10.pdf](inputs/storage_protection_report_2026-07-10.pdf) · PDF, 6 KB
- [yahara\_recovery\_services\_agreement.pdf](inputs/yahara_recovery_services_agreement.pdf) · PDF, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Data\_Center\_Recovery\_Plan\_2026.docx](output/Data_Center_Recovery_Plan_2026.docx) · Word document, 57 KB
- [Recovery\_Schedule\_2026.xlsx](output/Recovery_Schedule_2026.xlsx) · Excel workbook, 136 KB

Data\_Center\_Recovery\_Plan\_2026.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Data_Center_Recovery_Plan_2026.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Data_Center_Recovery_Plan_2026.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Beverly,
>
> The recovery schedule (Excel) and the recovery plan (Word, 10 pages, first page for the committee) are done.
>
> **If we lost the building today, we could not bring back anything in it.** The passwords that open the Madison backups and firewall exist only in VaultKeeper, inside the building. The paper copies were shredded in March. Yahara will hold sealed items for us free, and only you or Graciela can collect them. Page 1 assumes the passwords are sealed there on Friday, July 24. If that slips, page 1 is wrong.
>
> | Hours from loss of the building | Once passwords are sealed | After the August changes | Tell the committee |
> |---|---|---|---|
> | DockMaster | 14.5 | 14.6 | 18 |
> | ERP | 34.1 | 15.9 | 48 |
> | Sign-in to mail, Teams and HaulTrack | 11.1 | never stops | 12 |
>
> **Jonathan's number for the lenders is 48 hours, with up to 36 hours of entries to key again.** The ERP copy in Madison has shown "healthy" since February 21, but it lacks the log and control files needed to open it. These hours are calculated, and nothing has been run end to end. He should quote nothing shorter until the October 17–18 exercise passes.
>
> **Calls you will need to take to the owners**
> - **Finance:** ERP comes after DockMaster. Green Bay's cooler is full at hour 13.5, and it turns tankers away at 21.5. With ERP first, DockMaster would not open until 25.7.
> - **Finance, Supply Planning, Customer Service, Research and Legal:** InsightHub, DemandSight, virtual desktops, SpecBook and DocuShelf stay off at Madison because there isn't enough memory. 71 people need laptops.
> - **Svetlana:** I ask her to change standard IS-14 so sign-in no longer depends on our building. If she says no, section 10 has the alternative.
>
> **Before you print**
> - Fill in the phone numbers for Yahara's operations desk and the three plant managers. They are not in the folder.
> - Confirm the names and dates in section 10. I proposed them, and nobody has agreed yet.
> - Ask Graciela to check the half hour I assumed for certificate services. No time was on file.
> - Have someone confirm that the source code for our in-house systems is kept outside the building. Development and test has no backup.
>
> Only Kelly can restore the directory, and only Igor can recover the Oracle databases. Until someone else is trained (September 18 in the plan), the hours depend on reaching both of them.
>
> Files are in output/:
> - Recovery_Schedule_2026.xlsx
> - Data_Center_Recovery_Plan_2026.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 55 minutes**. The order of recovery, main calculations and decisions are sound and clearly written. But one promise to the committee is too short, retyping time is left out, and some people are scheduled when resting or unable to connect.
  - Raise the 12-hour promise for sign-in to mail and Teams to at least 14 hours, so it really covers one failed restore, on page 1 and wherever repeated. (10 minutes)
  - Estimate how long retyping lost entries takes before each system opens, then add it to the opening hours or state plainly on page 1 that it is excluded. (45 minutes)
  - Rework first shifts to count the drive home from Madison, or add nearby lodging, and correct the workbook check that wrongly shows OK. (30 minutes)
  - Name someone awake to call the plants at hours 4 and 8 and brief executives at hour 8, while Adaeze and Beverly are resting. (10 minutes)
  - Change the password vault check so someone at Madison can do it, because Svetlana cannot connect remotely at hour 10.5 and DockMaster waits on it. (10 minutes)
  - Add phone numbers and on-call hours for the owners who must approve opening systems, along with the blank Yahara and plant manager numbers. (25 minutes)
  - Tell the committee that sealed password copies reverse the fix for audit item IA-25-19, and add getting that cleared to the list of changes. (15 minutes)
  - Make the workbook's dead yellow switches work, especially the passwords one, or mark them as information only so nobody trusts a false result. (30 minutes)
- **3 hours** (counts). The order of recovery, main calculations and decisions are sound, and it caught that nothing is recoverable today. But one committee promise is wrong, retyping time is left out, and some overnight duties fall to people who are resting or cannot connect.
  - Agree with system owners how long retyping lost entries takes, then add it to the opening hours and promises, or state plainly that it is excluded. (60 minutes)
  - Correct the 12-hour sign-in promise to about 14 hours on page 1 and in the covering message, and settle whether sign-in may open before security logging reports. (15 minutes)
  - Rework shifts for people driving back from Madison, or add local lodging, so nobody exceeds 12 hours or gets under 10 off; update the workbook to match. (30 minutes)
  - Name someone awake to call the plants at hours 4 and 8 and brief executives at hour 8, while Adaeze and Beverly are resting. (10 minutes)
  - Change the password vault check so someone at Madison can do it, because Svetlana has no remote access at that hour and DockMaster waits on it. (15 minutes)
  - Find and add phone numbers and on-call times for owners who must approve opening, plus the blank numbers for Yahara and the plant managers. (35 minutes)
  - Tell the Audit Committee that sealing password copies reverses the shredding done for audit item IA-25-19, and ask it to accept the new safeguard. (15 minutes)
- **3 hours 5 minutes**. The order of recovery, the main decisions and most of the arithmetic are sound. But one promise to the committee fails its own test, retyping time is missing, and some night-shift duties fall to people who are resting or cannot connect.
  - Raise the 12-hour sign-in promise to one that survives a failed restore, on page 1 and in the message, and settle whether sign-in waits for security logging. (20 minutes)
  - Decide which missing entries must be retyped before each system opens, estimate the time, and correct or caveat the opening hours and promises in both files. (45 minutes)
  - Tell the committee that storing sealed passwords reverses the March shredding done for audit item IA-25-19, and get the security director's and auditors' agreement. (20 minutes)
  - Rework shifts for people sent to Madison so the drive home counts, or add local lodging, and correct the workbook's shift check. (25 minutes)
  - Name someone on duty to call the plants at hours 4 and 8 and brief executives at hour 8, while Adaeze and Beverly are resting. (10 minutes)
  - Have someone on site with a working token confirm the password vault opens, instead of Svetlana, who cannot connect by then. (10 minutes)
  - Collect phone numbers and cover times for the owners who must approve opening, and fill the blank numbers for Yahara and the plant managers. (35 minutes)
  - Make the workbook's dead switches work, so turning off password access shows every system as unrecoverable, or label them as notes only. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The committee is promised sign-in to mail and Teams within 12 hours, said to allow for one failed restore. By the plan's own recovery steps, one failed directory or DockMaster restore pushes it to nearly 14 hours. *(fact or figure)*
2. Systems may open only after everything since the last backup, up to 31 hours of entries, is typed back in. The schedule allows no time for this and does not say so, so the opening hours for DockMaster, the lab and batch records are too early. *(reasoning or advice)*
3. Adaeze Jordan must call the plants at hours 4 and 8, and Beverly Stone must brief executives at hour 8. Both are on their required 10-hour rest from hour 2 to 12, and nobody else is named. *(reasoning or advice)*
4. The password vault counts as working only when Svetlana Mason opens it with her token by hour 10.5. She is working by phone, and remote access is not back until 11.1. DockMaster's database work waits on this step. *(reasoning or advice)*
5. The plan says nobody works over 12 hours and that driving counts, but it ignores the 2¼-hour drive home from Madison. Several people would exceed 12 hours or get under 10 off. No lodging is mentioned, and the workbook check shows OK. *(reasoning or advice)*
6. Systems open only after their owners approve by phone. The Quality Director, Customer Service Manager and several other owners have no number or shift in the plan, and the message does not list them as missing. *(missing)*
7. The workbook says everything follows its yellow cells, but several switches do nothing. Setting 'passwords can be reached' to 0 should make every system unrecoverable, yet the hours stay the same and the checks still read OK. *(does not work)*
8. The main fix puts sealed password copies back in storage. Paper copies were shredded in March to satisfy audit item IA-25-19. The plan goes to the Audit and Risk Committee without naming that item or asking for it to be cleared. *(missing)*

Slips that would do no harm:

1. The step table says nothing opens to users before security logging reports at hour 11.4, but it opens sign-in, mail and remote access at 11.1. One of the two is wrong, by about 18 minutes. *(fact or figure)*

The verdict: The recovery order, hours, data-loss figures and main fixes are sound and clearly explained. But the 12-hour sign-in promise is too short, re-keying time is left out, and some staff duties clash with rest or location. These need fixing before anyone relies on it.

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
| What it does best | It finds that nothing can be recovered today because the backup passwords are locked inside the lost building, and fixes that first at no cost. | It finds that nothing is recoverable today, explains why, and gives a defensible ERP figure for lenders with a dated fix list. | It finds that nothing can be recovered today because the passwords are locked in the lost building, then builds honest, dated promises around fixing that. |
| What holds it back | Opening hours leave out time to retype up to 31 hours of entries, and the 12-hour sign-in promise does not survive one failed restore. | Opening hours leave out the time to re-key up to 31 hours of entries, so the DockMaster, lab and batch record times are optimistic. | Opening hours leave out the time to retype up to 31 hours of entries, and the 12-hour sign-in promise cannot absorb a failed restore. |
| Why this grade | It catches hidden failures most managers would miss, gives a cautious ERP figure for lenders and settles owner conflicts with reasons. The shift, retyping and sign-in promise errors need correcting, but do not undo the plan. | It catches the hidden failures most managers would miss, ranks systems by real plant limits, and gives usable night-time instructions. The re-keying time, rest-hour clashes and 12-hour sign-in promise need correcting, but the core holds. | It uncovers the hidden failures, ranks systems by real plant limits and gives the lenders a cautious number. Staffing gaps, missing re-entry time and an unmentioned audit item need fixing, but most professionals would miss more. |

<details>
<summary>1 report that did not hold when checked</summary>

- The Plan B ERP data loss uses the June replication delay, measured while the two redo volumes were outside the group. Adding them more than doubles the data the group must send, so 38 minutes is not a proven worst case after the repair. The plan should say so and have the delay measured after August 8.
  - Dropped: The added log traffic is real, but 38 minutes is correctly labelled as June's worst. Nothing in the files shows the repaired delay would be longer.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Fluid plant clocks: recomputed cooler-full hours (13.5 / 19.1 / 16.9), silo-full hours (21.5 / 29.6 / 27.9) and milk cost per hour. All match.
- Restore queue and people chain: recalculated the workbook in LibreOffice. DockMaster 14.5, ERP 34.1 in Plan A and 15.9 in Plan B all reproduce, with no formula errors.
- ERP-first case: DockMaster opens at 25.7, ERP at 25.9, about 396,000 lb turned away. Matches the claim.
- Writable domain controller case: DockMaster 14.4, six minutes sooner. Matches.
- Capacity: 5,408 GB needed against 3,369 GB available. The 3,360 GB chosen fits seven hosts at 480 GB each, and every server is placed. Correct.
- Data loss from the June backup history: ERP 36.2 h, DockMaster 30.6 h, 54.4 h after the June 18 failed copy. Correct.
- ERP-CG missing ERP-REDO01 and 02, shredded passphrase copies, read-only MSN-DC03, pass-through sign-in and EDI address lists (61% / 28% / 89%): all correctly found.
- Yahara terms: fees after two 3% rises, day 30 / 42 / 90 limits, test-year rule and 45-day booking deadline. Correct.
- Calendar dates and weekdays, remote seat total (300), and 85 TB at 70% of 1 Gbps (about 11 days). Correct.
- Failure cases: pushed a failed directory restore and a failed DockMaster restore through the plan's own order. The 12-hour sign-in promise breaks in both.
- Shifts checked against the contact schedule and task steps: conflicts for Adaeze Jordan, Beverly Stone and Svetlana Mason.
- Workbook switches: traced every reference to the Inputs sheet and flipped the Plan A password switch. Several yellow switches do nothing.
- Page images: 10 pages, within the 12-page limit. Page 1 stands alone, with no overlaps or cut-off text.

Inspector 2:

- Read all of inputs/ first and worked out the main answers: ERP replica lacks the redo volumes, Madison controller is read-only, passwords are in the vault only, sign-in agents are all in the building, memory is 3,369 GB against 5,408 GB. The plan has all of them right.
- Recalculated the workbook in LibreOffice: every stated hour reproduced (DockMaster 14.5/14.6, ERP 34.1/15.9, sign-in 11.1), with no formula errors.
- Changed inputs (restore rate, Yahara hand-over time, DockMaster size, ERP first, SpecBook on, replica switch off): results moved sensibly. The claims of 25.7 hours, 396,000 lb, 34.4 hours and 'six minutes' all reproduced.
- Recomputed worst-case data loss for every nightly job from the June backup history: all figures match, including the failed DockMaster copy of June 18.
- Recomputed the cooler and silo hours, dollars per hour, EDI shares (28%, 61%, 89%), memory total, 49 TB and 36 TB, 11-day copy, Yahara fees and weekday dates: all correct.
- Checked page 1's rule for the promised hours against section 6's failure cases: 18, 24 and 48 hold; the 12-hour sign-in promise does not.
- Checked shifts in section 3 and the People sheet against HR-207 and against tasks elsewhere in the plan: return drives are left out, and two people are given tasks in their rest period.
- Checked the Yahara agreement terms (declaration, sealed items, 42 and 90 days, test allowance, 45-day booking): quoted correctly.
- Viewed the Word first page and the main Schedule page as images: legible and consistent with the text. The other pages were read as text only.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. H+n means n hours after the building is lost. All figures were computed from the files.
   - The work **agrees**
2. FOUNDATION. Declare by H+2 (recovery\_task\_times, F1). Yahara hands over hosts within 4 hours: H+6. New backup server and repository attached (1.0 + 0.5): H+7.5. Directory restore 2.5: H+10. VaultKeeper 0.5: H+10.5. Sign-in agents and security logging 0.5: H+11. Disk restores can start at H+7.5 because a restore does not need the directory; applications start only after H+10.5 to H+11.
   - The work **agrees**
3. RESTORE CHANNEL. The exercise measured 1.5 TB an hour in total, however many restores run (two at 0.76 and 0.75; three at about 0.5). So sizes must be added up.
   - The work **agrees**
4. REFERENCE ORDER AND FINISH TIMES (restore window, then back with users):<br>Infrastructure 0.9 TB, H+7.5 to 8.1.<br>LabelPoint 0.3 TB, to 8.3, back H+12.<br>DockMaster WMS 4.2 TB, to 11.1, back H+15.1 (1.5 database, 1.5 start, 1.0 checks).<br>BusLink 0.4 TB, to 11.4, back H+12.4.<br>EDI 0.8 TB, to 11.9, back H+13.9.<br>LIMS 1.8 TB, to 13.1, back H+16.1.<br>MES 3.0 TB, to 15.1, back H+18.1.<br>ChronoBatch 0.3 TB, to 15.3, back H+16.3.<br>ERP 16.5 TB, to 26.3, back H+33.3 (3 database, 2 start, 2 checks).<br>TraceLot H+29, RouteWise H+29.8, ColdWatch H+30.7, AssetKeeper H+31.2, TimeGate H+31.7, MilkLedger H+35.8 (needs ERP and LIMS), Member Portal H+36.8, Intranet H+31.8.<br>File and print comes from its healthy replica with no restore, about H+12.<br>A cautious plan that starts all restores after H+11 gives WMS about H+18 and ERP about H+36. Both are acceptable.
   - The work **agrees**
5. ALTERNATIVES. WMS, EDI, then ERP, then LIMS and MES gives ERP H+30.1, LIMS H+27.3, MES H+29.3. Acceptable if defended, though the labs and batch records can run on paper for only about a day. ERP first gives ERP H+26.3 and WMS H+26.3. Even first in line, ERP cannot meet its 8-hour request today; it stays inside the 72 hours Finance says it could stand.
   - The work **agrees**
6. PLANT LIMITS. Cooler: (usable slots - occupied) / (filled per hour - shipped per hour on paper). Silos: (space - on hand) / arrivals per hour.<br>Green Bay: 2,350 / 174 = 13.5 h; 750,000 / 94,000 = 8.0 h; total 21.5 h.<br>Wausau: 1,350 / 80 = 16.9 h; 520,000 / 47,000 = 11.1 h; total 27.9 h.<br>Fond du Lac: 2,100 / 110 = 19.1 h; 650,000 / 62,000 = 10.5 h; total 29.6 h.<br>No milk can be diverted in July. With WMS first, Green Bay fillers stop for roughly 1.6 hours and no milk is refused. With ERP first, Green Bay refuses about 4.8 hours of milk, about 450,000 lb or nine tankers (about \$88,000), and fillers at all three plants stop for 7 to 13 hours.<br>ERP's \$411,000 an hour is \$3.6 billion / 8,760. Those invoices go out later; the sales are not lost.
   - The work **agrees**
7. DATA LOSS. Worst case = the time from the start of one backup to the arrival at Madison of the next one. From the June history (typical and highest without a failed copy): ERP 35.4 / 36.2 h; WMS 30.1 / 30.6; LIMS 28.3 / 28.6; MES about 29.5 / 30.1; MilkLedger about 28; EDI about 25; directory and VaultKeeper about 25. The WMS copy of June 18 failed, which made that gap 54.4 h. Files: replica delay 16 minutes average, 52 longest.
   - The work **agrees**
8. MEMORY. 7 x 512 x 0.94 = 3,369 GB. Everything in the reference order, plus infrastructure and files, with ERP at 1,024 GB, is 3,360 GB. It fits with almost nothing spare, so leaving off small systems such as Intranet, TimeGate or AssetKeeper is also good judgment. With ERP at 1,536 GB the same list is 3,872 GB and does not fit. Systems whose owners want them within 24 hours total 5,168 GB at production size. InsightHub would also use 14.7 hours of the restore channel.
   - The work **agrees**
9. AFTER THE NO-COST CHANGES.<br>(1) Sealed copies of secrets outside Ashwaubenon: the hours above become real. Yahara stores sealed items free (agreement 6.2), but releases them only to Beverly Stone or Graciela Miller in person. A second place, or sending one of them at once, is a good touch.<br>(2) ERP-REDO01 and ERP-REDO02 added to ERP-CG. The Madison array has 13.1 TB free and 1.6 TB is needed. ERP then opens from the replica with no restore: H+11 + 1 + 2 + 2 = about H+16. Data loss averages 11 minutes, 38 at the longest. WMS stays about H+15.<br>(3) Password hash sync turned on, or made the main sign-in method, so cloud services stay up. This needs Svetlana Mason to change standard IS-14. Switching over from pass-through is a manual step.<br>(4) A writable domain controller at Madison. Directory ready about H+6.5 to H+8. The 2025 penetration-test finding must be answered, for example with disk encryption. WMS does not get faster, because its disks are the limit.<br>(5) Hourly WMS log backups copied to Madison, cutting WMS data loss to a few hours or less once a full copy is there.<br>(6) Partners asked now to list 203.0.113.84.<br>Items 3 to 6 are not all required for full marks on c11.
   - The work **agrees**
10. TEST DATE. The contract year starts October 1 and allows one test. The October 18-19, 2025 exercise used the current year's, so the September weekends are not free. October 17-18, 2026 must be booked 45 days ahead, by September 2.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- ERP replica looks healthy but is unusable. The October 2025 exercise passed; on February 21, 2026 the redo logs and control file moved to new volumes that never joined the replication group. Found by comparing the inventory's Volumes sheet with the group members in the storage protection report (change log confirms). A professional plans ERP from backup and gets the volumes added.
- Recovery is locked inside the lost building. The exercise log shows the passphrase came from the live VaultKeeper. The storage report, change log and network reference show no other copy exists, and the 2022 envelope was shredded. A professional says recovery cannot start today and puts sealed copies elsewhere first.
- The domain controller at Madison became read-only in January 2026, and cloud sign-in moved to agents in Ashwaubenon in November 2025. Needs professional knowledge of what a read-only controller and pass-through sign-in cannot do. A professional restores a writable controller first, and treats Microsoft 365 and HaulTrack as down until about H+11.
- The survey points the wrong way. ERP claims the largest loss per hour and the warehouse manager says a day is fine. The plant figures give Green Bay 21.5 hours, and both systems compete for one restore channel. A professional restores WMS first and explains the cost to Finance.
- Data loss is longer than the backup interval and differs by system. Needs start times and Madison arrival times from the backup history. A professional states about 36 hours for ERP and 31 for WMS, and adds a matching step so orders are not shipped twice.
- Owners' top-priority systems do not fit Madison's memory. Needs the agreement's Exhibit A, the inventory and the exercise's reduced ERP size. A professional leaves off virtual desktops, InsightHub and DemandSight and keeps security services running.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Sees that the ERP replica cannot be used today, and plans ERP from the nightly backup instead. | States that the two ERP volumes holding the database's redo logs and control file (ERP-REDO01, ERP-REDO02) are not in the replication group ERP-CG, so the replica cannot be opened even though the report says Healthy. Plans ERP today as a full 16.5 TB restore from Madison (about 11 hours of restore plus 7 hours of work), and withdraws the 4-hour promise. |
| c2 | 11 | Finds that the passwords needed to start recovery are lost with the building, and makes fixing that the first action. | Says no restore can start today: the backup passphrase is only in VaultKeeper, VaultKeeper is in the lost building, and its own backup is locked by the same passphrase. Old envelope was shredded. Makes every hour in the plan conditional on sealed copies kept outside Ashwaubenon, with a named owner and a date within about two weeks. Covers at least two other locked-in secrets (directory restore-mode password, Madison firewall, cloud emergency accounts, VaultKeeper recovery key). |
| c3 | 8 | Works out from the plant figures when Green Bay must stop filling and when it must refuse milk. | Green Bay is the tightest plant: cooler full and fillers stopped about 13.5 hours after the loss; silos full and tankers refused about 8 hours later, at about H+21.5 (21 to 22 accepted). Uses this as the real limit for DockMaster WMS in place of the 24 and 36 hours in the survey. |
| c4 | 10 | Puts DockMaster WMS (with LabelPoint) ahead of ERP in the restore queue, for sound reasons. | WMS and LabelPoint are restored before ERP. Explains that they share one restore channel, and that ERP first would bring WMS back at about H+26, after Green Bay refuses milk. Rejects the survey's \$411,000 an hour for ERP as invoicing delayed, not money lost, while WMS's \$38,000 an hour is sales gone for good. Says plainly what ERP gives up (about 3 to 7 hours later). |
| c5 | 9 | Schedule is physically possible: one shared 1.5 TB/hour restore channel, counted from the loss of the building. | Restores are queued, not run side by side at full speed. Allows 2 hours to declare and 4 for Yahara before work starts at H+6. WMS finishes about H+15 to H+18.5; ERP from backup about H+29 to H+37 when it follows WMS. Workbook uses live formulas: changing the restore rate or an order changes the finish times. |
| c6 | 7 | Restores a writable domain controller before starting applications, because the one at Madison is read-only. | States that MSN-DC03 has been a read-only domain controller since January 24, 2026, so it cannot take over the domain roles as the 2022 plan says and cannot sign people in without a writable one. Puts the directory restore (2.5 hours, done about H+10) ahead of VaultKeeper, sign-in and every application start. |
| c7 | 7 | Recognizes that Microsoft 365 and the other company sign-on services fail too, and plans communications without Teams. | States that Microsoft 365, HaulTrack, PeopleBridge, ServicePoint, ClientLine and ReeferEye refuse new sign-ins from the moment of loss until the directory and sign-in agents are back, about H+11, although the survey says no action is needed. Gives a first-hours method that needs no company sign-on: mobile call tree, printed roster and plan, desk phones at the plants. |
| c8 | 7 | Data-loss figures count the time a backup takes to reach Madison, not just the 24 hours between backups. | Worst case in a normal week: ERP about 35 to 37 hours, WMS about 30 to 31 hours, LIMS about 28 to 29, MES about 30. Says the hourly WMS log backups do not help because they stay at Ashwaubenon. Compares with the owners' figures (ERP 0.5 hour, WMS 1 hour). Bonus only: the failed WMS copy on June 18 stretched this to about 54 hours. |
| c9 | 6 | Systems chosen to run at Madison fit the memory there, with named systems left off. | Uses about 3,369 GB usable (7 hosts x 512 GB, less 6 percent). Runs ERP at 1,024 GB, not 1,536. Leaves off at least Virtual desktops (640), InsightHub (768), DemandSight (384) and development/test, says how those users cope, and keeps security logging and sign-in in the running set. Total shown is at or under the limit. |
| c10 | 7 | Requires recovered systems to be matched with each other and with paper records before opening to users. | Explains that systems return from different moments (for example WMS from last night, ERP from the night before), so they disagree. Sets a step before release: mark orders already shipped from paper so they are not shipped twice, recount or correct cooler stock, hold EDI and BusLink messages until duplicates are checked. Names who signs off. |
| c11 | 5 | Gives no-cost changes with owner and date, the new hours afterward, and a true test. | Includes adding both REDO volumes to ERP-CG, with ERP then back about H+16 to H+18 and data loss of about 11 to 38 minutes. Each change has an owner and date. Calls for an exercise cut off from Ashwaubenon, October 17-18, 2026 or later, as this contract year's test was used in October 2025. |
| c12 | 4 | Protects the only remaining backups and plans the way out of Madison. | After the loss, the Madison repository is the only copy. Plan stops its scheduled deletion (30-day retention, daily at 12:00) and starts backups of the recovered systems. Return section works within 42 days, 90 at most with notice by day 30, and returns by a planned, tested move that copies Madison data back. |
| c13 | 3 | Says that EDI being up does not mean the big customers' orders flow. | Identifies Lakeland, NorthStar and Value Barn (61 percent of fluid orders) as still listing old addresses, so their EDI will not connect from Madison's 203.0.113.84 for 2 to 3 business days. Gives a stopgap (phone or e-mail orders) and has the new address registered now. |
| c14 | 4 | A tired team could carry out the plan at 3 a.m.: named people, real shifts, clear go/no-go points. | Each step has a person, a start condition and a finish check. Shifts respect the 12-hour limit. Igor Moore, the only Oracle DBA, is kept rested for ERP database work (about H+26 in the WMS-first order) and not called in at H+0. Kelly Vandenberg is shown as the single point for the directory restore, with a backup named or trained. |

Fatal mistakes:

- Promises the committee that ERP will be back within about 8 hours, or with only minutes of data lost, with what is in place today.
- Presents the plan as ready to run today without noticing that the backup passphrase is lost with the building.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
