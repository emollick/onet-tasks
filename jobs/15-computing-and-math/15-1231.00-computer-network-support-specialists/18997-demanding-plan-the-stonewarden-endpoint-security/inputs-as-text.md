# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Kestrel\_end\_of\_term\_fwd.eml

[Open the file](inputs/Kestrel_end_of_term_fwd.eml) · email, 2 KB

```
From: Nadia Bell <nbell@friodrawcattle.com>
To: Tamika Powell <tpowell@friodrawcattle.com>
Date: Thu, 08 Jan 2026 14:47:12 -0600
Subject: FW: Kestrel AV subscription KES-40417, end of term

Hi Tamika,

This is what Kestrel's renewals desk sent back when I told them we are not renewing. I
have not ordered anything. If you want the short extension, tell me how many and I need
it by lunchtime on the 23rd to get a PO out the same day.

Nadia
Purchasing


-------- Forwarded text --------

Account: Frio Draw Cattle Feeders LP        Subscription: KES-40417 (AV 13.8 and 14.x)

Your term ends Saturday, January 31, 2026 at 11:59 PM Central.

What happens next
  - From February 1 clients stop getting new definitions. Scanning keeps running on the
    last set.
  - On February 7 at 11:59 PM real-time scanning turns off and clients drop off the console.

Short extension
  - Covers 60 days from January 31 at $4.20 per device, 25 devices minimum.
  - You choose the devices in your own Kestrel console. The console has to stay
    running for as long as any extended client does.
  - Available on versions 13.8 and 14.x. Orders must reach us by Friday, January 23, 2026.

Removal command (run as administrator or Local System)
  14.2.x (64-bit)  msiexec /x {7B1E04C2-93AD-4F5E-8A60-2D9C1147E3B8} /qn /norestart KPASS=<maintenance password>
  13.8.x (32-bit)  msiexec /x {C40D7F19-5E2B-4B77-9F03-A1686BD2905C} /qn /norestart KPASS=<maintenance password>
  A restart is needed to unload the filter driver. Removal puts back the Windows
  antivirus settings that were in place before Kestrel was installed.

Kestrel Renewals
```

## Plains\_Batch\_Controls\_letter\_2025-12-18.pdf

[Open the file](inputs/Plains_Batch_Controls_letter_2025-12-18.pdf) · PDF, 3 KB

```
PLAINS BATCH CONTROLS
Feed mill automation and service | Lubbock, Texas
December 18, 2025
Matthew Carroll, Mill Operations
Frio Draw Cattle Feeders
Amarillo, Texas
Re: Service agreement PBC-2291. Endpoint security software on FeedLine Batch stations
Matthew,
You asked what we will support on the batching stations when you change antivirus. This letter
replaces our list from March 2024.
FeedLine Batch release
Supported endpoint software
6.x
Kestrel AV 14 only
7.1 and 7.2
Kestrel AV 14, or Stonewarden 7.9 LTS with the prevention feature only
Any release
Stonewarden 8.x: not tested, not supported
The Stonewarden host firewall must not be installed on a batching station. Leave Windows Defender
Firewall on, with the rules our technician set. The stations talk to the scales and the PLC constantly,
and we have only tested those rules.
How the work has to go on each pair of stations:
•
The mill is down and the flaker is empty.
•
Someone who has taken our HMI class is standing at the stations the whole time. At Frio Draw that is
Leilani Larson and Dakota Ruiz.
•
Do the standby station first, all the way through its restarts. Then give the pair 10 minutes to resync. Do
the primary only after the status bar shows SYNC OK. Never have both stations down together.
On our December visits the standby was station B at Hereford, Friona, Dalhart and Dumas. At Vega
the pair was switched in October, so the standby there is station A.
A station running software outside the table is not covered under the agreement until it is put back.
Your Dumas upgrade from 6.4 to 7.2 is on our schedule for Tuesday and Wednesday, February 10
and 11, 2026. That is our first open date.
Service Department
Plains Batch Controls
```

## Stonewarden\_Install\_Guide\_8.2.pdf

[Open the file](inputs/Stonewarden_Install_Guide_8.2.pdf) · PDF, 13 KB

