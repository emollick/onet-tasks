# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## EUC-STD-07\_Shared\_PC\_checkout\_standard.pdf

[Open the file](inputs/EUC-STD-07_Shared_PC_checkout_standard.pdf) · PDF, 116 KB

```
--- page 1 of 3 ---
Grand Sable Paper Company   |   IT   |   EUC-STD-07 Rev 6   |   Internal use
Shared PC build and checkout standard
Document
Owner
Approved
Applies to
EUC-STD-07 Rev 6
Janet Guerrero, Systems
Christina Jenkins, IT Support
All shared and shop-floor Windows 
PCs at the Munising mill
1. What this covers
Every shared PC is checked out before it goes back to the area, whether it was imaged, upgraded in place or moved. 
The tech runs verify.cmd on the PC from an elevated prompt. It runs the commands in section 2 and adds the 
output to the log for the area. The results go on form EUC-F-07A, one line per PC.
If a PC has been run more than once, use the latest run. The deployment list gives each PC's profile, VLAN, printer 
queues, attached devices and any exception agreed for that PC. An exception written there overrides section 2 and 
is a pass; say so in the notes column.
2. The sixteen checks
H = the PC is held if this fails. F = the PC can be released, with the item followed up within five working days.
#
Check
Command
Passes when
If it fails
1
Name and domain
hostname, systeminfo
Name matches the deployment list. Domain is 
corp.grandsablepaper.com. OS is Windows 11 Enterprise
H
2
OS build
ver
10.0.26200.8655 (June 2026 cumulative) or later
F
3
Activation
slmgr /xpr and /dli
Licensed through KMS, with an expiry date in the future
H
4
IP configuration
ipconfig /all
DHCP address on the VLAN for the area (section 3). DNS 
servers 10.20.0.11 and 10.20.0.12
H
5
Link speed
Get-NetAdapter
Ethernet up at 1 Gbps
F
6
Domain trust
nltest /sc_verify
Both status lines show NERR_Success
H
7
Time
w32tm /query /status
Source is MUN-DC01 or MUN-DC02, last sync within 24 
hours of the run
H
8
BitLocker
manage-bde -status C:
100% encrypted (used space only is fine), XTS-AES 256, 
Protection On, TPM and Numerical Password protectors
H
9
System files
dism /checkhealth, sfc 
/verifyonly
No component store corruption and no integrity violations
H
10
Problem devices
pnputil /enum-devices 
/problem
None listed
H if it is a 
device listed 
for that PC in 
the 
deployment 
list, 
otherwise F
11
Services
sc query
CcmExec, Sense, WinDefend and Spooler all RUNNING
H
12
Group policy
gpresult /r /scope computer
PC is in the OU for its area, all GPOs for that OU are applied 
(section 3), last applied within 24 hours of the run
H
13
Printers
Get-Printer
Every queue in the deployment list is present from mun-
prt01, status Normal
H
14
Software
Uninstall registry keys
Everything for the profile (section 4) at the version shown 
or later
H
15
RollTrack 
connection
Test-NetConnection mun-
rolltrk01 -Port 8443
TcpTestSucceeded is True. NA where the deployment list 
shows RollTrack = N
H
16
Disk
Get-Volume C
HealthStatus Healthy and at least 80 GB free
F
Effective June 22, 2026. Printed copies may be out of date.

--- page 2 of 3 ---
Grand Sable Paper Company   |   IT   |   EUC-STD-07 Rev 6   |   Internal use
Status is Release when nothing fails, Release with follow-up when only F items fail, and Hold when any H item fails.
3. Network and Active Directory
Area
VLAN
Addresses
OU (under OU=Workstations)
PM2
41
10.20.41.0/24
OU=PM2
Finishing
42
10.20.42.0/24
OU=Finishing
Maintenance, stores, shops
43
10.20.43.0/24
OU=Maintenance
Imaging
90
10.20.90.0/24
OU=Staging
Imaging VLAN 90 reaches the domain controllers, the deployment share, the print server and MECM. It does not 
reach mun-rolltrk01. A PC built in place needs its switch port put on VLAN 90 for the build and put back afterwards.
Full OU path: OU=<area>,OU=Workstations,DC=corp,DC=grandsablepaper,DC=com. PCs land in OU=Staging when 
they join and are moved to the area OU at the end of the build.
OU
GPOs that must be applied
PM2, Finishing
Default Domain Policy, GSP-WS-Baseline, GSP-WS-BitLocker, GSP-WS-Defender, GSP-WS-
WindowsUpdate, GSP-Shared-Lockdown
Maintenance
Default Domain Policy, GSP-WS-Baseline, GSP-WS-BitLocker, GSP-WS-Defender, GSP-WS-
WindowsUpdate, GSP-MNT-Apps
Staging
Default Domain Policy, GSP-Staging only. Not for production use
BitLocker: GSP-WS-BitLocker sets XTS-AES 256 and backs the recovery password up to AD when encryption is turned 
on. The build only turns encryption on once that policy is present, so never encrypt a PC that is still in Staging.
4. Software by profile
Software
OPS
MNT
Where it comes from
Microsoft 365 Apps for enterprise
any
any
In the image
Adobe Acrobat (64-bit)
26.001.20151
26.001.20151
In the image
Configuration Manager Client
5.00.9141
5.00.9141
Installed by the build script, after the PC joins 
the domain
RollTrack Client
6.4.2
only if RollTrack = Y, 
6.4.2
Image carries 6.3.9. MECM pushes 6.4.2 once 
the client has registered, normally within an 
hour
StoreKeeper Desktop
not used
11.2
MECM
RollTrack 6.3.9 opens but cannot post rolls to the server since the May database change. Other software on a PC is 
not a failure.
5. Servers, shares and sources
What
Where
Domain controllers, DNS, time
MUN-DC01 (10.20.0.11), MUN-DC02 (10.20.0.12). PCs take time from the domain hierarchy
KMS
mun-kms01.corp.grandsablepaper.com, port 1688. Replaced mun-app04, switched off May 8, 2026. 
PCs find it through DNS; do not set a host by hand
MECM
Server mun-cm01.corp.grandsablepaper.com, site code MUN. Client setup: \\mun-cm01\
SMS_MUN\Client\ccmsetup.exe
Print server
mun-prt01. Queues are added per computer so that every user on a shared PC gets them
RollTrack client
\\mun-fs02\deploy\apps\RollTrack\6.4.2\RollTrackClient-6.4.2.msi (silent install is fine, no extra 
properties needed)
Effective June 22, 2026. Printed copies may be out of date.

--- page 3 of 3 ---
Grand Sable Paper Company   |   IT   |   EUC-STD-07 Rev 6   |   Internal use
What
Where
Drivers
\\mun-fs02\deploy\drivers\OptiPlex-7020\   \\mun-fs02\deploy\drivers\EliteDesk-800G6\   \\mun-
fs02\deploy\drivers\Prolific-PL2303\   (.inf files, one folder per component)
Windows repair source
\\mun-fs02\deploy\images\W11-25H2\install.wim, index 3 (Enterprise), kept at the current baseline 
build
Monthly update
\\mun-fs02\deploy\updates\2026-06\install-cu.cmd (run elevated, then restart)
Checkout script
\\mun-fs02\deploy\tools\verify.cmd
Admin jump box
MUN-ADM01, has the AD tools and the ActiveDirectory PowerShell module
6. Who can do what
Who
Can do
Field Services (adm- accounts): Pedro Rogers, 
Sergio Hill, Luz Sanders
Local admin on every workstation. In AD: join PCs, reset computer accounts, and 
move computer objects between the OUs under OU=Workstations, from MUN-
ADM01
Network: Kenneth Drummond, ext. 4417
All switch ports and VLANs. Send him the switch, the port and the VLAN wanted
Systems: Janet Guerrero, ext. 4402
Servers, shares, GPOs, print queues, KMS, MECM
7. After a fix
Restart the PC, run verify.cmd again and check all sixteen, not only the one that failed. The PC is released on the 
new run.
Revisions
Rev
Date
Change
6
June 22, 2026
Baseline build to June 2026. RollTrack 6.4.2 required. KMS host changed
5
February 9, 2026
Windows 11 25H2. Disk minimum raised from 60 to 80 GB
4
September 15, 2025
Time and link speed checks added
Effective June 22, 2026. Printed copies may be out of date.
```

## checkout\_form\_EUC-F-07A.xlsx

[Open the file](inputs/checkout_form_EUC-F-07A.xlsx) · Excel workbook, 8 KB

**Sheet: Checkout**

| Shared PC checkout |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Form EUC-F-07A, goes with EUC-STD-07. One line per PC. P = pass, F = fail, NA = does not apply. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Project: | Summer 2026 outage, Munising |   | Checked by: |   |   |   |   |   | Date: |   |   |   |   |   |   |
| PC name | Location | Capture used (date, time) | 1 Name / domain | 2 OS build | 3 Activation | 4 IP config | 5 Link speed | 6 Domain trust | 7 Time | 8 BitLocker | 9 System files | 10 Problem devices | 11 Services | 12 Group policy | 13 Printers |
| MUN-PM2-W01 | PM2 control room, operator 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MUN-PM2-W02 | PM2 control room, operator 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MUN-PM2-W03 | PM2 wet end, stock prep desk |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MUN-PM2-W04 | PM2 dry end / reel |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MUN-PM2-W05 | PM2 winder |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MUN-PM2-W06 | PM2 back tender station |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MUN-PM2-W07 | PM2 shift foreman's office |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MUN-PM2-W08 | PM2 test bench |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MUN-FIN-W01 | Sheeter 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MUN-FIN-W02 | Sheeter 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MUN-FIN-W03 | Rewinder |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MUN-FIN-W04 | Roll wrap line |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MUN-FIN-W05 | Roll scale |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MUN-FIN-W06 | Skid packing |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MUN-FIN-W07 | Finishing supervisor's desk |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MUN-FIN-W08 | Shipping office, dock 3 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MUN-MNT-W01 | Maintenance planner desk |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MUN-MNT-W02 | Stores counter |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MUN-MNT-W03 | E&amp;I shop |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MUN-MNT-W04 | Millwright shop |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MUN-MNT-W05 | Vibration / PdM office |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MUN-MNT-W06 | Pipe shop (outbuilding) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MUN-MNT-W07 | Stores receiving |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| MUN-MNT-W08 | Roll shop |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

## deployment\_list\_2026-07.xlsx

[Open the file](inputs/deployment_list_2026-07.xlsx) · Excel workbook, 9 KB

**Sheet: Summer 2026 outage**

| Shared PC replacement, summer 2026 outage |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Grand Sable Paper Company, Munising Mill. IT Field Services. Kept by Pedro Rogers, last touched 7/16/2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| # | PC name | Replaces | Asset tag | Service tag / serial | Model | Area | Location | Profile | RollTrack | VLAN | Switch | Port | Jack | Printer queues (first one is default) | Attached devices |
| 1 | MUN-PM2-W01 | PM2CTL1 | GSP-20613 | YL2P414 | Dell OptiPlex Micro 7020 | PM2 | PM2 control room, operator 1 | OPS | Y | 41 | PM2-SW1 | Gi1/0/3 | P2-014 | PM2-LJ01 |   |
| 2 | MUN-PM2-W02 | PM2CTL2 | GSP-20614 | Z8VB5S4 | Dell OptiPlex Micro 7020 | PM2 | PM2 control room, operator 2 | OPS | Y | 41 | PM2-SW1 | Gi1/0/4 | P2-015 | PM2-LJ01 |   |
| 3 | MUN-PM2-W03 | PM2WET | GSP-20618 | ZC7HFP4 | Dell OptiPlex Micro 7020 | PM2 | PM2 wet end, stock prep desk | OPS | Y | 41 | PM2-SW1 | Gi1/0/9 | P2-022 | PM2-LJ01 |   |
| 4 | MUN-PM2-W04 | PM2REEL | GSP-20620 | 6KQWFX4 | Dell OptiPlex Micro 7020 | PM2 | PM2 dry end / reel | OPS | Y | 41 | PM2-SW2 | Gi1/0/2 | P2-031 | PM2-LJ01; PM2-LBL01 |   |
| 5 | MUN-PM2-W05 | PM2WIND | GSP-20624 | B2JRLH4 | Dell OptiPlex Micro 7020 | PM2 | PM2 winder | OPS | Y | 41 | PM2-SW2 | Gi1/0/3 | P2-033 | PM2-LJ01; PM2-LBL01 | Handheld scanner (USB, Zebra DS3678) |
| 6 | MUN-PM2-W06 | PM2BT | GSP-18855 | MXL212YYSG | HP EliteDesk 800 G6 Mini (reused) | PM2 | PM2 back tender station | OPS | Y | 41 | PM2-SW2 | Gi1/0/5 | P2-036 | PM2-LJ01 |   |
| 7 | MUN-PM2-W07 | PM2FORE | GSP-18858 | MXL0033J9H | HP EliteDesk 800 G6 Mini (reused) | PM2 | PM2 shift foreman's office | OPS | Y | 41 | PM2-SW1 | Gi1/0/14 | P2-041 | PM2-LJ01; PM2-MFP01 |   |
| 8 | MUN-PM2-W08 | PM2TEST | GSP-20634 | MN9JW74 | Dell OptiPlex Micro 7020 | PM2 | PM2 test bench | OPS | Y | 41 | PM2-SW1 | Gi1/0/16 | P2-044 | PM2-LJ01 |   |
| 9 | MUN-FIN-W01 | FINSHT1 | GSP-20635 | ZJH9914 | Dell OptiPlex Micro 7020 | Finishing | Sheeter 1 | OPS | Y | 42 | FIN-SW1 | Gi1/0/5 | F1-007 | FIN-LJ01 |   |
| 10 | MUN-FIN-W02 | FINSHT2 | GSP-20639 | 997QMB4 | Dell OptiPlex Micro 7020 | Finishing | Sheeter 2 | OPS | Y | 42 | FIN-SW1 | Gi1/0/6 | F1-008 | FIN-LJ01 |   |
| 11 | MUN-FIN-W03 | FINREW | GSP-20642 | RH8GLD4 | Dell OptiPlex Micro 7020 | Finishing | Rewinder | OPS | Y | 42 | FIN-SW1 | Gi1/0/11 | F1-015 | FIN-LJ01; FIN-LBL01 | Handheld scanner (USB, Zebra DS3678) |
| 12 | MUN-FIN-W04 | FINWRAP | GSP-20646 | M5YXBY4 | Dell OptiPlex Micro 7020 | Finishing | Roll wrap line | OPS | Y | 42 | FIN-SW2 | Gi1/0/2 | F1-023 | FIN-LJ01; FIN-LBL02 | Handheld scanner (USB, Zebra DS3678) |
| 13 | MUN-FIN-W05 | FINSCALE | GSP-20648 | 1NDMP54 | Dell OptiPlex Micro 7020 | Finishing | Roll scale | OPS | Y | 42 | FIN-SW2 | Gi1/0/3 | F1-024 | FIN-LJ01; FIN-LBL02 | Floor scale indicator, RS-232 through a USB-serial adapter (Prolific). RollTrack reads it on COM3 |
| 14 | MUN-FIN-W06 | FINPACK | GSP-18879 | MXL752TT1H | HP EliteDesk 800 G6 Mini (reused) | Finishing | Skid packing | OPS | Y | 42 | FIN-SW1 | Gi1/0/17 | F1-019 | FIN-LJ01; FIN-LBL01 |   |
| 15 | MUN-FIN-W07 | FINSUP | GSP-20654 | L9B92P4 | Dell OptiPlex Micro 7020 | Finishing | Finishing supervisor's desk | OPS | Y | 42 | FIN-SW1 | Gi1/0/20 | F1-030 | FIN-LJ01; FIN-MFP01 |   |
| 16 | MUN-FIN-W08 | FINSHIP | GSP-20658 | BW4RPQ4 | Dell OptiPlex Micro 7020 | Finishing | Shipping office, dock 3 | OPS | Y | 42 | FIN-SW3 | Gi1/0/4 | F2-003 | FIN-LJ02; FIN-LBL03 |   |
| 17 | MUN-MNT-W01 | MNTPLAN | GSP-20661 | 5BSC1H4 | Dell OptiPlex Micro 7020 | Maintenance | Maintenance planner desk | MNT | N | 43 | MNT-SW1 | Gi1/0/2 | M1-004 | MNT-MFP01 |   |
| 18 | MUN-MNT-W02 | STORES1 | GSP-20663 | 99JF3K4 | Dell OptiPlex Micro 7020 | Maintenance | Stores counter | MNT | N | 43 | MNT-SW1 | Gi1/0/5 | M1-009 | MNT-MFP01; MNT-LBL01 | Handheld scanner (USB, Zebra DS3678) |
| 19 | MUN-MNT-W03 | EISHOP | GSP-18895 | MXL5857VL3 | HP EliteDesk 800 G6 Mini (reused) | Maintenance | E&amp;I shop | MNT | N | 43 | MNT-SW1 | Gi1/0/8 | M1-012 | MNT-LJ01 |   |
| 20 | MUN-MNT-W04 | MILLWR | GSP-18897 | MXL1956MCR | HP EliteDesk 800 G6 Mini (reused) | Maintenance | Millwright shop | MNT | N | 43 | MNT-SW1 | Gi1/0/9 | M1-013 | MNT-LJ01 |   |
| 21 | MUN-MNT-W05 | PDM01 | GSP-18901 | MXL358YP8G | HP EliteDesk 800 G6 Mini (reused) | Maintenance | Vibration / PdM office | MNT | N | 43 | MNT-SW1 | Gi1/0/12 | M1-017 | MNT-MFP01 |   |
| 22 | MUN-MNT-W06 | PIPESHOP | GSP-18903 | MXL481M0NM | HP EliteDesk 800 G6 Mini (reused) | Maintenance | Pipe shop (outbuilding) | MNT | N | 43 | MNT-SW2 | Fa0/7 | M2-002 | MNT-LJ02 |   |
| 23 | MUN-MNT-W07 | STORES2 | GSP-20678 | 4DZG214 | Dell OptiPlex Micro 7020 | Maintenance | Stores receiving | MNT | N | 43 | MNT-SW1 | Gi1/0/15 | M1-021 | MNT-LJ01; MNT-LBL01 |   |
| 24 | MUN-MNT-W08 | ROLLSHOP | GSP-20682 | TH2CDY4 | Dell OptiPlex Micro 7020 | Maintenance | Roll shop | MNT | Y | 43 | MNT-SW1 | Gi1/0/19 | M1-026 | MNT-LJ01 |   |

