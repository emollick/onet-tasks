# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Corvane\_7.3\_Windows\_Deployment\_Guide.pdf

[Open the file](inputs/Corvane_7.3_Windows_Deployment_Guide.pdf) · PDF, 11 KB

```
--- page 1 of 4 ---
Corvane Endpoint Firewall 7.3  Windows Deployment Guide  Rev. D
1
Corvane Endpoint Firewall 7.3
Windows Deployment Guide
Covers releases 7.3.0, 7.3.1 and 7.3.2. Document CEF-73-WDG, revision D, August 2026.
This guide is for administrators who install the Corvane Endpoint Firewall agent on Windows PCs with a
software deployment tool. For console setup and policy design, see the Manager Administration Guide.
1. Before you install
Supported Windows versions
Windows
Minimum version
Minimum build
Windows 11 Pro, Enterprise, Education
22H2
22621
Windows 10 Enterprise, Education
22H2
19045
Windows 10 Enterprise LTSC
LTSC 2021 (21H2)
19044
Windows 11 21H2 (build 22000), Windows 10 LTSC 2019 (build 17763) and all earlier versions are not
supported. The installer stops with return code 1633 on an unsupported version or processor. The 7.3
agent is for x64 processors only. An ARM64 agent is planned for release 7.5.
Hardware and software
Item
Requirement
Memory
4 GB or more
Free disk space
3 GB or more on the system drive. The agent uses about 900 MB, and
the rest is for installer working files and local logs
Microsoft Visual C++ 2015-2022
Redistributable (x64)
14.38 or later. The agent installer checks for it but does not install it
Rights
Local administrator or SYSTEM
Network
From
To
Port
Used for
Agent
Corvane Manager
TCP 8443 (TLS 1.2 or 1.3)
Enrollment, policy, status,
updates
Agent
ocsp.corvanenetworks.com
TCP 80
Certificate checks
(optional)
The agent starts every connection. No inbound port is needed on the PC. TLS inspection must not be
applied to agent traffic.

--- page 2 of 4 ---
Corvane Endpoint Firewall 7.3  Windows Deployment Guide  Rev. D
2
Other firewall products
Remove any other third-party host firewall first. Two filter drivers cannot be loaded at the same time. If
the installer finds another vendor's filter driver loaded, it stops with return code 1603 and writes
CVA-1102 to the MSI log. Some products unload their driver when they are removed. Others need a
restart before the driver is gone.
Windows Defender Firewall can stay on. See WINFW in section 3.
2. Package files
Release
File
Product code
7.3.0
CorvaneEndpoint-7.3.0-x64.msi
{3F9A6D10-52BE-4C7B-A4E1-07C1D8E27300}
7.3.1
CorvaneEndpoint-7.3.1-x64.msi
{3F9A6D10-52BE-4C7B-A4E1-07C1D8E27301}
7.3.2
CorvaneEndpoint-7.3.2-x64.msi
{3F9A6D10-52BE-4C7B-A4E1-07C1D8E27302}
The MSI is signed by Corvane Networks, Inc. Check the signature or the published SHA-256 hash before
you run it. A later release can be installed over an earlier one. An earlier release cannot be installed over
a later one.
3. Silent installation
Install with Windows Installer (msiexec.exe). Property names are in capitals. Property values are not
case sensitive.
msiexec /i CorvaneEndpoint-7.3.2-x64.msi /qn /norestart
   MANAGER=<host>:8443 GROUPKEY=<key> MODE=<mode> WINFW=<setting>
   /l*v <log file>
Property
Values
Default
What it does
MANAGER
host:port
none, required
The Corvane Manager the agent enrolls with
GROUPKEY
key from the console
none
Puts the PC in a console group at enrollment. With
no key, the PC goes in Unassigned and gets no
policy until an administrator moves it. A group key is
not a password. It only chooses the group
MODE
ENFORCE,
MONITOR
ENFORCE
MONITOR logs what the policy would block and lets
it through. The mode can be changed later from the
console
WINFW
MANAGE, KEEP
MANAGE
MANAGE turns the Windows Defender Firewall
profiles off once the Corvane filter is running. KEEP
leaves them as they are. Use KEEP with
MODE=MONITOR, because the agent blocks
nothing in that mode
TRAYICON
1, 0
1
Shows the status icon to users
PROXY
host:port
none
Only where the agent cannot reach the Manager
directly

--- page 3 of 4 ---
Corvane Endpoint Firewall 7.3  Windows Deployment Guide  Rev. D
3
Property
Values
Default
What it does
INSTALLDIR
path
C:\Program Files\
Corvane\Endpoint
Program folder
Return codes
Code
Meaning
What to do
0
Installed. Protection is running
Nothing
3010
Installed. Restart needed to finish
Restart when convenient. The services run, but web filtering
starts after the restart. Expect this code on a PC where
another firewall has been removed since the last restart
1603
Installation failed and was rolled back
See the MSI log. CVA-1102: another filter driver is loaded.
CVA-1107: Visual C++ runtime missing or too old.
CVA-1115: not enough disk space
1618
Another installation is in progress
Wait and try again
1633
Windows version or processor not
supported
See section 1
1638
The same or a later release is already
installed
Nothing
4. Checking the installation
What
Where
Services
CorvaneAgent (Corvane Endpoint Agent), automatic start, and CorvaneFilter (filter driver
service), system start. Both should be running. Allow up to 60 seconds after the installer finishes
Registry
HKLM\SOFTWARE\Corvane\Endpoint. Version (7.3.2), Group, Mode, LastCheckIn (UTC, ISO
8601). These are in the 64-bit view of the registry
Agent log
C:\ProgramData\Corvane\Endpoint\Logs\agent.log
The command-line tool reports the same information and sets an exit code that scripts can read:
"C:\Program Files\Corvane\Endpoint\cvctl.exe" status
cvctl exit code
Meaning
0
Running and enrolled
1
Agent service is not running
2
Running, not enrolled yet. The agent tries again every 15 minutes without help
3
Agent is running but the filter driver is not loaded
Enrollment normally takes less than two minutes.

--- page 4 of 4 ---
Corvane Endpoint Firewall 7.3  Windows Deployment Guide  Rev. D
4
5. Updating and removing
Enrolled agents can be updated from the console (Devices, Update agent) or by installing a later MSI.
Settings and group are kept.
To remove the agent, use msiexec /x with the product code. If uninstall protection is on in the policy, turn
it off for the PC in the console first. Removal does not change the state of the Windows Defender
Firewall.
6. Known issues in 7.3
Issue
Releases
Note
Agent service can take several minutes to start on PCs
with 8 GB of memory or less
7.3.0
Fixed in 7.3.1
USB-to-serial adapters drop out when the filter driver
loads
7.3.0, 7.3.1
Fixed in 7.3.2
Tray icon is blank at 225% display scaling
All 7.3
Display only
Microsoft Visual C++ installer returns 1638 when a later
runtime is present
All 7.3
Not an error. The later runtime
meets the requirement
7. Release history
Release
Date
Main changes
7.3.2
August 19, 2026
USB-to-serial fix. Smaller log files. Security updates
7.3.1
July 8, 2026
Faster service start. Console update fixes
7.3.0
May 20, 2026
First 7.3 release. Monitor mode. Windows 11 25H2 support
```