```
--- page 1 of 5 ---
Stonewarden Endpoint
Installation Guide for Windows
Releases covered: 8.2.1 (current) and 7.9.6 LTS
Document SW-IG-82, revision C, November 2025
This guide is for administrators who install Stonewarden Endpoint with a deployment tool. For console tasks
see SW-CG-82, Console Guide.

--- page 2 of 5 ---
SW-IG-82 rev. C  |  Stonewarden Software, Inc.
2
1. What gets installed
Stonewarden Endpoint is one agent made of features. You choose the features at install time. A feature that
was not installed can be added later by running setup again and restarting.
Feature
ADDLOCAL name
What it does
Core
Core
Agent service, check-in, updates, tamper protection. Always required.
Prevention
Prevent
On-access antivirus, behavior blocking and exploit protection. Recognizes SQL
Server, Hyper-V and Active Directory Domain Services on a machine and
applies the exclusions Microsoft recommends for them.
Host firewall
Firewall
Stateful inbound and outbound firewall, run from console policy. Replaces
Windows Defender Firewall on the machine. See section 7.
Site relay
Relay
Caches packages and content and passes check-ins for other agents on the
same site. See section 6.
A standard workstation or server install is Core,Prevent,Firewall. Setup with no ADDLOCAL property installs
these three.
2. Packages
Package
Use on
Support
SWEndpoint_8.2.1_x64.msi
Supported 64-bit Intel/AMD systems
Full
SWEndpoint_8.2.1_arm64.msi
Windows 11 on ARM. The x64 package stops on
ARM systems.
Full
SWEndpoint_7.9.6_LTS_x64.msi
Older systems, and systems that must stay on a
fixed release
Content and security
fixes to 31 December
2027. No new features.
8.2 and 7.9 agents report to the same console and share policy groups. 7.9 agents ignore policy items they do
not support.
3. System requirements
3.1 Operating systems
Windows release
Build
8.2.1
7.9.6 LTS
Windows 7 SP1, 8.1; Server 2008 R2, 2012
all
No
No
Windows Server 2012 R2 (with KB2919355)
9600
No
Yes
Windows Server 2016
14393
Yes
Yes
Windows Server 2019
17763
Yes
Yes
Windows Server 2022
20348
Yes
Yes
Windows Server 2025
26100
Yes
No
Windows 10 Enterprise / IoT Enterprise LTSC 2019
17763
Yes
Yes
Windows 10 Enterprise / IoT Enterprise LTSC 2021
19044
Yes
Yes
Windows 10 Pro / Enterprise 22H2
19045
Yes
Yes
Windows 10 Pro / Enterprise 21H2 and earlier (not LTSC)
19044 and lower
No
No

--- page 3 of 5 ---
SW-IG-82 rev. C  |  Stonewarden Software, Inc.
3
Windows release
Build
8.2.1
7.9.6 LTS
Windows 11 22H2 and earlier
22621 and lower
No
No
Windows 11 23H2, 24H2, 25H2
22631, 26100, 26200
Yes
No
Windows 11 on ARM, 24H2 and later
26100, 26200
Yes (arm64
package)
No
3.2 Other requirements
Item
8.2.1
7.9.6 LTS
Memory
4 GB
2 GB
Free space on system drive
8 GB
5 GB
.NET Framework
4.8 or later
4.6.2 or later
Windows Installer
5.0
5.0
Setup checks these items and stops if one is missing. It does not install .NET Framework for you.
4. Before you install
4.1 Other endpoint products
Remove other antivirus or endpoint firewall products first. Setup can remove some older products by itself; the
list is in the console under Deploy > Compatibility. Kestrel AV is not on the list and has to be removed with its
own uninstall command. Setup stops if the Kestrel filter driver (kvfilter.sys) is still loaded.
4.2 Pending restarts
Setup stops if Windows has a restart pending from another installer or from Windows Update. Restart the
machine, then run setup.
4.3 Microsoft Defender Antivirus on Windows 10 and Windows 11
On Windows 10 and Windows 11 the agent registers with Windows Security Center, and Microsoft Defender
Antivirus steps aside without any action from you. If the agent is removed, Microsoft Defender Antivirus
resumes.
4.4 Network adapters
The host firewall binds a filter driver to every network adapter. During the install each adapter resets once, for 5
to 15 seconds. Open connections on the machine drop. On a Hyper-V host, the reset includes the virtual
switches.
5. Unattended install
Run setup from an elevated session or as Local System. Example for a standard machine:
msiexec /i SWEndpoint_8.2.1_x64.msi /qn /norestart /l*v C:\Windows\Temp\sw_install.log ^
   ENROLLTOKEN=<token> GROUP="Workstations" ADDLOCAL=Core,Prevent,Firewall RELAY=RELAYPC:8090
Property
Meaning
ENROLLTOKEN
Required. Ties the agent to your tenant. It is written to the verbose log in clear text unless
MsiHiddenProperties is set.

--- page 4 of 5 ---
SW-IG-82 rev. C  |  Stonewarden Software, Inc.
4
Property
Meaning
GROUP
Policy group. Must already exist in the console with exactly this name. If it does not, the agent
lands in Unassigned, where the host firewall blocks all new inbound connections.
ADDLOCAL
Comma-separated feature list, no spaces.
RELAY
host:port of a site relay. Optional on machines that reach the internet. Required on machines that
do not.
RELAYLEGACY
1 on a relay that also serves 7.9 agents. Default 0.
Setup returns standard Windows Installer exit codes. With /norestart, setup never restarts the machine.
Protection and the host firewall start after the next restart.
The same properties work for 7.9.6, except RELAYLEGACY and the Relay feature.
6. Site relays
A relay pulls each package and content update from the cloud once and serves it to other agents on its site. It
also forwards check-ins for machines with no internet access. Any 8.2 agent can be a relay when the machine
meets all of these:
•
Desktop or server on a wired connection that never sleeps. Laptops and Wi-Fi machines are not supported
as relays.
•
25 GB free on the system drive after install. Add 15 GB if the relay serves 7.9 agents (RELAYLEGACY=1).
•
Not running Microsoft SQL Server, any edition.
•
Running 8.2. A 7.9 agent can use a relay but cannot be one.
Install the relay with ADDLOCAL=Core,Prevent,Firewall,Relay. It listens on TCP 8090. The host firewall does
not open this port for you. A new relay downloads about 2.1 GB of content, plus the packages you assign to it,
before it can serve. Other machines fetch packages from http://relay:8090/pkg/<file>.
7. Host firewall
7.1 What happens to Windows Defender Firewall
When the Firewall feature starts, it turns Windows Defender Firewall off for all profiles and takes over filtering.
Rules in Windows Defender Firewall are kept on disk but have no effect, whether you added them or Windows
did. They are not converted. If the Firewall feature is not installed, Windows Defender Firewall keeps working
as it was.
7.2 Default policy
Every new policy group starts with this policy:
•
Outbound: allow.
•
Inbound: allow loopback, replies to connections the machine opened, ICMP echo, and the DHCP client.
Block everything else.
7.3 Importing rules
Rules are imported in the console under Policy > Host firewall > Import, using the CSV layout in the file
stonewarden_rule_import_layout.csv. An agent picks up its rules at first check-in, so import the rules before

--- page 5 of 5 ---
SW-IG-82 rev. C  |  Stonewarden Software, Inc.
5
you install the agents that need them.
Field
Values
RuleName
Up to 80 characters, unique
AppliesTo
group:NAME or host:COMPUTERNAME
Direction / Action
In or Out / Allow or Block. Block wins over Allow.
Protocol
TCP, UDP or Any. One protocol to a row.
LocalPort
One port, a range (5000-5010), a list with semicolons, or Any
Program
Full path of the executable, or Any. Program matching needs an 8.2 agent; 7.9 skips rules that
name a program. With LocalPort Any, the rule covers whatever port the program opens.
RemoteAddress
Address, subnet, range, list with semicolons, or Any
8. Check-in and licensing
An agent uses one seat from its first check-in until it is removed from the console. A machine that cannot reach
the cloud or a relay runs for 72 hours after install, then Prevention stops until it checks in.
9. Checking an install
After the restart, confirm the services SWAgent and (if installed) SWFirewall are running, then run:
"C:\Program Files\Stonewarden\swctl.exe" status --json
{"version":"8.2.1","group":"Workstations","features":["Core","Prevent","Firewall"],
 "prevention":"active","firewall":"active","restart_required":false,
 "last_checkin":"2025-11-04T15:22:08Z","relay":null}
The agent also writes Version, Group and LastCheckIn under HKLM\SOFTWARE\Stonewarden\Endpoint
(64-bit registry view).
10. Removing the agent
Run msiexec /x with the product code and /qn /norestart, then restart. Windows Defender Firewall comes back
with the rules it had before. Tamper protection has to be released first in the console or with swctl unlock and
a one-time code.
```

## listeners\_2026-01-08\_1040.csv

[Open the file](inputs/listeners_2026-01-08_1040.csv) · CSV table, 27 KB