… (more columns in the original file)

## verify\_FIN.txt

[Open the file](inputs/verify_FIN.txt) · text, 94 KB

```
==============================================================================
verify.cmd v2.3   MUN-FIN-W01   Thu 07/16/2026  7:12:33   GSP\adm-progers
==============================================================================

--- 01 NAME AND DOMAIN -------------------------------------------------------

C:\>hostname
MUN-FIN-W01

C:\>systeminfo | findstr /B /C:"Host Name" /C:"OS Name" /C:"OS Version" /C:"System Model" /C:"Total Physical" /C:"Domain"
Host Name:                     MUN-FIN-W01
OS Name:                       Microsoft Windows 11 Enterprise
OS Version:                    10.0.26200 N/A Build 26200
System Model:                  OptiPlex Micro 7020
Total Physical Memory:         16,069 MB
Domain:                        corp.grandsablepaper.com

--- 02 OS BUILD --------------------------------------------------------------

C:\>ver

Microsoft Windows [Version 10.0.26200.8655]

--- 03 ACTIVATION ------------------------------------------------------------

C:\>cscript //nologo %windir%\System32\slmgr.vbs /xpr
Windows(R), Enterprise edition:
    Volume activation will expire 1/9/2027 12:26:55 PM

C:\>cscript //nologo %windir%\System32\slmgr.vbs /dli
Name: Windows(R), Enterprise edition
Description: Windows(R) Operating System, VOLUME_KMSCLIENT channel
Partial Product Key: 2YT43
License Status: Licensed
Volume activation expiration: 255194 minute(s) (178 day(s))
Configured Activation Type: All

Most recent activation information:
Key Management Service client information
    KMS machine name from DNS: mun-kms01.corp.grandsablepaper.com:1688
    KMS machine IP address: 10.20.0.31
    Activation interval: 120 minutes
    Renewal interval: 10080 minutes

--- 04 IP CONFIGURATION ------------------------------------------------------

C:\>ipconfig /all

Windows IP Configuration

   Host Name . . . . . . . . . . . . . : MUN-FIN-W01
   Primary Dns Suffix  . . . . . . . . : corp.grandsablepaper.com
   Node Type . . . . . . . . . . . . . : Hybrid
   IP Routing Enabled. . . . . . . . . : No
   WINS Proxy Enabled. . . . . . . . . : No
   DNS Suffix Search List. . . . . . . : corp.grandsablepaper.com

Ethernet adapter Ethernet:

   Connection-specific DNS Suffix  . . : corp.grandsablepaper.com
   Description . . . . . . . . . . . . : Intel(R) Ethernet Connection (17) I219-LM
   Physical Address  . . . . . . . . . : A4-BB-6D-EC-84-2A
   DHCP Enabled. . . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . . : Yes
   IPv4 Address. . . . . . . . . . . . : 10.20.42.171(Preferred)
   Subnet Mask . . . . . . . . . . . . : 255.255.255.0
   Lease Obtained. . . . . . . . . . . : Thursday, July 16, 2026 6:19:36 AM
   Lease Expires . . . . . . . . . . . : Friday, July 24, 2026 6:19:36 AM
   Default Gateway . . . . . . . . . . : 10.20.42.1
   DHCP Server . . . . . . . . . . . . : 10.20.0.21
   DNS Servers . . . . . . . . . . . . : 10.20.0.11
                                        10.20.0.12
   NetBIOS over Tcpip. . . . . . . . . : Enabled

Wireless LAN adapter Wi-Fi:

   Media State . . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . . : 
   Description . . . . . . . . . . . . : Intel(R) Wi-Fi 6E AX211 160MHz
   Physical Address  . . . . . . . . . : F4-7B-09-74-00-14
   DHCP Enabled. . . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . . : Yes

--- 05 LINK ------------------------------------------------------------------

C:\>powershell -NoProfile -Command "Get-NetAdapter -Physical | Format-Table Name,Status,LinkSpeed,InterfaceDescription -AutoSize"

Name     Status       LinkSpeed InterfaceDescription
----     ------       --------- --------------------
Ethernet Up           1 Gbps    Intel(R) Ethernet Connection (17) I219-LM
Wi-Fi    Disconnected 0 bps     Intel(R) Wi-Fi 6E AX211 160MHz

--- 06 DOMAIN TRUST ----------------------------------------------------------

C:\>nltest /sc_verify:corp.grandsablepaper.com
Flags: b0 HAS_IP  HAS_TIMESERV 
Trusted DC Name \\MUN-DC01.corp.grandsablepaper.com 
Trusted DC Connection Status Status = 0 0x0 NERR_Success
Trust Verification Status = 0 0x0 NERR_Success
The command completed successfully

--- 07 TIME ------------------------------------------------------------------

C:\>w32tm /query /status
Leap Indicator: 0(no warning)
Stratum: 4 (secondary reference - syncd by (S)NTP)
Precision: -23 (119.209ns per tick)
Root Delay: 0.0393619s
Root Dispersion: 0.0311900s
ReferenceId: 0x0A14000B (source IP:  10.20.0.11)
Last Successful Sync Time: 7/16/2026 7:04:47 AM
Source: MUN-DC01.corp.grandsablepaper.com 
Poll Interval: 12 (4096s)

--- 08 BITLOCKER -------------------------------------------------------------

C:\>manage-bde -status C:
BitLocker Drive Encryption: Configuration Tool version 10.0.26100
Copyright (C) 2013 Microsoft Corporation. All rights reserved.

Volume C: [Windows]
[OS Volume]

    Size:                 237.23 GB
    BitLocker Version:    2.0
    Conversion Status:    Used Space Only Encrypted
    Percentage Encrypted: 100.0%
    Encryption Method:    XTS-AES 256
    Protection Status:    Protection On
    Lock Status:          Unlocked
    Identification Field: Unknown
    Key Protectors:       
        TPM
        Numerical Password

--- 09 SYSTEM FILES ----------------------------------------------------------

C:\>dism /online /cleanup-image /checkhealth

Deployment Image Servicing and Management tool
Version: 10.0.26100.5074

Image Version: 10.0.26200.8655

No component store corruption detected.
The operation completed successfully.

C:\>sfc /verifyonly

Beginning system scan.  This process will take some time.

Beginning verification phase of system scan.
Verification 100% complete.

Windows Resource Protection did not find any integrity violations.

--- 10 PROBLEM DEVICES -------------------------------------------------------

C:\>pnputil /enum-devices /problem
Microsoft PnP Utility

Instance ID:                PCI\VEN_8086&DEV_7AE8&SUBSYS_0C9B1028&REV_11\3&11583659&0&B0
Device Description:         PCI Simple Communications Controller
Class Name:                 Unknown
Class GUID:                 Unknown
Manufacturer Name:          Unknown
Status:                     Problem
Problem Code:               28 (0x1C) [CM_PROB_FAILED_INSTALL]

--- 11 SERVICES --------------------------------------------------------------

C:\>sc query CcmExec

SERVICE_NAME: CcmExec 
        TYPE               : 10  WIN32_OWN_PROCESS  
        STATE              : 4  RUNNING 
                                (STOPPABLE, NOT_PAUSABLE, ACCEPTS_PRESHUTDOWN)
        WIN32_EXIT_CODE    : 0  (0x0)
        SERVICE_EXIT_CODE  : 0  (0x0)
        CHECKPOINT         : 0x0
        WAIT_HINT          : 0x0

C:\>sc query Sense

SERVICE_NAME: Sense 
        TYPE               : 10  WIN32_OWN_PROCESS  
        STATE              : 4  RUNNING 
                                (NOT_STOPPABLE, NOT_PAUSABLE, ACCEPTS_PRESHUTDOWN)
        WIN32_EXIT_CODE    : 0  (0x0)
        SERVICE_EXIT_CODE  : 0  (0x0)
        CHECKPOINT         : 0x0
        WAIT_HINT          : 0x0

C:\>sc query WinDefend

SERVICE_NAME: WinDefend 
        TYPE               : 10  WIN32_OWN_PROCESS  
        STATE              : 4  RUNNING 
                                (NOT_STOPPABLE, NOT_PAUSABLE, ACCEPTS_PRESHUTDOWN)
        WIN32_EXIT_CODE    : 0  (0x0)
        SERVICE_EXIT_CODE  : 0  (0x0)
        CHECKPOINT         : 0x0
        WAIT_HINT          : 0x0

C:\>sc query Spooler

SERVICE_NAME: Spooler 
        TYPE               : 110  WIN32_OWN_PROCESS  (interactive)
        STATE              : 4  RUNNING 
                                (STOPPABLE, NOT_PAUSABLE, IGNORES_SHUTDOWN)
        WIN32_EXIT_CODE    : 0  (0x0)
        SERVICE_EXIT_CODE  : 0  (0x0)
        CHECKPOINT         : 0x0
        WAIT_HINT          : 0x0

--- 12 GROUP POLICY ----------------------------------------------------------

C:\>gpresult /r /scope computer

Microsoft (R) Windows (R) Operating System Group Policy Result tool v2.0
© Microsoft Corporation. All rights reserved.

Created on 7/16/2026 at 7:16:32 AM

RSOP data for  on MUN-FIN-W01 : Logging Mode
--------------------------------------------

OS Configuration:            Member Workstation
OS Version:                  10.0.26200
Site Name:                   Munising
Roaming Profile:             
Local Profile:               
Connected over a slow link?: No

COMPUTER SETTINGS
------------------
    CN=MUN-FIN-W01,OU=Finishing,OU=Workstations,DC=corp,DC=grandsablepaper,DC=com
    Last time Group Policy was applied: 7/16/2026 at 6:35:09 AM
    Group Policy was applied from:      MUN-DC01.corp.grandsablepaper.com
    Group Policy slow link threshold:   500 kbps
    Domain Name:                        GSP
    Domain Type:                        Windows 2008 or later

    Applied Group Policy Objects
    -----------------------------
        GSP-Shared-Lockdown
        GSP-WS-Baseline
        GSP-WS-BitLocker
        GSP-WS-Defender
        GSP-WS-WindowsUpdate
        Default Domain Policy

    The following GPOs were not applied because they were filtered out
    -------------------------------------------------------------------
        Local Group Policy
            Filtering:  Not Applied (Empty)

--- 13 PRINTERS --------------------------------------------------------------

C:\>powershell -NoProfile -Command "Get-Printer | Format-Table Name,Type,DriverName,PrinterStatus -AutoSize"

Name                   Type       DriverName                  PrinterStatus
----                   ----       ----------                  -------------
\\mun-prt01\FIN-LJ01   Connection HP Universal Printing PCL 6        Normal
Microsoft Print to PDF Local      Microsoft Print To PDF             Normal

--- 14 SOFTWARE --------------------------------------------------------------

C:\>powershell -NoProfile -Command "Get-ItemProperty HKLM:\Software\Microsoft\Windows\CurrentVersion\Uninstall\*,HKLM:\Software\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall\* | Where-Object DisplayName | Sort-Object DisplayName | Format-Table DisplayName,DisplayVersion -AutoSize"

DisplayName                                                        DisplayVersion
-----------                                                        --------------
Adobe Acrobat (64-bit)                                             26.001.20151
Configuration Manager Client                                       5.00.9141.1011
Dell Command | Update                                              5.5.0
Microsoft 365 Apps for enterprise - en-us                          16.0.19822.20214
Microsoft Edge                                                     150.0.3921.58
Microsoft Visual C++ 2015-2022 Redistributable (x64) - 14.44.35211 14.44.35211.0
Microsoft Visual C++ 2015-2022 Redistributable (x86) - 14.44.35211 14.44.35211.0
RollTrack Client                                                   6.4.2

--- 15 ROLLTRACK CONNECTION --------------------------------------------------

C:\>powershell -NoProfile -Command "Test-NetConnection mun-rolltrk01 -Port 8443"

ComputerName     : mun-rolltrk01
RemoteAddress    : 10.20.0.45
RemotePort       : 8443
InterfaceAlias   : Ethernet
SourceAddress    : 10.20.42.171
TcpTestSucceeded : True

--- 16 DISK ------------------------------------------------------------------

C:\>powershell -NoProfile -Command "Get-Volume C | Format-Table DriveLetter,FileSystemLabel,FileSystem,HealthStatus,SizeRemaining,Size -AutoSize"

DriveLetter FileSystemLabel FileSystem HealthStatus SizeRemaining      Size
----------- --------------- ---------- ------------ -------------      ----
          C Windows         NTFS       Healthy           181.1 GB 237.23 GB

C:\>dir C:\ /AD /B
inetpub
Dell
PerfLogs
Program Files
Program Files (x86)
Users
Windows

--- END MUN-FIN-W01 Thu 07/16/2026  7:16:37 ----------------------------------


==============================================================================
verify.cmd v2.3   MUN-FIN-W02   Thu 07/16/2026  7:30:51   GSP\adm-progers
==============================================================================

--- 01 NAME AND DOMAIN -------------------------------------------------------

C:\>hostname
MUN-FIN-W02

C:\>systeminfo | findstr /B /C:"Host Name" /C:"OS Name" /C:"OS Version" /C:"System Model" /C:"Total Physical" /C:"Domain"
Host Name:                     MUN-FIN-W02
OS Name:                       Microsoft Windows 11 Enterprise
OS Version:                    10.0.26200 N/A Build 26200
System Model:                  OptiPlex Micro 7020
Total Physical Memory:         16,069 MB
Domain:                        corp.grandsablepaper.com

--- 02 OS BUILD --------------------------------------------------------------

C:\>ver

Microsoft Windows [Version 10.0.26200.8655]

--- 03 ACTIVATION ------------------------------------------------------------

C:\>cscript //nologo %windir%\System32\slmgr.vbs /xpr
Windows(R), Enterprise edition:
    Volume activation will expire 1/10/2027 1:42:21 PM

C:\>cscript //nologo %windir%\System32\slmgr.vbs /dli
Name: Windows(R), Enterprise edition
Description: Windows(R) Operating System, VOLUME_KMSCLIENT channel
Partial Product Key: 2YT43
License Status: Licensed
Volume activation expiration: 256691 minute(s) (179 day(s))
Configured Activation Type: All

Most recent activation information:
Key Management Service client information
    KMS machine name from DNS: mun-kms01.corp.grandsablepaper.com:1688
    KMS machine IP address: 10.20.0.31
    Activation interval: 120 minutes
    Renewal interval: 10080 minutes

--- 04 IP CONFIGURATION ------------------------------------------------------

C:\>ipconfig /all

Windows IP Configuration

   Host Name . . . . . . . . . . . . . : MUN-FIN-W02
   Primary Dns Suffix  . . . . . . . . : corp.grandsablepaper.com
   Node Type . . . . . . . . . . . . . : Hybrid
   IP Routing Enabled. . . . . . . . . : No
   WINS Proxy Enabled. . . . . . . . . : No
   DNS Suffix Search List. . . . . . . : corp.grandsablepaper.com

Ethernet adapter Ethernet:

   Connection-specific DNS Suffix  . . : corp.grandsablepaper.com
   Description . . . . . . . . . . . . : Intel(R) Ethernet Connection (17) I219-LM
   Physical Address  . . . . . . . . . : A4-BB-6D-C0-0C-75
   DHCP Enabled. . . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . . : Yes
   IPv4 Address. . . . . . . . . . . . : 10.20.90.57(Preferred)
   Subnet Mask . . . . . . . . . . . . : 255.255.255.0
   Lease Obtained. . . . . . . . . . . : Thursday, July 16, 2026 6:11:41 AM
   Lease Expires . . . . . . . . . . . : Thursday, July 16, 2026 2:11:41 PM
   Default Gateway . . . . . . . . . . : 10.20.90.1
   DHCP Server . . . . . . . . . . . . : 10.20.0.21
   DNS Servers . . . . . . . . . . . . : 10.20.0.11
                                        10.20.0.12
   NetBIOS over Tcpip. . . . . . . . . : Enabled

Wireless LAN adapter Wi-Fi:

   Media State . . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . . : 
   Description . . . . . . . . . . . . : Intel(R) Wi-Fi 6E AX211 160MHz
   Physical Address  . . . . . . . . . : F4-7B-09-DA-58-85
   DHCP Enabled. . . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . . : Yes

--- 05 LINK ------------------------------------------------------------------

C:\>powershell -NoProfile -Command "Get-NetAdapter -Physical | Format-Table Name,Status,LinkSpeed,InterfaceDescription -AutoSize"

Name     Status       LinkSpeed InterfaceDescription
----     ------       --------- --------------------
Ethernet Up           1 Gbps    Intel(R) Ethernet Connection (17) I219-LM
Wi-Fi    Disconnected 0 bps     Intel(R) Wi-Fi 6E AX211 160MHz

--- 06 DOMAIN TRUST ----------------------------------------------------------

C:\>nltest /sc_verify:corp.grandsablepaper.com
Flags: b0 HAS_IP  HAS_TIMESERV 
Trusted DC Name \\MUN-DC02.corp.grandsablepaper.com 
Trusted DC Connection Status Status = 0 0x0 NERR_Success
Trust Verification Status = 0 0x0 NERR_Success
The command completed successfully

--- 07 TIME ------------------------------------------------------------------

C:\>w32tm /query /status
Leap Indicator: 0(no warning)
Stratum: 4 (secondary reference - syncd by (S)NTP)
Precision: -23 (119.209ns per tick)
Root Delay: 0.0346962s
Root Dispersion: 0.0527595s
ReferenceId: 0x0A14000C (source IP:  10.20.0.12)
Last Successful Sync Time: 7/16/2026 7:05:52 AM
Source: MUN-DC02.corp.grandsablepaper.com 
Poll Interval: 12 (4096s)

--- 08 BITLOCKER -------------------------------------------------------------

C:\>manage-bde -status C:
BitLocker Drive Encryption: Configuration Tool version 10.0.26100
Copyright (C) 2013 Microsoft Corporation. All rights reserved.

Volume C: [Windows]
[OS Volume]

    Size:                 237.23 GB
    BitLocker Version:    2.0
    Conversion Status:    Used Space Only Encrypted
    Percentage Encrypted: 100.0%
    Encryption Method:    XTS-AES 256
    Protection Status:    Protection On
    Lock Status:          Unlocked
    Identification Field: Unknown
    Key Protectors:       
        TPM
        Numerical Password

--- 09 SYSTEM FILES ----------------------------------------------------------

C:\>dism /online /cleanup-image /checkhealth

Deployment Image Servicing and Management tool
Version: 10.0.26100.5074

Image Version: 10.0.26200.8655

No component store corruption detected.
The operation completed successfully.

C:\>sfc /verifyonly

Beginning system scan.  This process will take some time.

Beginning verification phase of system scan.
Verification 100% complete.

Windows Resource Protection did not find any integrity violations.

--- 10 PROBLEM DEVICES -------------------------------------------------------

C:\>pnputil /enum-devices /problem
Microsoft PnP Utility

No devices were found on the system.

--- 11 SERVICES --------------------------------------------------------------

C:\>sc query CcmExec

SERVICE_NAME: CcmExec 
        TYPE               : 10  WIN32_OWN_PROCESS  
        STATE              : 4  RUNNING 
                                (STOPPABLE, NOT_PAUSABLE, ACCEPTS_PRESHUTDOWN)
        WIN32_EXIT_CODE    : 0  (0x0)
        SERVICE_EXIT_CODE  : 0  (0x0)
        CHECKPOINT         : 0x0
        WAIT_HINT          : 0x0

C:\>sc query Sense

SERVICE_NAME: Sense 
        TYPE               : 10  WIN32_OWN_PROCESS  
        STATE              : 4  RUNNING 
                                (NOT_STOPPABLE, NOT_PAUSABLE, ACCEPTS_PRESHUTDOWN)
        WIN32_EXIT_CODE    : 0  (0x0)
        SERVICE_EXIT_CODE  : 0  (0x0)
        CHECKPOINT         : 0x0
        WAIT_HINT          : 0x0

C:\>sc query WinDefend

SERVICE_NAME: WinDefend 
        TYPE               : 10  WIN32_OWN_PROCESS  
        STATE              : 4  RUNNING 
                                (NOT_STOPPABLE, NOT_PAUSABLE, ACCEPTS_PRESHUTDOWN)
        WIN32_EXIT_CODE    : 0  (0x0)
        SERVICE_EXIT_CODE  : 0  (0x0)
        CHECKPOINT         : 0x0
        WAIT_HINT          : 0x0

C:\>sc query Spooler

SERVICE_NAME: Spooler 
        TYPE               : 110  WIN32_OWN_PROCESS  (interactive)
        STATE              : 4  RUNNING 
                                (STOPPABLE, NOT_PAUSABLE, IGNORES_SHUTDOWN)
        WIN32_EXIT_CODE    : 0  (0x0)
        SERVICE_EXIT_CODE  : 0  (0x0)
        CHECKPOINT         : 0x0
        WAIT_HINT          : 0x0

--- 12 GROUP POLICY ----------------------------------------------------------

C:\>gpresult /r /scope computer

Microsoft (R) Windows (R) Operating System Group Policy Result tool v2.0
© Microsoft Corporation. All rights reserved.

Created on 7/16/2026 at 7:35:11 AM

RSOP data for  on MUN-FIN-W02 : Logging Mode
--------------------------------------------

OS Configuration:            Member Workstation
OS Version:                  10.0.26200
Site Name:                   Munising
Roaming Profile:             
Local Profile:               
Connected over a slow link?: No

COMPUTER SETTINGS
------------------
    CN=MUN-FIN-W02,OU=Finishing,OU=Workstations,DC=corp,DC=grandsablepaper,DC=com
    Last time Group Policy was applied: 7/16/2026 at 6:00:09 AM
    Group Policy was applied from:      MUN-DC02.corp.grandsablepaper.com
    Group Policy slow link threshold:   500 kbps
    Domain Name:                        GSP
    Domain Type:                        Windows 2008 or later

    Applied Group Policy Objects
    -----------------------------
        GSP-Shared-Lockdown
        GSP-WS-Baseline
        GSP-WS-BitLocker
        GSP-WS-Defender
        GSP-WS-WindowsUpdate
        Default Domain Policy

    The following GPOs were not applied because they were filtered out
    -------------------------------------------------------------------
        Local Group Policy
            Filtering:  Not Applied (Empty)

--- 13 PRINTERS --------------------------------------------------------------

C:\>powershell -NoProfile -Command "Get-Printer | Format-Table Name,Type,DriverName,PrinterStatus -AutoSize"

Name                   Type       DriverName                  PrinterStatus
----                   ----       ----------                  -------------
\\mun-prt01\FIN-LJ01   Connection HP Universal Printing PCL 6        Normal
Microsoft Print to PDF Local      Microsoft Print To PDF             Normal

--- 14 SOFTWARE --------------------------------------------------------------

C:\>powershell -NoProfile -Command "Get-ItemProperty HKLM:\Software\Microsoft\Windows\CurrentVersion\Uninstall\*,HKLM:\Software\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall\* | Where-Object DisplayName | Sort-Object DisplayName | Format-Table DisplayName,DisplayVersion -AutoSize"

DisplayName                                                        DisplayVersion
-----------                                                        --------------
Adobe Acrobat (64-bit)                                             26.001.20151
Configuration Manager Client                                       5.00.9141.1011
Dell Command | Update                                              5.5.0
Microsoft 365 Apps for enterprise - en-us                          16.0.19822.20214
Microsoft Edge                                                     150.0.3921.58
Microsoft Visual C++ 2015-2022 Redistributable (x64) - 14.44.35211 14.44.35211.0
Microsoft Visual C++ 2015-2022 Redistributable (x86) - 14.44.35211 14.44.35211.0
RollTrack Client                                                   6.4.2

--- 15 ROLLTRACK CONNECTION --------------------------------------------------

C:\>powershell -NoProfile -Command "Test-NetConnection mun-rolltrk01 -Port 8443"
WARNING: TCP connect to (10.20.0.45 : 8443) failed
WARNING: Ping to 10.20.0.45 failed with status: TimedOut

ComputerName           : mun-rolltrk01
RemoteAddress          : 10.20.0.45
RemotePort             : 8443
InterfaceAlias         : Ethernet
SourceAddress          : 10.20.90.57
PingSucceeded          : False
PingReplyDetails (RTT) : 0 ms
TcpTestSucceeded       : False

--- 16 DISK ------------------------------------------------------------------

C:\>powershell -NoProfile -Command "Get-Volume C | Format-Table DriveLetter,FileSystemLabel,FileSystem,HealthStatus,SizeRemaining,Size -AutoSize"

DriveLetter FileSystemLabel FileSystem HealthStatus SizeRemaining      Size
----------- --------------- ---------- ------------ -------------      ----
          C Windows         NTFS       Healthy           152.5 GB 237.23 GB

C:\>dir C:\ /AD /B
inetpub
Dell
PerfLogs
Program Files
Program Files (x86)
Users
Windows

--- END MUN-FIN-W02 Thu 07/16/2026  7:35:16 ----------------------------------


==============================================================================
verify.cmd v2.3   MUN-FIN-W03   Thu 07/16/2026  7:46:24   GSP\adm-progers
==============================================================================

--- 01 NAME AND DOMAIN -------------------------------------------------------

C:\>hostname
MUN-FIN-W03

C:\>systeminfo | findstr /B /C:"Host Name" /C:"OS Name" /C:"OS Version" /C:"System Model" /C:"Total Physical" /C:"Domain"
Host Name:                     MUN-FIN-W03
OS Name:                       Microsoft Windows 11 Enterprise
OS Version:                    10.0.26200 N/A Build 26200
System Model:                  OptiPlex Micro 7020
Total Physical Memory:         16,069 MB
Domain:                        corp.grandsablepaper.com

--- 02 OS BUILD --------------------------------------------------------------

C:\>ver

Microsoft Windows [Version 10.0.26200.8655]

--- 03 ACTIVATION ------------------------------------------------------------

C:\>cscript //nologo %windir%\System32\slmgr.vbs /xpr
Windows(R), Enterprise edition:
    Volume activation will expire 1/9/2027 10:30:54 AM

C:\>cscript //nologo %windir%\System32\slmgr.vbs /dli
Name: Windows(R), Enterprise edition
Description: Windows(R) Operating System, VOLUME_KMSCLIENT channel
Partial Product Key: 2YT43
License Status: Licensed
Volume activation expiration: 255044 minute(s) (178 day(s))
Configured Activation Type: All

Most recent activation information:
Key Management Service client information
    KMS machine name from DNS: mun-kms01.corp.grandsablepaper.com:1688
    KMS machine IP address: 10.20.0.31
    Activation interval: 120 minutes
    Renewal interval: 10080 minutes

--- 04 IP CONFIGURATION ------------------------------------------------------

C:\>ipconfig /all

Windows IP Configuration

   Host Name . . . . . . . . . . . . . : MUN-FIN-W03
   Primary Dns Suffix  . . . . . . . . : corp.grandsablepaper.com
   Node Type . . . . . . . . . . . . . : Hybrid
   IP Routing Enabled. . . . . . . . . : No
   WINS Proxy Enabled. . . . . . . . . : No
   DNS Suffix Search List. . . . . . . : corp.grandsablepaper.com

Ethernet adapter Ethernet:

   Connection-specific DNS Suffix  . . : corp.grandsablepaper.com
   Description . . . . . . . . . . . . : Intel(R) Ethernet Connection (17) I219-LM
   Physical Address  . . . . . . . . . : A4-BB-6D-7B-8C-A3
   DHCP Enabled. . . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . . : Yes
   IPv4 Address. . . . . . . . . . . . : 10.20.42.153(Preferred)
   Subnet Mask . . . . . . . . . . . . : 255.255.255.0
   Lease Obtained. . . . . . . . . . . : Thursday, July 16, 2026 6:05:09 AM
   Lease Expires . . . . . . . . . . . : Friday, July 24, 2026 6:05:09 AM
   Default Gateway . . . . . . . . . . : 10.20.42.1
   DHCP Server . . . . . . . . . . . . : 10.20.0.21
   DNS Servers . . . . . . . . . . . . : 10.20.0.11
                                        10.20.0.12
   NetBIOS over Tcpip. . . . . . . . . : Enabled

Wireless LAN adapter Wi-Fi:

   Media State . . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . . : 
   Description . . . . . . . . . . . . : Intel(R) Wi-Fi 6E AX211 160MHz
   Physical Address  . . . . . . . . . : F4-7B-09-3D-14-4F
   DHCP Enabled. . . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . . : Yes

--- 05 LINK ------------------------------------------------------------------

C:\>powershell -NoProfile -Command "Get-NetAdapter -Physical | Format-Table Name,Status,LinkSpeed,InterfaceDescription -AutoSize"

Name     Status       LinkSpeed InterfaceDescription
----     ------       --------- --------------------
Ethernet Up           1 Gbps    Intel(R) Ethernet Connection (17) I219-LM
Wi-Fi    Disconnected 0 bps     Intel(R) Wi-Fi 6E AX211 160MHz

--- 06 DOMAIN TRUST ----------------------------------------------------------

C:\>nltest /sc_verify:corp.grandsablepaper.com
Flags: b0 HAS_IP  HAS_TIMESERV 
Trusted DC Name \\MUN-DC01.corp.grandsablepaper.com 
Trusted DC Connection Status Status = 0 0x0 NERR_Success
Trust Verification Status = 0 0x0 NERR_Success
The command completed successfully

--- 07 TIME ------------------------------------------------------------------

C:\>w32tm /query /status
Leap Indicator: 0(no warning)
Stratum: 4 (secondary reference - syncd by (S)NTP)
Precision: -23 (119.209ns per tick)
Root Delay: 0.0319208s
Root Dispersion: 0.0475221s
ReferenceId: 0x0A14000B (source IP:  10.20.0.11)
Last Successful Sync Time: 7/16/2026 7:38:32 AM
Source: MUN-DC01.corp.grandsablepaper.com 
Poll Interval: 12 (4096s)

--- 08 BITLOCKER -------------------------------------------------------------

C:\>manage-bde -status C:
BitLocker Drive Encryption: Configuration Tool version 10.0.26100
Copyright (C) 2013 Microsoft Corporation. All rights reserved.

Volume C: [Windows]
[OS Volume]

    Size:                 237.23 GB
    BitLocker Version:    2.0
    Conversion Status:    Used Space Only Encrypted
    Percentage Encrypted: 100.0%
    Encryption Method:    XTS-AES 256
    Protection Status:    Protection On
    Lock Status:          Unlocked
    Identification Field: Unknown
    Key Protectors:       
        TPM
        Numerical Password

--- 09 SYSTEM FILES ----------------------------------------------------------

C:\>dism /online /cleanup-image /checkhealth

Deployment Image Servicing and Management tool
Version: 10.0.26100.5074

Image Version: 10.0.26200.8655

No component store corruption detected.
The operation completed successfully.

C:\>sfc /verifyonly

Beginning system scan.  This process will take some time.

Beginning verification phase of system scan.
Verification 100% complete.

Windows Resource Protection did not find any integrity violations.

--- 10 PROBLEM DEVICES -------------------------------------------------------

C:\>pnputil /enum-devices /problem
Microsoft PnP Utility

No devices were found on the system.

--- 11 SERVICES --------------------------------------------------------------

C:\>sc query CcmExec

SERVICE_NAME: CcmExec 
        TYPE               : 10  WIN32_OWN_PROCESS  
        STATE              : 4  RUNNING 
                                (STOPPABLE, NOT_PAUSABLE, ACCEPTS_PRESHUTDOWN)
        WIN32_EXIT_CODE    : 0  (0x0)
        SERVICE_EXIT_CODE  : 0  (0x0)
        CHECKPOINT         : 0x0
        WAIT_HINT          : 0x0

C:\>sc query Sense

SERVICE_NAME: Sense 
        TYPE               : 10  WIN32_OWN_PROCESS  
        STATE              : 4  RUNNING 
                                (NOT_STOPPABLE, NOT_PAUSABLE, ACCEPTS_PRESHUTDOWN)
        WIN32_EXIT_CODE    : 0  (0x0)
        SERVICE_EXIT_CODE  : 0  (0x0)
        CHECKPOINT         : 0x0
        WAIT_HINT          : 0x0

C:\>sc query WinDefend

SERVICE_NAME: WinDefend 
        TYPE               : 10  WIN32_OWN_PROCESS  
        STATE              : 4  RUNNING 
                                (NOT_STOPPABLE, NOT_PAUSABLE, ACCEPTS_PRESHUTDOWN)
        WIN32_EXIT_CODE    : 0  (0x0)
        SERVICE_EXIT_CODE  : 0  (0x0)
        CHECKPOINT         : 0x0
        WAIT_HINT          : 0x0

C:\>sc query Spooler

SERVICE_NAME: Spooler 
        TYPE               : 110  WIN32_OWN_PROCESS  (interactive)
        STATE              : 4  RUNNING 
                                (STOPPABLE, NOT_PAUSABLE, IGNORES_SHUTDOWN)
        WIN32_EXIT_CODE    : 0  (0x0)
        SERVICE_EXIT_CODE  : 0  (0x0)
        CHECKPOINT         : 0x0
        WAIT_HINT          : 0x0

--- 12 GROUP POLICY ----------------------------------------------------------

C:\>gpresult /r /scope computer

Microsoft (R) Windows (R) Operating System Group Policy Result tool v2.0
© Microsoft Corporation. All rights reserved.

Created on 7/16/2026 at 7:49:46 AM

RSOP data for  on MUN-FIN-W03 : Logging Mode
--------------------------------------------

OS Configuration:            Member Workstation
OS Version:                  10.0.26200
Site Name:                   Munising
Roaming Profile:             
Local Profile:               
Connected over a slow link?: No

COMPUTER SETTINGS
------------------
    CN=MUN-FIN-W03,OU=Finishing,OU=Workstations,DC=corp,DC=grandsablepaper,DC=com
    Last time Group Policy was applied: 7/16/2026 at 6:40:09 AM
    Group Policy was applied from:      MUN-DC01.corp.grandsablepaper.com
    Group Policy slow link threshold:   500 kbps
    Domain Name:                        GSP
    Domain Type:                        Windows 2008 or later

    Applied Group Policy Objects
    -----------------------------
        GSP-Shared-Lockdown
        GSP-WS-Baseline
        GSP-WS-BitLocker
        GSP-WS-Defender
        GSP-WS-WindowsUpdate
        Default Domain Policy

    The following GPOs were not applied because they were filtered out
    -------------------------------------------------------------------
        Local Group Policy
            Filtering:  Not Applied (Empty)

--- 13 PRINTERS --------------------------------------------------------------

C:\>powershell -NoProfile -Command "Get-Printer | Format-Table Name,Type,DriverName,PrinterStatus -AutoSize"

Name                   Type       DriverName                  PrinterStatus
----                   ----       ----------                  -------------
\\mun-prt01\FIN-LJ01   Connection HP Universal Printing PCL 6        Normal
\\mun-prt01\FIN-LBL01  Connection ZDesigner ZT411-203dpi ZPL         Normal
Microsoft Print to PDF Local      Microsoft Print To PDF             Normal

--- 14 SOFTWARE --------------------------------------------------------------

C:\>powershell -NoProfile -Command "Get-ItemProperty HKLM:\Software\Microsoft\Windows\CurrentVersion\Uninstall\*,HKLM:\Software\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall\* | Where-Object DisplayName | Sort-Object DisplayName | Format-Table DisplayName,DisplayVersion -AutoSize"

DisplayName                                                        DisplayVersion
-----------                                                        --------------
Adobe Acrobat (64-bit)                                             26.001.20151
Configuration Manager Client                                       5.00.9141.1011
Dell Command | Update                                              5.5.0
Microsoft 365 Apps for enterprise - en-us                          16.0.19822.20214
Microsoft Edge                                                     150.0.3921.58
Microsoft Visual C++ 2015-2022 Redistributable (x64) - 14.44.35211 14.44.35211.0
Microsoft Visual C++ 2015-2022 Redistributable (x86) - 14.44.35211 14.44.35211.0
RollTrack Client                                                   6.4.2
Zebra 123Scan                                                      6.00.0031

--- 15 ROLLTRACK CONNECTION --------------------------------------------------

C:\>powershell -NoProfile -Command "Test-NetConnection mun-rolltrk01 -Port 8443"

ComputerName     : mun-rolltrk01
RemoteAddress    : 10.20.0.45
RemotePort       : 8443
InterfaceAlias   : Ethernet
SourceAddress    : 10.20.42.153
TcpTestSucceeded : True

--- 16 DISK ------------------------------------------------------------------

C:\>powershell -NoProfile -Command "Get-Volume C | Format-Table DriveLetter,FileSystemLabel,FileSystem,HealthStatus,SizeRemaining,Size -AutoSize"

DriveLetter FileSystemLabel FileSystem HealthStatus SizeRemaining      Size
----------- --------------- ---------- ------------ -------------      ----
          C Windows         NTFS       Healthy           156.4 GB 237.23 GB

C:\>dir C:\ /AD /B
inetpub
Dell
PerfLogs
Program Files
Program Files (x86)
Users
Windows

--- END MUN-FIN-W03 Thu 07/16/2026  7:49:51 ----------------------------------


==============================================================================
verify.cmd v2.3   MUN-FIN-W04   Thu 07/16/2026  7:56:07   GSP\adm-progers
==============================================================================

--- 01 NAME AND DOMAIN -------------------------------------------------------

C:\>hostname
MUN-FIN-W04

C:\>systeminfo | findstr /B /C:"Host Name" /C:"OS Name" /C:"OS Version" /C:"System Model" /C:"Total Physical" /C:"Domain"
Host Name:                     MUN-FIN-W04
OS Name:                       Microsoft Windows 11 Enterprise
OS Version:                    10.0.26200 N/A Build 26200
System Model:                  OptiPlex Micro 7020
Total Physical Memory:         16,069 MB
Domain:                        corp.grandsablepaper.com

--- 02 OS BUILD --------------------------------------------------------------

C:\>ver

Microsoft Windows [Version 10.0.26200.8655]

--- 03 ACTIVATION ------------------------------------------------------------

C:\>cscript //nologo %windir%\System32\slmgr.vbs /xpr
Windows(R), Enterprise edition:
    Volume activation will expire 1/10/2027 1:36:29 PM

C:\>cscript //nologo %windir%\System32\slmgr.vbs /dli
Name: Windows(R), Enterprise edition
Description: Windows(R) Operating System, VOLUME_KMSCLIENT channel
Partial Product Key: 2YT43
License Status: Licensed
Volume activation expiration: 256660 minute(s) (179 day(s))
Configured Activation Type: All

Most recent activation information:
Key Management Service client information
    KMS machine name from DNS: mun-kms01.corp.grandsablepaper.com:1688
    KMS machine IP address: 10.20.0.31
    Activation interval: 120 minutes
    Renewal interval: 10080 minutes

--- 04 IP CONFIGURATION ------------------------------------------------------

C:\>ipconfig /all

Windows IP Configuration

   Host Name . . . . . . . . . . . . . : MUN-FIN-W04
   Primary Dns Suffix  . . . . . . . . : corp.grandsablepaper.com
   Node Type . . . . . . . . . . . . . : Hybrid
   IP Routing Enabled. . . . . . . . . : No
   WINS Proxy Enabled. . . . . . . . . : No
   DNS Suffix Search List. . . . . . . : corp.grandsablepaper.com

Ethernet adapter Ethernet:

   Connection-specific DNS Suffix  . . : corp.grandsablepaper.com
   Description . . . . . . . . . . . . : Intel(R) Ethernet Connection (17) I219-LM
   Physical Address  . . . . . . . . . : A4-BB-6D-4C-5D-BB
   DHCP Enabled. . . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . . : Yes
   IPv4 Address. . . . . . . . . . . . : 10.20.42.164(Preferred)
   Subnet Mask . . . . . . . . . . . . : 255.255.255.0
   Lease Obtained. . . . . . . . . . . : Thursday, July 16, 2026 6:05:46 AM
   Lease Expires . . . . . . . . . . . : Friday, July 24, 2026 6:05:46 AM
   Default Gateway . . . . . . . . . . : 10.20.42.1
   DHCP Server . . . . . . . . . . . . : 10.20.0.21
   DNS Servers . . . . . . . . . . . . : 10.20.0.11
                                        10.20.0.12
   NetBIOS over Tcpip. . . . . . . . . : Enabled

Wireless LAN adapter Wi-Fi:

   Media State . . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . . : 
   Description . . . . . . . . . . . . : Intel(R) Wi-Fi 6E AX211 160MHz
   Physical Address  . . . . . . . . . : F4-7B-09-49-A7-50
   DHCP Enabled. . . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . . : Yes

--- 05 LINK ------------------------------------------------------------------

C:\>powershell -NoProfile -Command "Get-NetAdapter -Physical | Format-Table Name,Status,LinkSpeed,InterfaceDescription -AutoSize"

Name     Status       LinkSpeed InterfaceDescription
----     ------       --------- --------------------

… (the rest is in the original file)
```

