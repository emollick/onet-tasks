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