| Computer | Proto | LocalAddress | LocalPort | State | PID | Process | Path |
|---|---|---|---|---|---|---|---|
| FD-AMA-ACC01 | TCP | 0.0.0.0 | 135 | LISTEN | 4680 | svchost.exe (RpcSs) |   |
| FD-AMA-ACC01 | TCP | 10.20.10.23 | 139 | LISTEN | 4 | System |   |
| FD-AMA-ACC01 | TCP | 0.0.0.0 | 443 | LISTEN | 4 | System |   |
| FD-AMA-ACC01 | TCP | 0.0.0.0 | 445 | LISTEN | 4 | System |   |
| FD-AMA-ACC01 | TCP | 0.0.0.0 | 3389 | LISTEN | 5148 | svchost.exe (TermService) |   |
| FD-AMA-ACC01 | TCP | 0.0.0.0 | 5650 | LISTEN | 3520 | lwserver.exe | D:\\LedgerWorks\\bin\\lwserver.exe |
| FD-AMA-ACC01 | TCP | 0.0.0.0 | 5651 | LISTEN | 3520 | lwserver.exe | D:\\LedgerWorks\\bin\\lwserver.exe |
| FD-AMA-ACC01 | TCP | 0.0.0.0 | 5652 | LISTEN | 3520 | lwserver.exe | D:\\LedgerWorks\\bin\\lwserver.exe |
| FD-AMA-ACC01 | TCP | 127.0.0.1 | 5939 | LISTEN | 2860 | RMMAgent.exe | C:\\Program Files (x86)\\RMM\\RMMAgent.exe |
| FD-AMA-ACC01 | TCP | 0.0.0.0 | 5985 | LISTEN | 4 | System |   |
| FD-AMA-ACC01 | TCP | 0.0.0.0 | 9395 | LISTEN | 5808 | vlagent.exe | C:\\Program Files\\VaultLine\\Agent\\vlagent.exe |
| FD-AMA-ACC01 | TCP | 0.0.0.0 | 47001 | LISTEN | 4 | System |   |
| FD-AMA-ACC01 | TCP | 0.0.0.0 | 49664 | LISTEN | 7800 | lsass.exe |   |
| FD-AMA-ACC01 | TCP | 0.0.0.0 | 49665 | LISTEN | 8060 | wininit.exe |   |
| FD-AMA-ACC01 | TCP | 0.0.0.0 | 49666 | LISTEN | 1144 | svchost.exe (EventLog) |   |
| FD-AMA-ACC01 | TCP | 0.0.0.0 | 49667 | LISTEN | 8996 | svchost.exe (Schedule) |   |
| FD-AMA-ACC01 | TCP | 0.0.0.0 | 49670 | LISTEN | 2548 | spoolsv.exe |   |
| FD-AMA-ACC01 | TCP | 0.0.0.0 | 49671 | LISTEN | 8476 | services.exe |   |
| FD-AMA-ACC01 | UDP | 0.0.0.0 | 123 |   | 4420 | svchost.exe (W32Time) |   |
| FD-AMA-ACC01 | UDP | 10.20.10.23 | 137 |   | 4 | System |   |
| FD-AMA-ACC01 | UDP | 10.20.10.23 | 138 |   | 4 | System |   |
| FD-AMA-ACC01 | UDP | 0.0.0.0 | 500 |   | 1092 | svchost.exe (IKEEXT) |   |
| FD-AMA-ACC01 | UDP | 0.0.0.0 | 3389 |   | 5148 | svchost.exe (TermService) |   |
| FD-AMA-ACC01 | UDP | 0.0.0.0 | 4500 |   | 1092 | svchost.exe (IKEEXT) |   |
| FD-AMA-ACC01 | UDP | 0.0.0.0 | 5353 |   | 4628 | svchost.exe (Dnscache) |   |
| FD-AMA-ACC01 | UDP | 0.0.0.0 | 5355 |   | 4628 | svchost.exe (Dnscache) |   |
| FD-AMA-APP01 | TCP | 0.0.0.0 | 135 | LISTEN | 3276 | svchost.exe (RpcSs) |   |
| FD-AMA-APP01 | TCP | 10.20.10.22 | 139 | LISTEN | 4 | System |   |
| FD-AMA-APP01 | TCP | 0.0.0.0 | 445 | LISTEN | 4 | System |   |
| FD-AMA-APP01 | TCP | 0.0.0.0 | 3389 | LISTEN | 3172 | svchost.exe (TermService) |   |
| FD-AMA-APP01 | TCP | 127.0.0.1 | 5939 | LISTEN | 7436 | RMMAgent.exe | C:\\Program Files (x86)\\RMM\\RMMAgent.exe |
| FD-AMA-APP01 | TCP | 0.0.0.0 | 5985 | LISTEN | 4 | System |   |
| FD-AMA-APP01 | TCP | 127.0.0.1 | 6379 | LISTEN | 7480 | redis-server.exe | D:\\YardBook\\redis\\redis-server.exe |
| FD-AMA-APP01 | TCP | 0.0.0.0 | 8443 | LISTEN | 7524 | YardBook.Host.exe | D:\\YardBook\\YardBook.Host.exe |
| FD-AMA-APP01 | TCP | 0.0.0.0 | 9200 | LISTEN | 5676 | YardBook.TruckSync.exe | D:\\YardBook\\YardBook.TruckSync.exe |
| FD-AMA-APP01 | TCP | 0.0.0.0 | 47001 | LISTEN | 4 | System |   |
| FD-AMA-APP01 | TCP | 0.0.0.0 | 49664 | LISTEN | 8008 | lsass.exe |   |
| FD-AMA-APP01 | TCP | 0.0.0.0 | 49665 | LISTEN | 1820 | wininit.exe |   |
| FD-AMA-APP01 | TCP | 0.0.0.0 | 49666 | LISTEN | 4420 | svchost.exe (EventLog) |   |
| FD-AMA-APP01 | TCP | 0.0.0.0 | 49667 | LISTEN | 1352 | svchost.exe (Schedule) |   |
| FD-AMA-APP01 | TCP | 0.0.0.0 | 49669 | LISTEN | 7540 | spoolsv.exe |   |
| FD-AMA-APP01 | TCP | 0.0.0.0 | 49670 | LISTEN | 8060 | services.exe |   |
| FD-AMA-APP01 | UDP | 0.0.0.0 | 123 |   | 4628 | svchost.exe (W32Time) |   |
| FD-AMA-APP01 | UDP | 10.20.10.22 | 137 |   | 4 | System |   |
| FD-AMA-APP01 | UDP | 10.20.10.22 | 138 |   | 4 | System |   |
| FD-AMA-APP01 | UDP | 0.0.0.0 | 500 |   | 3380 | svchost.exe (IKEEXT) |   |
| FD-AMA-APP01 | UDP | 0.0.0.0 | 3389 |   | 3172 | svchost.exe (TermService) |   |
| FD-AMA-APP01 | UDP | 0.0.0.0 | 4500 |   | 3380 | svchost.exe (IKEEXT) |   |
| FD-AMA-APP01 | UDP | 0.0.0.0 | 5353 |   | 4056 | svchost.exe (Dnscache) |   |
| FD-AMA-APP01 | UDP | 0.0.0.0 | 5355 |   | 4056 | svchost.exe (Dnscache) |   |
| FD-AMA-BKP01 | TCP | 0.0.0.0 | 135 | LISTEN | 9048 | svchost.exe (RpcSs) |   |
| FD-AMA-BKP01 | TCP | 10.20.10.30 | 139 | LISTEN | 4 | System |   |
| FD-AMA-BKP01 | TCP | 0.0.0.0 | 445 | LISTEN | 4 | System |   |
| FD-AMA-BKP01 | TCP | 0.0.0.0 | 3389 | LISTEN | 2184 | svchost.exe (TermService) |   |
| FD-AMA-BKP01 | TCP | 127.0.0.1 | 5939 | LISTEN | 156 | RMMAgent.exe | C:\\Program Files (x86)\\RMM\\RMMAgent.exe |
| FD-AMA-BKP01 | TCP | 0.0.0.0 | 5985 | LISTEN | 4 | System |   |
| FD-AMA-BKP01 | TCP | 0.0.0.0 | 9392 | LISTEN | 5984 | VaultLine.Server.exe | C:\\Program Files\\VaultLine\\Server\\VaultLine.Server.exe |
| FD-AMA-BKP01 | TCP | 0.0.0.0 | 9393 | LISTEN | 5984 | VaultLine.Server.exe | C:\\Program Files\\VaultLine\\Server\\VaultLine.Server.exe |
| FD-AMA-BKP01 | TCP | 0.0.0.0 | 47001 | LISTEN | 4 | System |   |

… (379 more rows in the original file)

## pilot\_job\_results.csv

[Open the file](inputs/pilot_job_results.csv) · CSV table, 2 KB

| Job | Computer | Step | Started | Finished | ExitCode | RMM\_Result | Back\_online | Healthy\_at |
|---|---|---|---|---|---|---|---|---|
| 40111 | FD-AMA-D007 | Remove Kestrel 14.2.3 | 2026-01-06 09:12 | 2026-01-06 09:19 | 3010 | Failed | 09:23 |   |
| 40114 | FD-AMA-D007 | Install 8.2.1 x64 | 2026-01-06 09:25 | 2026-01-06 09:36 | 3010 | Failed | 09:39 | 09:42 |
| 40117 | FD-AMA-D019 | Remove Kestrel 14.2.3 | 2026-01-06 10:02 | 2026-01-06 10:09 | 3010 | Failed |   |   |
| 40120 | FD-AMA-D019 | Install 8.2.1 x64 | 2026-01-06 10:10 | 2026-01-06 10:12 | 1603 | Failed | 10:21 |   |
| 40124 | FD-AMA-D019 | Install 8.2.1 x64 (rerun) | 2026-01-06 10:26 | 2026-01-06 10:38 | 3010 | Failed | 10:42 | 10:45 |
| 40126 | FD-AMA-D031 | Remove Kestrel 14.2.3 | 2026-01-06 13:04 | 2026-01-06 13:11 | 3010 | Failed | 13:15 |   |
| 40127 | FD-AMA-D031 | Install 8.2.1 x64 | 2026-01-06 13:16 | 2026-01-06 13:16 | 1618 | Failed |   |   |
| 40128 | FD-AMA-D031 | Install 8.2.1 x64 (rerun) | 2026-01-06 13:40 | 2026-01-06 13:51 | 3010 | Failed | 13:54 | 13:57 |
| 40130 | FD-AMA-L011 | Remove Kestrel 14.2.3 | 2026-01-07 08:40 | 2026-01-07 08:48 | 3010 | Failed | 08:51 |   |
| 40132 | FD-AMA-L011 | Install 8.2.1 x64 | 2026-01-07 08:53 | 2026-01-07 09:05 | 3010 | Failed | 09:08 | 09:12 |
| 40134 | FD-AMA-L023 | Remove Kestrel 14.2.3 | 2026-01-07 09:30 | 2026-01-07 09:37 | 3010 | Failed | 09:41 |   |
| 40137 | FD-AMA-L023 | Install 8.2.1 x64 | 2026-01-07 09:43 | 2026-01-07 09:54 | 3010 | Failed | 09:57 | 10:00 |
| 40138 | FD-AMA-TESTVM | Remove Kestrel 14.2.3 + .NET 4.8 | 2026-01-07 13:00 | 2026-01-07 13:15 | 3010 | Failed | 13:19 |   |
| 40139 | FD-AMA-TESTVM | Install 8.2.1 x64 | 2026-01-07 13:19 | 2026-01-07 13:33 | 3010 | Failed | 13:37 | 13:45 |
| 40141 | FD-AMA-BENCH | Remove Kestrel 14.2.3 | 2026-01-08 14:02 | 2026-01-08 14:10 | 3010 | Failed | 14:15 |   |
| 40142 | FD-AMA-BENCH | Install 7.9.6 LTS x64 (Core,Prevent) | 2026-01-08 14:15 | 2026-01-08 14:28 | 3010 | Failed | 14:33 | 14:37 |