## verify\_MNT.txt

[Open the file](inputs/verify_MNT.txt) · text, 100 KB

```
==============================================================================
verify.cmd v2.3   MUN-MNT-W01   Wed 07/15/2026  7:20:11   GSP\adm-progers
==============================================================================

--- 01 NAME AND DOMAIN -------------------------------------------------------

C:\>hostname
MUN-MNT-W01

C:\>systeminfo | findstr /B /C:"Host Name" /C:"OS Name" /C:"OS Version" /C:"System Model" /C:"Total Physical" /C:"Domain"
Host Name:                     MUN-MNT-W01
OS Name:                       Microsoft Windows 11 Enterprise
OS Version:                    10.0.26200 N/A Build 26200
System Model:                  OptiPlex Micro 7020
Total Physical Memory:         16,069 MB
Domain:                        corp.grandsablepaper.com

--- 02 OS BUILD --------------------------------------------------------------

C:\>ver

Microsoft Windows [Version 10.0.26200.8655]

--- 03 ACTIVATION ------------------------------------------------------------

C:\>cscript //nologo %windir%\System32\slmgr.vbs /xpr
Windows(R), Enterprise edition:
    Volume activation will expire 1/9/2027 3:26:01 PM

C:\>cscript //nologo %windir%\System32\slmgr.vbs /dli
Name: Windows(R), Enterprise edition
Description: Windows(R) Operating System, VOLUME_KMSCLIENT channel
Partial Product Key: 2YT43
License Status: Licensed
Volume activation expiration: 256805 minute(s) (179 day(s))
Configured Activation Type: All

Most recent activation information:
Key Management Service client information
    KMS machine name from DNS: mun-kms01.corp.grandsablepaper.com:1688
    KMS machine IP address: 10.20.0.31
    Activation interval: 120 minutes
    Renewal interval: 10080 minutes

--- 04 IP CONFIGURATION ------------------------------------------------------

C:\>ipconfig /all

Windows IP Configuration

   Host Name . . . . . . . . . . . . . : MUN-MNT-W01
   Primary Dns Suffix  . . . . . . . . : corp.grandsablepaper.com
   Node Type . . . . . . . . . . . . . : Hybrid
   IP Routing Enabled. . . . . . . . . : No
   WINS Proxy Enabled. . . . . . . . . : No
   DNS Suffix Search List. . . . . . . : corp.grandsablepaper.com

Ethernet adapter Ethernet:

   Connection-specific DNS Suffix  . . : corp.grandsablepaper.com
   Description . . . . . . . . . . . . : Intel(R) Ethernet Connection (17) I219-LM
   Physical Address  . . . . . . . . . : A4-BB-6D-22-E9-D6
   DHCP Enabled. . . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . . : Yes
   IPv4 Address. . . . . . . . . . . . : 10.20.43.111(Preferred)
   Subnet Mask . . . . . . . . . . . . : 255.255.255.0
   Lease Obtained. . . . . . . . . . . : Wednesday, July 15, 2026 6:11:11 AM
   Lease Expires . . . . . . . . . . . : Thursday, July 23, 2026 6:11:11 AM
   Default Gateway . . . . . . . . . . : 10.20.43.1
   DHCP Server . . . . . . . . . . . . : 10.20.0.21
   DNS Servers . . . . . . . . . . . . : 10.20.0.11
                                        10.20.0.12
   NetBIOS over Tcpip. . . . . . . . . : Enabled

Wireless LAN adapter Wi-Fi:

   Media State . . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . . : 
   Description . . . . . . . . . . . . : Intel(R) Wi-Fi 6E AX211 160MHz
   Physical Address  . . . . . . . . . : F4-7B-09-6B-4F-70
   DHCP Enabled. . . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . . : Yes

--- 05 LINK ------------------------------------------------------------------

C:\>powershell -NoProfile -Command "Get-NetAdapter -Physical | Format-Table Name,Status,LinkSpeed,InterfaceDescription -AutoSize"

Name     Status       LinkSpeed InterfaceDescription
----     ------       --------- --------------------
Ethernet Up           1 Gbps    Intel(R) Ethernet Connection (17) I219-LM
Wi-Fi    Disconnected 0 bps     Intel(R) Wi-Fi 6E AX211 160MHz

--- 06 DOMAIN TRUST ----------------------------------------------------------

C:\>nltest /sc_verify:corp.grandsablepaper.com
Flags: b0 HAS_IP  HAS_TIMESERV 
Trusted DC Name \\MUN-DC01.corp.grandsablepaper.com 
Trusted DC Connection Status Status = 0 0x0 NERR_Success
Trust Verification Status = 0 0x0 NERR_Success
The command completed successfully

--- 07 TIME ------------------------------------------------------------------

C:\>w32tm /query /status
Leap Indicator: 0(no warning)
Stratum: 4 (secondary reference - syncd by (S)NTP)
Precision: -23 (119.209ns per tick)
Root Delay: 0.0294532s
Root Dispersion: 0.0343922s
ReferenceId: 0x0A14000B (source IP:  10.20.0.11)
Last Successful Sync Time: 7/15/2026 6:34:18 AM
Source: MUN-DC01.corp.grandsablepaper.com 
Poll Interval: 12 (4096s)

--- 08 BITLOCKER -------------------------------------------------------------

C:\>manage-bde -status C:
BitLocker Drive Encryption: Configuration Tool version 10.0.26100
Copyright (C) 2013 Microsoft Corporation. All rights reserved.

Volume C: [Windows]
[OS Volume]

    Size:                 237.23 GB
    BitLocker Version:    2.0
    Conversion Status:    Used Space Only Encrypted
    Percentage Encrypted: 100.0%
    Encryption Method:    XTS-AES 256
    Protection Status:    Protection On
    Lock Status:          Unlocked
    Identification Field: Unknown
    Key Protectors:       
        TPM
        Numerical Password

--- 09 SYSTEM FILES ----------------------------------------------------------

C:\>dism /online /cleanup-image /checkhealth

Deployment Image Servicing and Management tool
Version: 10.0.26100.5074

Image Version: 10.0.26200.8655

The component store is repairable.
The operation completed successfully.

C:\>sfc /verifyonly

Beginning system scan.  This process will take some time.

Beginning verification phase of system scan.
Verification 100% complete.

Windows Resource Protection found integrity violations. For online repairs, details are
included in the CBS log file located at windir\Logs\CBS\CBS.log. For example
C:\Windows\Logs\CBS\CBS.log. For offline repairs, details are included in the log file
provided by the /OFFLOGFILE flag.

--- 10 PROBLEM DEVICES -------------------------------------------------------

C:\>pnputil /enum-devices /problem
Microsoft PnP Utility

No devices were found on the system.

--- 11 SERVICES --------------------------------------------------------------

C:\>sc query CcmExec

SERVICE_NAME: CcmExec 
        TYPE               : 10  WIN32_OWN_PROCESS  
        STATE              : 4  RUNNING 
                                (STOPPABLE, NOT_PAUSABLE, ACCEPTS_PRESHUTDOWN)
        WIN32_EXIT_CODE    : 0  (0x0)
        SERVICE_EXIT_CODE  : 0  (0x0)
        CHECKPOINT         : 0x0
        WAIT_HINT          : 0x0

C:\>sc query Sense

SERVICE_NAME: Sense 
        TYPE               : 10  WIN32_OWN_PROCESS  
        STATE              : 4  RUNNING 
                                (NOT_STOPPABLE, NOT_PAUSABLE, ACCEPTS_PRESHUTDOWN)
        WIN32_EXIT_CODE    : 0  (0x0)
        SERVICE_EXIT_CODE  : 0  (0x0)
        CHECKPOINT         : 0x0
        WAIT_HINT          : 0x0

C:\>sc query WinDefend

SERVICE_NAME: WinDefend 
        TYPE               : 10  WIN32_OWN_PROCESS  
        STATE              : 4  RUNNING 
                                (NOT_STOPPABLE, NOT_PAUSABLE, ACCEPTS_PRESHUTDOWN)
        WIN32_EXIT_CODE    : 0  (0x0)
        SERVICE_EXIT_CODE  : 0  (0x0)
        CHECKPOINT         : 0x0
        WAIT_HINT          : 0x0

C:\>sc query Spooler

SERVICE_NAME: Spooler 
        TYPE               : 110  WIN32_OWN_PROCESS  (interactive)
        STATE              : 4  RUNNING 
                                (STOPPABLE, NOT_PAUSABLE, IGNORES_SHUTDOWN)
        WIN32_EXIT_CODE    : 0  (0x0)
        SERVICE_EXIT_CODE  : 0  (0x0)
        CHECKPOINT         : 0x0
        WAIT_HINT          : 0x0

--- 12 GROUP POLICY ----------------------------------------------------------

C:\>gpresult /r /scope computer

Microsoft (R) Windows (R) Operating System Group Policy Result tool v2.0
© Microsoft Corporation. All rights reserved.

Created on 7/15/2026 at 7:23:55 AM

RSOP data for  on MUN-MNT-W01 : Logging Mode
--------------------------------------------

OS Configuration:            Member Workstation
OS Version:                  10.0.26200
Site Name:                   Munising
Roaming Profile:             
Local Profile:               
Connected over a slow link?: No

COMPUTER SETTINGS
------------------
    CN=MUN-MNT-W01,OU=Maintenance,OU=Workstations,DC=corp,DC=grandsablepaper,DC=com
    Last time Group Policy was applied: 7/15/2026 at 6:34:57 AM
    Group Policy was applied from:      MUN-DC01.corp.grandsablepaper.com
    Group Policy slow link threshold:   500 kbps
    Domain Name:                        GSP
    Domain Type:                        Windows 2008 or later

    Applied Group Policy Objects
    -----------------------------
        GSP-MNT-Apps
        GSP-WS-Baseline
        GSP-WS-BitLocker
        GSP-WS-Defender
        GSP-WS-WindowsUpdate
        Default Domain Policy

    The following GPOs were not applied because they were filtered out
    -------------------------------------------------------------------
        Local Group Policy
            Filtering:  Not Applied (Empty)

--- 13 PRINTERS --------------------------------------------------------------

C:\>powershell -NoProfile -Command "Get-Printer | Format-Table Name,Type,DriverName,PrinterStatus -AutoSize"

Name                   Type       DriverName                PrinterStatus
----                   ----       ----------                -------------
\\mun-prt01\MNT-MFP01  Connection Canon Generic Plus UFR II        Normal
Microsoft Print to PDF Local      Microsoft Print To PDF           Normal

--- 14 SOFTWARE --------------------------------------------------------------

C:\>powershell -NoProfile -Command "Get-ItemProperty HKLM:\Software\Microsoft\Windows\CurrentVersion\Uninstall\*,HKLM:\Software\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall\* | Where-Object DisplayName | Sort-Object DisplayName | Format-Table DisplayName,DisplayVersion -AutoSize"

DisplayName                                                        DisplayVersion
-----------                                                        --------------
Adobe Acrobat (64-bit)                                             26.001.20151
Configuration Manager Client                                       5.00.9141.1011
Dell Command | Update                                              5.5.0
Microsoft 365 Apps for enterprise - en-us                          16.0.19822.20214
Microsoft Edge                                                     150.0.3921.58
Microsoft Visual C++ 2015-2022 Redistributable (x64) - 14.44.35211 14.44.35211.0
Microsoft Visual C++ 2015-2022 Redistributable (x86) - 14.44.35211 14.44.35211.0
StoreKeeper Desktop                                                11.2.0.418

--- 15 ROLLTRACK CONNECTION --------------------------------------------------

RollTrack = N for this PC, test skipped

--- 16 DISK ------------------------------------------------------------------

C:\>powershell -NoProfile -Command "Get-Volume C | Format-Table DriveLetter,FileSystemLabel,FileSystem,HealthStatus,SizeRemaining,Size -AutoSize"

DriveLetter FileSystemLabel FileSystem HealthStatus SizeRemaining      Size
----------- --------------- ---------- ------------ -------------      ----
          C Windows         NTFS       Healthy           165.0 GB 237.23 GB

C:\>dir C:\ /AD /B
inetpub
Dell
PerfLogs
Program Files
Program Files (x86)
Users
Windows

--- END MUN-MNT-W01 Wed 07/15/2026  7:24:00 ----------------------------------


==============================================================================
verify.cmd v2.3   MUN-MNT-W02   Wed 07/15/2026  7:35:25   GSP\adm-progers
==============================================================================

--- 01 NAME AND DOMAIN -------------------------------------------------------

C:\>hostname
MUN-MNT-W02

C:\>systeminfo | findstr /B /C:"Host Name" /C:"OS Name" /C:"OS Version" /C:"System Model" /C:"Total Physical" /C:"Domain"
Host Name:                     MUN-MNT-W02
OS Name:                       Microsoft Windows 11 Enterprise
OS Version:                    10.0.26200 N/A Build 26200
System Model:                  OptiPlex Micro 7020
Total Physical Memory:         16,069 MB
Domain:                        corp.grandsablepaper.com

--- 02 OS BUILD --------------------------------------------------------------

C:\>ver

Microsoft Windows [Version 10.0.26200.8655]

--- 03 ACTIVATION ------------------------------------------------------------

C:\>cscript //nologo %windir%\System32\slmgr.vbs /xpr
Windows(R), Enterprise edition:
    Volume activation will expire 1/10/2027 11:28:45 AM

C:\>cscript //nologo %windir%\System32\slmgr.vbs /dli
Name: Windows(R), Enterprise edition
Description: Windows(R) Operating System, VOLUME_KMSCLIENT channel
Partial Product Key: 2YT43
License Status: Licensed
Volume activation expiration: 257993 minute(s) (180 day(s))
Configured Activation Type: All

Most recent activation information:
Key Management Service client information
    KMS machine name from DNS: mun-kms01.corp.grandsablepaper.com:1688
    KMS machine IP address: 10.20.0.31
    Activation interval: 120 minutes
    Renewal interval: 10080 minutes

--- 04 IP CONFIGURATION ------------------------------------------------------

C:\>ipconfig /all

Windows IP Configuration

   Host Name . . . . . . . . . . . . . : MUN-MNT-W02
   Primary Dns Suffix  . . . . . . . . : corp.grandsablepaper.com
   Node Type . . . . . . . . . . . . . : Hybrid
   IP Routing Enabled. . . . . . . . . : No
   WINS Proxy Enabled. . . . . . . . . : No
   DNS Suffix Search List. . . . . . . : corp.grandsablepaper.com

Ethernet adapter Ethernet:

   Connection-specific DNS Suffix  . . : corp.grandsablepaper.com
   Description . . . . . . . . . . . . : Intel(R) Ethernet Connection (17) I219-LM
   Physical Address  . . . . . . . . . : A4-BB-6D-8E-0B-E0
   DHCP Enabled. . . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . . : Yes
   IPv4 Address. . . . . . . . . . . . : 10.20.43.122(Preferred)
   Subnet Mask . . . . . . . . . . . . : 255.255.255.0
   Lease Obtained. . . . . . . . . . . : Wednesday, July 15, 2026 6:47:57 AM
   Lease Expires . . . . . . . . . . . : Thursday, July 23, 2026 6:47:57 AM
   Default Gateway . . . . . . . . . . : 10.20.43.1
   DHCP Server . . . . . . . . . . . . : 10.20.0.21
   DNS Servers . . . . . . . . . . . . : 10.20.0.11
                                        10.20.0.12
   NetBIOS over Tcpip. . . . . . . . . : Enabled

Wireless LAN adapter Wi-Fi:

   Media State . . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . . : 
   Description . . . . . . . . . . . . : Intel(R) Wi-Fi 6E AX211 160MHz
   Physical Address  . . . . . . . . . : F4-7B-09-7F-09-3B
   DHCP Enabled. . . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . . : Yes

--- 05 LINK ------------------------------------------------------------------

C:\>powershell -NoProfile -Command "Get-NetAdapter -Physical | Format-Table Name,Status,LinkSpeed,InterfaceDescription -AutoSize"

Name     Status       LinkSpeed InterfaceDescription
----     ------       --------- --------------------
Ethernet Up           1 Gbps    Intel(R) Ethernet Connection (17) I219-LM
Wi-Fi    Disconnected 0 bps     Intel(R) Wi-Fi 6E AX211 160MHz

--- 06 DOMAIN TRUST ----------------------------------------------------------

C:\>nltest /sc_verify:corp.grandsablepaper.com
Flags: b0 HAS_IP  HAS_TIMESERV 
Trusted DC Name \\MUN-DC02.corp.grandsablepaper.com 
Trusted DC Connection Status Status = 0 0x0 NERR_Success
Trust Verification Status = 0 0x0 NERR_Success
The command completed successfully

--- 07 TIME ------------------------------------------------------------------

C:\>w32tm /query /status
Leap Indicator: 0(no warning)
Stratum: 4 (secondary reference - syncd by (S)NTP)
Precision: -23 (119.209ns per tick)
Root Delay: 0.0301273s
Root Dispersion: 0.0547188s
ReferenceId: 0x0A14000C (source IP:  10.20.0.12)
Last Successful Sync Time: 7/15/2026 7:28:39 AM
Source: MUN-DC02.corp.grandsablepaper.com 
Poll Interval: 12 (4096s)

--- 08 BITLOCKER -------------------------------------------------------------

C:\>manage-bde -status C:
BitLocker Drive Encryption: Configuration Tool version 10.0.26100
Copyright (C) 2013 Microsoft Corporation. All rights reserved.

Volume C: [Windows]
[OS Volume]

    Size:                 237.23 GB
    BitLocker Version:    None
    Conversion Status:    Fully Decrypted
    Percentage Encrypted: 0.0%
    Encryption Method:    None
    Protection Status:    Protection Off
    Lock Status:          Unlocked
    Identification Field: None
    Key Protectors:       None Found

--- 09 SYSTEM FILES ----------------------------------------------------------

C:\>dism /online /cleanup-image /checkhealth

Deployment Image Servicing and Management tool
Version: 10.0.26100.5074

Image Version: 10.0.26200.8655

No component store corruption detected.
The operation completed successfully.

C:\>sfc /verifyonly

Beginning system scan.  This process will take some time.

Beginning verification phase of system scan.
Verification 100% complete.

Windows Resource Protection did not find any integrity violations.

--- 10 PROBLEM DEVICES -------------------------------------------------------

C:\>pnputil /enum-devices /problem
Microsoft PnP Utility

No devices were found on the system.

--- 11 SERVICES --------------------------------------------------------------

C:\>sc query CcmExec

SERVICE_NAME: CcmExec 
        TYPE               : 10  WIN32_OWN_PROCESS  
        STATE              : 4  RUNNING 
                                (STOPPABLE, NOT_PAUSABLE, ACCEPTS_PRESHUTDOWN)
        WIN32_EXIT_CODE    : 0  (0x0)
        SERVICE_EXIT_CODE  : 0  (0x0)
        CHECKPOINT         : 0x0
        WAIT_HINT          : 0x0

C:\>sc query Sense

SERVICE_NAME: Sense 
        TYPE               : 10  WIN32_OWN_PROCESS  
        STATE              : 4  RUNNING 
                                (NOT_STOPPABLE, NOT_PAUSABLE, ACCEPTS_PRESHUTDOWN)
        WIN32_EXIT_CODE    : 0  (0x0)
        SERVICE_EXIT_CODE  : 0  (0x0)
        CHECKPOINT         : 0x0
        WAIT_HINT          : 0x0

C:\>sc query WinDefend

SERVICE_NAME: WinDefend 
        TYPE               : 10  WIN32_OWN_PROCESS  
        STATE              : 4  RUNNING 
                                (NOT_STOPPABLE, NOT_PAUSABLE, ACCEPTS_PRESHUTDOWN)
        WIN32_EXIT_CODE    : 0  (0x0)
        SERVICE_EXIT_CODE  : 0  (0x0)
        CHECKPOINT         : 0x0
        WAIT_HINT          : 0x0

C:\>sc query Spooler

SERVICE_NAME: Spooler 
        TYPE               : 110  WIN32_OWN_PROCESS  (interactive)
        STATE              : 4  RUNNING 
                                (STOPPABLE, NOT_PAUSABLE, IGNORES_SHUTDOWN)
        WIN32_EXIT_CODE    : 0  (0x0)
        SERVICE_EXIT_CODE  : 0  (0x0)
        CHECKPOINT         : 0x0
        WAIT_HINT          : 0x0

--- 12 GROUP POLICY ----------------------------------------------------------

C:\>gpresult /r /scope computer

Microsoft (R) Windows (R) Operating System Group Policy Result tool v2.0
© Microsoft Corporation. All rights reserved.

Created on 7/15/2026 at 7:39:11 AM

RSOP data for  on MUN-MNT-W02 : Logging Mode
--------------------------------------------

OS Configuration:            Member Workstation
OS Version:                  10.0.26200
Site Name:                   Munising
Roaming Profile:             
Local Profile:               
Connected over a slow link?: No

COMPUTER SETTINGS
------------------
    CN=MUN-MNT-W02,OU=Staging,OU=Workstations,DC=corp,DC=grandsablepaper,DC=com
    Last time Group Policy was applied: 7/15/2026 at 6:10:15 AM
    Group Policy was applied from:      MUN-DC02.corp.grandsablepaper.com
    Group Policy slow link threshold:   500 kbps
    Domain Name:                        GSP
    Domain Type:                        Windows 2008 or later

    Applied Group Policy Objects
    -----------------------------
        GSP-Staging
        Default Domain Policy

    The following GPOs were not applied because they were filtered out
    -------------------------------------------------------------------
        Local Group Policy
            Filtering:  Not Applied (Empty)

--- 13 PRINTERS --------------------------------------------------------------

C:\>powershell -NoProfile -Command "Get-Printer | Format-Table Name,Type,DriverName,PrinterStatus -AutoSize"

Name                   Type       DriverName                 PrinterStatus
----                   ----       ----------                 -------------
\\mun-prt01\MNT-MFP01  Connection Canon Generic Plus UFR II         Normal
\\mun-prt01\MNT-LBL01  Connection ZDesigner ZT411-203dpi ZPL        Normal
Microsoft Print to PDF Local      Microsoft Print To PDF            Normal

--- 14 SOFTWARE --------------------------------------------------------------

C:\>powershell -NoProfile -Command "Get-ItemProperty HKLM:\Software\Microsoft\Windows\CurrentVersion\Uninstall\*,HKLM:\Software\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall\* | Where-Object DisplayName | Sort-Object DisplayName | Format-Table DisplayName,DisplayVersion -AutoSize"

DisplayName                                                        DisplayVersion
-----------                                                        --------------
Adobe Acrobat (64-bit)                                             26.001.20151
Configuration Manager Client                                       5.00.9141.1011
Dell Command | Update                                              5.5.0
Microsoft 365 Apps for enterprise - en-us                          16.0.19822.20214
Microsoft Edge                                                     150.0.3921.41
Microsoft Visual C++ 2015-2022 Redistributable (x64) - 14.44.35211 14.44.35211.0
Microsoft Visual C++ 2015-2022 Redistributable (x86) - 14.44.35211 14.44.35211.0
StoreKeeper Desktop                                                11.2.0.418
Zebra 123Scan                                                      6.00.0031

--- 15 ROLLTRACK CONNECTION --------------------------------------------------

RollTrack = N for this PC, test skipped

--- 16 DISK ------------------------------------------------------------------

C:\>powershell -NoProfile -Command "Get-Volume C | Format-Table DriveLetter,FileSystemLabel,FileSystem,HealthStatus,SizeRemaining,Size -AutoSize"

DriveLetter FileSystemLabel FileSystem HealthStatus SizeRemaining      Size
----------- --------------- ---------- ------------ -------------      ----
          C Windows         NTFS       Healthy           179.0 GB 237.23 GB

C:\>dir C:\ /AD /B
inetpub
Dell
PerfLogs
Program Files
Program Files (x86)
Users
Windows

--- END MUN-MNT-W02 Wed 07/15/2026  7:39:16 ----------------------------------


==============================================================================
verify.cmd v2.3   MUN-MNT-W03   Wed 07/15/2026  7:53:48   GSP\adm-progers
==============================================================================

--- 01 NAME AND DOMAIN -------------------------------------------------------

C:\>hostname
MUN-MNT-W03

C:\>systeminfo | findstr /B /C:"Host Name" /C:"OS Name" /C:"OS Version" /C:"System Model" /C:"Total Physical" /C:"Domain"
Host Name:                     MUN-MNT-W03
OS Name:                       Microsoft Windows 11 Enterprise
OS Version:                    10.0.26200 N/A Build 26200
System Model:                  HP EliteDesk 800 G6 Desktop Mini PC
Total Physical Memory:         16,184 MB
Domain:                        corp.grandsablepaper.com

--- 02 OS BUILD --------------------------------------------------------------

C:\>ver

Microsoft Windows [Version 10.0.26200.8655]

--- 03 ACTIVATION ------------------------------------------------------------

C:\>cscript //nologo %windir%\System32\slmgr.vbs /xpr
Windows(R), Enterprise edition:
    Windows is in Notification mode

C:\>cscript //nologo %windir%\System32\slmgr.vbs /dli
Name: Windows(R), Enterprise edition
Description: Windows(R) Operating System, VOLUME_KMSCLIENT channel
Partial Product Key: 2YT43
License Status: Notification
Notification Reason: 0xC004F074.
Configured Activation Type: All
Registered KMS machine name: mun-app04.corp.grandsablepaper.com:1688

--- 04 IP CONFIGURATION ------------------------------------------------------

C:\>ipconfig /all

Windows IP Configuration

   Host Name . . . . . . . . . . . . . : MUN-MNT-W03
   Primary Dns Suffix  . . . . . . . . : corp.grandsablepaper.com
   Node Type . . . . . . . . . . . . . : Hybrid
   IP Routing Enabled. . . . . . . . . : No
   WINS Proxy Enabled. . . . . . . . . : No
   DNS Suffix Search List. . . . . . . : corp.grandsablepaper.com

Ethernet adapter Ethernet:

   Connection-specific DNS Suffix  . . : corp.grandsablepaper.com
   Description . . . . . . . . . . . . : Intel(R) Ethernet Connection (11) I219-LM
   Physical Address  . . . . . . . . . : C8-5A-CF-0C-85-94
   DHCP Enabled. . . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . . : Yes
   IPv4 Address. . . . . . . . . . . . : 10.20.43.183(Preferred)
   Subnet Mask . . . . . . . . . . . . : 255.255.255.0
   Lease Obtained. . . . . . . . . . . : Wednesday, July 15, 2026 6:43:06 AM
   Lease Expires . . . . . . . . . . . : Thursday, July 23, 2026 6:43:06 AM
   Default Gateway . . . . . . . . . . : 10.20.43.1
   DHCP Server . . . . . . . . . . . . : 10.20.0.21
   DNS Servers . . . . . . . . . . . . : 10.20.0.11
                                        10.20.0.12
   NetBIOS over Tcpip. . . . . . . . . : Enabled

--- 05 LINK ------------------------------------------------------------------

C:\>powershell -NoProfile -Command "Get-NetAdapter -Physical | Format-Table Name,Status,LinkSpeed,InterfaceDescription -AutoSize"

Name     Status LinkSpeed InterfaceDescription
----     ------ --------- --------------------
Ethernet Up     1 Gbps    Intel(R) Ethernet Connection (11) I219-LM

--- 06 DOMAIN TRUST ----------------------------------------------------------

C:\>nltest /sc_verify:corp.grandsablepaper.com
Flags: b0 HAS_IP  HAS_TIMESERV 
Trusted DC Name \\MUN-DC01.corp.grandsablepaper.com 
Trusted DC Connection Status Status = 0 0x0 NERR_Success
Trust Verification Status = 0 0x0 NERR_Success
The command completed successfully

--- 07 TIME ------------------------------------------------------------------

C:\>w32tm /query /status
Leap Indicator: 0(no warning)
Stratum: 4 (secondary reference - syncd by (S)NTP)
Precision: -23 (119.209ns per tick)
Root Delay: 0.0407875s
Root Dispersion: 0.0728071s
ReferenceId: 0x0A14000B (source IP:  10.20.0.11)
Last Successful Sync Time: 7/15/2026 7:05:51 AM
Source: MUN-DC01.corp.grandsablepaper.com 
Poll Interval: 12 (4096s)

--- 08 BITLOCKER -------------------------------------------------------------

C:\>manage-bde -status C:
BitLocker Drive Encryption: Configuration Tool version 10.0.26100
Copyright (C) 2013 Microsoft Corporation. All rights reserved.

Volume C: [Windows]
[OS Volume]

    Size:                 236.48 GB
    BitLocker Version:    2.0
    Conversion Status:    Used Space Only Encrypted
    Percentage Encrypted: 100.0%
    Encryption Method:    XTS-AES 256
    Protection Status:    Protection On
    Lock Status:          Unlocked
    Identification Field: Unknown
    Key Protectors:       
        TPM
        Numerical Password

--- 09 SYSTEM FILES ----------------------------------------------------------

C:\>dism /online /cleanup-image /checkhealth

Deployment Image Servicing and Management tool
Version: 10.0.26100.5074

Image Version: 10.0.26200.8655

No component store corruption detected.
The operation completed successfully.

C:\>sfc /verifyonly

Beginning system scan.  This process will take some time.

Beginning verification phase of system scan.
Verification 100% complete.

Windows Resource Protection did not find any integrity violations.

--- 10 PROBLEM DEVICES -------------------------------------------------------

C:\>pnputil /enum-devices /problem
Microsoft PnP Utility

No devices were found on the system.

--- 11 SERVICES --------------------------------------------------------------

C:\>sc query CcmExec

SERVICE_NAME: CcmExec 
        TYPE               : 10  WIN32_OWN_PROCESS  
        STATE              : 4  RUNNING 
                                (STOPPABLE, NOT_PAUSABLE, ACCEPTS_PRESHUTDOWN)
        WIN32_EXIT_CODE    : 0  (0x0)
        SERVICE_EXIT_CODE  : 0  (0x0)
        CHECKPOINT         : 0x0
        WAIT_HINT          : 0x0

C:\>sc query Sense

SERVICE_NAME: Sense 
        TYPE               : 10  WIN32_OWN_PROCESS  
        STATE              : 4  RUNNING 
                                (NOT_STOPPABLE, NOT_PAUSABLE, ACCEPTS_PRESHUTDOWN)
        WIN32_EXIT_CODE    : 0  (0x0)
        SERVICE_EXIT_CODE  : 0  (0x0)
        CHECKPOINT         : 0x0
        WAIT_HINT          : 0x0

C:\>sc query WinDefend

SERVICE_NAME: WinDefend 
        TYPE               : 10  WIN32_OWN_PROCESS  
        STATE              : 4  RUNNING 
                                (NOT_STOPPABLE, NOT_PAUSABLE, ACCEPTS_PRESHUTDOWN)
        WIN32_EXIT_CODE    : 0  (0x0)
        SERVICE_EXIT_CODE  : 0  (0x0)
        CHECKPOINT         : 0x0
        WAIT_HINT          : 0x0

C:\>sc query Spooler

SERVICE_NAME: Spooler 
        TYPE               : 110  WIN32_OWN_PROCESS  (interactive)
        STATE              : 4  RUNNING 
                                (STOPPABLE, NOT_PAUSABLE, IGNORES_SHUTDOWN)
        WIN32_EXIT_CODE    : 0  (0x0)
        SERVICE_EXIT_CODE  : 0  (0x0)
        CHECKPOINT         : 0x0
        WAIT_HINT          : 0x0

--- 12 GROUP POLICY ----------------------------------------------------------

C:\>gpresult /r /scope computer

Microsoft (R) Windows (R) Operating System Group Policy Result tool v2.0
© Microsoft Corporation. All rights reserved.

Created on 7/15/2026 at 7:57:32 AM

RSOP data for  on MUN-MNT-W03 : Logging Mode
--------------------------------------------

OS Configuration:            Member Workstation
OS Version:                  10.0.26200
Site Name:                   Munising
Roaming Profile:             
Local Profile:               
Connected over a slow link?: No

COMPUTER SETTINGS
------------------
    CN=MUN-MNT-W03,OU=Maintenance,OU=Workstations,DC=corp,DC=grandsablepaper,DC=com
    Last time Group Policy was applied: 7/15/2026 at 7:10:21 AM
    Group Policy was applied from:      MUN-DC01.corp.grandsablepaper.com
    Group Policy slow link threshold:   500 kbps
    Domain Name:                        GSP
    Domain Type:                        Windows 2008 or later

    Applied Group Policy Objects
    -----------------------------
        GSP-MNT-Apps
        GSP-WS-Baseline
        GSP-WS-BitLocker
        GSP-WS-Defender
        GSP-WS-WindowsUpdate
        Default Domain Policy

    The following GPOs were not applied because they were filtered out
    -------------------------------------------------------------------
        Local Group Policy
            Filtering:  Not Applied (Empty)

--- 13 PRINTERS --------------------------------------------------------------

C:\>powershell -NoProfile -Command "Get-Printer | Format-Table Name,Type,DriverName,PrinterStatus -AutoSize"

Name                   Type       DriverName                  PrinterStatus
----                   ----       ----------                  -------------
\\mun-prt01\MNT-LJ01   Connection HP Universal Printing PCL 6        Normal
Microsoft Print to PDF Local      Microsoft Print To PDF             Normal

--- 14 SOFTWARE --------------------------------------------------------------

C:\>powershell -NoProfile -Command "Get-ItemProperty HKLM:\Software\Microsoft\Windows\CurrentVersion\Uninstall\*,HKLM:\Software\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall\* | Where-Object DisplayName | Sort-Object DisplayName | Format-Table DisplayName,DisplayVersion -AutoSize"

DisplayName                                                        DisplayVersion
-----------                                                        --------------
Adobe Acrobat (64-bit)                                             26.001.20151
Configuration Manager Client                                       5.00.9141.1011
HP Image Assistant                                                 5.3.2
Microsoft 365 Apps for enterprise - en-us                          16.0.19822.20214
Microsoft Edge                                                     150.0.3921.41
Microsoft Visual C++ 2015-2022 Redistributable (x64) - 14.44.35211 14.44.35211.0
Microsoft Visual C++ 2015-2022 Redistributable (x86) - 14.44.35211 14.44.35211.0
StoreKeeper Desktop                                                11.2.0.418

--- 15 ROLLTRACK CONNECTION --------------------------------------------------

RollTrack = N for this PC, test skipped

--- 16 DISK ------------------------------------------------------------------

C:\>powershell -NoProfile -Command "Get-Volume C | Format-Table DriveLetter,FileSystemLabel,FileSystem,HealthStatus,SizeRemaining,Size -AutoSize"

DriveLetter FileSystemLabel FileSystem HealthStatus SizeRemaining      Size
----------- --------------- ---------- ------------ -------------      ----
          C Windows         NTFS       Healthy           164.1 GB 236.48 GB

C:\>dir C:\ /AD /B
inetpub
Intel
PerfLogs
Program Files
Program Files (x86)
Users
Windows

--- END MUN-MNT-W03 Wed 07/15/2026  7:57:37 ----------------------------------


==============================================================================
verify.cmd v2.3   MUN-MNT-W04   Wed 07/15/2026  8:07:24   GSP\adm-progers
==============================================================================

--- 01 NAME AND DOMAIN -------------------------------------------------------

C:\>hostname
MUN-MNT-W04

C:\>systeminfo | findstr /B /C:"Host Name" /C:"OS Name" /C:"OS Version" /C:"System Model" /C:"Total Physical" /C:"Domain"
Host Name:                     MUN-MNT-W04
OS Name:                       Microsoft Windows 11 Enterprise
OS Version:                    10.0.26200 N/A Build 26200
System Model:                  HP EliteDesk 800 G6 Desktop Mini PC
Total Physical Memory:         16,184 MB
Domain:                        corp.grandsablepaper.com

--- 02 OS BUILD --------------------------------------------------------------

C:\>ver

Microsoft Windows [Version 10.0.26200.8655]

--- 03 ACTIVATION ------------------------------------------------------------

C:\>cscript //nologo %windir%\System32\slmgr.vbs /xpr
Windows(R), Enterprise edition:
    Windows is in Notification mode

C:\>cscript //nologo %windir%\System32\slmgr.vbs /dli
Name: Windows(R), Enterprise edition
Description: Windows(R) Operating System, VOLUME_KMSCLIENT channel
Partial Product Key: 2YT43
License Status: Notification
Notification Reason: 0xC004F074.
Configured Activation Type: All
DNS auto-discovery: KMS name not available

--- 04 IP CONFIGURATION ------------------------------------------------------

C:\>ipconfig /all

Windows IP Configuration

   Host Name . . . . . . . . . . . . . : MUN-MNT-W04
   Primary Dns Suffix  . . . . . . . . : corp.grandsablepaper.com
   Node Type . . . . . . . . . . . . . : Hybrid
   IP Routing Enabled. . . . . . . . . : No
   WINS Proxy Enabled. . . . . . . . . : No
   DNS Suffix Search List. . . . . . . : corp.grandsablepaper.com

Ethernet adapter Ethernet:

   Connection-specific DNS Suffix  . . : corp.grandsablepaper.com
   Description . . . . . . . . . . . . : Intel(R) Ethernet Connection (11) I219-LM
   Physical Address  . . . . . . . . . : C8-5A-CF-5D-39-1C
   DHCP Enabled. . . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . . : Yes
   IPv4 Address. . . . . . . . . . . . : 10.20.43.144(Preferred)
   Subnet Mask . . . . . . . . . . . . : 255.255.255.0
   Lease Obtained. . . . . . . . . . . : Wednesday, July 15, 2026 6:05:22 AM
   Lease Expires . . . . . . . . . . . : Thursday, July 23, 2026 6:05:22 AM
   Default Gateway . . . . . . . . . . : 10.20.43.1
   DHCP Server . . . . . . . . . . . . : 10.20.0.21
   DNS Servers . . . . . . . . . . . . : 10.20.0.11
                                        10.20.0.12
   NetBIOS over Tcpip. . . . . . . . . : Enabled

--- 05 LINK ------------------------------------------------------------------

C:\>powershell -NoProfile -Command "Get-NetAdapter -Physical | Format-Table Name,Status,LinkSpeed,InterfaceDescription -AutoSize"

Name     Status LinkSpeed InterfaceDescription
----     ------ --------- --------------------
Ethernet Up     1 Gbps    Intel(R) Ethernet Connection (11) I219-LM

--- 06 DOMAIN TRUST ----------------------------------------------------------

C:\>nltest /sc_verify:corp.grandsablepaper.com
Flags: b0 HAS_IP  HAS_TIMESERV 
Trusted DC Name \\MUN-DC02.corp.grandsablepaper.com 
Trusted DC Connection Status Status = 0 0x0 NERR_Success
Trust Verification Status = 0 0x0 NERR_Success
The command completed successfully

--- 07 TIME ------------------------------------------------------------------

C:\>w32tm /query /status
Leap Indicator: 0(no warning)
Stratum: 4 (secondary reference - syncd by (S)NTP)
Precision: -23 (119.209ns per tick)
Root Delay: 0.0303127s
Root Dispersion: 0.0322823s
ReferenceId: 0x0A14000C (source IP:  10.20.0.12)
Last Successful Sync Time: 7/15/2026 7:36:03 AM
Source: MUN-DC02.corp.grandsablepaper.com 
Poll Interval: 12 (4096s)

--- 08 BITLOCKER -------------------------------------------------------------

C:\>manage-bde -status C:
BitLocker Drive Encryption: Configuration Tool version 10.0.26100
Copyright (C) 2013 Microsoft Corporation. All rights reserved.

Volume C: [Windows]
[OS Volume]

    Size:                 236.48 GB
    BitLocker Version:    2.0
    Conversion Status:    Used Space Only Encrypted
    Percentage Encrypted: 100.0%
    Encryption Method:    XTS-AES 256
    Protection Status:    Protection On
    Lock Status:          Unlocked
    Identification Field: Unknown
    Key Protectors:       
        TPM
        Numerical Password

--- 09 SYSTEM FILES ----------------------------------------------------------

C:\>dism /online /cleanup-image /checkhealth

Deployment Image Servicing and Management tool
Version: 10.0.26100.5074

Image Version: 10.0.26200.8655

No component store corruption detected.
The operation completed successfully.

C:\>sfc /verifyonly

Beginning system scan.  This process will take some time.

Beginning verification phase of system scan.
Verification 100% complete.

Windows Resource Protection did not find any integrity violations.

--- 10 PROBLEM DEVICES -------------------------------------------------------

C:\>pnputil /enum-devices /problem
Microsoft PnP Utility

No devices were found on the system.

--- 11 SERVICES --------------------------------------------------------------

C:\>sc query CcmExec

SERVICE_NAME: CcmExec 

… (the rest is in the original file)
```

