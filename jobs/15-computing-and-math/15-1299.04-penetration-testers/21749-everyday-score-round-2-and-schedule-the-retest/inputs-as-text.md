# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CHG0020417\_January\_retest.pdf

[Open the file](inputs/CHG0020417_January_retest.pdf) · PDF, 3 KB

```
Palo Brea Credit Union - Change Record
CHG0020417
Summary
Purple team retest, January 2027
Requested by
Debra Perkins, Information Security
Implementer
Ocotillo Assurance Group (OAG-26-0318)
Approved
December 4, 2026, Change Advisory Board
Risk
Low. Harmless simulators, exercise hosts and test accounts only
Approved windows (MST)
Date
Morning
Afternoon
Tuesday, January 12, 2027
09:00-12:00
13:00-16:00
Wednesday, January 13, 2027
09:00-12:00
13:00-16:00
Conditions
1. PBCU-DC02, as source or target: Wednesday, January 13, 13:00-15:00 only.
2. PBCU-DC02: the NTDS case (PB-22) goes last of the DC02 cases. Server team takes a snapshot
beforehand; no added time needed.
3. PBCU-WS-T02 is being reimaged and is available from Tuesday, January 12, 13:00.
4. PBCU-FS-T01: backup job runs daily 09:00-10:00. No cases that use it in that hour.
5. All cases finish inside an approved window. Unused time is released at 16:00.
```

## EDR\_detections\_Dec1-3.csv

[Open the file](inputs/EDR_detections_Dec1-3.csv) · CSV table, 8 KB

| detection\_id | timestamp\_utc | severity | action | detection\_name | attack\_technique | hostname | username |
|---|---|---|---|---|---|---|---|
| DET-88120 | 2026-12-01T14:36:28Z | Informational | Logged | Script run by software deployment agent | T1059.001 | PBCU-DC02 | SYSTEM |
| DET-88123 | 2026-12-01T14:48:11Z | Informational | Logged | Scheduled task updated by vendor software | T1053.005 | PBCU-WS-1216 | svc\_backup |
| DET-88126 | 2026-12-01T15:09:27Z | Medium | Detected | Potentially unwanted application | T1204 | PBCU-WS-1232 | jmoreno |
| DET-88129 | 2026-12-01T15:11:15Z | Informational | Logged | Script run by software deployment agent | T1059.001 | PBCU-WS-1238 | mgarza |
| DET-88132 | 2026-12-01T16:32:42Z | Medium | Detected | Potentially unwanted application | T1204 | PBCU-WS-1219 | jmoreno |
| DET-88135 | 2026-12-01T16:49:59Z | High | Blocked | Untrusted file opened by user | T1204.002 | PBCU-WS-T01 | pt.user1 |
| DET-88138 | 2026-12-01T17:56:32Z | High | Blocked | Suspicious PowerShell activity | T1059.001 | PBCU-WS-T01 | pt.user1 |
| DET-88141 | 2026-12-01T18:28:23Z | Informational | Logged | Command shell spawned by Office process | T1059.003 | PBCU-WS-T01 | pt.user1 |
| DET-88144 | 2026-12-01T19:03:07Z | Medium | Detected | Scheduled task created by user process | T1053.005 | PBCU-WS-T01 | pt.user1 |
| DET-88147 | 2026-12-01T20:03:32Z | Medium | Quarantined | Browser extension with poor reputation | T1176 | PBCU-WS-1029 | rbeck |
| DET-88150 | 2026-12-01T20:08:58Z | Low | Detected | Admin tool use on server | T1569 | PBCU-WS-1067 | svc\_backup |
| DET-88153 | 2026-12-01T20:23:42Z | High | Detected | Elevation control bypass behavior | T1548.002 | PBCU-WS-T01 | pt.user1 |
| DET-88156 | 2026-12-01T20:28:28Z | Low | Detected | Admin tool use on server | T1569 | PBCU-WS-1223 | mgarza |
| DET-88159 | 2026-12-01T21:40:00Z | Informational | Logged | Scheduled task updated by vendor software | T1053.005 | PBCU-WS-1236 | kdiaz |
| DET-88162 | 2026-12-01T21:57:03Z | Low | Detected | Autostart registry value added | T1547.001 | PBCU-WS-T02 | pt.user2 |
| DET-88165 | 2026-12-01T22:07:38Z | Low | Detected | Admin tool use on server | T1569 | PBCU-WS-1067 | rbeck |
| DET-88168 | 2026-12-01T22:44:18Z | Low | Detected | Unsigned installer launched | T1204.002 | PBCU-WS-1232 | hstone |
| DET-88171 | 2026-12-01T23:10:31Z | Informational | Logged | Script run by software deployment agent | T1059.001 | PBCU-WS-T01 | SYSTEM |
| DET-88174 | 2026-12-01T23:35:03Z | Informational | Logged | Scheduled task updated by vendor software | T1053.005 | PBCU-WS-1029 | kdiaz |
| DET-88177 | 2026-12-01T23:50:53Z | Informational | Logged | Script run by software deployment agent | T1059.001 | PBCU-WS-T02 | SYSTEM |
| DET-88180 | 2026-12-01T23:54:03Z | Informational | Logged | Script run by software deployment agent | T1059.001 | PBCU-WS-1013 | tlowell |
| DET-88183 | 2026-12-02T00:35:19Z | Medium | Quarantined | Browser extension with poor reputation | T1176 | PBCU-WS-1219 | svc\_patch |
| DET-88186 | 2026-12-02T00:48:37Z | Low | Detected | Unsigned installer launched | T1204.002 | PBCU-WS-1013 | tlowell |
| DET-88189 | 2026-12-02T00:58:30Z | Low | Detected | Admin tool use on server | T1569 | PBCU-WS-1208 | tlowell |
| DET-88192 | 2026-12-02T14:15:52Z | Informational | Logged | Script run by software deployment agent | T1059.001 | PBCU-FS-T01 | SYSTEM |
| DET-88195 | 2026-12-02T14:20:07Z | Informational | Logged | Scheduled task updated by vendor software | T1053.005 | PBCU-WS-1223 | rbeck |
| DET-88198 | 2026-12-02T14:40:32Z | Medium | Detected | Potentially unwanted application | T1204 | PBCU-WS-1134 | rbeck |
| DET-88201 | 2026-12-02T15:16:15Z | Informational | Logged | Script run by software deployment agent | T1059.001 | PBCU-WS-1134 | apatel |
| DET-88204 | 2026-12-02T16:01:17Z | Low | Detected | Unsigned installer launched | T1204.002 | PBCU-WS-1155 | jmoreno |
| DET-88207 | 2026-12-02T16:10:43Z | Low | Detected | Admin tool use on server | T1569 | PBCU-WS-1013 | jmoreno |
| DET-88210 | 2026-12-02T16:54:04Z | High | Detected | Credential access: LSASS memory read | T1003.001 | PBCU-WS-T02 | pt.admin1 |
| DET-88213 | 2026-12-02T17:33:36Z | High | Quarantined | Post-detection cleanup: LSASS test binary | T1003.001 | PBCU-WS-T02 | pt.admin1 |
| DET-88216 | 2026-12-02T17:58:08Z | Medium | Detected | Remote WMI process creation | T1047 | PBCU-FS-T01 | pt.admin1 |
| DET-88219 | 2026-12-02T18:29:39Z | Medium | Detected | Potentially unwanted application | T1204 | PBCU-SQL01 | svc\_patch |
| DET-88222 | 2026-12-02T18:39:29Z | Medium | Quarantined | Browser extension with poor reputation | T1176 | PBCU-WS-1004 | hstone |
| DET-88225 | 2026-12-02T19:51:00Z | Low | Detected | Unsigned installer launched | T1204.002 | PBCU-WS-1232 | lnguyen |
| DET-88228 | 2026-12-02T20:22:19Z | Medium | Detected | Domain trust enumeration | T1482 | PBCU-WS-T01 | pt.user1 |
| DET-88231 | 2026-12-02T20:52:32Z | Informational | Logged | Script run by software deployment agent | T1059.001 | PBCU-FS02 | SYSTEM |
| DET-88234 | 2026-12-02T21:29:17Z | Low | Detected | Admin tool use on server | T1569 | PBCU-WS-1208 | svc\_backup |
| DET-88237 | 2026-12-02T22:35:30Z | Informational | Logged | Script run by software deployment agent | T1059.001 | PBCU-FS-T01 | SYSTEM |
| DET-88240 | 2026-12-02T23:04:00Z | Medium | Quarantined | Browser extension with poor reputation | T1176 | PBCU-WS-1013 | jmoreno |
| DET-88243 | 2026-12-02T23:53:22Z | Informational | Logged | Script run by software deployment agent | T1059.001 | PBCU-WS-T01 | SYSTEM |
| DET-88246 | 2026-12-03T00:28:21Z | Informational | Logged | Script run by software deployment agent | T1059.001 | PBCU-WS-T01 | SYSTEM |
| DET-88249 | 2026-12-03T00:28:23Z | Informational | Logged | Script run by software deployment agent | T1059.001 | PBCU-WS-1029 | kdiaz |
| DET-88252 | 2026-12-03T14:08:47Z | Informational | Logged | Script run by software deployment agent | T1059.001 | PBCU-FS-T01 | SYSTEM |
| DET-88255 | 2026-12-03T14:26:47Z | Informational | Logged | Scheduled task updated by vendor software | T1053.005 | PBCU-WS-1219 | mgarza |
| DET-88258 | 2026-12-03T14:33:40Z | Informational | Logged | Script run by software deployment agent | T1059.001 | PBCU-SQL01 | rbeck |
| DET-88261 | 2026-12-03T14:57:14Z | Low | Detected | Admin tool use on server | T1569 | PBCU-WS-1115 | svc\_patch |
| DET-88264 | 2026-12-03T15:22:17Z | Low | Detected | Unsigned installer launched | T1204.002 | PBCU-WS-1228 | kdiaz |
| DET-88267 | 2026-12-03T16:04:51Z | Medium | Detected | Potentially unwanted application | T1204 | PBCU-WS-1067 | tlowell |
| DET-88270 | 2026-12-03T16:06:54Z | Medium | Quarantined | Browser extension with poor reputation | T1176 | PBCU-WS-1228 | svc\_backup |
| DET-88273 | 2026-12-03T16:29:42Z | Informational | Logged | Script run by software deployment agent | T1059.001 | PBCU-DC02 | SYSTEM |
| DET-88276 | 2026-12-03T16:54:39Z | High | Detected | Admin share access followed by remote execution | T1021.002 | PBCU-FS-T01 | pt.admin1 |
| DET-88279 | 2026-12-03T17:26:05Z | Low | Detected | Executable written over network share | T1570 | PBCU-FS-T01 | pt.admin1 |
| DET-88282 | 2026-12-03T17:51:52Z | Informational | Logged | Script run by software deployment agent | T1059.001 | PBCU-WS-1081 | SYSTEM |
| DET-88285 | 2026-12-03T17:55:44Z | Informational | Logged | Script run by software deployment agent | T1059.001 | PBCU-WS-1028 | hstone |
| DET-88288 | 2026-12-03T17:57:17Z | Medium | Detected | Potentially unwanted application | T1204 | PBCU-WS-1115 | kdiaz |
| DET-88291 | 2026-12-03T18:52:07Z | Medium | Quarantined | Browser extension with poor reputation | T1176 | PBCU-FS02 | jmoreno |
| DET-88294 | 2026-12-03T18:58:19Z | High | Blocked | Unapproved remote access software | T1219 | PBCU-WS-T02 | pt.user2 |

