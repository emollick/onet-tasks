# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## IR-2025-031\_layer.json

[Open the file](inputs/IR-2025-031_layer.json) · JSON data, 4 KB

```
{
  "name": "IR-2025-031",
  "versions": {
    "attack": "17",
    "navigator": "5.1.0",
    "layer": "4.5"
  },
  "domain": "enterprise-attack",
  "description": "Techniques seen in IR-2025-031 (November 2025). TTP Library v3.4. TLP:AMBER",
  "filters": {
    "platforms": [
      "Windows",
      "Office Suite",
      "Identity Provider"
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
      "techniqueID": "T1018",
      "tactic": "discovery",
      "color": "#D1495B",
      "comment": "TTP-0061",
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
      "comment": "TTP-0060",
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
      "techniqueID": "T1566.004",
      "tactic": "initial-access",
      "color": "#9CC5D8",
      "comment": "TTP-0057",
      "enabled": true,
      "metadata": [],
      "links": [],
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1574.001",
      "tactic": "persistence",
      "color": "#D1495B",
      "comment": "TTP-0059",
      "enabled": true,
      "metadata": [],
      "links": [],
      "showSubtechniques": false
    },
    {
      "techniqueID": "T1667",
      "tactic": "impact",
      "color": "#D1495B",
      "comment": "TTP-0058",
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
      "value": "IR-2025-031"
    },
    {
      "name": "Library",
      "value": "3.4"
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

## IR-2026-014\_esx02\_auth\_shell.log

[Open the file](inputs/IR-2026-014_esx02_auth_shell.log) · log, 3 KB

```
# FHEC-ESX02 (VMware ESXi 7.0 U3), /var/log/auth.log and /var/log/shell.log merged by time, UTC
2026-04-14T12:48:10Z sshd[2114082]: Connection from 10.20.5.40 port 51822
2026-04-14T12:48:12Z sshd[2114082]: Accepted keyboard-interactive/pam for root from 10.20.5.40 port 51822 ssh2
2026-04-14T12:48:12Z sshd[2114086]: Session opened for 'root' on /dev/char/pty/t0
2026-04-14T12:48:13Z ESXShell[2114091]: ESXi shell login enabled
2026-04-14T12:48:31Z shell[2114091]: [root]: esxcli system version get
2026-04-14T12:48:55Z shell[2114091]: [root]: esxcli software vib list | grep -i dell
2026-04-14T12:50:12Z shell[2114091]: [root]: df -h
2026-04-14T12:52:40Z sshd[2114086]: Session closed for 'root' on /dev/char/pty/t0
2026-04-15T12:40:33Z sshd[2131420]: Connection from 10.20.5.40 port 52610
2026-04-15T12:40:35Z sshd[2131420]: Accepted keyboard-interactive/pam for root from 10.20.5.40 port 52610 ssh2
2026-04-15T12:40:35Z sshd[2131424]: Session opened for 'root' on /dev/char/pty/t0
2026-04-15T12:40:36Z ESXShell[2131429]: ESXi shell login enabled
2026-04-15T12:40:58Z shell[2131429]: [root]: esxcli storage filesystem list
2026-04-15T12:41:30Z shell[2131429]: [root]: esxcli hardware platform get
2026-04-15T12:43:02Z shell[2131429]: [root]: tail -50 /var/log/vmkernel.log
2026-04-15T12:47:19Z sshd[2131424]: Session closed for 'root' on /dev/char/pty/t0
2026-04-17T01:47:53Z sshd[2158803]: Connection from 10.20.5.21 port 50122
2026-04-17T01:47:55Z sshd[2158803]: Accepted keyboard-interactive/pam for root from 10.20.5.21 port 50122 ssh2
2026-04-17T01:47:55Z sshd[2158807]: Session opened for 'root' on /dev/char/pty/t0
2026-04-17T01:47:56Z ESXShell[2158812]: ESXi shell login enabled
2026-04-17T01:48:20Z shell[2158812]: [root]: hostname; esxcli network ip interface ipv4 get
2026-04-17T01:48:47Z shell[2158812]: [root]: esxcli vm process list
2026-04-17T01:49:15Z shell[2158812]: [root]: vim-cmd vmsvc/getallvms
2026-04-17T01:52:06Z shell[2158812]: [root]: for i in $(vim-cmd vmsvc/getallvms | awk '{print $1}' | grep -E '^[0-9]+$'); do vim-cmd vmsvc/snapshot.removeall $i; done
2026-04-17T01:58:30Z shell[2158812]: [root]: esxcli vm process kill --type=force --world-id=2099120
2026-04-17T01:58:47Z shell[2158812]: [root]: esxcli vm process kill --type=force --world-id=2099344
2026-04-17T01:59:22Z shell[2158812]: [root]: esxcli vm process kill --type=force --world-id=2099871
2026-04-17T01:59:57Z shell[2158812]: [root]: esxcli vm process kill --type=force --world-id=2100265
2026-04-17T02:00:24Z shell[2158812]: [root]: esxcli vm process kill --type=force --world-id=2100702
2026-04-17T02:00:43Z shell[2158812]: [root]: esxcli vm process kill --type=force --world-id=2101318
2026-04-17T02:01:00Z shell[2158812]: [root]: esxcli vm process kill --type=force --world-id=2101845
2026-04-17T02:01:31Z shell[2158812]: [root]: esxcli vm process kill --type=force --world-id=2102230
2026-04-17T02:02:09Z shell[2158812]: [root]: esxcli vm process kill --type=force --world-id=2102769
2026-04-17T02:14:06Z sshd[2158803]: Timeout, client not responding from user root 10.20.5.21 port 50122
2026-04-17T02:14:06Z sshd[2158807]: Session closed for 'root' on /dev/char/pty/t0
```

## IR-2026-014\_evidence\_handover.pdf

[Open the file](inputs/IR-2026-014_evidence_handover.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
IR-2026-014 evidence handover  |  TLP:AMBER  |  Ashepoo Cooperative Services
Page 1
Evidence handover: IR-2026-014
Member: Four Holes Electric Cooperative (FHEC), Saint George, SC
Prepared by: Jin Rice, Incident Response, Ashepoo Cooperative Services, Charleston, SC
For: Offensive Security
Date: 6 May 2026
Case status: Contained 17 April, recovery complete 24 April, root cause report with FHEC
1. What happened, in short
At 22:07 EDT on Thursday 16 April the FHEC on-call operator lost the outage system and called Oscar Rodriguez.
He found virtual machines powered off on one of the two ESXi hosts, and called us. We had Oscar shut the switch
ports for FHEC-WS114, FHEC-BK01 and the ESX02 management interface at 22:14 EDT (02:14 UTC on 17 April).
No file was encrypted and no ransom note was found. FHEC rebuilt from the copy in our vault, because the
backups on FHEC-BK01 were gone. The operations technology network is separate and was not touched.
2. User interview, 17 April
Bernice West (member accounts, FHEC-WS114) said her inbox filled with sign-up mail on the morning of Tuesday
14 April. "IT" then contacted her on Teams, called her there, and helped her with a mail filter. She gave a code on
her phone and let them see and use her screen. She did not get a desk phone call. She left the PC on at night, as
she was asked to. She had not seen any odd mail after that.
3. Systems in scope
Host
Address
Role
Notes
FHEC-WS114
10.20.14.114
Windows 11 workstation, Bernice West
Local standard user. Defender
Antivirus only.
FHEC-BK01
10.20.5.21
Veeam Backup and Replication 11,
Windows Server 2019, physical
Defender for Endpoint on all
servers.
FHEC-DC01
10.20.5.10
Domain controller, fhec.local
On ESX01.
FHEC-CA01
10.20.5.14
Issuing CA
On ESX02.
FHEC-FS01
10.20.5.16
File server
On ESX02.
FHEC-APP01
10.20.5.18
Billing and outage application server
On ESX02.
FHEC-ESX02
10.20.5.12
VMware ESXi 7.0 U3
11 virtual machines, 9 found
powered off. ESX01 is clean.
FHEC-WS108,
WS121, ADM01
10.20.14.108,
10.20.14.121,
10.20.5.40
Julie Abernathy, Logan Burke, admin
workstation (Oscar Rodriguez)
Not touched. Included for
comparison.
Accounts the actor used: bwest, svc-bkpadm (Veeam service account, local administrator on BK01, read access
to all shares) and root on ESX02. The ESX02 root password was stored in Veeam.
4. Files
File
Covers
Time
Notes
IR-2026-014_windows_events.csv
14 Apr 00:00 to 17 Apr
02:14
UTC
Sysmon, Security and System events
from nine hosts through Windows Event
Forwarding, so clearing a log on a host
does not affect this file. Thinned:
routine service noise was sampled
down. RecordNo is ours.
IR-2026-014_powershell_4104.txt
Same
UTC
Script block logging is on for BK01 and
ADM01 only.

--- page 2 of 2 ---
IR-2026-014 evidence handover  |  TLP:AMBER  |  Ashepoo Cooperative Services
Page 2
File
Covers
Time
Notes
IR-2026-014_m365.xlsx
13 to 17 Apr
UTC
Four tabs: sign-ins, unified audit,
Teams chat export, message trace.
Scoped to the four users above and
one room account.
IR-2026-014_firewall_egress.csv
13 Apr 20:00 to 16 Apr
22:14
EDT (-04:00)
Outbound sessions for the same nine
hosts. Thinned in the same way.
IR-2026-014_esx02_auth_shell.log
14 to 17 Apr
UTC
auth.log and shell.log merged.
CA01 events. The 4886 and 4887 events do not carry the subject alternative name. I added it to the Detail column
from the CA database.
Substitutions. Public addresses have been swapped one for one with documentation ranges, and outside domains
with .example names, apart from the big vendors. Passwords, tokens and user codes are replaced with [removed]
or [code removed].
5. Normal at FHEC
•  ScreenConnect instance 4f1cd2a09b7e3358 is how FHEC IT supports users. They do not use any other remote
support tool.
•  PDQ Inventory scans every host at about 06:10 UTC and installs a short-lived service to do it.
•  Oscar manages ESXi by SSH from ADM01 and uses VS Code there as an editor.
•  The boardroom Teams device signs in with a device code. It is the only account expected to.
•  svc-mdm (meter data) still uses RC4 tickets. The billing system asks for one every six hours.
•  BK01 sends a copy of the backups to vault.ashepoo.example on port 6180 each night.
•  FHEC has no Azure storage account.
6. Blocked across all members on 17 April
files.northgate-updates.example (203.0.113.46), cdn.northgate-updates.example (203.0.113.47), 198.51.100.73,
203.0.113.160, and the Teams tenant fhec-itsupport.example.
```

## IR-2026-014\_firewall\_egress.csv

[Open the file](inputs/IR-2026-014_firewall_egress.csv) · CSV table, 221 KB