## verify\_PM2.txt

[Open the file](inputs/verify_PM2.txt) · text, 103 KB

```
==============================================================================
verify.cmd v2.3   MUN-PM2-W01   Wed 07/15/2026 12:41:08   GSP\adm-progers
==============================================================================

--- 01 NAME AND DOMAIN -------------------------------------------------------

C:\>hostname
MUN-PM2-W01

C:\>systeminfo | findstr /B /C:"Host Name" /C:"OS Name" /C:"OS Version" /C:"System Model" /C:"Total Physical" /C:"Domain"
Host Name:                     MUN-PM2-W01
OS Name:                       Microsoft Windows 11 Enterprise
OS Version:                    10.0.26200 N/A Build 26200
System Model:                  OptiPlex Micro 7020
Total Physical Memory:         16,069 MB
Domain:                        corp.grandsablepaper.com

--- 02 OS BUILD --------------------------------------------------------------

C:\>ver

Microsoft Windows [Version 10.0.26200.8655]

--- 03 ACTIVATION ------------------------------------------------------------

C:\>cscript //nologo %windir%\System32\slmgr.vbs /xpr
Windows(R), Enterprise edition:
    Volume activation will expire 1/9/2027 1:58:02 PM

C:\>cscript //nologo %windir%\System32\slmgr.vbs /dli
Name: Windows(R), Enterprise edition
Description: Windows(R) Operating System, VOLUME_KMSCLIENT channel
Partial Product Key: 2YT43
License Status: Licensed
Volume activation expiration: 256396 minute(s) (179 day(s))
Configured Activation Type: All

Most recent activation information:
Key Management Service client information
    KMS machine name from DNS: mun-kms01.corp.grandsablepaper.com:1688
    KMS machine IP address: 10.20.0.31
    Activation interval: 120 minutes
    Renewal interval: 10080 minutes

--- 04 IP CONFIGURATION ------------------------------------------------------

C:\>ipconfig /all

Windows IP Configuration

   Host Name . . . . . . . . . . . . . : MUN-PM2-W01
   Primary Dns Suffix  . . . . . . . . : corp.grandsablepaper.com
   Node Type . . . . . . . . . . . . . : Hybrid
   IP Routing Enabled. . . . . . . . . : No
   WINS Proxy Enabled. . . . . . . . . : No
   DNS Suffix Search List. . . . . . . : corp.grandsablepaper.com

Ethernet adapter Ethernet:

   Connection-specific DNS Suffix  . . : corp.grandsablepaper.com
   Description . . . . . . . . . . . . : Intel(R) Ethernet Connection (17) I219-LM
   Physical Address  . . . . . . . . . : A4-BB-6D-3B-23-A4
   DHCP Enabled. . . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . . : Yes
   IPv4 Address. . . . . . . . . . . . : 10.20.41.121(Preferred)
   Subnet Mask . . . . . . . . . . . . : 255.255.255.0
   Lease Obtained. . . . . . . . . . . : Wednesday, July 15, 2026 6:49:58 AM
   Lease Expires . . . . . . . . . . . : Thursday, July 23, 2026 6:49:58 AM
   Default Gateway . . . . . . . . . . : 10.20.41.1
   DHCP Server . . . . . . . . . . . . : 10.20.0.21
   DNS Servers . . . . . . . . . . . . : 10.20.0.11
                                        10.20.0.12
   NetBIOS over Tcpip. . . . . . . . . : Enabled

Wireless LAN adapter Wi-Fi:

   Media State . . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . . : 
   Description . . . . . . . . . . . . : Intel(R) Wi-Fi 6E AX211 160MHz
   Physical Address  . . . . . . . . . : F4-7B-09-3E-9B-D7
   DHCP Enabled. . . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . . : Yes

--- 05 LINK ------------------------------------------------------------------

C:\>powershell -NoProfile -Command "Get-NetAdapter -Physical | Format-Table Name,Status,LinkSpeed,InterfaceDescription -AutoSize"

Name     Status       LinkSpeed InterfaceDescription
----     ------       --------- --------------------
Ethernet Up           1 Gbps    Intel(R) Ethernet Connection (17) I219-LM
Wi-Fi    Disconnected 0 bps     Intel(R) Wi-Fi 6E AX211 160MHz

--- 06 DOMAIN TRUST ----------------------------------------------------------

C:\>nltest /sc_verify:corp.grandsablepaper.com
Flags: b0 HAS_IP  HAS_TIMESERV 
Trusted DC Name \\MUN-DC01.corp.grandsablepaper.com 
Trusted DC Connection Status Status = 0 0x0 NERR_Success
Trust Verification Status = 0 0x0 NERR_Success
The command completed successfully

--- 07 TIME ------------------------------------------------------------------

C:\>w32tm /query /status
Leap Indicator: 0(no warning)
Stratum: 4 (secondary reference - syncd by (S)NTP)
Precision: -23 (119.209ns per tick)
Root Delay: 0.0307780s
Root Dispersion: 0.0324622s
ReferenceId: 0x0A14000B (source IP:  10.20.0.11)
Last Successful Sync Time: 7/15/2026 11:49:38 AM
Source: MUN-DC01.corp.grandsablepaper.com 
Poll Interval: 12 (4096s)

--- 08 BITLOCKER -------------------------------------------------------------

C:\>manage-bde -status C:
BitLocker Drive Encryption: Configuration Tool version 10.0.26100
Copyright (C) 2013 Microsoft Corporation. All rights reserved.

Volume C: [Windows]
[OS Volume]

    Size:                 237.23 GB
    BitLocker Version:    2.0
    Conversion Status:    Used Space Only Encrypted
    Percentage Encrypted: 100.0%
    Encryption Method:    XTS-AES 256
    Protection Status:    Protection On
    Lock Status:          Unlocked
    Identification Field: Unknown
    Key Protectors:       
        TPM
        Numerical Password

--- 09 SYSTEM FILES ----------------------------------------------------------

C:\>dism /online /cleanup-image /checkhealth

Deployment Image Servicing and Management tool
Version: 10.0.26100.5074

Image Version: 10.0.26200.8655

No component store corruption detected.
The operation completed successfully.

C:\>sfc /verifyonly

Beginning system scan.  This process will take some time.

Beginning verification phase of system scan.
Verification 100% complete.

Windows Resource Protection did not find any integrity violations.

--- 10 PROBLEM DEVICES -------------------------------------------------------

C:\>pnputil /enum-devices /problem
Microsoft PnP Utility

No devices were found on the system.

--- 11 SERVICES --------------------------------------------------------------

C:\>sc query CcmExec

SERVICE_NAME: CcmExec 
        TYPE               : 10  WIN32_OWN_PROCESS  
        STATE              : 4  RUNNING 
                                (STOPPABLE, NOT_PAUSABLE, ACCEPTS_PRESHUTDOWN)
        WIN32_EXIT_CODE    : 0  (0x0)
        SERVICE_EXIT_CODE  : 0  (0x0)
        CHECKPOINT         : 0x0
        WAIT_HINT          : 0x0

C:\>sc query Sense

SERVICE_NAME: Sense 
        TYPE               : 10  WIN32_OWN_PROCESS  
        STATE              : 4  RUNNING 
                                (NOT_STOPPABLE, NOT_PAUSABLE, ACCEPTS_PRESHUTDOWN)
        WIN32_EXIT_CODE    : 0  (0x0)
        SERVICE_EXIT_CODE  : 0  (0x0)
        CHECKPOINT         : 0x0
        WAIT_HINT          : 0x0

C:\>sc query WinDefend

SERVICE_NAME: WinDefend 
        TYPE               : 10  WIN32_OWN_PROCESS  
        STATE              : 4  RUNNING 
                                (NOT_STOPPABLE, NOT_PAUSABLE, ACCEPTS_PRESHUTDOWN)
        WIN32_EXIT_CODE    : 0  (0x0)
        SERVICE_EXIT_CODE  : 0  (0x0)
        CHECKPOINT         : 0x0
        WAIT_HINT          : 0x0

C:\>sc query Spooler

SERVICE_NAME: Spooler 
        TYPE               : 110  WIN32_OWN_PROCESS  (interactive)
        STATE              : 4  RUNNING 
                                (STOPPABLE, NOT_PAUSABLE, IGNORES_SHUTDOWN)
        WIN32_EXIT_CODE    : 0  (0x0)
        SERVICE_EXIT_CODE  : 0  (0x0)
        CHECKPOINT         : 0x0
        WAIT_HINT          : 0x0

--- 12 GROUP POLICY ----------------------------------------------------------

C:\>gpresult /r /scope computer

Microsoft (R) Windows (R) Operating System Group Policy Result tool v2.0
© Microsoft Corporation. All rights reserved.

Created on 7/15/2026 at 12:45:01 PM

RSOP data for  on MUN-PM2-W01 : Logging Mode
--------------------------------------------

OS Configuration:            Member Workstation
OS Version:                  10.0.26200
Site Name:                   Munising
Roaming Profile:             
Local Profile:               
Connected over a slow link?: No

COMPUTER SETTINGS
------------------
    CN=MUN-PM2-W01,OU=PM2,OU=Workstations,DC=corp,DC=grandsablepaper,DC=com
    Last time Group Policy was applied: 7/15/2026 at 12:24:36 PM
    Group Policy was applied from:      MUN-DC01.corp.grandsablepaper.com
    Group Policy slow link threshold:   500 kbps
    Domain Name:                        GSP
    Domain Type:                        Windows 2008 or later

    Applied Group Policy Objects
    -----------------------------
        GSP-Shared-Lockdown
        GSP-WS-Baseline
        GSP-WS-BitLocker
        GSP-WS-Defender
        GSP-WS-WindowsUpdate
        Default Domain Policy

    The following GPOs were not applied because they were filtered out
    -------------------------------------------------------------------
        Local Group Policy
            Filtering:  Not Applied (Empty)

--- 13 PRINTERS --------------------------------------------------------------

C:\>powershell -NoProfile -Command "Get-Printer | Format-Table Name,Type,DriverName,PrinterStatus -AutoSize"

Name                   Type       DriverName                  PrinterStatus
----                   ----       ----------                  -------------
\\mun-prt01\PM2-LJ01   Connection HP Universal Printing PCL 6        Normal
Microsoft Print to PDF Local      Microsoft Print To PDF             Normal

--- 14 SOFTWARE --------------------------------------------------------------

C:\>powershell -NoProfile -Command "Get-ItemProperty HKLM:\Software\Microsoft\Windows\CurrentVersion\Uninstall\*,HKLM:\Software\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall\* | Where-Object DisplayName | Sort-Object DisplayName | Format-Table DisplayName,DisplayVersion -AutoSize"

DisplayName                                                        DisplayVersion
-----------                                                        --------------
Adobe Acrobat (64-bit)                                             26.001.20151
Configuration Manager Client                                       5.00.9141.1011
Dell Command | Update                                              5.5.0
Microsoft 365 Apps for enterprise - en-us                          16.0.19822.20214
Microsoft Edge                                                     150.0.3921.41
Microsoft Visual C++ 2015-2022 Redistributable (x64) - 14.44.35211 14.44.35211.0
Microsoft Visual C++ 2015-2022 Redistributable (x86) - 14.44.35211 14.44.35211.0
RollTrack Client                                                   6.4.2

--- 15 ROLLTRACK CONNECTION --------------------------------------------------

C:\>powershell -NoProfile -Command "Test-NetConnection mun-rolltrk01 -Port 8443"

ComputerName     : mun-rolltrk01
RemoteAddress    : 10.20.0.45
RemotePort       : 8443
InterfaceAlias   : Ethernet
SourceAddress    : 10.20.41.121
TcpTestSucceeded : True

--- 16 DISK ------------------------------------------------------------------

C:\>powershell -NoProfile -Command "Get-Volume C | Format-Table DriveLetter,FileSystemLabel,FileSystem,HealthStatus,SizeRemaining,Size -AutoSize"

DriveLetter FileSystemLabel FileSystem HealthStatus SizeRemaining      Size
----------- --------------- ---------- ------------ -------------      ----
          C Windows         NTFS       Healthy           168.0 GB 237.23 GB

C:\>dir C:\ /AD /B
inetpub
Dell
PerfLogs
Program Files
Program Files (x86)
Users
Windows

--- END MUN-PM2-W01 Wed 07/15/2026 12:45:06 ----------------------------------


==============================================================================
verify.cmd v2.3   MUN-PM2-W02   Wed 07/15/2026 12:51:20   GSP\adm-progers
==============================================================================

--- 01 NAME AND DOMAIN -------------------------------------------------------

C:\>hostname
MUN-PM2-W02

C:\>systeminfo | findstr /B /C:"Host Name" /C:"OS Name" /C:"OS Version" /C:"System Model" /C:"Total Physical" /C:"Domain"
Host Name:                     MUN-PM2-W02
OS Name:                       Microsoft Windows 11 Enterprise
OS Version:                    10.0.26200 N/A Build 26200
System Model:                  OptiPlex Micro 7020
Total Physical Memory:         16,069 MB
Domain:                        corp.grandsablepaper.com

--- 02 OS BUILD --------------------------------------------------------------

C:\>ver

Microsoft Windows [Version 10.0.26200.8655]

--- 03 ACTIVATION ------------------------------------------------------------

C:\>cscript //nologo %windir%\System32\slmgr.vbs /xpr
Windows(R), Enterprise edition:
    Volume activation will expire 1/9/2027 12:58:24 PM

C:\>cscript //nologo %windir%\System32\slmgr.vbs /dli
Name: Windows(R), Enterprise edition
Description: Windows(R) Operating System, VOLUME_KMSCLIENT channel
Partial Product Key: 2YT43
License Status: Licensed
Volume activation expiration: 256327 minute(s) (179 day(s))
Configured Activation Type: All

Most recent activation information:
Key Management Service client information
    KMS machine name from DNS: mun-kms01.corp.grandsablepaper.com:1688
    KMS machine IP address: 10.20.0.31
    Activation interval: 120 minutes
    Renewal interval: 10080 minutes

--- 04 IP CONFIGURATION ------------------------------------------------------

C:\>ipconfig /all

Windows IP Configuration

   Host Name . . . . . . . . . . . . . : MUN-PM2-W02
   Primary Dns Suffix  . . . . . . . . : corp.grandsablepaper.com
   Node Type . . . . . . . . . . . . . : Hybrid
   IP Routing Enabled. . . . . . . . . : No
   WINS Proxy Enabled. . . . . . . . . : No
   DNS Suffix Search List. . . . . . . : corp.grandsablepaper.com

Ethernet adapter Ethernet:

   Connection-specific DNS Suffix  . . : corp.grandsablepaper.com
   Description . . . . . . . . . . . . : Intel(R) Ethernet Connection (17) I219-LM
   Physical Address  . . . . . . . . . : A4-BB-6D-02-19-F7
   DHCP Enabled. . . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . . : Yes
   IPv4 Address. . . . . . . . . . . . : 10.20.41.142(Preferred)
   Subnet Mask . . . . . . . . . . . . : 255.255.255.0
   Lease Obtained. . . . . . . . . . . : Wednesday, July 15, 2026 6:20:25 AM
   Lease Expires . . . . . . . . . . . : Thursday, July 23, 2026 6:20:25 AM
   Default Gateway . . . . . . . . . . : 10.20.41.1
   DHCP Server . . . . . . . . . . . . : 10.20.0.21
   DNS Servers . . . . . . . . . . . . : 10.20.0.11
                                        10.20.0.12
   NetBIOS over Tcpip. . . . . . . . . : Enabled

Wireless LAN adapter Wi-Fi:

   Media State . . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . . : 
   Description . . . . . . . . . . . . : Intel(R) Wi-Fi 6E AX211 160MHz
   Physical Address  . . . . . . . . . : F4-7B-09-45-69-4A
   DHCP Enabled. . . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . . : Yes

--- 05 LINK ------------------------------------------------------------------

C:\>powershell -NoProfile -Command "Get-NetAdapter -Physical | Format-Table Name,Status,LinkSpeed,InterfaceDescription -AutoSize"

Name     Status       LinkSpeed InterfaceDescription
----     ------       --------- --------------------
Ethernet Up           1 Gbps    Intel(R) Ethernet Connection (17) I219-LM
Wi-Fi    Disconnected 0 bps     Intel(R) Wi-Fi 6E AX211 160MHz

--- 06 DOMAIN TRUST ----------------------------------------------------------

C:\>nltest /sc_verify:corp.grandsablepaper.com
Flags: b0 HAS_IP  HAS_TIMESERV 
Trusted DC Name \\MUN-DC01.corp.grandsablepaper.com 
Trusted DC Connection Status Status = 0 0x0 NERR_Success
Trust Verification Status = 0 0x0 NERR_Success
The command completed successfully

--- 07 TIME ------------------------------------------------------------------

C:\>w32tm /query /status
Leap Indicator: 3(not synchronized)
Stratum: 0 (unspecified)
Precision: -23 (119.209ns per tick)
Root Delay: 0.0000000s
Root Dispersion: 0.0000000s
ReferenceId: 0x00000000 (unspecified)
Last Successful Sync Time: unspecified
Source: Local CMOS Clock 
Poll Interval: 6 (64s)

--- 08 BITLOCKER -------------------------------------------------------------

C:\>manage-bde -status C:
BitLocker Drive Encryption: Configuration Tool version 10.0.26100
Copyright (C) 2013 Microsoft Corporation. All rights reserved.

Volume C: [Windows]
[OS Volume]

    Size:                 237.23 GB
    BitLocker Version:    2.0
    Conversion Status:    Used Space Only Encrypted
    Percentage Encrypted: 100.0%
    Encryption Method:    XTS-AES 256
    Protection Status:    Protection On
    Lock Status:          Unlocked
    Identification Field: Unknown
    Key Protectors:       
        TPM
        Numerical Password

--- 09 SYSTEM FILES ----------------------------------------------------------

C:\>dism /online /cleanup-image /checkhealth

Deployment Image Servicing and Management tool
Version: 10.0.26100.5074

Image Version: 10.0.26200.8655

No component store corruption detected.
The operation completed successfully.

C:\>sfc /verifyonly

Beginning system scan.  This process will take some time.

Beginning verification phase of system scan.
Verification 100% complete.

Windows Resource Protection did not find any integrity violations.

--- 10 PROBLEM DEVICES -------------------------------------------------------

C:\>pnputil /enum-devices /problem
Microsoft PnP Utility

No devices were found on the system.

--- 11 SERVICES --------------------------------------------------------------

C:\>sc query CcmExec

SERVICE_NAME: CcmExec 
        TYPE               : 10  WIN32_OWN_PROCESS  
        STATE              : 4  RUNNING 
                                (STOPPABLE, NOT_PAUSABLE, ACCEPTS_PRESHUTDOWN)
        WIN32_EXIT_CODE    : 0  (0x0)
        SERVICE_EXIT_CODE  : 0  (0x0)
        CHECKPOINT         : 0x0
        WAIT_HINT          : 0x0

C:\>sc query Sense

SERVICE_NAME: Sense 
        TYPE               : 10  WIN32_OWN_PROCESS  
        STATE              : 4  RUNNING 
                                (NOT_STOPPABLE, NOT_PAUSABLE, ACCEPTS_PRESHUTDOWN)
        WIN32_EXIT_CODE    : 0  (0x0)
        SERVICE_EXIT_CODE  : 0  (0x0)
        CHECKPOINT         : 0x0
        WAIT_HINT          : 0x0

C:\>sc query WinDefend

SERVICE_NAME: WinDefend 
        TYPE               : 10  WIN32_OWN_PROCESS  
        STATE              : 4  RUNNING 
                                (NOT_STOPPABLE, NOT_PAUSABLE, ACCEPTS_PRESHUTDOWN)
        WIN32_EXIT_CODE    : 0  (0x0)
        SERVICE_EXIT_CODE  : 0  (0x0)
        CHECKPOINT         : 0x0
        WAIT_HINT          : 0x0

C:\>sc query Spooler

SERVICE_NAME: Spooler 
        TYPE               : 110  WIN32_OWN_PROCESS  (interactive)
        STATE              : 4  RUNNING 
                                (STOPPABLE, NOT_PAUSABLE, IGNORES_SHUTDOWN)
        WIN32_EXIT_CODE    : 0  (0x0)
        SERVICE_EXIT_CODE  : 0  (0x0)
        CHECKPOINT         : 0x0
        WAIT_HINT          : 0x0

--- 12 GROUP POLICY ----------------------------------------------------------

C:\>gpresult /r /scope computer

Microsoft (R) Windows (R) Operating System Group Policy Result tool v2.0
© Microsoft Corporation. All rights reserved.

Created on 7/15/2026 at 12:55:38 PM

RSOP data for  on MUN-PM2-W02 : Logging Mode
--------------------------------------------

OS Configuration:            Member Workstation
OS Version:                  10.0.26200
Site Name:                   Munising
Roaming Profile:             
Local Profile:               
Connected over a slow link?: No

COMPUTER SETTINGS
------------------
    CN=MUN-PM2-W02,OU=PM2,OU=Workstations,DC=corp,DC=grandsablepaper,DC=com
    Last time Group Policy was applied: 7/15/2026 at 12:39:31 PM
    Group Policy was applied from:      MUN-DC01.corp.grandsablepaper.com
    Group Policy slow link threshold:   500 kbps
    Domain Name:                        GSP
    Domain Type:                        Windows 2008 or later

    Applied Group Policy Objects
    -----------------------------
        GSP-Shared-Lockdown
        GSP-WS-Baseline
        GSP-WS-BitLocker
        GSP-WS-Defender
        GSP-WS-WindowsUpdate
        Default Domain Policy

    The following GPOs were not applied because they were filtered out
    -------------------------------------------------------------------
        Local Group Policy
            Filtering:  Not Applied (Empty)

--- 13 PRINTERS --------------------------------------------------------------

C:\>powershell -NoProfile -Command "Get-Printer | Format-Table Name,Type,DriverName,PrinterStatus -AutoSize"

Name                   Type       DriverName                  PrinterStatus
----                   ----       ----------                  -------------
\\mun-prt01\PM2-LJ01   Connection HP Universal Printing PCL 6        Normal
Microsoft Print to PDF Local      Microsoft Print To PDF             Normal

--- 14 SOFTWARE --------------------------------------------------------------

C:\>powershell -NoProfile -Command "Get-ItemProperty HKLM:\Software\Microsoft\Windows\CurrentVersion\Uninstall\*,HKLM:\Software\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall\* | Where-Object DisplayName | Sort-Object DisplayName | Format-Table DisplayName,DisplayVersion -AutoSize"

DisplayName                                                        DisplayVersion
-----------                                                        --------------
Adobe Acrobat (64-bit)                                             26.001.20188
Configuration Manager Client                                       5.00.9141.1011
Dell Command | Update                                              5.5.0
Microsoft 365 Apps for enterprise - en-us                          16.0.19822.20214
Microsoft Edge                                                     150.0.3921.58
Microsoft Visual C++ 2015-2022 Redistributable (x64) - 14.44.35211 14.44.35211.0
Microsoft Visual C++ 2015-2022 Redistributable (x86) - 14.44.35211 14.44.35211.0
RollTrack Client                                                   6.4.2

--- 15 ROLLTRACK CONNECTION --------------------------------------------------

C:\>powershell -NoProfile -Command "Test-NetConnection mun-rolltrk01 -Port 8443"

ComputerName     : mun-rolltrk01
RemoteAddress    : 10.20.0.45
RemotePort       : 8443
InterfaceAlias   : Ethernet
SourceAddress    : 10.20.41.142
TcpTestSucceeded : True

--- 16 DISK ------------------------------------------------------------------

C:\>powershell -NoProfile -Command "Get-Volume C | Format-Table DriveLetter,FileSystemLabel,FileSystem,HealthStatus,SizeRemaining,Size -AutoSize"

DriveLetter FileSystemLabel FileSystem HealthStatus SizeRemaining      Size
----------- --------------- ---------- ------------ -------------      ----
          C Windows         NTFS       Healthy           148.4 GB 237.23 GB

C:\>dir C:\ /AD /B
inetpub
Dell
PerfLogs
Program Files
Program Files (x86)
Users
Windows

--- END MUN-PM2-W02 Wed 07/15/2026 12:55:43 ----------------------------------


==============================================================================
verify.cmd v2.3   MUN-PM2-W03   Wed 07/15/2026 13:01:59   GSP\adm-progers
==============================================================================

--- 01 NAME AND DOMAIN -------------------------------------------------------

C:\>hostname
MUN-PM2-W03

C:\>systeminfo | findstr /B /C:"Host Name" /C:"OS Name" /C:"OS Version" /C:"System Model" /C:"Total Physical" /C:"Domain"
Host Name:                     MUN-PM2-W03
OS Name:                       Microsoft Windows 11 Enterprise
OS Version:                    10.0.26200 N/A Build 26200
System Model:                  OptiPlex Micro 7020
Total Physical Memory:         16,069 MB
Domain:                        corp.grandsablepaper.com

--- 02 OS BUILD --------------------------------------------------------------

C:\>ver

Microsoft Windows [Version 10.0.26200.8655]

--- 03 ACTIVATION ------------------------------------------------------------

C:\>cscript //nologo %windir%\System32\slmgr.vbs /xpr
Windows(R), Enterprise edition:
    Volume activation will expire 1/9/2027 9:47:53 AM

C:\>cscript //nologo %windir%\System32\slmgr.vbs /dli
Name: Windows(R), Enterprise edition
Description: Windows(R) Operating System, VOLUME_KMSCLIENT channel
Partial Product Key: 2YT43
License Status: Licensed
Volume activation expiration: 256125 minute(s) (178 day(s))
Configured Activation Type: All

Most recent activation information:
Key Management Service client information
    KMS machine name from DNS: mun-kms01.corp.grandsablepaper.com:1688
    KMS machine IP address: 10.20.0.31
    Activation interval: 120 minutes
    Renewal interval: 10080 minutes

--- 04 IP CONFIGURATION ------------------------------------------------------

C:\>ipconfig /all

Windows IP Configuration

   Host Name . . . . . . . . . . . . . : MUN-PM2-W03
   Primary Dns Suffix  . . . . . . . . : corp.grandsablepaper.com
   Node Type . . . . . . . . . . . . . : Hybrid
   IP Routing Enabled. . . . . . . . . : No
   WINS Proxy Enabled. . . . . . . . . : No
   DNS Suffix Search List. . . . . . . : corp.grandsablepaper.com

Ethernet adapter Ethernet:

   Connection-specific DNS Suffix  . . : corp.grandsablepaper.com
   Description . . . . . . . . . . . . : Intel(R) Ethernet Connection (17) I219-LM
   Physical Address  . . . . . . . . . : A4-BB-6D-AE-EB-EA
   DHCP Enabled. . . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . . : Yes
   IPv4 Address. . . . . . . . . . . . : 10.20.41.113(Preferred)
   Subnet Mask . . . . . . . . . . . . : 255.255.255.0
   Lease Obtained. . . . . . . . . . . : Wednesday, July 15, 2026 6:48:38 AM
   Lease Expires . . . . . . . . . . . : Thursday, July 23, 2026 6:48:38 AM
   Default Gateway . . . . . . . . . . : 10.20.41.1
   DHCP Server . . . . . . . . . . . . : 10.20.0.21
   DNS Servers . . . . . . . . . . . . : 10.20.0.11
                                        10.20.0.12
   NetBIOS over Tcpip. . . . . . . . . : Enabled

Wireless LAN adapter Wi-Fi:

   Media State . . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . . : 
   Description . . . . . . . . . . . . : Intel(R) Wi-Fi 6E AX211 160MHz
   Physical Address  . . . . . . . . . : F4-7B-09-87-9F-84
   DHCP Enabled. . . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . . : Yes

--- 05 LINK ------------------------------------------------------------------

C:\>powershell -NoProfile -Command "Get-NetAdapter -Physical | Format-Table Name,Status,LinkSpeed,InterfaceDescription -AutoSize"

Name     Status       LinkSpeed InterfaceDescription
----     ------       --------- --------------------
Ethernet Up           100 Mbps  Intel(R) Ethernet Connection (17) I219-LM
Wi-Fi    Disconnected 0 bps     Intel(R) Wi-Fi 6E AX211 160MHz

--- 06 DOMAIN TRUST ----------------------------------------------------------

C:\>nltest /sc_verify:corp.grandsablepaper.com
Flags: b0 HAS_IP  HAS_TIMESERV 
Trusted DC Name \\MUN-DC01.corp.grandsablepaper.com 
Trusted DC Connection Status Status = 0 0x0 NERR_Success
Trust Verification Status = 0 0x0 NERR_Success
The command completed successfully

--- 07 TIME ------------------------------------------------------------------

C:\>w32tm /query /status
Leap Indicator: 0(no warning)
Stratum: 4 (secondary reference - syncd by (S)NTP)
Precision: -23 (119.209ns per tick)
Root Delay: 0.0333328s
Root Dispersion: 0.0644980s
ReferenceId: 0x0A14000B (source IP:  10.20.0.11)
Last Successful Sync Time: 7/15/2026 12:38:20 PM
Source: MUN-DC01.corp.grandsablepaper.com 
Poll Interval: 12 (4096s)

--- 08 BITLOCKER -------------------------------------------------------------

C:\>manage-bde -status C:
BitLocker Drive Encryption: Configuration Tool version 10.0.26100
Copyright (C) 2013 Microsoft Corporation. All rights reserved.

Volume C: [Windows]
[OS Volume]

    Size:                 237.23 GB
    BitLocker Version:    2.0
    Conversion Status:    Used Space Only Encrypted
    Percentage Encrypted: 100.0%
    Encryption Method:    XTS-AES 256
    Protection Status:    Protection On
    Lock Status:          Unlocked
    Identification Field: Unknown
    Key Protectors:       
        TPM
        Numerical Password

--- 09 SYSTEM FILES ----------------------------------------------------------

C:\>dism /online /cleanup-image /checkhealth

Deployment Image Servicing and Management tool
Version: 10.0.26100.5074

Image Version: 10.0.26200.8655

No component store corruption detected.
The operation completed successfully.

C:\>sfc /verifyonly

Beginning system scan.  This process will take some time.

Beginning verification phase of system scan.
Verification 100% complete.

Windows Resource Protection did not find any integrity violations.

--- 10 PROBLEM DEVICES -------------------------------------------------------

C:\>pnputil /enum-devices /problem
Microsoft PnP Utility

No devices were found on the system.

--- 11 SERVICES --------------------------------------------------------------

C:\>sc query CcmExec

SERVICE_NAME: CcmExec 
        TYPE               : 10  WIN32_OWN_PROCESS  
        STATE              : 4  RUNNING 
                                (STOPPABLE, NOT_PAUSABLE, ACCEPTS_PRESHUTDOWN)
        WIN32_EXIT_CODE    : 0  (0x0)
        SERVICE_EXIT_CODE  : 0  (0x0)
        CHECKPOINT         : 0x0
        WAIT_HINT          : 0x0

C:\>sc query Sense

SERVICE_NAME: Sense 
        TYPE               : 10  WIN32_OWN_PROCESS  
        STATE              : 4  RUNNING 
                                (NOT_STOPPABLE, NOT_PAUSABLE, ACCEPTS_PRESHUTDOWN)
        WIN32_EXIT_CODE    : 0  (0x0)
        SERVICE_EXIT_CODE  : 0  (0x0)
        CHECKPOINT         : 0x0
        WAIT_HINT          : 0x0

C:\>sc query WinDefend

SERVICE_NAME: WinDefend 
        TYPE               : 10  WIN32_OWN_PROCESS  
        STATE              : 4  RUNNING 
                                (NOT_STOPPABLE, NOT_PAUSABLE, ACCEPTS_PRESHUTDOWN)
        WIN32_EXIT_CODE    : 0  (0x0)
        SERVICE_EXIT_CODE  : 0  (0x0)
        CHECKPOINT         : 0x0
        WAIT_HINT          : 0x0

C:\>sc query Spooler

SERVICE_NAME: Spooler 
        TYPE               : 110  WIN32_OWN_PROCESS  (interactive)
        STATE              : 4  RUNNING 
                                (STOPPABLE, NOT_PAUSABLE, IGNORES_SHUTDOWN)
        WIN32_EXIT_CODE    : 0  (0x0)
        SERVICE_EXIT_CODE  : 0  (0x0)
        CHECKPOINT         : 0x0
        WAIT_HINT          : 0x0

--- 12 GROUP POLICY ----------------------------------------------------------

C:\>gpresult /r /scope computer

Microsoft (R) Windows (R) Operating System Group Policy Result tool v2.0
© Microsoft Corporation. All rights reserved.

Created on 7/15/2026 at 1:05:22 PM

RSOP data for  on MUN-PM2-W03 : Logging Mode
--------------------------------------------

OS Configuration:            Member Workstation
OS Version:                  10.0.26200
Site Name:                   Munising
Roaming Profile:             
Local Profile:               
Connected over a slow link?: No

COMPUTER SETTINGS
------------------
    CN=MUN-PM2-W03,OU=PM2,OU=Workstations,DC=corp,DC=grandsablepaper,DC=com
    Last time Group Policy was applied: 7/15/2026 at 11:51:18 AM
    Group Policy was applied from:      MUN-DC01.corp.grandsablepaper.com
    Group Policy slow link threshold:   500 kbps
    Domain Name:                        GSP
    Domain Type:                        Windows 2008 or later

    Applied Group Policy Objects
    -----------------------------
        GSP-Shared-Lockdown
        GSP-WS-Baseline
        GSP-WS-BitLocker
        GSP-WS-Defender
        GSP-WS-WindowsUpdate
        Default Domain Policy

    The following GPOs were not applied because they were filtered out
    -------------------------------------------------------------------
        Local Group Policy
            Filtering:  Not Applied (Empty)

--- 13 PRINTERS --------------------------------------------------------------

C:\>powershell -NoProfile -Command "Get-Printer | Format-Table Name,Type,DriverName,PrinterStatus -AutoSize"

Name                   Type       DriverName                  PrinterStatus
----                   ----       ----------                  -------------
\\mun-prt01\PM2-LJ01   Connection HP Universal Printing PCL 6        Normal
Microsoft Print to PDF Local      Microsoft Print To PDF             Normal

--- 14 SOFTWARE --------------------------------------------------------------

C:\>powershell -NoProfile -Command "Get-ItemProperty HKLM:\Software\Microsoft\Windows\CurrentVersion\Uninstall\*,HKLM:\Software\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall\* | Where-Object DisplayName | Sort-Object DisplayName | Format-Table DisplayName,DisplayVersion -AutoSize"

DisplayName                                                        DisplayVersion
-----------                                                        --------------
Adobe Acrobat (64-bit)                                             26.001.20188
Configuration Manager Client                                       5.00.9141.1011
Dell Command | Update                                              5.5.0
Microsoft 365 Apps for enterprise - en-us                          16.0.19822.20214
Microsoft Edge                                                     150.0.3921.41
Microsoft Visual C++ 2015-2022 Redistributable (x64) - 14.44.35211 14.44.35211.0
Microsoft Visual C++ 2015-2022 Redistributable (x86) - 14.44.35211 14.44.35211.0
RollTrack Client                                                   6.4.2

--- 15 ROLLTRACK CONNECTION --------------------------------------------------

C:\>powershell -NoProfile -Command "Test-NetConnection mun-rolltrk01 -Port 8443"

ComputerName     : mun-rolltrk01
RemoteAddress    : 10.20.0.45
RemotePort       : 8443
InterfaceAlias   : Ethernet
SourceAddress    : 10.20.41.113
TcpTestSucceeded : True

--- 16 DISK ------------------------------------------------------------------

C:\>powershell -NoProfile -Command "Get-Volume C | Format-Table DriveLetter,FileSystemLabel,FileSystem,HealthStatus,SizeRemaining,Size -AutoSize"

DriveLetter FileSystemLabel FileSystem HealthStatus SizeRemaining      Size
----------- --------------- ---------- ------------ -------------      ----
          C Windows         NTFS       Healthy           176.3 GB 237.23 GB

C:\>dir C:\ /AD /B
inetpub
Dell
PerfLogs
Program Files
Program Files (x86)
Users
Windows

--- END MUN-PM2-W03 Wed 07/15/2026 13:05:27 ----------------------------------


==============================================================================
verify.cmd v2.3   MUN-PM2-W04   Wed 07/15/2026 13:20:48   GSP\adm-progers
==============================================================================

--- 01 NAME AND DOMAIN -------------------------------------------------------

C:\>hostname
MUN-PM2-W04

C:\>systeminfo | findstr /B /C:"Host Name" /C:"OS Name" /C:"OS Version" /C:"System Model" /C:"Total Physical" /C:"Domain"
Host Name:                     MUN-PM2-W04
OS Name:                       Microsoft Windows 11 Enterprise
OS Version:                    10.0.26200 N/A Build 26200
System Model:                  OptiPlex Micro 7020
Total Physical Memory:         16,069 MB
Domain:                        corp.grandsablepaper.com

--- 02 OS BUILD --------------------------------------------------------------

C:\>ver

Microsoft Windows [Version 10.0.26200.8655]

--- 03 ACTIVATION ------------------------------------------------------------

C:\>cscript //nologo %windir%\System32\slmgr.vbs /xpr
Windows(R), Enterprise edition:
    Volume activation will expire 1/10/2027 2:10:51 PM

C:\>cscript //nologo %windir%\System32\slmgr.vbs /dli
Name: Windows(R), Enterprise edition
Description: Windows(R) Operating System, VOLUME_KMSCLIENT channel
Partial Product Key: 2YT43
License Status: Licensed
Volume activation expiration: 257810 minute(s) (180 day(s))
Configured Activation Type: All

Most recent activation information:
Key Management Service client information
    KMS machine name from DNS: mun-kms01.corp.grandsablepaper.com:1688
    KMS machine IP address: 10.20.0.31
    Activation interval: 120 minutes
    Renewal interval: 10080 minutes

--- 04 IP CONFIGURATION ------------------------------------------------------

C:\>ipconfig /all

Windows IP Configuration

   Host Name . . . . . . . . . . . . . : MUN-PM2-W04
   Primary Dns Suffix  . . . . . . . . : corp.grandsablepaper.com
   Node Type . . . . . . . . . . . . . : Hybrid
   IP Routing Enabled. . . . . . . . . : No
   WINS Proxy Enabled. . . . . . . . . : No
   DNS Suffix Search List. . . . . . . : corp.grandsablepaper.com

Ethernet adapter Ethernet:

   Connection-specific DNS Suffix  . . : corp.grandsablepaper.com
   Description . . . . . . . . . . . . : Intel(R) Ethernet Connection (17) I219-LM
   Physical Address  . . . . . . . . . : A4-BB-6D-58-56-15
   DHCP Enabled. . . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . . : Yes
   IPv4 Address. . . . . . . . . . . . : 10.20.41.114(Preferred)
   Subnet Mask . . . . . . . . . . . . : 255.255.255.0
   Lease Obtained. . . . . . . . . . . : Wednesday, July 15, 2026 6:36:46 AM
   Lease Expires . . . . . . . . . . . : Thursday, July 23, 2026 6:36:46 AM
   Default Gateway . . . . . . . . . . : 10.20.41.1
   DHCP Server . . . . . . . . . . . . : 10.20.0.21
   DNS Servers . . . . . . . . . . . . : 10.20.0.11
                                        10.20.0.12
   NetBIOS over Tcpip. . . . . . . . . : Enabled

Wireless LAN adapter Wi-Fi:

   Media State . . . . . . . . . . . . : Media disconnected
   Connection-specific DNS Suffix  . . : 
   Description . . . . . . . . . . . . : Intel(R) Wi-Fi 6E AX211 160MHz
   Physical Address  . . . . . . . . . : F4-7B-09-A1-E1-36
   DHCP Enabled. . . . . . . . . . . . : Yes
   Autoconfiguration Enabled . . . . . : Yes

--- 05 LINK ------------------------------------------------------------------

C:\>powershell -NoProfile -Command "Get-NetAdapter -Physical | Format-Table Name,Status,LinkSpeed,InterfaceDescription -AutoSize"

Name     Status       LinkSpeed InterfaceDescription
----     ------       --------- --------------------
Ethernet Up           1 Gbps    Intel(R) Ethernet Connection (17) I219-LM
Wi-Fi    Disconnected 0 bps     Intel(R) Wi-Fi 6E AX211 160MHz

--- 06 DOMAIN TRUST ----------------------------------------------------------

C:\>nltest /sc_verify:corp.grandsablepaper.com
Flags: b0 HAS_IP  HAS_TIMESERV 
Trusted DC Name \\MUN-DC01.corp.grandsablepaper.com 
Trusted DC Connection Status Status = 0 0x0 NERR_Success
Trust Verification Status = 0 0x0 NERR_Success
The command completed successfully

--- 07 TIME ------------------------------------------------------------------

C:\>w32tm /query /status
Leap Indicator: 0(no warning)
Stratum: 4 (secondary reference - syncd by (S)NTP)
Precision: -23 (119.209ns per tick)
Root Delay: 0.0359685s

… (the rest is in the original file)
```
