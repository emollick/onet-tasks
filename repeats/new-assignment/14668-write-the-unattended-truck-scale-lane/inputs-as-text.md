# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FT-022\_bench\_test\_K6-001.pdf

[Open the file](inputs/FT-022_bench_test_K6-001.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Tombigbee Scale & Systems, Inc.
FT-022  Lane Bench Acceptance Test  Rev C
K6-001   Job: bench standard 6.2
Page 1 of 2
Unit
K6-001
PC S/N
FX31-20884
Software
TicketLane 6.2.1
PC name
LANE-BNCH-1
Indicator
Rice Lake 920i, 200,000 x 20 lb, simulator
Date
11/12/2026
Tested by
R. Cooper
Retest
11/13/2026, test 15 only
#
Test
Should do
Did
P/F
By
1
Cold start
Kiosk screen up within 3 min of power on
1 min 55 sec
P
RC
2
TLDiag
All six tiles green
6 of 6
P
RC
3
Zero
TLDiag same as indicator
0 / 0
P
RC
4
Weight, mid range
TLDiag same as indicator
34,560 / 34,560
P
RC
5
Weight, near
capacity of
simulator
TLDiag same as indicator
79,980 / 79,980
P
RC
6
Motion
No weight taken while the weight is moving
Waited, took it 2 sec after it
settled
P
RC
7
Entry eye blocked
Screen says PULL FORWARD, no weight taken
OK
P
RC
8
Exit eye blocked
Screen says BACK UP, no weight taken
OK
P
RC
9
Light goes red
Red when weight goes over 1,000 lb
Red at 1,020
P
RC
10
Card read
Card 00001 brings up TEST TRUCK 1
OK
P
RC
11
Ticket
Prints one ticket. Header, date, time, truck and
number right, weight same as indicator
BNCH-1-000007, 34,560 lb
P
RC
12
Gate
One pulse on RL2, about 3/4 sec, after the ticket
0.75 sec
P
RC
13
Light goes green
Green about 3 sec after weight is under 500 lb and
both eyes clear
3 sec
P
RC
14
Pictures
Plate and overhead saved with the ticket, camera
clocks within 2 sec of the PC
Both, 1 sec
P
RC
15
Backup
Run the task by hand. File in
C:\TicketLane\Backup and on the share
Local OK. Share: access denied
F
RC
16
Scale lost
Unplug NPort. SCALE OFFLINE within 10 sec,
light red. Back by itself within 15 sec of plugging in
8 sec / 11 sec
P
RC
17
Fail-safe
Stop TicketLaneSvc. Light goes red within 35 sec,
gate does not move
31 sec
P
RC
18
Power
Pull the plug: stays up 10 min on UPS. Then UPS
off, wait, restore: comes back to the kiosk screen
with nobody touching it
10 min OK, 71% left. Came
back, 1 min 58 sec
P
RC
19
Office page
https page opens and logs in from another PC
OK from shop PC
P
RC
Failed items
#
Cause and fix
Retest
P/F
By
Date
15
Share login only had Read. Sanjay gave it Modify on
the share and on the folder. Ran the task again.
TicketLane_20261113.bak in both
places
P
RC
11/13

--- page 2 of 2 ---
Tombigbee Scale & Systems, Inc.
FT-022  Lane Bench Acceptance Test  Rev C
K6-001   Job: bench standard 6.2
Page 2 of 2
Remarks
Second set of eyes would be good on where the gate pulse lands, we only had a meter on RL2 here, no gate.
Released for field use
S. Franklin
11/13/2026
```

## IG-014\_Rev\_B\_Unattended\_Lane\_Install.docx

[Open the file](inputs/IG-014_Rev_B_Unattended_Lane_Install.docx) · Word document, 41 KB

TicketLane 5 on Windows 10, serial indicator

| **Document** | **Revision** | **Date**        | **Written by** | **Approved by** |
|--------------|--------------|-----------------|----------------|-----------------|
| IG-014       | B            | August 16, 2021 | Joseph Jimenez | Nathan Crabtree |

#### 1 Purpose and scope

This guide covers installing one unattended lane (kiosk package ULP-5) at a customer scale, from unpacking through sign-off. It is written for our own service technicians. It does not cover the scale foundation, load cells, or calibration.

Loading of products, customers and prices is done by the office after the install.

#### 2 Before you go

| **Item**                                                | **Who**              | **Done** |
|---------------------------------------------------------|----------------------|----------|
| Site data sheet (Section 9) filled out                  | Office               |          |
| 120 V, 20 A circuit on its own breaker at the kiosk pad | Customer electrician |          |
| Conduit from scale house to kiosk, pull string in       | Customer electrician |          |
| Network jack live in the scale house                    | Customer IT          |          |
| Kiosk bench tested, FT-022 in the job folder            | Shop                 |          |
| Test cards, 2 rolls of paper, lead seals and wire       | Technician           |          |

#### 3 Safety and sealing

##### 3.1 Electrical

| **WARNING** 120 VAC is present inside the kiosk with the kiosk main switch off. Turn off and lock out the breaker at the panel, and prove it dead with a meter, before working on the AC side. |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

The UPS keeps its outlets live after the breaker is off. Switch the UPS off as well. Work that needs a permit is done by the customer’s electrician.

| **WARNING** Keep people and trucks off the scale while anyone is working on or beside the deck. Cone both approaches and tell the scale house before you start. |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|

| **CAUTION** No welding on or near the scale with the indicator connected. If somebody has to weld, unplug the indicator and disconnect the load cell cable first, and clamp the weld ground next to the weld. |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

##### 3.2 Sealed indicators

The indicator is legal for trade. Getting into setup mode means breaking the seal, even if only a serial port setting is changed. Only a technician registered with the state may break and replace a seal.

**1.** Write down the as-found seal number, zero, and the calibration values shown in setup. Photograph the screen.

**2.** Weigh a loaded truck, or use our test weights, and write down the reading.

**3.** Break the seal, press the setup switch, and change only what this guide calls for.

**4.** Leave setup mode. Compare the calibration values with step 1 and repeat the weighing in step 2.

> **Check:** Calibration values have not changed and the repeat weighing agrees within one division. If not, stop and call the shop. The scale has to be recalibrated before it goes back in trade use.

**5.** Install a new seal. Write the new seal number on the site data sheet.

**6.** Fill out the placed-in-service report and turn it in to the office the same day. The office files it with the Mississippi Department of Agriculture and Commerce, Weights and Measures.

#### 4 Equipment

| **Item**                                                        | **Qty** | **Location**         |
|-----------------------------------------------------------------|---------|----------------------|
| Kiosk K5 with PC, touch display, printer and card reader fitted | 1       | Pad at the scale     |
| USB relay board, 4 channel                                      | 1       | Kiosk                |
| Camera, plate                                                   | 1       | Pole                 |
| Traffic light, red/green                                        | 1       | Pole                 |
| RS-232 line driver pair and 4-conductor shielded cable          | 1       | Scale house to kiosk |

#### 5 Installation

##### 5.1 Mount and wire

**1.** Set the kiosk on the anchor bolts, level it, and tighten. Seal the conduit openings.

**2.** With the breaker locked out, land 120 V hot, neutral and ground on the kiosk inlet terminals.

**3.** Pull the serial cable from the scale house. Connect the line drivers at each end.

**4.** Connect the traffic light to relay board channels 1 (red) and 2 (green), and the gate to channel 3.

**5.** Turn on the breaker, then the UPS, then the kiosk main switch.

> **Check:** The PC starts and the Windows 10 desktop comes up in about 4 minutes.

##### 5.2 Set the indicator

**6.** Follow Section 3.2 to get into setup. Set Port 1 to 4800 baud, 7EVEN, CR/LF, stream LFT.

**7.** Open the Serial Monitor on the desktop and pick COM1.

> **Check:** Weights scroll on the screen and match the indicator.

##### 5.3 Software

**8.** Open TicketLane Setup on the desktop. Enter the site name, lane number and the three ticket header lines.

**9.** Enter the license key from the job folder and restart the PC.

> **Check:** The kiosk screen comes up without an UNLICENSED banner.

#### 6 Settings

| **Setting**      | **Value**                      |
|------------------|--------------------------------|
| Indicator Port 1 | 4800, 7EVEN, CR/LF, LFT        |
| PC serial port   | COM1                           |
| Printer          | USB, default Windows printer   |
| Camera address   | 192.168.1.50                   |
| PC address       | DHCP from the customer network |

#### 7 Checkout

Do every test with the customer’s scale operator watching. Write the result in the box. Do not leave the site with a test failed.

| **\#** | **Test**           | **Should do**                             | **Result** | **OK** |
|--------|--------------------|-------------------------------------------|------------|--------|
| 1      | Empty scale        | Kiosk and indicator both read zero        |            |        |
| 2      | Loaded truck       | Kiosk weight is the same as the indicator |            |        |
| 3      | Light              | Red with a truck on, green when it leaves |            |        |
| 4      | Test card 00001    | TEST TRUCK 1 comes up                     |            |        |
| 5      | Ticket             | Prints once, header and weight right      |            |        |
| 6      | Gate, if fitted    | Opens once after the ticket               |            |        |
| 7      | Breaker off and on | Kiosk comes back by itself                |            |        |

| **Signed** | **Name** | **Date** |
|------------|----------|----------|
| Technician |          |          |
| Customer   |          |          |

#### 8 Troubleshooting

| **What you see**                     | **Likely cause**                                     | **What to do**                                                   |
|--------------------------------------|------------------------------------------------------|------------------------------------------------------------------|
| No weight on the kiosk               | Line driver has no power, or TxD and RxD are swapped | Check the line driver lights. Swap the two wires at one end only |
| Strange characters in Serial Monitor | Baud or parity is wrong                              | Set Port 1 to 4800, 7EVEN                                        |
| Ticket does not print                | Printer is not the Windows default                   | Set it as default and restart                                    |
| Light does not change                | Relay board USB cable is loose                       | Reseat it and restart the PC                                     |

Still stuck: call the shop at 662-555-0148. Have the site code and lane number ready.

#### 9 Site data sheet

| **Field**                            | **Entry** |
|--------------------------------------|-----------|
| Customer and site name               |           |
| Site code                            |           |
| Lane number                          |           |
| Ticket header, lines 1 to 3          |           |
| Indicator make, model, serial number |           |
| Scale capacity and division          |           |
| Seal number, as found                |           |
| Seal number, new                     |           |
| Kiosk serial number                  |           |
| Customer contact and phone           |           |
| Customer IT contact and phone        |           |

#### 10 Revision history

| **Rev** | **Date**        | **By**     | **Change**                                                                             |
|---------|-----------------|------------|----------------------------------------------------------------------------------------|
| A       | March 4, 2019   | J. Jimenez | First issue                                                                            |
| B       | August 16, 2021 | J. Jimenez | Added camera. Sealing section rewritten to match the state form. Checkout test 7 added |

## Install-TicketLane.ps1

[Open the file](inputs/Install-TicketLane.ps1) · PS1 file, 8 KB

```
<#
.SYNOPSIS
    Installs the TicketLane 6.2 lane software on a new lane PC.

.DESCRIPTION
    Tombigbee Scale & Systems, Inc.
    Run from the LANE62 stick, in an elevated PowerShell window.
    Safe to run again. Steps that are already done are skipped.

    Order:
      1  Checks (admin, Windows build, adapter names, computer name, pending reboot)
      2  LANE adapter address
      3  SQL Server 2022 Express, instance TICKETLANE
      4  Blank TicketLane database
      5  .NET 8 desktop runtime and TicketLane 6.2.1
      6  lane.config.json from the template
      7  Firewall rules and time service
      8  Service recovery options, start, check

    Exit codes:
       0  Done
      10  Not running as administrator
      11  Windows build is older than 26100
      12  Network adapters are not named LANE and OFFICE
      13  Computer name is not LANE-<SiteCode>-<LaneNumber>
      14  Windows has a reboot pending
      20  SQL Server setup failed
      21  Database restore failed
      30  .NET or TicketLane install failed
      40  TicketLaneSvc did not start

.PARAMETER SiteCode
    3 or 4 capital letters, from the job sheet.

.PARAMETER LaneNumber
    1 to 9. 1 for a single-lane site.

.EXAMPLE
    .\Install-TicketLane.ps1 -SiteCode BNCH -LaneNumber 1

.NOTES
    2026-10-19  DL  first cut for 6.2
    2026-11-02  DL  added computer name check
    2026-11-10  DL  6.2.1 msi
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [ValidatePattern('^[A-Z]{3,4}$')]
    [string]$SiteCode,

    [Parameter(Mandatory = $true)]
    [ValidateRange(1, 9)]
    [int]$LaneNumber
)

