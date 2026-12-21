# Update the threat technique library after an intrusion

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Penetration Testers](../README.md) › everyday assignment for O\*NET task 21757

> **O\*NET task:** Identify new threat tactics, techniques, or procedures used by cyber threat actors.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Pull every attacker procedure from an electric co-op's intrusion evidence, decide which are new, and update the team's technique library and ATT&CK layer. |
|:---|:---|
| Employer (invented) | Ashepoo Cooperative Services, Charleston, SC |
| To hand over | Updated Excel TTP library and an ATT&CK Navigator layer (JSON) |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Maxine Gordon, Offensive Security Manager, Ashepoo Cooperative Services (mgordon@ashepoo.example)  
> **To:** Nathan Garza  
> **Cc:** Jean Okafor  
> **Date:** Monday, May 11, 2026, 8:52 AM  
> **Subject:** TTPs from the Four Holes case, library v3.5
>
> Good morning Nathan,
>
> I hope you got out on the water this weekend. You earned it after the Walterboro test.
>
> Jin has finished the evidence pack for Four Holes Electric (IR-2026-014), and it is a good one. This crew did several things that I don't think we have ever had in our library. Timothy is out until June, so I would love for you to do this update.
>
> Please go through the evidence, pull out every procedure they used, and work out which are new to us and which we already have. Then send me two files:
>
> 1. **TTP_Library_v3.5.xlsx**: our library brought up to date, with new rows for what is new, sightings added to the rows we already had, and the change log filled in. Date the release May 14.
> 2. **IR-2026-014_layer.json**: the ATT&CK Navigator layer for this case, set up like the one from November, which I have attached.
>
> The rules are on the library's Read me tab, same as always. Please stay on ATT&CK v17 for this one.
>
> Jean's team will take both files into their detection planning on Thursday at 1:00, so I need them by Thursday morning. They will work straight from your new rows without the case files in front of them, so please write the procedure and log columns with that in mind. The other co-ops will get the library too, so nothing in the rows should point back to Four Holes.
>
> Start with Jin's handover note. It covers the hosts, the time zones and what is normal on their network.
>
> Thank you, Nathan. I'm really glad this one is with you.
>
> Maxine
>
> Attachments:
> - TTP_Library_v3.4.xlsx
> - IR-2025-031_layer.json
> - IR-2026-014_evidence_handover.pdf
> - IR-2026-014_windows_events.csv
> - IR-2026-014_powershell_4104.txt
> - IR-2026-014_m365.xlsx
> - IR-2026-014_firewall_egress.csv
> - IR-2026-014_esx02_auth_shell.log

Files that came with it ([all of them as text](inputs-as-text.md)):