## pilot\_notes\_jordan.txt

[Open the file](inputs/pilot_notes_jordan.txt) · text, 2 KB

```
PILOT NOTES - Jordan Carpenter - Jan 6 to 8, 2026
Seven machines. Times and exit codes are in pilot_job_results.csv.

Enrolled with the evaluation token. Vendor moved our tenant to the paid order,
so these seven keep their seats and do not need to be redone.

HOW RMM RUNS THINGS
- Scripts run as Local System, in 32-bit Windows PowerShell. 5.1 on everything
  except DOC01, which has 4.0.
- A job gets killed at 60 minutes.
- Any exit code other than 0 shows as Failed.
- A job can be set to run again after a restart, up to 3 times. RMM can do the
  restart itself at a time I pick, or leave it to the script.
- Secure variables show up as environment variables: SW_TOKEN, KESTREL_PW.
- Wired desktops that are asleep get woken up first.

D007   Win 11 24H2. Fine.

D019   First install failed. Log:
         MSI (s) (5C:A8) [10:11:47:218]: Doing action: CheckDrivers
         CheckDrivers: kvfilter.sys state=RUNNING
         CustomAction CheckDrivers returned actual error code 1603
         Action ended 10:11:47: CheckDrivers. Return value 3.
       Restarted, ran it again, fine.

D031   1618 the first time, Windows Update was busy. Ran it again after it
       finished.

L011   Win 11 laptop, worked on it at my desk. Install OK but Latchkey would not
       connect after the restart. Adapter was there, tunnel stuck at "Negotiating".
       System log:
         Event 10317, lkfilter.sys 5.2.1: failed to bind to adapter, error 0xC0000001
       Took Latchkey off and put on the current one (5.4.3) and it connected.
       Probably a corrupt client. Latchkey was already on 5.4.3 on L023 and I had
       no trouble there.

L023   Fine. Latchkey connected first try.

TESTVM Server 2019. Did .NET 4.8 in the same step as the Kestrel removal, one
       restart covered both. Agent is green in the console. The VM has been dragging
       since, though. Task Manager has MsMpEng.exe and SWAgent.exe trading places at
       the top and the disk sits at 100 percent whenever files get copied. It lives
       on the old storage shelf, so I did not chase it.

BENCH  Spare mill HMI, same box and Windows as the ones at the yards. 7.9.6 with
       Core and Prevent only. FeedLine opened fine. Windows Firewall still on.
       The time in the sheet is start of removal to healthy. I had the package on
       the disk already. Copying it would have been extra.

Did not try: a relay, the host firewall with real rules, either Hyper-V host.
```

## rmm\_inventory\_2026-01-09.csv

[Open the file](inputs/rmm_inventory_2026-01-09.csv) · CSV table, 31 KB