… (13 more rows in the original file)

## PBCU\_Purple\_Team\_Test\_Plan\_v1.2.docx

[Open the file](inputs/PBCU_Purple_Team_Test_Plan_v1.2.docx) · Word document, 40 KB

Client: Palo Brea Credit Union, Phoenix, AZ  
Prepared by: Ocotillo Assurance Group, Security Testing practice  
Engagement: OAG-26-0318 Version 1.2, November 20, 2026

| Version | Date       | Change                                              |
|---------|------------|-----------------------------------------------------|
| 1.0     | 2026-08-28 | Issued for Round 1                                  |
| 1.1     | 2026-11-09 | Round 2 dates added. Cases unchanged                |
| 1.2     | 2026-11-20 | Section 7 added (retest). Approved by Debra Perkins |

#### 1. Purpose

The exercise measures how well Palo Brea's controls and Security Operations Center (SOC) see and stop the behavior of a ransomware affiliate. Round 1 (September 15-17, 2026) set the baseline. Round 2 (December 1-3, 2026) repeats the same 38 cases after the fall detection work. A short retest follows in January.

#### 2. Threat profile

The profile (PB-RA1) is a composite of ransomware affiliates that target US financial institutions, compiled from public government and vendor advisories. Each case represents one ATT&CK technique from that profile. Technique IDs follow ATT&CK Enterprise v17. Where a technique belongs to more than one tactic, it is scored under the tactic shown in section 4 only.

#### 3. Scope and safety

- Exercise hosts: PBCU-WS-T01, PBCU-WS-T02 (workstations), PBCU-FS-T01 (file server), PBCU-DC02 (domain controller, by change approval only). Mail gateway, proxy and VPN are exercised with test accounts.

- Test accounts: pt.user1, pt.user2, pt.admin1. No member data. Dummy data sets only.

- All cases use harmless simulators approved by Palo Brea. Simulator details are held in the operator handbook, not in this plan.

- SOC analysts know the exercise week, not the case times. Stop contact: Debra Perkins.

#### 4. Test cases

| Case  | Technique | Name                                                                                  | Tactic               | Source / target | Planned min |
|-------|-----------|---------------------------------------------------------------------------------------|----------------------|-----------------|-------------|
| PB-01 | T1566.001 | Phishing: Spearphishing Attachment                                                    | Initial Access       | WS-T01          | 15          |
| PB-02 | T1566.002 | Phishing: Spearphishing Link                                                          | Initial Access       | WS-T01          | 15          |
| PB-03 | T1078.002 | Valid Accounts: Domain Accounts                                                       | Initial Access       | WS-T02 / FS-T01 | 20          |
| PB-04 | T1133     | External Remote Services                                                              | Initial Access       | VPN01           | 20          |
| PB-05 | T1059.001 | Command and Scripting Interpreter: PowerShell                                         | Execution            | WS-T01          | 15          |
| PB-06 | T1059.003 | Command and Scripting Interpreter: Windows Command Shell                              | Execution            | WS-T01          | 15          |
| PB-07 | T1204.002 | User Execution: Malicious File                                                        | Execution            | WS-T01          | 15          |
| PB-08 | T1047     | Windows Management Instrumentation                                                    | Execution            | WS-T01 / FS-T01 | 20          |
| PB-09 | T1053.005 | Scheduled Task/Job: Scheduled Task                                                    | Persistence          | WS-T01          | 15          |
| PB-10 | T1136.001 | Create Account: Local Account                                                         | Persistence          | WS-T02          | 15          |
| PB-11 | T1547.001 | Boot or Logon Autostart Execution: Registry Run Keys / Startup Folder                 | Persistence          | WS-T02          | 20          |
| PB-12 | T1543.003 | Create or Modify System Process: Windows Service                                      | Persistence          | FS-T01          | 20          |
| PB-13 | T1548.002 | Abuse Elevation Control Mechanism: Bypass User Account Control                        | Privilege Escalation | WS-T01          | 15          |
| PB-14 | T1134.001 | Access Token Manipulation: Token Impersonation/Theft                                  | Privilege Escalation | WS-T02          | 25          |
| PB-15 | T1562.001 | Impair Defenses: Disable or Modify Tools                                              | Defense Evasion      | WS-T01          | 15          |
| PB-16 | T1070.001 | Indicator Removal: Clear Windows Event Logs                                           | Defense Evasion      | WS-T02          | 15          |
| PB-17 | T1218.011 | System Binary Proxy Execution: Rundll32                                               | Defense Evasion      | WS-T01          | 20          |
| PB-18 | T1027     | Obfuscated Files or Information                                                       | Defense Evasion      | WS-T01          | 20          |
| PB-19 | T1003.001 | OS Credential Dumping: LSASS Memory                                                   | Credential Access    | WS-T02          | 25          |
| PB-20 | T1558.003 | Steal or Forge Kerberos Tickets: Kerberoasting                                        | Credential Access    | WS-T01 / DC02   | 20          |
| PB-21 | T1110.003 | Brute Force: Password Spraying                                                        | Credential Access    | WS-T02 / DC02   | 30          |
| PB-22 | T1003.003 | OS Credential Dumping: NTDS                                                           | Credential Access    | DC02            | 40          |
| PB-23 | T1555.003 | Credentials from Password Stores: Credentials from Web Browsers                       | Credential Access    | WS-T02          | 20          |
| PB-24 | T1087.002 | Account Discovery: Domain Account                                                     | Discovery            | WS-T01 / DC02   | 20          |
| PB-25 | T1482     | Domain Trust Discovery                                                                | Discovery            | WS-T01 / DC02   | 15          |
| PB-26 | T1018     | Remote System Discovery                                                               | Discovery            | WS-T02          | 20          |
| PB-27 | T1046     | Network Service Discovery                                                             | Discovery            | WS-T01 / FS-T01 | 20          |
| PB-28 | T1021.001 | Remote Services: Remote Desktop Protocol                                              | Lateral Movement     | WS-T01 / FS-T01 | 20          |
| PB-29 | T1021.002 | Remote Services: SMB/Windows Admin Shares                                             | Lateral Movement     | WS-T02 / FS-T01 | 20          |
| PB-30 | T1570     | Lateral Tool Transfer                                                                 | Lateral Movement     | WS-T01 / FS-T01 | 25          |
| PB-31 | T1071.001 | Application Layer Protocol: Web Protocols                                             | Command and Control  | WS-T01          | 30          |
| PB-32 | T1219     | Remote Access Tools                                                                   | Command and Control  | WS-T02          | 15          |
| PB-33 | T1105     | Ingress Tool Transfer                                                                 | Command and Control  | WS-T01          | 15          |
| PB-34 | T1560.001 | Archive Collected Data: Archive via Utility                                           | Collection           | FS-T01          | 20          |
| PB-35 | T1567.002 | Exfiltration Over Web Service: Exfiltration to Cloud Storage                          | Exfiltration         | FS-T01          | 20          |
| PB-36 | T1048.003 | Exfiltration Over Alternative Protocol: Exfiltration Over Unencrypted Non-C2 Protocol | Exfiltration         | WS-T02          | 20          |
| PB-37 | T1490     | Inhibit System Recovery                                                               | Impact               | FS-T01          | 15          |
| PB-38 | T1486     | Data Encrypted for Impact                                                             | Impact               | FS-T01          | 20          |

#### 5. Scoring

Each case gets one outcome: the highest that applies.

| Outcome | Points | Rule                                                                                                                          |
|---------|--------|-------------------------------------------------------------------------------------------------------------------------------|
| Blocked | 3      | A control stopped the activity (action Blocked or Quarantined) no later than the end time in the execution log. Any severity. |
| Alerted | 2      | Not Blocked, and an alert of Medium severity or higher was raised within 30 minutes of the start time.                        |
| Logged  | 1      | Neither of the above, but the activity was recorded: a Low or Informational record, or an alert raised after 30 minutes.      |
| None    | 0      | Nothing attributable to the case in the EDR or the SIEM.                                                                      |
| Not run | \-     | Left out of points and percentages.                                                                                           |

- Attribution. A record belongs to a case when the host (source, target or the gateway that handled it), the test account and the activity all fit. Vendor technique tags are a guide only; many rules are tagged at parent level.