| RowNo | StartLocal | SrcHost | SrcIP | DstIP | DstPort | ServerName | BytesOut | BytesIn | DurationSec | Action |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-04-13T20:28:21-04:00 | FHEC-BK01 | 10.20.5.21 | 198.51.100.19 | 443 | winatp-gw-eus.microsoft.com | 28103 | 5143 | 29 | allow |
| 2 | 2026-04-13T20:30:02-04:00 | FHEC-BK01 | 10.20.5.21 | 198.51.100.19 | 443 | winatp-gw-eus.microsoft.com | 14190 | 3970 | 26 | allow |
| 3 | 2026-04-13T20:54:58-04:00 | FHEC-BK01 | 10.20.5.21 | 198.51.100.19 | 443 | winatp-gw-eus.microsoft.com | 17276 | 3774 | 48 | allow |
| 4 | 2026-04-13T21:08:57-04:00 | FHEC-CA01 | 10.20.5.14 | 198.51.100.19 | 443 | winatp-gw-eus.microsoft.com | 15221 | 3837 | 20 | allow |
| 5 | 2026-04-13T21:32:29-04:00 | FHEC-APP01 | 10.20.5.18 | 198.51.100.19 | 443 | winatp-gw-eus.microsoft.com | 5616 | 7846 | 44 | allow |
| 6 | 2026-04-13T21:44:31-04:00 | FHEC-FS01 | 10.20.5.16 | 198.51.100.19 | 443 | winatp-gw-eus.microsoft.com | 36903 | 5443 | 27 | allow |
| 7 | 2026-04-13T22:04:17-04:00 | FHEC-DC01 | 10.20.5.10 | 198.51.100.19 | 443 | winatp-gw-eus.microsoft.com | 20408 | 7906 | 13 | allow |
| 8 | 2026-04-13T22:13:06-04:00 | FHEC-FS01 | 10.20.5.16 | 198.51.100.17 | 443 | ctldl.windowsupdate.com | 2490 | 22433 | 56 | allow |
| 9 | 2026-04-13T22:34:36-04:00 | FHEC-APP01 | 10.20.5.18 | 198.51.100.19 | 443 | winatp-gw-eus.microsoft.com | 10836 | 3897 | 15 | allow |
| 10 | 2026-04-13T22:47:06-04:00 | FHEC-FS01 | 10.20.5.16 | 198.51.100.17 | 443 | ctldl.windowsupdate.com | 2137 | 29680 | 75 | allow |
| 11 | 2026-04-13T23:32:54-04:00 | FHEC-CA01 | 10.20.5.14 | 198.51.100.19 | 443 | winatp-gw-eus.microsoft.com | 47634 | 2757 | 20 | allow |
| 12 | 2026-04-13T23:50:03-04:00 | FHEC-BK01 | 10.20.5.21 | 198.51.100.19 | 443 | winatp-gw-eus.microsoft.com | 67032 | 2834 | 39 | allow |
| 13 | 2026-04-14T00:37:31-04:00 | FHEC-BK01 | 10.20.5.21 | 198.51.100.17 | 443 | ctldl.windowsupdate.com | 1547 | 14259 | 31 | allow |
| 14 | 2026-04-14T00:59:37-04:00 | FHEC-FS01 | 10.20.5.16 | 198.51.100.19 | 443 | winatp-gw-eus.microsoft.com | 55675 | 3109 | 8 | allow |
| 15 | 2026-04-14T01:18:55-04:00 | FHEC-APP01 | 10.20.5.18 | 198.51.100.17 | 443 | ctldl.windowsupdate.com | 892 | 30171 | 55 | allow |
| 16 | 2026-04-14T01:37:49-04:00 | FHEC-FS01 | 10.20.5.16 | 198.51.100.17 | 443 | ctldl.windowsupdate.com | 1064 | 5492 | 76 | allow |
| 17 | 2026-04-14T01:45:12-04:00 | FHEC-CA01 | 10.20.5.14 | 198.51.100.19 | 443 | winatp-gw-eus.microsoft.com | 52246 | 9073 | 45 | allow |
| 18 | 2026-04-14T02:28:31-04:00 | FHEC-DC01 | 10.20.5.10 | 198.51.100.17 | 443 | ctldl.windowsupdate.com | 391 | 57952 | 42 | allow |
| 19 | 2026-04-14T02:30:24-04:00 | FHEC-BK01 | 10.20.5.21 | 192.0.2.240 | 6180 | vault.ashepoo.example | 13521448020 | 38275011 | 1159 | allow |
| 20 | 2026-04-14T02:40:51-04:00 | FHEC-APP01 | 10.20.5.18 | 198.51.100.17 | 443 | ctldl.windowsupdate.com | 2238 | 80031 | 71 | allow |
| 21 | 2026-04-14T02:41:38-04:00 | FHEC-DC01 | 10.20.5.10 | 198.51.100.19 | 443 | winatp-gw-eus.microsoft.com | 5447 | 4118 | 3 | allow |
| 22 | 2026-04-14T02:43:04-04:00 | FHEC-APP01 | 10.20.5.18 | 198.51.100.19 | 443 | winatp-gw-eus.microsoft.com | 20169 | 2845 | 24 | allow |
| 23 | 2026-04-14T02:48:11-04:00 | FHEC-CA01 | 10.20.5.14 | 198.51.100.19 | 443 | winatp-gw-eus.microsoft.com | 17888 | 2281 | 20 | allow |
| 24 | 2026-04-14T02:52:35-04:00 | FHEC-BK01 | 10.20.5.21 | 192.0.2.240 | 6180 | vault.ashepoo.example | 12847328620 | 34165333 | 1211 | allow |
| 25 | 2026-04-14T02:57:37-04:00 | FHEC-APP01 | 10.20.5.18 | 198.51.100.17 | 443 | ctldl.windowsupdate.com | 812 | 23553 | 73 | allow |
| 26 | 2026-04-14T02:57:43-04:00 | FHEC-CA01 | 10.20.5.14 | 198.51.100.17 | 443 | ctldl.windowsupdate.com | 2568 | 18954 | 71 | allow |
| 27 | 2026-04-14T02:58:31-04:00 | FHEC-FS01 | 10.20.5.16 | 198.51.100.17 | 443 | ctldl.windowsupdate.com | 1223 | 16050 | 32 | allow |
| 28 | 2026-04-14T02:58:40-04:00 | FHEC-DC01 | 10.20.5.10 | 198.51.100.19 | 443 | winatp-gw-eus.microsoft.com | 29662 | 3998 | 55 | allow |
| 29 | 2026-04-14T03:14:27-04:00 | FHEC-BK01 | 10.20.5.21 | 192.0.2.240 | 6180 | vault.ashepoo.example | 13255572010 | 20938129 | 1176 | allow |
| 30 | 2026-04-14T03:21:19-04:00 | FHEC-DC01 | 10.20.5.10 | 198.51.100.17 | 443 | ctldl.windowsupdate.com | 7096 | 1898 | 62 | allow |
| 31 | 2026-04-14T03:28:02-04:00 | FHEC-FS01 | 10.20.5.16 | 198.51.100.17 | 443 | ctldl.windowsupdate.com | 1192 | 11286 | 48 | allow |
| 32 | 2026-04-14T03:36:35-04:00 | FHEC-BK01 | 10.20.5.21 | 192.0.2.240 | 6180 | vault.ashepoo.example | 12944110952 | 39361962 | 1262 | allow |
| 33 | 2026-04-14T03:38:27-04:00 | FHEC-BK01 | 10.20.5.21 | 198.51.100.19 | 443 | winatp-gw-eus.microsoft.com | 17993 | 15027 | 27 | allow |
| 34 | 2026-04-14T03:48:00-04:00 | FHEC-FS01 | 10.20.5.16 | 198.51.100.17 | 443 | ctldl.windowsupdate.com | 1364 | 28079 | 37 | allow |
| 35 | 2026-04-14T04:00:57-04:00 | FHEC-BK01 | 10.20.5.21 | 198.51.100.17 | 443 | ctldl.windowsupdate.com | 2913 | 4585 | 35 | allow |
| 36 | 2026-04-14T04:04:04-04:00 | FHEC-CA01 | 10.20.5.14 | 198.51.100.17 | 443 | ctldl.windowsupdate.com | 1838 | 17373 | 63 | allow |
| 37 | 2026-04-14T04:11:20-04:00 | FHEC-BK01 | 10.20.5.21 | 198.51.100.19 | 443 | winatp-gw-eus.microsoft.com | 13795 | 14881 | 46 | allow |
| 38 | 2026-04-14T04:55:28-04:00 | FHEC-CA01 | 10.20.5.14 | 198.51.100.17 | 443 | ctldl.windowsupdate.com | 3332 | 156930 | 52 | allow |
| 39 | 2026-04-14T05:28:41-04:00 | FHEC-DC01 | 10.20.5.10 | 198.51.100.19 | 443 | winatp-gw-eus.microsoft.com | 19718 | 5219 | 15 | allow |
| 40 | 2026-04-14T05:38:03-04:00 | FHEC-FS01 | 10.20.5.16 | 198.51.100.19 | 443 | winatp-gw-eus.microsoft.com | 8993 | 3708 | 40 | allow |
| 41 | 2026-04-14T05:40:39-04:00 | FHEC-BK01 | 10.20.5.21 | 198.51.100.19 | 443 | winatp-gw-eus.microsoft.com | 15724 | 13329 | 31 | allow |
| 42 | 2026-04-14T06:22:22-04:00 | FHEC-CA01 | 10.20.5.14 | 198.51.100.17 | 443 | ctldl.windowsupdate.com | 1234 | 37031 | 83 | allow |
| 43 | 2026-04-14T06:56:44-04:00 | FHEC-APP01 | 10.20.5.18 | 198.51.100.19 | 443 | winatp-gw-eus.microsoft.com | 28702 | 8335 | 4 | allow |
| 44 | 2026-04-14T07:04:19-04:00 | FHEC-CA01 | 10.20.5.14 | 198.51.100.19 | 443 | winatp-gw-eus.microsoft.com | 15193 | 3171 | 13 | allow |
| 45 | 2026-04-14T07:31:03-04:00 | FHEC-WS114 | 10.20.14.114 | 192.0.2.201 | 443 | weather.example | 7178 | 206779 | 48 | allow |
| 46 | 2026-04-14T07:33:52-04:00 | FHEC-WS121 | 10.20.14.121 | 192.0.2.202 | 443 | bank-portal.example | 5301 | 56064 | 167 | allow |
| 47 | 2026-04-14T07:38:54-04:00 | FHEC-WS114 | 10.20.14.114 | 198.51.100.14 | 443 | fourholesec.sharepoint.example | 34690 | 16332 | 132 | allow |
| 48 | 2026-04-14T07:39:48-04:00 | FHEC-WS121 | 10.20.14.121 | 198.51.100.13 | 443 | www.google.com | 11214 | 139951 | 82 | allow |
| 49 | 2026-04-14T07:42:52-04:00 | FHEC-WS121 | 10.20.14.121 | 198.51.100.11 | 443 | outlook.office365.example | 15020 | 346765 | 60 | allow |
| 50 | 2026-04-14T07:43:23-04:00 | FHEC-WS114 | 10.20.14.114 | 198.51.100.13 | 443 | www.google.com | 3440 | 88390 | 174 | allow |
| 51 | 2026-04-14T07:46:50-04:00 | FHEC-WS114 | 10.20.14.114 | 192.0.2.203 | 443 | lineworker-training.example | 3351 | 20829 | 105 | allow |
| 52 | 2026-04-14T07:51:12-04:00 | FHEC-WS121 | 10.20.14.121 | 198.51.100.13 | 443 | www.google.com | 453 | 17356 | 146 | allow |
| 53 | 2026-04-14T07:52:23-04:00 | FHEC-WS108 | 10.20.14.108 | 198.51.100.11 | 443 | outlook.office365.example | 6275 | 14162 | 144 | allow |
| 54 | 2026-04-14T07:54:15-04:00 | FHEC-WS114 | 10.20.14.114 | 192.0.2.201 | 443 | weather.example | 9377 | 113603 | 109 | allow |
| 55 | 2026-04-14T07:54:44-04:00 | FHEC-WS108 | 10.20.14.108 | 192.0.2.202 | 443 | bank-portal.example | 2497 | 24949 | 101 | allow |
| 56 | 2026-04-14T07:58:02-04:00 | FHEC-WS114 | 10.20.14.114 | 198.51.100.15 | 443 | update.googleapis.com | 1404 | 23655 | 191 | allow |
| 57 | 2026-04-14T07:58:32-04:00 | FHEC-CA01 | 10.20.5.14 | 198.51.100.17 | 443 | ctldl.windowsupdate.com | 3460 | 81234 | 54 | allow |
| 58 | 2026-04-14T08:00:28-04:00 | FHEC-WS121 | 10.20.14.121 | 198.51.100.13 | 443 | www.google.com | 24542 | 162602 | 119 | allow |
| 59 | 2026-04-14T08:01:26-04:00 | FHEC-APP01 | 10.20.5.18 | 198.51.100.19 | 443 | winatp-gw-eus.microsoft.com | 14052 | 4638 | 50 | allow |

… (1,869 more rows in the original file)

## IR-2026-014\_m365.xlsx

[Open the file](inputs/IR-2026-014_m365.xlsx) · Excel workbook, 74 KB

**Sheet: SignIns**