| Hostname | Site | Dept | AssignedTo | Type | Model | Serial | OS | Build | Arch | RAM\_GB | Free\_GB\_C | DotNet | Kestrel | Stonewarden | LatchkeyVPN |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FD-AMA-DC02 | AMA | Server room | IT | Server | Virtual Machine | 9GR2X2P | Windows Server 2022 Standard | 10.0.20348 | x64 | 8 | 70 | 4.8 | 14.2.3 |   |   |
| FD-AMA-BKP01 | AMA | Server room | IT | Server | PowerEdge T550 | Q5VJ7VJ | Windows Server 2022 Standard | 10.0.20348 | x64 | 64 | 210 | 4.8 | 14.2.3 |   |   |
| FD-AMA-HV01 | AMA | Server room | IT | Server | PowerEdge R650 | 35FXSH5 | Windows Server 2019 Standard | 10.0.17763 | x64 | 384 | 118 | 4.7.2 | 14.2.3 |   |   |
| FD-AMA-SQL01 | AMA | Server room | IT | Server | Virtual Machine | D7ZPZ3P | Windows Server 2019 Standard | 10.0.17763 | x64 | 96 | 44 | 4.7.2 | 14.2.3 |   |   |
| FD-AMA-DOC01 | AMA | Server room | IT | Server | Virtual Machine | W24L7C4 | Windows Server 2012 R2 Standard | 6.3.9600 | x64 | 12 | 27 | 4.6.2 | 14.2.3 |   |   |
| FD-AMA-TESTVM | AMA | Server room | IT | Server | Virtual Machine | Q5VVYQL | Windows Server 2019 Standard | 10.0.17763 | x64 | 8 | 33 | 4.8 |   | 8.2.1 |   |
| FD-AMA-DC01 | AMA | Server room | IT | Server | Virtual Machine | Y938WYK | Windows Server 2019 Standard | 10.0.17763 | x64 | 8 | 61 | 4.7.2 | 14.2.3 |   |   |
| FD-AMA-HV02 | AMA | Server room | IT | Server | PowerEdge R650 | 95NRY28 | Windows Server 2019 Standard | 10.0.17763 | x64 | 384 | 104 | 4.7.2 | 14.2.3 |   |   |
| FD-AMA-MGT01 | AMA | Server room | IT | Server | Virtual Machine | Y9HH304 | Windows Server 2022 Standard | 10.0.20348 | x64 | 16 | 74 | 4.8 | 14.2.3 |   |   |
| FD-AMA-RDS02 | AMA | Server room | IT | Server | Virtual Machine | 9TVF0H4 | Windows Server 2022 Standard | 10.0.20348 | x64 | 64 | 91 | 4.8 | 14.2.3 |   |   |
| FD-AMA-APP01 | AMA | Server room | IT | Server | Virtual Machine | PNQ70KH | Windows Server 2022 Standard | 10.0.20348 | x64 | 32 | 83 | 4.8 | 14.2.3 |   |   |
| FD-AMA-ACC01 | AMA | Server room | IT | Server | Virtual Machine | HJHJBY9 | Windows Server 2016 Standard | 10.0.14393 | x64 | 24 | 39 | 4.7.2 | 14.2.3 |   |   |
| FD-AMA-RDS01 | AMA | Server room | IT | Server | Virtual Machine | G1Q2S3P | Windows Server 2022 Standard | 10.0.20348 | x64 | 64 | 96 | 4.8 | 14.2.3 |   |   |
| FD-AMA-FS01 | AMA | Server room | IT | Server | Virtual Machine | JWDLN5P | Windows Server 2019 Standard | 10.0.17763 | x64 | 16 | 52 | 4.8 | 14.2.3 |   |   |
| FD-AMA-D031 | AMA | Feed &amp; Nutrition | Nutrition | Desktop | OptiPlex 7020 | 3YYYZ1L | Windows 11 Pro 23H2 | 10.0.22631 | x64 | 8 | 79 | 4.8.1 |   | 8.2.1 |   |
| FD-AMA-L001 | AMA | HR &amp; Safety | Safety field rep | Laptop | Latitude 5450 | MKRQ8YP | Windows 11 Pro 23H2 | 10.0.22631 | x64 | 16 | 59 | 4.8.1 | 14.2.3 |   | 5.3.2 |
| FD-AMA-D011 | AMA | Accounting | Cattle accounting | Desktop | OptiPlex 5090 | MBTBNJF | Windows 11 Pro 24H2 | 10.0.26100 | x64 | 16 | 127 | 4.8.1 | 14.2.3 |   |   |
| FD-AMA-L024 | AMA | Exec &amp; Admin | Executive | Laptop | Latitude 7440 | 9TD6H89 | Windows 11 Pro 23H2 | 10.0.22631 | x64 | 16 | 109 | 4.8.1 | 14.2.3 |   | 5.2.4 |
| FD-AMA-D025 | AMA | Exec &amp; Admin | Print room | Desktop | OptiPlex 5090 | 07SNVWW | Windows 11 Pro 24H2 | 10.0.26100 | x64 | 8 | 87 | 4.8.1 | 14.2.3 |   |   |
| FD-AMA-D014 | AMA | Accounting | AP clerk | Desktop | OptiPlex 5090 | S2NHQTZ | Windows 11 Pro 24H2 | 10.0.26100 | x64 | 8 | 5.1 | 4.8.1 | 14.2.3 |   |   |
| FD-AMA-D032 | AMA | IT | IT bench | Desktop | OptiPlex 7010 | B6N0D8G | Windows 11 Pro 24H2 | 10.0.26100 | x64 | 16 | 70 | 4.8.1 | 14.2.3 |   |   |
| FD-AMA-D016 | AMA | Accounting | AP clerk | Desktop | ProDesk 600 G6 | 532FKBG | Windows 11 Pro 24H2 | 10.0.26100 | x64 | 16 | 139 | 4.8.1 | 14.2.3 |   |   |
| FD-AMA-D024 | AMA | HR &amp; Safety | Training room | Desktop | ProDesk 600 G6 | B864WWN | Windows 11 Pro 24H2 | 10.0.26100 | x64 | 16 | 185 | 4.8.1 | 14.2.3 |   |   |
| FD-AMA-L034 | AMA | HR &amp; Safety | Safety field rep | Laptop | EliteBook 840 G9 | 8Y3B6JV | Windows 11 Pro 24H2 | 10.0.26100 | x64 | 8 | 74 | 4.8.1 | 14.2.3 |   | 5.4.3 |
| FD-AMA-D042 | AMA | Accounting | General ledger | Desktop | ProDesk 600 G6 | LTPHP0Q | Windows 10 Pro 22H2 | 10.0.19045 | x64 | 8 | 158 | 4.8 | 14.2.3 |   |   |
| FD-AMA-L013 | AMA | IT | IT field tech | Laptop | EliteBook 840 G9 | HPHSTSK | Windows 11 Pro 23H2 | 10.0.22631 | x64 | 16 | 99 | 4.8.1 | 14.2.3 |   | 5.4.3 |
| FD-AMA-D034 | AMA | IT | IT bench | Desktop | OptiPlex 7020 | Z52B3H3 | Windows 11 Pro 24H2 | 10.0.26100 | x64 | 16 | 309 | 4.8.1 | 14.2.3 |   |   |
| FD-AMA-D035 | AMA | Exec &amp; Admin | Mail room | Desktop | OptiPlex 7010 | LMLQGQC | Windows 11 Pro 24H2 | 10.0.26100 | x64 | 16 | 225 | 4.8.1 | 14.2.3 |   |   |
| FD-AMA-D026 | AMA | IT | Imaging station | Desktop | OptiPlex 7010 | WZQD0NJ | Windows 11 Pro 23H2 | 10.0.22631 | x64 | 16 | 241 | 4.8.1 | 14.2.3 |   |   |
| FD-AMA-D030 | AMA | Exec &amp; Admin | Conference B | Desktop | OptiPlex 5090 | 0RTLK04 | Windows 11 Pro 23H2 | 10.0.22631 | x64 | 16 | 279 | 4.8.1 | 14.2.3 |   |   |
| FD-AMA-D043 | AMA | Trucking | Truck shop | Desktop | ProDesk 600 G6 | N7M1S3C | Windows 11 Pro 23H2 | 10.0.22631 | x64 | 8 | 178 | 4.8.1 | 14.2.3 |   |   |
| FD-AMA-D019 | AMA | Customer Service | Front desk | Desktop | OptiPlex 7010 | 7JJKVM4 | Windows 10 Pro 22H2 | 10.0.19045 | x64 | 16 | 42 | 4.8 |   | 8.2.1 |   |
| FD-AMA-D037 | AMA | Feed &amp; Nutrition | Ration desk | Desktop | ProDesk 600 G6 | KGMNPLF | Windows 11 Pro 23H2 | 10.0.22631 | x64 | 8 | 93 | 4.8.1 | 14.2.3 |   |   |
| FD-AMA-L021 | AMA | Trucking | Fleet supervisor | Laptop | Latitude 7440 | L9SK0C2 | Windows 11 Pro 24H2 | 10.0.26100 | x64 | 16 | 244 | 4.8.1 | 14.2.3 |   | 5.1.0 |
| FD-AMA-D038 | AMA | Exec &amp; Admin | Records scan station | Desktop | OptiPlex 5090 | KF2DLL3 | Windows 10 Pro 22H2 | 10.0.19045 | x64 | 8 | 158 | 4.8 | 14.2.3 |   |   |
| FD-AMA-L015 | AMA | Feed &amp; Nutrition | Field nutritionist | Laptop | Latitude 5440 | 97Q2BCY | Windows 11 Pro 23H2 | 10.0.22631 | x64 | 16 | 225 | 4.8.1 | 14.2.3 |   | 5.4.3 |
| FD-AMA-L002 | AMA | Cattle Procurement | Cattle buyer | Laptop | Latitude 7440 | KX1RCR7 | Windows 10 Pro 22H2 | 10.0.19045 | x64 | 8 | 83 | 4.8 | 14.2.3 |   | 5.2.4 |
| FD-AMA-D010 | AMA | Exec &amp; Admin | Lobby kiosk | Desktop | OptiPlex 7010 | 27568YC | Windows 11 Pro 24H2 | 10.0.26100 | x64 | 16 | 266 | 4.8.1 | 14.2.3 |   |   |
| FD-AMA-L007 | AMA | Accounting | Assistant controller | Laptop | Latitude 5450 | JHTLZQC | Windows 11 Pro 23H2 | 10.0.22631 | x64 | 16 | 189 | 4.8.1 | 14.2.3 |   | 5.2.4 |
| FD-AMA-D040 | AMA | HR &amp; Safety | HR | Desktop | OptiPlex 7010 | N0VBM87 | Windows 11 Pro 24H2 | 10.0.26100 | x64 | 16 | 6.6 | 4.8.1 | 14.2.3 |   |   |
| FD-AMA-L033 | AMA | Feed &amp; Nutrition | Mill operations | Laptop | Latitude 5440 | BX5B87Y | Windows 11 Pro 24H2 | 10.0.26100 | x64 | 16 | 46 | 4.8.1 | 14.2.3 |   | 5.2.1 |
| FD-AMA-D009 | AMA | Commodities &amp; Risk | Grain buyer | Desktop | OptiPlex 7020 | SG2P201 | Windows 11 Pro 23H2 | 10.0.22631 | x64 | 8 | 106 | 4.8.1 | 14.2.3 |   |   |
| FD-AMA-L020 | AMA | Cattle Procurement | Cattle buyer | Laptop | EliteBook 840 G9 | Z2BRZN7 | Windows 10 Pro 22H2 | 10.0.19045 | x64 | 16 | 128 | 4.8 | 14.2.3 |   | 5.2.4 |
| FD-AMA-D028 | AMA | Accounting | Cattle accounting | Desktop | ProDesk 600 G6 | G488WLH | Windows 11 Pro 24H2 | 10.0.26100 | x64 | 16 | 227 | 4.8.1 | 14.2.3 |   |   |
| FD-AMA-D022 | AMA | HR &amp; Safety | Safety | Desktop | OptiPlex 5090 | GQ81Y6M | Windows 11 Pro 23H2 | 10.0.22631 | x64 | 8 | 137 | 4.8.1 | 13.8.1 |   |   |
| FD-AMA-D047 | AMA | Surplus | (none) | Desktop | OptiPlex 3060 | T98ZKJR | Windows 10 Pro 22H2 | 10.0.19045 | x64 | 8 | 271 | 4.8 | 13.8.1 |   |   |
| FD-AMA-L031 | AMA | Customer Service | Customer rep (travel) | Laptop | EliteBook 840 G9 | G8R11NF | Windows 11 Pro 23H2 | 10.0.22631 | x64 | 8 | 119 | 4.8.1 | 14.2.3 |   | 5.4.3 |
| FD-AMA-L035 | AMA | Surplus | (none) | Laptop | Latitude 5490 | X3XD82H | Windows 10 Pro 22H2 | 10.0.19045 | x64 | 16 | 81 | 4.8 | 13.8.1 |   | 5.1.0 |
| FD-AMA-D021 | AMA | Commodities &amp; Risk | Risk desk | Desktop | OptiPlex 5090 | TNP0V5K | Windows 11 Pro 24H2 | 10.0.26100 | x64 | 16 | 225 | 4.8.1 | 14.2.3 |   |   |
| FD-AMA-D013 | AMA | Trucking | Dispatch | Desktop | OptiPlex 7020 | SCWDSSD | Windows 11 Pro 24H2 | 10.0.26100 | x64 | 16 | 239 | 4.8.1 | 14.2.3 |   |   |
| FD-AMA-L012 | AMA | HR &amp; Safety | Safety field rep | Laptop | Latitude 7440 | VLDWDL6 | Windows 11 Pro 24H2 | 10.0.26100 | x64 | 16 | 49 | 4.8.1 | 14.2.3 |   | 5.4.3 |
| FD-AMA-D044 | AMA | Exec &amp; Admin | Exec assistant | Desktop | OptiPlex 5090 | FSSRCPM | Windows 11 Pro 24H2 | 10.0.26100 | x64 | 16 | 210 | 4.8.1 | 14.2.3 |   |   |
| FD-AMA-L014 | AMA | Feed &amp; Nutrition | Field nutritionist | Laptop | EliteBook 840 G9 | 4ZPV5MT | Windows 11 Pro 24H2 | 10.0.26100 | x64 | 8 | 230 | 4.8.1 | 14.2.3 |   | 5.2.4 |
| FD-AMA-D007 | AMA | Feed &amp; Nutrition | Feed records | Desktop | OptiPlex 5090 | FR728TF | Windows 11 Pro 24H2 | 10.0.26100 | x64 | 8 | 59 | 4.8.1 |   | 8.2.1 |   |
| FD-AMA-D023 | AMA | Exec &amp; Admin | Records | Desktop | OptiPlex 7020 | SLQ28J0 | Windows 11 Pro 24H2 | 10.0.26100 | x64 | 16 | 52 | 4.8.1 | 14.2.3 |   |   |
| FD-AMA-D029 | AMA | Trucking | Dispatch | Desktop | OptiPlex 7020 | KS0580M | Windows 11 Pro 24H2 | 10.0.26100 | x64 | 8 | 80 | 4.8.1 | 14.2.3 |   |   |
| FD-AMA-L036 | AMA | Surplus | (none) | Laptop | Latitude 5490 | 4829G3H | Windows 10 Pro 22H2 | 10.0.19045 | x64 | 16 | 194 | 4.8 | 13.8.1 |   | 5.1.0 |
| FD-AMA-D041 | AMA | Customer Service | Customer reports | Desktop | OptiPlex 5090 | 8KWBKGM | Windows 11 Pro 24H2 | 10.0.26100 | x64 | 16 | 61 | 4.8.1 | 13.8.1 |   |   |
| FD-AMA-D020 | AMA | Commodities &amp; Risk | Hedge clerk | Desktop | ProDesk 600 G6 | 51XR0JY | Windows 11 Pro 23H2 | 10.0.22631 | x64 | 16 | 168 | 4.8.1 | 14.2.3 |   |   |

