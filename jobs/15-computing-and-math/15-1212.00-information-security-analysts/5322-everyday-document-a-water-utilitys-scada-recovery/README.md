# Document a water utility's SCADA recovery drill

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Information Security Analysts](../README.md) › everyday assignment for O\*NET task 5322

> **O\*NET task:** Document computer security and emergency measures policies, procedures, and tests.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rewrite a small water district's SCADA recovery procedure after a ransomware drill, and write the formal test record for its Board. |
|:---|:---|
| Employer (invented) | Rice's Point Controls, Inc., Duluth, MN (for its client, Talmadge Water District) |
| To hand over | Two Word documents: revised recovery procedure (SCP-07 Rev 3) and drill test record (TR-2026-01) |
| Time a person needs from scratch | **16 hours** (three estimates: 15, 16, 16) |
| Left for a person after the AI | **53 minutes**, so 94.5% of a person's time is saved (three judges: 50 minutes, 53 minutes, 53 minutes) |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Deepa Franklin, Operations Superintendent, Talmadge Water District <deepa.franklin@talmadgewater.org>  
> **To:** Ashley Jordan, Information Security Analyst, Rice's Point Controls, Inc., Duluth, MN <ashley.jordan@ricespointcontrols.com>  
> **Cc:** Reggie Grant  
> **Date:** Friday, May 15, 2026, 8:12 AM  
> **Subject:** Write-up of the May 13 SCADA recovery drill, and SCP-07 Rev 3
>
> Ashley,
>
> We ran the SCADA recovery drill on Wednesday with Justin and Reggie. I need two Word documents from you by noon on Thursday, May 21:
>
> 1. **SCP-07 SCADA Recovery Procedure, Rev 3.** A full replacement for Rev 2, brought up to date with what we learned and what we agreed at the debrief. It takes effect June 1. Roy and Clyde will work from the printed copy, often at night and before your technician arrives, so their part has to stand on its own. Your technicians will use the restore part.
>
> 2. **Test record TR-2026-01** for the May 13 drill. Randy signs it and it goes in the packet for the May 28 Board meeting. The packet is public and the Board members are not technical people.
>
> Both need to follow our Policy 6.4, which says what each one has to contain. Leave the signature lines blank for Randy.
>
> Attached:
>
> - SCP-07 Rev 2 (Word)
> - Reggie's drill workbook: log, check sheet and people
> - Debrief notes from May 14
> - Policy 6.4
> - Asset and contact lists, checked on May 14
> - Network diagram
> - Backup job history, April 13 to May 13
>
> The hand operation steps and the operating points in Rev 2 are still right, apart from what came up at Well 4 and Ridge Booster.
>
> Thanks,
>
> Deepa Franklin  
> Operations Superintendent  
> Talmadge Water District  
> 218-555-0117

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Drill\_Debrief\_2026-05-14.docx](inputs/Drill_Debrief_2026-05-14.docx) · Word document, 38 KB
- [SCADA\_Recovery\_Drill\_2026-05-13.xlsx](inputs/SCADA_Recovery_Drill_2026-05-13.xlsx) · Excel workbook, 13 KB
- [SCP-07\_SCADA\_Recovery\_Procedure\_Rev2.docx](inputs/SCP-07_SCADA_Recovery_Procedure_Rev2.docx) · Word document, 40 KB
- [TWD\_Policy\_6.4\_Cybersecurity\_and\_Recovery.pdf](inputs/TWD_Policy_6.4_Cybersecurity_and_Recovery.pdf) · PDF, 5 KB
- [TWD\_SCADA\_Assets\_and\_Contacts\_2026-05.xlsx](inputs/TWD_SCADA_Assets_and_Contacts_2026-05.xlsx) · Excel workbook, 8 KB
- [TWD\_SCADA\_Network\_Diagram.png](inputs/TWD_SCADA_Network_Diagram.png) · picture, 158 KB
- [backup\_job\_history\_2026-04-13\_to\_2026-05-13.csv](inputs/backup_job_history_2026-04-13_to_2026-05-13.csv) · CSV table, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SCP-07\_SCADA\_Recovery\_Procedure\_Rev3.docx](output/SCP-07_SCADA_Recovery_Procedure_Rev3.docx) · Word document, 55 KB
- [TR-2026-01\_SCADA\_Recovery\_Drill\_Test\_Record.docx](output/TR-2026-01_SCADA_Recovery_Drill_Test_Record.docx) · Word document, 45 KB