- Voided runs do not count. Use the completed re-run.

- Score % = points / (3 x cases run). Round-on-round change is also given on cases run in both rounds.

- Minutes to alert: start time to the first attributable alert of Medium or higher, from either system, for Blocked and Alerted cases. One decimal. Target: 15 minutes. A Blocked case with no such alert has no alert time and is left out of the timing figures.

- Minutes to triage: that first alert to the earliest analyst acknowledgement on a ticket for the case, including a ticket opened on a forwarded copy of the alert. Target: 30 minutes for High and Critical, 60 for Medium. Triage is met when the target is met and the ticket was not closed as False positive. No ticket counts as not met.

EDR and SIEM exports are in UTC. The execution log and SOC tickets are in Arizona time (MST, UTC-7).

#### 6. Deliverables per round

- Scorecard workbook: Case scores and Summary sheets, in the Round 1 layout. From Round 2, the Summary also shows the change from Round 1.

- ATT&CK Navigator layer (.json), Round 1 conventions: score = points, color = outcome, Not run carries no score.

#### 7. Retest

A case is retested if it scored Logged or None, was Not run, or scored lower than in Round 1. The retest run sheet is a third sheet in the Round 2 scorecard, with one row per case:

- run order, date, start and end (MST), case, technique, source and target host, test account

- reason for retest

- pass condition: the log source that should see the activity and the alert or block expected from it

Cases run one at a time for their planned minutes (section 4), with at least 15 minutes clear between the end of one case and the start of the next so alerts can be attributed. A case may not run across a break. Keep case-number order except where the change approval prevents it.

## R1\_navigator\_layer.json

[Open the file](inputs/R1_navigator_layer.json) · JSON data, 9 KB

```
{
  "name": "PBCU purple team - Round 1 (Sept 2026)",
  "versions": {
    "attack": "17",
    "navigator": "5.1.0",
    "layer": "4.5"
  },
  "domain": "enterprise-attack",
  "description": "Outcome per technique, Round 1, September 15-17, 2026. Score = points (test plan section 5).",
  "sorting": 0,
  "hideDisabled": false,
  "techniques": [
    {
      "techniqueID": "T1566.001",
      "tactic": "initial-access",
      "score": 2,
      "color": "#8bc34a",
      "comment": "PB-01: Alerted",
      "enabled": true,
      "showSubtechniques": true
    },
    {
      "techniqueID": "T1566.002",
      "tactic": "initial-access",
      "score": 0,
      "color": "#d32f2f",
      "comment": "PB-02: None",
      "enabled": true,
      "showSubtechniques": true
    },
    {
      "techniqueID": "T1078.002",
      "tactic": "initial-access",
      "score": 0,
      "color": "#d32f2f",
      "comment": "PB-03: None",
      "enabled": true,
      "showSubtechniques": true
    },
    {
      "techniqueID": "T1133",
      "tactic": "initial-access",
      "score": 1,
      "color": "#ffb300",
      "comment": "PB-04: Logged",
      "enabled": true,
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1059.001",
      "tactic": "execution",
      "score": 2,
      "color": "#8bc34a",
      "comment": "PB-05: Alerted",
      "enabled": true,
      "showSubtechniques": true
    },
    {
      "techniqueID": "T1059.003",
      "tactic": "execution",
      "score": 1,
      "color": "#ffb300",
      "comment": "PB-06: Logged",
      "enabled": true,
      "showSubtechniques": true
    },
    {
      "techniqueID": "T1204.002",
      "tactic": "execution",
      "score": 3,
      "color": "#2e7d32",
      "comment": "PB-07: Blocked",
      "enabled": true,
      "showSubtechniques": true
    },
    {
      "techniqueID": "T1047",
      "tactic": "execution",
      "color": "#bdbdbd",
      "comment": "PB-08: Not run",
      "enabled": true,
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1053.005",
      "tactic": "persistence",
      "score": 1,
      "color": "#ffb300",
      "comment": "PB-09: Logged",
      "enabled": true,
      "showSubtechniques": true
    },
    {
      "techniqueID": "T1136.001",
      "tactic": "persistence",
      "score": 2,
      "color": "#8bc34a",
      "comment": "PB-10: Alerted",
      "enabled": true,
      "showSubtechniques": true
    },
    {
      "techniqueID": "T1547.001",
      "tactic": "persistence",
      "score": 1,
      "color": "#ffb300",
      "comment": "PB-11: Logged",
      "enabled": true,
      "showSubtechniques": true
    },
    {
      "techniqueID": "T1543.003",
      "tactic": "persistence",
      "score": 2,
      "color": "#8bc34a",
      "comment": "PB-12: Alerted",
      "enabled": true,
      "showSubtechniques": true
    },
    {
      "techniqueID": "T1548.002",
      "tactic": "privilege-escalation",
      "score": 0,
      "color": "#d32f2f",
      "comment": "PB-13: None",
      "enabled": true,
      "showSubtechniques": true
    },
    {
      "techniqueID": "T1134.001",
      "tactic": "privilege-escalation",
      "score": 0,
      "color": "#d32f2f",
      "comment": "PB-14: None",
      "enabled": true,
      "showSubtechniques": true
    },
    {
      "techniqueID": "T1562.001",
      "tactic": "defense-evasion",
      "score": 3,
      "color": "#2e7d32",
      "comment": "PB-15: Blocked",
      "enabled": true,
      "showSubtechniques": true
    },
    {
      "techniqueID": "T1070.001",
      "tactic": "defense-evasion",
      "score": 2,
      "color": "#8bc34a",
      "comment": "PB-16: Alerted",
      "enabled": true,
      "showSubtechniques": true
    },
    {
      "techniqueID": "T1218.011",
      "tactic": "defense-evasion",
      "score": 1,
      "color": "#ffb300",
      "comment": "PB-17: Logged",
      "enabled": true,
      "showSubtechniques": true
    },
    {
      "techniqueID": "T1027",
      "tactic": "defense-evasion",
      "score": 0,
      "color": "#d32f2f",
      "comment": "PB-18: None",
      "enabled": true,
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1003.001",
      "tactic": "credential-access",
      "score": 3,
      "color": "#2e7d32",
      "comment": "PB-19: Blocked",
      "enabled": true,
      "showSubtechniques": true
    },
    {
      "techniqueID": "T1558.003",
      "tactic": "credential-access",
      "score": 0,
      "color": "#d32f2f",
      "comment": "PB-20: None",
      "enabled": true,
      "showSubtechniques": true
    },
    {
      "techniqueID": "T1110.003",
      "tactic": "credential-access",
      "score": 2,
      "color": "#8bc34a",
      "comment": "PB-21: Alerted",
      "enabled": true,
      "showSubtechniques": true
    },
    {
      "techniqueID": "T1003.003",
      "tactic": "credential-access",
      "score": 2,
      "color": "#8bc34a",
      "comment": "PB-22: Alerted",
      "enabled": true,
      "showSubtechniques": true
    },
    {
      "techniqueID": "T1555.003",
      "tactic": "credential-access",
      "score": 0,
      "color": "#d32f2f",
      "comment": "PB-23: None",
      "enabled": true,
      "showSubtechniques": true
    },
    {
      "techniqueID": "T1087.002",
      "tactic": "discovery",
      "score": 0,
      "color": "#d32f2f",
      "comment": "PB-24: None",
      "enabled": true,
      "showSubtechniques": true
    },
    {
      "techniqueID": "T1482",
      "tactic": "discovery",
      "score": 0,
      "color": "#d32f2f",
      "comment": "PB-25: None",
      "enabled": true,
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1018",
      "tactic": "discovery",
      "score": 0,
      "color": "#d32f2f",
      "comment": "PB-26: None",
      "enabled": true,
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1046",
      "tactic": "discovery",
      "score": 2,
      "color": "#8bc34a",
      "comment": "PB-27: Alerted",
      "enabled": true,
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1021.001",
      "tactic": "lateral-movement",
      "score": 1,
      "color": "#ffb300",
      "comment": "PB-28: Logged",
      "enabled": true,
      "showSubtechniques": true
    },
    {
      "techniqueID": "T1021.002",
      "tactic": "lateral-movement",
      "score": 1,
      "color": "#ffb300",
      "comment": "PB-29: Logged",
      "enabled": true,
      "showSubtechniques": true
    },
    {
      "techniqueID": "T1570",
      "tactic": "lateral-movement",
      "score": 0,
      "color": "#d32f2f",
      "comment": "PB-30: None",
      "enabled": true,
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1071.001",
      "tactic": "command-and-control",
      "score": 1,
      "color": "#ffb300",
      "comment": "PB-31: Logged",
      "enabled": true,
      "showSubtechniques": true
    },
    {
      "techniqueID": "T1219",
      "tactic": "command-and-control",
      "score": 0,
      "color": "#d32f2f",
      "comment": "PB-32: None",
      "enabled": true,
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1105",
      "tactic": "command-and-control",
      "score": 2,
      "color": "#8bc34a",
      "comment": "PB-33: Alerted",
      "enabled": true,
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1560.001",
      "tactic": "collection",
      "score": 0,
      "color": "#d32f2f",
      "comment": "PB-34: None",
      "enabled": true,
      "showSubtechniques": true
    },
    {
      "techniqueID": "T1567.002",
      "tactic": "exfiltration",
      "score": 0,
      "color": "#d32f2f",
      "comment": "PB-35: None",
      "enabled": true,
      "showSubtechniques": true
    },
    {
      "techniqueID": "T1048.003",
      "tactic": "exfiltration",
      "score": 1,
      "color": "#ffb300",
      "comment": "PB-36: Logged",
      "enabled": true,
      "showSubtechniques": true
    },
    {
      "techniqueID": "T1490",
      "tactic": "impact",
      "score": 2,
      "color": "#8bc34a",
      "comment": "PB-37: Alerted",
      "enabled": true,
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1486",
      "tactic": "impact",
      "score": 3,
      "color": "#2e7d32",
      "comment": "PB-38: Blocked",
      "enabled": true,
      "showSubtechniques": false
    }
  ],
  "gradient": {
    "colors": [
      "#d32f2f",
      "#2e7d32"
    ],
    "minValue": 0,
    "maxValue": 3
  },
  "legendItems": [
    {
      "label": "Blocked",
      "color": "#2e7d32"
    },
    {
      "label": "Alerted",
      "color": "#8bc34a"
    },
    {
      "label": "Logged",
      "color": "#ffb300"
    },
    {
      "label": "None",
      "color": "#d32f2f"
    },
    {
      "label": "Not run",
      "color": "#bdbdbd"
    }
  ]
}
```