| CreatedUTC | User | App | IPAddress | Location | ClientApp | AuthenticationProtocol | MFA | CompliantDevice | ErrorCode |
|---|---|---|---|---|---|---|---|---|---|
| 2026-04-14 11:34 | jabernathy@fourholesec.example | Microsoft Teams | 192.0.2.10 | Saint George, SC, US | Browser | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 11:40 | orodriguez@fourholesec.example | SharePoint Online | 192.0.2.58 | Summerville, SC, US | Mobile Apps and Desktop clients | - | MFA satisfied by claim in token | No | 0 |
| 2026-04-14 11:41 | jabernathy@fourholesec.example | Microsoft Office | 192.0.2.10 | Saint George, SC, US | Mobile Apps and Desktop clients | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 11:45 | bwest@fourholesec.example | Office365 Shell WCSS-Client | 192.0.2.10 | Saint George, SC, US | Mobile Apps and Desktop clients | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 11:58 | bwest@fourholesec.example | Microsoft Teams | 192.0.2.10 | Saint George, SC, US | Mobile Apps and Desktop clients | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 12:01 | jabernathy@fourholesec.example | Office 365 Exchange Online | 192.0.2.10 | Saint George, SC, US | Browser | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 12:02 | bwest@fourholesec.example | SharePoint Online | 192.0.2.131 | Summerville, SC, US | Browser | - | MFA satisfied by claim in token | No | 0 |
| 2026-04-14 12:02 | boardroom@fourholesec.example | Microsoft Teams Rooms | 192.0.2.10 | Saint George, SC, US | Mobile Apps and Desktop clients | deviceCode | Excluded by policy (room device) | Yes | 0 |
| 2026-04-14 12:05 | lburke@fourholesec.example | Microsoft Teams | 192.0.2.10 | Saint George, SC, US | Browser | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 12:08 | lburke@fourholesec.example | Microsoft Teams | 192.0.2.10 | Saint George, SC, US | Browser | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 12:14 | lburke@fourholesec.example | Office365 Shell WCSS-Client | 192.0.2.10 | Saint George, SC, US | Browser | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 12:16 | bwest@fourholesec.example | Office 365 Exchange Online | 192.0.2.10 | Saint George, SC, US | Browser | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 12:25 | bwest@fourholesec.example | Microsoft Teams | 192.0.2.10 | Saint George, SC, US | Mobile Apps and Desktop clients | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 12:30 | jabernathy@fourholesec.example | Office 365 Exchange Online | 192.0.2.10 | Saint George, SC, US | Browser | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 12:42 | lburke@fourholesec.example | Office 365 Exchange Online | 192.0.2.10 | Saint George, SC, US | Mobile Apps and Desktop clients | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 12:51 | jabernathy@fourholesec.example | Microsoft Office | 192.0.2.10 | Saint George, SC, US | Browser | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 12:53 | lburke@fourholesec.example | Microsoft Teams | 192.0.2.10 | Saint George, SC, US | Browser | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 12:57 | jabernathy@fourholesec.example | Microsoft Office | 192.0.2.10 | Saint George, SC, US | Mobile Apps and Desktop clients | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 13:00 | bwest@fourholesec.example | SharePoint Online | 192.0.2.10 | Saint George, SC, US | Browser | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 13:13 | orodriguez@fourholesec.example | Microsoft Office | 192.0.2.10 | Saint George, SC, US | Mobile Apps and Desktop clients | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 13:26 | bwest@fourholesec.example | Office 365 Exchange Online | 192.0.2.10 | Saint George, SC, US | Browser | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 13:35 | bwest@fourholesec.example | Microsoft Office | 192.0.2.10 | Saint George, SC, US | Browser | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 13:36 | orodriguez@fourholesec.example | Microsoft Office | 192.0.2.10 | Saint George, SC, US | Mobile Apps and Desktop clients | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 13:48 | orodriguez@fourholesec.example | SharePoint Online | 192.0.2.10 | Saint George, SC, US | Mobile Apps and Desktop clients | - | MFA completed (Authenticator push) | Yes | 0 |
| 2026-04-14 13:49 | bwest@fourholesec.example | Microsoft Office | 192.0.2.10 | Saint George, SC, US | Mobile Apps and Desktop clients | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 13:52 | orodriguez@fourholesec.example | Office365 Shell WCSS-Client | 192.0.2.10 | Saint George, SC, US | Mobile Apps and Desktop clients | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 14:02 | lburke@fourholesec.example | Office 365 Exchange Online | 192.0.2.10 | Saint George, SC, US | Mobile Apps and Desktop clients | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 14:40 | jabernathy@fourholesec.example | Microsoft Office | 192.0.2.10 | Saint George, SC, US | Mobile Apps and Desktop clients | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 14:49 | bwest@fourholesec.example | Microsoft Office | 198.51.100.73 | Ashburn, VA, US | Mobile Apps and Desktop clients | deviceCode | MFA completed (Authenticator push) | No | 0 |
| 2026-04-14 15:04 | jabernathy@fourholesec.example | Microsoft Teams | 192.0.2.10 | Saint George, SC, US | Mobile Apps and Desktop clients | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 15:07 | bwest@fourholesec.example | Office365 Shell WCSS-Client | 198.51.100.73 | Ashburn, VA, US | Browser | - | MFA satisfied by claim in token | No | 0 |
| 2026-04-14 15:17 | jabernathy@fourholesec.example | Office365 Shell WCSS-Client | 192.0.2.10 | Saint George, SC, US | Mobile Apps and Desktop clients | - | MFA completed (Authenticator push) | Yes | 0 |
| 2026-04-14 15:24 | jabernathy@fourholesec.example | SharePoint Online | 192.0.2.10 | Saint George, SC, US | Mobile Apps and Desktop clients | - | MFA completed (Authenticator push) | Yes | 0 |
| 2026-04-14 15:27 | jabernathy@fourholesec.example | Microsoft Teams | 192.0.2.10 | Saint George, SC, US | Browser | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 15:32 | orodriguez@fourholesec.example | Office365 Shell WCSS-Client | 192.0.2.10 | Saint George, SC, US | Browser | - | MFA completed (Authenticator push) | Yes | 0 |
| 2026-04-14 15:48 | jabernathy@fourholesec.example | Office365 Shell WCSS-Client | 192.0.2.10 | Saint George, SC, US | Mobile Apps and Desktop clients | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 15:49 | bwest@fourholesec.example | Office 365 Exchange Online | 192.0.2.10 | Saint George, SC, US | Browser | - | MFA completed (Authenticator push) | Yes | 0 |
| 2026-04-14 15:54 | jabernathy@fourholesec.example | Microsoft Teams | 192.0.2.10 | Saint George, SC, US | Browser | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 15:56 | bwest@fourholesec.example | Office365 Shell WCSS-Client | 192.0.2.10 | Saint George, SC, US | Mobile Apps and Desktop clients | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 16:03 | jabernathy@fourholesec.example | Office365 Shell WCSS-Client | 192.0.2.10 | Saint George, SC, US | Browser | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 16:08 | orodriguez@fourholesec.example | Office 365 Exchange Online | 192.0.2.10 | Saint George, SC, US | Mobile Apps and Desktop clients | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 16:11 | orodriguez@fourholesec.example | SharePoint Online | 192.0.2.10 | Saint George, SC, US | Browser | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 16:18 | jabernathy@fourholesec.example | SharePoint Online | 192.0.2.10 | Saint George, SC, US | Browser | - | MFA completed (Authenticator push) | Yes | 0 |
| 2026-04-14 16:30 | bwest@fourholesec.example | Microsoft Teams | 192.0.2.10 | Saint George, SC, US | Mobile Apps and Desktop clients | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 16:36 | lburke@fourholesec.example | Microsoft Teams | 192.0.2.10 | Saint George, SC, US | Mobile Apps and Desktop clients | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 16:45 | bwest@fourholesec.example | Microsoft Office | 192.0.2.131 | Summerville, SC, US | Browser | - | MFA completed (Authenticator push) | No | 0 |
| 2026-04-14 16:46 | orodriguez@fourholesec.example | SharePoint Online | 192.0.2.10 | Saint George, SC, US | Browser | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 16:48 | jabernathy@fourholesec.example | Office365 Shell WCSS-Client | 192.0.2.10 | Saint George, SC, US | Mobile Apps and Desktop clients | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 16:49 | bwest@fourholesec.example | Microsoft Office | 192.0.2.10 | Saint George, SC, US | Mobile Apps and Desktop clients | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 16:51 | jabernathy@fourholesec.example | Office365 Shell WCSS-Client | 192.0.2.10 | Saint George, SC, US | Mobile Apps and Desktop clients | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 16:58 | jabernathy@fourholesec.example | SharePoint Online | 192.0.2.10 | Saint George, SC, US | Mobile Apps and Desktop clients | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 17:01 | jabernathy@fourholesec.example | Office365 Shell WCSS-Client | 192.0.2.10 | Saint George, SC, US | Browser | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 17:02 | orodriguez@fourholesec.example | Microsoft Teams | 192.0.2.10 | Saint George, SC, US | Browser | - | MFA completed (Authenticator push) | Yes | 0 |
| 2026-04-14 17:03 | lburke@fourholesec.example | Office365 Shell WCSS-Client | 192.0.2.10 | Saint George, SC, US | Mobile Apps and Desktop clients | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 17:14 | orodriguez@fourholesec.example | Microsoft Office | 192.0.2.10 | Saint George, SC, US | Mobile Apps and Desktop clients | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 17:43 | bwest@fourholesec.example | Microsoft Office | 192.0.2.10 | Saint George, SC, US | Mobile Apps and Desktop clients | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 17:48 | orodriguez@fourholesec.example | Microsoft Teams | 192.0.2.10 | Saint George, SC, US | Mobile Apps and Desktop clients | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 17:57 | orodriguez@fourholesec.example | Office365 Shell WCSS-Client | 192.0.2.10 | Saint George, SC, US | Mobile Apps and Desktop clients | - | MFA satisfied by claim in token | Yes | 0 |
| 2026-04-14 18:10 | lburke@fourholesec.example | SharePoint Online | 192.0.2.10 | Saint George, SC, US | Mobile Apps and Desktop clients | - | MFA completed (Authenticator push) | Yes | 0 |

… (171 more rows in the original file)

**Sheet: UnifiedAudit**