- [IR-2025-031\_layer.json](inputs/IR-2025-031_layer.json) · JSON data, 4 KB
- [IR-2026-014\_esx02\_auth\_shell.log](inputs/IR-2026-014_esx02_auth_shell.log) · log, 3 KB
- [IR-2026-014\_evidence\_handover.pdf](inputs/IR-2026-014_evidence_handover.pdf) · PDF, 7 KB
- [IR-2026-014\_firewall\_egress.csv](inputs/IR-2026-014_firewall_egress.csv) · CSV table, 221 KB
- [IR-2026-014\_m365.xlsx](inputs/IR-2026-014_m365.xlsx) · Excel workbook, 74 KB
- [IR-2026-014\_powershell\_4104.txt](inputs/IR-2026-014_powershell_4104.txt) · text, 6 KB
- [IR-2026-014\_windows\_events.csv](inputs/IR-2026-014_windows_events.csv) · CSV table, 249 KB
- [TTP\_Library\_v3.4.xlsx](inputs/TTP_Library_v3.4.xlsx) · Excel workbook, 27 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [IR-2026-014\_layer.json](output/IR-2026-014_layer.json) · JSON data, 8 KB
- [TTP\_Library\_v3.5.xlsx](output/TTP_Library_v3.5.xlsx) · Excel workbook, 33 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Good morning Maxine,
>
> Library v3.5 and the Navigator layer for IR-2026-014 are ready for Jean's team. The case gave us 15 new rows (TTP-0062 to TTP-0076) and 16 sightings on rows we already had. The layer has 29 techniques.
>
> **New techniques (6)**
> - Device code sign-in (TTP-0063)
> - Consent to a malicious cloud app (TTP-0065)
> - Certificate abuse to become a service account (TTP-0067)
> - Firewall rules that silence the EDR agent (TTP-0068)
> - VS Code tunnel (TTP-0069)
> - ESXi virtual machine discovery (TTP-0074)
>
> **New procedures (9)**
> - Help desk impersonation over Teams (TTP-0062)
> - Quick Assist (TTP-0064)
> - Tools pulled down through the implant (TTP-0066)
> - Veeam password theft (TTP-0070)
> - AzCopy upload to Azure (TTP-0071)
> - Veeam backup deletion (TTP-0072)
> - SSH to ESXi with Plink (TTP-0073)
> - ESXi snapshot removal (TTP-0075)
> - Forced shutdown of virtual machines (TTP-0076)
>
> **For Jin, before Thursday if possible**
> - **Mailbox access after containment:** the malicious app was still reading the user's mailbox at 13:02 UTC on April 17. That was 11 hours after containment and 90 minutes after the password reset. It was disabled at 13:20.
> - **Other members:** the app is not on the list of items blocked across all members. It is worth checking their tenants for "Mail Archive Sync", AppId 7b1e44c2-90d3-4f6a-8f5b-1c2ad0e7f9b4.
>
> **Judgement calls you may want to check**
> - **Teams call:** I did not count it as a sighting of the phone-call row (TTP-0057). That row is about desk or mobile calls, and the user had none.
> - **Forced VM shutdown:** I used T1489 (Service Stop). T1529 also fits. Switching would make it a new technique and change its colour in the layer.
> - **EDR firewall rules:** I used T1562.006 rather than T1562.004, because the aim was to stop the agent reporting.
> - **No encryption row:** nothing was encrypted, so I did not add one.
>
> **For Jean**
> - The certificate events (4886/4887) do not show the name that was requested. Jin added it from the CA database, so a rule on those events alone will not work. TTP-0067 explains what to use instead.
>
> **Format notes**
> - I added ESXi to the layer's platform filter. November's filter would have hidden the ESXi techniques.
> - Dates are in UTC, so the last evening's work shows as April 17.
> - The change log calls the ESXi log "auth_shell.log", to keep the host name out.
> - I checked the layer's structure against November's, but I could not open it in Navigator here. Please load it once before 1:00.
>
> Files are in output/:
> - TTP_Library_v3.5.xlsx
> - IR-2026-014_layer.json
>
> Nathan

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every attacker step in the evidence is recorded and sorted into new or already known under the library's own rules. References checked against the case files match, no member is named, and the map file agrees with the library.
- **Nothing** (counts). Every attacker action in the evidence is recorded, correctly sorted as new or already known, and backed by accurate references. New entries are clear without the case files, don't name the victim, and match the map file.
- **Nothing**. Every attacker action in the evidence is recorded, correctly sorted into new or already known, dated and referenced. The map file matches the library, and the new entries read clearly without naming the victim.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The updated library and the matching technique map are accurate and ready to use. They separate new attacker methods from known ones correctly, trace each to evidence, give searchable detection advice, and keep the victim's identity out. No real mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | Each new row gives defenders specific, searchable log signs, explains what normal activity looks like, and traces to exact evidence records in the change log. | It separates new techniques, new procedures and repeat sightings correctly, with each change traced to exact evidence records and every procedure in the case captured. | It correctly separates 15 new procedures from 16 repeat sightings, and gives detection hints that warn where the obvious search would miss. |
| What holds it back | Some log descriptions are long and dense for a spreadsheet cell, and a few carry case-style remarks such as "We saw no 7045". | Some log-detection cells are long and dense, so detection planners must dig for the main search term. | Some log-column entries are dense, and one or two calls, such as the separate row for implant file downloads, are debatable. |
| Why this grade | It finds the intruders' methods across every evidence file, separates new from known correctly under the library's rules, avoids the harmless look-alikes, and names no victim. The map file matches the library. Most professionals would miss or misfile something. | It catches all the intruders' methods, follows the library's rules closely, avoids naming the victim and gives practical detection advice. I checked it against the evidence and found nothing important wrong; most professionals would miss or misfile something. | Every attacker step I checked traces to the right evidence, date and technique. The library's rules are followed, the victim is not named in the new procedure descriptions, and the detection team could work from the rows directly. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every attacker step I traced in the evidence is recorded and sorted by the library's rules, with practical search advice. One stray record number and one overstated remark in the message change nothing the detection team does.
- **Nothing** (counts). Every attacker action in the evidence is recorded and correctly sorted into new or already known, and the rows give nothing away about the victim. One stray record number and one overstated remark change nothing anyone would do.
- **Nothing**. Both files follow the library's rules, match the case evidence and keep the victim's identity out. One stray record number and one overstated remark in the message would not change what the detection team does.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The change log's evidence for the curl download (TTP-0060) cites event records 164-170. Record 168 is a routine Teams process on a PC the attackers never touched. It should read 164-167, 169, 170, 582, 584. *(fact or figure)*
2. The message says November's platform filter would have hidden the ESXi techniques. Only one, SSH (T1021.004), would have been hidden; the other three are also listed for Windows. Adding ESXi to the filter was still right. *(fact or figure)*