SCP-07\_SCADA\_Recovery\_Procedure\_Rev3.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SCP-07_SCADA_Recovery_Procedure_Rev3.docx, page 1" width="300"></a>

TR-2026-01\_SCADA\_Recovery\_Drill\_Test\_Record.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="TR-2026-01_SCADA_Recovery_Drill_Test_Record.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Deepa,
>
> SCP-07 Rev 3 (13 pages) and test record TR-2026-01 (6 pages) are ready for your review. Randy's signature lines are blank in both. Only the test record goes in the Board packet; SCP-07 is nonpublic.
>
> **What the Board will read**
>
> Two of the seven recovery targets were missed, and the record says so plainly:
> - **Hand operation:** it took 66 minutes against a target of 60.
> - **Historian:** the backup we restored was 54 hours 25 minutes old, against a limit of 48 hours.
>
> SCADA was back in 5 hours 54 minutes against 8 hours, but Justin was already at the plant. Travel of up to 2 hours could use nearly all of that margin, and the record says that too. I worded some actions more generally than in the debrief notes because the packet is public.
>
> **Needed before Randy signs SCP-07**
>
> 1. **License key and admin passwords.** Policy 6.4 says the procedure must state where these are kept, and nothing you sent does. The spot is highlighted on page 7 for Justin to fill in.
> 2. **Opening the fire safe every morning.** The daily disk swap needs it open seven days a week, but only Abebe and Randy are listed as able to open it. Who covers weekends?
>
> **What I added or assumed, for you to confirm**
>
> - Operators pull the internet cable, which also cuts the VPN. Our technician turns the VPN off in the firewall on arrival.
> - Operators do not swap the backup disks during an incident. If they are unsure of the cause, they treat it as malware.
> - The technician collects the spare, disk and password from the District office on the way to the plant.
> - New server passwords also go in a sealed envelope in the fire safe.
> - While the spare is in service after an attack, Rice's Point backs it up daily to a clean disk.
> - Rice's Point reruns any failed backup the same day. One missed night can put the historian past 48 hours again.
>
> **Gaps still open**
>
> - **Only a day or two of offline history.** With two disks swapped daily, malware that goes unnoticed longer than that could be on both. I suggest a third disk, swapped weekly.
> - **Alarm text modem.** It stays connected during an attack, and the debrief did not cover it. Reggie and Justin should decide whether it gets unplugged too.
> - **Not yet practiced.** The hardware-failure restore from NAS-01 was not part of the drill. Justin, not the operators, did the unplugging, so please include that in the September repeat.
> - **April 30 backup failure.** The backup storage ran out of space. The next night worked, but nothing shows the cause was fixed.
> - **Spare server.** The log says its disks are "to be wiped," but no one is assigned and there is no date.
>
> Files are in output/:
> - SCP-07_SCADA_Recovery_Procedure_Rev3.docx
> - TR-2026-01_SCADA_Recovery_Drill_Test_Record.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 53 minutes | 4 | 1 |
| Without it | 35 minutes | 4 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **32 minutes**. The public drill report is accurate and ready to sign. The procedure is sound, but has a blank where the password location belongs, sends the plant's steps away with the field operator, and never alerts the General Manager.
  - Find out from the contractor's technician where the license key and the equipment passwords are kept, and replace the highlighted blank in the procedure with that location. (10 minutes)
  - Put the field operator's steps on their own page with the plant's phone number, leave the plant operator's steps at the plant, and correct the page references. (15 minutes)
  - Add a step telling the incident lead to phone the General Manager straight away when an attack is suspected, so the insurer and State deadlines are met. (4 minutes)
  - Tell the technician to collect the second recovery stick from the office safe along with the other items, so a faulty first stick does not mean another trip. (3 minutes)
- **35 minutes** (counts). The test record is ready to sign, and the procedure is accurate and well organized. But it has an unfilled placeholder the restore depends on, a field page the plant also needs, and no prompt to alert the General Manager.
  - Find out from the contractor's technician where the software license key and the server, switch and firewall passwords are kept, and replace the highlighted placeholder with that location. (15 minutes)
  - Give the field operator a separate sheet with the plant's phone number and the steps for returning wells and booster to automatic, leaving the plant operator's steps behind; correct page references. (15 minutes)
  - Add a step telling the incident lead to phone the General Manager at once in a suspected attack, so the insurer and State reports are made on time. (5 minutes)