| CreatedUTC | UserId | Operation | ClientIP | ObjectId | Detail |
|---|---|---|---|---|---|
| 2026-04-14 11:55 | orodriguez@fourholesec.example | FileDownloaded | 192.0.2.10 | 2026 capital credits.xlsx | SiteUrl=https://fourholesec.sharepoint.example/sites/IT |
| 2026-04-14 12:26 | lburke@fourholesec.example | FileAccessed | 192.0.2.10 | 2026 capital credits.xlsx | SiteUrl=https://fourholesec.sharepoint.example/sites/IT |
| 2026-04-14 12:40 | orodriguez@fourholesec.example | FileAccessed | 192.0.2.10 | 2026 capital credits.xlsx | SiteUrl=https://fourholesec.sharepoint.example/sites/IT |
| 2026-04-14 13:07 | orodriguez@fourholesec.example | MailItemsAccessed | 192.0.2.10 | - | AppId=00000002-0000-0ff1-ce00-000000000000; ClientInfoString=Client=OUTLOOK;; MailAccessType=Bind; OperationCount=3; Folder=Inbox |
| 2026-04-14 13:10 | jabernathy@fourholesec.example | FileModified | 192.0.2.10 | Board packet April.pdf | SiteUrl=https://fourholesec.sharepoint.example/sites/IT |
| 2026-04-14 13:20 | lburke@fourholesec.example | MailItemsAccessed | 192.0.2.10 | - | AppId=00000002-0000-0ff1-ce00-000000000000; ClientInfoString=Client=OUTLOOK;; MailAccessType=Bind; OperationCount=1; Folder=Inbox |
| 2026-04-14 13:33 | orodriguez@fourholesec.example | MailItemsAccessed | 192.0.2.10 | - | AppId=00000002-0000-0ff1-ce00-000000000000; ClientInfoString=Client=OUTLOOK;; MailAccessType=Bind; OperationCount=9; Folder=Inbox |
| 2026-04-14 13:35 | orodriguez@fourholesec.example | SearchQueryInitiatedSharePoint | 192.0.2.10 | - | SiteUrl=https://fourholesec.sharepoint.example/sites/Billing |
| 2026-04-14 13:45 | bwest@fourholesec.example | Send | 192.0.2.10 | - | Subject withheld |
| 2026-04-14 13:49 | bwest@fourholesec.example | Send | 192.0.2.10 | - | Subject withheld |
| 2026-04-14 13:51 | jabernathy@fourholesec.example | FileModified | 192.0.2.10 | Invoice 88213.pdf | SiteUrl=https://fourholesec.sharepoint.example/sites/IT |
| 2026-04-14 14:00 | orodriguez@fourholesec.example | MailItemsAccessed | 192.0.2.10 | - | AppId=00000002-0000-0ff1-ce00-000000000000; ClientInfoString=Client=OUTLOOK;; MailAccessType=Bind; OperationCount=2; Folder=Inbox |
| 2026-04-14 14:08 | bwest@fourholesec.example | MailItemsAccessed | 192.0.2.10 | - | AppId=00000002-0000-0ff1-ce00-000000000000; ClientInfoString=Client=OUTLOOK;; MailAccessType=Bind; OperationCount=6; Folder=Inbox |
| 2026-04-14 14:20 | lburke@fourholesec.example | MessageSent | 192.0.2.10 | - | Teams; TenantInternal=True |
| 2026-04-14 14:25 | lburke@fourholesec.example | MailItemsAccessed | 192.0.2.10 | - | AppId=00000002-0000-0ff1-ce00-000000000000; ClientInfoString=Client=OUTLOOK;; MailAccessType=Bind; OperationCount=12; Folder=Inbox |
| 2026-04-14 14:27 | lburke@fourholesec.example | MailItemsAccessed | 192.0.2.10 | - | AppId=00000002-0000-0ff1-ce00-000000000000; ClientInfoString=Client=OUTLOOK;; MailAccessType=Bind; OperationCount=7; Folder=Inbox |
| 2026-04-14 14:50 | jabernathy@fourholesec.example | Send | 192.0.2.10 | - | Subject withheld |
| 2026-04-14 15:05 | orodriguez@fourholesec.example | MailItemsAccessed | 192.0.2.10 | - | AppId=00000002-0000-0ff1-ce00-000000000000; ClientInfoString=Client=OUTLOOK;; MailAccessType=Bind; OperationCount=5; Folder=Inbox |
| 2026-04-14 15:06 | orodriguez@fourholesec.example | SearchQueryInitiatedSharePoint | 192.0.2.10 | - | SiteUrl=https://fourholesec.sharepoint.example/sites/AllStaff |
| 2026-04-14 15:09 | bwest@fourholesec.example | Add service principal. | 198.51.100.73 | Mail Archive Sync | AppId=7b1e44c2-90d3-4f6a-8f5b-1c2ad0e7f9b4; AppOwnerOrganizationId=external; PublisherVerified=false |
| 2026-04-14 15:09 | bwest@fourholesec.example | Add delegated permission grant. | 198.51.100.73 | Mail Archive Sync | AppId=7b1e44c2-90d3-4f6a-8f5b-1c2ad0e7f9b4; ConsentType=Principal; Scope=offline\_access User.Read Mail.Read Files.Read.All |
| 2026-04-14 15:09 | bwest@fourholesec.example | Consent to application. | 198.51.100.73 | Mail Archive Sync | AppId=7b1e44c2-90d3-4f6a-8f5b-1c2ad0e7f9b4; IsAdminConsent=False; OnBehalfOfAll=False; Result=Success |
| 2026-04-14 15:12 | bwest@fourholesec.example | New-InboxRule | 198.51.100.73 | bwest\\. | Name=.; SubjectOrBodyContainsWords=help desk;helpdesk;IT support;security alert;unusual sign-in; MoveToFolder=RSS Feeds; MarkAsRead=True; StopProcessingRules=True |
| 2026-04-14 15:21 | bwest@fourholesec.example | MailItemsAccessed | 203.0.113.160 | bwest mailbox | AppId=7b1e44c2-90d3-4f6a-8f5b-1c2ad0e7f9b4; ClientInfoString=Client=REST;; MailAccessType=Bind; OperationCount=214; Folder=Inbox |
| 2026-04-14 15:25 | jabernathy@fourholesec.example | FileModified | 192.0.2.10 | Invoice 88213.pdf | SiteUrl=https://fourholesec.sharepoint.example/sites/AllStaff |
| 2026-04-14 15:26 | jabernathy@fourholesec.example | MessageSent | 192.0.2.10 | - | Teams; TenantInternal=True |
| 2026-04-14 15:59 | lburke@fourholesec.example | FileAccessed | 192.0.2.10 | Deposits 4-13.xlsx | SiteUrl=https://fourholesec.sharepoint.example/sites/IT |
| 2026-04-14 16:00 | lburke@fourholesec.example | FileModified | 192.0.2.10 | Board packet April.pdf | SiteUrl=https://fourholesec.sharepoint.example/sites/Billing |
| 2026-04-14 16:07 | bwest@fourholesec.example | FileAccessed | 192.0.2.10 | Invoice 88213.pdf | SiteUrl=https://fourholesec.sharepoint.example/sites/Engineering |
| 2026-04-14 16:09 | orodriguez@fourholesec.example | FileDownloaded | 192.0.2.10 | Invoice 88213.pdf | SiteUrl=https://fourholesec.sharepoint.example/sites/Engineering |
| 2026-04-14 16:20 | orodriguez@fourholesec.example | MessageSent | 192.0.2.10 | - | Teams; TenantInternal=True |
| 2026-04-14 16:21 | orodriguez@fourholesec.example | MessageSent | 192.0.2.10 | - | Teams; TenantInternal=True |
| 2026-04-14 16:40 | lburke@fourholesec.example | New-InboxRule | 192.0.2.10 | lburke\\Staking sheets | Name=Staking sheets; From=gis-noreply@fourholesec.example; MoveToFolder=Staking; StopProcessingRules=False |
| 2026-04-14 16:41 | orodriguez@fourholesec.example | MailItemsAccessed | 192.0.2.10 | - | AppId=00000002-0000-0ff1-ce00-000000000000; ClientInfoString=Client=OUTLOOK;; MailAccessType=Bind; OperationCount=10; Folder=Inbox |
| 2026-04-14 16:53 | orodriguez@fourholesec.example | FileAccessed | 192.0.2.10 | Invoice 88213.pdf | SiteUrl=https://fourholesec.sharepoint.example/sites/AllStaff |
| 2026-04-14 16:54 | lburke@fourholesec.example | FileModified | 192.0.2.10 | Rate class notes.pdf | SiteUrl=https://fourholesec.sharepoint.example/sites/Engineering |
| 2026-04-14 17:14 | orodriguez@fourholesec.example | MailItemsAccessed | 192.0.2.10 | - | AppId=00000002-0000-0ff1-ce00-000000000000; ClientInfoString=Client=OUTLOOK;; MailAccessType=Bind; OperationCount=7; Folder=Inbox |
| 2026-04-14 17:17 | lburke@fourholesec.example | FileDownloaded | 192.0.2.10 | Deposits 4-13.xlsx | SiteUrl=https://fourholesec.sharepoint.example/sites/AllStaff |
| 2026-04-14 17:20 | lburke@fourholesec.example | MailItemsAccessed | 192.0.2.10 | - | AppId=00000002-0000-0ff1-ce00-000000000000; ClientInfoString=Client=OUTLOOK;; MailAccessType=Bind; OperationCount=6; Folder=Inbox |
| 2026-04-14 17:36 | lburke@fourholesec.example | FileModified | 192.0.2.10 | 2026 capital credits.xlsx | SiteUrl=https://fourholesec.sharepoint.example/sites/IT |
| 2026-04-14 17:37 | bwest@fourholesec.example | MessageSent | 192.0.2.10 | - | Teams; TenantInternal=True |
| 2026-04-14 17:40 | orodriguez@fourholesec.example | MessageSent | 192.0.2.10 | - | Teams; TenantInternal=True |
| 2026-04-14 17:41 | orodriguez@fourholesec.example | FileDownloaded | 192.0.2.10 | Rate class notes.pdf | SiteUrl=https://fourholesec.sharepoint.example/sites/Engineering |
| 2026-04-14 17:50 | bwest@fourholesec.example | FileDownloaded | 192.0.2.10 | Apr billing exceptions.xlsx | SiteUrl=https://fourholesec.sharepoint.example/sites/IT |
| 2026-04-14 17:54 | lburke@fourholesec.example | FileDownloaded | 192.0.2.10 | Rate class notes.pdf | SiteUrl=https://fourholesec.sharepoint.example/sites/IT |
| 2026-04-14 17:57 | bwest@fourholesec.example | FileAccessed | 192.0.2.10 | Rate class notes.pdf | SiteUrl=https://fourholesec.sharepoint.example/sites/IT |
| 2026-04-14 18:02 | bwest@fourholesec.example | MailItemsAccessed | 192.0.2.10 | - | AppId=00000002-0000-0ff1-ce00-000000000000; ClientInfoString=Client=OUTLOOK;; MailAccessType=Bind; OperationCount=3; Folder=Inbox |
| 2026-04-14 18:09 | orodriguez@fourholesec.example | MailItemsAccessed | 192.0.2.10 | - | AppId=00000002-0000-0ff1-ce00-000000000000; ClientInfoString=Client=OUTLOOK;; MailAccessType=Bind; OperationCount=8; Folder=Inbox |
| 2026-04-14 18:13 | bwest@fourholesec.example | FileAccessed | 192.0.2.10 | Board packet April.pdf | SiteUrl=https://fourholesec.sharepoint.example/sites/Engineering |
| 2026-04-14 18:29 | bwest@fourholesec.example | FileAccessed | 192.0.2.10 | Pole inspection route 7.xlsx | SiteUrl=https://fourholesec.sharepoint.example/sites/Billing |
| 2026-04-14 18:33 | lburke@fourholesec.example | FileDownloaded | 192.0.2.10 | Outage call list.xlsx | SiteUrl=https://fourholesec.sharepoint.example/sites/IT |
| 2026-04-14 18:57 | bwest@fourholesec.example | MessageSent | 192.0.2.10 | - | Teams; TenantInternal=True |
| 2026-04-14 19:01 | jabernathy@fourholesec.example | FileModified | 192.0.2.10 | Rate class notes.pdf | SiteUrl=https://fourholesec.sharepoint.example/sites/Billing |
| 2026-04-14 19:14 | lburke@fourholesec.example | FileAccessed | 192.0.2.10 | Deposits 4-13.xlsx | SiteUrl=https://fourholesec.sharepoint.example/sites/AllStaff |
| 2026-04-14 19:23 | orodriguez@fourholesec.example | Send | 192.0.2.10 | - | Subject withheld |
| 2026-04-14 19:25 | lburke@fourholesec.example | MailItemsAccessed | 192.0.2.10 | - | AppId=00000002-0000-0ff1-ce00-000000000000; ClientInfoString=Client=OUTLOOK;; MailAccessType=Bind; OperationCount=7; Folder=Inbox |
| 2026-04-14 19:31 | bwest@fourholesec.example | FileAccessed | 192.0.2.10 | Outage call list.xlsx | SiteUrl=https://fourholesec.sharepoint.example/sites/Billing |
| 2026-04-14 19:35 | lburke@fourholesec.example | FileDownloaded | 192.0.2.10 | Pole inspection route 7.xlsx | SiteUrl=https://fourholesec.sharepoint.example/sites/Engineering |
| 2026-04-14 19:46 | lburke@fourholesec.example | SearchQueryInitiatedSharePoint | 192.0.2.10 | - | SiteUrl=https://fourholesec.sharepoint.example/sites/Engineering |

… (168 more rows in the original file)

**Sheet: TeamsChat**

| TimeUTC | From | Origin | Type | Content |
|---|---|---|---|---|
| 2026-04-14 14:36 | servicedesk@fhec-itsupport.example | External | ChatCreated | 1:1 chat with bwest@fourholesec.example. Display name "IT Service Desk". Sender tenant is not federated-listed; external access is open to all. |
| 2026-04-14 14:36 | servicedesk@fhec-itsupport.example | External | Message | Hi Bernice, this is the IT Service Desk. We are seeing a very large number of spam messages hitting your mailbox this morning. Is that right? |
| 2026-04-14 14:37 | bwest@fourholesec.example | Internal | Message | YES hundreds!! I cant even see my real email, I have members waiting on deposit letters |
| 2026-04-14 14:37 | servicedesk@fhec-itsupport.example | External | Message | Understood, we can get this cleaned up for you. I am going to call you here in Teams so we can install the updated mail filter together. |
| 2026-04-14 14:38 | servicedesk@fhec-itsupport.example | External | CallStarted | Audio call. Participants: 2 |
| 2026-04-14 14:45 | servicedesk@fhec-itsupport.example | External | Message | Please open microsoft.com/devicelogin and type this code so the filter can link to your mailbox: \[code removed\]. Approve the prompt on your phone. |
| 2026-04-14 14:49 | bwest@fourholesec.example | Internal | Message | ok it says I am signed in |
| 2026-04-14 14:52 | servicedesk@fhec-itsupport.example | External | Message | Perfect. Now press the Windows key, type Quick Assist, open it and choose "Get help". Your security code is \[code removed\]. |
| 2026-04-14 15:17 | servicedesk@fhec-itsupport.example | External | Message | All done. The filter needs a few days to learn. You may see a small window open now and then, that is normal. Please leave your computer on overnight. |
| 2026-04-14 15:18 | servicedesk@fhec-itsupport.example | External | CallEnded | Duration 00:39:37 |
| 2026-04-14 15:18 | bwest@fourholesec.example | Internal | Message | thank you so much!! already slowing down |
| 2026-04-15 13:20 | jabernathy@fourholesec.example | Internal | Message | Morning Bernice, did the deposit letters for the Harleyville accounts go out? |
| 2026-04-15 13:24 | bwest@fourholesec.example | Internal | Message | Yes ma'am all 14 went yesterday afternoon |

**Sheet: MessageTrace**