… (112 more rows and more columns in the original file)

## servers\_and\_sites.xlsx

[Open the file](inputs/servers_and_sites.xlsx) · Excel workbook, 7 KB

**Sheet: Servers**

| Amarillo servers (Jordan Carpenter, updated Jan 7, 2026) |   |   |   |   |   |
|---|---|---|---|---|---|
| Server | Runs on | What it does | Weeknight window OK? | Restart, minutes | Notes |
| FD-AMA-HV01 | physical | Hyper-V host |   | 14 | Standalone, replicates to HV02 |
| FD-AMA-HV02 | physical | Hyper-V host |   | 14 | Standalone, replicates to HV01 |
| FD-AMA-DC01 | HV01 | AD DS, DNS, DHCP (office and yards), NPS RADIUS for Wi-Fi and VPN | Yes | 4 | All FSMO roles |
| FD-AMA-DC02 | HV02 | AD DS, DNS | Yes | 4 |   |
| FD-AMA-SQL01 | HV01 | SQL Server 2019: YardBook and LedgerWorks databases | No | 5 | Nightly feed closeout runs 8 PM to midnight, Sunday through Friday |
| FD-AMA-APP01 | HV02 | YardBook (feeding, cattle inventory, truck sync); pulls tickets from the scale-house PCs | No | 4 | Same closeout |
| FD-AMA-ACC01 | HV02 | LedgerWorks accounting and payroll | No | 4 | Payroll and bank interfaces run evenings, Sunday through Friday |
| FD-AMA-FS01 | HV01 | File shares, print server | Yes | 4 |   |
| FD-AMA-DOC01 | HV01 | PaperTrail document imaging | Yes | 6 | 2012 R2 until PaperTrail is replaced this summer |
| FD-AMA-RDS01 | HV02 | Remote desktop host for the yards | Yes | 4 | Yards can use either one |
| FD-AMA-RDS02 | HV01 | Remote desktop host for the yards | Yes | 4 |   |
| FD-AMA-MGT01 | HV02 | WSUS, Kestrel console | Yes | 4 |   |
| FD-AMA-BKP01 | physical | VaultLine backup server | Yes | 9 | Jobs run 11:00 PM Sunday through Friday, 2:30 AM Sunday for the weekly full |
| Server windows: Monday to Thursday 8:00 PM to 10:30 PM for those marked Yes. Saturday 9:00 PM to 2:00 AM Sunday for anything. |   |   |   |   |   |
| Host restart time includes the memory check. Allow about 10 minutes more to shut guests down and bring them back. |   |   |   |   |   |

**Sheet: Sites**

| Sites and links |   |   |   |   |   |
|---|---|---|---|---|---|
| Site | Code | Link, Mbps | Office subnet | Mill subnet | Notes |
| Amarillo office | AMA | 1000 | 10.20.20.0/23 |   | Servers 10.20.10.0/24, IT 10.20.30.0/24, VPN clients 10.20.60.0/24, Wi-Fi APs 10.20.30.20 to .45 |
| Hereford | HER | 25 | 10.31.10.0/24 | 10.31.50.0/24 |   |
| Friona | FRI | 10 | 10.32.10.0/24 | 10.32.50.0/24 |   |
| Vega | VEG | 10 | 10.33.10.0/24 | 10.33.50.0/24 |   |
| Dalhart | DHT | 6 | 10.34.10.0/24 | 10.34.50.0/24 | Fixed wireless, drops in high wind |
| Dumas | DMS | 25 | 10.35.10.0/24 | 10.35.50.0/24 |   |
| Yard links carry YardBook and phones. Keep file transfers to 40 percent of the link from 5 AM to 7 PM and 80 percent overnight. |   |   |   |   |   |
| Mill HMIs have no route to the internet. They can reach their own yard's two subnets and the Amarillo servers. RMM reaches them through the site probe. |   |   |   |   |   |

