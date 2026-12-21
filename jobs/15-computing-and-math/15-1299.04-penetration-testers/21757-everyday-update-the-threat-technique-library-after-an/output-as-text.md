# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## IR-2026-014\_layer.json

[Open the file](output/IR-2026-014_layer.json) · JSON data, 8 KB

```
{
  "name": "IR-2026-014",
  "versions": {
    "attack": "17",
    "navigator": "5.1.0",
    "layer": "4.5"
  },
  "domain": "enterprise-attack",
  "description": "Techniques seen in IR-2026-014 (April 2026). TTP Library v3.5. TLP:AMBER",
  "filters": {
    "platforms": [
      "Windows",
      "Office Suite",
      "Identity Provider",
      "ESXi"
    ]
  },
  "sorting": 0,
  "layout": {
    "layout": "side",
    "aggregateFunction": "average",
    "showID": true,
    "showName": true,
    "showAggregateScores": false,
    "countUnscored": false,
    "expandedSubtechniques": "annotated"
  },
  "hideDisabled": false,
  "techniques": [
    {
      "techniqueID": "T1021.002",
      "tactic": "lateral-movement",
      "color": "#9CC5D8",
      "comment": "TTP-0018",
      "enabled": true,
      "metadata": [],
      "links": [],
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1021.004",
      "tactic": "lateral-movement",
      "color": "#EDAE49",
      "comment": "TTP-0073",
      "enabled": true,
      "metadata": [],
      "links": [],
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1036.005",
      "tactic": "defense-evasion",
      "color": "#9CC5D8",
      "comment": "TTP-0037",
      "enabled": true,
      "metadata": [],
      "links": [],
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1059.001",
      "tactic": "execution",
      "color": "#9CC5D8",
      "comment": "TTP-0002",
      "enabled": true,
      "metadata": [],
      "links": [],
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1069.002",
      "tactic": "discovery",
      "color": "#9CC5D8",
      "comment": "TTP-0005",
      "enabled": true,
      "metadata": [],
      "links": [],
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1070.001",
      "tactic": "defense-evasion",
      "color": "#9CC5D8",
      "comment": "TTP-0020",
      "enabled": true,
      "metadata": [],
      "links": [],
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1071.001",
      "tactic": "command-and-control",
      "color": "#9CC5D8",
      "comment": "TTP-0012",
      "enabled": true,
      "metadata": [],
      "links": [],
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1082",
      "tactic": "discovery",
      "color": "#9CC5D8",
      "comment": "TTP-0003",
      "enabled": true,
      "metadata": [],
      "links": [],
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1105",
      "tactic": "command-and-control",
      "color": "#EDAE49",
      "comment": "TTP-0060, TTP-0066",
      "enabled": true,
      "metadata": [],
      "links": [],
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1114.002",
      "tactic": "collection",
      "color": "#9CC5D8",
      "comment": "TTP-0042",
      "enabled": true,
      "metadata": [],
      "links": [],
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1219.001",
      "tactic": "command-and-control",
      "color": "#D1495B",
      "comment": "TTP-0069",
      "enabled": true,
      "metadata": [],
      "links": [],
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1219.002",
      "tactic": "command-and-control",
      "color": "#EDAE49",
      "comment": "TTP-0064",
      "enabled": true,
      "metadata": [],
      "links": [],
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1482",
      "tactic": "discovery",
      "color": "#9CC5D8",
      "comment": "TTP-0004",
      "enabled": true,
      "metadata": [],
      "links": [],
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1489",
      "tactic": "impact",
      "color": "#EDAE49",
      "comment": "TTP-0076",
      "enabled": true,
      "metadata": [],
      "links": [],
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1490",
      "tactic": "impact",
      "color": "#EDAE49",
      "comment": "TTP-0072, TTP-0075",
      "enabled": true,
      "metadata": [],
      "links": [],
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1528",
      "tactic": "credential-access",
      "color": "#D1495B",
      "comment": "TTP-0063",
      "enabled": true,
      "metadata": [],
      "links": [],
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1547.001",
      "tactic": "persistence",
      "color": "#9CC5D8",
      "comment": "TTP-0015",
      "enabled": true,
      "metadata": [],
      "links": [],
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1555",
      "tactic": "credential-access",
      "color": "#EDAE49",
      "comment": "TTP-0070",
      "enabled": true,
      "metadata": [],
      "links": [],
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1558.003",
      "tactic": "credential-access",
      "color": "#9CC5D8",
      "comment": "TTP-0016",
      "enabled": true,
      "metadata": [],
      "links": [],
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1560.001",
      "tactic": "collection",
      "color": "#9CC5D8",
      "comment": "TTP-0031",
      "enabled": true,
      "metadata": [],
      "links": [],
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1562.006",
      "tactic": "defense-evasion",
      "color": "#D1495B",
      "comment": "TTP-0068",
      "enabled": true,
      "metadata": [],
      "links": [],
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1564.008",
      "tactic": "defense-evasion",
      "color": "#9CC5D8",
      "comment": "TTP-0041",
      "enabled": true,
      "metadata": [],
      "links": [],
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1566.003",
      "tactic": "initial-access",
      "color": "#EDAE49",
      "comment": "TTP-0062",
      "enabled": true,
      "metadata": [],
      "links": [],
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1567.002",
      "tactic": "exfiltration",
      "color": "#EDAE49",
      "comment": "TTP-0071",
      "enabled": true,
      "metadata": [],
      "links": [],
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1574.001",
      "tactic": "persistence",
      "color": "#9CC5D8",
      "comment": "TTP-0059",
      "enabled": true,
      "metadata": [],
      "links": [],
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1649",
      "tactic": "credential-access",
      "color": "#D1495B",
      "comment": "TTP-0067",
      "enabled": true,
      "metadata": [],
      "links": [],
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1667",
      "tactic": "impact",
      "color": "#9CC5D8",
      "comment": "TTP-0058",
      "enabled": true,
      "metadata": [],
      "links": [],
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1671",
      "tactic": "persistence",
      "color": "#D1495B",
      "comment": "TTP-0065",
      "enabled": true,
      "metadata": [],
      "links": [],
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1673",
      "tactic": "discovery",
      "color": "#D1495B",
      "comment": "TTP-0074",
      "enabled": true,
      "metadata": [],
      "links": [],
      "showSubtechniques": false
    }
  ],
  "gradient": {
    "colors": [
      "#ffffff",
      "#ffffff"
    ],
    "minValue": 0,
    "maxValue": 100
  },
  "legendItems": [
    {
      "label": "New technique",
      "color": "#D1495B"
    },
    {
      "label": "New procedure",
      "color": "#EDAE49"
    },
    {
      "label": "Sighting",
      "color": "#9CC5D8"
    }
  ],
  "metadata": [
    {
      "name": "Incident",
      "value": "IR-2026-014"
    },
    {
      "name": "Library",
      "value": "3.5"
    }
  ],
  "links": [],
  "showTacticRowBackground": false,
  "tacticRowBackground": "#dddddd",
  "selectTechniquesAcrossTactics": false,
  "selectSubtechniquesWithParent": false,
  "selectVisibleTechniques": false
}
```