## Corvane\_pilot\_notes.docx

[Open the file](inputs/Corvane_pilot_notes.docx) · Word document, 38 KB

#### Corvane pilot notes

Jack Yoshida, September 4, 2026. Pilot ran August 24 to September 3 on 12 PCs: 10 at headquarters and 2 at the Irving plant (RM101). All done by hand or from a test collection, with 7.3.0. All 12 are healthy in the console. Delia updates the pilot PCs to 7.3.2 from the console, so leave those alone.

##### PCs

| PC         | Build | Brightwall | Date   | How it went                                                      |
|------------|-------|------------|--------|------------------------------------------------------------------|
| HQ-NET-L03 | 26100 | 5.8.1      | Aug 24 | Fine                                                             |
| HQ-NET-L07 | 26100 | 5.8.1      | Aug 24 | Fine                                                             |
| HQ-HD-D02  | 22631 | 5.8.1      | Aug 25 | Stopped with 1603 first time. Visual C++ runtime was too old     |
| HQ-HD-D05  | 22631 | 5.8.1      | Aug 25 | Same, put the runtime on first and it went                       |
| HQ-ACC-D11 | 19045 | 5.6.0      | Aug 26 | Fine                                                             |
| HQ-ACC-D14 | 19045 | 5.2.3      | Aug 26 | Stopped with 1603, old driver still loaded. Fine after a restart |
| HQ-ACC-D19 | 26100 | 5.8.1      | Aug 27 | Fine                                                             |
| HQ-LAB-D01 | 19044 | 5.2.3      | Aug 27 | Removed 5.2, restarted, then Corvane. Clean                      |
| HQ-LAB-D02 | 26100 | none       | Aug 27 | No Brightwall on it. Clean, no restart                           |
| HQ-LAB-D03 | 26100 | 5.8.1      | Aug 31 | Scale indicator test rig, see below                              |
| RM101-OFC1 | 26100 | 5.8.1      | Sept 2 | Fine                                                             |
| RM101-DSP2 | 26100 | 5.8.1      | Sept 3 | Fine                                                             |

##### Taking Brightwall off

| Version | How                                                                       | Comes back with | Then                                                                         |
|---------|---------------------------------------------------------------------------|-----------------|------------------------------------------------------------------------------|
| 5.8.1   | msiexec /x {6E0B7C52-41D8-4F0A-9B63-D2A7185CF581} /qn /norestart          | 3010            | Driver unloads by itself. Corvane can go straight on, one restart at the end |
| 5.6.0   | msiexec /x {B1F4D8A3-7C26-4E95-8A10-53E9C07D5600} /qn /norestart          | 3010            | Same as 5.8.1                                                                |
| 5.2.3   | "C:\Program Files (x86)\Brightwall\Client\bwremove.exe" /silent /noreboot | 10              | Driver stays loaded until a restart. Corvane will not go on before it        |

Brightwall turns Windows Firewall off when it installs and does not turn it back on when it leaves. Turn all three profiles back on as soon as Brightwall is off. On the 5.2 PCs that has to happen before the restart, so the PC isn't sitting there with nothing on it.

##### Other things I ran into

- Scale PCs need the CRM-SCALE group. In a normal group the scale indicator traffic (TCP 10001) gets flagged, and it would be blocked once we go to Enforce. With CRM-SCALE the test rig printed tickets fine, and Windows Firewall being on didn't bother it.

- The first check-in took anywhere from 20 seconds to 2 minutes. If the WAN is down the agent keeps trying on its own, so I wouldn't call that a failed install. Just log it.

- The computer name doesn't always tell you the site. There are a few old names out there (KATYDSP and so on). Go by the inventory.

- If a PC hasn't been active in the 30 days before the inventory, I'd hold it until Sergio Dominguez has laid eyes on it. We chased two dead ones for a day in the pilot.

##### Timing for ConfigMgr

- About 15 minutes a PC with the restart, 30 for one coming off 5.2. Start no later than 45 minutes before the window closes.

- Where only one scale can be down at a time, start the second one an hour after the first.

- The deadline is the start time. Set the available time to noon the day before the install night so the files are already down. For LTE sites make it noon three days before.

## Install-Brightwall58.ps1

[Open the file](inputs/Install-Brightwall58.ps1) · PS1 file, 5 KB