## stonewarden\_order\_and\_packages.json

[Open the file](inputs/stonewarden_order_and_packages.json) · JSON data, 2 KB

```
{
  "tenant": "Frio Draw Cattle Feeders LP",
  "order": "SW-Q4-118207",
  "seats": 170,
  "seat_rule": "one per installed agent, workstation or server, any version",
  "term": {
    "start": "2026-01-15",
    "end": "2029-01-14"
  },
  "enrollment_token": {
    "active_from": "2026-01-15T00:00:00-06:00",
    "delivered": "stored in RMM secure variable SW_TOKEN"
  },
  "cloud": {
    "content": "content.stonewarden.net:443",
    "enroll": "enroll.stonewarden.net:443"
  },
  "packages": [
    {
      "file": "SWEndpoint_8.2.1_x64.msi",
      "version": "8.2.1",
      "arch": "x64",
      "bytes": 1374389534,
      "sha256": "f55ff16f66f43360266b95db6f8fec01d76031054306ae4a4b380598f6cfd114",
      "product_code": "{F55FF16F-66F4-3360-266B-95DB6F8FEC01}",
      "signer": "CN=Stonewarden Software, Inc."
    },
    {
      "file": "SWEndpoint_8.2.1_arm64.msi",
      "version": "8.2.1",
      "arch": "arm64",
      "bytes": 1190214656,
      "sha256": "2c3a4249d77070058649dbd822dcaf7957586fce428cfb2ca88b94741eda8b07",
      "product_code": "{2C3A4249-D770-7005-8649-DBD822DCAF79}",
      "signer": "CN=Stonewarden Software, Inc."
    },
    {
      "file": "SWEndpoint_7.9.6_LTS_x64.msi",
      "version": "7.9.6",
      "arch": "x64",
      "bytes": 687194767,
      "sha256": "f46dd28a5499d8efef0b8fb8ee1ec1c5a5e407c9381741d576ba8deb4f59ec3f",
      "product_code": "{F46DD28A-5499-D8EF-EF0B-8FB8EE1EC1C5}",
      "signer": "CN=Stonewarden Software, Inc."
    }
  ],
  "site_files": {
    "path": "\\\\FD-AMA-FS01\\deploy$\\stonewarden",
    "also_staged": [
      {
        "file": "ndp48-x86-x64-allos-enu.exe",
        "use": ".NET Framework 4.8 offline",
        "silent": "/q /norestart",
        "sha256": "4539e4b4889079c2a00afeae0bfc1439840ef2379a1fb81c8ba27361ad476d6b"
      },
      {
        "file": "LatchkeyVPN_5.4.3_x64.msi",
        "use": "Latchkey VPN client",
        "silent": "/qn /norestart",
        "bytes": 61865984,
        "sha256": "66220e71591b2d933c0e935c138ebfd60710b91fe2fb7599eced4430b3dbb3c9",
        "product_code": "{66220E71-591B-2D93-3C0E-935C138EBFD6}"
      }
    ]
  }
}
```

## stonewarden\_rule\_import\_layout.csv

[Open the file](inputs/stonewarden_rule_import_layout.csv) · CSV table, 1 KB

| RuleName | AppliesTo | Direction | Action | Protocol | LocalPort | Program | RemoteAddress | Comment |
|---|---|---|---|---|---|---|---|---|
| Example - web | host:SERVERNAME | In | Allow | TCP | 80;443 | Any | 192.0.2.0/24;198.51.100.7 | one row per protocol |
| Example - by program | group:GROUPNAME | In | Allow | TCP | Any | C:\\Program Files\\Vendor\\app.exe | 192.0.2.0/24 |   |

## windows\_firewall\_custom\_rules.csv

[Open the file](inputs/windows_firewall_custom_rules.csv) · CSV table, 5 KB