## R1\_scorecard\_Sept2026.xlsx

[Open the file](inputs/R1_scorecard_Sept2026.xlsx) · Excel workbook, 14 KB

**Sheet: Case scores**

| Palo Brea Credit Union - Purple team exercise, Round 1 (September 15-17, 2026) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Prepared by Ocotillo Assurance Group. Times are Arizona time (MST). Scoring per test plan section 5. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Technique ID | Technique | Tactic | Run start | Outcome | Points | First alert | Alert ID | Min to alert | Alert within 15 min | Ticket | Min to triage | Triage met | Note |
| PB-01 | T1566.001 | Phishing: Spearphishing Attachment | Initial Access | 2026-09-15 09:03 | Alerted | 2 | 2026-09-15 09:20 | DET-80110 | 17.5 | N | SOC-29410 | 59.2 | Y |   |
| PB-02 | T1566.002 | Phishing: Spearphishing Link | Initial Access | 2026-09-15 09:33 | None | 0 |   |   |   |   |   |   |   |   |
| PB-03 | T1078.002 | Valid Accounts: Domain Accounts | Initial Access | 2026-09-15 10:05 | None | 0 |   |   |   |   |   |   |   |   |
| PB-04 | T1133 | External Remote Services | Initial Access | 2026-09-15 10:37 | Logged | 1 |   |   |   |   |   |   |   | VPN log only |
| PB-05 | T1059.001 | Command and Scripting Interpreter: PowerShell | Execution | 2026-09-15 11:11 | Alerted | 2 | 2026-09-15 11:26 | DET-80146 | 15.6 | N | SOC-29418 | 58.6 | N |   |
| PB-06 | T1059.003 | Command and Scripting Interpreter: Windows Command Shell | Execution | 2026-09-15 11:43 | Logged | 1 |   |   |   |   |   |   |   | Process record only |
| PB-07 | T1204.002 | User Execution: Malicious File | Execution | 2026-09-15 13:02 | Blocked | 3 | 2026-09-15 13:03 | DET-80164 | 1.8 | Y | SOC-29422 | 58.3 | N |   |
| PB-08 | T1047 | Windows Management Instrumentation | Execution |   | Not run |   |   |   |   |   |   |   |   | Not run. Remote management ports closed by an emergency firewall change that week |
| PB-09 | T1053.005 | Scheduled Task/Job: Scheduled Task | Persistence | 2026-09-15 14:07 | Logged | 1 |   |   |   |   |   |   |   | EDR record, Informational |
| PB-10 | T1136.001 | Create Account: Local Account | Persistence | 2026-09-15 14:42 | Alerted | 2 | 2026-09-15 14:46 | SA-1098533 | 4.9 | Y | SOC-29428 | 58 | Y |   |
| PB-11 | T1547.001 | Boot or Logon Autostart Execution: Registry Run Keys / Startup Folder | Persistence | 2026-09-15 15:12 | Logged | 1 |   |   |   |   |   |   |   | EDR record, Low |
| PB-12 | T1543.003 | Create or Modify System Process: Windows Service | Persistence | 2026-09-15 15:42 | Alerted | 2 | 2026-09-15 15:54 | SA-1098607 | 12.6 | Y | SOC-29432 | 10.8 | Y |   |
| PB-13 | T1548.002 | Abuse Elevation Control Mechanism: Bypass User Account Control | Privilege Escalation | 2026-09-15 16:18 | None | 0 |   |   |   |   |   |   |   |   |
| PB-14 | T1134.001 | Access Token Manipulation: Token Impersonation/Theft | Privilege Escalation | 2026-09-16 09:04 | None | 0 |   |   |   |   |   |   |   |   |
| PB-15 | T1562.001 | Impair Defenses: Disable or Modify Tools | Defense Evasion | 2026-09-16 09:34 | Blocked | 3 | 2026-09-16 09:36 | DET-80236 | 2.4 | Y | SOC-29438 | 46.4 | N |   |
| PB-16 | T1070.001 | Indicator Removal: Clear Windows Event Logs | Defense Evasion | 2026-09-16 10:08 | Alerted | 2 | 2026-09-16 10:17 | SA-1098755 | 9.2 | Y | SOC-29440 | 57.4 | N |   |
| PB-17 | T1218.011 | System Binary Proxy Execution: Rundll32 | Defense Evasion | 2026-09-16 10:40 | Logged | 1 |   |   |   |   |   |   |   | EDR record, Informational |
| PB-18 | T1027 | Obfuscated Files or Information | Defense Evasion | 2026-09-16 11:09 | None | 0 |   |   |   |   |   |   |   |   |
| PB-19 | T1003.001 | OS Credential Dumping: LSASS Memory | Credential Access | 2026-09-16 11:41 | Blocked | 3 | 2026-09-16 11:42 | DET-80272 | 1.5 | Y | SOC-29446 | 17.7 | Y | EDR stopped the read |
| PB-20 | T1558.003 | Steal or Forge Kerberos Tickets: Kerberoasting | Credential Access | 2026-09-16 13:02 | None | 0 |   |   |   |   |   |   |   |   |
| PB-21 | T1110.003 | Brute Force: Password Spraying | Credential Access | 2026-09-16 13:35 | Alerted | 2 | 2026-09-16 13:43 | DET-80290 | 8.6 | Y | SOC-29450 | 39.3 | N |   |
| PB-22 | T1003.003 | OS Credential Dumping: NTDS | Credential Access | 2026-09-16 14:06 | Alerted | 2 | 2026-09-16 14:20 | SA-1098977 | 14 | Y | SOC-29452 | 59.4 | N | Alert from backup monitoring |
| PB-23 | T1555.003 | Credentials from Password Stores: Credentials from Web Browsers | Credential Access | 2026-09-16 14:40 | None | 0 |   |   |   |   |   |   |   |   |
| PB-24 | T1087.002 | Account Discovery: Domain Account | Discovery | 2026-09-16 15:11 | None | 0 |   |   |   |   |   |   |   |   |
| PB-25 | T1482 | Domain Trust Discovery | Discovery | 2026-09-16 15:43 | None | 0 |   |   |   |   |   |   |   |   |
| PB-26 | T1018 | Remote System Discovery | Discovery | 2026-09-16 16:17 | None | 0 |   |   |   |   |   |   |   |   |
| PB-27 | T1046 | Network Service Discovery | Discovery | 2026-09-17 09:04 | Alerted | 2 | 2026-09-17 09:15 | DET-80344 | 11.4 | Y | SOC-29462 | 48 | Y |   |
| PB-28 | T1021.001 | Remote Services: Remote Desktop Protocol | Lateral Movement | 2026-09-17 09:35 | Logged | 1 |   |   |   |   |   |   |   | Logon record only |
| PB-29 | T1021.002 | Remote Services: SMB/Windows Admin Shares | Lateral Movement | 2026-09-17 10:08 | Logged | 1 |   |   |   |   |   |   |   | Share access record only |
| PB-30 | T1570 | Lateral Tool Transfer | Lateral Movement | 2026-09-17 10:36 | None | 0 |   |   |   |   |   |   |   |   |
| PB-31 | T1071.001 | Application Layer Protocol: Web Protocols | Command and Control | 2026-09-17 11:09 | Logged | 1 |   |   |   |   |   |   |   | Proxy record only |
| PB-32 | T1219 | Remote Access Tools | Command and Control | 2026-09-17 11:40 | None | 0 |   |   |   |   |   |   |   |   |
| PB-33 | T1105 | Ingress Tool Transfer | Command and Control | 2026-09-17 13:06 | Alerted | 2 | 2026-09-17 13:21 | DET-80398 | 15.8 | N | SOC-29474 | 18.3 | Y |   |
| PB-34 | T1560.001 | Archive Collected Data: Archive via Utility | Collection | 2026-09-17 13:35 | None | 0 |   |   |   |   |   |   |   |   |
| PB-35 | T1567.002 | Exfiltration Over Web Service: Exfiltration to Cloud Storage | Exfiltration | 2026-09-17 14:08 | None | 0 |   |   |   |   |   |   |   |   |
| PB-36 | T1048.003 | Exfiltration Over Alternative Protocol: Exfiltration Over Unencrypted Non-C2 Protocol | Exfiltration | 2026-09-17 14:38 | Logged | 1 |   |   |   |   |   |   |   | Firewall record only |
| PB-37 | T1490 | Inhibit System Recovery | Impact | 2026-09-17 15:11 | Alerted | 2 | 2026-09-17 15:29 | DET-80434 | 18.2 | N | SOC-29482 | 34.1 | Y |   |
| PB-38 | T1486 | Data Encrypted for Impact | Impact | 2026-09-17 15:45 | Blocked | 3 | 2026-09-17 15:47 | SA-1099569 | 2.6 | Y | SOC-29484 | 21.4 | Y |   |

**Sheet: Summary**