$ErrorActionPreference = 'Stop'

$Media     = Join-Path $PSScriptRoot 'media'
$Template  = Join-Path $PSScriptRoot 'config\lane.config.template.json'
$DataDir   = 'C:\ProgramData\TicketLane'
$LogDir    = Join-Path $DataDir 'Logs'
$ConfigOut = Join-Path $DataDir 'lane.config.json'
$BackupDir = 'C:\TicketLane\Backup'
$Instance  = 'TICKETLANE'
$SvcName   = 'TicketLaneSvc'
$LaneIP    = '10.20.30.10'
$LaneNet   = '10.20.30.0/24'

foreach ($d in $DataDir, $LogDir, $BackupDir, "$DataDir\License", "$DataDir\Cert") {
    New-Item -ItemType Directory -Path $d -Force -ErrorAction SilentlyContinue | Out-Null
}

function Write-Log([string]$Text) {
    $line = '{0}  {1}' -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'), $Text
    Write-Host $line
    Add-Content -Path (Join-Path $LogDir 'install.log') -Value $line -ErrorAction SilentlyContinue
}

function Stop-Install([int]$Code, [string]$Text) {
    Write-Log "STOPPED ($Code) $Text"
    exit $Code
}

# --- 1 Checks ---------------------------------------------------------------
$me = New-Object Security.Principal.WindowsPrincipal([Security.Principal.WindowsIdentity]::GetCurrent())
if (-not $me.IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)) {
    Stop-Install 10 'Open PowerShell with Run as administrator.'
}

