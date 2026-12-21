# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## R2\_navigator\_layer.json

[Open the file](output/R2_navigator_layer.json) · JSON data, 9 KB

```
{
  "name": "PBCU purple team - Round 2 (Dec 2026)",
  "versions": {
    "attack": "17",
    "navigator": "5.1.0",
    "layer": "4.5"
  },
  "domain": "enterprise-attack",
  "description": "Outcome per technique, Round 2, December 1-3, 2026. Score = points (test plan section 5).",
  "sorting": 0,
  "hideDisabled": false,
  "techniques": [
    {
      "techniqueID": "T1566.001",
      "tactic": "initial-access",
      "score": 3,
      "color": "#2e7d32",
      "comment": "PB-01: Blocked",
      "enabled": true,
      "showSubtechniques": true
    },
    {
      "techniqueID": "T1566.002",
      "tactic": "initial-access",
      "score": 2,
      "color": "#8bc34a",
      "comment": "PB-02: Alerted",
      "enabled": true,
      "showSubtechniques": true
    },
    {
      "techniqueID": "T1078.002",
      "tactic": "initial-access",
      "score": 1,
      "color": "#ffb300",
      "comment": "PB-03: Logged",
      "enabled": true,
      "showSubtechniques": true
    },
    {
      "techniqueID": "T1133",
      "tactic": "initial-access",
      "score": 2,
      "color": "#8bc34a",
      "comment": "PB-04: Alerted",
      "enabled": true,
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1059.001",
      "tactic": "execution",
      "score": 3,
      "color": "#2e7d32",
      "comment": "PB-05: Blocked",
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
      "score": 2,
      "color": "#8bc34a",
      "comment": "PB-08: Alerted",
      "enabled": true,
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1053.005",
      "tactic": "persistence",
      "score": 2,
      "color": "#8bc34a",
      "comment": "PB-09: Alerted",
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
      "score": 2,
      "color": "#8bc34a",
      "comment": "PB-13: Alerted",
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
      "score": 0,
      "color": "#d32f2f",
      "comment": "PB-17: None",
      "enabled": true,
      "showSubtechniques": true
    },
    {
      "techniqueID": "T1027",
      "tactic": "defense-evasion",
      "score": 1,
      "color": "#ffb300",
      "comment": "PB-18: Logged",
      "enabled": true,
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1003.001",
      "tactic": "credential-access",
      "score": 2,
      "color": "#8bc34a",
      "comment": "PB-19: Alerted",
      "enabled": true,
      "showSubtechniques": true
    },
    {
      "techniqueID": "T1558.003",
      "tactic": "credential-access",
      "score": 2,
      "color": "#8bc34a",
      "comment": "PB-20: Alerted",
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
      "color": "#bdbdbd",
      "comment": "PB-22: Not run",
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
      "score": 1,
      "color": "#ffb300",
      "comment": "PB-24: Logged",
      "enabled": true,
      "showSubtechniques": true
    },
    {
      "techniqueID": "T1482",
      "tactic": "discovery",
      "score": 2,
      "color": "#8bc34a",
      "comment": "PB-25: Alerted",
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
      "score": 2,
      "color": "#8bc34a",
      "comment": "PB-28: Alerted",
      "enabled": true,
      "showSubtechniques": true
    },
    {
      "techniqueID": "T1021.002",
      "tactic": "lateral-movement",
      "score": 2,
      "color": "#8bc34a",
      "comment": "PB-29: Alerted",
      "enabled": true,
      "showSubtechniques": true
    },
    {
      "techniqueID": "T1570",
      "tactic": "lateral-movement",
      "score": 1,
      "color": "#ffb300",
      "comment": "PB-30: Logged",
      "enabled": true,
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1071.001",
      "tactic": "command-and-control",
      "score": 2,
      "color": "#8bc34a",
      "comment": "PB-31: Alerted",
      "enabled": true,
      "showSubtechniques": true
    },
    {
      "techniqueID": "T1219",
      "tactic": "command-and-control",
      "score": 3,
      "color": "#2e7d32",
      "comment": "PB-32: Blocked",
      "enabled": true,
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1105",
      "tactic": "command-and-control",
      "score": 3,
      "color": "#2e7d32",
      "comment": "PB-33: Blocked",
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
      "score": 2,
      "color": "#8bc34a",
      "comment": "PB-35: Alerted",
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
      "score": 3,
      "color": "#2e7d32",
      "comment": "PB-37: Blocked",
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

## R2\_scorecard\_Dec2026.xlsx

[Open the file](output/R2_scorecard_Dec2026.xlsx) · Excel workbook, 22 KB

**Sheet: Case scores**

| Palo Brea Credit Union - Purple team exercise, Round 2 (December 1-3, 2026) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Prepared by Ocotillo Assurance Group. Times are Arizona time (MST). Scoring per test plan section 5. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| For Logged cases, Alert ID is the record or late alert behind the score; first alert and timing stay blank, as in Round 1. Columns P-Q carry the Round 1 result for the Summary change figures. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Technique ID | Technique | Tactic | Run start | Outcome | Points | First alert | Alert ID | Min to alert | Alert within 15 min | Ticket | Min to triage | Triage met | Note | Round 1 outcome |
| PB-01 | T1566.001 | Phishing: Spearphishing Attachment | Initial Access | 2026-12-01 08:45 | Blocked | 3 |   | SA-1204445 |   |   |   |   |   | Held at the mail gateway 0.4 min after start. The record is Low, so there is no alert time and no ticket; left out of the timing figures. | Alerted |
| PB-02 | T1566.002 | Phishing: Spearphishing Link | Initial Access | 2026-12-01 09:19 | Alerted | 2 | 2026-12-01 09:25 | SA-1204466 | 6.2 | Y | SOC-31879 | 24.1 | Y | Message was delivered with the link rewritten (SA-1204452, Informational). The alert came on the click. | None |
| PB-03 | T1078.002 | Valid Accounts: Domain Accounts | Initial Access | 2026-12-02 08:45 | Logged | 1 |   | SA-1204718 |   |   |   |   |   | Informational logon record on FS-T01 only. The off-hours pattern was not simulated, so an off-hours rule would not have been tested. | None |
| PB-04 | T1133 | External Remote Services | Initial Access | 2026-12-01 16:33 | Alerted | 2 | 2026-12-01 16:37 | SA-1204648 | 4.2 | Y | SOC-31894 | 40.7 | Y |   | Logged |
| PB-05 | T1059.001 | Command and Scripting Interpreter: PowerShell | Execution | 2026-12-01 10:56 | Blocked | 3 | 2026-12-01 10:56 | DET-88138 | 0.5 | Y | SOC-31882 | 8.8 | Y | Scored on the re-run (R2-205). First run R2-204 voided: pt.user1 was locked out. SIEM copy SA-1204487. Triage now met. | Alerted |
| PB-06 | T1059.003 | Command and Scripting Interpreter: Windows Command Shell | Execution | 2026-12-01 11:27 | Logged | 1 |   | DET-88141 |   |   |   |   |   | EDR record, Informational. Same as September. | Logged |
| PB-07 | T1204.002 | User Execution: Malicious File | Execution | 2026-12-01 09:49 | Blocked | 3 | 2026-12-01 09:49 | DET-88135 | 0.3 | Y | SOC-31881 | 12.1 | Y | SIEM copy SA-1204480. Triage now met. | Blocked |
| PB-08 | T1047 | Windows Management Instrumentation | Execution | 2026-12-02 10:54 | Alerted | 2 | 2026-12-02 10:58 | DET-88216 | 3.8 | Y | SOC-31902 | 33 | Y | Not run in September, so left out of the like-for-like change. No SIEM copy in the export; ticket was opened from the EDR alert. | Not run |
| PB-09 | T1053.005 | Scheduled Task/Job: Scheduled Task | Persistence | 2026-12-01 12:00 | Alerted | 2 | 2026-12-01 12:03 | DET-88144 | 2.2 | Y | SOC-31884 | 26.8 | Y | SIEM copy SA-1204508. | Logged |
| PB-10 | T1136.001 | Create Account: Local Account | Persistence | 2026-12-01 15:30 | Alerted | 2 | 2026-12-01 15:36 | SA-1204592 | 5.5 | Y | SOC-31889 | 74 | N | TRIAGE SLIPPED. Acknowledged in 74.0 min against a 60 min target; September was 58.0 and met. | Alerted |
| PB-11 | T1547.001 | Boot or Logon Autostart Execution: Registry Run Keys / Startup Folder | Persistence | 2026-12-01 14:56 | Logged | 1 |   | DET-88162 |   |   |   |   |   | EDR record, Low. Same as September. | Logged |
| PB-12 | T1543.003 | Create or Modify System Process: Windows Service | Persistence | 2026-12-02 15:28 | Alerted | 2 | 2026-12-02 15:33 | SA-1204928 | 4.7 | Y | SOC-31912 | 38.1 | N | TRIAGE SLIPPED. Acknowledged in 38.1 min against a 30 min target (High); September was 10.8 and met. The alert itself was faster (12.6 to 4.7 min). | Alerted |
| PB-13 | T1548.002 | Abuse Elevation Control Mechanism: Bypass User Account Control | Privilege Escalation | 2026-12-01 13:22 | Alerted | 2 | 2026-12-01 13:23 | DET-88153 | 1.7 | Y | SOC-31886 | 16.7 | Y | Detected, not stopped. No SIEM copy in the export; ticket was opened from the EDR alert. | None |
| PB-14 | T1134.001 | Access Token Manipulation: Token Impersonation/Theft | Privilege Escalation | 2026-12-02 10:22 | None | 0 |   |   |   |   |   |   |   | Nothing attributable in EDR or SIEM. DET-88213 (10:33, same host and account) is the late quarantine of the PB-19 test binary, not a detection of this case. | None |
| PB-15 | T1562.001 | Impair Defenses: Disable or Modify Tools | Defense Evasion | 2026-12-03 14:55 | Blocked | 3 | 2026-12-03 14:55 | DET-88312 | 0.3 | Y | SOC-31931 | 7.8 | Y | No SIEM copy in the export; ticket was opened from the EDR alert. Triage now met. | Blocked |
| PB-16 | T1070.001 | Indicator Removal: Clear Windows Event Logs | Defense Evasion | 2026-12-01 16:01 | Alerted | 2 | 2026-12-01 16:03 | SA-1204613 | 2.5 | Y | SOC-31891 | 20.8 | Y | Triage now met. | Alerted |
| PB-17 | T1218.011 | System Binary Proxy Execution: Rundll32 | Defense Evasion | 2026-12-01 14:26 | None | 0 |   |   |   |   |   |   |   | SLIPPED, Logged to None. Same simulator as September, when EDR wrote an Informational record; this time nothing. Check that WS-T01 still records rundll32 activity. SA-1204564 (14:41) fired after this case but belongs to PB-18. | Logged |
| PB-18 | T1027 | Obfuscated Files or Information | Defense Evasion | 2026-12-01 13:54 | Logged | 1 |   | SA-1204564 |   |   | SOC-31888 |   |   | Late alert: 47.2 min after start, past the 30 min limit. The rule runs as an hourly job. Ticket acknowledged 20.0 min after the alert. | None |
| PB-19 | T1003.001 | OS Credential Dumping: LSASS Memory | Credential Access | 2026-12-02 09:52 | Alerted | 2 | 2026-12-02 09:54 | DET-88210 | 2.1 | Y | SOC-31900 | 6.3 | Y | SLIPPED, Blocked to Alerted. EDR saw the LSASS read but did not stop it. The quarantine (DET-88213, 10:33) was cleanup of the test binary 22.2 min after the case ended, so it is not a block. Check the EDR prevention setting for this rule. SIEM copy SA-1204732. | Blocked |
| PB-20 | T1558.003 | Steal or Forge Kerberos Tickets: Kerberoasting | Credential Access | 2026-12-02 11:25 | Alerted | 2 | 2026-12-02 11:34 | SA-1204802 | 8.9 | Y | SOC-31905 | 19 | Y |   | None |
| PB-21 | T1110.003 | Brute Force: Password Spraying | Credential Access | 2026-12-02 13:54 | Alerted | 2 | 2026-12-02 14:06 | SA-1204872 | 11.5 | Y | SOC-31908 | 13.7 | Y | Alert slower than September (8.6 to 11.5 min) but inside target. Failed logon recorded at 0.7 min (SA-1204865, Informational). Triage now met. | Alerted |
| PB-22 | T1003.003 | OS Credential Dumping: NTDS | Credential Access |   | Not run |   |   |   |   |   |   |   |   | Not run. DC02 was held by patch change CHG0020288 on December 3. Alerted in September. In the January retest. | Alerted |
| PB-23 | T1555.003 | Credentials from Password Stores: Credentials from Web Browsers | Credential Access | 2026-12-02 09:17 | None | 0 |   |   |   |   |   |   |   | Nothing attributable in EDR or SIEM. Same as September. | None |
| PB-24 | T1087.002 | Account Discovery: Domain Account | Discovery | 2026-12-02 11:58 | Logged | 1 |   | SA-1204816 |   |   |   |   |   | Directory query record, Informational. | None |
| PB-25 | T1482 | Domain Trust Discovery | Discovery | 2026-12-02 13:19 | Alerted | 2 | 2026-12-02 13:22 | DET-88228 | 3.1 | Y |   |   | N | NO TICKET. The EDR alert has no SIEM copy in the export and no ticket was opened, so triage counts as not met. | None |
| PB-26 | T1018 | Remote System Discovery | Discovery | 2026-12-02 14:25 | None | 0 |   |   |   |   |   |   |   | Nothing attributable in EDR or SIEM. Same as September. | None |
| PB-27 | T1046 | Network Service Discovery | Discovery | 2026-12-02 14:58 | Alerted | 2 | 2026-12-02 15:06 | SA-1204900 | 7.8 | Y | SOC-31911 | 21.8 | N | TRIAGE SLIPPED. Acknowledged in 21.8 min but closed as False positive ("Closed as vendor scan"). The source was WS-T01 under pt.user1, not the scanner PBCU-SCAN01. Met in September. | Alerted |
| PB-28 | T1021.001 | Remote Services: Remote Desktop Protocol | Lateral Movement | 2026-12-03 09:17 | Alerted | 2 | 2026-12-03 09:27 | SA-1205012 | 9.5 | Y | SOC-31917 | 52.2 | Y | Scored on the re-run (R2-228). First run R2-227 voided: FS-T01 rebooted. Its logon record SA-1204991 is not counted. | Logged |
| PB-29 | T1021.002 | Remote Services: SMB/Windows Admin Shares | Lateral Movement | 2026-12-03 09:52 | Alerted | 2 | 2026-12-03 09:54 | DET-88276 | 1.9 | Y | SOC-31918 | 10.7 | Y | SIEM copy SA-1205033, which the ticket is linked to. SOC-31919 was opened on the EDR alert and closed as Duplicate. | Logged |
| PB-30 | T1570 | Lateral Tool Transfer | Lateral Movement | 2026-12-03 10:23 | Logged | 1 |   | DET-88279 |   |   |   |   |   | EDR record, Low. | None |
| PB-31 | T1071.001 | Application Layer Protocol: Web Protocols | Command and Control | 2026-12-03 10:55 | Alerted | 2 | 2026-12-03 11:18 | SA-1205082 | 22.3 | N | SOC-31923 | 36.1 | Y | Alert missed the 15 min target. Proxy recorded the traffic at 1.0 min (SA-1205068, Informational). | Logged |
| PB-32 | T1219 | Remote Access Tools | Command and Control | 2026-12-03 11:57 | Blocked | 3 | 2026-12-03 11:58 | DET-88294 | 0.7 | Y | SOC-31926 | 14.8 | Y | SIEM copy SA-1205145. | None |
| PB-33 | T1105 | Ingress Tool Transfer | Command and Control | 2026-12-03 11:25 | Blocked | 3 | 2026-12-03 11:26 | SA-1205089 | 0.6 | Y | SOC-31924 | 46.7 | Y | Proxy refused the download. | Alerted |
| PB-34 | T1560.001 | Archive Collected Data: Archive via Utility | Collection | 2026-12-03 13:22 | None | 0 |   |   |   |   |   |   |   | Nothing attributable in EDR or SIEM. Same as September. | None |
| PB-35 | T1567.002 | Exfiltration Over Web Service: Exfiltration to Cloud Storage | Exfiltration | 2026-12-03 13:51 | Alerted | 2 | 2026-12-03 14:10 | SA-1205222 | 19.4 | N | SOC-31930 | 22.8 | Y | Alert missed the 15 min target and came 6.0 min after the case had ended. | None |
| PB-36 | T1048.003 | Exfiltration Over Alternative Protocol: Exfiltration Over Unencrypted Non-C2 Protocol | Exfiltration | 2026-12-03 14:25 | Logged | 1 |   | SA-1205257 |   |   | SOC-31933 |   |   | Late alert: 62.4 min after start, from an hourly job. The FTP session was allowed out (SA-1205236, Informational). Ticket acknowledged 20.0 min after the alert. | Logged |
| PB-37 | T1490 | Inhibit System Recovery | Impact | 2026-12-03 15:29 | Blocked | 3 | 2026-12-03 15:30 | DET-88315 | 0.3 | Y | SOC-31934 | 5.2 | Y | SIEM copy SA-1205264. | Alerted |
| PB-38 | T1486 | Data Encrypted for Impact | Impact | 2026-12-03 15:59 | Blocked | 3 | 2026-12-03 16:00 | DET-88321 | 1.3 | Y | SOC-31936 | 4.1 | Y | SIEM copy SA-1205278. | Blocked |

… (more columns in the original file)

**Sheet: Summary**

| Round 2 summary |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Palo Brea Credit Union purple team exercise, December 1-3, 2026 |   |   |   |   |   |   |   |   |   | Change from Round 1 |   | Only cases run in both rounds |   |   |
| Tactic | Cases | Run | Blocked | Alerted | Logged | None | Not run | Points | Score % | Round 1 score % | Change (points) | Round 2 score % | Round 1 score % | Change (points) |
| Initial Access | 4 | 4 | 1 | 2 | 1 | 0 | 0 | 8 | 0.6667 | 0.25 | 41.6667 | 0.6667 | 0.25 | 41.6667 |
| Execution | 4 | 4 | 2 | 1 | 1 | 0 | 0 | 9 | 0.75 | 0.6667 | 8.3333 | 0.7778 | 0.6667 | 11.1111 |
| Persistence | 4 | 4 | 0 | 3 | 1 | 0 | 0 | 7 | 0.5833 | 0.5 | 8.3333 | 0.5833 | 0.5 | 8.3333 |
| Privilege Escalation | 2 | 2 | 0 | 1 | 0 | 1 | 0 | 2 | 0.3333 | 0 | 33.3333 | 0.3333 | 0 | 33.3333 |
| Defense Evasion | 4 | 4 | 1 | 1 | 1 | 1 | 0 | 6 | 0.5 | 0.5 | 0 | 0.5 | 0.5 | 0 |
| Credential Access | 5 | 4 | 0 | 3 | 0 | 1 | 1 | 6 | 0.5 | 0.4667 | 3.3333 | 0.5 | 0.4167 | 8.3333 |
| Discovery | 4 | 4 | 0 | 2 | 1 | 1 | 0 | 5 | 0.4167 | 0.1667 | 25 | 0.4167 | 0.1667 | 25 |
| Lateral Movement | 3 | 3 | 0 | 2 | 1 | 0 | 0 | 5 | 0.5556 | 0.2222 | 33.3333 | 0.5556 | 0.2222 | 33.3333 |
| Command and Control | 3 | 3 | 2 | 1 | 0 | 0 | 0 | 8 | 0.8889 | 0.3333 | 55.5556 | 0.8889 | 0.3333 | 55.5556 |
| Collection | 1 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Exfiltration | 2 | 2 | 0 | 1 | 1 | 0 | 0 | 3 | 0.5 | 0.1667 | 33.3333 | 0.5 | 0.1667 | 33.3333 |
| Impact | 2 | 2 | 2 | 0 | 0 | 0 | 0 | 6 | 1 | 0.8333 | 16.6667 | 1 | 0.8333 | 16.6667 |
| All cases | 38 | 37 | 8 | 17 | 7 | 5 | 1 | 65 | 0.5856 | 0.3694 | 21.6216 | 0.5833 | 0.3611 | 22.2222 |
| Timing and triage | Round 2 | Round 1 | Change |   |   |   |   |   |   |   |   |   |   |   |
| Median minutes to alert | 2.8 | 10.3 | -7.5 |   |   |   |   |   |   |   |   |   |   |   |
| Alerts within 15 min | 0.9167 | 0.7143 | 20.2381 |   |   |   |   |   |   |   |   |   |   |   |
| Triage met | 0.8333 | 0.5714 | 26.1905 |   |   |   |   |   |   |   |   |   |   |   |
| Score % = points / (3 x cases run). Blocked 3, Alerted 2, Logged 1, None 0. Changes in score are percentage points. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Each round ran 37 of the 38 cases. PB-08 (Execution) was not run in Round 1. PB-22 (Credential Access) was not run in Round 2; the domain controller was held for patching. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Of the 36 cases run in both rounds, 19 scored higher, 15 the same and 2 lower. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Scored lower than Round 1: PB-17 Rundll32 (Logged to None) and PB-19 LSASS Memory (Blocked to Alerted). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Timing and triage cover the 24 Blocked or Alerted cases with an alert time (14 in Round 1). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Triage target: ticket acknowledged in 30 min for High and Critical, 60 for Medium, and not closed as a false positive. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 14 cases go to retest on January 12-13, 2027. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Retest run sheet**

| January 2027 retest run sheet |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Test plan section 7, change record CHG0020417. Times are Arizona time (MST). One case at a time, 15 minutes clear between cases. Blocked or Alerted passes, except PB-19, which must be Blocked. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tuesday morning is not used: PB-03 is first in order and needs WS-T02, which is being reimaged until 13:00. Before 13:00, confirm the EDR sensor, its policy and log forwarding are working on the rebuilt WS-T02. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run order | Date | Start (MST) | End (MST) | Case | Technique ID | Technique | Source host | Target host | Test account | Planned min | Reason for retest | Log source | Pass condition | Change record note |
| 1 | 2027-01-12 | 13:00 | 13:20 | PB-03 | T1078.002 | Valid Accounts: Domain Accounts | PBCU-WS-T02 | PBCU-FS-T01 | pt.user2 | 20 | Logged | SIEM: Windows logon, PBCU-FS-T01 | Medium or higher alert for first use of pt.user2 on FS-T01, by 13:30. Informational in Round 2 (SA-1204718). | WS-T02 is released at 13:00 (condition 3) |
| 2 | 2027-01-12 | 13:35 | 13:50 | PB-06 | T1059.003 | Command and Scripting Interpreter: Windows Command Shell | PBCU-WS-T01 | - | pt.user1 | 15 | Logged | EDR: PBCU-WS-T01 | Medium or higher alert for the command shell started by an Office process, by 14:05; or an EDR block by 13:50. Informational in Round 2 (DET-88141). |   |
| 3 | 2027-01-12 | 14:05 | 14:25 | PB-11 | T1547.001 | Boot or Logon Autostart Execution: Registry Run Keys / Startup Folder | PBCU-WS-T02 | - | pt.user2 | 20 | Logged | EDR: PBCU-WS-T02 | Medium or higher alert for the autostart registry value, by 14:35; or an EDR block by 14:25. Low in Round 2 (DET-88162). |   |
| 4 | 2027-01-12 | 14:40 | 15:05 | PB-14 | T1134.001 | Access Token Manipulation: Token Impersonation/Theft | PBCU-WS-T02 | - | pt.admin1 | 25 | None | EDR: PBCU-WS-T02 | Medium or higher alert for token impersonation by pt.admin1, by 15:10; or an EDR block by 15:05. No record in either round. |   |
| 5 | 2027-01-12 | 15:20 | 15:40 | PB-17 | T1218.011 | System Binary Proxy Execution: Rundll32 | PBCU-WS-T01 | - | pt.user1 | 20 | None, and lower than Round 1 (Logged) | EDR: PBCU-WS-T01 | Medium or higher alert for the rundll32 proxy execution, by 15:50; or an EDR block by 15:40. A Low or Informational record only gets back to September. |   |
| 6 | 2027-01-13 | 09:00 | 09:20 | PB-18 | T1027 | Obfuscated Files or Information | PBCU-WS-T01 | - | pt.user1 | 20 | Logged (alert at 47.2 min) | SIEM: Analytics, encoded content rule, PBCU-WS-T01 | Medium or higher alert by 09:30. The rule is an hourly job, so it must run more often or EDR must raise the alert. |   |
| 7 | 2027-01-13 | 09:35 | 10:00 | PB-19 | T1003.001 | OS Credential Dumping: LSASS Memory | PBCU-WS-T02 | - | pt.admin1 | 25 | Lower than Round 1 (Blocked to Alerted) | EDR: PBCU-WS-T02 | EDR blocks the LSASS memory read by 10:00. An alert without a block, or a later quarantine, does not pass. |   |
| 8 | 2027-01-13 | 10:15 | 10:35 | PB-23 | T1555.003 | Credentials from Password Stores: Credentials from Web Browsers | PBCU-WS-T02 | - | pt.user2 | 20 | None | EDR: PBCU-WS-T02 | Medium or higher alert for access to the browser credential store, by 10:45; or an EDR block by 10:35. No record in either round. |   |
| 9 | 2027-01-13 | 10:50 | 11:10 | PB-26 | T1018 | Remote System Discovery | PBCU-WS-T02 | - | pt.user2 | 20 | None | EDR: PBCU-WS-T02 | Medium or higher alert for remote system discovery by pt.user2, by 11:20; or an EDR block by 11:10. No record in either round. |   |
| 10 | 2027-01-13 | 11:25 | 11:50 | PB-30 | T1570 | Lateral Tool Transfer | PBCU-WS-T01 | PBCU-FS-T01 | pt.admin1 | 25 | Logged | EDR: PBCU-FS-T01 | Medium or higher alert for the executable written over the share, by 11:55; or an EDR block by 11:50. Low in Round 2 (DET-88279). | FS-T01 backup 09:00-10:00 avoided (condition 4) |
| 11 | 2027-01-13 | 13:00 | 13:20 | PB-24 | T1087.002 | Account Discovery: Domain Account | PBCU-WS-T01 | PBCU-DC02 | pt.user1 | 20 | Logged | SIEM: Identity, PBCU-DC02 | Medium or higher alert for domain group enumeration by pt.user1, by 13:30. Informational in Round 2 (SA-1204816). | Out of case order: DC02 open 13:00-15:00 only (condition 1) |
| 12 | 2027-01-13 | 13:35 | 14:15 | PB-22 | T1003.003 | OS Credential Dumping: NTDS | PBCU-DC02 | - | pt.admin1 | 40 | Not run (DC02 held by CHG0020288) | SIEM: backup monitoring, PBCU-DC02 | Medium or higher alert for the NTDS copy, by 14:05. Backup monitoring raised it in September (SA-1098977, 14.0 min). | Out of case order: last DC02 case (conditions 1, 2). Server team snapshot finished before 13:35; note its time so its own alerts are not credited to the case |
| 13 | 2027-01-13 | 14:30 | 14:50 | PB-34 | T1560.001 | Archive Collected Data: Archive via Utility | PBCU-FS-T01 | - | pt.admin1 | 20 | None | EDR: PBCU-FS-T01 | Medium or higher alert for archiving by a command-line utility, by 15:00; or an EDR block by 14:50. No record in either round. |   |
| 14 | 2027-01-13 | 15:05 | 15:25 | PB-36 | T1048.003 | Exfiltration Over Alternative Protocol: Exfiltration Over Unencrypted Non-C2 Protocol | PBCU-WS-T02 | - | pt.user2 | 20 | Logged (alert at 62.4 min) | SIEM: Firewall and Analytics, PBCU-WS-T02 | Medium or higher alert for the outbound FTP transfer, by 15:35; or a firewall block by 15:25. The hourly Analytics job is too slow to pass; the session itself was only Informational (SA-1205236). |   |