| ReceivedUTC | Sender | Recipient | Subject | Status |
|---|---|---|---|---|
| 2026-04-13 11:31 | member@mailhost.example | bwest@fourholesec.example | RE: new service at Hwy 78 | Delivered |
| 2026-04-13 11:36 | board-list@fourholesec.example | orodriguez@fourholesec.example | April outage summary | Delivered |
| 2026-04-13 11:46 | billing@pinopolispower.example | bwest@fourholesec.example | RE: new service at Hwy 78 | Delivered |
| 2026-04-13 11:49 | statewide-news@sccoopnews.example | orodriguez@fourholesec.example | Veeam last 24h | Delivered |
| 2026-04-13 12:03 | billing@pinopolispower.example | lburke@fourholesec.example | Meeting moved to 2 | Delivered |
| 2026-04-13 12:07 | board-list@fourholesec.example | bwest@fourholesec.example | Board packet | Delivered |
| 2026-04-13 12:08 | gis-noreply@fourholesec.example | jabernathy@fourholesec.example | RE: deposit letter | Delivered |
| 2026-04-13 12:46 | gis-noreply@fourholesec.example | bwest@fourholesec.example | Veeam last 24h | Delivered |
| 2026-04-13 12:53 | veeam@fourholesec.example | bwest@fourholesec.example | Meeting moved to 2 | Delivered |
| 2026-04-13 13:01 | ap@dorchesterpole.example | lburke@fourholesec.example | RE: deposit letter | Delivered |
| 2026-04-13 13:07 | veeam@fourholesec.example | bwest@fourholesec.example | Board packet | Delivered |
| 2026-04-13 13:09 | ap@dorchesterpole.example | lburke@fourholesec.example | April outage summary | Delivered |
| 2026-04-13 13:14 | veeam@fourholesec.example | lburke@fourholesec.example | Veeam last 24h | Delivered |
| 2026-04-13 13:30 | board-list@fourholesec.example | jabernathy@fourholesec.example | April outage summary | Delivered |
| 2026-04-13 13:33 | member@mailhost.example | bwest@fourholesec.example | April outage summary | Delivered |
| 2026-04-13 13:36 | orders@linemansupply.example | bwest@fourholesec.example | Veeam last 24h | Delivered |
| 2026-04-13 13:40 | billing@pinopolispower.example | bwest@fourholesec.example | RE: new service at Hwy 78 | Delivered |
| 2026-04-13 13:43 | veeam@fourholesec.example | jabernathy@fourholesec.example | RE: new service at Hwy 78 | Delivered |
| 2026-04-13 13:46 | statewide-news@sccoopnews.example | bwest@fourholesec.example | Board packet | Delivered |
| 2026-04-13 13:59 | ap@dorchesterpole.example | jabernathy@fourholesec.example | RE: new service at Hwy 78 | Delivered |
| 2026-04-13 14:30 | ap@dorchesterpole.example | orodriguez@fourholesec.example | Veeam last 24h | Delivered |
| 2026-04-13 14:36 | member@mailhost.example | jabernathy@fourholesec.example | Meeting moved to 2 | Delivered |
| 2026-04-13 14:54 | veeam@fourholesec.example | bwest@fourholesec.example | Meeting moved to 2 | Delivered |
| 2026-04-13 14:58 | board-list@fourholesec.example | jabernathy@fourholesec.example | Veeam last 24h | Delivered |
| 2026-04-13 16:09 | board-list@fourholesec.example | jabernathy@fourholesec.example | Board packet | Delivered |
| 2026-04-13 16:23 | gis-noreply@fourholesec.example | orodriguez@fourholesec.example | April outage summary | Delivered |
| 2026-04-13 16:27 | billing@pinopolispower.example | lburke@fourholesec.example | Meeting moved to 2 | Delivered |
| 2026-04-13 16:43 | billing@pinopolispower.example | lburke@fourholesec.example | Meeting moved to 2 | Delivered |
| 2026-04-13 16:45 | board-list@fourholesec.example | jabernathy@fourholesec.example | April outage summary | Delivered |
| 2026-04-13 16:46 | gis-noreply@fourholesec.example | orodriguez@fourholesec.example | RE: new service at Hwy 78 | Delivered |
| 2026-04-13 16:54 | board-list@fourholesec.example | jabernathy@fourholesec.example | Invoice attached | Delivered |
| 2026-04-13 16:55 | board-list@fourholesec.example | lburke@fourholesec.example | Board packet | Delivered |
| 2026-04-13 16:59 | billing@pinopolispower.example | lburke@fourholesec.example | PO 22817 shipped | Delivered |
| 2026-04-13 17:08 | statewide-news@sccoopnews.example | bwest@fourholesec.example | Board packet | Delivered |
| 2026-04-13 17:14 | billing@pinopolispower.example | lburke@fourholesec.example | April outage summary | Delivered |
| 2026-04-13 17:16 | gis-noreply@fourholesec.example | orodriguez@fourholesec.example | RE: deposit letter | Delivered |
| 2026-04-13 17:19 | orders@linemansupply.example | bwest@fourholesec.example | Board packet | Delivered |
| 2026-04-13 17:21 | statewide-news@sccoopnews.example | orodriguez@fourholesec.example | Invoice attached | Delivered |
| 2026-04-13 17:31 | billing@pinopolispower.example | bwest@fourholesec.example | Board packet | Delivered |
| 2026-04-13 17:41 | gis-noreply@fourholesec.example | bwest@fourholesec.example | Meeting moved to 2 | Delivered |
| 2026-04-13 17:45 | veeam@fourholesec.example | lburke@fourholesec.example | RE: new service at Hwy 78 | Delivered |
| 2026-04-13 17:45 | statewide-news@sccoopnews.example | bwest@fourholesec.example | Meeting moved to 2 | Delivered |
| 2026-04-13 17:52 | statewide-news@sccoopnews.example | orodriguez@fourholesec.example | Invoice attached | Delivered |
| 2026-04-13 17:59 | veeam@fourholesec.example | lburke@fourholesec.example | Veeam last 24h | Delivered |
| 2026-04-13 18:12 | member@mailhost.example | orodriguez@fourholesec.example | RE: new service at Hwy 78 | Delivered |
| 2026-04-13 18:28 | veeam@fourholesec.example | jabernathy@fourholesec.example | Invoice attached | Delivered |
| 2026-04-13 18:38 | board-list@fourholesec.example | orodriguez@fourholesec.example | Invoice attached | Delivered |
| 2026-04-13 18:42 | member@mailhost.example | orodriguez@fourholesec.example | PO 22817 shipped | Delivered |
| 2026-04-13 18:42 | board-list@fourholesec.example | lburke@fourholesec.example | Invoice attached | Delivered |
| 2026-04-13 18:48 | billing@pinopolispower.example | jabernathy@fourholesec.example | Veeam last 24h | Delivered |
| 2026-04-13 18:51 | board-list@fourholesec.example | jabernathy@fourholesec.example | Invoice attached | Delivered |
| 2026-04-13 18:53 | ap@dorchesterpole.example | jabernathy@fourholesec.example | Veeam last 24h | Delivered |
| 2026-04-13 18:56 | ap@dorchesterpole.example | bwest@fourholesec.example | RE: new service at Hwy 78 | Delivered |
| 2026-04-13 19:10 | orders@linemansupply.example | bwest@fourholesec.example | RE: deposit letter | Delivered |
| 2026-04-13 19:12 | board-list@fourholesec.example | bwest@fourholesec.example | RE: deposit letter | Delivered |
| 2026-04-13 19:21 | board-list@fourholesec.example | orodriguez@fourholesec.example | April outage summary | Delivered |
| 2026-04-13 19:28 | billing@pinopolispower.example | bwest@fourholesec.example | RE: deposit letter | Delivered |
| 2026-04-13 19:33 | billing@pinopolispower.example | jabernathy@fourholesec.example | Veeam last 24h | Delivered |
| 2026-04-13 19:40 | member@mailhost.example | lburke@fourholesec.example | RE: deposit letter | Delivered |

… (1,315 more rows in the original file)

## IR-2026-014\_powershell\_4104.txt

[Open the file](inputs/IR-2026-014_powershell_4104.txt) · text, 6 KB

```
# Microsoft-Windows-PowerShell/Operational, Event ID 4104, 2026-04-14 00:00Z to 2026-04-17 02:14Z
# Hosts with script block logging on: FHEC-BK01, FHEC-ADM01
# Export: J. Rice, 2026-05-06. Times UTC.

------------------------------------------------------------------------------
Entry        : 1
TimeCreated  : 2026-04-14T02:01:29Z
Computer     : FHEC-BK01.fhec.local
User         : FHEC\svc-bkpadm
ScriptBlockId: 6e6292e2-7354-4fd9-a95f-9d34ec3e82e8
Path         : C:\Scripts\veeam-report.ps1
ScriptBlockText:

Import-Module Veeam.Backup.PowerShell
$s = Get-VBRBackupSession | Where-Object { $_.CreationTime -gt (Get-Date).AddHours(-24) }
$body = $s | Select-Object JobName, Result, CreationTime | ConvertTo-Html
Send-MailMessage -To it@fourholesec.example -From veeam@fourholesec.example -Subject "Veeam last 24h" -Body ($body | Out-String) -BodyAsHtml -SmtpServer 10.20.5.18

------------------------------------------------------------------------------
Entry        : 2
TimeCreated  : 2026-04-14T06:20:14Z
Computer     : FHEC-BK01.fhec.local
User         : FHEC\svc-pdq
ScriptBlockId: 9a23c8ea-227a-4ba4-acd3-c6743f17c721
Path         : 
ScriptBlockText:

Get-CimInstance Win32_QuickFixEngineering | Select-Object HotFixID,InstalledOn | ConvertTo-Json -Compress

------------------------------------------------------------------------------
Entry        : 3
TimeCreated  : 2026-04-14T18:25:04Z
Computer     : FHEC-ADM01.fhec.local
User         : FHEC\adm-orodriguez
ScriptBlockId: 1f077820-64fc-4727-a669-51ee41495e86
Path         : C:\Scripts\stale-accounts.ps1
ScriptBlockText:

# stale account check - OR 2024-11
$cut = (Get-Date).AddDays(-90)
Get-ADUser -Filter * -Properties LastLogonDate, Enabled |
  Where-Object { $_.Enabled -and $_.LastLogonDate -lt $cut } |
  Select-Object SamAccountName, LastLogonDate |
  Export-Csv C:\Scripts\out\stale.csv -NoTypeInformation

------------------------------------------------------------------------------
Entry        : 4
TimeCreated  : 2026-04-15T02:01:30Z
Computer     : FHEC-BK01.fhec.local
User         : FHEC\svc-bkpadm
ScriptBlockId: 18a901bd-ea61-4993-a2a4-eee06ffbc65a
Path         : C:\Scripts\veeam-report.ps1
ScriptBlockText:

Import-Module Veeam.Backup.PowerShell
$s = Get-VBRBackupSession | Where-Object { $_.CreationTime -gt (Get-Date).AddHours(-24) }
$body = $s | Select-Object JobName, Result, CreationTime | ConvertTo-Html
Send-MailMessage -To it@fourholesec.example -From veeam@fourholesec.example -Subject "Veeam last 24h" -Body ($body | Out-String) -BodyAsHtml -SmtpServer 10.20.5.18

------------------------------------------------------------------------------
Entry        : 5
TimeCreated  : 2026-04-15T06:20:41Z
Computer     : FHEC-BK01.fhec.local
User         : FHEC\svc-pdq
ScriptBlockId: 204f5ea9-b85c-48b2-a433-80d86457872a
Path         : 
ScriptBlockText:

Get-CimInstance Win32_QuickFixEngineering | Select-Object HotFixID,InstalledOn | ConvertTo-Json -Compress

------------------------------------------------------------------------------
Entry        : 6
TimeCreated  : 2026-04-15T17:16:49Z
Computer     : FHEC-BK01.fhec.local
User         : NT AUTHORITY\SYSTEM
ScriptBlockId: 4e89ca5d-eab2-43e1-a365-e01b44125d03
Path         : 
ScriptBlockText:

$p='C:\Program Files\Windows Defender Advanced Threat Protection\';
'MsSense.exe','SenseCncProxy.exe','SenseIR.exe','SenseNdr.exe' | % { $f=(gci $p -r -fi $_ -ea 0 | select -f 1).FullName; if($f){ New-NetFirewallRule -DisplayName ('Core Networking - Teredo '+$_.Length) -Direction Outbound -Program $f -Action Block -Profile Any | Out-Null } }

------------------------------------------------------------------------------
Entry        : 7
TimeCreated  : 2026-04-15T18:09:03Z
Computer     : FHEC-BK01.fhec.local
User         : NT AUTHORITY\SYSTEM
ScriptBlockId: 78806406-caea-4a9e-adee-6d0f1b451d73
Path         : C:\ProgramData\VSCode\v.ps1
ScriptBlockText:

Add-Type -AssemblyName System.Security
$c = New-Object System.Data.SqlClient.SqlConnection("Server=localhost\VEEAMSQL2017;Database=VeeamBackup;Integrated Security=True")
$c.Open()
$q = $c.CreateCommand(); $q.CommandText = "SELECT user_name, password, description FROM dbo.Credentials WHERE password <> ''"
$r = $q.ExecuteReader()
while ($r.Read()) { Unprotect-Row $r }
[... block 1 of 2 ends. Block 2, function Unprotect-Row, withheld by J. Rice: calls ProtectedData.Unprotect with LocalMachine scope and prints user, password, description ...]

------------------------------------------------------------------------------
Entry        : 8
TimeCreated  : 2026-04-16T02:01:28Z
Computer     : FHEC-BK01.fhec.local
User         : FHEC\svc-bkpadm
ScriptBlockId: 16a1747d-4e21-486f-aaa8-0986cfa33623
Path         : C:\Scripts\veeam-report.ps1
ScriptBlockText:

Import-Module Veeam.Backup.PowerShell
$s = Get-VBRBackupSession | Where-Object { $_.CreationTime -gt (Get-Date).AddHours(-24) }
$body = $s | Select-Object JobName, Result, CreationTime | ConvertTo-Html
Send-MailMessage -To it@fourholesec.example -From veeam@fourholesec.example -Subject "Veeam last 24h" -Body ($body | Out-String) -BodyAsHtml -SmtpServer 10.20.5.18

------------------------------------------------------------------------------
Entry        : 9
TimeCreated  : 2026-04-16T06:20:22Z
Computer     : FHEC-BK01.fhec.local
User         : FHEC\svc-pdq
ScriptBlockId: a1fbca96-ca4f-4e61-aeab-89d1cda56810
Path         : 
ScriptBlockText:

Get-CimInstance Win32_QuickFixEngineering | Select-Object HotFixID,InstalledOn | ConvertTo-Json -Compress

------------------------------------------------------------------------------
Entry        : 10
TimeCreated  : 2026-04-17T01:36:22Z
Computer     : FHEC-BK01.fhec.local
User         : NT AUTHORITY\SYSTEM
ScriptBlockId: b383dfc9-bb39-4193-a7bd-e8d903f1b163
Path         : C:\ProgramData\VSCode\r.ps1
ScriptBlockText:

Import-Module Veeam.Backup.PowerShell
Get-VBRJob | Disable-VBRJob | Out-Null
Get-VBRBackup | ForEach-Object { Remove-VBRBackup -Backup $_ -FromDisk -Confirm:$false }
Get-VBRBackupRepository | Select-Object Name, Path
```

## IR-2026-014\_windows\_events.csv

[Open the file](inputs/IR-2026-014_windows_events.csv) · CSV table, 249 KB