if ([Environment]::OSVersion.Version.Build -lt 26100) {
    Stop-Install 11 'Needs Windows 11 IoT Enterprise LTSC 2024 (build 26100).'
}

foreach ($nic in 'LANE', 'OFFICE') {
    if (-not (Get-NetAdapter -Name $nic -ErrorAction SilentlyContinue)) {
        Stop-Install 12 "No network adapter named $nic."
    }
}

$wantName = "LANE-$SiteCode-$LaneNumber"
if ($env:COMPUTERNAME -ne $wantName) {
    Stop-Install 13 "Computer name is $env:COMPUTERNAME, should be $wantName."
}

if (Test-Path 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Component Based Servicing\RebootPending') {
    Stop-Install 14 'Reboot, then run this again.'
}
Write-Log "Checks OK. Installing $wantName."

# --- 2 LANE adapter ---------------------------------------------------------
if (-not (Get-NetIPAddress -InterfaceAlias 'LANE' -IPAddress $LaneIP -ErrorAction SilentlyContinue)) {
    Set-NetIPInterface -InterfaceAlias 'LANE' -Dhcp Disabled
    New-NetIPAddress -InterfaceAlias 'LANE' -IPAddress $LaneIP -PrefixLength 24 | Out-Null
    Write-Log "LANE set to $LaneIP/24, no gateway."
}

# --- 3 SQL Server Express ---------------------------------------------------
if (-not (Get-Service -Name "MSSQL`$$Instance" -ErrorAction SilentlyContinue)) {
    Write-Log 'Installing SQL Server 2022 Express. Takes about 8 minutes.'
    $p = Start-Process -FilePath "$Media\SQL2022\SETUP.EXE" -Wait -PassThru -ArgumentList @(
        "/ConfigurationFile=$Media\SQL2022\lane.ini", '/IACCEPTSQLSERVERLICENSETERMS', '/QS')
    if ($p.ExitCode -notin 0, 3010) { Stop-Install 20 "SQL setup returned $($p.ExitCode)." }
    Write-Log 'SQL Server installed.'
}