## TTP\_Library\_v3.5.xlsx

[Open the file](output/TTP_Library_v3.5.xlsx) · Excel workbook, 33 KB

**Sheet: Read me**

| Ashepoo Cooperative Services - Offensive Security |   |
|---|---|
| TTP Library |   |
| Version | 3.5 |
| Released | 2026-05-14 |
| Keeper | Timothy Kim |
| ATT&amp;CK version | Enterprise v17. All IDs are pinned to the "ATTACK v17" tab. Next re-pin is planned for Q3 2026. |
| Marking | TLP:AMBER - Ashepoo and member co-ops |
| What goes in | Adversary procedures we have seen ourselves in a member incident (IR-) or that a peer co-op has shared with us (SHARE-). One row per procedure. Only what the evidence shows was done, not what we think they would have done next. |
| CHANGE TYPES |   |
| New technique | No active row has this technique ID. Add a row. |
| New procedure | The technique ID already has an active row, but none of them describes this way of doing it: a different tool, feature or platform that leaves different traces. Add a row. A new file name, path, hash, domain, IP or signed host binary is not a new procedure. |
| Sighting | An active row already describes it. Do not add a row. On the existing row update Last seen, add 1 to Times seen (once per incident, however many events) and add the incident number to Sources. |
| FIELDS |   |
| TTP ID | Next free number. Never reused. Retired rows stay in the sheet and take no more sightings. |
| Tactic | The tactic the procedure served in the case, as spelled in the ATTACK v17 tab. |
| Technique ID / name | The most specific technique or sub-technique that fits. |
| Also maps to | Other techniques the same action touches. These do not get their own row. |
| Procedure | What they do and why, in one to three sentences, so that someone who was not on the case can follow it. No member names, hosts, users or indicators. |
| Tooling | Real name of the tool, not the name it was renamed to. |
| First seen / Last seen | UTC date of the activity. If it ran over several days in one incident, use the day it first happened in that incident. |
| What it looks like in logs | What Jean's team would search for. Generic, no indicators. |
| CHANGE LOG | One line per change. Evidence is file name plus record or row number, or line time for plain-text logs. Entries before v3.3 are in the archived log. |
| LAYER FILE | Each incident also gets a Navigator layer, IR-yyyy-nnn\_layer.json, with every technique seen in that incident. Colours: New technique #D1495B, New procedure #EDAE49, Sighting #9CC5D8. If one technique has more than one change type, the first in that order wins. Comment holds the TTP ID(s). "Also … |

**Sheet: Procedures**