| RecordNo | TimeUTC | Host | Channel | EventID | User | Image | CommandLine | ParentImage | Detail |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-04-14T00:05:05.376Z | FHEC-DC01 | Security | 4769 | svc-cis@FHEC.LOCAL |   |   |   | ServiceName=svc-mdm; TicketEncryptionType=0x17; TicketOptions=0x40810000; ClientAddress=10.20.5.18; Status=0x0 |
| 2 | 2026-04-14T00:16:14.484Z | FHEC-DC01 | Sysmon | 1 | NT AUTHORITY\\SYSTEM | C:\\Windows\\System32\\taskhostw.exe | taskhostw.exe | C:\\Windows\\System32\\svchost.exe | OriginalFileName=taskhostw.exe |
| 3 | 2026-04-14T00:21:36.448Z | FHEC-WS108 | Sysmon | 1 | NT AUTHORITY\\SYSTEM | C:\\Windows\\System32\\taskhostw.exe | taskhostw.exe | C:\\Windows\\System32\\svchost.exe | OriginalFileName=taskhostw.exe |
| 4 | 2026-04-14T00:35:32.000Z | FHEC-CA01 | Security | 4886 | FHEC\\FHEC-WS108\$ |   |   |   | RequestID=4458; Requester=FHEC\\FHEC-WS108\$; CertificateTemplate=FHEC-Machine; Subject=CN=FHEC-WS108.fhec.local; SAN=dns:FHEC-WS108.fhec.local |
| 5 | 2026-04-14T00:35:32.300Z | FHEC-CA01 | Security | 4887 | FHEC\\FHEC-WS108\$ |   |   |   | RequestID=4458; Requester=FHEC\\FHEC-WS108\$; CertificateTemplate=FHEC-Machine; Subject=CN=FHEC-WS108.fhec.local; SAN=dns:FHEC-WS108.fhec.local; Disposition=Issued |
| 6 | 2026-04-14T00:43:38.194Z | FHEC-FS01 | Sysmon | 1 | NT AUTHORITY\\SYSTEM | C:\\Windows\\System32\\taskhostw.exe | taskhostw.exe | C:\\Windows\\System32\\svchost.exe | OriginalFileName=taskhostw.exe |
| 7 | 2026-04-14T01:10:31.907Z | FHEC-DC01 | Security | 4769 | FHEC-APP01\$@FHEC.LOCAL |   |   |   | ServiceName=FHEC-APP01\$; TicketEncryptionType=0x12; TicketOptions=0x40810000; ClientAddress=10.20.5.18; Status=0x0 |
| 8 | 2026-04-14T02:04:11.303Z | FHEC-DC01 | Security | 4768 | svc-bkpadm |   |   |   | PreAuthType=2; TicketEncryptionType=0x12; ClientAddress=10.20.5.21; Status=0x0 |
| 9 | 2026-04-14T02:08:18.139Z | FHEC-DC01 | Sysmon | 1 | NT AUTHORITY\\SYSTEM | C:\\Windows\\System32\\wbem\\WmiPrvSE.exe | C:\\Windows\\system32\\wbem\\wmiprvse.exe -secured -Embedding | C:\\Windows\\System32\\svchost.exe | OriginalFileName=WmiPrvSE.exe |
| 10 | 2026-04-14T02:18:30.467Z | FHEC-ADM01 | Sysmon | 1 | NT AUTHORITY\\SYSTEM | C:\\Windows\\System32\\conhost.exe | \\??\\C:\\Windows\\system32\\conhost.exe 0xffffffff -ForceV1 | C:\\Windows\\System32\\cmd.exe | OriginalFileName=conhost.exe |
| 11 | 2026-04-14T02:34:00.529Z | FHEC-BK01 | Sysmon | 1 | FHEC\\svc-bkpadm | C:\\Program Files\\Veeam\\Backup and Replication\\Backup\\Veeam.Backup.Manager.exe | "Veeam.Backup.Manager.exe" startbackupjob owner=\[vbsvc\] "Nightly FHEC-GIS01" Normal | C:\\Program Files\\Veeam\\Backup and Replication\\Backup\\Veeam.Backup.Service.exe | OriginalFileName=Veeam.Backup.Manager.exe |
| 12 | 2026-04-14T02:50:40.264Z | FHEC-ADM01 | Sysmon | 1 | NT AUTHORITY\\SYSTEM | C:\\Windows\\System32\\conhost.exe | \\??\\C:\\Windows\\system32\\conhost.exe 0xffffffff -ForceV1 | C:\\Windows\\System32\\cmd.exe | OriginalFileName=conhost.exe |
| 13 | 2026-04-14T03:01:52.305Z | FHEC-FS01 | Sysmon | 1 | NT AUTHORITY\\SYSTEM | C:\\Windows\\System32\\gpupdate.exe | gpupdate.exe /target:computer | C:\\Windows\\System32\\svchost.exe | OriginalFileName=gpupdate.exe |
| 14 | 2026-04-14T03:02:00.292Z | FHEC-BK01 | Sysmon | 1 | FHEC\\svc-bkpadm | C:\\Program Files\\Veeam\\Backup and Replication\\Backup\\Veeam.Backup.Manager.exe | "Veeam.Backup.Manager.exe" startbackupjob owner=\[vbsvc\] "Nightly FHEC-FS01" Normal | C:\\Program Files\\Veeam\\Backup and Replication\\Backup\\Veeam.Backup.Service.exe | OriginalFileName=Veeam.Backup.Manager.exe |
| 15 | 2026-04-14T03:14:08.508Z | FHEC-CA01 | Sysmon | 1 | NT AUTHORITY\\SYSTEM | C:\\Windows\\System32\\SearchProtocolHost.exe | "C:\\Windows\\system32\\SearchProtocolHost.exe" Global\\UsGthrFltPipeMssGthrPipe | C:\\Windows\\System32\\SearchIndexer.exe | OriginalFileName=SearchProtocolHost.exe |
| 16 | 2026-04-14T03:17:01.594Z | FHEC-DC01 | Security | 4769 | FHEC-APP01\$@FHEC.LOCAL |   |   |   | ServiceName=krbtgt; TicketEncryptionType=0x12; TicketOptions=0x40810000; ClientAddress=10.20.5.18; Status=0x0 |
| 17 | 2026-04-14T03:34:50.720Z | FHEC-WS121 | Sysmon | 1 | NT AUTHORITY\\SYSTEM | C:\\Windows\\System32\\conhost.exe | \\??\\C:\\Windows\\system32\\conhost.exe 0xffffffff -ForceV1 | C:\\Windows\\System32\\cmd.exe | OriginalFileName=conhost.exe |
| 18 | 2026-04-14T03:40:26.728Z | FHEC-BK01 | Sysmon | 1 | NT AUTHORITY\\SYSTEM | C:\\Windows\\System32\\SearchProtocolHost.exe | "C:\\Windows\\system32\\SearchProtocolHost.exe" Global\\UsGthrFltPipeMssGthrPipe | C:\\Windows\\System32\\SearchIndexer.exe | OriginalFileName=SearchProtocolHost.exe |
| 19 | 2026-04-14T03:40:49.190Z | FHEC-WS114 | Sysmon | 1 | NT AUTHORITY\\SYSTEM | C:\\Windows\\System32\\taskhostw.exe | taskhostw.exe | C:\\Windows\\System32\\svchost.exe | OriginalFileName=taskhostw.exe |
| 20 | 2026-04-14T04:10:31.196Z | FHEC-WS121 | Sysmon | 1 | NT AUTHORITY\\SYSTEM | C:\\Program Files (x86)\\ScreenConnect Client (4f1cd2a09b7e3358)\\ScreenConnect.WindowsClient.exe | "C:\\Program Files (x86)\\ScreenConnect Client (4f1cd2a09b7e3358)\\ScreenConnect.WindowsClient.exe" "RunRole" "SystemTray" | C:\\Program Files (x86)\\ScreenConnect Client (4f1cd2a09b7e3358)\\ScreenConnect.ClientService.exe | OriginalFileName=ScreenConnect.WindowsClient.exe |
| 21 | 2026-04-14T04:18:00.922Z | FHEC-BK01 | Sysmon | 1 | FHEC\\svc-bkpadm | C:\\Program Files\\Veeam\\Backup and Replication\\Backup\\Veeam.Backup.Manager.exe | "Veeam.Backup.Manager.exe" startbackupjob owner=\[vbsvc\] "Nightly FHEC-GIS01" Normal | C:\\Program Files\\Veeam\\Backup and Replication\\Backup\\Veeam.Backup.Service.exe | OriginalFileName=Veeam.Backup.Manager.exe |
| 22 | 2026-04-14T04:25:04.063Z | FHEC-DC01 | Security | 4769 | FHEC-WS108\$@FHEC.LOCAL |   |   |   | ServiceName=svc-cis; TicketEncryptionType=0x12; TicketOptions=0x40810000; ClientAddress=10.20.14.108; Status=0x0 |
| 23 | 2026-04-14T04:33:27.986Z | FHEC-WS114 | Sysmon | 1 | NT AUTHORITY\\SYSTEM | C:\\Windows\\System32\\wuauclt.exe | "C:\\Windows\\system32\\wuauclt.exe" /RunHandlerComServer | C:\\Windows\\System32\\svchost.exe | OriginalFileName=wuauclt.exe |
| 24 | 2026-04-14T04:58:40.379Z | FHEC-APP01 | Sysmon | 1 | NT AUTHORITY\\SYSTEM | C:\\Windows\\System32\\SearchProtocolHost.exe | "C:\\Windows\\system32\\SearchProtocolHost.exe" Global\\UsGthrFltPipeMssGthrPipe | C:\\Windows\\System32\\SearchIndexer.exe | OriginalFileName=SearchProtocolHost.exe |
| 25 | 2026-04-14T05:00:28.659Z | FHEC-BK01 | Sysmon | 1 | NT AUTHORITY\\SYSTEM | C:\\Windows\\System32\\svchost.exe | C:\\Windows\\system32\\svchost.exe -k netsvcs -p -s Schedule | C:\\Windows\\System32\\services.exe | OriginalFileName=svchost.exe |
| 26 | 2026-04-14T05:12:01.049Z | FHEC-DC01 | Security | 4769 | FHEC-APP01\$@FHEC.LOCAL |   |   |   | ServiceName=svc-cis; TicketEncryptionType=0x12; TicketOptions=0x40810000; ClientAddress=10.20.5.18; Status=0x0 |
| 27 | 2026-04-14T05:21:04.720Z | FHEC-DC01 | Sysmon | 1 | NT AUTHORITY\\SYSTEM | C:\\Windows\\System32\\svchost.exe | C:\\Windows\\system32\\svchost.exe -k netsvcs -p -s Schedule | C:\\Windows\\System32\\services.exe | OriginalFileName=svchost.exe |
| 28 | 2026-04-14T05:23:01.000Z | FHEC-CA01 | Security | 4886 | FHEC\\FHEC-WS108\$ |   |   |   | RequestID=4459; Requester=FHEC\\FHEC-WS108\$; CertificateTemplate=FHEC-Machine; Subject=CN=FHEC-WS108.fhec.local; SAN=dns:FHEC-WS108.fhec.local |
| 29 | 2026-04-14T05:23:01.300Z | FHEC-CA01 | Security | 4887 | FHEC\\FHEC-WS108\$ |   |   |   | RequestID=4459; Requester=FHEC\\FHEC-WS108\$; CertificateTemplate=FHEC-Machine; Subject=CN=FHEC-WS108.fhec.local; SAN=dns:FHEC-WS108.fhec.local; Disposition=Issued |
| 30 | 2026-04-14T05:28:29.151Z | FHEC-WS121 | Sysmon | 1 | NT AUTHORITY\\SYSTEM | C:\\Windows\\System32\\taskhostw.exe | taskhostw.exe | C:\\Windows\\System32\\svchost.exe | OriginalFileName=taskhostw.exe |
| 31 | 2026-04-14T05:29:00.581Z | FHEC-BK01 | Sysmon | 1 | FHEC\\svc-bkpadm | C:\\Program Files\\Veeam\\Backup and Replication\\Backup\\Veeam.Backup.Manager.exe | "Veeam.Backup.Manager.exe" startbackupjob owner=\[vbsvc\] "Nightly FHEC-FS01" Normal | C:\\Program Files\\Veeam\\Backup and Replication\\Backup\\Veeam.Backup.Service.exe | OriginalFileName=Veeam.Backup.Manager.exe |
| 32 | 2026-04-14T05:37:00.403Z | FHEC-BK01 | Sysmon | 1 | FHEC\\svc-bkpadm | C:\\Program Files\\Veeam\\Backup and Replication\\Backup\\Veeam.Backup.Manager.exe | "Veeam.Backup.Manager.exe" startbackupjob owner=\[vbsvc\] "Nightly FHEC-SQL01" Normal | C:\\Program Files\\Veeam\\Backup and Replication\\Backup\\Veeam.Backup.Service.exe | OriginalFileName=Veeam.Backup.Manager.exe |
| 33 | 2026-04-14T05:41:00.908Z | FHEC-BK01 | Sysmon | 1 | FHEC\\svc-bkpadm | C:\\Program Files\\Veeam\\Backup and Replication\\Backup\\Veeam.Backup.Manager.exe | "Veeam.Backup.Manager.exe" startbackupjob owner=\[vbsvc\] "Nightly FHEC-FS01" Normal | C:\\Program Files\\Veeam\\Backup and Replication\\Backup\\Veeam.Backup.Service.exe | OriginalFileName=Veeam.Backup.Manager.exe |
| 34 | 2026-04-14T05:41:45.719Z | FHEC-DC01 | Security | 4769 | FHEC-WS114\$@FHEC.LOCAL |   |   |   | ServiceName=FHEC-APP01\$; TicketEncryptionType=0x12; TicketOptions=0x40810000; ClientAddress=10.20.14.114; Status=0x0 |
| 35 | 2026-04-14T05:55:00.658Z | FHEC-BK01 | Sysmon | 1 | FHEC\\svc-bkpadm | C:\\Program Files\\Veeam\\Backup and Replication\\Backup\\Veeam.Backup.Manager.exe | "Veeam.Backup.Manager.exe" startbackupjob owner=\[vbsvc\] "Nightly FHEC-GIS01" Normal | C:\\Program Files\\Veeam\\Backup and Replication\\Backup\\Veeam.Backup.Service.exe | OriginalFileName=Veeam.Backup.Manager.exe |
| 36 | 2026-04-14T05:59:00.986Z | FHEC-BK01 | Sysmon | 1 | FHEC\\svc-bkpadm | C:\\Program Files\\Veeam\\Backup and Replication\\Backup\\Veeam.Backup.Manager.exe | "Veeam.Backup.Manager.exe" startbackupjob owner=\[vbsvc\] "Nightly FHEC-FS01" Normal | C:\\Program Files\\Veeam\\Backup and Replication\\Backup\\Veeam.Backup.Service.exe | OriginalFileName=Veeam.Backup.Manager.exe |
| 37 | 2026-04-14T06:05:05.020Z | FHEC-DC01 | Security | 4769 | svc-cis@FHEC.LOCAL |   |   |   | ServiceName=svc-mdm; TicketEncryptionType=0x17; TicketOptions=0x40810000; ClientAddress=10.20.5.18; Status=0x0 |
| 38 | 2026-04-14T06:07:47.195Z | FHEC-DC01 | Security | 4769 | FHEC-WS108\$@FHEC.LOCAL |   |   |   | ServiceName=svc-oms; TicketEncryptionType=0x12; TicketOptions=0x40810000; ClientAddress=10.20.14.108; Status=0x0 |
| 39 | 2026-04-14T06:09:42.918Z | FHEC-BK01 | Sysmon | 1 | NT AUTHORITY\\SYSTEM | C:\\Windows\\System32\\gpupdate.exe | gpupdate.exe /target:computer | C:\\Windows\\System32\\svchost.exe | OriginalFileName=gpupdate.exe |
| 40 | 2026-04-14T06:10:59.555Z | FHEC-WS114 | System | 7045 | NT AUTHORITY\\SYSTEM |   |   |   | ServiceName=PDQInventory-Scanner-1; ImagePath=%SystemRoot%\\AdminArsenal\\PDQInventory-Scanner\\service-1\\PDQInventory-Scanner-1.exe; StartType=demand start; AccountName=FHEC\\svc-pdq |
| 41 | 2026-04-14T06:11:02.377Z | FHEC-WS114 | Sysmon | 1 | FHEC\\svc-pdq | C:\\Windows\\AdminArsenal\\PDQInventory-Scanner\\service-1\\exec\\PDQInventoryScanner.exe | "C:\\Windows\\AdminArsenal\\PDQInventory-Scanner\\service-1\\exec\\PDQInventoryScanner.exe" /scan | C:\\Windows\\AdminArsenal\\PDQInventory-Scanner\\service-1\\PDQInventory-Scanner-1.exe | OriginalFileName=PDQInventoryScanner.exe |
| 42 | 2026-04-14T06:11:02.919Z | FHEC-WS108 | System | 7045 | NT AUTHORITY\\SYSTEM |   |   |   | ServiceName=PDQInventory-Scanner-1; ImagePath=%SystemRoot%\\AdminArsenal\\PDQInventory-Scanner\\service-1\\PDQInventory-Scanner-1.exe; StartType=demand start; AccountName=FHEC\\svc-pdq |
| 43 | 2026-04-14T06:11:05.293Z | FHEC-WS108 | Sysmon | 1 | FHEC\\svc-pdq | C:\\Windows\\AdminArsenal\\PDQInventory-Scanner\\service-1\\exec\\PDQInventoryScanner.exe | "C:\\Windows\\AdminArsenal\\PDQInventory-Scanner\\service-1\\exec\\PDQInventoryScanner.exe" /scan | C:\\Windows\\AdminArsenal\\PDQInventory-Scanner\\service-1\\PDQInventory-Scanner-1.exe | OriginalFileName=PDQInventoryScanner.exe |
| 44 | 2026-04-14T06:12:29.510Z | FHEC-WS121 | System | 7045 | NT AUTHORITY\\SYSTEM |   |   |   | ServiceName=PDQInventory-Scanner-1; ImagePath=%SystemRoot%\\AdminArsenal\\PDQInventory-Scanner\\service-1\\PDQInventory-Scanner-1.exe; StartType=demand start; AccountName=FHEC\\svc-pdq |
| 45 | 2026-04-14T06:12:32.765Z | FHEC-WS121 | Sysmon | 1 | FHEC\\svc-pdq | C:\\Windows\\AdminArsenal\\PDQInventory-Scanner\\service-1\\exec\\PDQInventoryScanner.exe | "C:\\Windows\\AdminArsenal\\PDQInventory-Scanner\\service-1\\exec\\PDQInventoryScanner.exe" /scan | C:\\Windows\\AdminArsenal\\PDQInventory-Scanner\\service-1\\PDQInventory-Scanner-1.exe | OriginalFileName=PDQInventoryScanner.exe |
| 46 | 2026-04-14T06:13:00.096Z | FHEC-BK01 | Sysmon | 1 | FHEC\\svc-bkpadm | C:\\Program Files\\Veeam\\Backup and Replication\\Backup\\Veeam.Backup.Manager.exe | "Veeam.Backup.Manager.exe" startbackupjob owner=\[vbsvc\] "Nightly FHEC-FS01" Normal | C:\\Program Files\\Veeam\\Backup and Replication\\Backup\\Veeam.Backup.Service.exe | OriginalFileName=Veeam.Backup.Manager.exe |
| 47 | 2026-04-14T06:13:14.856Z | FHEC-ADM01 | System | 7045 | NT AUTHORITY\\SYSTEM |   |   |   | ServiceName=PDQInventory-Scanner-1; ImagePath=%SystemRoot%\\AdminArsenal\\PDQInventory-Scanner\\service-1\\PDQInventory-Scanner-1.exe; StartType=demand start; AccountName=FHEC\\svc-pdq |
| 48 | 2026-04-14T06:13:17.841Z | FHEC-ADM01 | Sysmon | 1 | FHEC\\svc-pdq | C:\\Windows\\AdminArsenal\\PDQInventory-Scanner\\service-1\\exec\\PDQInventoryScanner.exe | "C:\\Windows\\AdminArsenal\\PDQInventory-Scanner\\service-1\\exec\\PDQInventoryScanner.exe" /scan | C:\\Windows\\AdminArsenal\\PDQInventory-Scanner\\service-1\\PDQInventory-Scanner-1.exe | OriginalFileName=PDQInventoryScanner.exe |
| 49 | 2026-04-14T06:14:47.314Z | FHEC-BK01 | System | 7045 | NT AUTHORITY\\SYSTEM |   |   |   | ServiceName=PDQInventory-Scanner-1; ImagePath=%SystemRoot%\\AdminArsenal\\PDQInventory-Scanner\\service-1\\PDQInventory-Scanner-1.exe; StartType=demand start; AccountName=FHEC\\svc-pdq |
| 50 | 2026-04-14T06:14:50.958Z | FHEC-BK01 | Sysmon | 1 | FHEC\\svc-pdq | C:\\Windows\\AdminArsenal\\PDQInventory-Scanner\\service-1\\exec\\PDQInventoryScanner.exe | "C:\\Windows\\AdminArsenal\\PDQInventory-Scanner\\service-1\\exec\\PDQInventoryScanner.exe" /scan | C:\\Windows\\AdminArsenal\\PDQInventory-Scanner\\service-1\\PDQInventory-Scanner-1.exe | OriginalFileName=PDQInventoryScanner.exe |
| 51 | 2026-04-14T06:15:53.616Z | FHEC-DC01 | System | 7045 | NT AUTHORITY\\SYSTEM |   |   |   | ServiceName=PDQInventory-Scanner-1; ImagePath=%SystemRoot%\\AdminArsenal\\PDQInventory-Scanner\\service-1\\PDQInventory-Scanner-1.exe; StartType=demand start; AccountName=FHEC\\svc-pdq |
| 52 | 2026-04-14T06:15:56.472Z | FHEC-DC01 | Sysmon | 1 | FHEC\\svc-pdq | C:\\Windows\\AdminArsenal\\PDQInventory-Scanner\\service-1\\exec\\PDQInventoryScanner.exe | "C:\\Windows\\AdminArsenal\\PDQInventory-Scanner\\service-1\\exec\\PDQInventoryScanner.exe" /scan | C:\\Windows\\AdminArsenal\\PDQInventory-Scanner\\service-1\\PDQInventory-Scanner-1.exe | OriginalFileName=PDQInventoryScanner.exe |
| 53 | 2026-04-14T06:16:06.844Z | FHEC-CA01 | System | 7045 | NT AUTHORITY\\SYSTEM |   |   |   | ServiceName=PDQInventory-Scanner-1; ImagePath=%SystemRoot%\\AdminArsenal\\PDQInventory-Scanner\\service-1\\PDQInventory-Scanner-1.exe; StartType=demand start; AccountName=FHEC\\svc-pdq |
| 54 | 2026-04-14T06:16:09.227Z | FHEC-CA01 | Sysmon | 1 | FHEC\\svc-pdq | C:\\Windows\\AdminArsenal\\PDQInventory-Scanner\\service-1\\exec\\PDQInventoryScanner.exe | "C:\\Windows\\AdminArsenal\\PDQInventory-Scanner\\service-1\\exec\\PDQInventoryScanner.exe" /scan | C:\\Windows\\AdminArsenal\\PDQInventory-Scanner\\service-1\\PDQInventory-Scanner-1.exe | OriginalFileName=PDQInventoryScanner.exe |
| 55 | 2026-04-14T06:17:05.219Z | FHEC-FS01 | System | 7045 | NT AUTHORITY\\SYSTEM |   |   |   | ServiceName=PDQInventory-Scanner-1; ImagePath=%SystemRoot%\\AdminArsenal\\PDQInventory-Scanner\\service-1\\PDQInventory-Scanner-1.exe; StartType=demand start; AccountName=FHEC\\svc-pdq |
| 56 | 2026-04-14T06:17:08.138Z | FHEC-FS01 | Sysmon | 1 | FHEC\\svc-pdq | C:\\Windows\\AdminArsenal\\PDQInventory-Scanner\\service-1\\exec\\PDQInventoryScanner.exe | "C:\\Windows\\AdminArsenal\\PDQInventory-Scanner\\service-1\\exec\\PDQInventoryScanner.exe" /scan | C:\\Windows\\AdminArsenal\\PDQInventory-Scanner\\service-1\\PDQInventory-Scanner-1.exe | OriginalFileName=PDQInventoryScanner.exe |
| 57 | 2026-04-14T06:18:49.666Z | FHEC-APP01 | System | 7045 | NT AUTHORITY\\SYSTEM |   |   |   | ServiceName=PDQInventory-Scanner-1; ImagePath=%SystemRoot%\\AdminArsenal\\PDQInventory-Scanner\\service-1\\PDQInventory-Scanner-1.exe; StartType=demand start; AccountName=FHEC\\svc-pdq |
| 58 | 2026-04-14T06:18:52.804Z | FHEC-APP01 | Sysmon | 1 | FHEC\\svc-pdq | C:\\Windows\\AdminArsenal\\PDQInventory-Scanner\\service-1\\exec\\PDQInventoryScanner.exe | "C:\\Windows\\AdminArsenal\\PDQInventory-Scanner\\service-1\\exec\\PDQInventoryScanner.exe" /scan | C:\\Windows\\AdminArsenal\\PDQInventory-Scanner\\service-1\\PDQInventory-Scanner-1.exe | OriginalFileName=PDQInventoryScanner.exe |
| 59 | 2026-04-14T06:25:28.507Z | FHEC-WS121 | Sysmon | 1 | NT AUTHORITY\\SYSTEM | C:\\Windows\\System32\\gpupdate.exe | gpupdate.exe /target:computer | C:\\Windows\\System32\\svchost.exe | OriginalFileName=gpupdate.exe |