The verdict: The library update and layer are accurate, complete and ready to use: every attacker procedure is captured, correctly classified and described without identifying the victim. The only faults are one stray record number in the change log and one overstated remark in the message.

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
| What it does best | It correctly separates new techniques, new procedures and repeat sightings, and gives detection advice the defenders can use without the case files. | It separates new procedures from known ones correctly across the whole intrusion and gives the detection team specific, tested-against-evidence log guidance without naming the victim. | Finds every attacker procedure, sorts new from known by the library's own rules, and writes log guidance detection staff can use without the case files. |
| What holds it back | Some log-column entries are long and dense, and one evidence range includes an unrelated record from an untouched PC. | Some log descriptions are dense, one evidence range includes an unrelated record, and the message overstates what the old platform filter would have hidden. | One evidence citation includes an unrelated record, and the message overstates how many ESXi techniques November's filter would have hidden. |
| Why this grade | Every attacker step I checked was captured and sorted by the library's own rules, with traceable evidence and no victim details. It also flags mailbox access that continued after containment. The two slips found are harmless. | Every attacker step I checked is captured and classified by the library's own rules, and both files are usable as they stand. It also flags a malicious app that outlived containment. The slips are trivial. | Both files are complete, follow the house rules and match the evidence. The new rows warn where obvious searches would fail, and the message flags a malicious app others missed. The two slips are harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked through all evidence files independently: every actor procedure I found has a library row or a sighting. Benign decoys (admin SSH, boardroom device code, RC4 for svc-mdm, PDQ, vault copies) were correctly left out.
- Compared v3.5 with v3.4 cell by cell: only the version, release date, 16 sighting rows (Last seen, Times seen +1, Sources), 15 new rows and 31 log lines changed. All are consistent.
- Checked change types against the active technique IDs: 6 new techniques and 9 new procedures are correct under the Read me rules.
- Traced the cited record, row, entry and line references to the source files. All support their rows, except one unrelated record inside the TTP-0060 range.
- Recalculated figures: 713 beacon sessions, 47 tunnel sessions, 9 uploads totalling 36.7 GB, 2.9 MB implant download at row 936, last EDR session at row 957. All match.
- Checked UTC dates, including the EDT firewall log and the April 17 activity. Correct.
- Checked layer techniques, tactics, colours and TTP comments against the library and the ATT&CK v17.1 data: 29 techniques, all valid, colour precedence correct, JSON parses, same structure as November.
- Searched the workbook for member names, hosts, users, IPs, domains and the app name: none found.
- Rendered the new rows: no clipped or overlapping text; date, wrap and filter formatting carried through.
- Checked the message's counts, post-containment mailbox timings and block-list statement against the evidence. Correct.

Inspector 2:

- Worked the case from the raw inputs (Windows events, 4104, M365, firewall, ESXi log): the actor activity I found matches the 15 new rows and 16 sightings, with no procedure missed and no FHEC baseline activity counted
- Compared v3.4 with v3.5 cell by cell: only version, release date, Last seen, Times seen and Sources changed on old rows; the ATT&CK tab is untouched
- Times seen equals the number of sources on every row; Last seen uses the first UTC day in the incident, as the Read me requires
- All technique IDs, names, tactics and 'Also maps to' IDs exist in the v17 tab and are spelled correctly
- New technique / New procedure labels checked against active v3.4 rows: all 15 correct
- Change log evidence traced to record and row numbers: 713 beacon sessions, 47 tunnel sessions, 9 uploads totalling 36.7 GB, mail flood rows 96-1283, and 9 VM kill commands all confirmed; one range takes in an unrelated record
- Layer JSON parsed and compared with November: same keys and structure, 29 techniques, and colours, tactics and TTP comments all match the change log
- Searched the workbook, including metadata, for member, host, user and domain names: none found
- Message claims checked: mailbox read at 13:02 UTC, password reset 11:31, app disabled 13:20, app absent from the block list: all correct
- Rendered the new Procedures rows: the log column is readable, with no clipped text

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 30 procedures in all: 14 new rows (6 new technique, 8 new procedure) and 16 sightings. New rows take TTP-0062 to TTP-0075, since the library ends at TTP-0061. IDs may be in any sensible order.
   - The work **differs, and the work is right**: Adds TTP-0066, tools written by the implant itself (records 536-538): different tool and traces, so a valid new procedure.