| TTP ID | Tactic | Technique ID | Technique name | Also maps to | Procedure | Platform | Tooling | First seen | Last seen | Times seen | Sources | What it looks like in logs | Added by | Added on | State |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TTP-0001 | Initial Access | T1566.001 | Phishing: Spearphishing Attachment |   | Invoice-themed email with a macro-enabled Word document. Opening it and enabling content starts a hidden PowerShell downloader. | Windows | Word macro | 2023-03-15 | 2023-06-12 | 2 | IR-2023-004, SHARE-23-07 | WINWORD.EXE with powershell.exe or cmd.exe as a child process. | T. Kim | 2023-04-18 | Active |
| TTP-0002 | Execution | T1059.001 | Command and Scripting Interpreter: PowerShell | T1027.010; T1564.003 | Runs Base64-encoded PowerShell in a hidden window with no profile, to keep the script out of plain view on the command line. | Windows | powershell.exe | 2023-03-14 | 2026-04-15 | 8 | IR-2023-004, IR-2023-011, IR-2024-003, IR-2024-017, IR-2025-006, IR-2025-022, IR-2025-031, IR-2026-014 | EID 1 with -enc / -EncodedCommand and -w hidden. The decoded text is in 4104 if script block logging is on. | T. Kim | 2023-04-18 | Active |
| TTP-0003 | Discovery | T1082 | System Information Discovery |   | Runs systeminfo within the first hour on a new host to get OS build, domain and patch level. | Windows | systeminfo.exe | 2023-03-16 | 2026-04-14 | 5 | IR-2023-004, IR-2024-003, IR-2025-006, IR-2025-031, IR-2026-014 | EID 1 for systeminfo.exe from a parent that is not an admin shell or the RMM agent. | T. Kim | 2023-04-18 | Active |
| TTP-0004 | Discovery | T1482 | Domain Trust Discovery |   | Lists domain trusts with nltest. | Windows | nltest.exe | 2023-03-15 | 2026-04-14 | 5 | IR-2023-004, IR-2023-011, IR-2024-017, IR-2025-031, IR-2026-014 | EID 1 nltest with /domain\_trusts, usually with /all\_trusts. Almost never run by end users. | T. Kim | 2023-04-18 | Active |
| TTP-0005 | Discovery | T1069.002 | Permission Groups Discovery: Domain Groups |   | Lists members of privileged domain groups with net group "Domain Admins" /domain and similar. | Windows | net.exe, net1.exe | 2023-03-16 | 2026-04-14 | 6 | IR-2023-004, IR-2024-003, IR-2024-017, IR-2025-022, IR-2025-031, IR-2026-014 | EID 1 for net.exe then net1.exe from a user workstation. | T. Kim | 2023-04-18 | Active |
| TTP-0006 | Credential Access | T1003.001 | OS Credential Dumping: LSASS Memory |   | Dumps LSASS memory with comsvcs.dll MiniDump through rundll32, then takes the dump off the host to crack offline. | Windows | rundll32.exe, comsvcs.dll | 2023-03-15 | 2024-10-08 | 3 | IR-2023-004, IR-2024-009, IR-2024-017 | rundll32 with comsvcs.dll and MiniDump or #24 on the command line. EID 10 access to lsass.exe. | T. Kim | 2023-04-18 | Active |
| TTP-0007 | Lateral Movement | T1021.001 | Remote Services: Remote Desktop Protocol |   | Moves between servers over RDP with a harvested domain admin account, normally outside business hours. | Windows | mstsc.exe | 2023-03-14 | 2025-06-19 | 4 | IR-2023-004, IR-2023-011, IR-2024-009, IR-2025-014 | 4624 logon type 10 from a workstation subnet to servers. | T. Kim | 2023-04-18 | Active |
| TTP-0008 | Impact | T1490 | Inhibit System Recovery |   | Deletes volume shadow copies with vssadmin or wmic shadowcopy just before encryption. | Windows | vssadmin.exe, wmic.exe | 2023-03-15 | 2024-10-10 | 3 | IR-2023-004, IR-2023-011, IR-2024-017 | EID 1 vssadmin delete shadows /all /quiet or wmic shadowcopy delete. | T. Kim | 2023-04-18 | Active |
| TTP-0009 | Credential Access | T1003.001 | OS Credential Dumping: LSASS Memory |   | LSASS dump using comsvcs.dll. | Windows | rundll32.exe | 2023-03-15 | 2023-03-15 | 1 | IR-2023-004 | See TTP-0006. | T. Kim | 2023-04-18 | Retired - merged into TTP-0006 |
| TTP-0010 | Impact | T1486 | Data Encrypted for Impact | T1484.001 | Pushes a Windows encryptor to every domain member with a scheduled task delivered by Group Policy. | Windows | GPO, schtasks | 2023-03-15 | 2023-08-23 | 2 | IR-2023-004, IR-2023-011 | New GPO with ScheduledTasks.xml in SYSVOL, then mass file renames. | T. Kim | 2023-04-18 | Active |
| TTP-0011 | Impact | T1489 | Service Stop |   | Stops backup, database and mail services on Windows servers with net stop and taskkill from a batch file so that files are not locked. | Windows | net.exe, taskkill.exe | 2023-03-15 | 2024-10-08 | 3 | IR-2023-004, IR-2023-011, IR-2024-017 | Burst of net stop and taskkill /f /im in under a minute from one parent cmd.exe. | T. Kim | 2023-04-18 | Active |
| TTP-0012 | Command and Control | T1071.001 | Application Layer Protocol: Web Protocols | T1573.002 | Implant calls out over HTTPS at a steady interval with jitter to a domain dressed up as a CDN or update service. | Windows | Various implants | 2023-03-14 | 2026-04-14 | 10 | IR-2023-004, IR-2023-011, IR-2024-003, IR-2024-009, IR-2024-017, IR-2025-006, IR-2025-014, IR-2025-022, IR-2025-031, IR-2026-014 | Evenly spaced small sessions from one host to one name, day and night. | T. Kim | 2023-04-18 | Active |
| TTP-0013 | Initial Access | T1566.002 | Phishing: Spearphishing Link | T1598.003 | Email link to a lookalike Microsoft 365 sign-in page that collects the password only (no MFA relay). | M365 | Static phishing kit | 2023-06-12 | 2024-02-07 | 2 | SHARE-23-07, IR-2024-003 | Click in mail gateway logs to a newly registered domain, then a sign-in from a new country. | T. Kim | 2023-07-11 | Active |
| TTP-0014 | Initial Access | T1078 | Valid Accounts | T1133 | Signs in to the member's SSL VPN with a password bought or reused from an old breach. The account had no MFA. | Windows, VPN | Vendor VPN client | 2023-06-12 | 2024-05-22 | 3 | SHARE-23-07, IR-2023-011, IR-2024-009 | VPN login from a hosting provider address for a user who has never travelled. | T. Kim | 2023-07-11 | Active |
| TTP-0015 | Persistence | T1547.001 | Boot or Logon Autostart Execution: Registry Run Keys / Startup Folder |   | Adds an HKCU Run value, named like a Microsoft or vendor updater, that starts the implant at logon. | Windows | reg.exe | 2023-06-12 | 2026-04-14 | 4 | SHARE-23-07, IR-2025-006, IR-2025-031, IR-2026-014 | EID 13 on CurrentVersion\\Run with data pointing into AppData. | T. Kim | 2023-07-11 | Active |
| TTP-0016 | Credential Access | T1558.003 | Steal or Forge Kerberos Tickets: Kerberoasting |   | Requests RC4 service tickets for every account with an SPN from one workstation, then cracks them offline. | Windows | Rubeus, Invoke-Kerberoast | 2023-08-22 | 2026-04-15 | 5 | IR-2023-011, IR-2024-009, IR-2025-014, IR-2025-031, IR-2026-014 | 4769 burst with ticket encryption 0x17 for many service names from one client in a few seconds. | T. Kim | 2023-10-03 | Active |
| TTP-0017 | Discovery | T1046 | Network Service Discovery |   | Sweeps internal subnets for 445, 3389 and 22 with a portable scanner dropped in the user profile. | Windows | Advanced IP Scanner, SoftPerfect Network Scanner | 2023-08-23 | 2025-06-18 | 3 | IR-2023-011, IR-2024-017, IR-2025-014 | One host opening connections to a whole /24 on a few ports. Scanner EXE in Downloads or Temp. | T. Kim | 2023-10-03 | Active |
| TTP-0018 | Lateral Movement | T1021.002 | Remote Services: SMB/Windows Admin Shares | T1569.002; T1570 | Runs commands on remote Windows hosts with PsExec, often renamed, using a privileged account. The service runs as SYSTEM. | Windows | PsExec | 2023-08-24 | 2026-04-15 | 4 | IR-2023-011, IR-2024-017, IR-2025-022, IR-2026-014 | 7045 for PSEXESVC, ADMIN\$ access (5145), and 4624 type 3 from the source host. | T. Kim | 2023-10-03 | Active |
| TTP-0019 | Defense Evasion | T1562.001 | Impair Defenses: Disable or Modify Tools |   | Turns off Defender real-time protection and adds path exclusions with Set-MpPreference / Add-MpPreference. | Windows | PowerShell | 2023-08-23 | 2025-06-19 | 4 | IR-2023-011, IR-2024-003, IR-2024-017, IR-2025-014 | Defender 5001 and 5007. Set-MpPreference -DisableRealtimeMonitoring in 4104. | T. Kim | 2023-10-03 | Active |
| TTP-0020 | Defense Evasion | T1070.001 | Indicator Removal: Clear Windows Event Logs |   | Clears the Security, System and Application logs with wevtutil near the end of the intrusion. | Windows | wevtutil.exe | 2023-08-22 | 2026-04-17 | 4 | IR-2023-011, IR-2024-017, IR-2025-022, IR-2026-014 | 1102 or 104, and EID 1 wevtutil cl. Only visible if logs are forwarded. | T. Kim | 2023-10-03 | Active |
| TTP-0021 | Exfiltration | T1567.002 | Exfiltration Over Web Service: Exfiltration to Cloud Storage |   | Copies staged archives to a consumer file-sharing account with rclone, using a config file dropped next to the EXE. | Windows | rclone | 2023-08-23 | 2025-09-11 | 3 | IR-2023-011, IR-2024-017, IR-2025-022 | rclone.exe (or renamed) with copy and --config. Large upload to a file-sharing service. | T. Kim | 2023-10-03 | Active |
| TTP-0022 | Exfiltration | T1048.003 | Exfiltration Over Alternative Protocol: Exfiltration Over Unencrypted Non-C2 Protocol |   | Uploads archives by plain FTP to a rented server with a portable client. | Windows | FileZilla, ftp.exe | 2024-02-06 | 2024-02-06 | 1 | IR-2024-003 | Outbound TCP/21 from a server with large bytes sent. | T. Kim | 2024-03-12 | Active |
| TTP-0023 | Initial Access | T1190 | Exploit Public-Facing Application | T1505.003 | Exploits an unpatched internet-facing web application and leaves an ASPX web shell in the site root. | Windows, IIS | Public exploit code | 2024-02-07 | 2024-07-30 | 2 | IR-2024-003, SHARE-24-12 | w3wp.exe with cmd.exe as a child. New .aspx file written by the app pool account. | T. Kim | 2024-03-12 | Active |
| TTP-0024 | Persistence | T1505.003 | Server Software Component: Web Shell |   | Keeps a small password-protected web shell in an images or fonts folder as a fallback way in. | Windows, IIS | ASPX web shell | 2024-02-06 | 2024-02-06 | 1 | IR-2024-003 | POST requests to one odd page from few addresses with a constant user agent. | T. Kim | 2024-03-12 | Active |
| TTP-0025 | Persistence | T1053.005 | Scheduled Task/Job: Scheduled Task |   | Creates a scheduled task that runs a script from ProgramData at logon or every few hours, named like a vendor updater. | Windows | schtasks.exe | 2024-02-08 | 2025-03-06 | 3 | IR-2024-003, IR-2024-009, IR-2025-006 | 4698 and EID 1 schtasks /create with a path under ProgramData or Users. | T. Kim | 2024-03-12 | Active |
| TTP-0026 | Command and Control | T1105 | Ingress Tool Transfer |   | Downloads tools with certutil -urlcache from a bare IP address. | Windows | certutil.exe | 2024-02-08 | 2024-07-30 | 2 | IR-2024-003, SHARE-24-12 | certutil with -urlcache -split -f. | T. Kim | 2024-03-12 | Active |
| TTP-0027 | Persistence | T1136.001 | Create Account: Local Account |   | Adds a local administrator account with a name close to an existing support account. | Windows | net.exe | 2024-05-22 | 2025-06-17 | 2 | IR-2024-009, IR-2025-014 | 4720 then 4732 on a server outside the provisioning window. | T. Kim | 2024-06-18 | Active |
| TTP-0028 | Credential Access | T1003.003 | OS Credential Dumping: NTDS |   | Copies NTDS.dit and the SYSTEM hive from a domain controller with ntdsutil IFM. | Windows | ntdsutil.exe | 2024-05-23 | 2025-09-10 | 2 | IR-2024-009, IR-2025-022 | EID 1 ntdsutil with "ac i ntds" and ifm. New ntds.dit outside the NTDS folder. | T. Kim | 2024-06-18 | Active |
| TTP-0029 | Command and Control | T1219.002 | Remote Access Tools: Remote Desktop Software |   | Installs AnyDesk as a service with a preset password so the actor can come back without the original implant. | Windows | AnyDesk | 2024-05-21 | 2025-09-10 | 4 | IR-2024-009, IR-2024-017, IR-2025-014, IR-2025-022 | AnyDesk service install (7045) on a host where it is not in the software inventory. | T. Kim | 2024-06-18 | Active |
| TTP-0030 | Credential Access | T1552.001 | Unsecured Credentials: Credentials In Files |   | Searches shares and desktops for files with password, vpn or scada in the name and opens what it finds. | Windows | findstr, Explorer search | 2024-05-21 | 2025-03-05 | 2 | IR-2024-009, IR-2025-006 | findstr /si password, or a run of 5145 reads on the IT share from a user account. | T. Kim | 2024-06-18 | Active |
| TTP-0031 | Collection | T1560.001 | Archive Collected Data: Archive via Utility | T1039; T1074.001 | Packs file-share folders into password-protected, split 7-Zip or RAR volumes in a staging folder before exfiltration. | Windows | 7-Zip, WinRAR | 2024-05-22 | 2026-04-16 | 4 | IR-2024-009, IR-2024-017, IR-2025-022, IR-2026-014 | 7z or rar with a password switch and a volume-size switch, reading from UNC paths. | T. Kim | 2024-06-18 | Active |
| TTP-0032 | Credential Access | T1110.003 | Brute Force: Password Spraying |   | Sprays one or two seasonal passwords across all mailboxes through legacy or ROPC sign-in. | M365 | Spray script | 2024-07-30 | 2025-03-04 | 2 | SHARE-24-12, IR-2025-006 | Many users failing with 50126 from one range, a few attempts each. | T. Kim | 2024-08-20 | Active |
| TTP-0033 | Command and Control | T1572 | Protocol Tunneling |   | Opens a reverse tunnel from a server to a rented host to reach RDP without touching the VPN. | Windows | chisel, ngrok | 2024-07-30 | 2024-10-10 | 2 | SHARE-24-12, IR-2024-017 | Long-lived outbound session from a server, with localhost:3389 in the arguments. | T. Kim | 2024-08-20 | Active |
| TTP-0034 | Lateral Movement | T1021.004 | Remote Services: SSH |   | Moves between Linux servers with private SSH keys found in admin home folders. | Linux | ssh | 2024-07-30 | 2024-10-10 | 2 | SHARE-24-12, IR-2024-017 | Accepted publickey from a host that has never connected before. | T. Kim | 2024-08-20 | Active |
| TTP-0035 | Execution | T1047 | Windows Management Instrumentation |   | Starts processes on other servers with wmic /node. | Windows | wmic.exe | 2024-10-08 | 2024-10-08 | 1 | IR-2024-017 | WmiPrvSE.exe with cmd.exe as a child on the target. | T. Kim | 2024-11-19 | Active |
| TTP-0036 | Impact | T1490 | Inhibit System Recovery |   | Deletes the Windows backup catalog and turns off recovery mode with wbadmin and bcdedit. | Windows | wbadmin.exe, bcdedit.exe | 2024-10-10 | 2024-10-10 | 1 | IR-2024-017 | wbadmin delete catalog -quiet and bcdedit /set recoveryenabled no. | T. Kim | 2024-11-19 | Active |
| TTP-0037 | Defense Evasion | T1036.005 | Masquerading: Match Legitimate Resource Name or Location | T1036.003 | Renames public tools to two- or three-letter EXEs, or to a vendor product name, and runs them from C:\\Users\\Public or ProgramData. | Windows | Various | 2024-10-09 | 2026-04-15 | 4 | IR-2024-017, IR-2025-014, IR-2025-031, IR-2026-014 | OriginalFileName does not match the file name. EXE path under Public or ProgramData. | T. Kim | 2024-11-19 | Active |
| TTP-0038 | Credential Access | T1555 | Credentials from Password Stores |   | Pulls saved server passwords out of remote-admin clients (mRemoteNG, WinSCP) and decrypts them with the default key. | Windows | mRemoteNG decrypt script, WinSCP registry | 2024-10-09 | 2025-03-05 | 2 | IR-2024-017, IR-2025-006 | Read of confCons.xml or the WinSCP sessions key by a process that is not the client. | T. Kim | 2024-11-19 | Active |
| TTP-0039 | Initial Access | T1566.003 | Phishing: Spearphishing via Service |   | Sends a fake recruiter message on LinkedIn with a link to a zipped "job description". | Windows | LinkedIn | 2025-03-04 | 2025-03-04 | 1 | IR-2025-006 | Web proxy: file download straight after a LinkedIn message page. LNK inside a ZIP. | T. Kim | 2025-04-08 | Active |
| TTP-0040 | Credential Access | T1557 | Adversary-in-the-Middle | T1539; T1550.004 | Phishing link to a reverse-proxy page that relays the sign-in with MFA and keeps the session cookie. | M365 | Evilginx-type proxy | 2025-03-04 | 2025-10-02 | 3 | IR-2025-006, IR-2025-014, SHARE-25-19 | Interactive sign-in from a hosting provider where MFA is satisfied, with no device ID. | T. Kim | 2025-04-08 | Active |
| TTP-0041 | Defense Evasion | T1564.008 | Hide Artifacts: Email Hiding Rules |   | Creates an inbox rule that moves or deletes messages with chosen words so that the user does not see warnings or replies. | M365 | Outlook on the web | 2025-03-04 | 2026-04-14 | 4 | IR-2025-006, IR-2025-014, SHARE-25-19, IR-2026-014 | New-InboxRule or Set-InboxRule from an unfamiliar address. Target folder is RSS Feeds, Archive or Deleted Items. | T. Kim | 2025-04-08 | Active |
| TTP-0042 | Collection | T1114.002 | Email Collection: Remote Email Collection |   | Reads mailbox contents remotely through Graph or EWS from an attacker-controlled address after taking over a user's cloud session or token. | M365 | Graph, EWS clients | 2025-03-06 | 2026-04-14 | 4 | IR-2025-006, IR-2025-014, SHARE-25-19, IR-2026-014 | MailItemsAccessed with a ClientIP or AppId not seen before for that user. | T. Kim | 2025-04-08 | Active |
| TTP-0043 | Collection | T1114.003 | Email Collection: Email Forwarding Rule |   | Sets mailbox forwarding to an outside webmail address. | M365 | Outlook on the web | 2025-03-05 | 2025-03-05 | 1 | IR-2025-006 | Set-Mailbox with ForwardingSmtpAddress. | T. Kim | 2025-04-08 | Active |
| TTP-0044 | Execution | T1204.004 | User Execution: Malicious Copy and Paste | T1218.005 | Fake browser check page tells the user to press Win+R and paste a command. The pasted line starts mshta or PowerShell. | Windows | mshta.exe, powershell.exe | 2025-05-06 | 2025-06-17 | 2 | SHARE-25-05, IR-2025-014 | RunMRU registry value with mshta or powershell. explorer.exe as the direct parent. | T. Kim | 2025-07-15 | Active |
| TTP-0045 | Credential Access | T1621 | Multi-Factor Authentication Request Generation |   | Sends repeated MFA push prompts late at night until the user approves one. | M365, VPN | - | 2025-05-06 | 2025-05-06 | 1 | SHARE-25-05 | Run of 500121 failures then a success for one user. | T. Kim | 2025-07-15 | Active |
| TTP-0046 | Command and Control | T1219.002 | Remote Access Tools: Remote Desktop Software |   | Pushes a rogue ScreenConnect client pointed at the actor's own relay, sent as a "support" download. | Windows | ScreenConnect (ConnectWise Control) | 2025-05-06 | 2025-06-19 | 2 | SHARE-25-05, IR-2025-014 | ScreenConnect client service whose relay host (h= parameter) is not the member's own instance. | T. Kim | 2025-07-15 | Active |
| TTP-0047 | Command and Control | T1102 | Web Service |   | Reads its next command-and-control address from a dead-drop page on a public code-hosting site. | Windows | Custom loader | 2025-05-06 | 2025-05-06 | 1 | SHARE-25-05 | Raw-content request from a process that is not a browser or developer tool. | T. Kim | 2025-07-15 | Active |
| TTP-0048 | Persistence | T1098.005 | Account Manipulation: Device Registration |   | Registers the actor's own phone as a second MFA method on the account it took over. | M365 | My Sign-Ins page | 2025-06-17 | 2025-10-02 | 2 | IR-2025-014, SHARE-25-19 | "User registered security info" within minutes of a risky sign-in. | T. Kim | 2025-07-15 | Active |
| TTP-0049 | Persistence | T1546.003 | Event Triggered Execution: Windows Management Instrumentation Event Subscription |   | Permanent WMI event subscription restarts the implant after boot. | Windows | PowerShell, WMI | 2025-06-17 | 2025-06-17 | 1 | IR-2025-014 | Sysmon 19, 20 and 21. | N. Garza | 2025-07-15 | Active |
| TTP-0050 | Credential Access | T1003.006 | OS Credential Dumping: DCSync |   | Replicates password hashes from a domain controller with DCSync from a non-DC host. | Windows | Mimikatz, secretsdump | 2025-06-19 | 2025-09-09 | 2 | IR-2025-014, IR-2025-022 | 4662 with the replication GUIDs from an account that is not a domain controller. | N. Garza | 2025-07-15 | Active |
| TTP-0051 | Command and Control | T1219.002 | Remote Access Tools: Remote Desktop Software |   | AnyDesk installed as a service. | Windows | AnyDesk | 2025-06-19 | 2025-06-19 | 1 | IR-2025-014 | See TTP-0029. | N. Garza | 2025-07-15 | Retired - merged into TTP-0029 |
| TTP-0052 | Lateral Movement | T1021.006 | Remote Services: Windows Remote Management |   | Runs commands on servers with WinRM using a harvested local admin password that is the same everywhere. | Windows | Evil-WinRM, PowerShell remoting | 2025-09-11 | 2025-09-11 | 1 | IR-2025-022 | wsmprovhost.exe with child processes. 4624 type 3 over port 5985. | N. Garza | 2025-10-14 | Active |
| TTP-0053 | Initial Access | T1199 | Trusted Relationship |   | Comes in through a small IT contractor's remote support account that several co-ops had trusted. | Windows | Contractor RMM | 2025-09-11 | 2025-09-11 | 1 | IR-2025-022 | Contractor account active outside its ticket window. | N. Garza | 2025-10-14 | Active |
| TTP-0054 | Discovery | T1087.002 | Account Discovery: Domain Account |   | Dumps users, computers and groups with an LDAP query tool to CSV files. | Windows | AdFind | 2025-09-11 | 2025-09-11 | 1 | IR-2025-022 | adfind.exe (often renamed) with -f objectcategory and output redirected to .txt or .csv. | N. Garza | 2025-10-14 | Active |
| TTP-0055 | Credential Access | T1555.003 | Credentials from Password Stores: Credentials from Web Browsers |   | Copies Chrome and Edge Login Data and decrypts saved passwords in the user's context. | Windows | Infostealer | 2025-10-02 | 2025-10-02 | 1 | SHARE-25-19 | Read of the Login Data SQLite file by a process that is not the browser. | T. Kim | 2025-10-14 | Active |
| TTP-0056 | Impact | T1657 | Financial Theft | T1656 | Uses a taken-over mailbox to send changed bank details in an existing thread with a power supplier. | M365 | - | 2025-10-02 | 2025-10-02 | 1 | SHARE-25-19 | Reply in an old thread from a new address, close to a payment date. | T. Kim | 2025-10-14 | Active |
| TTP-0057 | Initial Access | T1566.004 | Phishing: Spearphishing Voice | T1656 | Phones the user's desk line or mobile posing as the IT help desk and talks them into opening a web page or running a file. | Windows | Spoofed phone number | 2025-10-02 | 2025-11-18 | 2 | SHARE-25-19, IR-2025-031 | Nothing on the host for the call itself. Phone system records and the user's account of it. | N. Garza | 2025-10-14 | Active |
| TTP-0058 | Impact | T1667 | Email Bombing |   | Floods a user's mailbox with hundreds of real newsletter and account sign-up mails in under an hour, to set up a follow-on call from "IT". | M365 | Sign-up bot | 2025-11-18 | 2026-04-14 | 2 | IR-2025-031, IR-2026-014 | Message trace: jump to several hundred inbound mails per hour for one user, all from different senders. | N. Garza | 2025-12-09 | Active |
| TTP-0059 | Persistence | T1574.001 | Hijack Execution Flow: DLL | T1036.005 | Puts a legitimate signed EXE in a user-writable folder next to a malicious DLL that it loads by name at start. | Windows | Signed vendor updaters | 2025-11-18 | 2026-04-14 | 2 | IR-2025-031, IR-2026-014 | EID 7: unsigned DLL with a Windows or vendor DLL name loaded from the user profile by a signed EXE. | N. Garza | 2025-12-09 | Active |