… (986 more rows in the original file)

## TTP\_Library\_v3.4.xlsx

[Open the file](inputs/TTP_Library_v3.4.xlsx) · Excel workbook, 27 KB

**Sheet: Read me**

| Ashepoo Cooperative Services - Offensive Security |   |
|---|---|
| TTP Library |   |
| Version | 3.4 |
| Released | 2025-12-09 |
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
| TTP-0002 | Execution | T1059.001 | Command and Scripting Interpreter: PowerShell | T1027.010; T1564.003 | Runs Base64-encoded PowerShell in a hidden window with no profile, to keep the script out of plain view on the command line. | Windows | powershell.exe | 2023-03-14 | 2025-11-18 | 7 | IR-2023-004, IR-2023-011, IR-2024-003, IR-2024-017, IR-2025-006, IR-2025-022, IR-2025-031 | EID 1 with -enc / -EncodedCommand and -w hidden. The decoded text is in 4104 if script block logging is on. | T. Kim | 2023-04-18 | Active |
| TTP-0003 | Discovery | T1082 | System Information Discovery |   | Runs systeminfo within the first hour on a new host to get OS build, domain and patch level. | Windows | systeminfo.exe | 2023-03-16 | 2025-11-18 | 4 | IR-2023-004, IR-2024-003, IR-2025-006, IR-2025-031 | EID 1 for systeminfo.exe from a parent that is not an admin shell or the RMM agent. | T. Kim | 2023-04-18 | Active |
| TTP-0004 | Discovery | T1482 | Domain Trust Discovery |   | Lists domain trusts with nltest. | Windows | nltest.exe | 2023-03-15 | 2025-11-19 | 4 | IR-2023-004, IR-2023-011, IR-2024-017, IR-2025-031 | EID 1 nltest with /domain\_trusts, usually with /all\_trusts. Almost never run by end users. | T. Kim | 2023-04-18 | Active |
| TTP-0005 | Discovery | T1069.002 | Permission Groups Discovery: Domain Groups |   | Lists members of privileged domain groups with net group "Domain Admins" /domain and similar. | Windows | net.exe, net1.exe | 2023-03-16 | 2025-11-19 | 5 | IR-2023-004, IR-2024-003, IR-2024-017, IR-2025-022, IR-2025-031 | EID 1 for net.exe then net1.exe from a user workstation. | T. Kim | 2023-04-18 | Active |
| TTP-0006 | Credential Access | T1003.001 | OS Credential Dumping: LSASS Memory |   | Dumps LSASS memory with comsvcs.dll MiniDump through rundll32, then takes the dump off the host to crack offline. | Windows | rundll32.exe, comsvcs.dll | 2023-03-15 | 2024-10-08 | 3 | IR-2023-004, IR-2024-009, IR-2024-017 | rundll32 with comsvcs.dll and MiniDump or #24 on the command line. EID 10 access to lsass.exe. | T. Kim | 2023-04-18 | Active |
| TTP-0007 | Lateral Movement | T1021.001 | Remote Services: Remote Desktop Protocol |   | Moves between servers over RDP with a harvested domain admin account, normally outside business hours. | Windows | mstsc.exe | 2023-03-14 | 2025-06-19 | 4 | IR-2023-004, IR-2023-011, IR-2024-009, IR-2025-014 | 4624 logon type 10 from a workstation subnet to servers. | T. Kim | 2023-04-18 | Active |
| TTP-0008 | Impact | T1490 | Inhibit System Recovery |   | Deletes volume shadow copies with vssadmin or wmic shadowcopy just before encryption. | Windows | vssadmin.exe, wmic.exe | 2023-03-15 | 2024-10-10 | 3 | IR-2023-004, IR-2023-011, IR-2024-017 | EID 1 vssadmin delete shadows /all /quiet or wmic shadowcopy delete. | T. Kim | 2023-04-18 | Active |
| TTP-0009 | Credential Access | T1003.001 | OS Credential Dumping: LSASS Memory |   | LSASS dump using comsvcs.dll. | Windows | rundll32.exe | 2023-03-15 | 2023-03-15 | 1 | IR-2023-004 | See TTP-0006. | T. Kim | 2023-04-18 | Retired - merged into TTP-0006 |
| TTP-0010 | Impact | T1486 | Data Encrypted for Impact | T1484.001 | Pushes a Windows encryptor to every domain member with a scheduled task delivered by Group Policy. | Windows | GPO, schtasks | 2023-03-15 | 2023-08-23 | 2 | IR-2023-004, IR-2023-011 | New GPO with ScheduledTasks.xml in SYSVOL, then mass file renames. | T. Kim | 2023-04-18 | Active |
| TTP-0011 | Impact | T1489 | Service Stop |   | Stops backup, database and mail services on Windows servers with net stop and taskkill from a batch file so that files are not locked. | Windows | net.exe, taskkill.exe | 2023-03-15 | 2024-10-08 | 3 | IR-2023-004, IR-2023-011, IR-2024-017 | Burst of net stop and taskkill /f /im in under a minute from one parent cmd.exe. | T. Kim | 2023-04-18 | Active |
| TTP-0012 | Command and Control | T1071.001 | Application Layer Protocol: Web Protocols | T1573.002 | Implant calls out over HTTPS at a steady interval with jitter to a domain dressed up as a CDN or update service. | Windows | Various implants | 2023-03-14 | 2025-11-18 | 9 | IR-2023-004, IR-2023-011, IR-2024-003, IR-2024-009, IR-2024-017, IR-2025-006, IR-2025-014, IR-2025-022, IR-2025-031 | Evenly spaced small sessions from one host to one name, day and night. | T. Kim | 2023-04-18 | Active |
| TTP-0013 | Initial Access | T1566.002 | Phishing: Spearphishing Link | T1598.003 | Email link to a lookalike Microsoft 365 sign-in page that collects the password only (no MFA relay). | M365 | Static phishing kit | 2023-06-12 | 2024-02-07 | 2 | SHARE-23-07, IR-2024-003 | Click in mail gateway logs to a newly registered domain, then a sign-in from a new country. | T. Kim | 2023-07-11 | Active |
| TTP-0014 | Initial Access | T1078 | Valid Accounts | T1133 | Signs in to the member's SSL VPN with a password bought or reused from an old breach. The account had no MFA. | Windows, VPN | Vendor VPN client | 2023-06-12 | 2024-05-22 | 3 | SHARE-23-07, IR-2023-011, IR-2024-009 | VPN login from a hosting provider address for a user who has never travelled. | T. Kim | 2023-07-11 | Active |
| TTP-0015 | Persistence | T1547.001 | Boot or Logon Autostart Execution: Registry Run Keys / Startup Folder |   | Adds an HKCU Run value, named like a Microsoft or vendor updater, that starts the implant at logon. | Windows | reg.exe | 2023-06-12 | 2025-11-18 | 3 | SHARE-23-07, IR-2025-006, IR-2025-031 | EID 13 on CurrentVersion\\Run with data pointing into AppData. | T. Kim | 2023-07-11 | Active |
| TTP-0016 | Credential Access | T1558.003 | Steal or Forge Kerberos Tickets: Kerberoasting |   | Requests RC4 service tickets for every account with an SPN from one workstation, then cracks them offline. | Windows | Rubeus, Invoke-Kerberoast | 2023-08-22 | 2025-11-19 | 4 | IR-2023-011, IR-2024-009, IR-2025-014, IR-2025-031 | 4769 burst with ticket encryption 0x17 for many service names from one client in a few seconds. | T. Kim | 2023-10-03 | Active |
| TTP-0017 | Discovery | T1046 | Network Service Discovery |   | Sweeps internal subnets for 445, 3389 and 22 with a portable scanner dropped in the user profile. | Windows | Advanced IP Scanner, SoftPerfect Network Scanner | 2023-08-23 | 2025-06-18 | 3 | IR-2023-011, IR-2024-017, IR-2025-014 | One host opening connections to a whole /24 on a few ports. Scanner EXE in Downloads or Temp. | T. Kim | 2023-10-03 | Active |
| TTP-0018 | Lateral Movement | T1021.002 | Remote Services: SMB/Windows Admin Shares | T1569.002; T1570 | Runs commands on remote Windows hosts with PsExec, often renamed, using a privileged account. The service runs as SYSTEM. | Windows | PsExec | 2023-08-24 | 2025-09-09 | 3 | IR-2023-011, IR-2024-017, IR-2025-022 | 7045 for PSEXESVC, ADMIN\$ access (5145), and 4624 type 3 from the source host. | T. Kim | 2023-10-03 | Active |
| TTP-0019 | Defense Evasion | T1562.001 | Impair Defenses: Disable or Modify Tools |   | Turns off Defender real-time protection and adds path exclusions with Set-MpPreference / Add-MpPreference. | Windows | PowerShell | 2023-08-23 | 2025-06-19 | 4 | IR-2023-011, IR-2024-003, IR-2024-017, IR-2025-014 | Defender 5001 and 5007. Set-MpPreference -DisableRealtimeMonitoring in 4104. | T. Kim | 2023-10-03 | Active |
| TTP-0020 | Defense Evasion | T1070.001 | Indicator Removal: Clear Windows Event Logs |   | Clears the Security, System and Application logs with wevtutil near the end of the intrusion. | Windows | wevtutil.exe | 2023-08-22 | 2025-09-11 | 3 | IR-2023-011, IR-2024-017, IR-2025-022 | 1102 or 104, and EID 1 wevtutil cl. Only visible if logs are forwarded. | T. Kim | 2023-10-03 | Active |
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
| TTP-0031 | Collection | T1560.001 | Archive Collected Data: Archive via Utility | T1039; T1074.001 | Packs file-share folders into password-protected, split 7-Zip or RAR volumes in a staging folder before exfiltration. | Windows | 7-Zip, WinRAR | 2024-05-22 | 2025-09-10 | 3 | IR-2024-009, IR-2024-017, IR-2025-022 | 7z or rar with a password switch and a volume-size switch, reading from UNC paths. | T. Kim | 2024-06-18 | Active |
| TTP-0032 | Credential Access | T1110.003 | Brute Force: Password Spraying |   | Sprays one or two seasonal passwords across all mailboxes through legacy or ROPC sign-in. | M365 | Spray script | 2024-07-30 | 2025-03-04 | 2 | SHARE-24-12, IR-2025-006 | Many users failing with 50126 from one range, a few attempts each. | T. Kim | 2024-08-20 | Active |
| TTP-0033 | Command and Control | T1572 | Protocol Tunneling |   | Opens a reverse tunnel from a server to a rented host to reach RDP without touching the VPN. | Windows | chisel, ngrok | 2024-07-30 | 2024-10-10 | 2 | SHARE-24-12, IR-2024-017 | Long-lived outbound session from a server, with localhost:3389 in the arguments. | T. Kim | 2024-08-20 | Active |
| TTP-0034 | Lateral Movement | T1021.004 | Remote Services: SSH |   | Moves between Linux servers with private SSH keys found in admin home folders. | Linux | ssh | 2024-07-30 | 2024-10-10 | 2 | SHARE-24-12, IR-2024-017 | Accepted publickey from a host that has never connected before. | T. Kim | 2024-08-20 | Active |
| TTP-0035 | Execution | T1047 | Windows Management Instrumentation |   | Starts processes on other servers with wmic /node. | Windows | wmic.exe | 2024-10-08 | 2024-10-08 | 1 | IR-2024-017 | WmiPrvSE.exe with cmd.exe as a child on the target. | T. Kim | 2024-11-19 | Active |
| TTP-0036 | Impact | T1490 | Inhibit System Recovery |   | Deletes the Windows backup catalog and turns off recovery mode with wbadmin and bcdedit. | Windows | wbadmin.exe, bcdedit.exe | 2024-10-10 | 2024-10-10 | 1 | IR-2024-017 | wbadmin delete catalog -quiet and bcdedit /set recoveryenabled no. | T. Kim | 2024-11-19 | Active |
| TTP-0037 | Defense Evasion | T1036.005 | Masquerading: Match Legitimate Resource Name or Location | T1036.003 | Renames public tools to two- or three-letter EXEs, or to a vendor product name, and runs them from C:\\Users\\Public or ProgramData. | Windows | Various | 2024-10-09 | 2025-11-19 | 3 | IR-2024-017, IR-2025-014, IR-2025-031 | OriginalFileName does not match the file name. EXE path under Public or ProgramData. | T. Kim | 2024-11-19 | Active |
| TTP-0038 | Credential Access | T1555 | Credentials from Password Stores |   | Pulls saved server passwords out of remote-admin clients (mRemoteNG, WinSCP) and decrypts them with the default key. | Windows | mRemoteNG decrypt script, WinSCP registry | 2024-10-09 | 2025-03-05 | 2 | IR-2024-017, IR-2025-006 | Read of confCons.xml or the WinSCP sessions key by a process that is not the client. | T. Kim | 2024-11-19 | Active |
| TTP-0039 | Initial Access | T1566.003 | Phishing: Spearphishing via Service |   | Sends a fake recruiter message on LinkedIn with a link to a zipped "job description". | Windows | LinkedIn | 2025-03-04 | 2025-03-04 | 1 | IR-2025-006 | Web proxy: file download straight after a LinkedIn message page. LNK inside a ZIP. | T. Kim | 2025-04-08 | Active |
| TTP-0040 | Credential Access | T1557 | Adversary-in-the-Middle | T1539; T1550.004 | Phishing link to a reverse-proxy page that relays the sign-in with MFA and keeps the session cookie. | M365 | Evilginx-type proxy | 2025-03-04 | 2025-10-02 | 3 | IR-2025-006, IR-2025-014, SHARE-25-19 | Interactive sign-in from a hosting provider where MFA is satisfied, with no device ID. | T. Kim | 2025-04-08 | Active |
| TTP-0041 | Defense Evasion | T1564.008 | Hide Artifacts: Email Hiding Rules |   | Creates an inbox rule that moves or deletes messages with chosen words so that the user does not see warnings or replies. | M365 | Outlook on the web | 2025-03-04 | 2025-10-02 | 3 | IR-2025-006, IR-2025-014, SHARE-25-19 | New-InboxRule or Set-InboxRule from an unfamiliar address. Target folder is RSS Feeds, Archive or Deleted Items. | T. Kim | 2025-04-08 | Active |
| TTP-0042 | Collection | T1114.002 | Email Collection: Remote Email Collection |   | Reads mailbox contents remotely through Graph or EWS from an attacker-controlled address after taking over a user's cloud session or token. | M365 | Graph, EWS clients | 2025-03-06 | 2025-10-02 | 3 | IR-2025-006, IR-2025-014, SHARE-25-19 | MailItemsAccessed with a ClientIP or AppId not seen before for that user. | T. Kim | 2025-04-08 | Active |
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
| TTP-0058 | Impact | T1667 | Email Bombing |   | Floods a user's mailbox with hundreds of real newsletter and account sign-up mails in under an hour, to set up a follow-on call from "IT". | M365 | Sign-up bot | 2025-11-18 | 2025-11-18 | 1 | IR-2025-031 | Message trace: jump to several hundred inbound mails per hour for one user, all from different senders. | N. Garza | 2025-12-09 | Active |
| TTP-0059 | Persistence | T1574.001 | Hijack Execution Flow: DLL | T1036.005 | Puts a legitimate signed EXE in a user-writable folder next to a malicious DLL that it loads by name at start. | Windows | Signed vendor updaters | 2025-11-18 | 2025-11-18 | 1 | IR-2025-031 | EID 7: unsigned DLL with a Windows or vendor DLL name loaded from the user profile by a signed EXE. | N. Garza | 2025-12-09 | Active |

… (2 more rows in the original file)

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