```
<#
  Install-Brightwall58.ps1
  Brightwall Client Firewall 5.8.1 for plant PCs
  Mark Mensah, Network Support    2025-08-11  first version
                                  2025-08-19  added -Resume for PCs coming from 5.2
                                  2025-09-03  exit 0 if 5.8 is already on

  ConfigMgr PACKAGE/PROGRAM, not an application. Runs as SYSTEM, hidden, whether or not
  anyone is logged on. Command line on the program:
    powershell.exe -NoProfile -ExecutionPolicy Bypass -File Install-Brightwall58.ps1

  Exit codes (use the same ones on every network client package so reports line up)
    0      done, nothing more to do
    3010   done so far, restart needed. ConfigMgr restarts the PC, the script does not.
           Only exception is the -Resume pass: ConfigMgr is not watching by then, so if
           that pass needs a restart it does its own, once.
    60001  package file missing or wrong
    60002  PC not suitable (Windows build, disk space)
    60003  old product would not come off
    60004  installer failed (installer's own code is in the log)
    60005  installed but not running properly

  Logs go in C:\ProgramData\CaddoRidge\Logs, one script log and one MSI log per product.
#>
param([switch]$Resume)

$ErrorActionPreference = 'Stop'

# ConfigMgr starts package programs in 32-bit PowerShell. Go again in 64-bit or the
# registry reads land in WOW6432Node.
if ($env:PROCESSOR_ARCHITEW6432) {
    $ps64 = Join-Path $env:WINDIR 'sysnative\WindowsPowerShell\v1.0\powershell.exe'
    $argList = @('-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', "`"$PSCommandPath`"")
    if ($Resume) { $argList += '-Resume' }
    $p = Start-Process -FilePath $ps64 -ArgumentList $argList -Wait -PassThru -WindowStyle Hidden
    exit $p.ExitCode
}

$LogDir   = 'C:\ProgramData\CaddoRidge\Logs'
$StageDir = 'C:\Program Files\CaddoRidge\Deploy\Brightwall58'   # admins only, not ProgramData
$TaskName = 'CRM-Brightwall58-Resume'
$Msi      = 'BrightwallClient-5.8.1-x64.msi'
$Code58   = '{6E0B7C52-41D8-4F0A-9B63-D2A7185CF581}'
$Remove52 = 'C:\Program Files (x86)\Brightwall\Client\bwremove.exe'

New-Item -Path $LogDir -ItemType Directory -Force | Out-Null
$Log = Join-Path $LogDir 'Install-Brightwall58.log'

function Write-Log([string]$Text) {
    $line = '{0:yyyy-MM-dd HH:mm:ss}  {1}' -f (Get-Date), $Text
    Add-Content -Path $Log -Value $line
}

function Exit-Script([int]$Code, [string]$Text) {
    Write-Log "$Text  Exit $Code"
    exit $Code
}

function Invoke-Quiet([string]$File, [string[]]$Arguments) {
    Write-Log "Run: $File $($Arguments -join ' ')"
    $p = Start-Process -FilePath $File -ArgumentList $Arguments -Wait -PassThru -WindowStyle Hidden
    Write-Log "Returned $($p.ExitCode)"
    return $p.ExitCode
}