… (17 more rows in the original file)

**Sheet: Change log**

| Version | Date | TTP ID | Technique ID | Change | Source | Evidence | By |
|---|---|---|---|---|---|---|---|
| 3.3 | 2025-10-14 | TTP-0002 | T1059.001 | Sighting | IR-2025-022 | windows\_events 663 | N. Garza |
| 3.3 | 2025-10-14 | TTP-0005 | T1069.002 | Sighting | IR-2025-022 | windows\_events 1225, 1233 | N. Garza |
| 3.3 | 2025-10-14 | TTP-0012 | T1071.001 | Sighting | IR-2025-022 | firewall\_egress, 1,906 sessions from one server | N. Garza |
| 3.3 | 2025-10-14 | TTP-0018 | T1021.002 | Sighting | IR-2025-022 | windows\_events 650 | N. Garza |
| 3.3 | 2025-10-14 | TTP-0020 | T1070.001 | Sighting | IR-2025-022 | windows\_events 461, 469 | N. Garza |
| 3.3 | 2025-10-14 | TTP-0021 | T1567.002 | Sighting | IR-2025-022 | windows\_events 644, 646 | N. Garza |
| 3.3 | 2025-10-14 | TTP-0028 | T1003.003 | Sighting | IR-2025-022 | windows\_events 1315, 1319 | N. Garza |
| 3.3 | 2025-10-14 | TTP-0029 | T1219.002 | Sighting | IR-2025-022 | windows\_events 975, 982 | N. Garza |
| 3.3 | 2025-10-14 | TTP-0031 | T1560.001 | Sighting | IR-2025-022 | windows\_events 466 | N. Garza |
| 3.3 | 2025-10-14 | TTP-0050 | T1003.006 | Sighting | IR-2025-022 | windows\_events 287, 295 | N. Garza |
| 3.3 | 2025-10-14 | TTP-0052 | T1021.006 | New technique | IR-2025-022 | windows\_events 399, 400 | N. Garza |
| 3.3 | 2025-10-14 | TTP-0053 | T1199 | New technique | IR-2025-022 | windows\_events 568 | N. Garza |
| 3.3 | 2025-10-14 | TTP-0054 | T1087.002 | New technique | IR-2025-022 | windows\_events 479 | N. Garza |
| 3.3 | 2025-10-14 | TTP-0040 | T1557 | Sighting | SHARE-25-19 | SHARE-25-19 p.3 | N. Garza |
| 3.3 | 2025-10-14 | TTP-0041 | T1564.008 | Sighting | SHARE-25-19 | SHARE-25-19 p.3 | N. Garza |
| 3.3 | 2025-10-14 | TTP-0042 | T1114.002 | Sighting | SHARE-25-19 | SHARE-25-19 p.2 | N. Garza |
| 3.3 | 2025-10-14 | TTP-0048 | T1098.005 | Sighting | SHARE-25-19 | SHARE-25-19 p.5 | N. Garza |
| 3.3 | 2025-10-14 | TTP-0055 | T1555.003 | New technique | SHARE-25-19 | SHARE-25-19 p.6 | T. Kim |
| 3.3 | 2025-10-14 | TTP-0056 | T1657 | New technique | SHARE-25-19 | SHARE-25-19 p.6 | T. Kim |
| 3.3 | 2025-10-14 | TTP-0057 | T1566.004 | New technique | SHARE-25-19 | SHARE-25-19 p.2 | N. Garza |
| 3.4 | 2025-12-09 | TTP-0002 | T1059.001 | Sighting | IR-2025-031 | windows\_events 512 | N. Garza |
| 3.4 | 2025-12-09 | TTP-0003 | T1082 | Sighting | IR-2025-031 | windows\_events 543 | N. Garza |
| 3.4 | 2025-12-09 | TTP-0004 | T1482 | Sighting | IR-2025-031 | windows\_events 924, 930 | N. Garza |
| 3.4 | 2025-12-09 | TTP-0005 | T1069.002 | Sighting | IR-2025-031 | windows\_events 989, 992 | N. Garza |
| 3.4 | 2025-12-09 | TTP-0012 | T1071.001 | Sighting | IR-2025-031 | firewall\_egress, 412 sessions from one workstation | N. Garza |
| 3.4 | 2025-12-09 | TTP-0015 | T1547.001 | Sighting | IR-2025-031 | windows\_events 680, 685 | N. Garza |
| 3.4 | 2025-12-09 | TTP-0016 | T1558.003 | Sighting | IR-2025-031 | windows\_events 1375, 1381 | N. Garza |
| 3.4 | 2025-12-09 | TTP-0037 | T1036.005 | Sighting | IR-2025-031 | windows\_events 275, 280 | N. Garza |
| 3.4 | 2025-12-09 | TTP-0057 | T1566.004 | Sighting | IR-2025-031 | User interview, handover note s.2 | N. Garza |
| 3.4 | 2025-12-09 | TTP-0058 | T1667 | New technique | IR-2025-031 | m365 MessageTrace rows 212-688 | N. Garza |
| 3.4 | 2025-12-09 | TTP-0059 | T1574.001 | New technique | IR-2025-031 | windows\_events 1124 | N. Garza |
| 3.4 | 2025-12-09 | TTP-0060 | T1105 | New procedure | IR-2025-031 | windows\_events 518, 521 | N. Garza |
| 3.4 | 2025-12-09 | TTP-0061 | T1018 | New technique | IR-2025-031 | windows\_events 256, 257 | N. Garza |
| 3.5 | 2026-05-14 | TTP-0002 | T1059.001 | Sighting | IR-2026-014 | windows\_events 576; powershell\_4104 entry 6 | N. Garza |
| 3.5 | 2026-05-14 | TTP-0003 | T1082 | Sighting | IR-2026-014 | windows\_events 194, 195 | N. Garza |
| 3.5 | 2026-05-14 | TTP-0004 | T1482 | Sighting | IR-2026-014 | windows\_events 196 | N. Garza |
| 3.5 | 2026-05-14 | TTP-0005 | T1069.002 | Sighting | IR-2026-014 | windows\_events 198, 199 | N. Garza |
| 3.5 | 2026-05-14 | TTP-0012 | T1071.001 | Sighting | IR-2026-014 | windows\_events 175; firewall\_egress RowNo 165-1928, 713 sessions from one workstation | N. Garza |
| 3.5 | 2026-05-14 | TTP-0015 | T1547.001 | Sighting | IR-2026-014 | windows\_events 177, 178 | N. Garza |
| 3.5 | 2026-05-14 | TTP-0016 | T1558.003 | Sighting | IR-2026-014 | windows\_events 539-550 | N. Garza |
| 3.5 | 2026-05-14 | TTP-0018 | T1021.002 | Sighting | IR-2026-014 | windows\_events 569-573 | N. Garza |
| 3.5 | 2026-05-14 | TTP-0020 | T1070.001 | Sighting | IR-2026-014 | windows\_events 1039-1043 | N. Garza |
| 3.5 | 2026-05-14 | TTP-0031 | T1560.001 | Sighting | IR-2026-014 | windows\_events 1019, 1020, 1022, 1023, 1026, 1027 | N. Garza |
| 3.5 | 2026-05-14 | TTP-0037 | T1036.005 | Sighting | IR-2026-014 | windows\_events 539, 557, 569, 1031, 1044 | N. Garza |
| 3.5 | 2026-05-14 | TTP-0041 | T1564.008 | Sighting | IR-2026-014 | m365 UnifiedAudit row 24 | N. Garza |
| 3.5 | 2026-05-14 | TTP-0042 | T1114.002 | Sighting | IR-2026-014 | m365 UnifiedAudit rows 25, 74, 92, 138, 170, 223, 226, 227 | N. Garza |
| 3.5 | 2026-05-14 | TTP-0058 | T1667 | Sighting | IR-2026-014 | m365 MessageTrace rows 96-1283 | N. Garza |
| 3.5 | 2026-05-14 | TTP-0059 | T1574.001 | Sighting | IR-2026-014 | windows\_events 167, 169, 173, 174 | N. Garza |
| 3.5 | 2026-05-14 | TTP-0060 | T1105 | Sighting | IR-2026-014 | windows\_events 164-170, 582, 584 | N. Garza |
| 3.5 | 2026-05-14 | TTP-0062 | T1566.003 | New procedure | IR-2026-014 | m365 TeamsChat rows 2-12; user interview, handover note s.2 | N. Garza |
| 3.5 | 2026-05-14 | TTP-0063 | T1528 | New technique | IR-2026-014 | m365 SignIns rows 30, 32; m365 TeamsChat rows 7, 8 | N. Garza |
| 3.5 | 2026-05-14 | TTP-0064 | T1219.002 | New procedure | IR-2026-014 | windows\_events 158, 159, 161; firewall\_egress RowNo 156; m365 TeamsChat row 9 | N. Garza |
| 3.5 | 2026-05-14 | TTP-0065 | T1671 | New technique | IR-2026-014 | m365 UnifiedAudit rows 21-23, 224-228 | N. Garza |
| 3.5 | 2026-05-14 | TTP-0066 | T1105 | New procedure | IR-2026-014 | windows\_events 536-538; firewall\_egress RowNo 936 | N. Garza |
| 3.5 | 2026-05-14 | TTP-0067 | T1649 | New technique | IR-2026-014 | windows\_events 557, 560-562, 564, 565 | N. Garza |
| 3.5 | 2026-05-14 | TTP-0068 | T1562.006 | New technique | IR-2026-014 | windows\_events 577-580; powershell\_4104 entry 6; firewall\_egress RowNo 957 (last EDR session from the server) | N. Garza |
| 3.5 | 2026-05-14 | TTP-0069 | T1219.001 | New technique | IR-2026-014 | windows\_events 585-587; firewall\_egress RowNo 980-1925 (47 sessions) | N. Garza |
| 3.5 | 2026-05-14 | TTP-0070 | T1555 | New procedure | IR-2026-014 | windows\_events 602, 605; powershell\_4104 entry 7; handover note s.3 | N. Garza |
| 3.5 | 2026-05-14 | TTP-0071 | T1567.002 | New procedure | IR-2026-014 | windows\_events 1031-1033; firewall\_egress RowNo 1873-1900 (9 sessions, 36.7 GB out) | N. Garza |