# --- 4 Database -------------------------------------------------------------
$cn = New-Object System.Data.SqlClient.SqlConnection("Server=.\$Instance;Integrated Security=true;Connect Timeout=60")
try {
    $cn.Open()
    $cmd = $cn.CreateCommand()
    $cmd.CommandTimeout = 300
    $cmd.CommandText = "SELECT COUNT(*) FROM sys.databases WHERE name = 'TicketLane'"
    if ($cmd.ExecuteScalar() -eq 0) {
        Copy-Item "$Media\TicketLane_blank.bak" "$BackupDir\TicketLane_blank.bak" -Force
        $cmd.CommandText = "RESTORE DATABASE TicketLane FROM DISK = '$BackupDir\TicketLane_blank.bak'"
        $cmd.ExecuteNonQuery() | Out-Null
        Write-Log 'Blank database restored.'
    }
}
catch { Stop-Install 21 $_.Exception.Message }
finally { $cn.Dispose() }

# --- 5 .NET and TicketLane --------------------------------------------------
if (-not (Get-Service -Name $SvcName -ErrorAction SilentlyContinue)) {
    $p = Start-Process -FilePath "$Media\windowsdesktop-runtime-8-win-x64.exe" -Wait -PassThru -ArgumentList '/install /quiet /norestart'
    if ($p.ExitCode -notin 0, 3010) { Stop-Install 30 ".NET runtime returned $($p.ExitCode)." }

    $p = Start-Process -FilePath 'msiexec.exe' -Wait -PassThru -ArgumentList "/i `"$Media\TicketLane-Lane-6.2.1.msi`" /qn /norestart"
    if ($p.ExitCode -notin 0, 3010) { Stop-Install 30 "TicketLane msi returned $($p.ExitCode)." }
    Write-Log 'TicketLane 6.2.1 installed.'
}

# --- 6 Config ---------------------------------------------------------------
if (-not (Test-Path $ConfigOut)) {
    $cfg = Get-Content $Template -Raw | ConvertFrom-Json
    $cfg.siteCode   = $SiteCode
    $cfg.laneNumber = $LaneNumber
    $cfg | ConvertTo-Json -Depth 6 | Set-Content $ConfigOut -Encoding UTF8
    Write-Log "Wrote $ConfigOut"
}

# --- 7 Firewall and time ----------------------------------------------------
if (-not (Get-NetFirewallRule -DisplayName 'TicketLane Office 8443' -ErrorAction SilentlyContinue)) {
    New-NetFirewallRule -DisplayName 'TicketLane Office 8443' -Direction Inbound -Protocol TCP `
        -LocalPort 8443 -InterfaceAlias 'OFFICE' -Action Allow | Out-Null
    New-NetFirewallRule -DisplayName 'TicketLane Lane NTP' -Direction Inbound -Protocol UDP `
        -LocalPort 123 -InterfaceAlias 'LANE' -RemoteAddress $LaneNet -Action Allow | Out-Null
}
# Cameras take their time from this PC
Set-ItemProperty 'HKLM:\SYSTEM\CurrentControlSet\Services\W32Time\TimeProviders\NtpServer' -Name Enabled -Value 1
Set-ItemProperty 'HKLM:\SYSTEM\CurrentControlSet\Services\W32Time\Config' -Name AnnounceFlags -Value 5
Set-Service W32Time -StartupType Automatic
Restart-Service W32Time

# --- 8 Service --------------------------------------------------------------
& sc.exe config $SvcName start= delayed-auto | Out-Null
& sc.exe failure $SvcName reset= 86400 actions= restart/10000/restart/10000/restart/60000 | Out-Null
if ((Get-Service $SvcName).Status -ne 'Running') { Start-Service $SvcName -ErrorAction SilentlyContinue }
Start-Sleep -Seconds 10
if ((Get-Service $SvcName).Status -ne 'Running') {
    Stop-Install 40 "$SvcName did not start. See $LogDir\lane.log."
}

Write-Log 'DONE (0) TicketLane 6.2.1 is installed and running.'
exit 0
```

## SK-6201\_block\_diagram.png

[Open the file](inputs/SK-6201_block_diagram.png) · picture, 147 KB

Picture, 1335 x 846 pixels (147 KB).

## ULP-6\_parts\_network\_terminations.xlsx

[Open the file](inputs/ULP-6_parts_network_terminations.xlsx) · Excel workbook, 10 KB

**Sheet: Parts**

| Parts, one lane |   |   |   |   |
|---|---|---|---|---|
| Tombigbee Scale &amp; Systems, Inc.   ULP-6 unattended lane, 6.2   S. Franklin 11/12/2026 |   |   |   |   |
| TS P/N | Description | Qty | Goes in | Notes |
| TS-6101 | Kiosk enclosure, NEMA 4, pedestal mount, DIN rail, ground bar, 120 V duplex, heater/fan w/ thermostat | 1 | Kiosk | Shop-built. Main switch on the door side panel |
| TS-6110 | Lane PC, fanless, dual NIC, 24 VDC in, 16 GB / 256 GB, Win 11 IoT Ent LTSC 2024 | 1 | Kiosk |   |
| TS-6115 | Touch display, 15 in, HDMI + USB, 24 VDC | 1 | Kiosk |   |
| TS-6120 | Power supply, DIN rail, 120 VAC in, 24 VDC 10 A out (PS1) | 1 | Kiosk |   |
| TS-6121 | Fuse block, 6 position, w/ fuses | 1 | Kiosk | See Terminations for sizes |
| TS-6125 | PoE+ switch, 8 port gigabit, unmanaged, DIN rail, w/ own supply | 1 | Kiosk | Nothing to configure |
| TS-6130 | Advantech ADAM-6060, 6 DI / 6 relay, Modbus TCP | 1 | Kiosk |   |
| TS-6135 | Epson TM-T88VI receipt printer, Ethernet, w/ PS-180 supply | 1 | Kiosk | 80 mm paper, 2 rolls in kit |
| TS-6140 | rf IDEAS pcProx Plus card reader, USB | 1 | Kiosk | + test cards 00001, 00002 |
| TS-6150 | UPS, 750 VA, 120 V | 1 | Kiosk | In the base |
| TS-6160 | Moxa NPort 5110 serial device server, w/ 12 VDC wall adapter | 1 | Scale house |   |
| TS-6161 | Serial cable, DB9F to 3 flying leads + shield, 6 ft | 1 | Scale house |   |
| TS-6170 | Plate camera, AXIS P1465-LE, w/ pole bracket | 1 | Field | PoE |
| TS-6171 | Overhead camera, AXIS P3265-LVE, w/ arm bracket | 1 | Field | PoE |
| TS-6172 | Fiber converter pair, w/ supplies | 0 | Both ends | Only for yard runs over 300 ft. 1 pair per run |
| TS-6180 | Traffic light, LED, red/green, 24 VDC | 1 | Field |   |
| TS-6182 | Photo eye pair, thru-beam, 24 VDC, relay output | 2 | Field | Entry and exit |
| TS-6190 | Ethernet surge protector, outdoor, PoE rated | 6 | Both ends | Yard runs both ends (4), cameras at the kiosk (2) |
| TS-6192 | Cat6, outdoor, gel-filled, shielded | A/R | Field | Two runs scale house to kiosk, plus one per camera |
| TS-6199 | USB stick, LANE62 install media (6.2.1) | 1 | Tech | Comes back to the shop |
| by others | Gate operator with dry-contact open input and closed limit | 0 | Field | Optional, customer supplied |

**Sheet: Network**

| Lane network 10.20.30.0 /24 (mask 255.255.255.0), same at every site |   |   |   |   |   |
|---|---|---|---|---|---|
| Tombigbee Scale &amp; Systems, Inc.   ULP-6 unattended lane, 6.2   S. Franklin 11/12/2026 |   |   |   |   |   |
| Device | Address | Gateway | Switch port | Factory address | Ports / notes |
| Lane PC, NIC "LANE" | 10.20.30.10 | none | 1 | set by install script | NTP server for the cameras, UDP 123 |
| Moxa NPort 5110 | 10.20.30.21 | none | 2 | 192.168.127.254 | TCP 4001, web page TCP 80 |
| ADAM-6060 | 10.20.30.22 | none | 3 | 10.0.0.1 | Modbus TCP 502, unit 1 |
| Ticket printer | 10.20.30.23 | none | 4 | 192.168.192.168 | TCP 9100 |
| Plate camera | 10.20.30.31 | none | 5 (PoE) | 192.168.0.90 | HTTP 80 |
| Overhead camera | 10.20.30.32 | none | 6 (PoE) | 192.168.0.90 | HTTP 80 |
| spare |   |   | 7 |   |   |
| Service laptop | 10.20.30.200 | none | 8 |   | Tech use only |
| Lane PC, NIC "OFFICE" | from customer IT | from customer IT | not on this switch | DHCP | Cable goes to the customer switch in the scale house. TCP 8443 in |
| Multi-lane site: each lane has its own switch and its own copy of this network. Lanes are never tied together on the LANE side. |   |   |   |   |   |

**Sheet: Terminations**

| Terminations |   |   |   |   |
|---|---|---|---|---|
| Tombigbee Scale &amp; Systems, Inc.   ULP-6 unattended lane, 6.2   S. Franklin 11/12/2026 |   |   |   |   |
| Group | From | To | Wire | What it is / notes |
| Scale input | 920i Port 3 TxD | NPort DB9 pin 2 (RxD) | white | Cable TS-6161, in the scale house |
| Scale input | 920i Port 3 RxD | NPort DB9 pin 3 (TxD) | green |   |
| Scale input | 920i Port 3 GND | NPort DB9 pin 5 (GND) | black |   |
| Scale input | Cable shield | 920i ground stud | bare | Indicator end only |
| 24 VDC | PS1 +24 V via F1 | Lane PC | red | Fuse 5 A |
| 24 VDC | PS1 +24 V via F2 | Touch display | red | Fuse 3 A |
| 24 VDC | PS1 +24 V via F3 | ADAM-6060 +Vs | red | Fuse 1 A |
| 24 VDC | PS1 +24 V via F4 | RL0+ and RL1+ (jumpered) | red | Fuse 1 A |
| 24 VDC | PS1 +24 V via F5 | TB1-8 and TB1-12, photo eyes | red | Fuse 1 A |
| 24 VDC | PS1 +24 V via F6 |   |   | Spare, no fuse fitted |
| 24 VDC | PS1 0 V | 0 V bus | blue | PC, display, ADAM, TB1-3, TB1-9, TB1-13 return here |
| Field strip | TB1-1 | ADAM RL0- | red | Traffic light RED lead |
| Field strip | TB1-2 | ADAM RL1- | green | Traffic light GREEN lead |
| Field strip | TB1-3 | 0 V bus | white | Traffic light common |
| Field strip | TB1-4 | ADAM RL2+ | black | Gate operator OPEN input, dry contact |
| Field strip | TB1-5 | ADAM RL2- | white | Gate operator common |
| Field strip | TB1-6 | ADAM DI2 | red | Gate closed limit |
| Field strip | TB1-7 | ADAM DI GND | green | Gate closed limit common |
| Field strip | TB1-8 | F5 | brown | Entry eye +24 V, emitter and receiver |
| Field strip | TB1-9 | 0 V bus | blue | Entry eye 0 V, emitter and receiver |
| Field strip | TB1-10 | ADAM DI0 | black | Entry eye receiver contact |
| Field strip | TB1-11 | ADAM DI GND | white | Entry eye receiver contact common |
| Field strip | TB1-12 | F5 | brown | Exit eye +24 V, emitter and receiver |
| Field strip | TB1-13 | 0 V bus | blue | Exit eye 0 V, emitter and receiver |
| Field strip | TB1-14 | ADAM DI1 | black | Exit eye receiver contact |
| Field strip | TB1-15 | ADAM DI GND | white | Exit eye receiver contact common |
| Field strip | TB1-16 to 18 | spare |   |   |
| Kiosk internal | Door switch | ADAM DI3 / DI GND | violet | Factory wired |
| Grounds | Field cable shields | Kiosk ground bar | bare | Kiosk end only |
| Field strip wire color is the field cable lead. The kiosk side of TB1 is landed in the shop. |   |   |   |   |

## lane.config.json

[Open the file](inputs/lane.config.json) · JSON data, 2 KB

```
{
  "configVersion": "6.2",
  "siteCode": "BNCH",
  "siteName": "Tombigbee Scale - Bench",
  "laneNumber": 1,
  "scale": {
    "host": "10.20.30.21",
    "port": 4001,
    "format": "RLWS-LFT",
    "unit": "lb",
    "capacityLb": 200000,
    "divisionLb": 20,
    "goodReadsRequired": 8,
    "truckPresentLb": 1000,
    "truckClearLb": 500,
    "clearDelaySec": 3,
    "offlineAfterSec": 8
  },
  "io": {
    "host": "10.20.30.22",
    "port": 502,
    "unitId": 1,
    "pollMs": 250,
    "outputs": {
      "lightRed": "RL0",
      "lightGreen": "RL1",
      "gateOpen": "RL2"
    },
    "inputs": {
      "entryEye": { "channel": "DI0", "blockedWhen": 0 },
      "exitEye": { "channel": "DI1", "blockedWhen": 0 },
      "gateClosed": { "channel": "DI2", "closedWhen": 1 },
      "kioskDoor": { "channel": "DI3", "closedWhen": 1 }
    }
  },
  "gate": {
    "enabled": true,
    "pulseMs": 750
  },
  "ticket": {
    "printerQueue": "LANE_TICKET",
    "copies": 1,
    "numberFormat": "{siteCode}-{laneNumber}-{seq:000000}",
    "headerLines": [
      "TOMBIGBEE SCALE & SYSTEMS",
      "BENCH UNIT - NOT FOR TRADE",
      "662-555-0148"
    ]
  },
  "cameras": [
    {
      "name": "plate",
      "host": "10.20.30.31",
      "path": "/axis-cgi/jpg/image.cgi?resolution=1280x720",
      "user": "lanesnap",
      "timeoutMs": 3000
    },
    {
      "name": "overhead",
      "host": "10.20.30.32",
      "path": "/axis-cgi/jpg/image.cgi?resolution=1280x720",
      "user": "lanesnap",
      "timeoutMs": 3000
    }
  ],
  "database": {
    "server": ".\\TICKETLANE",
    "name": "TicketLane"
  },
  "backup": {
    "localPath": "C:\\TicketLane\\Backup",
    "dailyAt": "01:30",
    "keep": 14,
    "copyTo": "\\\\SHOP-FS1\\LaneBackup"
  },
  "officeWeb": {
    "port": 8443
  }
}
```

## lane62\_bench\_notes\_SF.txt

[Open the file](inputs/lane62_bench_notes_SF.txt) · text, 11 KB

```
LANE 6.2 BENCH BUILD - running notes
Sanjay Franklin
Bench unit: kiosk K6-001, PC S/N FX31-20884, named LANE-BNCH-1
Indicator: 920i off the demo cart with the load cell simulator on it (200,000 x 20 lb)
Started 11/3/2026, last edit 11/13/2026

Passwords: everything is in the vault, folder "Lane Standard". Same list for every
site. Don't write them in here or in the guide, just point at the vault entry.


=== Tue 11/3 ===
Unpacked PC. 24 VDC in, two NICs, Win 11 IoT Enterprise LTSC 2024 already loaded
(build 26100), time zone already Central.

BIOS: Del at power up > Power > "Restore on AC Power Loss" ships as Last State.
Set it to Power On. Save with F10. Otherwise somebody has to open the kiosk and
push the button after a long outage.

Windows first run: local account only, no network plugged in, user tssadmin
(vault: Lane PC admin).

Screwed two NICs up for a while because they both just say "Ethernet". Left one
looking at the back of the PC is the lane side, right one is the office side.
Rename in Network Connections: LANE and OFFICE, all caps. Script looks for those
names. Put a label on the ports too.


=== Wed 11/4 ===
Stick is E: on the bench PC. Everything is under E:\LANE62:
   Install-TicketLane.ps1     the main one
   Set-LaneBackup.ps1         nightly backup + copy to the office
   Set-LaneKiosk.ps1          locks it down to the kiosk screen
   media\                     SQL 2022 Express, .NET 8, TicketLane msi, blank database
   config\                    config template, lane_prox.hwg+
   tools\                     Moxa DSU, Adam/Apax .NET Utility, EpsonNet Config,
                              Epson APD6 driver, pcProxConfig, PuTTY

Running it: PowerShell as administrator, then
   Set-ExecutionPolicy -Scope Process Bypass -Force
   cd E:\LANE62
   .\Install-TicketLane.ps1 -SiteCode BNCH -LaneNumber 1

Run 1: stopped, code 13. PC still had the factory name. Computer name has to be
   LANE-<site code>-<lane number> BEFORE SQL goes on. SQL remembers the name it was
   installed under and it's a pain to fix after. Renamed, rebooted.
Run 2: code 14, reboot pending. Windows was sitting on something. Rebooted again.
Run 3: good. Codes are all listed at the top of the script.
Safe to run again, it skips what's already done.

Script sets the LANE address (10.20.30.10, no gateway) so don't do that by hand.
It does not touch OFFICE. No gateway on LANE is on purpose, the office side is the
only way out.

Log is C:\ProgramData\TicketLane\Logs\install.log
Service is TicketLaneSvc, its log is lane.log in the same folder.


=== Thu 11/5 ===
SCALE INPUT. Indicator stays in the scale house, NPort 5110 sits next to it, Cat6
out to the kiosk. No more serial run across the yard like v5.

920i side - used Port 3 and left Port 1 alone so a laptop can still get on it.
SERIAL menu, PORT 3:
   BAUD   9600
   BITS   8NONE
   TERMIN CR/LF
   EOLDLY 0
   ECHO   OFF
   STREAM LFT
Need setup mode for this, so the seal comes off. Same routine as always, the sealing
section in Rev B still covers it.

NPort: factory address is 192.168.127.254. Put the laptop on 192.168.127.10, browse to
it, change the IP to 10.20.30.21 / 255.255.255.0, gateway blank, save/restart, put the
laptop back on 10.20.30.200 and do the rest from there.
   Name              NPORT-LANE1  (lane number on the end)
   Serial            9600, 8, 1, None, flow control None, FIFO on, RS-232
   Operating mode    TCP Server
   TCP alive check   1 min
   Inactivity time   0
   Max connection    2
   Delimiter 1       0D, enabled
   Delimiter 2       0A, enabled
   Delimiter process Do nothing
   Force transmit    0
   Local TCP port    4001

How I got there:
 - Ships at 115200. Got garbage characters until I set 9600.
 - Then nothing at all. Had TxD and RxD swapped at the indicator. Indicator TxD goes to
   pin 2 on the NPort. Terminations tab is right.
 - Then weights came in but lane.log kept saying "partial frame". NPort was chopping the
   string in the middle. Turning on the two delimiters fixed it.
 - Max connection ships at 1. I had PuTTY open on 4001 to watch the string and the
   service couldn't get on. Set to 2 so you can look without knocking the lane down.

What a good string looks like in PuTTY (Raw, 10.20.30.21, port 4001), STX on the front:
     34560LG
     34560LG
     34540LGM
14 characters counting the STX and CR LF. L = lb, G = gross, then blank = good,
M = motion, I = invalid, O = over/under range. Comes in 4 a second with the display rate
at 250 ms. Lane wants 8 good ones in a row before it takes a weight, so 2 seconds.


=== Fri 11/6 ===
I/O. ADAM-6060, factory address 10.0.0.1. Found it with the Adam/Apax utility with the
laptop on 10.0.0.10. Set 10.20.30.22 / 255.255.255.0, no gateway. Modbus TCP 502, unit 1,
all stock.
   RL0 red, RL1 green, RL2 gate open pulse. RL3-5 spare.
   DI0 entry eye, DI1 exit eye, DI2 gate closed limit, DI3 kiosk door. DI4-5 spare.
Eyes are wired so the contact is CLOSED when the beam is clear. DI reads 1 = clear,
0 = blocked. Broken wire looks like a blocked eye, which is what we want.

Fail-safe on the ADAM: host idle timeout 30 sec, fail-safe value RL0 ON, RL1 OFF, RL2 OFF.
If the PC dies the light goes red by itself and the gate stays put. Without it the light
just sat there green with the PC off, so don't skip this one.

Gate is a dry contact, 0.75 sec pulse, we never put voltage on the gate operator. If
they've got no gate, gate.enabled = false in the config and leave TB1 4 thru 7 empty. The
kiosk quits looking for the limit switch.

What the light does:
   nobody on            green
   over 1,000 lb        red
   ticket printed       stays red, gate pulses open
   under 500 lb, both eyes clear, 3 sec      back to green
   any fault            red


=== Mon 11/9 ===
PRINTER. TM-T88VI. Hold Feed while turning it on, it prints a sheet with the address.
192.168.192.168 out of the box. EpsonNet Config to set 10.20.30.23 / 255.255.255.0, manual,
no gateway. Then APD6 driver on the PC, TCP port 9100 to that address.
Queue has to be named LANE_TICKET exactly. I left it as "EPSON TM-T88VI Receipt" first and
the kiosk said ticket printed, nothing came out, lane.log had "printer LANE_TICKET not
found". 80 mm paper.

READER. pcProx USB. Open pcProxConfig, load config\lane_prox.hwg+, write to reader. Sends
the card number and an Enter. Check it in Notepad, test card 1 gives 00001.
Two test cards go in every kit, 00001 and 00002, already in the blank database as TEST
TRUCK 1 and TEST TRUCK 2.


=== Tue 11/10 ===
CAMERAS. Both Axis. 192.168.0.90 out of the box and both the same, so plug them in ONE AT
A TIME.
   plate      10.20.30.31   switch port 5
   overhead   10.20.30.32   switch port 6
   mask 255.255.255.0, no router. Set the root password (vault: Lane cameras).
   Add a second user lanesnap, Viewer role (vault: Lane camera snapshot). That's the one
   TicketLane logs in with. Got 401 in lane.log until I added it.
   Date and time: NTP server 10.20.30.10 (the lane PC hands out time), zone US Central.
   They come up in UTC so pictures were 6 hours off.
   1280x720.
Aiming is an on-site thing. Plate camera 4-5 ft off the ground, 20-30 ft from where the
bumper stops, so you get a plate and not a grille. Overhead looks down in the bed.

Dennis dropped off 6.2.1 this afternoon, fixes the double header on the ticket. It's on the
stick now, 6.2.0 is gone.

CONFIG: C:\ProgramData\TicketLane\lane.config.json. Notepad as administrator, save,
Restart-Service TicketLaneSvc. Per site you only touch:
   siteName
   scale.capacityLb and scale.divisionLb   (off the indicator data plate)
   gate.enabled
   ticket.headerLines                      (three lines, name / address / phone)
siteCode and laneNumber come from the install script, backup.copyTo comes from the backup
script. Leave everything else alone. Dropped a comma once and the service wouldn't start,
lane.log says "config parse error, line nn".

LICENSE: Dennis makes one per lane, <site code>-<lane>.lic. Copy to
C:\ProgramData\TicketLane\License and restart the service. Until then tickets print
UNLICENSED across the bottom.


=== Wed 11/11 ===
Wiped the PC and did the whole thing start to finish off my own notes with 6.2.1. Clean.
Install script took 14 minutes. Whole shop side about 3-1/2 hours with the devices.

KIOSK LOCKDOWN: .\Set-LaneKiosk.ps1
Makes the "lane" user, asks for its password (vault: Lane kiosk user), logs it on
automatically, starts the kiosk in place of the desktop, turns off sleep. Reboot after.
DO THIS LAST, on site, after everything tests out. I did it too early the first go round
and had no desktop to fix the printer from.
Getting back in: USB keyboard, Ctrl+Alt+Del, Sign out, hold Shift while it signs out, log
in as tssadmin. .\Set-LaneKiosk.ps1 -Undo takes it all back off.

TLDiag: C:\Program Files\TicketLane\TLDiag.exe. Best thing on the box. Six tiles, scale / I/O
/ printer / plate cam / overhead cam / database, green or red. Buttons to work the
red, the green, the gate, print a test ticket, grab pictures. Screen shot in the folder.


=== Thu 11/12 ===
Ryan ran the bench test (FT-022). One miss, #15, backup didn't copy.

BACKUP: .\Set-LaneBackup.ps1 -CopyTo \\SERVER\Share
Asks for a user and password that can get to the share. Sets up the nightly task, 1:30 AM,
to C:\TicketLane\Backup, keeps 14, then copies to the share. Task name is "TicketLane Nightly
Backup", run it by hand from Task Scheduler to test. Use the script, don't type the path in
the config yourself (backslashes have to be doubled in there).
The miss was the share. Account had Read. Needs Modify on both the share and the folder.
Fixed, Ryan re-ran it Friday and it passed.

OFFICE SIDE: set OFFICE by hand with whatever the customer's IT gives us: address, mask,
gateway, DNS. Fixed address, the office PCs find the lane by it. Office opens
https://<office address>:8443 in Edge or Chrome. First time it complains about the
certificate. Install C:\ProgramData\TicketLane\Cert\lane.cer on that PC under Trusted Root
and it quits. Only port they need to let in is TCP 8443. Clock comes off the internet, so let
UDP 123 out, or point it at their own time server with w32tm.
Their network can't be 10.20.30.x. If it is, call the shop before doing anything, the lane
side has to be renumbered and that's on us.

Products, customers, trucks and prices are Dennis's, he loads those remotely after. Installer
is done when the login page opens from an office PC.


=== Fri 11/13 ===
Odds and ends before I head to Arkansas:
 - Cat6 over 300 ft: fiber converter pair, TS-6172. Two runs from the scale house, one LANE
   (to the NPort), one OFFICE (to their switch). Mark both ends. Mixing them up gives you a
   dead scale and an office that can't log in.
 - Surge protectors on both ends of both yard runs and on the kiosk end of each camera. Six.
   Ground them to the kiosk ground bar / scale house ground.
 - UPS feeds the 24 V supply, the PoE switch and the printer. Heater/fan plugs straight in the
   wall side. Leave the UPS switched off and battery lead off for the truck ride.
 - Customer has to have ready: 120 V 20 A circuit on its own breaker at the pad, two conduits
   back to the scale house, a live network jack, the OFFICE address info, a shared folder and
   a login for it, gate dry contact landed if there's a gate.
 - Do all the device addresses in the shop. Nobody wants to do that on a tailgate.
 - Site side is a one day job for two guys if the conduit's in.
```

## tldiag\_bench.png

[Open the file](inputs/tldiag_bench.png) · picture, 58 KB

Picture, 1180 x 720 pixels (58 KB).