function Register-Resume {
    # Copy the package somewhere that survives a ccmcache clean-up, then run again at startup
    New-Item -Path $StageDir -ItemType Directory -Force | Out-Null
    if ($PSScriptRoot -ne $StageDir) { Copy-Item "$PSScriptRoot\*" $StageDir -Recurse -Force }
    $cmd = "-NoProfile -ExecutionPolicy Bypass -File `"$StageDir\Install-Brightwall58.ps1`" -Resume"
    $act = New-ScheduledTaskAction -Execute 'powershell.exe' -Argument $cmd
    $trg = New-ScheduledTaskTrigger -AtStartup
    $prn = New-ScheduledTaskPrincipal -UserId 'SYSTEM' -RunLevel Highest
    Register-ScheduledTask -TaskName $TaskName -Action $act -Trigger $trg -Principal $prn -Force | Out-Null
    Write-Log "Startup task $TaskName registered"
}

function Remove-Resume {
    Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false -ErrorAction SilentlyContinue
}

Write-Log "---- Start on $env:COMPUTERNAME, resume=$Resume ----"
if ($Resume) { Remove-Resume }      # one go only, never a loop

if (Test-Path "HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall\$Code58") {
    Exit-Script 0 'Brightwall 5.8.1 is already on.'
}

if (-not (Test-Path "$PSScriptRoot\$Msi")) { Exit-Script 60001 "$Msi is not in the package." }

$free = (Get-CimInstance Win32_LogicalDisk -Filter "DeviceID='C:'").FreeSpace / 1GB
if ($free -lt 1) { Exit-Script 60002 ('Only {0:N1} GB free on C:.' -f $free) }

# 5.2 has its own uninstaller and has to restart before 5.8 goes on. 5.6 is upgraded by the MSI.
if (Test-Path $Remove52) {
    if ($Resume) { Exit-Script 60003 'Brightwall 5.2 is still here after the restart.' }
    $rc = Invoke-Quiet $Remove52 @('/silent', '/noreboot')
    if ($rc -notin 0, 10) { Exit-Script 60003 "bwremove returned $rc." }
    Register-Resume
    Exit-Script 3010 'Brightwall 5.2 removed, 5.8.1 goes on after the restart.'
}

# Brightwall turns the Windows Firewall profiles off by itself at the end of this
$rc = Invoke-Quiet 'msiexec.exe' @('/i', "`"$PSScriptRoot\$Msi`"", '/qn', '/norestart',
        'SERVER=bw-mgr.caddoridgematerials.com', '/l*v', "`"$LogDir\Brightwall58-msi.log`"")
if ($rc -notin 0, 3010, 1641) { Exit-Script 60004 "msiexec returned $rc." }

$svc = Get-Service -Name 'BrightwallClient' -ErrorAction SilentlyContinue
if (-not $svc -or $svc.Status -ne 'Running') { Exit-Script 60005 'BrightwallClient service is not running.' }

if ($rc -eq 0) { Exit-Script 0 'Brightwall 5.8.1 installed.' }
if ($Resume) {
    Write-Log 'Installed on the resume pass, restarting in 60 seconds.'
    & shutdown.exe /r /t 60 /c 'Network support is finishing an update. This PC restarts in one minute.'
    exit 0
}
Exit-Script 3010 'Brightwall 5.8.1 installed, restart needed.'
```

## package\_share\_listing.txt

[Open the file](inputs/package_share_listing.txt) · text, 2 KB

```
PS C:\Users\dwarren> cmd /c dir \\crmcm01\sources$\Security\Corvane\7.3.2
 Volume in drive \\crmcm01\sources$ is SOURCES
 Volume Serial Number is 8C41-27EE

 Directory of \\crmcm01\sources$\Security\Corvane\7.3.2

08/27/2026  02:15 PM    <DIR>          .
08/27/2026  02:15 PM    <DIR>          ..
08/27/2026  02:14 PM       418,906,112 CorvaneEndpoint-7.3.2-x64.msi
08/27/2026  02:15 PM        25,635,768 vc_redist.x64.exe
               2 File(s)   444,541,880 bytes
               2 Dir(s)  1,206,448,324,608 bytes free

PS C:\Users\dwarren> Get-ChildItem \\crmcm01\sources$\Security\Corvane\7.3.2 | Get-FileHash -Algorithm SHA256 | Format-List Hash,@{n='File';e={Split-Path $_.Path -Leaf}}

Hash : 2CFD9733128B8E3FBF00EB7935DF746E1FD8FA9C43EA9522F45129831F047DA1
File : CorvaneEndpoint-7.3.2-x64.msi

Hash : F65CAFA1D845E4F8ABB33DEDBB902E1683A31241D3F0E0B7AE4A174BBBE24A9C
File : vc_redist.x64.exe

PS C:\Users\dwarren> Get-ChildItem \\crmcm01\sources$\Security\Corvane\7.3.2 -Include *.msi,*.exe -Recurse | Get-AuthenticodeSignature | Format-List @{n='File';e={Split-Path $_.Path -Leaf}},Status,@{n='Signer';e={$_.SignerCertificate.Subject}}

File   : CorvaneEndpoint-7.3.2-x64.msi
Status : Valid
Signer : CN="Corvane Networks, Inc.", O="Corvane Networks, Inc.", L=Raleigh, S=North Carolina, C=US

File   : vc_redist.x64.exe
Status : Valid
Signer : CN=Microsoft Corporation, O=Microsoft Corporation, L=Redmond, S=Washington, C=US

PS C:\Users\dwarren> (Get-Item \\crmcm01\sources$\Security\Corvane\7.3.2\vc_redist.x64.exe).VersionInfo.FileVersion
14.44.35211.0
```

## plant\_pcs\_2026-09-08.csv

[Open the file](inputs/plant_pcs_2026-09-08.csv) · CSV table, 21 KB

| Name | SiteCode | Role | Manufacturer | Model | SerialNumber | OS | OSBuild | Architecture | MemoryGB | FreeSpaceC\_GB | IPv4Address | LastActive | HostFirewall | HostFirewallVersion | Obsolete |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AG201-DSP1 | AG201 | Dispatch | Dell Inc. | OptiPlex XE4 | C4G9PZ3 | Microsoft Windows 11 Enterprise | 22631 | x64 | 16 | 303.9 | 10.21.201.49 | 9/8/2026 3:10 AM | Brightwall Client Firewall | 5.6.0 | No |
| AG201-OFC1 | AG201 | Office | Dell Inc. | OptiPlex 3070 | 9R2VS63 | Microsoft Windows 10 Enterprise LTSC | 19044 | x64 | 8 | 13.0 | 10.21.201.70 | 9/8/2026 4:49 AM | Brightwall Client Firewall | 5.8.1 | No |
| AG201-OFC2 | AG201 | Office | Dell Inc. | OptiPlex 3070 | 8QDJRP3 | Microsoft Windows 10 Enterprise | 19045 | x64 | 8 | 13.1 | 10.21.201.79 | 7/29/2026 7:08 AM | Brightwall Client Firewall | 5.6.0 | No |
| AG201-QCL1 | AG201 | QC Lab | Microsoft Corporation | Surface Pro 11 | 0F3B1XK24411GV | Microsoft Windows 11 Enterprise | 26100 | ARM64 | 16 | 116.1 | 10.21.201.92 | 9/8/2026 5:48 AM | Brightwall Client Firewall | 5.8.1 | No |
| AG201-SCL1 | AG201 | Scale | Dell Inc. | OptiPlex 7090 | G884963 | Microsoft Windows 11 Enterprise | 22631 | x64 | 16 | 194.4 | 10.21.201.35 | 9/8/2026 5:16 AM | Brightwall Client Firewall | 5.8.1 | No |
| SCALE-BPQ2 | AG201 | Scale | Dell Inc. | Pro Micro QCM1250 | ZYRVXY3 | Microsoft Windows 11 Enterprise | 26100 | x64 | 16 | 251.1 | 10.21.201.40 | 9/8/2026 3:53 AM | Brightwall Client Firewall | 5.8.1 | No |
| AG205-DSP1 | AG205 | Dispatch | Dell Inc. | OptiPlex XE4 | P2BXZ43 | Microsoft Windows 11 Enterprise | 26100 | x64 | 16 | 224.5 | 10.22.205.52 | 9/8/2026 5:06 AM | Brightwall Client Firewall | 5.6.0 | No |
| AG205-OFC1 | AG205 | Office | Dell Inc. | OptiPlex XE3 | P24M473 | Microsoft Windows 10 Enterprise LTSC | 19044 | x64 | 8 | 45.6 | 10.22.205.76 | 9/8/2026 6:46 AM | Brightwall Client Firewall | 5.8.1 | No |
| AG205-QCL1 | AG205 | QC Lab | Dell Inc. | OptiPlex 3070 | VW93K83 | Microsoft Windows 10 Enterprise | 19045 | x64 | 8 | 41.8 | 10.22.205.93 | 9/8/2026 4:38 AM | Brightwall Client Firewall | 5.8.1 | No |
| AG205-SCL1 | AG205 | Scale | Dell Inc. | OptiPlex Micro 7010 | DY3YTR3 | Microsoft Windows 11 Enterprise | 26100 | x64 | 32 | 54.8 | 10.22.205.33 | 9/7/2026 8:36 AM | Brightwall Client Firewall | 5.8.1 | No |
| AG205-SCL2 | AG205 | Scale | Dell Inc. | OptiPlex XE3 | PVXYPG3 | Microsoft Windows 10 Enterprise LTSC | 19044 | x64 | 8 | 13.2 | 10.22.205.39 | 9/8/2026 3:22 AM | Brightwall Client Firewall | 5.2.3 | No |
| AG209-DSP1 | AG209 | Dispatch | Dell Inc. | OptiPlex Micro 7010 | P17PDF3 | Microsoft Windows 11 Enterprise | 26100 | x64 | 16 | 194.2 | 10.25.209.56 | 9/8/2026 6:48 AM | Brightwall Client Firewall | 5.8.1 | No |
| AG209-OFC1 | AG209 | Office | Dell Inc. | OptiPlex XE4 | 62VGY53 | Microsoft Windows 11 Enterprise | 22631 | x64 | 32 | 293.4 | 10.25.209.70 | 9/8/2026 3:00 AM | Brightwall Client Firewall | 5.2.3 | No |
| AG209-SCL1 | AG209 | Scale | Dell Inc. | Pro Micro QCM1250 | H9XGQF3 | Microsoft Windows 11 Enterprise | 26100 | x64 | 32 | 266.6 | 10.25.209.35 | 9/8/2026 5:41 AM | Brightwall Client Firewall | 5.6.0 | No |
| AG209-SCL2 | AG209 | Scale | Dell Inc. | OptiPlex XE3 | 8J2V293 | Microsoft Windows 10 Enterprise LTSC | 17763 | x64 | 8 | 29.5 | 10.25.209.41 | 9/6/2026 9:33 AM | Brightwall Client Firewall | 5.8.1 | No |
| CT301-DSP1 | CT301 | Dispatch | Dell Inc. | Pro Micro QCM1250 | 5C20M93 | Microsoft Windows 11 Enterprise | 26100 | x64 | 16 | 104.2 | 10.21.231.54 | 9/6/2026 1:39 PM | Brightwall Client Firewall | 5.8.1 | No |
| CT301-OFC1 | CT301 | Office | Dell Inc. | OptiPlex 7090 | NCH3LV3 | Microsoft Windows 11 Enterprise | 26100 | x64 | 16 | 292.4 | 10.21.231.74 | 9/8/2026 6:01 AM | Brightwall Client Firewall | 5.2.3 | No |
| CT301-SCL1 | CT301 | Scale | Dell Inc. | OptiPlex 3070 | 44V4CT3 | Microsoft Windows 10 Enterprise LTSC | 19044 | x64 | 8 | 109.3 | 10.21.231.30 | 9/8/2026 3:43 AM | Brightwall Client Firewall | 5.8.1 | No |
| CT301-SCL2 | CT301 | Scale | Dell Inc. | OptiPlex Micro 7010 | MZ1R453 | Microsoft Windows 11 Enterprise | 22631 | x64 | 16 | 132.4 | 10.21.231.39 | 9/8/2026 4:29 AM | Brightwall Client Firewall | 5.8.1 | No |
| CT304-DSP1 | CT304 | Dispatch | Dell Inc. | OptiPlex Micro 7010 | N8QJP73 | Microsoft Windows 11 Enterprise | 26100 | x64 | 16 | 240.5 | 10.23.234.53 | 9/8/2026 5:15 AM | Brightwall Client Firewall | 5.8.1 | No |
| CT304-OFC1 | CT304 | Office | Dell Inc. | OptiPlex 7060 | 18MVPC3 | Microsoft Windows 10 Enterprise | 19045 | x64 | 8 | 114.0 | 10.23.234.73 | 9/8/2026 5:43 AM | Brightwall Client Firewall | 5.8.1 | No |
| CT304-OFC2 | CT304 | Office | Dell Inc. | OptiPlex 3070 | PFZGD93 | Microsoft Windows 10 Enterprise | 19045 | x64 | 8 | 2.7 | 10.23.234.80 | 9/8/2026 4:39 AM | Brightwall Client Firewall | 5.6.0 | No |
| CT304-SCL1 | CT304 | Scale | Dell Inc. | OptiPlex 7060 | 1002L23 | Microsoft Windows 10 Enterprise LTSC | 19044 | x64 | 8 | 62.7 | 10.23.234.33 | 9/8/2026 3:51 AM | Brightwall Client Firewall | 5.8.1 | No |
| CT304-SCL2 | CT304 | Scale | Dell Inc. | OptiPlex 7090 | 11PYGR3 | Microsoft Windows 11 Enterprise | 26100 | x64 | 32 | 255.9 | 10.23.234.40 | 9/8/2026 6:58 AM | Brightwall Client Firewall | 5.6.0 | No |
| RM101-BAT1 | RM101 | Batch | Advantech | UNO-2484G | J4Z9QD3 | Microsoft Windows 10 Enterprise LTSC | 17763 | x64 | 8 | 21.7 | 10.21.1.136 | 9/8/2026 3:49 AM | Brightwall Client Firewall | 5.6.0 | No |
| RM101-DSP1 | RM101 | Dispatch | Dell Inc. | OptiPlex 7060 | TRYCVH3 | Microsoft Windows 10 Enterprise | 19045 | x64 | 8 | 101.9 | 10.21.1.52 | 9/4/2026 1:10 PM | Brightwall Client Firewall | 5.8.1 | No |
| RM101-DSP2 | RM101 | Dispatch | Dell Inc. | OptiPlex Micro 7010 | 4KL7113 | Microsoft Windows 11 Enterprise | 26100 | x64 | 16 | 161.1 | 10.21.1.63 | 9/8/2026 5:51 AM | Corvane Endpoint Firewall | 7.3.0 | No |
| RM101-OFC1 | RM101 | Office | Dell Inc. | OptiPlex Micro 7010 | R11F553 | Microsoft Windows 11 Enterprise | 26100 | x64 | 16 | 309.9 | 10.21.1.77 | 9/8/2026 4:23 AM | Corvane Endpoint Firewall | 7.3.0 | No |
| RM101-OFC2 | RM101 | Office | Dell Inc. | OptiPlex XE4 | JR2YLR3 | Microsoft Windows 11 Enterprise | 22631 | x64 | 16 | 114.2 | 10.21.1.81 | 5/27/2026 2:04 PM | Brightwall Client Firewall | 5.8.1 | No |
| RM101-QCL1 | RM101 | QC Lab | Dell Inc. | OptiPlex XE4 | P2BVGS3 | Microsoft Windows 11 Enterprise | 26100 | x64 | 16 | 159.3 | 10.21.1.97 | 9/8/2026 3:58 AM | Brightwall Client Firewall | 5.8.1 | No |
| RM101-SCL1 | RM101 | Scale | Dell Inc. | OptiPlex XE4 | 93PRCQ3 | Microsoft Windows 11 Enterprise | 22631 | x64 | 32 | 232.5 | 10.21.1.31 | 9/7/2026 2:37 PM | Brightwall Client Firewall | 5.6.0 | No |
| RM104-BAT1 | RM104 | Batch | Advantech | UNO-2484G | TL4YH53 | Microsoft Windows 10 Enterprise LTSC | 19044 | x64 | 8 | 94.2 | 10.21.4.137 | 9/8/2026 3:35 AM | Brightwall Client Firewall | 5.6.0 | No |
| RM104-DSP1 | RM104 | Dispatch | Dell Inc. | Pro Micro QCM1250 | VKLQBH3 | Microsoft Windows 11 Enterprise | 22631 | x64 | 32 | 125.6 | 10.21.4.50 | 9/8/2026 4:59 AM | Brightwall Client Firewall | 5.8.1 | No |
| RM104-OFC1 | RM104 | Office | Dell Inc. | OptiPlex Micro 7010 | B8KMZM3 | Microsoft Windows 11 Enterprise | 26100 | x64 | 16 | 282.5 | 10.21.4.77 | 9/8/2026 6:25 AM | Brightwall Client Firewall | 5.8.1 | No |
| RM104-OFC2 | RM104 | Office | Dell Inc. | OptiPlex XE4 | C22V9C3 | Microsoft Windows 11 Enterprise | 22631 | x64 | 16 | 253.6 | 10.21.4.79 | 9/8/2026 6:13 AM | Brightwall Client Firewall | 5.2.3 | No |
| RM104-SCL1 | RM104 | Scale | Dell Inc. | OptiPlex 3070 | ZMK6073 | Microsoft Windows 10 Enterprise LTSC | 19044 | x64 | 8 | 46.7 | 10.21.4.29 | 9/8/2026 3:02 AM | Brightwall Client Firewall | 5.8.1 | No |
| RM107-BAT1 | RM107 | Batch | Advantech | UNO-2484G | M0LR8S3 | Microsoft Windows 10 Enterprise LTSC | 19044 | x64 | 8 | 126.0 | 10.21.7.133 | 9/8/2026 6:24 AM | Brightwall Client Firewall | 5.6.0 | No |
| RM107-DSP1 | RM107 | Dispatch | Dell Inc. | OptiPlex XE3 | KHLPBF3 | Microsoft Windows 10 Enterprise LTSC | 19044 | x64 | 8 | 130.7 | 10.21.7.50 | 9/8/2026 3:55 AM | Brightwall Client Firewall | 5.8.1 | No |
| RM107-OFC1 | RM107 | Office | Dell Inc. | OptiPlex XE3 | 3FLP1H3 | Microsoft Windows 10 Enterprise LTSC | 17763 | x64 | 8 | 57.7 | 10.21.7.71 | 9/8/2026 3:15 AM | Brightwall Client Firewall | 5.8.1 | No |
| RM107-QCL1 | RM107 | QC Lab | Dell Inc. | Pro Micro QCM1250 | JSKXWF3 | Microsoft Windows 11 Enterprise | 26100 | x64 | 32 | 68.7 | 10.21.7.96 | 9/8/2026 6:03 AM | Brightwall Client Firewall | 5.8.1 | No |
| RM107-SCL1 | RM107 | Scale | Dell Inc. | OptiPlex 7060 | S0919C3 | Microsoft Windows 10 Enterprise LTSC | 19044 | x64 | 8 | 92.5 | 10.21.7.35 | 9/8/2026 3:03 AM | Brightwall Client Firewall | 5.8.1 | No |
| RM112-BAT1 | RM112 | Batch | Advantech | UNO-2484G | LNMZZ73 | Microsoft Windows 10 Enterprise LTSC | 17763 | x64 | 8 | 52.0 | 10.21.12.136 | 9/8/2026 4:52 AM | Brightwall Client Firewall | 5.6.0 | No |
| RM112-DSP1 | RM112 | Dispatch | Dell Inc. | OptiPlex 7060 | 2099MH3 | Microsoft Windows 10 Enterprise | 19045 | x64 | 8 | 52.4 | 10.21.12.49 | 9/5/2026 12:38 PM | Brightwall Client Firewall | 5.8.1 | No |
| RM112-OFC1 | RM112 | Office | Dell Inc. | Pro Micro QCM1250 | 2WRT2Q3 | Microsoft Windows 11 Enterprise | 26100 | x64 | 32 | 93.7 | 10.21.12.76 | 9/8/2026 6:50 AM | Brightwall Client Firewall | 5.8.1 | No |
| RM112-SCL1 | RM112 | Scale | Dell Inc. | OptiPlex 3070 | FWJ63M3 | Microsoft Windows 10 Enterprise LTSC | 19044 | x64 | 8 | 104.9 | 10.21.12.35 | 9/8/2026 4:03 AM | Brightwall Client Firewall | 5.2.3 | No |
| RM115-BAT1 | RM115 | Batch | Advantech | UNO-2484G | JXJ2Y03 | Microsoft Windows 10 Enterprise LTSC | 19044 | x64 | 8 | 46.4 | 10.21.15.135 | 9/8/2026 4:59 AM | Brightwall Client Firewall | 5.6.0 | No |
| RM115-BAT2 | RM115 | Batch | Advantech | UNO-2484G | 4H2J8F3 | Microsoft Windows 10 Enterprise LTSC | 19044 | x64 | 8 | 44.7 | 10.21.15.140 | 9/8/2026 3:38 AM | Brightwall Client Firewall | 5.6.0 | No |
| RM115-DSP1 | RM115 | Dispatch | Dell Inc. | Pro Micro QCM1250 | 5BLLBH3 | Microsoft Windows 11 Enterprise | 22631 | x64 | 32 | 199.8 | 10.21.15.51 | 9/8/2026 3:53 AM | Brightwall Client Firewall | 5.6.0 | No |
| RM115-DSP2 | RM115 | Dispatch | Dell Inc. | OptiPlex 3070 | 5JMDMF3 | Microsoft Windows 10 Enterprise | 19045 | x64 | 8 | 1.4 | 10.21.15.65 | 9/8/2026 4:22 AM | Brightwall Client Firewall | 5.8.1 | No |
| RM115-OFC1 | RM115 | Office | Dell Inc. | OptiPlex 7090 | 85SC5F3 | Microsoft Windows 11 Enterprise | 26100 | x64 | 32 | 52.2 | 10.21.15.69 | 9/8/2026 6:54 AM | Brightwall Client Firewall | 5.8.1 | No |
| RM115-OFC2 | RM115 | Office | Dell Inc. | Pro Micro QCM1250 | 6BKKFT3 | Microsoft Windows 11 Enterprise | 26100 | x64 | 16 | 199.0 | 10.21.15.84 | 9/8/2026 5:13 AM | Windows Defender Firewall |   | No |
| RM115-OFC2 | RM115 | Office | Dell Inc. | OptiPlex 3070 | CVB3463 | Microsoft Windows 10 Enterprise | 19045 | x64 | 8 | 21.7 | 10.21.15.85 | 6/11/2026 11:00 AM | Brightwall Client Firewall | 5.6.0 | Yes |
| RM115-SCL1 | RM115 | Scale | Dell Inc. | OptiPlex XE3 | 9MWWN83 | Microsoft Windows 10 Enterprise LTSC | 19044 | x64 | 8 | 109.6 | 10.21.15.37 | 9/8/2026 6:01 AM | Brightwall Client Firewall | 5.6.0 | No |
| HALTOM-PC3 | RM118 | Office | Dell Inc. | OptiPlex 7060 | RR55G93 | Microsoft Windows 10 Enterprise | 19045 | x64 | 8 | 38.3 | 10.21.18.77 | 9/8/2026 6:53 AM | Brightwall Client Firewall | 5.8.1 | No |
| RM118-BAT1 | RM118 | Batch | Advantech | UNO-2484G | WS20YP3 | Microsoft Windows 10 Enterprise LTSC | 17763 | x64 | 8 | 31.7 | 10.21.18.130 | 9/8/2026 6:25 AM | Brightwall Client Firewall | 5.6.0 | No |
| RM118-DSP1 | RM118 | Dispatch | Dell Inc. | OptiPlex XE4 | SSPXPG3 | Microsoft Windows 11 Enterprise | 22631 | x64 | 16 | 164.2 | 10.21.18.49 | 9/8/2026 6:43 AM | Brightwall Client Firewall | 5.2.3 | No |
| RM118-SCL1 | RM118 | Scale | Dell Inc. | Pro Micro QCM1250 | VWJ3JP3 | Microsoft Windows 11 Enterprise | 22631 | x64 | 32 | 93.1 | 10.21.18.35 | 9/8/2026 5:57 AM | Brightwall Client Firewall | 5.8.1 | No |
| RM131-BAT1 | RM131 | Batch | Advantech | UNO-2484G | BGHL1F3 | Microsoft Windows 10 Enterprise LTSC | 17763 | x64 | 8 | 98.5 | 10.22.31.133 | 9/8/2026 3:12 AM | Brightwall Client Firewall | 5.6.0 | No |
| RM131-DSP1 | RM131 | Dispatch | Dell Inc. | Pro Micro QCM1250 | GS33ZS3 | Microsoft Windows 11 Enterprise | 26100 | x64 | 16 | 117.4 | 10.22.31.53 | 9/8/2026 3:37 AM | Brightwall Client Firewall | 5.8.1 | No |

… (62 more rows in the original file)

## plant\_sites\_and\_windows.xlsx

[Open the file](inputs/plant_sites_and_windows.xlsx) · Excel workbook, 9 KB

**Sheet: Sites**

| Plants: hours and install windows, fall 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Times are local to the plant. A night is named for the evening it starts, so 01:00 on the night of Monday the 21st is early Tuesday the 22nd. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Site | Plant | City | State | Market | Time zone | Plant hours | Install window | Nights | Backup plant | Circuit (Mbps) | Local DP | Site phone | Notes |
| RM101 | Irving | Irving | TX | North Texas | Central | 04:00-18:00 | 19:00-02:30 | Mon-Thu | RM104 | Fiber 100 | Yes | 972-555-0114 | Two PCs done in the August pilot |
| RM104 | West Dallas | Dallas | TX | North Texas | Central | 04:00-18:00 | 19:00-02:30 | Mon-Thu | RM101 | Fiber 100 | No | 214-555-0127 |   |
| RM107 | Garland | Garland | TX | North Texas | Central | 04:00-18:00 | 19:00-02:30 | Mon-Thu | RM112 | Broadband 200/20 | No | 972-555-0133 |   |
| RM112 | Mesquite | Mesquite | TX | North Texas | Central | 04:00-18:00 | 19:00-02:30 | Mon-Thu | RM107 | Broadband 200/20 | No | 972-555-0148 |   |
| RM115 | Fort Worth East | Fort Worth | TX | North Texas | Central | 04:00-18:00 | 19:00-02:30 | Mon-Thu | RM118 | Fiber 100 | No | 817-555-0106 |   |
| RM118 | Haltom City | Haltom City | TX | North Texas | Central | 04:30-17:30 | 18:30-03:00 | Mon-Thu | RM115 | Broadband 200/20 | No | 817-555-0119 |   |
| AG201 | Bridgeport Quarry | Bridgeport | TX | North Texas | Central | 24 hr | 01:00-04:00 | Thu only | none | MPLS 20 | Yes | 940-555-0162 | Night rail loading Mon-Wed. One scale at a time, the other has to stay up for trucks |
| CT301 | Dallas Cement Terminal | Dallas | TX | North Texas | Central | 24 hr | 01:00-04:00 | Mon-Thu | none | Fiber 100 | No | 214-555-0171 | One scale at a time |
| RM131 | Waco | Waco | TX | Central Texas | Central | 04:30-17:30 | 18:30-03:00 | Mon-Thu | RM133 | Broadband 200/20 | No | 254-555-0123 |   |
| RM133 | Temple | Temple | TX | Central Texas | Central | 04:30-17:30 | 18:30-03:00 | Mon-Thu | RM131 | Broadband 200/20 | No | 254-555-0138 |   |
| RM136 | Austin East | Austin | TX | Central Texas | Central | 04:00-18:00 | 19:00-02:30 | Mon-Thu | RM138 | Fiber 100 | Yes | 512-555-0145 | Night pours for I-35 the week of Sept 21, so not that week |
| RM138 | Pflugerville | Pflugerville | TX | Central Texas | Central | 04:00-18:00 | 19:00-02:30 | Mon-Thu | RM136 | Broadband 200/20 | No | 512-555-0152 |   |
| AG205 | Georgetown Quarry | Georgetown | TX | Central Texas | Central | 05:00-19:00 | 20:00-03:30 | Mon-Thu | none | MPLS 20 | No | 512-555-0166 | Both scales are idle overnight, fine to do together |
| RM141 | Houston Northwest | Houston | TX | Gulf Coast | Central | 03:30-17:00 | 18:00-02:00 | Mon-Thu | RM143 | Fiber 100 | Yes | 713-555-0109 |   |
| RM143 | Katy | Katy | TX | Gulf Coast | Central | 03:30-17:00 | 18:00-02:00 | Mon-Thu | RM141 | Broadband 200/20 | No | 281-555-0118 |   |
| RM146 | Conroe | Conroe | TX | Gulf Coast | Central | 04:00-17:00 | 18:00-02:30 | Mon-Thu | RM141 | LTE 15 | No | 936-555-0131 |   |
| CT304 | Houston Ship Channel Terminal | Pasadena | TX | Gulf Coast | Central | 24 hr | 01:00-04:00 | Mon-Thu | none | Fiber 100 | No | 713-555-0183 | One scale at a time. Ship unloading the nights of Oct 5, 6 and 7, no work |
| RM151 | Midland | Midland | TX | West Texas | Central | 05:00-18:00 | 19:00-03:30 | Mon-Thu | RM153 | Broadband 200/20 | No | 432-555-0125 |   |
| RM153 | Odessa | Odessa | TX | West Texas | Central | 05:00-18:00 | 19:00-03:30 | Mon-Thu | RM151 | LTE 15 | No | 432-555-0140 |   |
| RM156 | El Paso East | El Paso | TX | West Texas | Mountain | 04:30-17:30 | 18:30-03:00 | Mon-Thu | RM158 | Broadband 200/20 | No | 915-555-0117 |   |
| RM158 | El Paso Northwest | El Paso | TX | West Texas | Mountain | 04:30-17:30 | 18:30-03:00 | Mon-Thu | RM156 | Broadband 200/20 | No | 915-555-0129 |   |
| RM161 | Oklahoma City South | Oklahoma City | OK | Oklahoma | Central | 04:30-17:30 | 18:30-03:00 | Mon-Thu | RM163 | Fiber 100 | No | 405-555-0136 |   |
| RM163 | Moore | Moore | OK | Oklahoma | Central | 04:30-17:30 | 18:30-03:00 | Mon-Thu | RM161 | Broadband 200/20 | No | 405-555-0151 |   |
| AG209 | Davis Quarry | Davis | OK | Oklahoma | Central | 05:00-18:00 | 19:00-03:30 | Mon-Thu | none | LTE 15 | No | 580-555-0158 | Both scales are idle overnight, fine to do together |

**Sheet: No-go nights**

| Nights with no work at any plant |   |
|---|---|
| Night | Why |
| 2026-09-07 | Labor Day |
| 2026-09-29 | Month-end tickets and billing |
| 2026-09-30 | Month-end tickets and billing |
| 2026-10-29 | Month-end tickets and billing |
| 2026-10-30 | Month-end tickets and billing |
| Every Friday, Saturday and Sunday | Nobody on call for plant PCs |

**Sheet: Corvane groups**

| Corvane console groups (from Delia, Sept 2) |   |   |
|---|---|---|
| Group | Group key | Who goes in it |
| CRM-NTX | NTX-7F3K-92QD-4HWP | North Texas dispatch, office and QC PCs |
| CRM-CTX | CTX-M8R2-6TJV-1KCN | Central Texas dispatch, office and QC PCs |
| CRM-GULF | GLF-3WZP-H5N9-8DXA | Gulf Coast dispatch, office and QC PCs |
| CRM-WTX | WTX-Q6LB-27YF-9RMT | West Texas and El Paso dispatch, office and QC PCs |
| CRM-OKC | OKC-D4VH-8PK3-5GJS | Oklahoma dispatch, office and QC PCs |
| CRM-SCALE | SCL-9TNX-4B7R-2VQE | Every scale PC, all markets. Has the scale indicator policy |