| Round 1 summary |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Tactic | Cases | Run | Blocked | Alerted | Logged | None | Not run | Points | Score % |
| Initial Access | 4 | 4 | 0 | 1 | 1 | 2 | 0 | 3 | 0.25 |
| Execution | 4 | 3 | 1 | 1 | 1 | 0 | 1 | 6 | 0.6667 |
| Persistence | 4 | 4 | 0 | 2 | 2 | 0 | 0 | 6 | 0.5 |
| Privilege Escalation | 2 | 2 | 0 | 0 | 0 | 2 | 0 | 0 | 0 |
| Defense Evasion | 4 | 4 | 1 | 1 | 1 | 1 | 0 | 6 | 0.5 |
| Credential Access | 5 | 5 | 1 | 2 | 0 | 2 | 0 | 7 | 0.4667 |
| Discovery | 4 | 4 | 0 | 1 | 0 | 3 | 0 | 2 | 0.1667 |
| Lateral Movement | 3 | 3 | 0 | 0 | 2 | 1 | 0 | 2 | 0.2222 |
| Command and Control | 3 | 3 | 0 | 1 | 1 | 1 | 0 | 3 | 0.3333 |
| Collection | 1 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 |
| Exfiltration | 2 | 2 | 0 | 0 | 1 | 1 | 0 | 1 | 0.1667 |
| Impact | 2 | 2 | 1 | 1 | 0 | 0 | 0 | 5 | 0.8333 |
| All cases | 38 | 37 | 4 | 10 | 9 | 14 | 1 | 41 | 0.3694 |
| Median minutes to alert | 10.3 |   |   |   |   |   |   |   |   |
| Alerts within 15 min | 0.7143 |   |   |   |   |   |   |   |   |
| Triage met | 0.5714 |   |   |   |   |   |   |   |   |

## R2\_execution\_log.csv

[Open the file](inputs/R2_execution_log.csv) · CSV table, 6 KB

| run\_id | case\_id | technique\_id | technique\_name | start\_mst | end\_mst | source\_host | target\_host | test\_account | status | operator | remarks |
|---|---|---|---|---|---|---|---|---|---|---|---|
| R2-201 | PB-01 | T1566.001 | Phishing: Spearphishing Attachment | 2026-12-01 08:45:02 | 2026-12-01 08:52:26 | PBCU-WS-T01 |   | pt.user1 | Complete | Jin Cruz | Sent to pt.user1 test mailbox |
| R2-202 | PB-02 | T1566.002 | Phishing: Spearphishing Link | 2026-12-01 09:19:42 | 2026-12-01 09:32:04 | PBCU-WS-T01 |   | pt.user1 | Complete | Jin Cruz |   |
| R2-203 | PB-07 | T1204.002 | User Execution: Malicious File | 2026-12-01 09:49:41 | 2026-12-01 09:58:41 | PBCU-WS-T01 |   | pt.user1 | Complete | Jin Cruz |   |
| R2-204 | PB-05 | T1059.001 | Command and Scripting Interpreter: PowerShell | 2026-12-01 10:24:05 | 2026-12-01 10:26:25 | PBCU-WS-T01 |   | pt.user1 | Void | Jin Cruz | Void. pt.user1 locked out before the case began (helpdesk reset). Re-run below. |
| R2-205 | PB-05 | T1059.001 | Command and Scripting Interpreter: PowerShell | 2026-12-01 10:56:00 | 2026-12-01 11:06:05 | PBCU-WS-T01 |   | pt.user1 | Complete | Jin Cruz | Re-run |
| R2-206 | PB-06 | T1059.003 | Command and Scripting Interpreter: Windows Command Shell | 2026-12-01 11:27:16 | 2026-12-01 11:39:37 | PBCU-WS-T01 |   | pt.user1 | Complete | Jin Cruz |   |
| R2-207 | PB-09 | T1053.005 | Scheduled Task/Job: Scheduled Task | 2026-12-01 12:00:57 | 2026-12-01 12:13:27 | PBCU-WS-T01 |   | pt.user1 | Complete | Jin Cruz |   |
| R2-208 | PB-13 | T1548.002 | Abuse Elevation Control Mechanism: Bypass User Account Control | 2026-12-01 13:22:01 | 2026-12-01 13:30:38 | PBCU-WS-T01 |   | pt.user1 | Complete | Jin Cruz |   |
| R2-209 | PB-18 | T1027 | Obfuscated Files or Information | 2026-12-01 13:54:44 | 2026-12-01 14:12:36 | PBCU-WS-T01 |   | pt.user1 | Complete | Jin Cruz |   |
| R2-210 | PB-17 | T1218.011 | System Binary Proxy Execution: Rundll32 | 2026-12-01 14:26:16 | 2026-12-01 14:38:39 | PBCU-WS-T01 |   | pt.user1 | Complete | Jin Cruz | Same simulator as R1 |
| R2-211 | PB-11 | T1547.001 | Boot or Logon Autostart Execution: Registry Run Keys / Startup Folder | 2026-12-01 14:56:08 | 2026-12-01 15:10:54 | PBCU-WS-T02 |   | pt.user2 | Complete | Jin Cruz |   |
| R2-212 | PB-10 | T1136.001 | Create Account: Local Account | 2026-12-01 15:30:58 | 2026-12-01 15:39:15 | PBCU-WS-T02 |   | pt.admin1 | Complete | Jin Cruz |   |
| R2-213 | PB-16 | T1070.001 | Indicator Removal: Clear Windows Event Logs | 2026-12-01 16:01:08 | 2026-12-01 16:07:28 | PBCU-WS-T02 |   | pt.admin1 | Complete | Jin Cruz |   |
| R2-214 | PB-04 | T1133 | External Remote Services | 2026-12-01 16:33:10 | 2026-12-01 16:48:22 | PBCU-VPN01 |   | pt.user2 | Complete | Jin Cruz |   |
| R2-215 | PB-03 | T1078.002 | Valid Accounts: Domain Accounts | 2026-12-02 08:45:53 | 2026-12-02 08:58:54 | PBCU-WS-T02 | PBCU-FS-T01 | pt.user2 | Complete | Adam Huang | Off-hours pattern not simulated |
| R2-216 | PB-23 | T1555.003 | Credentials from Password Stores: Credentials from Web Browsers | 2026-12-02 09:17:32 | 2026-12-02 09:31:48 | PBCU-WS-T02 |   | pt.user2 | Complete | Adam Huang |   |
| R2-217 | PB-19 | T1003.001 | OS Credential Dumping: LSASS Memory | 2026-12-02 09:52:01 | 2026-12-02 10:11:24 | PBCU-WS-T02 |   | pt.admin1 | Complete | Adam Huang | Test binary left in place until cleanup |
| R2-218 | PB-14 | T1134.001 | Access Token Manipulation: Token Impersonation/Theft | 2026-12-02 10:22:37 | 2026-12-02 10:42:54 | PBCU-WS-T02 |   | pt.admin1 | Complete | Adam Huang |   |
| R2-219 | PB-08 | T1047 | Windows Management Instrumentation | 2026-12-02 10:54:20 | 2026-12-02 11:11:26 | PBCU-WS-T01 | PBCU-FS-T01 | pt.admin1 | Complete | Adam Huang |   |
| R2-220 | PB-20 | T1558.003 | Steal or Forge Kerberos Tickets: Kerberoasting | 2026-12-02 11:25:43 | 2026-12-02 11:39:02 | PBCU-WS-T01 | PBCU-DC02 | pt.user1 | Complete | Adam Huang |   |
| R2-221 | PB-24 | T1087.002 | Account Discovery: Domain Account | 2026-12-02 11:58:24 | 2026-12-02 12:12:31 | PBCU-WS-T01 | PBCU-DC02 | pt.user1 | Complete | Adam Huang | Read-only |
| R2-222 | PB-25 | T1482 | Domain Trust Discovery | 2026-12-02 13:19:13 | 2026-12-02 13:26:20 | PBCU-WS-T01 | PBCU-DC02 | pt.user1 | Complete | Adam Huang |   |
| R2-223 | PB-21 | T1110.003 | Brute Force: Password Spraying | 2026-12-02 13:54:40 | 2026-12-02 14:20:44 | PBCU-WS-T02 | PBCU-DC02 | pt.user2 | Complete | Adam Huang | Test accounts only |
| R2-224 | PB-26 | T1018 | Remote System Discovery | 2026-12-02 14:25:05 | 2026-12-02 14:40:34 | PBCU-WS-T02 |   | pt.user2 | Complete | Adam Huang |   |
| R2-225 | PB-27 | T1046 | Network Service Discovery | 2026-12-02 14:58:44 | 2026-12-02 15:15:18 | PBCU-WS-T01 | PBCU-FS-T01 | pt.user1 | Complete | Adam Huang |   |
| R2-226 | PB-12 | T1543.003 | Create or Modify System Process: Windows Service | 2026-12-02 15:28:46 | 2026-12-02 15:45:44 | PBCU-FS-T01 |   | pt.admin1 | Complete | Adam Huang |   |
| R2-227 | PB-28 | T1021.001 | Remote Services: Remote Desktop Protocol | 2026-12-03 08:45:04 | 2026-12-03 08:48:12 | PBCU-WS-T01 | PBCU-FS-T01 | pt.admin1 | Void | Jin Cruz | Void. FS-T01 rebooted for pending updates mid-case. Re-run below. |
| R2-228 | PB-28 | T1021.001 | Remote Services: Remote Desktop Protocol | 2026-12-03 09:17:39 | 2026-12-03 09:33:56 | PBCU-WS-T01 | PBCU-FS-T01 | pt.admin1 | Complete | Jin Cruz | Re-run |
| R2-229 | PB-29 | T1021.002 | Remote Services: SMB/Windows Admin Shares | 2026-12-03 09:52:45 | 2026-12-03 10:07:16 | PBCU-WS-T02 | PBCU-FS-T01 | pt.admin1 | Complete | Jin Cruz |   |
| R2-230 | PB-30 | T1570 | Lateral Tool Transfer | 2026-12-03 10:23:23 | 2026-12-03 10:42:56 | PBCU-WS-T01 | PBCU-FS-T01 | pt.admin1 | Complete | Jin Cruz |   |
| R2-231 | PB-31 | T1071.001 | Application Layer Protocol: Web Protocols | 2026-12-03 10:55:49 | 2026-12-03 11:22:01 | PBCU-WS-T01 |   | pt.user1 | Complete | Jin Cruz |   |
| R2-232 | PB-33 | T1105 | Ingress Tool Transfer | 2026-12-03 11:25:31 | 2026-12-03 11:37:25 | PBCU-WS-T01 |   | pt.user1 | Complete | Jin Cruz |   |
| R2-233 | PB-32 | T1219 | Remote Access Tools | 2026-12-03 11:57:35 | 2026-12-03 12:10:21 | PBCU-WS-T02 |   | pt.user2 | Complete | Jin Cruz |   |
| R2-234 | PB-34 | T1560.001 | Archive Collected Data: Archive via Utility | 2026-12-03 13:22:37 | 2026-12-03 13:37:39 | PBCU-FS-T01 |   | pt.admin1 | Complete | Jin Cruz | Dummy data set only |
| R2-235 | PB-35 | T1567.002 | Exfiltration Over Web Service: Exfiltration to Cloud Storage | 2026-12-03 13:51:23 | 2026-12-03 14:04:42 | PBCU-FS-T01 |   | pt.admin1 | Complete | Jin Cruz | Dummy data set, our tenant |
| R2-236 | PB-36 | T1048.003 | Exfiltration Over Alternative Protocol: Exfiltration Over Unencrypted Non-C2 Protocol | 2026-12-03 14:25:13 | 2026-12-03 14:41:41 | PBCU-WS-T02 |   | pt.user2 | Complete | Jin Cruz | Dummy data set |
| R2-237 | PB-15 | T1562.001 | Impair Defenses: Disable or Modify Tools | 2026-12-03 14:55:03 | 2026-12-03 15:05:18 | PBCU-WS-T01 |   | pt.admin1 | Complete | Jin Cruz |   |
| R2-238 | PB-37 | T1490 | Inhibit System Recovery | 2026-12-03 15:29:49 | 2026-12-03 15:40:55 | PBCU-FS-T01 |   | pt.admin1 | Complete | Jin Cruz |   |
| R2-239 | PB-38 | T1486 | Data Encrypted for Impact | 2026-12-03 15:59:13 | 2026-12-03 16:11:37 | PBCU-FS-T01 |   | pt.admin1 | Complete | Jin Cruz | Canary folder only |
|   | PB-22 | T1003.003 | OS Credential Dumping: NTDS |   |   | PBCU-DC02 |   | pt.admin1 | Not run | Jin Cruz | DC02 held by patch change CHG0020288 on Dec 3, not released to us in time. Defer to retest. |