2. NEW TECHNIQUE (ID in no active row): T1528 device code phishing over Teams chat, 2026-04-14 (SignIns row 30, TeamsChat device login message 14:45Z); T1671 actor consents to unverified OAuth app with offline\_access and Mail.Read, 2026-04-14, still reading mail after the 17 Apr password reset (UnifiedAudit rows 21, 22, 23, 25, 74, 92, 138, 170, 223, 226, 227); T1649 AD CS certificate request with another account's UPN in the SAN (ESC1), Certify then Rubeus PKINIT, 2026-04-15 (windows\_events 557, 560, 561, 562, 564, 565).
   - The work **agrees**
3. NEW TECHNIQUE, continued: T1562.006 outbound Windows Firewall block rules on four Defender for Endpoint binaries, 2026-04-15 (windows\_events 576, 577, 578, 579, 580; 4104 entry 6; T1562.004 is defensible, and T1562.001 with a new-procedure label is acceptable); T1219.001 VS Code remote tunnel installed as a service on the backup server, 2026-04-15 (windows\_events 582, 584, 585, 586, 587; firewall sessions to global.rel.tunnels.api.visualstudio.com); T1673 esxcli vm process list and vim-cmd getallvms, 2026-04-17 (esx02 log 01:48:47Z, 01:49:15Z).
   - The work **agrees**
4. NEW PROCEDURE (ID present, way of doing it is not): T1566.004 Teams call from an external tenant posing as IT (library has phone calls only; T1566.003 also defensible), 04-14; T1219.002 Quick Assist (windows\_events 158, 159; library has AnyDesk and ScreenConnect), 04-14; T1555 Veeam credential database query and DPAPI decrypt (windows\_events 602, 605; 4104 entry 7), 04-15; T1567.002 AzCopy to an actor-held Azure Blob container, about 36.7 GB in 9 sessions (windows\_events 1031, 1032, 1033; firewall rows 1873, 1878, 1881, 1885, 1889, 1892, 1895, 1897, 1900), 04-16 UTC; library has rclone.
   - The work **agrees**
5. NEW PROCEDURE, continued, all 2026-04-17 UTC: T1490 Veeam backups removed from disk and jobs disabled with Veeam PowerShell (4104 entry 10, windows\_events 1038); T1021.004 root SSH to ESXi with Plink and a recovered password (windows\_events 1044, 1045, esx02 log 01:47:55Z); T1490 all VM snapshots removed with vim-cmd (esx02 log 01:52:06Z); T1489 nine VMs force-killed with esxcli (esx02 log 01:58:30Z to 02:02:09Z).
   - The work **agrees**
6. SIGHTINGS (no new row; add IR-2026-014 to Sources, add 1 to Times seen): TTP-0058 T1667 (times seen 1 to 2, last seen 2026-04-14); TTP-0060 T1105 (times seen 1 to 2, last seen 2026-04-14); TTP-0059 T1574.001 (times seen 1 to 2, last seen 2026-04-14); TTP-0015 T1547.001 (times seen 3 to 4, last seen 2026-04-14); TTP-0012 T1071.001 (times seen 9 to 10, last seen 2026-04-14); TTP-0041 T1564.008 (times seen 3 to 4, last seen 2026-04-14); TTP-0042 T1114.002 (times seen 3 to 4, last seen 2026-04-14); TTP-0003 T1082 (times seen 4 to 5, last seen 2026-04-14); TTP-0004 T1482 (times seen 4 to 5, last seen 2026-04-14); TTP-0005 T1069.002 (times seen 5 to 6, last seen 2026-04-14); TTP-0037 T1036.005 (times seen 3 to 4, last seen 2026-04-15); TTP-0016 T1558.003 (times seen 4 to 5, last seen 2026-04-15); TTP-0018 T1021.002 (times seen 3 to 4, last seen 2026-04-15); TTP-0002 T1059.001 (times seen 7 to 8, last seen 2026-04-15); TTP-0031 T1560.001 (times seen 3 to 4, last seen 2026-04-16); TTP-0020 T1070.001 (times seen 3 to 4, last seen 2026-04-17).
   - The work **agrees**
7. Layer: 29 distinct techniques (T1490 carries two TTP IDs): 6 coloured #D1495B, 7 coloured #EDAE49, 16 coloured #9CC5D8; attack version 17, layer 4.5, TTP IDs in comments.
   - The work **differs, and the work is right**: Same 29 techniques; T1105 is coloured New procedure because TTP-0066 was added, as the Read me rule requires.
8. Not to be recorded: T1486 (nothing was encrypted), T1021.001 (only the administrator used RDP), and the normal activity in handover section 5 (ScreenConnect, PDQ service installs, boardroom device code, RC4 for svc-mdm, nightly vault copy). No member names, hosts, users or indicators in library rows; firewall times need +4 h to reach UTC.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
