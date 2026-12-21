<#
  Install-Corvane.ps1
  Corvane Endpoint Firewall 7.3.2 for plant PCs, wave 2. Takes Brightwall off in the same run.
  Network Support    2026-09  first version, built from Install-Brightwall58.ps1

  ConfigMgr PACKAGE/PROGRAM, not an application. Runs as SYSTEM, hidden, whether or not
  anyone is logged on. Command line on the program:
    powershell.exe -NoProfile -ExecutionPolicy Bypass -File Install-Corvane.ps1
  Maximum run time 45 minutes. Do not let users run it ahead of the deadline from Software
  Center, or a PC can restart in the middle of the day once the available time has passed.

  Four files in the package folder, no subfolders:
    Install-Corvane.ps1
    Corvane-Groups.csv                 PC name to Corvane group. A PC that is not in it is left alone.
    CorvaneEndpoint-7.3.2-x64.msi
    vc_redist.x64.exe

  What it does
    1  Checks everything first (files, group, Windows, processor, disk, runtime). If a check
       fails it stops there and Brightwall stays on and running.
    2  Takes Brightwall off and turns Windows Firewall back on straight away.
    3  Installs Corvane in Monitor mode with Windows Firewall left on.
    4  Checks the services, the mode and Windows Firewall, and waits for the first check-in.
  Brightwall 5.2 needs a restart between 2 and 3. A startup task runs this script again with
  -Resume to finish. If Corvane 7.3 (any release) is already on, nothing is installed or removed.

  Exit codes (same as Brightwall)
    0      done, nothing more to do
    3010   done so far, restart needed. ConfigMgr restarts the PC, the script does not.
           Only exception is the -Resume pass: ConfigMgr is not watching by then, so if
           that pass needs a restart it does its own, once.
    60001  package file missing or wrong
    60002  PC not suitable (not in Corvane-Groups.csv, Windows build, processor, disk space)
    60003  Brightwall would not come off
    60004  installer failed (installer's own code is in the log)
    60005  installed but not running properly, or Windows Firewall is not on

  Logs go in C:\ProgramData\CaddoRidge\Logs. Script log is Install-Corvane.log. Each installer
  has its own: Corvane732-msi.log, Brightwall-remove-msi.log, VCRedist.log.

  A 5.2 PC shows 3010 in ConfigMgr before Corvane is on, and ConfigMgr never sees the second
  pass. For those, look at the script log or the Corvane console.
#>
param([switch]$Resume)

$ErrorActionPreference = 'Stop'
$FailCode = 60002          # what an unexpected error exits with, changed as the script goes along
$BrightwallOff = $false    # true once this run has taken Brightwall off

# ConfigMgr starts package programs in 32-bit PowerShell. Go again in 64-bit or the
# registry reads land in WOW6432Node.
if ($env:PROCESSOR_ARCHITEW6432) {
    $ps64 = Join-Path $env:WINDIR 'sysnative\WindowsPowerShell\v1.0\powershell.exe'
    $argList = @('-NoProfile', '-ExecutionPolicy', 'Bypass', '-File', "`"$PSCommandPath`"")
    if ($Resume) { $argList += '-Resume' }
    $p = Start-Process -FilePath $ps64 -ArgumentList $argList -Wait -PassThru -WindowStyle Hidden
    exit $p.ExitCode
}

# ---- Settings ----
$LogDir    = 'C:\ProgramData\CaddoRidge\Logs'
$StageDir  = 'C:\Program Files\CaddoRidge\Deploy\Corvane732'   # admins only, not ProgramData
$TaskName  = 'CRM-Corvane732-Resume'
$GroupFile = Join-Path $PSScriptRoot 'Corvane-Groups.csv'
$Manager   = 'corvane-mgr.caddoridgematerials.com:8443'
$Cvctl     = 'C:\Program Files\Corvane\Endpoint\cvctl.exe'
$CorvaneKey = 'HKLM:\SOFTWARE\Corvane\Endpoint'

# SHA-256 from Delia's share listing
$Msi      = 'CorvaneEndpoint-7.3.2-x64.msi'
$VcRedist = 'vc_redist.x64.exe'
$Hashes   = @{
    $Msi      = '2CFD9733128B8E3FBF00EB7935DF746E1FD8FA9C43EA9522F45129831F047DA1'
    $VcRedist = 'F65CAFA1D845E4F8ABB33DEDBB902E1683A31241D3F0E0B7AE4A174BBBE24A9C'
}

$Corvane732   = '{3F9A6D10-52BE-4C7B-A4E1-07C1D8E27302}'
$CorvaneOlder = '{3F9A6D10-52BE-4C7B-A4E1-07C1D8E27300}', '{3F9A6D10-52BE-4C7B-A4E1-07C1D8E27301}'
$BrightwallMsi = '{6E0B7C52-41D8-4F0A-9B63-D2A7185CF581}',    # 5.8.1
                 '{B1F4D8A3-7C26-4E95-8A10-53E9C07D5600}'     # 5.6.0
$Remove52 = 'C:\Program Files (x86)\Brightwall\Client\bwremove.exe'

New-Item -Path $LogDir -ItemType Directory -Force | Out-Null
$Log = Join-Path $LogDir 'Install-Corvane.log'

# ---- Functions ----
function Write-Log([string]$Text) {
    $line = '{0:yyyy-MM-dd HH:mm:ss}  {1}' -f (Get-Date), $Text
    Add-Content -Path $Log -Value $line -ErrorAction SilentlyContinue
}

function Remove-Stage {
    Remove-Item -Path $StageDir -Recurse -Force -ErrorAction SilentlyContinue
}

function Exit-Script([int]$Code, [string]$Text) {
    Write-Log "$Text  Exit $Code"
    if ($Resume) { Remove-Stage }
    exit $Code
}

function Invoke-Quiet([string]$File, [string[]]$Arguments) {
    # 1618 means another installation is running. Wait and try again, up to 5 minutes.
    for ($n = 1; $n -le 6; $n++) {
        Write-Log "Run: $File $($Arguments -join ' ')"
        $p = Start-Process -FilePath $File -ArgumentList $Arguments -Wait -PassThru -WindowStyle Hidden
        Write-Log "Returned $($p.ExitCode)"
        if ($p.ExitCode -ne 1618) { break }
        if ($n -lt 6) { Start-Sleep -Seconds 60 }
    }
    return $p.ExitCode
}

function Test-Product([string]$Code) {
    $key = "Microsoft\Windows\CurrentVersion\Uninstall\$Code"
    return (Test-Path "HKLM:\SOFTWARE\$key") -or (Test-Path "HKLM:\SOFTWARE\WOW6432Node\$key")
}

function Test-Runtime {
    # Corvane needs Visual C++ 2015-2022 x64, 14.38 or later
    foreach ($root in 'HKLM:\SOFTWARE', 'HKLM:\SOFTWARE\WOW6432Node') {
        $r = Get-ItemProperty -Path "$root\Microsoft\VisualStudio\14.0\VC\Runtimes\x64" -ErrorAction SilentlyContinue
        if ($r -and $r.Installed -eq 1) {
            $have = [version]"$($r.Major).$($r.Minor)"
            if ($have -ge [version]'14.38') { return $true }
        }
    }
    return $false
}

function Enable-WindowsFirewall {
    # Never throws. The check afterwards decides whether it worked.
    try {
        Set-NetFirewallProfile -Profile Domain, Private, Public -Enabled True
        Write-Log 'Windows Firewall turned on, all three profiles.'
    }
    catch { Write-Log "Could not turn Windows Firewall on: $($_.Exception.Message)" }
}

function Test-WindowsFirewall {
    # What is in force now, after any group policy
    try {
        $on = @(Get-NetFirewallProfile -PolicyStore ActiveStore | Where-Object { $_.Enabled -eq 'True' })
        return ($on.Count -eq 3) -and ((Get-Service -Name 'mpssvc').Status -eq 'Running')
    }
    catch { Write-Log "Could not read Windows Firewall: $($_.Exception.Message)"; return $false }
}

function Protect-IfBrightwallStopped {
    # Brightwall half removed and not running would leave the PC with no firewall
    $svc = Get-Service -Name 'BrightwallClient' -ErrorAction SilentlyContinue
    if (-not $svc -or $svc.Status -ne 'Running') { Enable-WindowsFirewall }
}

function Get-StoppedService {
    # Allow 90 seconds. Win32_BaseService covers both the agent service and the filter driver.
    $end = (Get-Date).AddSeconds(90)
    do {
        $stopped = @('CorvaneAgent', 'CorvaneFilter' | Where-Object {
            $s = Get-CimInstance -ClassName Win32_BaseService -Filter "Name='$_'" | Select-Object -First 1
            $s.State -ne 'Running'
        })
        if ($stopped.Count -eq 0) { return '' }
        Start-Sleep -Seconds 5
    } while ((Get-Date) -lt $end)
    return ($stopped -join ' and ')
}

function Register-Resume {
    # Copy the package somewhere that survives a ccmcache clean-up, then run again at startup
    New-Item -Path $StageDir -ItemType Directory -Force | Out-Null
    if ($PSScriptRoot -ne $StageDir) { Copy-Item -Path "$PSScriptRoot\*" -Destination $StageDir -Recurse -Force }
    $cmd = "-NoProfile -ExecutionPolicy Bypass -File `"$StageDir\Install-Corvane.ps1`" -Resume"
    $act = New-ScheduledTaskAction -Execute 'powershell.exe' -Argument $cmd
    $trg = New-ScheduledTaskTrigger -AtStartup
    $prn = New-ScheduledTaskPrincipal -UserId 'SYSTEM' -RunLevel Highest
    # A PC on a USB UPS can look like it is on battery, and by default the task would not start
    $set = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries
    Register-ScheduledTask -TaskName $TaskName -Action $act -Trigger $trg -Principal $prn -Settings $set -Force | Out-Null
    Write-Log "Startup task $TaskName registered"
}

function Remove-Resume {
    Unregister-ScheduledTask -TaskName $TaskName -Confirm:$false -ErrorAction SilentlyContinue
}

# Anything unexpected lands here, so ConfigMgr gets one of our codes and not a plain 1
trap {
    Write-Log "Unexpected error at line $($_.InvocationInfo.ScriptLineNumber): $($_.Exception.Message)"
    if ($BrightwallOff) { Enable-WindowsFirewall }      # any startup task stays, so the second pass still runs
    else { Protect-IfBrightwallStopped; Remove-Resume; Remove-Stage }
    Write-Log "Exit $FailCode"
    exit $FailCode
}

# ---- Start ----
Write-Log "---- Start on $env:COMPUTERNAME, resume=$Resume ----"
if ($Resume) { Remove-Resume }      # one go only, never a loop

# ---- Already on? ----
if (Test-Product $Corvane732) {
    $FailCode = 60005
    $stopped = Get-StoppedService
    if ($stopped) { Exit-Script 60005 "Corvane 7.3.2 is already on but $stopped is not running." }
    # In Monitor mode Corvane blocks nothing, so Windows Firewall has to be on
    $mode = (Get-ItemProperty -Path $CorvaneKey -ErrorAction SilentlyContinue).Mode
    if ($mode -eq 'MONITOR' -and -not (Test-WindowsFirewall)) {
        Enable-WindowsFirewall
        if (-not (Test-WindowsFirewall)) { Exit-Script 60005 'Corvane 7.3.2 is on but Windows Firewall will not turn on.' }
    }
    Exit-Script 0 'Corvane 7.3.2 is already on.'
}
foreach ($code in $CorvaneOlder) {
    if (Test-Product $code) { Exit-Script 0 'An earlier Corvane 7.3 is on. Pilot PCs are updated from the console, left alone.' }
}

# ---- Brightwall 5.2 already off and waiting for its restart? ----
if (-not $Resume -and (Get-ScheduledTask -TaskName $TaskName -ErrorAction SilentlyContinue)) {
    Protect-IfBrightwallStopped
    Exit-Script 3010 'Still waiting for the restart after Brightwall 5.2. Corvane goes on after it.'
}

# ---- Package files ----
$FailCode = 60001
foreach ($file in $Hashes.Keys) {
    $path = Join-Path $PSScriptRoot $file
    if (-not (Test-Path $path)) { Exit-Script 60001 "$file is not in the package." }
    if ((Get-FileHash -Path $path -Algorithm SHA256).Hash -ne $Hashes[$file]) {
        Exit-Script 60001 "$file does not match the SHA-256 from the share listing."
    }
}

# ---- Corvane group for this PC ----
if (-not (Test-Path $GroupFile)) { Exit-Script 60001 'Corvane-Groups.csv is not in the package.' }
$row = @(Import-Csv -Path $GroupFile | Where-Object { $_.Name -eq $env:COMPUTERNAME })
if ($row.Count -eq 0) { Exit-Script 60002 "$env:COMPUTERNAME is not in Corvane-Groups.csv." }
if ($row.Count -gt 1) { Exit-Script 60001 "$env:COMPUTERNAME is in Corvane-Groups.csv more than once." }
$Group    = $row[0].Group
$GroupKey = $row[0].GroupKey
if ($GroupKey -notmatch '^[A-Z0-9]{3}(-[A-Z0-9]{4}){3}$') {
    Exit-Script 60001 "Bad group key for $env:COMPUTERNAME in Corvane-Groups.csv."
}
Write-Log "Group $Group, role $($row[0].Role), site $($row[0].SiteCode)"

# ---- Is the PC suitable? ----
$FailCode = 60002
if ((Get-CimInstance -ClassName Win32_Processor | Select-Object -First 1).Architecture -ne 9) {
    Exit-Script 60002 'Not an x64 processor. Corvane 7.3 is x64 only.'
}
$build   = [int](Get-CimInstance -ClassName Win32_OperatingSystem).BuildNumber
$edition = (Get-ItemProperty -Path 'HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion').EditionID
$buildOk = ($build -ge 22621) -or
           ($build -eq 19045 -and $edition -match 'Enterprise|Education') -or
           ($build -eq 19044 -and $edition -match 'EnterpriseS')          # EnterpriseS is LTSC
if (-not $buildOk) { Exit-Script 60002 "Windows build $build $edition is not supported by Corvane 7.3." }

$has52 = Test-Path $Remove52
$need  = 3
if ($has52) { $need = 3.5 }    # room for the copy kept for the second pass
$free = (Get-CimInstance -ClassName Win32_LogicalDisk -Filter "DeviceID='C:'").FreeSpace / 1GB
if ($free -lt $need) { Exit-Script 60002 ('Only {0:N1} GB free on C:, needs {1}.' -f $free, $need) }

# ---- Which Brightwall? ----
$found = @($BrightwallMsi | Where-Object { Test-Product $_ })
if ($has52 -and $Resume) {
    Protect-IfBrightwallStopped
    Exit-Script 60003 'Brightwall 5.2 is still here after the restart.'
}
if (-not $has52 -and $found.Count -eq 0) {
    if (Get-Service -Name 'BrightwallClient' -ErrorAction SilentlyContinue) {
        Exit-Script 60003 'Brightwall is on but it is not 5.2, 5.6.0 or 5.8.1. Nothing changed.'
    }
    Write-Log 'No Brightwall on this PC.'
}

# ---- Visual C++ runtime, while Brightwall is still on ----
$FailCode = 60004
$NeedRestart = $false
if (Test-Runtime) { Write-Log 'Visual C++ runtime is 14.38 or later.' }
else {
    $rc = Invoke-Quiet "$PSScriptRoot\$VcRedist" @('/install', '/quiet', '/norestart', '/log', "`"$LogDir\VCRedist.log`"")
    # 1638 = a later runtime is there already, which is fine
    if ($rc -notin 0, 1638, 3010) { Exit-Script 60004 "vc_redist returned $rc. Brightwall not touched." }
    if ($rc -eq 3010) { $NeedRestart = $true }
}

# ---- Brightwall off ----
$FailCode = 60003
if ($has52) {
    # The 5.2 driver stays loaded until a restart and Corvane will not go on before it.
    # The startup task goes in first, so nothing can stop the second pass once 5.2 is off.
    Register-Resume
    $rc = Invoke-Quiet $Remove52 @('/silent', '/noreboot')
    if ($rc -notin 0, 10) {
        Remove-Resume
        Remove-Stage
        Protect-IfBrightwallStopped
        Exit-Script 60003 "bwremove returned $rc."
    }
    $BrightwallOff = $true
    Enable-WindowsFirewall          # before the restart, not after
    if (-not (Test-WindowsFirewall)) {
        Exit-Script 60005 'Brightwall 5.2 is off but Windows Firewall will not turn on. Corvane goes on at the next restart.'
    }
    Exit-Script 3010 'Brightwall 5.2 removed, Corvane goes on after the restart.'
}
foreach ($code in $found) {
    $rc = Invoke-Quiet 'msiexec.exe' @('/x', $code, '/qn', '/norestart', '/l*v', "`"$LogDir\Brightwall-remove-msi.log`"")
    if ($rc -notin 0, 3010, 1641) {
        Protect-IfBrightwallStopped
        Exit-Script 60003 "msiexec /x $code returned $rc."
    }
    $BrightwallOff = $true
    if ($rc -ne 0) { $NeedRestart = $true }     # 5.6 and 5.8 unload by themselves, one restart at the end
}
Enable-WindowsFirewall              # Brightwall turned it off and does not put it back

# ---- Corvane on ----
$FailCode = 60004
$MsiLog = "$LogDir\Corvane732-msi.log"
$rc = Invoke-Quiet 'msiexec.exe' @('/i', "`"$PSScriptRoot\$Msi`"", '/qn', '/norestart',
        "MANAGER=$Manager", "GROUPKEY=$GroupKey", 'MODE=MONITOR', 'WINFW=KEEP', '/l*v', "`"$MsiLog`"")
if ($rc -eq 1633) { Exit-Script 60002 'The Corvane installer says this Windows or processor is not supported (1633).' }
if ($rc -notin 0, 3010, 1641, 1638) {
    $cva = ''
    $hit = Select-String -Path $MsiLog -Pattern 'CVA-\d+' -ErrorAction SilentlyContinue | Select-Object -Last 1
    if ($hit) { $cva = ', ' + $hit.Matches[0].Value }
    Exit-Script 60004 "msiexec returned $rc$cva. See Corvane732-msi.log."
}
if ($rc -in 3010, 1641) { $NeedRestart = $true }

# ---- Is it running properly? ----
$FailCode = 60005
$stopped = Get-StoppedService
if ($stopped) { Exit-Script 60005 "Corvane is installed but $stopped is not running." }

# First check-in takes up to 2 minutes. If the WAN is down the agent keeps trying, so log it and carry on.
$end = (Get-Date).AddSeconds(150)
do {
    $out = & $Cvctl status
    $state = $LASTEXITCODE
    if ($state -ne 2) { break }
    Start-Sleep -Seconds 10
} while ((Get-Date) -lt $end)
Write-Log "cvctl status returned ${state}: $($out -join ' / ')"
if ($state -notin 0, 2) { Exit-Script 60005 "Corvane is installed but cvctl status is $state." }
if ($state -eq 2) { Write-Log 'WARNING: not checked in yet. The agent tries again every 15 minutes by itself.' }

$reg = Get-ItemProperty -Path $CorvaneKey -ErrorAction SilentlyContinue
Write-Log "Version $($reg.Version), group $($reg.Group), mode $($reg.Mode), last check-in $($reg.LastCheckIn)"
if (-not $reg.Mode) { Write-Log 'WARNING: no mode in the registry yet.' }
elseif ($reg.Mode -ne 'MONITOR') { Exit-Script 60005 "Corvane mode is $($reg.Mode), should be MONITOR." }
if (-not (Test-WindowsFirewall)) { Exit-Script 60005 'Corvane is on but Windows Firewall is not.' }

# ---- Done ----
if (-not $NeedRestart) { Exit-Script 0 'Corvane 7.3.2 installed.' }
if ($Resume) {
    Write-Log 'Installed on the resume pass, restarting in 60 seconds.'
    & shutdown.exe /r /t 60 /c 'Network support is finishing an update. This PC restarts in one minute.'
    Exit-Script 0 'Corvane 7.3.2 installed.'
}
Exit-Script 3010 'Corvane 7.3.2 installed, restart needed.'