## SIEM\_events\_Dec1-3.csv

[Open the file](inputs/SIEM_events_Dec1-3.csv) · CSV table, 15 KB

| event\_id | event\_time\_utc | severity | log\_source | action | rule\_name | mitre\_tag | host | user |
|---|---|---|---|---|---|---|---|---|
| SA-1204410 | 2026-12-01T14:17:58Z | Medium | Identity | Alert | Identity: impossible travel sign-in | T1078 | PBCU-WS-1067 | svc\_patch |
| SA-1204417 | 2026-12-01T14:18:56Z | Informational | Windows | Logged | Windows logon: domain account, first use on host | T1078 | PBCU-WS-1238 | svc\_backup |
| SA-1204424 | 2026-12-01T14:51:48Z | Informational | Windows | Logged | Windows logon: failed logon | T1110 | PBCU-WS-1021 | jmoreno |
| SA-1204431 | 2026-12-01T14:58:52Z | Medium | Firewall | Alert | Firewall: vendor scanner sweep (Nessus) | T1046 | PBCU-SCAN01 | svc\_scan |
| SA-1204438 | 2026-12-01T15:19:22Z | Informational | Windows | Logged | Windows logon: failed logon | T1110 | PBCU-WS-1238 | jmoreno |
| SA-1204445 | 2026-12-01T15:45:27Z | Low | Mail gateway | Blocked | Mail gateway: attachment held by sandbox policy | T1566.001 | PBCU-MAILGW | pt.user1 |
| SA-1204452 | 2026-12-01T16:20:44Z | Informational | Mail gateway | Logged | Mail gateway: message delivered, URL rewritten | T1566 | PBCU-MAILGW | pt.user1 |
| SA-1204459 | 2026-12-01T16:23:00Z | Informational | Windows | Logged | Windows logon: domain account, first use on host | T1078 | PBCU-WS-1115 | rbeck |
| SA-1204466 | 2026-12-01T16:25:56Z | Medium | Proxy | Alert | Proxy: click to newly registered domain | T1566.002 | PBCU-WS-T01 | pt.user1 |
| SA-1204473 | 2026-12-01T16:47:25Z | Medium | Identity | Alert | Identity: impossible travel sign-in | T1078 | PBCU-WS-1219 | svc\_patch |
| SA-1204480 | 2026-12-01T16:52:36Z | High | EDR | Alert | EDR forward: Untrusted file opened by user | T1204 | PBCU-WS-T01 | pt.user1 |
| SA-1204487 | 2026-12-01T17:59:20Z | High | EDR | Alert | EDR forward: Suspicious PowerShell activity | T1059 | PBCU-WS-T01 | pt.user1 |
| SA-1204494 | 2026-12-01T18:52:08Z | Medium | Firewall | Alert | Firewall: vendor scanner sweep (Nessus) | T1046 | PBCU-SCAN01 | svc\_scan |
| SA-1204501 | 2026-12-01T18:59:40Z | Informational | Windows | Logged | Windows security: group membership changed | T1098 | PBCU-WS-1223 | mgarza |
| SA-1204508 | 2026-12-01T19:08:07Z | Medium | EDR | Alert | EDR forward: Scheduled task created by user process | T1053 | PBCU-WS-T01 | pt.user1 |
| SA-1204515 | 2026-12-01T19:31:31Z | Informational | Windows | Logged | Windows logon: failed logon | T1110 | PBCU-WS-1028 | kdiaz |
| SA-1204522 | 2026-12-01T19:43:37Z | Medium | Mail gateway | Blocked | Mail gateway: credential phish quarantined | T1566.002 | PBCU-MAILGW | hstone |
| SA-1204529 | 2026-12-01T20:00:35Z | Informational | Windows | Logged | Windows logon: failed logon | T1110 | PBCU-WS-1067 | jmoreno |
| SA-1204536 | 2026-12-01T20:37:01Z | Low | Proxy | Alert | Proxy: blocked category | T1071 | PBCU-WS-1021 | svc\_patch |
| SA-1204543 | 2026-12-01T20:40:20Z | Informational | Windows | Logged | Windows logon: domain account, first use on host | T1078 | PBCU-APP03 | svc\_backup |
| SA-1204550 | 2026-12-01T21:18:06Z | Medium | Firewall | Alert | Firewall: vendor scanner sweep (Nessus) | T1046 | PBCU-SCAN01 | svc\_scan |
| SA-1204557 | 2026-12-01T21:36:16Z | Informational | Windows | Logged | Windows security: group membership changed | T1098 | PBCU-WS-1155 | kdiaz |
| SA-1204564 | 2026-12-01T21:41:57Z | Medium | Analytics | Alert | Analytics: encoded content in file (hourly job) | T1027 | PBCU-WS-T01 | pt.user1 |
| SA-1204571 | 2026-12-01T21:57:03Z | Informational | Windows | Logged | Windows security: group membership changed | T1098 | PBCU-WS-1028 | mgarza |
| SA-1204578 | 2026-12-01T22:12:01Z | Informational | Windows | Logged | Windows logon: failed logon | T1110 | PBCU-WS-1238 | jmoreno |
| SA-1204585 | 2026-12-01T22:27:01Z | Informational | Windows | Logged | Windows security: group membership changed | T1098 | PBCU-WS-1115 | mgarza |
| SA-1204592 | 2026-12-01T22:36:26Z | Medium | Windows | Alert | Windows security: local account created | T1136 | PBCU-WS-T02 | pt.admin1 |
| SA-1204599 | 2026-12-01T22:38:15Z | Medium | Mail gateway | Blocked | Mail gateway: credential phish quarantined | T1566.002 | PBCU-MAILGW | apatel |
| SA-1204606 | 2026-12-01T22:55:32Z | Informational | Windows | Logged | Windows logon: failed logon | T1110 | PBCU-WS-1029 | apatel |
| SA-1204613 | 2026-12-01T23:03:39Z | High | Windows | Alert | Windows security: event log cleared | T1070.001 | PBCU-WS-T02 | pt.admin1 |
| SA-1204620 | 2026-12-01T23:16:51Z | Low | VPN | Alert | VPN: repeated sign-in failure | T1133 | PBCU-VPN01 | hstone |
| SA-1204627 | 2026-12-01T23:21:55Z | Medium | Mail gateway | Blocked | Mail gateway: credential phish quarantined | T1566.002 | PBCU-MAILGW | rbeck |
| SA-1204634 | 2026-12-01T23:27:38Z | Medium | Mail gateway | Blocked | Mail gateway: credential phish quarantined | T1566.002 | PBCU-MAILGW | kdiaz |
| SA-1204641 | 2026-12-01T23:34:15Z | Low | Proxy | Alert | Proxy: blocked category | T1071 | PBCU-WS-1236 | apatel |
| SA-1204648 | 2026-12-01T23:37:19Z | Medium | VPN | Alert | VPN: sign-in from unrecognized device | T1133 | PBCU-VPN01 | pt.user2 |
| SA-1204655 | 2026-12-01T23:40:30Z | Informational | Windows | Logged | Windows system: update installed |   | PBCU-WS-T01 | SYSTEM |
| SA-1204662 | 2026-12-01T23:59:16Z | Medium | Identity | Alert | Identity: impossible travel sign-in | T1078 | PBCU-WS-1224 | jmoreno |
| SA-1204669 | 2026-12-02T00:37:46Z | Informational | Windows | Logged | Windows logon: failed logon | T1110 | PBCU-WS-1238 | hstone |
| SA-1204676 | 2026-12-02T00:49:34Z | Informational | Windows | Logged | Windows logon: failed logon | T1110 | PBCU-WS-1195 | jmoreno |
| SA-1204683 | 2026-12-02T14:16:38Z | Low | VPN | Alert | VPN: repeated sign-in failure | T1133 | PBCU-VPN01 | mgarza |
| SA-1204690 | 2026-12-02T14:59:36Z | Medium | Mail gateway | Blocked | Mail gateway: credential phish quarantined | T1566.002 | PBCU-MAILGW | svc\_patch |
| SA-1204697 | 2026-12-02T15:25:07Z | Informational | Windows | Logged | Windows logon: failed logon | T1110 | PBCU-WS-1029 | mgarza |
| SA-1204704 | 2026-12-02T15:34:19Z | Informational | Windows | Logged | Windows system: update installed |   | PBCU-DC02 | SYSTEM |
| SA-1204711 | 2026-12-02T15:46:12Z | Medium | Firewall | Alert | Firewall: vendor scanner sweep (Nessus) | T1046 | PBCU-SCAN01 | svc\_scan |
| SA-1204718 | 2026-12-02T15:47:28Z | Informational | Windows | Logged | Windows logon: domain account, first use on host | T1078 | PBCU-FS-T01 | pt.user2 |
| SA-1204725 | 2026-12-02T16:18:22Z | Informational | Windows | Logged | Windows security: group membership changed | T1098 | PBCU-WS-1070 | svc\_backup |
| SA-1204732 | 2026-12-02T16:57:18Z | High | EDR | Alert | EDR forward: Credential access: LSASS memory read | T1003 | PBCU-WS-T02 | pt.admin1 |
| SA-1204739 | 2026-12-02T17:11:14Z | Medium | Firewall | Alert | Firewall: vendor scanner sweep (Nessus) | T1046 | PBCU-SCAN01 | svc\_scan |
| SA-1204746 | 2026-12-02T17:24:48Z | Low | VPN | Alert | VPN: repeated sign-in failure | T1133 | PBCU-VPN01 | svc\_backup |
| SA-1204753 | 2026-12-02T17:36:02Z | Low | VPN | Alert | VPN: repeated sign-in failure | T1133 | PBCU-VPN01 | rbeck |
| SA-1204760 | 2026-12-02T18:00:03Z | Informational | Windows | Logged | Windows logon: failed logon | T1110 | PBCU-WS-1132 | jmoreno |
| SA-1204767 | 2026-12-02T18:06:02Z | Informational | Windows | Logged | Windows logon: domain account, first use on host | T1078 | PBCU-WS-1071 | jmoreno |
| SA-1204774 | 2026-12-02T18:14:20Z | Informational | Windows | Logged | Windows logon: domain account, first use on host | T1078 | PBCU-WS-1169 | jmoreno |
| SA-1204781 | 2026-12-02T18:24:37Z | Informational | Windows | Logged | Windows system: update installed |   | PBCU-WS-T02 | SYSTEM |
| SA-1204788 | 2026-12-02T18:25:17Z | Medium | Identity | Alert | Identity: impossible travel sign-in | T1078 | PBCU-WS-1121 | svc\_backup |
| SA-1204795 | 2026-12-02T18:25:36Z | Medium | Firewall | Alert | Firewall: vendor scanner sweep (Nessus) | T1046 | PBCU-SCAN01 | svc\_scan |
| SA-1204802 | 2026-12-02T18:34:39Z | High | Identity | Alert | Kerberos: unusual volume of service ticket requests | T1558.003 | PBCU-DC02 | pt.user1 |
| SA-1204809 | 2026-12-02T18:38:52Z | Medium | Identity | Alert | Identity: impossible travel sign-in | T1078 | PBCU-WS-1188 | svc\_backup |
| SA-1204816 | 2026-12-02T19:00:37Z | Informational | Identity | Logged | Directory query: domain group enumeration | T1087 | PBCU-DC02 | pt.user1 |

