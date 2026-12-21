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