| # Get-NetFirewallRule export | 2026-01-08 | servers and scale-house PCs. Rules with no Group only (ones we added). Windows built-in role rules left out. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Computer | DisplayName | Enabled | Profile | Direction | Action | Protocol | LocalPort | Program | RemoteAddress |
| FD-AMA-HV01 | VaultLine agent control | True | Domain | Inbound | Allow | TCP | 9395 | Any | 10.20.10.30 |
| FD-AMA-HV01 | VaultLine agent data | True | Domain | Inbound | Allow | TCP | 2500-3300 | Any | 10.20.10.30 |
| FD-AMA-HV02 | VaultLine agent control | True | Domain | Inbound | Allow | TCP | 9395 | Any | 10.20.10.30 |
| FD-AMA-HV02 | VaultLine agent data | True | Domain | Inbound | Allow | TCP | 2500-3300 | Any | 10.20.10.30 |
| FD-AMA-SQL01 | VaultLine agent control | True | Domain | Inbound | Allow | TCP | 9395 | Any | 10.20.10.30 |
| FD-AMA-SQL01 | VaultLine agent data | True | Domain | Inbound | Allow | TCP | 2500-3300 | Any | 10.20.10.30 |
| FD-AMA-ACC01 | VaultLine agent control | True | Domain | Inbound | Allow | TCP | 9395 | Any | 10.20.10.30 |
| FD-AMA-ACC01 | VaultLine agent data | True | Domain | Inbound | Allow | TCP | 2500-3300 | Any | 10.20.10.30 |
| FD-AMA-FS01 | VaultLine agent control | True | Domain | Inbound | Allow | TCP | 9395 | Any | 10.20.10.30 |
| FD-AMA-FS01 | VaultLine agent data | True | Domain | Inbound | Allow | TCP | 2500-3300 | Any | 10.20.10.30 |
| FD-AMA-DOC01 | VaultLine agent control | True | Domain | Inbound | Allow | TCP | 9395 | Any | 10.20.10.30 |
| FD-AMA-DOC01 | VaultLine agent data | True | Domain | Inbound | Allow | TCP | 2500-3300 | Any | 10.20.10.30 |
| FD-AMA-HV01 | Hyper-V Replica HTTPS (from HV02) | True | Domain | Inbound | Allow | TCP | 443 | Any | 10.20.10.12 |
| FD-AMA-HV02 | Hyper-V Replica HTTPS (from HV01) | True | Domain | Inbound | Allow | TCP | 443 | Any | 10.20.10.11 |
| FD-AMA-DC01 | NPS RADIUS - APs and VPN gateway | True | Domain | Inbound | Allow | UDP | 1812,1813 | Any | 10.20.10.1,10.20.30.20-10.20.30.45 |
| FD-AMA-SQL01 | SQL Server default instance | True | Domain | Inbound | Allow | TCP | 1433 | Any | 10.20.10.0/24,10.20.20.0/23,10.31.0.0/16,10.32.0.0/16,10.33.0.0/16,10.34.0.0/16,10.35.0.0/16 |
| FD-AMA-SQL01 | SSRS reports | True | Domain | Inbound | Allow | TCP | 80 | Any | 10.20.0.0/16,10.31.0.0/16,10.32.0.0/16,10.33.0.0/16,10.34.0.0/16,10.35.0.0/16 |
| FD-AMA-APP01 | YardBook web/API | True | Domain | Inbound | Allow | TCP | 8443 | Any | 10.20.0.0/16,10.31.0.0/16,10.32.0.0/16,10.33.0.0/16,10.34.0.0/16,10.35.0.0/16 |
| FD-AMA-APP01 | YardBook feed truck sync v5 | True | Domain | Inbound | Allow | TCP | 9200 | Any | 10.31.0.0/16,10.32.0.0/16,10.33.0.0/16,10.34.0.0/16,10.35.0.0/16 |
| FD-AMA-APP01 | YardBook feed truck sync (v4) | True | Any | Inbound | Allow | TCP | 9100 | Any | Any |
| FD-AMA-ACC01 | LedgerWorks web | True | Domain | Inbound | Allow | TCP | 443 | Any | 10.20.20.0/23,10.20.60.0/24 |
| FD-AMA-ACC01 | LedgerWorks client | True | Domain | Inbound | Allow | TCP | 5650-5652 | Any | 10.20.20.0/23,10.20.10.26,10.20.10.27,10.20.60.0/24 |
| FD-AMA-ACC01 | TEMP vendor VNC | True | Any | Inbound | Allow | TCP | 5900 | Any | Any |
| FD-AMA-DOC01 | PaperTrail imaging web | True | Domain | Inbound | Allow | TCP | 8080 | Any | 10.20.0.0/16,10.31.0.0/16,10.32.0.0/16,10.33.0.0/16,10.34.0.0/16,10.35.0.0/16 |
| FD-AMA-MGT01 | WSUS | True | Domain | Inbound | Allow | TCP | 8530,8531 | Any | 10.20.0.0/16,10.31.0.0/16,10.32.0.0/16,10.33.0.0/16,10.34.0.0/16,10.35.0.0/16 |
| FD-AMA-MGT01 | Kestrel console | True | Domain | Inbound | Allow | TCP | 8443 | Any | 10.20.0.0/16,10.31.0.0/16,10.32.0.0/16,10.33.0.0/16,10.34.0.0/16,10.35.0.0/16 |
| FD-AMA-MGT01 | syslog test | True | Any | Inbound | Allow | UDP | 514 | Any | Any |
| FD-AMA-BKP01 | VaultLine server console | True | Domain | Inbound | Allow | TCP | 9392,9393 | Any | 10.20.30.0/24 |
| FD-AMA-BKP01 | VaultLine repository data | True | Domain | Inbound | Allow | TCP | 2500-3300 | Any | 10.20.10.0/24 |
| FD-HER-SCALE1 | SQL Browser | True | Domain | Inbound | Allow | UDP | 1434 | Any | 10.31.50.0/24,10.20.10.22 |
| FD-HER-SCALE1 | Scale indicator | True | Domain | Inbound | Allow | UDP | 10001 | Any | 10.31.50.40 |
| FD-HER-SCALE1 | Scale SQL | True | Domain | Inbound | Allow | TCP | 51422 | Any | 10.31.50.0/24,10.20.10.22 |
| FD-HER-SCALE1 | Scale SQL - NEW port 6/12/25 | True | Domain | Inbound | Allow | TCP | 49712 | Any | 10.31.50.0/24,10.20.10.22 |
| FD-FRI-SCALE1 | SQL Browser | True | Domain | Inbound | Allow | UDP | 1434 | Any | 10.32.50.0/24,10.20.10.22 |
| FD-FRI-SCALE1 | Scale indicator | True | Domain | Inbound | Allow | UDP | 10001 | Any | 10.32.50.40 |
| FD-FRI-SCALE1 | Scale SQL | True | Domain | Inbound | Allow | TCP | 49688 | Any | 10.32.50.0/24,10.20.10.22 |
| FD-VEG-SCALE1 | SQL Browser | True | Domain | Inbound | Allow | UDP | 1434 | Any | 10.33.50.0/24,10.20.10.22 |
| FD-VEG-SCALE1 | Scale indicator | True | Domain | Inbound | Allow | UDP | 10001 | Any | 10.33.50.40 |
| FD-VEG-SCALE1 | Scale SQL | True | Domain | Inbound | Allow | TCP | 50233 | Any | 10.33.50.0/24,10.20.10.22 |
| FD-DHT-SCALE1 | SQL Browser | True | Domain | Inbound | Allow | UDP | 1434 | Any | 10.34.50.0/24,10.20.10.22 |
| FD-DHT-SCALE1 | Scale indicator | True | Domain | Inbound | Allow | UDP | 10001 | Any | 10.34.50.40 |
| FD-DHT-SCALE1 | sqlservr.exe | True | Domain | Inbound | Allow | TCP | Any | C:\\Program Files\\Microsoft SQL Server\\MSSQL13.SCALEHOUSE\\MSSQL\\Binn\\sqlservr.exe | 10.34.50.0/24,10.20.10.22 |
| FD-DMS-SCALE1 | SQL Browser | True | Domain | Inbound | Allow | UDP | 1434 | Any | 10.35.50.0/24,10.20.10.22 |
| FD-DMS-SCALE1 | Scale indicator | True | Domain | Inbound | Allow | UDP | 10001 | Any | 10.35.50.40 |
| FD-DMS-SCALE1 | Scale SQL | True | Domain | Inbound | Allow | TCP | 49733 | Any | 10.35.50.0/24,10.20.10.22 |

## yard\_and\_office\_calendar\_2026.xlsx

[Open the file](inputs/yard_and_office_calendar_2026.xlsx) · Excel workbook, 8 KB

**Sheet: Mill downtime**

| Weekly mill downtime, January and February 2026 (Matthew Carroll) |   |   |   |   |   |
|---|---|---|---|---|---|
| Yard | Mill is down | From | To | FeedLine release | Notes |
| Hereford | Sunday | 1:00 PM | 5:30 PM | 7.2 | Biggest mill. Evening feeding starts right after. |
| Friona | Sunday | 1:00 PM | 5:00 PM | 7.1 |   |
| Vega | Sunday | 12:00 PM | 3:00 PM | 7.2 | Short window, boiler man is here the whole time |
| Dalhart | Wednesday | 6:00 PM | 10:00 PM | 7.1 | Changed from Sunday in November |
| Dumas | Sunday | 1:00 PM | 5:00 PM | 6.4 | Plains Batch upgrades to 7.2 on Feb 10 and 11 |
| These are the only times a mill is down. Cattle eat every day, so please do not ask for extra ones. |   |   |   |   |   |
| Every time we hand a mill over: 20 minutes at the start to run out the bins and turn it over to you. |   |   |   |   |   |
| Every time we take it back: 30 minutes at the end to restart and run a test batch. That has to be finished by the "To" time. |   |   |   |   |   |
| Whoever does the stations is there for both of those, start to finish. |   |   |   |   |   |
| Scale house: no trucks cross while the mill is down, so the ticket PC is free for that same window. Any other time it is in use. |   |   |   |   |   |

**Sheet: Dates to work around**

| Dates to work around |   |   |   |   |
|---|---|---|---|---|
| What | From | To | Who asked | Details |
| Office closed, Martin Luther King Jr. Day | Mon Jan 19 | Mon Jan 19 | Cheryl Davis | Amarillo office only. Yards are open. |
| Dakota out | Fri Jan 23 | Mon Jan 26 | Dakota Ruiz | Back Tuesday the 27th |
| W-2s, 1099s, year-end | Fri Jan 23, 5:00 PM | Thu Feb 5, 8:00 AM | Melissa Peters | SQL01, ACC01 and every computer in Accounting stay up and unchanged. We will be working nights and that weekend. |
| Mills, one at a time to begin with |   |   | Rebecca Montgomery | One mill goes first. It has to feed Monday through Saturday with no trouble before anyone touches a second mill, batching or scale house. |
| Kestrel term ends | Sat Jan 31 |   | Nadia Bell | See her email |
| Processing barns | Mondays |   | Cheryl Davis | Barns run late on Mondays, sometimes to 8:30 PM. Other days they are done by 5. |
| Yard offices |   |   | Cheryl Davis | Desktops are free after 6:00 PM any day. |

**Sheet: Drive times**

| Drive times in minutes, good roads (Cheryl Davis) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
|   | Amarillo | Hereford | Friona | Vega | Dalhart | Dumas |
| Amarillo |   | 50 | 75 | 35 | 85 | 50 |
| Hereford | 50 |   | 25 | 40 | 110 | 100 |
| Friona | 75 | 25 |   | 65 | 130 | 125 |
| Vega | 35 | 40 | 65 |   | 70 | 75 |
| Dalhart | 85 | 110 | 130 | 70 |   | 45 |
| Dumas | 50 | 100 | 125 | 75 | 45 |   |