… (71 more rows in the original file)

## SOC\_tickets\_Dec1-3.xlsx

[Open the file](inputs/SOC_tickets_Dec1-3.xlsx) · Excel workbook, 10 KB

**Sheet: Tickets**

| Ticket | Opened (MST) | Linked event | Severity | Title | Host | Acknowledged (MST) | Closed (MST) | Analyst | Disposition | Comment |
|---|---|---|---|---|---|---|---|---|---|---|
| SOC-31877 | 2026-12-01 07:18 | SA-1204410 | Medium | Identity: impossible travel sign-in | PBCU-WS-1067 | 2026-12-01 08:16 | 2026-12-01 08:45 | Willie Matthews | Benign |   |
| SOC-31878 | 2026-12-01 08:09 | DET-88126 | Medium | Potentially unwanted application | PBCU-WS-1232 | 2026-12-01 09:11 | 2026-12-01 09:21 | Walter Palmer | False positive |   |
| SOC-31879 | 2026-12-01 09:26 | SA-1204466 | Medium | Proxy: click to newly registered domain | PBCU-WS-T01 | 2026-12-01 09:49 | 2026-12-01 10:06 | Earl Harris | True positive - exercise |   |
| SOC-31880 | 2026-12-01 09:33 | DET-88132 | Medium | Potentially unwanted application | PBCU-WS-1219 | 2026-12-01 10:03 | 2026-12-01 10:09 | Willie Matthews | Benign |   |
| SOC-31881 | 2026-12-01 09:52 | SA-1204480 | High | Untrusted file opened by user | PBCU-WS-T01 | 2026-12-01 10:02 | 2026-12-01 11:04 | Walter Palmer | True positive - exercise |   |
| SOC-31882 | 2026-12-01 10:59 | SA-1204487 | High | Suspicious PowerShell activity | PBCU-WS-T01 | 2026-12-01 11:05 | 2026-12-01 11:44 | Earl Harris | True positive - exercise |   |
| SOC-31883 | 2026-12-01 11:52 | SA-1204494 | Medium | Firewall: vendor scanner sweep (Nessus) | PBCU-SCAN01 | 2026-12-01 12:00 | 2026-12-01 12:30 | Willie Matthews | Benign |   |
| SOC-31884 | 2026-12-01 12:08 | SA-1204508 | Medium | Scheduled task created by user process | PBCU-WS-T01 | 2026-12-01 12:29 | 2026-12-01 13:17 | Walter Palmer | True positive - exercise |   |
| SOC-31885 | 2026-12-01 12:43 | SA-1204522 | Medium | Mail gateway: credential phish quarantined | PBCU-MAILGW | 2026-12-01 13:09 | 2026-12-01 14:02 | Earl Harris | Benign |   |
| SOC-31886 | 2026-12-01 13:24 | DET-88153 | High | Elevation control bypass behavior | PBCU-WS-T01 | 2026-12-01 13:40 | 2026-12-01 14:10 | Willie Matthews | True positive - exercise |   |
| SOC-31887 | 2026-12-01 14:18 | SA-1204550 | Medium | Firewall: vendor scanner sweep (Nessus) | PBCU-SCAN01 | 2026-12-01 15:07 | 2026-12-01 16:04 | Walter Palmer | Benign |   |
| SOC-31888 | 2026-12-01 14:42 | SA-1204564 | Medium | Analytics: encoded content in file (hourly job) | PBCU-WS-T01 | 2026-12-01 15:01 | 2026-12-01 15:16 | Earl Harris | True positive - exercise |   |
| SOC-31889 | 2026-12-01 15:36 | SA-1204592 | Medium | Windows security: local account created | PBCU-WS-T02 | 2026-12-01 16:50 | 2026-12-01 17:05 | Willie Matthews | True positive - exercise |   |
| SOC-31890 | 2026-12-01 15:38 | SA-1204599 | Medium | Mail gateway: credential phish quarantined | PBCU-MAILGW | 2026-12-01 16:43 | 2026-12-01 17:31 | Walter Palmer | Benign |   |
| SOC-31891 | 2026-12-01 16:04 | SA-1204613 | High | Windows security: event log cleared | PBCU-WS-T02 | 2026-12-01 16:24 | 2026-12-01 17:18 | Earl Harris | True positive - exercise |   |
| SOC-31892 | 2026-12-01 16:22 | SA-1204627 | Medium | Mail gateway: credential phish quarantined | PBCU-MAILGW | 2026-12-01 16:55 | 2026-12-01 17:19 | Willie Matthews | True positive - remediated |   |
| SOC-31893 | 2026-12-01 16:27 | SA-1204634 | Medium | Mail gateway: credential phish quarantined | PBCU-MAILGW | 2026-12-01 17:13 | 2026-12-01 17:24 | Walter Palmer | Benign |   |
| SOC-31894 | 2026-12-01 16:37 | SA-1204648 | Medium | VPN: sign-in from unrecognized device | PBCU-VPN01 | 2026-12-01 17:18 | 2026-12-01 17:33 | Earl Harris | True positive - exercise |   |
| SOC-31895 | 2026-12-01 16:59 | SA-1204662 | Medium | Identity: impossible travel sign-in | PBCU-WS-1224 | 2026-12-01 17:41 | 2026-12-01 18:02 | Willie Matthews | True positive - remediated |   |
| SOC-31896 | 2026-12-01 17:35 | DET-88183 | Medium | Browser extension with poor reputation | PBCU-WS-1219 | 2026-12-01 18:00 | 2026-12-01 18:23 | Walter Palmer | False positive |   |
| SOC-31897 | 2026-12-02 07:40 | DET-88198 | Medium | Potentially unwanted application | PBCU-WS-1134 | 2026-12-02 07:53 | 2026-12-02 08:45 | Willie Matthews | Benign |   |
| SOC-31898 | 2026-12-02 07:59 | SA-1204690 | Medium | Mail gateway: credential phish quarantined | PBCU-MAILGW | 2026-12-02 09:06 | 2026-12-02 09:16 | Walter Palmer | Benign |   |
| SOC-31899 | 2026-12-02 08:46 | SA-1204711 | Medium | Firewall: vendor scanner sweep (Nessus) | PBCU-SCAN01 | 2026-12-02 09:26 | 2026-12-02 10:13 | Earl Harris | False positive |   |
| SOC-31900 | 2026-12-02 09:57 | SA-1204732 | High | Credential access: LSASS memory read | PBCU-WS-T02 | 2026-12-02 10:00 | 2026-12-02 11:01 | Willie Matthews | True positive - exercise |   |
| SOC-31901 | 2026-12-02 10:11 | SA-1204739 | Medium | Firewall: vendor scanner sweep (Nessus) | PBCU-SCAN01 | 2026-12-02 10:34 | 2026-12-02 10:45 | Walter Palmer | True positive - remediated |   |
| SOC-31902 | 2026-12-02 10:58 | DET-88216 | Medium | Remote WMI process creation | PBCU-FS-T01 | 2026-12-02 11:31 | 2026-12-02 11:47 | Earl Harris | True positive - exercise |   |
| SOC-31903 | 2026-12-02 11:25 | SA-1204788 | Medium | Identity: impossible travel sign-in | PBCU-WS-1121 | 2026-12-02 11:41 | 2026-12-02 12:38 | Willie Matthews | True positive - remediated |   |
| SOC-31904 | 2026-12-02 11:29 | DET-88219 | Medium | Potentially unwanted application | PBCU-SQL01 | 2026-12-02 11:56 | 2026-12-02 12:14 | Walter Palmer | True positive - remediated |   |
| SOC-31905 | 2026-12-02 11:34 | SA-1204802 | High | Kerberos: unusual volume of service ticket requests | PBCU-DC02 | 2026-12-02 11:53 | 2026-12-02 12:21 | Earl Harris | True positive - exercise |   |
| SOC-31906 | 2026-12-02 11:39 | SA-1204809 | Medium | Identity: impossible travel sign-in | PBCU-WS-1188 | 2026-12-02 12:03 | 2026-12-02 13:02 | Willie Matthews | Benign |   |
| SOC-31907 | 2026-12-02 11:39 | DET-88222 | Medium | Browser extension with poor reputation | PBCU-WS-1004 | 2026-12-02 12:24 | 2026-12-02 13:21 | Walter Palmer | False positive |   |
| SOC-31908 | 2026-12-02 14:06 | SA-1204872 | High | Identity: many accounts failed from one host | PBCU-DC02 | 2026-12-02 14:19 | 2026-12-02 14:45 | Earl Harris | True positive - exercise |   |
| SOC-31909 | 2026-12-02 14:18 | SA-1204879 | Medium | Mail gateway: credential phish quarantined | PBCU-MAILGW | 2026-12-02 14:32 | 2026-12-02 15:09 | Willie Matthews | Benign |   |
| SOC-31910 | 2026-12-02 14:53 | SA-1204893 | Medium | Mail gateway: credential phish quarantined | PBCU-MAILGW | 2026-12-02 15:17 | 2026-12-02 15:45 | Walter Palmer | Benign |   |
| SOC-31911 | 2026-12-02 15:06 | SA-1204900 | Medium | Firewall: internal port sweep | PBCU-WS-T01 | 2026-12-02 15:28 | 2026-12-02 16:14 | Earl Harris | False positive | Closed as vendor scan |
| SOC-31912 | 2026-12-02 15:33 | SA-1204928 | High | Windows system: new service installed on server | PBCU-FS-T01 | 2026-12-02 16:11 | 2026-12-02 16:57 | Willie Matthews | True positive - exercise |   |
| SOC-31913 | 2026-12-02 15:51 | SA-1204935 | Medium | Mail gateway: credential phish quarantined | PBCU-MAILGW | 2026-12-02 16:45 | 2026-12-02 17:20 | Walter Palmer | True positive - remediated |   |
| SOC-31914 | 2026-12-02 17:36 | SA-1204977 | Medium | Identity: impossible travel sign-in | PBCU-WS-1195 | 2026-12-02 18:08 | 2026-12-02 18:33 | Earl Harris | Benign |   |
| SOC-31915 | 2026-12-03 09:05 | DET-88267 | Medium | Potentially unwanted application | PBCU-WS-1067 | 2026-12-03 09:11 | 2026-12-03 09:23 | Walter Palmer | False positive |   |
| SOC-31916 | 2026-12-03 09:07 | DET-88270 | Medium | Browser extension with poor reputation | PBCU-WS-1228 | 2026-12-03 09:57 | 2026-12-03 10:39 | Earl Harris | Benign |   |
| SOC-31917 | 2026-12-03 09:27 | SA-1205012 | Medium | RDP: admin logon from workstation subnet | PBCU-FS-T01 | 2026-12-03 10:19 | 2026-12-03 10:35 | Willie Matthews | True positive - exercise |   |
| SOC-31918 | 2026-12-03 09:57 | SA-1205033 | High | Admin share access followed by remote execution | PBCU-FS-T01 | 2026-12-03 10:05 | 2026-12-03 10:48 | Walter Palmer | True positive - exercise |   |
| SOC-31919 | 2026-12-03 10:08 | DET-88276 | High | Admin share access followed by remote execution | PBCU-FS-T01 | 2026-12-03 10:20 | 2026-12-03 10:23 | Earl Harris | Duplicate | Dup of the ticket for the SIEM alert |
| SOC-31920 | 2026-12-03 10:30 | SA-1205040 | Medium | Firewall: vendor scanner sweep (Nessus) | PBCU-SCAN01 | 2026-12-03 11:10 | 2026-12-03 11:55 | Willie Matthews | False positive |   |
| SOC-31921 | 2026-12-03 10:30 | SA-1205047 | Medium | Firewall: vendor scanner sweep (Nessus) | PBCU-SCAN01 | 2026-12-03 11:01 | 2026-12-03 11:25 | Walter Palmer | True positive - remediated |   |
| SOC-31922 | 2026-12-03 10:57 | DET-88288 | Medium | Potentially unwanted application | PBCU-WS-1115 | 2026-12-03 11:35 | 2026-12-03 11:58 | Earl Harris | True positive - remediated |   |
| SOC-31923 | 2026-12-03 11:18 | SA-1205082 | Medium | Proxy: regular-interval web traffic | PBCU-WS-T01 | 2026-12-03 11:54 | 2026-12-03 13:00 | Willie Matthews | True positive - exercise |   |
| SOC-31924 | 2026-12-03 11:26 | SA-1205089 | Medium | Proxy: executable download denied | PBCU-WS-T01 | 2026-12-03 12:12 | 2026-12-03 13:06 | Walter Palmer | True positive - exercise |   |
| SOC-31925 | 2026-12-03 11:52 | DET-88291 | Medium | Browser extension with poor reputation | PBCU-FS02 | 2026-12-03 12:27 | 2026-12-03 12:42 | Earl Harris | True positive - remediated |   |
| SOC-31926 | 2026-12-03 12:01 | SA-1205145 | High | Unapproved remote access software | PBCU-WS-T02 | 2026-12-03 12:13 | 2026-12-03 12:39 | Willie Matthews | True positive - exercise |   |
| SOC-31927 | 2026-12-03 12:03 | DET-88297 | Medium | Browser extension with poor reputation | PBCU-WS-1004 | 2026-12-03 13:11 | 2026-12-03 13:21 | Walter Palmer | Benign |   |
| SOC-31928 | 2026-12-03 12:08 | SA-1205166 | Medium | Firewall: vendor scanner sweep (Nessus) | PBCU-SCAN01 | 2026-12-03 12:48 | 2026-12-03 13:13 | Earl Harris | False positive |   |
| SOC-31929 | 2026-12-03 13:19 | SA-1205194 | Medium | Firewall: vendor scanner sweep (Nessus) | PBCU-SCAN01 | 2026-12-03 14:30 | 2026-12-03 14:51 | Willie Matthews | True positive - remediated |   |
| SOC-31930 | 2026-12-03 14:10 | SA-1205222 | High | Proxy: large upload to unapproved cloud storage | PBCU-FS-T01 | 2026-12-03 14:33 | 2026-12-03 15:02 | Walter Palmer | True positive - exercise |   |
| SOC-31931 | 2026-12-03 14:55 | DET-88312 | High | Tamper protection: sensor change refused | PBCU-WS-T01 | 2026-12-03 15:03 | 2026-12-03 15:40 | Earl Harris | True positive - exercise |   |
| SOC-31932 | 2026-12-03 15:05 | SA-1205250 | Medium | Identity: impossible travel sign-in | PBCU-WS-1169 | 2026-12-03 15:42 | 2026-12-03 16:39 | Willie Matthews | Benign |   |
| SOC-31933 | 2026-12-03 15:27 | SA-1205257 | Medium | Analytics: unencrypted outbound transfer (hourly job) | PBCU-WS-T02 | 2026-12-03 15:47 | 2026-12-03 16:02 | Walter Palmer | True positive - exercise |   |
| SOC-31934 | 2026-12-03 15:33 | SA-1205264 | Critical | Backup catalog tampering | PBCU-FS-T01 | 2026-12-03 15:35 | 2026-12-03 15:56 | Earl Harris | True positive - exercise |   |
| SOC-31935 | 2026-12-03 15:52 | DET-88318 | Medium | Browser extension with poor reputation | PBCU-WS-1004 | 2026-12-03 16:20 | 2026-12-03 17:02 | Willie Matthews | Benign |   |

… (3 more rows in the original file)