… (5 more rows in the original file)

**Sheet: ATTACK v17**

| Technique ID | Technique name | Tactic(s) |
|---|---|---|
| T1595.002 | Active Scanning: Vulnerability Scanning | Reconnaissance |
| T1589.001 | Gather Victim Identity Information: Credentials | Reconnaissance |
| T1598.003 | Phishing for Information: Spearphishing Link | Reconnaissance |
| T1583.001 | Acquire Infrastructure: Domains | Resource Development |
| T1585.003 | Establish Accounts: Cloud Accounts | Resource Development |
| T1588.002 | Obtain Capabilities: Tool | Resource Development |
| T1078 | Valid Accounts | Initial Access; Persistence; Privilege Escalation; Defense Evasion |
| T1078.002 | Valid Accounts: Domain Accounts | Initial Access; Persistence; Privilege Escalation; Defense Evasion |
| T1078.004 | Valid Accounts: Cloud Accounts | Initial Access; Persistence; Privilege Escalation; Defense Evasion |
| T1133 | External Remote Services | Initial Access; Persistence |
| T1189 | Drive-by Compromise | Initial Access |
| T1190 | Exploit Public-Facing Application | Initial Access |
| T1195.002 | Supply Chain Compromise: Compromise Software Supply Chain | Initial Access |
| T1199 | Trusted Relationship | Initial Access |
| T1566.001 | Phishing: Spearphishing Attachment | Initial Access |
| T1566.002 | Phishing: Spearphishing Link | Initial Access |
| T1566.003 | Phishing: Spearphishing via Service | Initial Access |
| T1566.004 | Phishing: Spearphishing Voice | Initial Access |
| T1047 | Windows Management Instrumentation | Execution |
| T1053.005 | Scheduled Task/Job: Scheduled Task | Execution; Persistence; Privilege Escalation |
| T1059.001 | Command and Scripting Interpreter: PowerShell | Execution |
| T1059.003 | Command and Scripting Interpreter: Windows Command Shell | Execution |
| T1059.004 | Command and Scripting Interpreter: Unix Shell | Execution |
| T1059.005 | Command and Scripting Interpreter: Visual Basic | Execution |
| T1059.007 | Command and Scripting Interpreter: JavaScript | Execution |
| T1059.012 | Command and Scripting Interpreter: Hypervisor CLI | Execution |
| T1204.001 | User Execution: Malicious Link | Execution |
| T1204.002 | User Execution: Malicious File | Execution |
| T1204.004 | User Execution: Malicious Copy and Paste | Execution |
| T1569.002 | System Services: Service Execution | Execution |
| T1675 | ESXi Administration Command | Execution |
| T1098.001 | Account Manipulation: Additional Cloud Credentials | Persistence; Privilege Escalation |
| T1098.005 | Account Manipulation: Device Registration | Persistence; Privilege Escalation |
| T1136.001 | Create Account: Local Account | Persistence |
| T1136.002 | Create Account: Domain Account | Persistence |
| T1505.003 | Server Software Component: Web Shell | Persistence |
| T1505.006 | Server Software Component: vSphere Installation Bundles | Persistence |
| T1543.003 | Create or Modify System Process: Windows Service | Persistence; Privilege Escalation |
| T1546.003 | Event Triggered Execution: Windows Management Instrumentation Event Subscription | Persistence; Privilege Escalation |
| T1546.015 | Event Triggered Execution: Component Object Model Hijacking | Persistence; Privilege Escalation |
| T1547.001 | Boot or Logon Autostart Execution: Registry Run Keys / Startup Folder | Persistence; Privilege Escalation |
| T1574.001 | Hijack Execution Flow: DLL | Persistence; Privilege Escalation; Defense Evasion |
| T1671 | Cloud Application Integration | Persistence |
| T1068 | Exploitation for Privilege Escalation | Privilege Escalation |
| T1134.001 | Access Token Manipulation: Token Impersonation/Theft | Privilege Escalation; Defense Evasion |
| T1484.001 | Domain or Tenant Policy Modification: Group Policy Modification | Privilege Escalation; Defense Evasion |
| T1548.002 | Abuse Elevation Control Mechanism: Bypass User Account Control | Privilege Escalation; Defense Evasion |
| T1027 | Obfuscated Files or Information | Defense Evasion |
| T1027.010 | Obfuscated Files or Information: Command Obfuscation | Defense Evasion |
| T1036.003 | Masquerading: Rename Legitimate Utilities | Defense Evasion |
| T1036.005 | Masquerading: Match Legitimate Resource Name or Location | Defense Evasion |
| T1055 | Process Injection | Privilege Escalation; Defense Evasion |
| T1055.012 | Process Injection: Process Hollowing | Privilege Escalation; Defense Evasion |
| T1070.001 | Indicator Removal: Clear Windows Event Logs | Defense Evasion |
| T1070.003 | Indicator Removal: Clear Command History | Defense Evasion |
| T1070.004 | Indicator Removal: File Deletion | Defense Evasion |
| T1112 | Modify Registry | Defense Evasion; Persistence |
| T1140 | Deobfuscate/Decode Files or Information | Defense Evasion |
| T1218.005 | System Binary Proxy Execution: Mshta | Defense Evasion |

… (88 more rows in the original file)