- **38 minutes**. The public test record is accurate and ready to sign. The recovery procedure is sound, but it has an unfilled blank the restore depends on and a few gaps that could cost time in a real emergency.
  - Find out from the technician where the software license key and the server, switch and firewall passwords are kept, and replace the highlighted placeholder in the procedure. (15 minutes)
  - Put the field operator's steps on their own page with the plant's phone number, leave the plant operator's steps behind, and correct the page references. (15 minutes)
  - Add a step telling the incident lead to phone the General Manager at once in a suspected attack, so the insurer and State deadlines are met. (5 minutes)
  - Tell the technician to collect the second recovery stick from the office safe along with the backup disk and password. (3 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The field operator is told to take page 5 to the wells, but that page also holds the plant operator's steps for returning pumps to automatic. The plant loses those steps, and the page gives no number for the calls it orders. The field sheet should stand alone. *(layout or craft)*
2. In a suspected attack the General Manager must call the insurer that day and report to the State within 72 hours. No step tells anyone to alert him; he is phoned only if others do not answer. A direct call to him is needed. *(missing)*
3. The procedure does not say where the software license key and the server, switch and firewall passwords are kept. A highlighted note says this will be filled in before signature. District policy requires the location, and the technician cannot finish the restore without these items. *(missing)*
4. If the first recovery stick fails at the treatment plant, the technician is told to try the second copy. That copy is in the safe at the District office, and the collection step never says to bring it, so a failure means another trip. *(reasoning or advice)*

The verdict: The public test record is accurate and safe to publish, and the new procedure captures the drill's lessons well. Before signing, the procedure needs the password location filled in, a separate field sheet, a call alerting the General Manager, and the second recovery stick collected.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | about the same | better |
| Judgment | about the same | better | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Correct drill results in a plain, public-safe Board record, plus a procedure that takes operators straight to short, numbered steps they can follow at night. | Turns a messy drill log into clear night-time operator steps and an honest, plain public record whose times and backup counts match the source files. | Reports both missed targets honestly with correct figures, keeps sensitive details out of the public record, and gives operators clear, numbered night-time steps. |
| What holds it back | The procedure has handoff gaps: nobody is told to alert the General Manager, the field page is shared, and one storage location is blank. | Some hand-offs fail in use: the field page carries off plant steps, nobody is told to alert the General Manager, and the license key location is blank. | The field operator's take-away page also holds plant steps and lacks the plant's number, and no step alerts the General Manager to a suspected attack. |
| Why this grade | Both documents follow the policy almost point by point, the figures match the drill log, and the missed targets are stated openly. The gaps are real but take minutes to fix, and most professionals would leave more. | Both documents follow the policy almost item by item, the figures check out, and the public record gives no secrets away. The gaps are real but need only short edits, and most professionals would leave more. | Both documents follow the policy closely, match the drill records and suit their readers. The gaps are real but fixable in a short edit, and the missing password location is openly flagged. Most professionals would leave more wrong. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **50 minutes**. The Board record is sound and usable. The recovery procedure is accurate and clear, but it has a blank where policy requires an entry, and a few instructions would leave staff stuck or backups out of date.
  - Get from Justin where the software license key and administrator passwords are kept, and fill in the highlighted blank on page 7 of the procedure. (10 minutes)
  - Add the backup storage login to the hardware-failure restore steps, saying where it is kept and allowing for the separate login due June 30. (10 minutes)
  - Move the return-to-automatic steps off page 5, so the plant operator keeps them when the field operator drives away, then recheck page references. (10 minutes)
  - Change the restart rule so that, after a plain hardware failure, daily backup disk swaps resume once the spare server is running and backing up. (10 minutes)
  - Settle who opens the fire safe on weekends for the daily disk swap, and name them in the procedure. (10 minutes)
- **53 minutes** (counts). The Board record is sound and can go out. The recovery procedure is accurate and well organized, but it has a blank for where passwords are kept, and a few steps could trip up staff in a real outage.
  - Get from Justin where the license key, admin passwords and network backup storage login are kept, and write those locations into the procedure in place of the highlighted blank. (15 minutes)
  - Move the plant operator's steps for returning pumps to automatic and fluoride back on to a page that stays at the plant, then correct the page references. (15 minutes)
  - Change the procedure so that, after a plain hardware failure, daily backup disk swaps restart once the spare server is running and its backups succeed. (10 minutes)
  - Settle who opens the fire safe on weekends for the daily disk swap, and name them in the backup steps. (10 minutes)
  - Tell the technician to collect the second recovery stick from the fire safe along with the spare server, disk and password. (3 minutes)
- **53 minutes**. The Board record is usable as it stands. The recovery procedure is sound and clear, but it has a blank the policy requires filled, and a few steps would leave staff without instructions, logins or fresh backups.
  - Get from Justin where the license key, admin passwords and network backup storage login are kept, and fill in the highlighted blank on page 7. (15 minutes)
  - Move the steps for returning pumps to automatic and restarting fluoride off the page the field operator takes away, then correct the page references. (15 minutes)
  - After a plain hardware failure, tell operators to restart the daily backup disk swap once the spare server is running and backing up properly. (10 minutes)
  - Decide who opens the fire safe on weekends and when Abebe and Randy are away, and write it into the daily disk swap steps. (10 minutes)
  - Tell the technician to collect the second recovery stick from the District office safe along with the spare server, disk and password. (3 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The field operator is told to drive off with page 5, which also holds the plant operator's steps for returning pumps to automatic and turning fluoride back on. Those steps should be on a page that stays at the plant. *(layout or craft)*
2. After a plain hardware failure, the daily swap of offline backup disks stays stopped until the repaired server is back, possibly weeks later. It should restart once the spare server is running, or the safe copy will go out of date. *(reasoning or advice)*
3. The hardware-failure restore needs the technician to open the network backup storage, but the procedure never mentions its login or where that is kept. District policy requires the location, and a separate login is due by June 30. *(missing)*
4. The technician is told at the plant to try the second recovery stick if the first fails, but the collection step never says to bring it from the District office safe. A failure could mean another round trip of about half an hour. *(missing)*

Slips that would do no harm:

1. The Board summary says the readings came back with a 54-hour gap. That figure is the backup's age when the loss was declared. The actual gap in the restored history was about 59 hours; the missed-limit result still stands. *(fact or figure)*

The verdict: Both documents are accurate, complete against the policy and clear, and the test record is safe to publish. The recovery procedure needs a few fixes first: the plant operator loses a needed page, and the hardware-failure route has gaps in backups and logins.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Operators get a stand-alone night-time section, and the Board gets a plain, honest public record that states both missed targets without exposing security details. | Operators get a short, self-contained hand-operation section, and the Board gets an honest, plain-language record that keeps security details out. | Operators get a short, numbered emergency section that stands alone, and the Board gets an honest, plain-language record with no sensitive details. |
| What holds it back | The hardware-failure route is less worked out: no backup storage login location, and daily disk swaps stay stopped until the repaired server returns. | The hardware-failure path has gaps: no backup storage login location, and offline disk swaps stay stopped until the original server returns. | Some working details fail in use, such as the plant's return-to-automatic steps sitting on the page the field operator drives away with. |
| Why this grade | Both documents cover what the policy requires, match the drill log and suit their readers. The confirmed faults need small edits before signing. Most professionals would leave more gaps and flag fewer open questions. | Both documents cover what the policy requires, the drill figures match the log, and missed targets are stated plainly. The remaining faults sit mostly in the less likely hardware-failure path and take a few line edits to fix. | Both documents meet the policy, match the drill records almost throughout and flag open questions before signing. The faults are real but quick to fix, and most professionals would leave more gaps across this many sources. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recovery times recalculated from the log (declared 08:40): hand operation 66 min, SCADA 5 h 54 min, alarm texting 6 h 17 min, historian 7 h 1 min. All match, and met/not met is right.
- Data loss recalculated from backup start times: image 2 d 7 h 10 min, historian 54 h 25 min. Both match.
- Backup jobs for April 13 to May 12 recounted by job: 95 runs, 90 success, 1 warning, 4 failed. Matches.
- All 14 acceptance checks, with times and retests, compared with the check sheet. All match.
- Timeline and minutes-lost figures compared with the log. All match.
- Contacts, addresses, switch ports, tags and the port-clearing command compared with the asset list, log and diagram. All match.
- The psi-to-feet table recalculated at 2.31 ft/psi less 88 ft. Correct.
- Operating points and hand steps compared with Rev 2 and the Well 4 and Ridge Booster findings. Correct.
- Policy 6.4.5 and 6.4.7 contents checked item by item. All present. The license key and admin password location is an openly flagged blank.
- Test record checked for addresses, product names, settings and storage places. No explicit disclosure found.
- All 19 page images viewed. Page references are right, with no clipping or overlap. Section 6 shares page 5 with section 5.
- Procedure walked through for malware, plain hardware failure and changeover. Gaps found in the printed page split, the disk swap restart, the second recovery stick and the NAS-01 login.

Inspector 2:

- Recovery times recalculated from the drill log: hand operation 66 min, SCADA 5 h 54 min, alarm texting 6 h 17 min, historian 7 h 1 min. All match, and met/not met is right.
- Data loss recalculated from the restore points: image 2 d 7 h 10 min, historian 54 h 25 min (limit 48 h). Both match.
- Backup history recounted for April 13 to May 12: 95 runs, 90 succeeded, 1 warning, 4 failed. Every job row matches.
- Telephone numbers, addresses, switch ports and equipment locations checked against the asset and contact lists and the network diagram. All match.
- The psi-to-feet table was recalculated with the 88 ft offset and agrees with the Rev 2 operating points and the drill readings.
- Operating points and hand operation steps compared with Rev 2. They are carried over correctly, with the Well 4 and Ridge Booster changes added.
- Debrief decisions and all 11 actions traced into both documents. Owners and due dates match.
- All 14 acceptance checks, with results and times, compared with the workbook. All match.
- Policy 6.4.5 and 6.4.7 contents lists checked. All items are present. The one blank (where the license key and admin passwords are kept) is highlighted and disclosed in the message.
- Public test record searched for addresses, product names, versions, port settings and storage places. None are stated outright.
- All 19 page images viewed. Nothing is cut off or overlapping, and the page references (3, 5, 6, 7, 11) are right.
- Step 3.7 (take page 5 to the field) walked through against what the plant operator needs later. The plant operator's return-to-AUTO steps leave with that page.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Hand operation: 66 minutes (declared 08:40, last pump site under local control 09:46) against a 60-minute objective. Not met, by 6 minutes. The 10-minute wait for the Ridge Booster key (09:33 to 09:43) and the 5-minute Well 4 drive problem (09:19 to 09:24) account for the miss.
   - The work **agrees**
2. Other recovery times, all met: monitoring and control 5 h 54 min (accepted 14:34, objective 8 h); alarm texting 6 h 17 min (accepted 14:57, objective 8 h); historian 7 h 01 min (accepted 15:41, objective 24 h).
   - The work **agrees**
3. Data loss, start of restored backup to 08:40 on 05/13: server image of 05/11 01:30 = 55 h 10 min, met against 7 days. Historian backup of 05/11 02:15 = 54 h 25 min, not met against 48 h, over by 6 h 25 min. Cause: offline copy made only on Mondays. Daily swap fixes it (worst case about 29 h).
   - The work **agrees**
4. Acceptance checks: 14 in all, 11 passed first time, 3 passed on retest (check 2 switch port, check 5 license, check 12 alarm text). All 14 passed in the end.
   - The work **agrees**
5. Backup jobs for the 30 days 04/13 to 05/12 (leaving out the three 05/13 runs): gateway 30 runs, 29 success, 1 failed; server image 30 runs, 28 success, 1 warning, 1 failed; historian 30 runs, 28 success, 2 failed; offline copy 5 of 5. Total 95 runs: 90 success, 1 warning, 4 failed. Failures were 04/19 (all three nightly jobs, power outage) and 04/30 (historian, disk space).
   - The work **agrees**
6. Rev 3 corrects stale facts in Rev 2: first outside call is the Rice's Point 24-hour line 218-555-0190, not D. Coleman; server address 10.40.10.11/24, gateway 10.40.10.1 (was 192.168.1.10); NAS-01 at 10.40.30.20 (was 192.168.1.20); Clyde Adams 218-555-0168; recovery stick inside the spare and in the fire safe, not the desk drawer; password envelope in the fire safe.
   - The work **agrees**
7. Rev 3 carries the debrief decisions: for malware, unplug but leave SRV1 powered on, unplug HMI-01, internet line and NAS-01, and restore only from the fire safe disk; for plain hardware failure, restore from NAS-01. Adds write blocker and integrity check, bench malware scan, password change before connecting, port 5 fallback command, license activation, HMI-01 scan, Well 4 LOC/52 Hz/Start and REM before AUTO, Ridge Booster key, the 14 checks, return to the rebuilt SRV1, daily disk swap by 07:30, and insurer same-day and State 72-hour reporting by the General Manager.
   - The work **agrees**
8. TR-2026-01 is fit for a public packet under Policy 6.4.7: no addresses, product names or versions, switch or firewall settings, or places where passwords and backup disks are kept, including in the corrective actions. All 11 debrief actions appear with owner and due date. SCP-07 Rev 3 is marked nonpublic under Minn. Stat. 13.37 on every page.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
