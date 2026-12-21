# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Install-Stonewarden.ps1

[Open the file](output/Install-Stonewarden.ps1) · PS1 file, 57 KB

```
<#
.SYNOPSIS
    Moves one Frio Draw computer from Kestrel AV to Stonewarden Endpoint.

.DESCRIPTION
    Run the same script on any machine in the rollout plan. It looks up its own name in the
    table below and works out what is left to do, so it is safe to run again at any point.

      Pass 1  copy and check the files, test everything setup will need, then take off Kestrel
              (plus .NET 4.8, an old Latchkey client or Windows Defender on a server) > restart
      Pass 2  install Stonewarden with the package, features, group and relay in the table > restart
      Pass 3  check that Stonewarden is healthy
      A 4th pass is there in case Windows still wants one more restart.

    Kestrel is never touched until the package is on the disk, its SHA-256 matches the order,
    and every setup requirement has passed.

    SETTING UP THE RMM JOB
    Run as Local System. Secure variables SW_TOKEN and KESTREL_PW. Set "run again after a
    restart" to 3 times.

    Desktops, laptops, relays    -Mode Install
    Scale-house PCs              -Mode Install -WindowConfirmed      (mill is down)
    Batching stations            -Mode Install -WindowConfirmed      (trained person at the station
                                                                      restarts it when told to)
    Servers                      -Mode Install -WindowConfirmed      (restart from RMM at the clock
                                                                      time on the steps sheet)
    Copy files ahead of time     -Mode Stage                         (changes nothing else except
                                                                      sleep on PCs, put back later)
    Check only                   -Mode Verify

    By default PCs restart themselves. Servers and batching stations wait for a person.
    -Restart Auto or -Restart Hold overrides that for one run.

    READING THE RESULT
    RMM shows Failed for anything but 0, so Windows Installer's 3010 is turned into 0 here.
    Success in RMM is therefore NOT the finish line. Read the last line of the output:

      RESULT=HEALTHY         finished and checked
      RESULT=RESTARTING      restarting itself, will carry on after
      RESULT=RESTART_NEEDED  restart it, then the job carries on
      RESULT=STAGED          files are on the disk and checked

    Exit codes: 10 wrong way to run it   20 not in the plan, or gets nothing
                21 outside its window    30 a requirement is missing (Kestrel still on)
                31 package problem       32 copied but too little time left, run again
                40 Kestrel removal       41 .NET    42 Latchkey    43 Windows Defender removal
                50 Stonewarden setup     60 installed but not healthy
                70 still wants a restart after two      99 unexpected error

    Log: C:\ProgramData\FrioDraw\Stonewarden\rollout.log

.NOTES
    Works on PowerShell 4.0 (DOC01) and 5.1. The table comes from Stonewarden_Rollout_Plan.xlsx.
    If a machine changes in the plan, change its line here too.
#>
[CmdletBinding()]
param(
    [ValidateSet('Install', 'Stage', 'Verify')]
    [string]$Mode = 'Install',

    [ValidateSet('Plan', 'Auto', 'Hold')]
    [string]$Restart = 'Plan',

    [switch]$WindowConfirmed
)

# ---------------------------------------------------------------------------------------------
# RMM starts 32-bit PowerShell. From there the registry, System32 and Program Files are the
# wrong ones, so start again in 64-bit and pass the exit code back.
# ---------------------------------------------------------------------------------------------
if ([Environment]::Is64BitOperatingSystem -and -not [Environment]::Is64BitProcess) {
    if (-not $PSCommandPath) {
        [Console]::Out.WriteLine('RESULT=ERROR | RMM must run this as a script file, not as pasted text.')
        exit 10
    }
    $ps64 = Join-Path $env:windir 'Sysnative\WindowsPowerShell\v1.0\powershell.exe'
    $relaunch = @('-NoProfile', '-NonInteractive', '-ExecutionPolicy', 'Bypass', '-File', $PSCommandPath,
                  '-Mode', $Mode, '-Restart', $Restart)
    if ($WindowConfirmed) { $relaunch += '-WindowConfirmed' }
    & $ps64 @relaunch
    exit $LASTEXITCODE
}

$ErrorActionPreference = 'Stop'
$ProgressPreference    = 'SilentlyContinue'
$script:Started        = Get-Date
$script:JobMinutes     = 55          # RMM kills a job at 60

# ---------------------------------------------------------------------------------------------
# Settings
# ---------------------------------------------------------------------------------------------
$WorkDir   = Join-Path $env:ProgramData 'FrioDraw\Stonewarden'
$LogFile   = Join-Path $WorkDir 'rollout.log'
$StateKey  = 'HKLM:\SOFTWARE\FrioDraw\StonewardenRollout'
$FileShare = '\\FD-AMA-FS01\deploy$\stonewarden'
$EnrollHost = 'enroll.stonewarden.net'
$SwCtl     = Join-Path $env:ProgramFiles 'Stonewarden\swctl.exe'
$MsiExec   = Join-Path $env:windir 'System32\msiexec.exe'

$TokenActiveFrom = [datetime]'2026-01-15T00:00:00'
$FreezeFrom      = [datetime]'2026-01-23T17:00:00'   # W-2s, 1099s, year-end (Melissa Peters)
$FreezeTo        = [datetime]'2026-02-05T08:00:00'

$Packages = @{
    '8.2.1-x64' = @{
        File = 'SWEndpoint_8.2.1_x64.msi'; Line = '8.2'; Arch = 'AMD64'; FreeGB = 8; RamGB = 4; DotNet = 528040
        Bytes = 1374389534
        Sha  = 'f55ff16f66f43360266b95db6f8fec01d76031054306ae4a4b380598f6cfd114' }
    '8.2.1-arm64' = @{
        File = 'SWEndpoint_8.2.1_arm64.msi'; Line = '8.2'; Arch = 'ARM64'; FreeGB = 8; RamGB = 4; DotNet = 528040
        Bytes = 1190214656
        Sha  = '2c3a4249d77070058649dbd822dcaf7957586fce428cfb2ca88b94741eda8b07' }
    '7.9.6-x64' = @{
        File = 'SWEndpoint_7.9.6_LTS_x64.msi'; Line = '7.9'; Arch = 'AMD64'; FreeGB = 5; RamGB = 2; DotNet = 394802
        Bytes = 687194767
        Sha  = 'f46dd28a5499d8efef0b8fb8ee1ec1c5a5e407c9381741d576ba8deb4f59ec3f' }
}
$DotNetFile   = @{ File = 'ndp48-x86-x64-allos-enu.exe'
                   Sha  = '4539e4b4889079c2a00afeae0bfc1439840ef2379a1fb81c8ba27361ad476d6b' }
$LatchkeyFile = @{ File = 'LatchkeyVPN_5.4.3_x64.msi'; Version = [version]'5.4.3'; Bytes = 61865984
                   Sha  = '66220e71591b2d933c0e935c138ebfd60710b91fe2fb7599eced4430b3dbb3c9' }

# The Kestrel CLIENT only. The Kestrel console on MGT01 is a separate product and must stay.
$KestrelCodes = @(
    '{7B1E04C2-93AD-4F5E-8A60-2D9C1147E3B8}',   # 14.2.x, 64-bit
    '{C40D7F19-5E2B-4B77-9F03-A1686BD2905C}'    # 13.8.x, 32-bit
)

# Yard links: 40 percent from 5 AM to 7 PM, 80 percent overnight.
$LinkMbps = @{ HER = 25; FRI = 10; VEG = 10; DHT = 6; DMS = 25 }

# Action   Install, or None (gets nothing, the script refuses to run)
# Restart  Auto = restarts itself, Hold = a person or RMM restarts it
# Freeze   1 = do not start between January 23, 5 PM and February 5, 8 AM
$PlanCsv = @'
Computer,Action,Kind,Site,Package,Features,PolicyGroup,Relay,RelayProperty,Restart,Latchkey,AcSleepMin,Freeze,NotBefore,Note
FD-AMA-ACC01,Install,SERVER,AMA,8.2.1-x64,Core+Prevent+Firewall,Servers,,0,Hold,0,0,1,,
FD-AMA-APP01,Install,SERVER,AMA,8.2.1-x64,Core+Prevent+Firewall,Servers,,0,Hold,0,0,0,,
FD-AMA-BENCH,Install,HMI,AMA,7.9.6-x64,Core+Prevent,MillStations,,0,Hold,0,0,0,,
FD-AMA-BKP01,Install,SERVER,AMA,8.2.1-x64,Core+Prevent+Firewall,Servers,,0,Hold,0,0,0,,
FD-AMA-D001,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,0,,
FD-AMA-D002,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,0,,
FD-AMA-D003,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,0,,
FD-AMA-D004,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,1,,
FD-AMA-D005,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,0,,
FD-AMA-D006,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,0,,
FD-AMA-D007,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,0,,
FD-AMA-D008,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,0,,
FD-AMA-D009,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,0,,
FD-AMA-D010,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,0,,
FD-AMA-D011,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,1,,
FD-AMA-D012,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,0,,
FD-AMA-D013,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,0,,
FD-AMA-D014,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,1,,
FD-AMA-D015,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,0,,
FD-AMA-D016,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,1,,
FD-AMA-D017,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,0,,
FD-AMA-D018,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,1,,
FD-AMA-D019,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,0,,
FD-AMA-D020,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,0,,
FD-AMA-D021,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,0,,
FD-AMA-D022,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,0,,
FD-AMA-D023,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,0,,
FD-AMA-D024,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,0,,
FD-AMA-D025,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,0,,
FD-AMA-D026,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,0,,
FD-AMA-D027,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,0,,
FD-AMA-D028,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,1,,
FD-AMA-D028-OLD,None,,,,,,,,,,,,,Old duplicate record.
FD-AMA-D029,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,0,,
FD-AMA-D030,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,0,,
FD-AMA-D031,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,0,,
FD-AMA-D032,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,0,,
FD-AMA-D033,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,0,,
FD-AMA-D034,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,0,,
FD-AMA-D035,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,0,,
FD-AMA-D036,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,1,,
FD-AMA-D037,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,0,,
FD-AMA-D038,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,0,,
FD-AMA-D039,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,1,,
FD-AMA-D040,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,0,,
FD-AMA-D041,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,0,,
FD-AMA-D042,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,1,,
FD-AMA-D043,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,0,,
FD-AMA-D044,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,0,,
FD-AMA-D045,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,0,,
FD-AMA-D046,Install,PC,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,0,30,0,,
FD-AMA-D047,None,,,,,,,,,,,,,"Turned in, on the IT shelf."
FD-AMA-DC01,Install,SERVER,AMA,8.2.1-x64,Core+Prevent+Firewall,Servers,,0,Hold,0,0,0,,
FD-AMA-DC02,Install,SERVER,AMA,8.2.1-x64,Core+Prevent+Firewall,Servers,,0,Hold,0,0,0,,
FD-AMA-DOC01,Install,SERVER,AMA,7.9.6-x64,Core+Prevent+Firewall,Servers,,0,Hold,0,0,0,,
FD-AMA-FS01,Install,SERVER,AMA,8.2.1-x64,Core+Prevent+Firewall,Servers,,0,Hold,0,0,0,,
FD-AMA-HV01,Install,SERVER,AMA,8.2.1-x64,Core+Prevent+Firewall,Servers,,0,Hold,0,0,1,,
FD-AMA-HV02,Install,SERVER,AMA,8.2.1-x64,Core+Prevent+Firewall,Servers,,0,Hold,0,0,1,,
FD-AMA-L001,Install,LAPTOP,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,1,15,0,,
FD-AMA-L002,Install,LAPTOP,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,1,15,0,,
FD-AMA-L003,Install,LAPTOP,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,1,15,0,,
FD-AMA-L004,Install,LAPTOP,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,1,15,0,,
FD-AMA-L005,Install,LAPTOP,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,1,15,0,,
FD-AMA-L006,Install,LAPTOP,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,1,15,0,,
FD-AMA-L007,Install,LAPTOP,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,1,15,1,,
FD-AMA-L008,Install,LAPTOP,AMA,8.2.1-arm64,Core+Prevent+Firewall,Workstations,,0,Auto,1,15,0,,
FD-AMA-L009,Install,LAPTOP,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,1,15,0,,
FD-AMA-L010,Install,LAPTOP,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,1,15,0,,
FD-AMA-L011,Install,LAPTOP,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,1,15,0,,
FD-AMA-L012,Install,LAPTOP,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,1,15,0,,
FD-AMA-L013,Install,LAPTOP,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,1,15,0,,
FD-AMA-L014,Install,LAPTOP,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,1,15,0,,
FD-AMA-L015,Install,LAPTOP,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,1,15,0,,
FD-AMA-L016,Install,LAPTOP,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,1,15,0,,
FD-AMA-L017,Install,LAPTOP,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,1,15,0,,
FD-AMA-L018,Install,LAPTOP,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,1,15,0,,
FD-AMA-L019,Install,LAPTOP,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,1,15,0,,
FD-AMA-L020,Install,LAPTOP,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,1,15,0,,
FD-AMA-L021,Install,LAPTOP,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,1,15,0,,
FD-AMA-L022,Install,LAPTOP,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,1,15,0,,
FD-AMA-L023,Install,LAPTOP,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,1,15,0,,
FD-AMA-L024,Install,LAPTOP,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,1,15,0,,
FD-AMA-L025,Install,LAPTOP,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,1,15,0,,
FD-AMA-L026,Install,LAPTOP,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,1,15,0,,
FD-AMA-L027,Install,LAPTOP,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,1,15,1,,
FD-AMA-L028,Install,LAPTOP,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,1,15,0,,
FD-AMA-L029,Install,LAPTOP,AMA,8.2.1-arm64,Core+Prevent+Firewall,Workstations,,0,Auto,1,15,0,,
FD-AMA-L030,Install,LAPTOP,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,1,15,0,,
FD-AMA-L031,Install,LAPTOP,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,1,15,0,,
FD-AMA-L032,Install,LAPTOP,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,1,15,0,,
FD-AMA-L033,Install,LAPTOP,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,1,15,0,,
FD-AMA-L034,Install,LAPTOP,AMA,8.2.1-x64,Core+Prevent+Firewall,Workstations,,0,Auto,1,15,0,,
FD-AMA-L035,None,,,,,,,,,,,,,"Turned in, on the IT shelf."
FD-AMA-L036,None,,,,,,,,,,,,,"Turned in, on the IT shelf."
FD-AMA-MGT01,Install,SERVER,AMA,8.2.1-x64,Core+Prevent+Firewall,Servers,,0,Hold,0,0,0,,
FD-AMA-RDS01,Install,SERVER,AMA,8.2.1-x64,Core+Prevent+Firewall,Servers,,0,Hold,0,0,0,,
FD-AMA-RDS02,Install,SERVER,AMA,8.2.1-x64,Core+Prevent+Firewall,Servers,,0,Hold,0,0,0,,
FD-AMA-SQL01,Install,SERVER,AMA,8.2.1-x64,Core+Prevent+Firewall,Servers,,0,Hold,0,0,1,,
FD-AMA-TESTVM,Install,SERVER,AMA,8.2.1-x64,Core+Prevent+Firewall,Servers,,0,Hold,0,0,0,,
FD-DHT-HMI-A,Install,HMI,DHT,7.9.6-x64,Core+Prevent,MillStations,FD-DHT-O04:8090,1,Hold,0,0,0,2026-01-28,One mill has to run a clean week first.
FD-DHT-HMI-B,Install,HMI,DHT,7.9.6-x64,Core+Prevent,MillStations,FD-DHT-O04:8090,1,Hold,0,0,0,2026-01-28,One mill has to run a clean week first.
FD-DHT-L01,Install,LAPTOP,DHT,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-DHT-O04:8090,0,Auto,1,15,0,,
FD-DHT-L02,Install,LAPTOP,DHT,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-DHT-O04:8090,0,Auto,1,15,0,,
FD-DHT-L03,Install,LAPTOP,DHT,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-DHT-O04:8090,0,Auto,1,15,0,,
FD-DHT-MO1,Install,PC,DHT,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-DHT-O04:8090,1,Auto,0,0,0,,
FD-DHT-O01,Install,PC,DHT,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-DHT-O04:8090,1,Auto,0,30,0,,
FD-DHT-O02,Install,PC,DHT,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-DHT-O04:8090,1,Auto,0,30,0,,
FD-DHT-O03,Install,PC,DHT,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-DHT-O04:8090,1,Auto,0,30,0,,
FD-DHT-O04,Install,RELAY,DHT,8.2.1-x64,Core+Prevent+Firewall+Relay,YardRelays,,0,Auto,0,0,0,,
FD-DHT-O05,Install,PC,DHT,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-DHT-O04:8090,1,Auto,0,30,0,,
FD-DHT-P01,Install,PC,DHT,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-DHT-O04:8090,1,Auto,0,30,0,,
FD-DHT-P02,Install,PC,DHT,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-DHT-O04:8090,1,Auto,0,30,0,,
FD-DHT-SCALE1,Install,SCALE,DHT,8.2.1-x64,Core+Prevent+Firewall,ScaleHouses,FD-DHT-O04:8090,1,Auto,0,0,0,2026-01-28,One mill has to run a clean week first.
DESKTOP-7QK2LM1,None,,,,,,,,,,,,,Old duplicate record.
FD-DMS-HMI-A,Install,HMI,DMS,7.9.6-x64,Core+Prevent,MillStations,FD-DMS-MO1:8090,1,Hold,0,0,0,2026-02-15,"FeedLine has to be on 7.2 first (Plains Batch, February 10 and 11)."
FD-DMS-HMI-B,Install,HMI,DMS,7.9.6-x64,Core+Prevent,MillStations,FD-DMS-MO1:8090,1,Hold,0,0,0,2026-02-15,"FeedLine has to be on 7.2 first (Plains Batch, February 10 and 11)."
FD-DMS-L01,Install,LAPTOP,DMS,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-DMS-MO1:8090,0,Auto,1,15,0,,
FD-DMS-L02,Install,LAPTOP,DMS,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-DMS-MO1:8090,0,Auto,1,15,0,,
FD-DMS-L03,Install,LAPTOP,DMS,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-DMS-MO1:8090,0,Auto,1,15,0,,
FD-DMS-MO1,Install,RELAY,DMS,8.2.1-x64,Core+Prevent+Firewall+Relay,YardRelays,,0,Auto,0,0,0,,
FD-DMS-O01,Install,PC,DMS,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-DMS-MO1:8090,1,Auto,0,30,0,,
FD-DMS-O02,Install,PC,DMS,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-DMS-MO1:8090,1,Auto,0,30,0,,
FD-DMS-O03,Install,PC,DMS,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-DMS-MO1:8090,1,Auto,0,30,0,,
FD-DMS-O04,Install,PC,DMS,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-DMS-MO1:8090,1,Auto,0,30,0,,
FD-DMS-P01,Install,PC,DMS,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-DMS-MO1:8090,1,Auto,0,30,0,,
FD-DMS-P02,Install,PC,DMS,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-DMS-MO1:8090,1,Auto,0,30,0,,
FD-DMS-SCALE1,Install,SCALE,DMS,8.2.1-x64,Core+Prevent+Firewall,ScaleHouses,FD-DMS-MO1:8090,1,Auto,0,0,0,2026-01-25,One mill has to run a clean week first.
FD-FRI-HMI-A,Install,HMI,FRI,7.9.6-x64,Core+Prevent,MillStations,FD-FRI-MO1:8090,1,Hold,0,0,0,2026-01-18,Friona mill day.
FD-FRI-HMI-B,Install,HMI,FRI,7.9.6-x64,Core+Prevent,MillStations,FD-FRI-MO1:8090,1,Hold,0,0,0,2026-01-18,Friona mill day.
FD-FRI-L01,Install,LAPTOP,FRI,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-FRI-MO1:8090,0,Auto,1,15,0,,
FD-FRI-L02,Install,LAPTOP,FRI,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-FRI-MO1:8090,0,Auto,1,15,0,,
FD-FRI-L03,Install,LAPTOP,FRI,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-FRI-MO1:8090,0,Auto,1,15,0,,
FD-FRI-MO1,Install,RELAY,FRI,8.2.1-x64,Core+Prevent+Firewall+Relay,YardRelays,,0,Auto,0,0,0,,
FD-FRI-O01,Install,PC,FRI,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-FRI-MO1:8090,1,Auto,0,30,0,,
FD-FRI-O02,Install,PC,FRI,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-FRI-MO1:8090,1,Auto,0,30,0,,
FD-FRI-O03,Install,PC,FRI,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-FRI-MO1:8090,1,Auto,0,30,0,,
FD-FRI-O04,Install,PC,FRI,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-FRI-MO1:8090,1,Auto,0,30,0,,
FD-FRI-O05,None,,,,,,,,,,,,,"Turned in, on the IT shelf."
FD-FRI-P01,Install,PC,FRI,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-FRI-MO1:8090,1,Auto,0,30,0,,
FD-FRI-P02,Install,PC,FRI,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-FRI-MO1:8090,1,Auto,0,30,0,,
FD-FRI-SCALE1,Install,SCALE,FRI,8.2.1-x64,Core+Prevent+Firewall,ScaleHouses,FD-FRI-MO1:8090,1,Auto,0,0,0,2026-01-18,Friona mill day.
FD-HER-HMI-A,Install,HMI,HER,7.9.6-x64,Core+Prevent,MillStations,FD-HER-MO1:8090,1,Hold,0,0,0,2026-01-25,One mill has to run a clean week first.
FD-HER-HMI-B,Install,HMI,HER,7.9.6-x64,Core+Prevent,MillStations,FD-HER-MO1:8090,1,Hold,0,0,0,2026-01-25,One mill has to run a clean week first.
FD-HER-L01,Install,LAPTOP,HER,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-HER-MO1:8090,0,Auto,1,15,0,,
FD-HER-L02,Install,LAPTOP,HER,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-HER-MO1:8090,0,Auto,1,15,0,,
FD-HER-L03,Install,LAPTOP,HER,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-HER-MO1:8090,0,Auto,1,15,0,,
FD-HER-MO1,Install,RELAY,HER,8.2.1-x64,Core+Prevent+Firewall+Relay,YardRelays,,0,Auto,0,0,0,,
FD-HER-O01,Install,PC,HER,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-HER-MO1:8090,1,Auto,0,30,0,,
FD-HER-O02,Install,PC,HER,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-HER-MO1:8090,1,Auto,0,30,0,,
FD-HER-O03,Install,PC,HER,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-HER-MO1:8090,1,Auto,0,30,0,,
FD-HER-O04,Install,PC,HER,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-HER-MO1:8090,1,Auto,0,30,0,,
FD-HER-O05,Install,PC,HER,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-HER-MO1:8090,1,Auto,0,0,0,,
FD-HER-O06,Install,PC,HER,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-HER-MO1:8090,1,Auto,0,30,0,,
FD-HER-P01,Install,PC,HER,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-HER-MO1:8090,1,Auto,0,0,0,,
FD-HER-P02,Install,PC,HER,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-HER-MO1:8090,1,Auto,0,30,0,,
FD-HER-PROBE,None,,,,,,,,,,,,,Windows 7 grain tester: no Stonewarden release supports it. It stays on Kestrel.
FD-HER-SCALE1,Install,SCALE,HER,8.2.1-x64,Core+Prevent+Firewall,ScaleHouses,FD-HER-MO1:8090,1,Auto,0,0,0,2026-01-25,One mill has to run a clean week first.
FD-VEG-HMI-A,Install,HMI,VEG,7.9.6-x64,Core+Prevent,MillStations,FD-VEG-O02:8090,1,Hold,0,0,0,2026-01-25,One mill has to run a clean week first.
FD-VEG-HMI-B,Install,HMI,VEG,7.9.6-x64,Core+Prevent,MillStations,FD-VEG-O02:8090,1,Hold,0,0,0,2026-01-25,One mill has to run a clean week first.
FD-VEG-L01,Install,LAPTOP,VEG,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-VEG-O02:8090,0,Auto,1,15,0,,
FD-VEG-L02,Install,LAPTOP,VEG,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-VEG-O02:8090,0,Auto,1,15,0,,
FD-VEG-L03,Install,LAPTOP,VEG,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-VEG-O02:8090,0,Auto,1,15,0,,
FD-VEG-L04,None,,,,,,,,,,,,,"Turned in, on the IT shelf."
FD-VEG-MO1,Install,PC,VEG,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-VEG-O02:8090,1,Auto,0,0,0,,
FD-VEG-O01,Install,PC,VEG,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-VEG-O02:8090,1,Auto,0,30,0,,
FD-VEG-O02,Install,RELAY,VEG,8.2.1-x64,Core+Prevent+Firewall+Relay,YardRelays,,0,Auto,0,0,0,,
FD-VEG-O03,Install,PC,VEG,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-VEG-O02:8090,1,Auto,0,30,0,,
FD-VEG-O04,Install,PC,VEG,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-VEG-O02:8090,1,Auto,0,30,0,,
FD-VEG-P01,Install,PC,VEG,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-VEG-O02:8090,1,Auto,0,0,0,,
FD-VEG-P02,Install,PC,VEG,8.2.1-x64,Core+Prevent+Firewall,Workstations,FD-VEG-O02:8090,1,Auto,0,30,0,,
FD-VEG-SCALE1,Install,SCALE,VEG,8.2.1-x64,Core+Prevent+Firewall,ScaleHouses,FD-VEG-O02:8090,1,Auto,0,0,0,2026-01-25,One mill has to run a clean week first.
'@

# ---------------------------------------------------------------------------------------------
# Logging, state and finishing
# ---------------------------------------------------------------------------------------------
function Write-Log([string]$Text) {
    $line = '{0}  {1}' -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'), $Text
    [Console]::Out.WriteLine($line)
    try { Add-Content -Path $LogFile -Value $line -Encoding UTF8 } catch { }
}

function Complete-Run([int]$Code, [string]$Result, [string]$Text) {
    Set-State 'LastResult' $Result
    Write-Log ('RESULT={0} | {1} | {2}' -f $Result, $env:COMPUTERNAME, $Text)
    exit $Code
}

function Get-State([string]$Name) {
    try { return (Get-ItemProperty -Path $StateKey -Name $Name -ErrorAction Stop).$Name } catch { return $null }
}

function Set-State([string]$Name, $Value) {
    try {
        if (-not (Test-Path $StateKey)) { New-Item -Path $StateKey -Force | Out-Null }
        New-ItemProperty -Path $StateKey -Name $Name -Value ([string]$Value) -PropertyType String -Force | Out-Null
    } catch { Write-Log "Could not save '$Name': $($_.Exception.Message)" }
}

function Clear-State([string]$Name) {
    Remove-ItemProperty -Path $StateKey -Name $Name -ErrorAction SilentlyContinue
}

function Get-MinutesLeft {
    return $script:JobMinutes - ((Get-Date) - $script:Started).TotalMinutes
}

function Get-LastBoot {
    return (Get-CimInstance Win32_OperatingSystem).LastBootUpTime.ToUniversalTime()
}

# ---------------------------------------------------------------------------------------------
# Restarts
# ---------------------------------------------------------------------------------------------
function Request-Restart([string]$Why) {
    Set-State 'RestartAskedUtc' ((Get-Date).ToUniversalTime().ToString('o'))
    $how = $Restart
    if ($how -eq 'Plan') { $how = $Me.Restart }
    if ($how -eq 'Hold') {
        Complete-Run 0 'RESTART_NEEDED' "$Why Restart this machine now. The job carries on afterwards."
    }
    $seconds = 60
    if ($Me.Kind -eq 'LAPTOP') { $seconds = 300 }
    $note = 'IT is installing new security software. This computer restarts twice in all. Please save your work.'
    & (Join-Path $env:windir 'System32\shutdown.exe') /r /t $seconds /d p:4:1 /c $note | Out-Null
    if ($LASTEXITCODE -ne 0 -and $LASTEXITCODE -ne 1190) {      # 1190 = a restart is already scheduled
        Complete-Run 0 'RESTART_NEEDED' "$Why Windows would not schedule the restart (code $LASTEXITCODE). Restart it from RMM."
    }
    Complete-Run 0 'RESTARTING' "$Why Restarting in $seconds seconds."
}

function Test-RestartStillOwed {
    # True if we asked for a restart and the machine has not started up since. This also catches a
    # virtual machine that was saved and resumed with its host instead of shut down.
    $asked = Get-State 'RestartAskedUtc'
    if (-not $asked) { return $false }
    $askedAt = [datetime]::Parse($asked, [Globalization.CultureInfo]::InvariantCulture,
                                 [Globalization.DateTimeStyles]::RoundtripKind)
    return ((Get-LastBoot) -lt $askedAt)
}

function Get-PendingRestart {
    $reasons = @()
    if (Test-Path 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Component Based Servicing\RebootPending') {
        $reasons += 'WindowsComponents'
    }
    if (Test-Path 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\WindowsUpdate\Auto Update\RebootRequired') {
        $reasons += 'WindowsUpdate'
    }
    $sm = Get-ItemProperty 'HKLM:\SYSTEM\CurrentControlSet\Control\Session Manager' -ErrorAction SilentlyContinue
    if ($sm -and @($sm.PendingFileRenameOperations | Where-Object { $_ }).Count -gt 0) {
        $reasons += 'FileRename'
    }
    return $reasons
}

# ---------------------------------------------------------------------------------------------
# Running installers
# ---------------------------------------------------------------------------------------------
function Start-Wait([string]$File, [string]$Arguments) {
    # Never logs the arguments: they carry the token and the Kestrel password.
    $psi = New-Object System.Diagnostics.ProcessStartInfo
    $psi.FileName = $File
    $psi.Arguments = $Arguments
    $psi.UseShellExecute = $false
    $psi.CreateNoWindow = $true
    $p = [System.Diagnostics.Process]::Start($psi)
    $ms = [int]([Math]::Max(1, (Get-MinutesLeft)) * 60000)
    # Never cut an installer short.
    if (-not $p.WaitForExit($ms)) { Write-Log 'Still running at the end of the job time. Leaving it to finish.'; return -1 }
    return $p.ExitCode
}

function Invoke-Installer([string]$What, [string]$File, [string]$Arguments) {
    # 1618 means another install is running, usually Windows Update. Wait for it and try again.
    $giveUp = (Get-Date).AddMinutes(20)
    while ($true) {
        Write-Log "$What : starting"
        $code = Start-Wait $File $Arguments
        if ($code -eq 1618 -and (Get-Date) -lt $giveUp -and (Get-MinutesLeft) -gt 20) {
            Write-Log "$What : another install is running (1618). Trying again in 60 seconds."
            Start-Sleep -Seconds 60
            continue
        }
        Write-Log "$What : finished with code $code"
        return $code
    }
}

function Protect-Argument([string]$Value) {
    return '"' + $Value.Replace('"', '""') + '"'
}

function Clear-Secrets([string]$Path) {
    # Windows Installer can write properties to a verbose log in clear text.
    if (-not (Test-Path $Path)) { return }
    try {
        $text = [IO.File]::ReadAllText($Path)
        foreach ($secret in @($env:SW_TOKEN, $env:KESTREL_PW)) {
            if ($secret) { $text = $text.Replace($secret, '********') }
        }
        [IO.File]::WriteAllText($Path, $text, [Text.Encoding]::Unicode)
    } catch {
        Write-Log "Could not clean $Path, deleting it instead."
        Remove-Item $Path -Force -ErrorAction SilentlyContinue
    }
}

function Show-LogTail([string]$Path) {
    if (-not (Test-Path $Path)) { return }
    $hits = @(Select-String -Path $Path -Pattern 'Return value 3', 'returned actual error code', 'state=RUNNING' |
              Select-Object -Last 8)
    foreach ($h in $hits) { Write-Log ('  setup log: ' + $h.Line.Trim()) }
}

# ---------------------------------------------------------------------------------------------
# What is on this machine
# ---------------------------------------------------------------------------------------------
$UninstallRoots = @(
    'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall',
    'HKLM:\SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall'
)

function Get-KestrelCode {
    foreach ($root in $UninstallRoots) {
        foreach ($code in $KestrelCodes) {
            if (Test-Path -LiteralPath (Join-Path $root $code)) { return $code }
        }
    }
    return $null
}

function Test-KestrelDriver {
    $d = @(Get-CimInstance Win32_SystemDriver |
           Where-Object { ($_.Name -eq 'kvfilter' -or $_.PathName -like '*kvfilter.sys') -and $_.State -eq 'Running' })
    return ($d.Count -gt 0)
}

function Get-Latchkey {
    foreach ($root in $UninstallRoots) {
        foreach ($key in @(Get-ChildItem $root -ErrorAction SilentlyContinue)) {
            $p = Get-ItemProperty -LiteralPath $key.PSPath -ErrorAction SilentlyContinue
            if ($p.DisplayName -like '*Latchkey*') {
                $v = [version]'0.0'
                if ("$($p.DisplayVersion)" -match '^\d+(\.\d+){1,3}') { $v = [version]$Matches[0] }
                return New-Object PSObject -Property @{ Code = $key.PSChildName; Version = $v }
            }
        }
    }
    return $null
}

function Test-LatchkeyReady {
    if ($Me.Latchkey -ne '1') { return $true }
    $lk = Get-Latchkey
    return ($lk -and $lk.Version -ge $LatchkeyFile.Version)
}

function Get-DotNetRelease {
    $p = Get-ItemProperty 'HKLM:\SOFTWARE\Microsoft\NET Framework Setup\NDP\v4\Full' -ErrorAction SilentlyContinue
    if ($p -and $p.Release) { return [int]$p.Release }
    return 0
}

function Get-StonewardenVersion {
    $p = Get-ItemProperty 'HKLM:\SOFTWARE\Stonewarden\Endpoint' -ErrorAction SilentlyContinue
    if ($p -and $p.Version) { return [string]$p.Version }
    return $null
}

function Test-ServerDefenderInstalled {
    # Windows 10 and 11 stand Defender down by themselves. Servers do not, and both engines then
    # scan every file (the TESTVM slowdown). Server 2012 R2 has no Defender Antivirus.
    if (-not $IsServer -or $Build -lt 14393) { return $false }
    Import-Module ServerManager
    $f = Get-WindowsFeature -Name 'Windows-Defender'
    return ($f -and [string]$f.InstallState -eq 'Installed')
}

function Test-Port([string]$ComputerName, [int]$Port) {
    $c = New-Object System.Net.Sockets.TcpClient
    try {
        $r = $c.BeginConnect($ComputerName, $Port, $null, $null)
        if (-not $r.AsyncWaitHandle.WaitOne(5000)) { return $false }
        $c.EndConnect($r)
        return $true
    } catch { return $false } finally { $c.Close() }
}

# ---------------------------------------------------------------------------------------------
# Copying files: resumes where it stopped, keeps to the yard link limits, checks the hash
# ---------------------------------------------------------------------------------------------
function Get-ByteLimit([string]$Source) {
    # Only the Amarillo file server is across a yard link. A yard's own relay is local.
    if ($Source -notlike '\\*' -or -not $LinkMbps.ContainsKey($Me.Site)) { return 0 }
    $hour = (Get-Date).Hour
    $share = 0.8
    if ($hour -ge 5 -and $hour -lt 19) { $share = 0.4 }
    $limit = $LinkMbps[$Me.Site] * 1000000 / 8 * $share
    if ($Me.Kind -eq 'LAPTOP') { $limit = $limit / 3 }          # three laptops to a yard can copy at once
    return $limit
}

function Copy-Resumable([string]$Source, [string]$Part) {
    $have = [long]0
    if (Test-Path $Part) { $have = (Get-Item $Part).Length }
    $in = $null; $out = $null; $resp = $null
    try {
        if ($Source -like 'http*') {
            $req = [Net.HttpWebRequest][Net.WebRequest]::Create($Source)
            $req.Proxy = $null
            $req.Timeout = 30000
            $req.ReadWriteTimeout = 120000
            if ($have -gt 0) { $req.AddRange($have) }
            try { $resp = $req.GetResponse() }
            catch {
                # 416: nothing left to send, the part file is already full size. The hash decides.
                $web = $_.Exception
                while ($web -and $web -isnot [Net.WebException]) { $web = $web.InnerException }
                if ($web -and $web.Response -and [int]$web.Response.StatusCode -eq 416) { return }
                throw
            }
            if ([int]$resp.StatusCode -ne 206) { $have = [long]0 }  # server does not resume, start over
            $in = $resp.GetResponseStream()
        } else {
            $in = New-Object IO.FileStream($Source, [IO.FileMode]::Open, [IO.FileAccess]::Read, [IO.FileShare]::Read)
            if ($have -gt $in.Length) { $have = [long]0 }
            [void]$in.Seek($have, [IO.SeekOrigin]::Begin)
        }
        $openMode = [IO.FileMode]::Create
        if ($have -gt 0) { $openMode = [IO.FileMode]::Append }
        $out = New-Object IO.FileStream($Part, $openMode, [IO.FileAccess]::Write, [IO.FileShare]::None)
        $buffer = New-Object byte[] 262144
        while ($true) {
            $tick = [Diagnostics.Stopwatch]::StartNew()
            $n = $in.Read($buffer, 0, $buffer.Length)
            if ($n -le 0) { break }
            $out.Write($buffer, 0, $n)
            $limit = Get-ByteLimit $Source
            if ($limit -gt 0) {
                $wait = [int]($n / $limit * 1000 - $tick.ElapsedMilliseconds)
                if ($wait -gt 0) { Start-Sleep -Milliseconds $wait }
            }
            if ((Get-MinutesLeft) -lt 3) {
                $out.Flush()
                Complete-Run 32 'RUN_AGAIN' 'Ran out of job time while copying. Nothing has changed on this machine. Run the job again and it picks up where it stopped.'
            }
        }
    } finally {
        if ($out)  { $out.Close() }
        if ($in)   { $in.Close() }
        if ($resp) { $resp.Close() }
    }
}

function Test-Hash([string]$Path, [string]$Sha) {
    return ((Test-Path $Path) -and ((Get-FileHash -Path $Path -Algorithm SHA256).Hash -eq $Sha))
}

function Get-CheckedFile([string]$Name, [string]$Sha, [long]$Bytes, [string]$Source) {
    $target = Join-Path $WorkDir $Name
    if (Test-Hash $target $Sha) { return $target }
    Remove-Item $target -Force -ErrorAction SilentlyContinue
    $part = "$target.part"
    for ($try = 1; $try -le 3; $try++) {
        try {
            Write-Log "Copying $Name from $Source (try $try)"
            Copy-Resumable $Source $part
            if (Test-Hash $part $Sha) {
                Move-Item $part $target -Force
                Write-Log "$Name is on the disk and its SHA-256 matches the order."
                return $target
            }
            if ($Bytes -gt 0 -and (Test-Path $part) -and (Get-Item $part).Length -lt $Bytes) {
                Write-Log "$Name stopped early. Picking up where it left off."
                continue
            }
            Write-Log "$Name does not match the SHA-256 in the order. Deleting it."
            Remove-Item $part -Force -ErrorAction SilentlyContinue
        } catch {
            Write-Log "Copy stopped: $($_.Exception.Message)"
            Start-Sleep -Seconds 20
        }
    }
    Complete-Run 31 'PACKAGE_FAILED' "Could not get a good copy of $Name from $Source. Nothing has been removed from this machine."
}

function Get-AllFiles {
    if ($Me.Relay) { $from = "http://$($Me.Relay)/pkg/$($Pkg.File)" } else { $from = "$FileShare\$($Pkg.File)" }
    $script:PackagePath = Get-CheckedFile $Pkg.File $Pkg.Sha $Pkg.Bytes $from
    if (-not (Test-LatchkeyReady)) {
        if ($Pkg.Arch -ne 'AMD64') {
            Complete-Run 30 'NOT_READY' 'Latchkey is older than 5.4.3 and there is no ARM package for it in the share. Kestrel is still on.'
        }
        $script:LatchkeyPath = Get-CheckedFile $LatchkeyFile.File $LatchkeyFile.Sha $LatchkeyFile.Bytes "$FileShare\$($LatchkeyFile.File)"
    }
    if ((Get-DotNetRelease) -lt $Pkg.DotNet -and $IsServer) {
        $script:DotNetPath = Get-CheckedFile $DotNetFile.File $DotNetFile.Sha 0 "$FileShare\$($DotNetFile.File)"
    }
}

# ---------------------------------------------------------------------------------------------
# Sleep: the Wi-Fi barn PCs and laptops cannot be woken over the network
# ---------------------------------------------------------------------------------------------
function Disable-Sleep {
    if ($Me.Kind -eq 'SERVER' -or $Me.Kind -eq 'HMI' -or [int]$Me.AcSleepMin -eq 0) { return }
    & (Join-Path $env:windir 'System32\powercfg.exe') /change standby-timeout-ac 0 | Out-Null
    Set-State 'SleepOff' '1'
}

function Restore-Sleep {
    if ((Get-State 'SleepOff') -ne '1') { return }
    & (Join-Path $env:windir 'System32\powercfg.exe') /change standby-timeout-ac ([int]$Me.AcSleepMin) | Out-Null
    Clear-State 'SleepOff'
}

# ---------------------------------------------------------------------------------------------
# Checks before anything is removed
# ---------------------------------------------------------------------------------------------
function Test-OsSupported {
    if ($Pkg.Line -eq '8.2') {
        if ($Pkg.Arch -eq 'ARM64') { return (26100, 26200) -contains $Build }

… (the rest is in the original file)
```

## Note\_to\_Rebecca\_and\_Melissa.docx

[Open the file](output/Note_to_Rebecca_and_Melissa.docx) · Word document, 38 KB

**To:** Rebecca Montgomery and Melissa Peters

**From:** Tamika Powell

**Date:** January 14, 2026

**About:** New security software on our computers

On Thursday, January 15, we start replacing Kestrel, the antivirus on our computers, with a product called Stonewarden. All but three will be finished by January 31. Those three can stay protected for \$105.

##### When people will notice

| **January 15 and 16, evening**            | Mill office computers at Friona, Hereford and Dumas. Not the batching computers or scale houses.                                              |
|-------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| **Saturday, January 17, 9 PM to 2 AM**    | YardBook, LedgerWorks and shared files are down or in and out, everywhere.                                                                    |
| **Sunday, January 18, 1 to 5 PM**         | Friona mill and scale house. It then feeds for a full week before we touch another mill.                                                      |
| **Monday, January 19 (holiday)**          | Amarillo office, including all of Accounting. On Friday, please have everyone save their work, sign out, and leave the computer on.           |
| **January 20, 21, 22 and 27, after 6 PM** | Yard offices and barns: Friona the 20th, Hereford the 21st, Vega and Dumas the 22nd, Dalhart the 27th. Yard laptops are the same day at 4 PM. |
| **Sunday, January 25**                    | Vega mill at noon and Hereford mill at 3 PM, with their scale houses. Dumas scale house at 1:15 PM.                                           |
| **Wednesday, January 28, 6 to 10 PM**     | Dalhart mill and scale house.                                                                                                                 |
| **January 16 to 27, daytime**             | Amarillo laptops, one hour each. We set a time with each person.                                                                              |

Each computer restarts twice and is back in about 45 minutes. All mill work is inside the regular down time. On a few weeknights between 8 and 10 PM, shared files, printing or signing in may stop for a few minutes.

**Melissa:** Accounting’s computers and systems are finished by Tuesday, January 20. Nothing there is touched from Friday the 23rd at 5 PM until February 5 at 8 AM. Please tell me about anything odd by Thursday the 22nd.

##### What will not be done by the 31st

- **The two batching computers at Dumas.** Plains Batch does not support the new software on the version Dumas runs now. Their first open date to upgrade it is February 10 and 11.

- **The grain tester computer at Hereford.** It runs Windows 7, which the new software does not support, and the tester will not run on anything newer.

##### What I recommend

1.  **Keep Kestrel 60 more days on these three, for \$105.** The smallest order is 25 computers, so it also covers any mill that has to wait. It runs to April 1. Please tell me by Wednesday, January 21 if you object, because the order is due on the 23rd.

2.  **Finish Dumas on Sunday, February 15, 1 to 5 PM,** in the regular down time.

3.  **Replace the Hereford grain tester before April 1.** Rebecca, could Matthew get a price for one that runs on a current computer? If it is not replaced by then, I recommend we take that computer off our network.

**Rebecca:** please be reachable on Saturday evening, January 24. Matthew and I will tell you how Friona fed that week, and I need your yes before we start the other mills. If it is no, they wait and stay protected.

Tamika

## stonewarden\_firewall\_rules.csv

[Open the file](output/stonewarden_firewall_rules.csv) · CSV table, 10 KB

| RuleName | AppliesTo | Direction | Action | Protocol | LocalPort | Program | RemoteAddress | Comment |
|---|---|---|---|---|---|---|---|---|
| Servers - IT admin | group:Servers | In | Allow | TCP | 135;445;3389;5985 | Any | 10.20.30.0/24 | Was open through built-in Windows rules. Now only from the IT subnet |
| Servers - IT admin RPC | group:Servers | In | Allow | TCP | 49152-65535 | Any | 10.20.30.0/24 | Event logs and Hyper-V Manager from the IT subnet |
| Servers - Remote desktop for IT over VPN | group:Servers | In | Allow | TCP | 3389 | Any | 10.20.60.0/24 | After-hours support. Delete if you do not want it |
| DC01 - AD and DNS TCP | host:FD-AMA-DC01 | In | Allow | TCP | 53;88;135;389;445;464;636;3268;3269 | Any | 10.20.0.0/16;10.31.0.0/16;10.32.0.0/16;10.33.0.0/16;10.34.0.0/16;10.35.0.0/16 | Built-in Windows role rule. Not in the export but in use |
| DC01 - AD RPC | host:FD-AMA-DC01 | In | Allow | TCP | 49152-65535 | Any | 10.20.0.0/16;10.31.0.0/16;10.32.0.0/16;10.33.0.0/16;10.34.0.0/16;10.35.0.0/16 | Sign-in and replication use ports in this range |
| DC01 - AD and DNS UDP | host:FD-AMA-DC01 | In | Allow | UDP | 53;88;123;389;464 | Any | 10.20.0.0/16;10.31.0.0/16;10.32.0.0/16;10.33.0.0/16;10.34.0.0/16;10.35.0.0/16 | DNS and Kerberos and time and LDAP |
| DC01 - AD web services | host:FD-AMA-DC01 | In | Allow | TCP | 9389 | Any | 10.20.30.0/24 | PowerShell AD tools |
| DC02 - AD and DNS TCP | host:FD-AMA-DC02 | In | Allow | TCP | 53;88;135;389;445;464;636;3268;3269 | Any | 10.20.0.0/16;10.31.0.0/16;10.32.0.0/16;10.33.0.0/16;10.34.0.0/16;10.35.0.0/16 | Built-in Windows role rule. Not in the export but in use |
| DC02 - AD RPC | host:FD-AMA-DC02 | In | Allow | TCP | 49152-65535 | Any | 10.20.0.0/16;10.31.0.0/16;10.32.0.0/16;10.33.0.0/16;10.34.0.0/16;10.35.0.0/16 | Sign-in and replication use ports in this range |
| DC02 - AD and DNS UDP | host:FD-AMA-DC02 | In | Allow | UDP | 53;88;123;389;464 | Any | 10.20.0.0/16;10.31.0.0/16;10.32.0.0/16;10.33.0.0/16;10.34.0.0/16;10.35.0.0/16 | DNS and Kerberos and time and LDAP |
| DC02 - AD web services | host:FD-AMA-DC02 | In | Allow | TCP | 9389 | Any | 10.20.30.0/24 | PowerShell AD tools |
| DC01 - DHCP server | host:FD-AMA-DC01 | In | Allow | UDP | 67 | Any | Any | Has to be Any: a PC asking for its first address sends from 0.0.0.0 |
| DC01 - RADIUS from VPN gateway | host:FD-AMA-DC01 | In | Allow | UDP | 1812;1813 | Any | 10.20.10.1 | VPN sign-in |
| DC01 - RADIUS from Wi-Fi access points | host:FD-AMA-DC01 | In | Allow | UDP | 1812;1813 | Any | 10.20.30.20-10.20.30.45 | Wi-Fi sign-in |
| HV01 - Hyper-V Replica from HV02 | host:FD-AMA-HV01 | In | Allow | TCP | 443 | Any | 10.20.10.12 |   |
| HV02 - Hyper-V Replica from HV01 | host:FD-AMA-HV02 | In | Allow | TCP | 443 | Any | 10.20.10.11 |   |
| HV01 - Virtual machine console | host:FD-AMA-HV01 | In | Allow | TCP | 2179 | Any | 10.20.30.0/24 | Opens guest screens from Hyper-V Manager |
| HV02 - Virtual machine console | host:FD-AMA-HV02 | In | Allow | TCP | 2179 | Any | 10.20.30.0/24 | Opens guest screens from Hyper-V Manager |
| SQL01 - SQL Server | host:FD-AMA-SQL01 | In | Allow | TCP | 1433 | Any | 10.20.10.0/24;10.20.20.0/23;10.31.0.0/16;10.32.0.0/16;10.33.0.0/16;10.34.0.0/16;10.35.0.0/16 | YardBook and LedgerWorks databases |
| SQL01 - Reports | host:FD-AMA-SQL01 | In | Allow | TCP | 80 | Any | 10.20.0.0/16;10.31.0.0/16;10.32.0.0/16;10.33.0.0/16;10.34.0.0/16;10.35.0.0/16 | SSRS |
| APP01 - YardBook web and API | host:FD-AMA-APP01 | In | Allow | TCP | 8443 | Any | 10.20.0.0/16;10.31.0.0/16;10.32.0.0/16;10.33.0.0/16;10.34.0.0/16;10.35.0.0/16 |   |
| APP01 - Feed truck sync v5 | host:FD-AMA-APP01 | In | Allow | TCP | 9200 | Any | 10.31.0.0/16;10.32.0.0/16;10.33.0.0/16;10.34.0.0/16;10.35.0.0/16 |   |
| ACC01 - LedgerWorks web | host:FD-AMA-ACC01 | In | Allow | TCP | 443 | Any | 10.20.20.0/23;10.20.60.0/24 |   |
| ACC01 - LedgerWorks client | host:FD-AMA-ACC01 | In | Allow | TCP | 5650-5652 | Any | 10.20.20.0/23;10.20.10.26;10.20.10.27;10.20.60.0/24 | Includes both remote desktop servers |
| FS01 - File shares and print | host:FD-AMA-FS01 | In | Allow | TCP | 135;445 | Any | 10.20.0.0/16;10.31.0.0/16;10.32.0.0/16;10.33.0.0/16;10.34.0.0/16;10.35.0.0/16 | Built-in Windows role rule. Also carries the install files |
| FS01 - Print RPC | host:FD-AMA-FS01 | In | Allow | TCP | 49152-65535 | Any | 10.20.0.0/16;10.31.0.0/16;10.32.0.0/16;10.33.0.0/16;10.34.0.0/16;10.35.0.0/16 | Windows 11 prints to a print server over RPC ports |
| DOC01 - PaperTrail web | host:FD-AMA-DOC01 | In | Allow | TCP | 8080 | Any | 10.20.0.0/16;10.31.0.0/16;10.32.0.0/16;10.33.0.0/16;10.34.0.0/16;10.35.0.0/16 | Port rule only. A 7.9 agent skips rules that name a program |
| RDS01 - Remote desktop TCP | host:FD-AMA-RDS01 | In | Allow | TCP | 3389 | Any | 10.31.0.0/16;10.32.0.0/16;10.33.0.0/16;10.34.0.0/16;10.35.0.0/16;10.20.20.0/23;10.20.60.0/24 | Remote desktop for the yards |
| RDS01 - Remote desktop UDP | host:FD-AMA-RDS01 | In | Allow | UDP | 3389 | Any | 10.31.0.0/16;10.32.0.0/16;10.33.0.0/16;10.34.0.0/16;10.35.0.0/16;10.20.20.0/23;10.20.60.0/24 | Remote desktop for the yards |
| RDS02 - Remote desktop TCP | host:FD-AMA-RDS02 | In | Allow | TCP | 3389 | Any | 10.31.0.0/16;10.32.0.0/16;10.33.0.0/16;10.34.0.0/16;10.35.0.0/16;10.20.20.0/23;10.20.60.0/24 | Remote desktop for the yards |
| RDS02 - Remote desktop UDP | host:FD-AMA-RDS02 | In | Allow | UDP | 3389 | Any | 10.31.0.0/16;10.32.0.0/16;10.33.0.0/16;10.34.0.0/16;10.35.0.0/16;10.20.20.0/23;10.20.60.0/24 | Remote desktop for the yards |
| MGT01 - WSUS | host:FD-AMA-MGT01 | In | Allow | TCP | 8530;8531 | Any | 10.20.0.0/16;10.31.0.0/16;10.32.0.0/16;10.33.0.0/16;10.34.0.0/16;10.35.0.0/16 |   |
| MGT01 - Kestrel console | host:FD-AMA-MGT01 | In | Allow | TCP | 8443 | Any | 10.20.0.0/16;10.31.0.0/16;10.32.0.0/16;10.33.0.0/16;10.34.0.0/16;10.35.0.0/16 | KEEP while any Kestrel client is left. Delete after the extension ends |
| HV01 - VaultLine agent control | host:FD-AMA-HV01 | In | Allow | TCP | 9395 | Any | 10.20.10.30 |   |
| HV01 - VaultLine agent data | host:FD-AMA-HV01 | In | Allow | TCP | 2500-3300 | Any | 10.20.10.30 | Only open while a backup runs so it is not in the listener list |
| HV02 - VaultLine agent control | host:FD-AMA-HV02 | In | Allow | TCP | 9395 | Any | 10.20.10.30 |   |
| HV02 - VaultLine agent data | host:FD-AMA-HV02 | In | Allow | TCP | 2500-3300 | Any | 10.20.10.30 | Only open while a backup runs so it is not in the listener list |
| SQL01 - VaultLine agent control | host:FD-AMA-SQL01 | In | Allow | TCP | 9395 | Any | 10.20.10.30 |   |
| SQL01 - VaultLine agent data | host:FD-AMA-SQL01 | In | Allow | TCP | 2500-3300 | Any | 10.20.10.30 | Only open while a backup runs so it is not in the listener list |
| ACC01 - VaultLine agent control | host:FD-AMA-ACC01 | In | Allow | TCP | 9395 | Any | 10.20.10.30 |   |
| ACC01 - VaultLine agent data | host:FD-AMA-ACC01 | In | Allow | TCP | 2500-3300 | Any | 10.20.10.30 | Only open while a backup runs so it is not in the listener list |
| FS01 - VaultLine agent control | host:FD-AMA-FS01 | In | Allow | TCP | 9395 | Any | 10.20.10.30 |   |
| FS01 - VaultLine agent data | host:FD-AMA-FS01 | In | Allow | TCP | 2500-3300 | Any | 10.20.10.30 | Only open while a backup runs so it is not in the listener list |
| DOC01 - VaultLine agent control | host:FD-AMA-DOC01 | In | Allow | TCP | 9395 | Any | 10.20.10.30 |   |
| DOC01 - VaultLine agent data | host:FD-AMA-DOC01 | In | Allow | TCP | 2500-3300 | Any | 10.20.10.30 | Only open while a backup runs so it is not in the listener list |
| BKP01 - VaultLine console | host:FD-AMA-BKP01 | In | Allow | TCP | 9392;9393 | Any | 10.20.30.0/24 |   |
| BKP01 - VaultLine repository data | host:FD-AMA-BKP01 | In | Allow | TCP | 2500-3300 | Any | 10.20.10.0/24 | Only open while a backup runs |
| HER SCALE1 - Ticket database | host:FD-HER-SCALE1 | In | Allow | TCP | Any | C:\\Program Files\\Microsoft SQL Server\\MSSQL15.SCALEHOUSE\\MSSQL\\Binn\\sqlservr.exe | 10.31.50.0/24;10.20.10.22 | By program because SQL Express picks its own port and it has moved before |
| HER SCALE1 - SQL Browser | host:FD-HER-SCALE1 | In | Allow | UDP | 1434 | Any | 10.31.50.0/24;10.20.10.22 | Tells YardBook which port the ticket database is on |
| HER SCALE1 - Scale indicator | host:FD-HER-SCALE1 | In | Allow | UDP | 10001 | Any | 10.31.50.40 | Truck weights |
| FRI SCALE1 - Ticket database | host:FD-FRI-SCALE1 | In | Allow | TCP | Any | C:\\Program Files\\Microsoft SQL Server\\MSSQL15.SCALEHOUSE\\MSSQL\\Binn\\sqlservr.exe | 10.32.50.0/24;10.20.10.22 | By program because SQL Express picks its own port and it has moved before |
| FRI SCALE1 - SQL Browser | host:FD-FRI-SCALE1 | In | Allow | UDP | 1434 | Any | 10.32.50.0/24;10.20.10.22 | Tells YardBook which port the ticket database is on |
| FRI SCALE1 - Scale indicator | host:FD-FRI-SCALE1 | In | Allow | UDP | 10001 | Any | 10.32.50.40 | Truck weights |
| VEG SCALE1 - Ticket database | host:FD-VEG-SCALE1 | In | Allow | TCP | Any | C:\\Program Files\\Microsoft SQL Server\\MSSQL15.SCALEHOUSE\\MSSQL\\Binn\\sqlservr.exe | 10.33.50.0/24;10.20.10.22 | By program because SQL Express picks its own port and it has moved before |
| VEG SCALE1 - SQL Browser | host:FD-VEG-SCALE1 | In | Allow | UDP | 1434 | Any | 10.33.50.0/24;10.20.10.22 | Tells YardBook which port the ticket database is on |
| VEG SCALE1 - Scale indicator | host:FD-VEG-SCALE1 | In | Allow | UDP | 10001 | Any | 10.33.50.40 | Truck weights |
| DHT SCALE1 - Ticket database | host:FD-DHT-SCALE1 | In | Allow | TCP | Any | C:\\Program Files\\Microsoft SQL Server\\MSSQL13.SCALEHOUSE\\MSSQL\\Binn\\sqlservr.exe | 10.34.50.0/24;10.20.10.22 | By program because SQL Express picks its own port and it has moved before |
| DHT SCALE1 - SQL Browser | host:FD-DHT-SCALE1 | In | Allow | UDP | 1434 | Any | 10.34.50.0/24;10.20.10.22 | Tells YardBook which port the ticket database is on |
| DHT SCALE1 - Scale indicator | host:FD-DHT-SCALE1 | In | Allow | UDP | 10001 | Any | 10.34.50.40 | Truck weights |

… (8 more rows in the original file)

## Stonewarden\_Rollout\_Plan.xlsx

[Open the file](output/Stonewarden_Rollout_Plan.xlsx) · Excel workbook, 48 KB

**Sheet: Start here**

| Stonewarden rollout plan |   |   |
|---|---|---|
| Frio Draw Cattle Feeders. January 15 to 31, 2026, with two batching stations on February 15. |   |   |
| The numbers |   |   |
| Records in the RMM inventory | 171 |   |
| Already done in the pilot | 7 | TESTVM is one of them and still needs Windows Defender taken off. |
| To install by January 31 | 154 |   |
| To install on February 15 | 2 | The two Dumas batching stations. |
| Gets nothing | 8 | Five turned-in machines on the shelf, two old duplicate records, and the Windows 7 grain tester at Hereford. |
| Stonewarden seats used, of 170 | 163 | Seven to spare. |
| Calls I made, and why |   |   |
| Friona is the first mill, January 18 | It runs the same FeedLine 7.1 as the bench spare Jordan tested. It also has to be Friona: on January 25 only Leilani is here, and Vega then Hereford is the only pair of mills one person can do in a day. |   |
| Vega and Hereford on the same Sunday | It fits, with 10 minutes to spare at Hereford. If Leilani has not left Vega by 2:30 PM, Hereford waits until February 1 on the Kestrel extension. |   |
| Both Hyper-V hosts on January 17 | Restarting a host takes down SQL01 or ACC01. They can only go down on a Saturday, and are frozen from January 23 to February 5. The 17th is the only Saturday left. |   |
| Order the Kestrel extension for 25 | \$105.00. Three machines need it for certain. 25 is the minimum, so it also covers anything that slips. The order is due before we know how Friona did. |   |
| Windows Defender comes off the servers | Windows Server runs it beside Stonewarden. That is what is slowing TESTVM down. Windows 10 and 11 turn it off by themselves. |   |
| Batching stations get 7.9.6 without the firewall | It is the only version Plains Batch supports, and they do not allow the Stonewarden firewall on a station. |   |
| Mill office PCs at three yards go on early | They are the yard relays. I read "one mill first" as batching stations and scale houses, not the office PC. If Rebecca sees it differently, tell me before Friday the 16th. |   |
| Laptops in the daytime, by appointment | They sleep, and RMM cannot wake them over Wi-Fi. Old Latchkey clients also have to be replaced first. They are not counted in the 25. |   |
| A person at each yard on its evening | Eight barn PCs are on Wi-Fi and cannot be woken remotely. Barns are never done on a Monday. |   |
| What I need, from whom, by when |   |   |
| Tamika | Wed Jan 14 | Create the five policy groups before loading the firewall file (names on the Groups and relays sheet). |
| Jordan | Wed Jan 14 | Which computer at each yard runs the RMM site probe? If it is one of our PCs, tell me what port it listens on. It needs a firewall rule before that PC is done. |
| Jordan | Wed Jan 14 | Does anyone open shared folders on a server other than FS01, or remote into a server from outside the IT subnet or VPN? The new rules would stop both. |
| Jordan | Thu Jan 15 | Can computer accounts read the deploy\$ share? RMM runs as Local System, so the script signs in as the computer. |
| Matthew | Fri Jan 16 | Are the mill office PCs free after 6 PM, like the yard offices? Cheryl's note only covers yard offices. |
| Nadia | Fri Jan 23, noon | Kestrel extension, 25 devices, \$105.00. |
| Matthew | Sat Jan 24, 6 PM | Did Friona feed Monday through Saturday with no trouble? |
| Rebecca | Before Apr 1 | What replaces the Windows 7 grain tester at Hereford? Until then it stays on Kestrel. |

**Sheet: All machines**

| Every machine in the RMM inventory, one row each |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Finish times are estimates from the pilot. Filter on Date to get one day's list. Each machine restarts twice. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Computer | Site | Used by | Type | Decision | Package | Features | Policy group | Relay | What has to happen first | Date | Start | Done by | Who does it | Why, and what to watch | Windows now |
| FD-AMA-TESTVM | Amarillo | Server room | Server | Fix | 8.2.1 x64 | Core, Prevent, Firewall | Servers |   | Remove Windows Defender, restart once, recheck. The script sees Stonewarden is on and does only this. | 2026-01-15 | 10:00 | 10:30 | Console (Amarillo) | Pilot machine. It drags because Defender (MsMpEng) and Stonewarden are both scanning. Windows Server does not stand Defender down by itself. Same fix goes on every server below, and this proves it first. | Win Server 2019 |
| FD-AMA-D032 | Amarillo | IT bench | Desktop | Install | 8.2.1 x64 | Core, Prevent, Firewall | Workstations |   | None | 2026-01-15 | 11:00 | 11:45 | Console (Amarillo) |   | Win 11 Pro 24H2 |
| FD-AMA-D026 | Amarillo | Imaging station | Desktop | Install | 8.2.1 x64 | Core, Prevent, Firewall | Workstations |   | None | 2026-01-15 | 13:00 | 13:45 | Console (Amarillo) | Also take Kestrel out of the Windows image this station deploys, or new PCs will arrive with it. | Win 11 Pro 23H2 |
| FD-AMA-D034 | Amarillo | IT bench | Desktop | Install | 8.2.1 x64 | Core, Prevent, Firewall | Workstations |   | None | 2026-01-15 | 13:00 | 13:45 | Console (Amarillo) |   | Win 11 Pro 24H2 |
| FD-FRI-MO1 | Friona | Mill office | Desktop | Install | 8.2.1 x64 | Core, Prevent, Firewall, Relay | YardRelays |   | Set the 8090 rule (in the CSV). Tape a "leave on" note to it. | 2026-01-15 | 19:00 | 20:05 | Console (Amarillo) | Yard relay: wired, never sleeps, enough disk, no SQL Server. Goes on before the rest of the yard. Mill office PC, not a batching station or scale house. | Win 10 Pro 22H2 |
| FD-AMA-RDS01 | Amarillo | Server room | Server | Install | 8.2.1 x64 | Core, Prevent, Firewall | Servers |   | Windows Defender comes off in the same step as Kestrel (script). Firewall rules loaded. Last backup good. Files copied that afternoon. | 2026-01-15 | 20:00 | 20:45 | Console (Amarillo) | Yards can use the other remote desktop server while this one is down. | Win Server 2022 |
| FD-AMA-DC02 | Amarillo | Server room | Server | Install | 8.2.1 x64 | Core, Prevent, Firewall | Servers |   | Windows Defender comes off in the same step as Kestrel (script). Firewall rules loaded. Last backup good. Files copied that afternoon. | 2026-01-15 | 20:50 | 21:35 | Console (Amarillo) | Goes before DC01 so one domain controller is always on known-good settings. | Win Server 2022 |
| FD-AMA-L013 | Amarillo | IT field tech | Laptop | Install | 8.2.1 x64 | Core, Prevent, Firewall | Workstations |   | None | 2026-01-16 | 10:00 | 11:00 | Leilani at the IT bench, Console (Amarillo) |   | Win 11 Pro 23H2 |
| FD-AMA-L017 | Amarillo | IT field tech | Laptop | Install | 8.2.1 x64 | Core, Prevent, Firewall | Workstations |   | Free up disk space: 4.4 GB free, setup needs 8. Get it to 12 or more by Thu Jan 15 (Leilani, IT bench). | 2026-01-16 | 10:00 | 11:00 | Leilani at the IT bench, Console (Amarillo) |   | Win 10 Pro 22H2 |
| FD-AMA-L021 | Amarillo | Fleet supervisor | Laptop | Install | 8.2.1 x64 | Core, Prevent, Firewall | Workstations |   | Latchkey 5.1.0 to 5.4.3 (script, before Stonewarden). The old client breaks next to the new firewall. | 2026-01-16 | 10:00 | 11:00 | Leilani at the IT bench, Console (Amarillo) | First laptop with an old Latchkey client since L011, so it is done at the bench. | Win 11 Pro 24H2 |
| FD-AMA-L022 | Amarillo | Fleet supervisor | Laptop | Install | 8.2.1 x64 | Core, Prevent, Firewall | Workstations |   | Latchkey 5.2.4 to 5.4.3 (script, before Stonewarden). The old client breaks next to the new firewall. | 2026-01-16 | 10:00 | 11:00 | Leilani at the IT bench, Console (Amarillo) |   | Win 11 Pro 24H2 |
| FD-AMA-D001 | Amarillo | Board room | Desktop | Install | 8.2.1 x64 | Core, Prevent, Firewall | Workstations |   | None | 2026-01-16 | 18:30 | 19:30 | Console (Amarillo) |   | Win 11 Pro 23H2 |
| FD-AMA-D010 | Amarillo | Lobby kiosk | Desktop | Install | 8.2.1 x64 | Core, Prevent, Firewall | Workstations |   | None | 2026-01-16 | 18:30 | 19:30 | Console (Amarillo) |   | Win 11 Pro 24H2 |
| FD-AMA-D024 | Amarillo | Training room | Desktop | Install | 8.2.1 x64 | Core, Prevent, Firewall | Workstations |   | None | 2026-01-16 | 18:30 | 19:30 | Console (Amarillo) |   | Win 11 Pro 24H2 |
| FD-AMA-D025 | Amarillo | Print room | Desktop | Install | 8.2.1 x64 | Core, Prevent, Firewall | Workstations |   | None | 2026-01-16 | 18:30 | 19:30 | Console (Amarillo) |   | Win 11 Pro 24H2 |
| FD-AMA-D030 | Amarillo | Conference B | Desktop | Install | 8.2.1 x64 | Core, Prevent, Firewall | Workstations |   | None | 2026-01-16 | 18:30 | 19:30 | Console (Amarillo) |   | Win 11 Pro 23H2 |
| FD-AMA-D035 | Amarillo | Mail room | Desktop | Install | 8.2.1 x64 | Core, Prevent, Firewall | Workstations |   | None | 2026-01-16 | 18:30 | 19:30 | Console (Amarillo) |   | Win 11 Pro 24H2 |
| FD-AMA-D038 | Amarillo | Records scan station | Desktop | Install | 8.2.1 x64 | Core, Prevent, Firewall | Workstations |   | None | 2026-01-16 | 18:30 | 19:30 | Console (Amarillo) |   | Win 10 Pro 22H2 |
| FD-DHT-O04 | Dalhart | Feed office | Desktop | Install | 8.2.1 x64 | Core, Prevent, Firewall, Relay | YardRelays |   | Set the 8090 rule (in the CSV). Tape a "leave on" note to it. | 2026-01-16 | 19:00 | 20:20 | Console (Amarillo) | Yard relay: wired, never sleeps, enough disk, no SQL Server. Goes on before the rest of the yard. | Win 11 Pro 23H2 |
| FD-DMS-MO1 | Dumas | Mill office | Desktop | Install | 8.2.1 x64 | Core, Prevent, Firewall, Relay | YardRelays |   | Set the 8090 rule (in the CSV). Tape a "leave on" note to it. | 2026-01-16 | 19:00 | 19:50 | Console (Amarillo) | Yard relay: wired, never sleeps, enough disk, no SQL Server. Goes on before the rest of the yard. Mill office PC, not a batching station or scale house. | Win 10 Pro 22H2 |
| FD-HER-MO1 | Hereford | Mill office | Desktop | Install | 8.2.1 x64 | Core, Prevent, Firewall, Relay | YardRelays |   | Set the 8090 rule (in the CSV). Tape a "leave on" note to it. | 2026-01-16 | 19:00 | 19:50 | Console (Amarillo) | Yard relay: wired, never sleeps, enough disk, no SQL Server. Goes on before the rest of the yard. Mill office PC, not a batching station or scale house. | Win 10 Pro 22H2 |
| FD-VEG-O02 | Vega | Yard clerk | Desktop | Install | 8.2.1 x64 | Core, Prevent, Firewall, Relay | YardRelays |   | Set the 8090 rule (in the CSV). Tape a "leave on" note to it. | 2026-01-16 | 19:00 | 20:05 | Console (Amarillo) | Yard relay: wired, never sleeps, enough disk, no SQL Server. Goes on before the rest of the yard. | Win 10 Pro 22H2 |
| FD-AMA-ACC01 | Amarillo | Server room | Server | Install | 8.2.1 x64 | Core, Prevent, Firewall | Servers |   | .NET 4.8 (4.7.2 now). The script adds it before the first restart. Windows Defender comes off in the same step as Kestrel (script). Firewall rules loaded. Last backup good. Files copied that afternoon. | 2026-01-17 | 21:00 | 22:40 | Console (Amarillo) | Only night that works: needs a Saturday, and it is frozen from Jan 23, 5 PM to Feb 5. Rides on the HV02 restarts. | Win Server 2016 |
| FD-AMA-APP01 | Amarillo | Server room | Server | Install | 8.2.1 x64 | Core, Prevent, Firewall | Servers |   | Windows Defender comes off in the same step as Kestrel (script). Firewall rules loaded. Last backup good. Files copied that afternoon. | 2026-01-17 | 21:00 | 22:40 | Console (Amarillo) | Saturday only. Rides on the HV02 restarts. | Win Server 2022 |
| FD-AMA-HV02 | Amarillo | Server room | Server | Install | 8.2.1 x64 | Core, Prevent, Firewall | Servers |   | .NET 4.8 (4.7.2 now). The script adds it before the first restart. Windows Defender comes off in the same step as Kestrel (script). Firewall rules loaded. Last backup good. Files copied that afternoon. Shut guests down by hand before each restart. A saved guest has not restarted. | 2026-01-17 | 21:00 | 22:40 | Console (Amarillo) | Restarting it takes ACC01 down, so it has to be this Saturday, before the Jan 23 freeze. | Win Server 2019 |
| FD-AMA-HV01 | Amarillo | Server room | Server | Install | 8.2.1 x64 | Core, Prevent, Firewall | Servers |   | .NET 4.8 (4.7.2 now). The script adds it before the first restart. Windows Defender comes off in the same step as Kestrel (script). Firewall rules loaded. Last backup good. Files copied that afternoon. Shut guests down by hand before each restart. A saved guest has not restarted. | 2026-01-17 | 22:45 | 00:25 | Console (Amarillo) | Restarting it takes SQL01 down, so it has to be this Saturday, before the Jan 23 freeze. | Win Server 2019 |
| FD-AMA-SQL01 | Amarillo | Server room | Server | Install | 8.2.1 x64 | Core, Prevent, Firewall | Servers |   | .NET 4.8 (4.7.2 now). The script adds it before the first restart. Windows Defender comes off in the same step as Kestrel (script). Firewall rules loaded. Last backup good. Files copied that afternoon. | 2026-01-17 | 22:45 | 00:25 | Console (Amarillo) | Only night that works: needs a Saturday, and it is frozen from Jan 23, 5 PM to Feb 5. Rides on the HV01 restarts. | Win Server 2019 |
| FD-FRI-HMI-B | Friona | Batching control | HMI | Install | 7.9.6 LTS x64 | Core, Prevent | MillStations | FD-FRI-MO1:8090 | Mill down and handed over. FD-FRI-MO1 working as relay. Standby: goes first. | 2026-01-18 | 13:25 | 14:00 | Leilani at the stations, Console (Amarillo) | FeedLine 7.1. Plains Batch supports only 7.9 LTS with prevention. No Stonewarden firewall: Windows Defender Firewall stays on with its rules. | Win 10 IoT LTSC 2019 |
| FD-FRI-SCALE1 | Friona | Scale house | Desktop | Install | 8.2.1 x64 | Core, Prevent, Firewall | ScaleHouses | FD-FRI-MO1:8090 | Mill down, so no trucks. Firewall rules loaded. | 2026-01-18 | 13:25 | 14:15 | Dakota at the scale house, Console (Amarillo) | SQL Express keeps it from being a relay. Must accept the scale and YardBook, see the firewall CSV. | Win 10 Pro 22H2 |
| FD-FRI-HMI-A | Friona | Batching control | HMI | Install | 7.9.6 LTS x64 | Core, Prevent | MillStations | FD-FRI-MO1:8090 | Mill down and handed over. FD-FRI-MO1 working as relay. Primary: only after the standby is healthy and the status bar shows SYNC OK. | 2026-01-18 | 14:10 | 14:45 | Leilani at the stations, Console (Amarillo) | FeedLine 7.1. Plains Batch supports only 7.9 LTS with prevention. No Stonewarden firewall: Windows Defender Firewall stays on with its rules. | Win 10 IoT LTSC 2019 |
| FD-AMA-D002 | Amarillo | Customer statements | Desktop | Install | 8.2.1 x64 | Core, Prevent, Firewall | Workstations |   | None | 2026-01-19 | 10:00 | 11:15 | Console (Amarillo) |   | Win 10 Pro 22H2 |
| FD-AMA-D003 | Amarillo | Nutrition | Desktop | Install | 8.2.1 x64 | Core, Prevent, Firewall | Workstations |   | None | 2026-01-19 | 10:00 | 11:15 | Console (Amarillo) |   | Win 11 Pro 23H2 |
| FD-AMA-D004 | Amarillo | Payroll, Accounting | Desktop | Install | 8.2.1 x64 | Core, Prevent, Firewall | Workstations |   | None | 2026-01-19 | 10:00 | 11:15 | Console (Amarillo) | Must be done before Accounting freezes on Jan 23, 5 PM. | Win 11 Pro 24H2 |
| FD-AMA-D005 | Amarillo | Risk desk | Desktop | Install | 8.2.1 x64 | Core, Prevent, Firewall | Workstations |   | None | 2026-01-19 | 10:00 | 11:15 | Console (Amarillo) |   | Win 10 Pro 22H2 |
| FD-AMA-D011 | Amarillo | Cattle accounting | Desktop | Install | 8.2.1 x64 | Core, Prevent, Firewall | Workstations |   | None | 2026-01-19 | 10:00 | 11:15 | Console (Amarillo) | Must be done before Accounting freezes on Jan 23, 5 PM. | Win 11 Pro 24H2 |
| FD-AMA-D014 | Amarillo | AP clerk, Accounting | Desktop | Install | 8.2.1 x64 | Core, Prevent, Firewall | Workstations |   | Free up disk space: 5.1 GB free, setup needs 8. Get it to 12 or more by Fri Jan 16 (console, with the user). | 2026-01-19 | 10:00 | 11:15 | Console (Amarillo) | Must be done before Accounting freezes on Jan 23, 5 PM. | Win 11 Pro 24H2 |
| FD-AMA-D016 | Amarillo | AP clerk, Accounting | Desktop | Install | 8.2.1 x64 | Core, Prevent, Firewall | Workstations |   | None | 2026-01-19 | 10:00 | 11:15 | Console (Amarillo) | Must be done before Accounting freezes on Jan 23, 5 PM. | Win 11 Pro 24H2 |
| FD-AMA-D018 | Amarillo | Payroll, Accounting | Desktop | Install | 8.2.1 x64 | Core, Prevent, Firewall | Workstations |   | None | 2026-01-19 | 10:00 | 11:15 | Console (Amarillo) | Must be done before Accounting freezes on Jan 23, 5 PM. | Win 11 Pro 24H2 |
| FD-AMA-D028 | Amarillo | Cattle accounting | Desktop | Install | 8.2.1 x64 | Core, Prevent, Firewall | Workstations |   | None | 2026-01-19 | 10:00 | 11:15 | Console (Amarillo) | Must be done before Accounting freezes on Jan 23, 5 PM. | Win 11 Pro 24H2 |
| FD-AMA-D036 | Amarillo | Accounting temp | Desktop | Install | 8.2.1 x64 | Core, Prevent, Firewall | Workstations |   | None | 2026-01-19 | 10:00 | 11:15 | Console (Amarillo) | Must be done before Accounting freezes on Jan 23, 5 PM. | Win 11 Pro 24H2 |
| FD-AMA-D039 | Amarillo | AR / customer billing, Accounting | Desktop | Install | 8.2.1 x64 | Core, Prevent, Firewall | Workstations |   | None | 2026-01-19 | 10:00 | 11:15 | Console (Amarillo) | Must be done before Accounting freezes on Jan 23, 5 PM. | Win 11 Pro 24H2 |
| FD-AMA-D042 | Amarillo | General ledger, Accounting | Desktop | Install | 8.2.1 x64 | Core, Prevent, Firewall | Workstations |   | None | 2026-01-19 | 10:00 | 11:15 | Console (Amarillo) | Must be done before Accounting freezes on Jan 23, 5 PM. | Win 10 Pro 22H2 |
| FD-AMA-D009 | Amarillo | Grain buyer | Desktop | Install | 8.2.1 x64 | Core, Prevent, Firewall | Workstations |   | None | 2026-01-19 | 11:30 | 12:45 | Console (Amarillo) |   | Win 11 Pro 23H2 |
| FD-AMA-D012 | Amarillo | Basis desk | Desktop | Install | 8.2.1 x64 | Core, Prevent, Firewall | Workstations |   | None | 2026-01-19 | 11:30 | 12:45 | Console (Amarillo) |   | Win 10 Pro 22H2 |
| FD-AMA-D020 | Amarillo | Hedge clerk | Desktop | Install | 8.2.1 x64 | Core, Prevent, Firewall | Workstations |   | None | 2026-01-19 | 11:30 | 12:45 | Console (Amarillo) |   | Win 11 Pro 23H2 |
| FD-AMA-D021 | Amarillo | Risk desk | Desktop | Install | 8.2.1 x64 | Core, Prevent, Firewall | Workstations |   | None | 2026-01-19 | 11:30 | 12:45 | Console (Amarillo) |   | Win 11 Pro 24H2 |
| FD-AMA-D022 | Amarillo | Safety | Desktop | Install | 8.2.1 x64 | Core, Prevent, Firewall | Workstations |   | None | 2026-01-19 | 11:30 | 12:45 | Console (Amarillo) |   | Win 11 Pro 23H2 |
| FD-AMA-D023 | Amarillo | Records | Desktop | Install | 8.2.1 x64 | Core, Prevent, Firewall | Workstations |   | None | 2026-01-19 | 11:30 | 12:45 | Console (Amarillo) |   | Win 11 Pro 24H2 |
| FD-AMA-D027 | Amarillo | Front desk | Desktop | Install | 8.2.1 x64 | Core, Prevent, Firewall | Workstations |   | None | 2026-01-19 | 11:30 | 12:45 | Console (Amarillo) |   | Win 10 Pro 22H2 |
| FD-AMA-D040 | Amarillo | HR | Desktop | Install | 8.2.1 x64 | Core, Prevent, Firewall | Workstations |   | Free up disk space: 6.6 GB free, setup needs 8. Get it to 12 or more by Fri Jan 16 (console, with the user). | 2026-01-19 | 11:30 | 12:45 | Console (Amarillo) |   | Win 11 Pro 24H2 |
| FD-AMA-D041 | Amarillo | Customer reports | Desktop | Install | 8.2.1 x64 | Core, Prevent, Firewall | Workstations |   | None | 2026-01-19 | 11:30 | 12:45 | Console (Amarillo) |   | Win 11 Pro 24H2 |
| FD-AMA-D044 | Amarillo | Exec assistant | Desktop | Install | 8.2.1 x64 | Core, Prevent, Firewall | Workstations |   | None | 2026-01-19 | 11:30 | 12:45 | Console (Amarillo) |   | Win 11 Pro 24H2 |
| FD-AMA-D045 | Amarillo | HR | Desktop | Install | 8.2.1 x64 | Core, Prevent, Firewall | Workstations |   | None | 2026-01-19 | 11:30 | 12:45 | Console (Amarillo) |   | Win 11 Pro 24H2 |
| FD-AMA-D046 | Amarillo | Benefits | Desktop | Install | 8.2.1 x64 | Core, Prevent, Firewall | Workstations |   | None | 2026-01-19 | 11:30 | 12:45 | Console (Amarillo) |   | Win 10 Pro 22H2 |
| FD-AMA-RDS02 | Amarillo | Server room | Server | Install | 8.2.1 x64 | Core, Prevent, Firewall | Servers |   | Windows Defender comes off in the same step as Kestrel (script). Firewall rules loaded. Last backup good. Files copied that afternoon. | 2026-01-19 | 20:00 | 20:45 | Console (Amarillo) | Yards can use the other remote desktop server while this one is down. | Win Server 2022 |
| FD-AMA-FS01 | Amarillo | Server room | Server | Install | 8.2.1 x64 | Core, Prevent, Firewall | Servers |   | Windows Defender comes off in the same step as Kestrel (script). Firewall rules loaded. Last backup good. Files copied that afternoon. | 2026-01-19 | 20:50 | 21:35 | Console (Amarillo) | The install files live here, so nothing else is copying during its slot. | Win Server 2019 |
| FD-AMA-L008 | Amarillo | Grain buyer (field) | Laptop | Install | 8.2.1 arm64 | Core, Prevent, Firewall | Workstations |   | Usually away: user brings it in. | 2026-01-20 | 10:00 | 11:00 | Leilani at the IT bench, Console (Amarillo) | ARM processor: the x64 package stops on it. First ARM machine we have tried, so it is done at the bench. | Win 11 Pro 24H2 |

… (114 more rows and more columns in the original file)

**Sheet: Server nights and mill days**

| Server nights and mill days, step by step |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Clock times come from the pilot jobs and Jordan's restart times. "Run the job" means the install script in RMM with -WindowConfirmed, set to run again after a restart. |   |   |   |   |   |   |
| Date | Start | End | Machine | What to do | Who | Good when, and when to stop |
| Wednesday, January 14: before any agent goes on |   |   |   |   |   |   |
| 2026-01-14 |   |   | Stonewarden console | Create these five policy groups with exactly these names: Workstations, YardRelays, Servers, ScaleHouses, MillStations. Then import stonewarden\_firewall\_rules.csv. | Tamika | 67 rules in, no errors. A machine whose group does not exist lands in Unassigned, which blocks all new inbound connections. |
| 2026-01-14 |   |   | Stonewarden console | Move Jordan's seven pilot machines to their groups: TESTVM in Servers, BENCH in MillStations, the other five in Workstations. If agents can upgrade themselves, turn that off for MillStations. | Tamika | A batching station that moves itself to 8.x loses Plains Batch support. |
| 2026-01-14 |   |   | RMM and Kestrel console | Check that SW\_TOKEN and KESTREL\_PW are filled in. Save the Kestrel 14 installer somewhere handy for backing out a batching station. | Console (Amarillo) |   |
| Thursday, January 15: prove the script, then the first two servers |   |   |   |   |   |   |
| 2026-01-15 | 10:00 | 10:30 | FD-AMA-TESTVM | Run the job. It only takes off Windows Defender. Restart, let the job check itself, then copy a large file. | Console (Amarillo) | MsMpEng is gone and the disk no longer sits at 100 percent. If Defender will not come off, do not do servers tonight. |
| 2026-01-15 | 11:00 | 11:45 | FD-AMA-D032 | First full run of the script, on an IT bench PC. D026 and D034 follow at 1:00 PM. | Console (Amarillo) | Two restarts, then RESULT=HEALTHY with no help. If not, nothing else runs until it is fixed. |
| 2026-01-15 | 15:00 | 16:00 | FD-AMA-RDS01, FD-AMA-DC02 | Run the script with -Mode Stage to copy the files early. | Console (Amarillo) | RESULT=STAGED. |
| 2026-01-15 | 19:00 | 20:05 | FD-FRI-MO1 | Friona relay. Copy takes about 25 minutes on the yard link, install about 40. It then downloads 4.2 GB for about 70 more minutes. | Console (Amarillo) | Friday morning, from another Friona PC, both packages open at http://FD-FRI-MO1:8090/pkg/. Friona's batching stations still show in RMM. |
| 2026-01-15 | 20:00 | 20:10 | FD-AMA-RDS01 | Run the job. Ask anyone signed in to move to RDS02 first. Takes off Kestrel and Windows Defender. | Console (Amarillo) | Output ends RESULT=RESTART\_NEEDED. Anything else: stop. The last line says what happened. |
| 2026-01-15 | 20:10 | 20:14 | FD-AMA-RDS01 | Restart from RMM. The job carries on by itself. | Console (Amarillo) | Back in 4 minutes. |
| 2026-01-15 | 20:14 | 20:28 | FD-AMA-RDS01 | Stonewarden goes on. Its network card drops for 5 to 15 seconds. | Console (Amarillo) | RESULT=RESTART\_NEEDED again. |
| 2026-01-15 | 20:28 | 20:32 | FD-AMA-RDS01 | Restart from RMM. | Console (Amarillo) |   |
| 2026-01-15 | 20:32 | 20:45 | FD-AMA-RDS01 | Wait for green, then test: sign in by remote desktop from a Friona or Hereford PC. | Console (Amarillo) | RESULT=HEALTHY and the test works. Done by 8:45 PM. First machine with real firewall rules, so do not start DC02 until this passes. |
| 2026-01-15 | 20:50 | 21:00 | FD-AMA-DC02 | Run the job. Takes off Kestrel and Windows Defender. | Console (Amarillo) | Output ends RESULT=RESTART\_NEEDED. Anything else: stop. The last line says what happened. |
| 2026-01-15 | 21:00 | 21:04 | FD-AMA-DC02 | Restart from RMM. The job carries on by itself. | Console (Amarillo) | Back in 4 minutes. |
| 2026-01-15 | 21:04 | 21:18 | FD-AMA-DC02 | Stonewarden goes on. Its network card drops for 5 to 15 seconds. | Console (Amarillo) | RESULT=RESTART\_NEEDED again. |
| 2026-01-15 | 21:18 | 21:22 | FD-AMA-DC02 | Restart from RMM. | Console (Amarillo) |   |
| 2026-01-15 | 21:22 | 21:35 | FD-AMA-DC02 | Wait for green, then test: look up a name against 10.20.10.6 from a yard PC, run dcdiag and repadmin /replsummary. | Console (Amarillo) | RESULT=HEALTHY and the test works. Back out if it is not right by 10:00 PM. Window closes 10:30. |
| Saturday, January 17, 9 PM to 2 AM: both Hyper-V hosts, YardBook, LedgerWorks and SQL |   |   |   |   |   |   |
| 2026-01-16 | 15:00 | 16:00 | HV01, HV02, SQL01, APP01, ACC01 | Run with -Mode Stage. The host install drops the guests' network for a moment, so every file has to be on the disk first. | Console (Amarillo) | RESULT=STAGED on all five. |
| 2026-01-17 | 17:00 | 20:30 | FD-AMA-BKP01 | Run an extra VaultLine backup of SQL01, ACC01 and APP01. There is no scheduled job on Saturday night. | Console (Amarillo) | All three finished by 8:30 PM. No backup, no start. |
| 2026-01-17 | 20:30 | 21:00 | FD-AMA-DC02 | Check DC02 and RDS01 are still healthy from Thursday. | Console (Amarillo) | DC02 has to carry sign-ins while HV01 is down. |
| 2026-01-17 | 21:00 | 21:15 | HV02, APP01, ACC01 | Run the job on all three. Takes off Kestrel and Defender, adds .NET 4.8 on HV02 and ACC01. YardBook and LedgerWorks are down from here. | Console (Amarillo) | All three say RESULT=RESTART\_NEEDED. |
| 2026-01-17 | 21:15 | 21:39 | HV02, APP01, ACC01 | Shut down APP01, ACC01, MGT01, RDS01, then DC02, from inside Windows. Do not save them. Restart HV02. Start DC02 first, then the rest. | Console (Amarillo) | 24 minutes: 14 for the host, 10 for the guests. This restart counts for the guests too. |
| 2026-01-17 | 21:39 | 21:53 | HV02, APP01, ACC01 | Stonewarden goes on all three. Each job starts again by itself when its machine is up. | Console (Amarillo) | RESULT=RESTART\_NEEDED on all three. |
| 2026-01-17 | 21:53 | 22:17 | HV02, APP01, ACC01 | Same shutdown, host restart and start order again. | Console (Amarillo) |   |
| 2026-01-17 | 22:17 | 22:40 | HV02, APP01, ACC01 | Wait for green (8 minutes), then test: YardBook from a yard PC, scale tickets coming in from a yard, LedgerWorks from an Accounting PC and over VPN, Hyper-V Replica health. | Console (Amarillo) | RESULT=HEALTHY on all three and every test works. |
| 2026-01-17 | 22:40 | 22:45 | Go or no go | Start HV01 only if HV02 is healthy and it is before 11:45 PM. | Console (Amarillo) | If not, back out HV02 or leave it as it is, and HV01 and SQL01 move to Saturday, February 7, 9 PM, on the Kestrel extension. |
| 2026-01-17 | 22:45 | 23:00 | HV01, SQL01 | Run the job on both. Takes off Kestrel and Defender, adds .NET 4.8. | Console (Amarillo) | Both say RESULT=RESTART\_NEEDED. |
| 2026-01-17 | 23:00 | 23:24 | HV01, SQL01 | Shut down SQL01, FS01, DOC01, RDS02, then DC01. Restart HV01. Start DC01 first, then SQL01, then the rest. | Console (Amarillo) | Shared files, new Wi-Fi and VPN sign-ins are down while HV01 is. |
| 2026-01-17 | 23:24 | 23:38 | HV01, SQL01 | Stonewarden goes on both. | Console (Amarillo) | RESULT=RESTART\_NEEDED on both. |
| 2026-01-17 | 23:38 | 00:02 | HV01, SQL01 | Same shutdown, host restart and start order again. | Console (Amarillo) |   |
| 2026-01-18 | 00:02 | 00:25 | HV01, SQL01 | Wait for green, then restart the YardBook and LedgerWorks services (they lost the database). Repeat all the 10:17 PM tests, plus a report, a Wi-Fi sign-in, and a small VaultLine backup of HV01. | Console (Amarillo) | RESULT=HEALTHY on both and every test works. |
| 2026-01-18 | 00:25 | 01:15 | Spare time | For whatever went wrong. | Console (Amarillo) | 1:15 AM is the last moment to start backing out. Everything is up by 2:00 AM. The weekly full backup starts at 2:30. |
| 2026-01-18 | 08:00 | 08:15 | FD-AMA-BKP01 | Check that the weekly full backup finished. Hold Windows Update restarts on HV01, HV02, SQL01 and ACC01 until February 5, 8 AM. | Console (Amarillo) |   |
| Sunday, January 18: Friona mill |   |   |   |   |   |   |
| 2026-01-18 | 11:15 | 13:00 | Travel | Leilani and Dakota drive Amarillo to Friona, 75 minutes. | Leilani, Dakota | Before leaving: the Friona relay serves the 7.9.6 package. |
| 2026-01-18 | 13:00 | 13:20 | Friona mill | Mill crew runs out the bins and hands the mill over. | Leilani and mill crew | Mill is down and the flaker is empty. |
| 2026-01-18 | 13:20 | 13:25 | FD-FRI-HMI-B, FD-FRI-HMI-A | Run with -Mode Stage -WindowConfirmed on both. 7.9.6 comes from FD-FRI-MO1. | Console (Amarillo) | RESULT=STAGED on both. If not, hand the mill back. Nothing has changed. |
| 2026-01-18 | 13:25 | 14:00 | FD-FRI-HMI-B | STANDBY FIRST. Run the job on B. Leilani restarts it each time it says RESTART\_NEEDED (about 8 and 26 minutes in). | Leilani at the stations, Console (Amarillo) | RESULT=HEALTHY, FeedLine opens, Windows Firewall still on. If it fails, back it out and run the mill on the primary. |
| 2026-01-18 | 13:25 | 14:15 | FD-FRI-SCALE1 | Scale house PC, at the same time as the stations. Runs and restarts by itself. | Dakota at the scale house, Console (Amarillo) | Make a test ticket. Weight shows, the printer works, and APP01 pulls the ticket. SQL Browser and the ticket database answer. |
| 2026-01-18 | 14:00 | 14:10 | Friona, both stations | Let the pair resync for a full 10 minutes. | Leilani | Status bar shows SYNC OK. Do not start A without it, and not after 3:50 PM. One station on each product is supported, so stopping here is safe. |
| 2026-01-18 | 14:10 | 14:45 | FD-FRI-HMI-A | PRIMARY. Same job and two restarts on A. Never both stations down at once. | Leilani at the stations, Console (Amarillo) | RESULT=HEALTHY and FeedLine opens. |
| 2026-01-18 | 14:45 | 14:50 | Friona, both stations | Final look at both. | Leilani | SYNC OK. |
| 2026-01-18 | 14:50 | 15:20 | Friona mill | Mill crew restarts and runs a test batch. | Leilani and mill crew | Good batch by 3:20 PM. Has to be finished by 5:00 PM. |
| Monday, January 19 to Saturday, January 24: Friona feeds for a week before anyone touches another mill |   |   |   |   |   |   |
| 2026-01-19 | 07:00 | 07:15 | Friona mill | Every morning through Saturday: both stations healthy in the console and on SYNC OK, tickets coming in, no complaints from the mill. Write it down. | Console (Amarillo), Matthew | Any trouble resets the week. Vega, Hereford, Dalhart and the Dumas scale house then wait for a clean Monday to Saturday. |
| 2026-01-23 | 12:00 |   | Kestrel extension | Nadia needs the order for 25 devices by lunchtime. This is before we know how Friona did, so order it either way. | Tamika | \$105.00 covers the two Dumas stations, the Hereford grain tester and up to 22 machines that slip. |
| 2026-01-24 | 18:00 | 18:30 | Go or no go | Ask Matthew whether Friona fed Monday through Saturday with no trouble. Get Rebecca's yes. | Tamika, Matthew, Rebecca | No clear yes, no Sunday. |
| Monday, January 19, 8:00 PM: remote desktop and file server |   |   |   |   |   |   |
| 2026-01-19 | 20:00 | 20:10 | FD-AMA-RDS02 | Run the job. Copy its files at 3 PM. Ask anyone signed in to move to RDS01 first. Takes off Kestrel and Windows Defender. | Console (Amarillo) | Output ends RESULT=RESTART\_NEEDED. Anything else: stop. The last line says what happened. |
| 2026-01-19 | 20:10 | 20:14 | FD-AMA-RDS02 | Restart from RMM. The job carries on by itself. | Console (Amarillo) | Back in 4 minutes. |
| 2026-01-19 | 20:14 | 20:28 | FD-AMA-RDS02 | Stonewarden goes on. Its network card drops for 5 to 15 seconds. | Console (Amarillo) | RESULT=RESTART\_NEEDED again. |
| 2026-01-19 | 20:28 | 20:32 | FD-AMA-RDS02 | Restart from RMM. | Console (Amarillo) |   |
| 2026-01-19 | 20:32 | 20:45 | FD-AMA-RDS02 | Wait for green, then test: sign in by remote desktop from a yard PC. | Console (Amarillo) | RESULT=HEALTHY and the test works. Done by 8:45 PM. |
| 2026-01-19 | 20:50 | 21:00 | FD-AMA-FS01 | Run the job. Copy its files at 3 PM. Nothing else may be copying from it. Takes off Kestrel and Windows Defender. | Console (Amarillo) | Output ends RESULT=RESTART\_NEEDED. Anything else: stop. The last line says what happened. |

… (71 more rows in the original file)

**Sheet: Calendar**

| Day by day |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Counts come from the All machines sheet. The 25 limit is on desktops; laptops are done in the daytime with the user there. |   |   |   |   |   |   |   |   |
| Date | What happens | Desktops | Laptops | Servers | Batching stations | Desktops 25 or fewer? | Where Leilani and Dakota are | What people may call about next morning |
| 2026-01-15 | TESTVM fix, three IT PCs, Friona relay, RDS01 and DC02 | 4 | 0 | 3 | 0 | Yes | Both in Amarillo | IT only |
| 2026-01-16 | Seven shared office PCs, the other four relays, first four laptops at the bench | 11 | 4 | 0 | 0 | Yes | Leilani at the IT bench | Kiosk, board room, print room, mail room |
| 2026-01-17 | Hyper-V hosts, SQL01, APP01, ACC01, 9 PM to 12:25 AM | 0 | 0 | 5 | 0 | Yes | Both off | YardBook and LedgerWorks on Sunday |
| 2026-01-18 | Friona mill and scale house, 1 to 5 PM | 1 | 0 | 0 | 2 | Yes | Both in Friona | Friona tickets and batching |
| 2026-01-19 | Office closed. 24 Amarillo desktops in the daytime, including all of Accounting. RDS02 and FS01 at 8 PM | 24 | 0 | 2 | 0 | Yes | Both in Amarillo | Busiest morning: Tuesday. Accounting, HR, Customer Service, printing |
| 2026-01-20 | Trucking and feed desks, Friona yard, laptops, DC01 and MGT01 | 15 | 9 | 2 | 0 | Yes | Leilani at the IT bench, Dakota in Friona from 4 PM | Dispatch, Friona, anyone who cannot get on Wi-Fi or VPN |
| 2026-01-21 | Hereford yard, laptops, DOC01 and BKP01 | 8 | 10 | 2 | 0 | Yes | Leilani at the IT bench, then Hereford from 4 PM | Hereford, PaperTrail |
| 2026-01-22 | Vega and Dumas yards, laptops. Spare server night. Ask Accounting if anything is off, while it can still be fixed | 11 | 12 | 0 | 0 | Yes | Leilani in Vega, Dakota in Dumas, from 4 PM | Vega, Dumas |
| 2026-01-23 | Nothing scheduled. Kestrel order by lunchtime. Accounting freeze starts 5 PM | 0 | 0 | 0 | 0 | Yes | Leilani in Amarillo, Dakota out |   |
| 2026-01-24 | Nothing scheduled. Friona go or no go at 6 PM | 0 | 0 | 0 | 0 | Yes | Dakota out |   |
| 2026-01-25 | Vega mill at noon, Hereford mill at 3 PM, three scale houses | 3 | 0 | 0 | 4 | Yes | Leilani in Vega, then Hereford. Dakota out | Tickets and batching at Vega, Hereford, Dumas scale house |
| 2026-01-26 | Two Windows updates at the bench, laptops, Vega mill office | 1 | 5 | 0 | 0 | Yes | Leilani at the IT bench. Dakota out |   |
| 2026-01-27 | Dalhart yard, laptops | 6 | 7 | 0 | 0 | Yes | Dakota in Dalhart from 4 PM | Dalhart |
| 2026-01-28 | Dalhart mill, scale house and mill office, 6 to 10 PM | 2 | 0 | 0 | 2 | Yes | Dakota in Dalhart | Dalhart tickets and batching |
| 2026-01-29 | Catch-up night for anything missed | 0 | 0 | 0 | 0 | Yes | Both in Amarillo |   |
| 2026-01-30 | Catch-up night. Pick the machines for the extension in the Kestrel console | 0 | 0 | 0 | 0 | Yes | Both in Amarillo |   |
| 2026-02-01 | Fallback Sunday for Hereford or the Dumas scale house | 0 | 0 | 0 | 0 | Yes | Either one |   |
| 2026-02-07 | Fallback Saturday for SQL01, ACC01 or a Hyper-V host, 9 PM to 2 AM | 0 | 0 | 0 | 0 | Yes |   |   |
| 2026-02-15 | Dumas batching stations, 1 to 5 PM | 0 | 0 | 0 | 2 | Yes | Dakota in Dumas | Dumas batching |
| Total |   | 86 | 47 | 14 | 10 |   |   |   |
| Each morning at 6:30, before the phones open: filter All machines to last night's date and check that every RMM job ended RESULT=HEALTHY. "Success" alone can mean it is still waiting on a restart. |   |   |   |   |   |   |   |   |

**Sheet: Groups and relays**

| Policy groups and yard relays |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Policy group | Machines | Package | Features | Who is in it |   |   |   |
| Workstations | 128 | 8.2.1 | Core, Prevent, Firewall | All desktops and laptops not listed below |   |   |   |
| YardRelays | 5 | 8.2.1 | Core, Prevent, Firewall, Relay | One PC at each yard |   |   |   |
| Servers | 14 | 8.2.1, DOC01 7.9.6 | Core, Prevent, Firewall | All Amarillo servers and TESTVM |   |   |   |
| ScaleHouses | 5 | 8.2.1 | Core, Prevent, Firewall | The five ticket PCs |   |   |   |
| MillStations | 11 | 7.9.6 LTS | Core, Prevent | All batching stations and the bench spare. Never the firewall |   |   |   |
| Relay | Yard | Link, Mbps | Install | Its own 1.4 GB package, overnight rate | Then downloads (content plus both packages, 4.2 GB) | Ready to serve about | Why this one |
| FD-FRI-MO1 | Friona | 10 | 2026-01-15 19:00 | 23 | 69 | 9:15 PM | Mill office PC. Needed first, for Sunday the 18th. |
| FD-HER-MO1 | Hereford | 25 | 2026-01-16 19:00 | 9 | 28 | 8:20 PM | Mill office PC. The customer lobby PC never sleeps either but is on Wi-Fi. |
| FD-VEG-O02 | Vega | 10 | 2026-01-16 19:00 | 23 | 69 | 9:15 PM | Yard clerk PC. The mill office PC has only 31 GB free and would need 40 after install. |
| FD-DHT-O04 | Dalhart | 6 | 2026-01-16 19:00 | 38 | 116 | 10:15 PM | Feed office PC. The mill office PC is on Windows 10 21H2. |
| FD-DMS-MO1 | Dumas | 25 | 2026-01-16 19:00 | 9 | 28 | 8:20 PM | Mill office PC. The only wired PC there that never sleeps, besides the scale house with SQL. |
| Without relays every yard PC would pull 1.4 GB over the yard link. At Dalhart that is 38 minutes each, one after another, and the batching stations have no internet at all. |   |   |   |   |   |   |   |
| Every relay is set to serve the 7.9.6 agents as well (RELAYLEGACY=1), for the batching stations. |   |   |   |   |   |   |   |
| Yard laptops copy their files from the relay but are not tied to it, because they leave the yard and can reach the internet themselves. |   |   |   |   |   |   |   |

**Sheet: Firewall rule check**

| What happened to each Windows rule Jordan exported |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| 67 rules are in the CSV. 41 of the 45 exported rules carried over, 4 did not. The rest of the CSV replaces built-in Windows rules that were not in the export, and opens the relays. |   |   |   |   |   |   |
| Computer | Windows rule | Protocol | Port | Allowed from | Result | New rule name, or why it was left out |
| FD-AMA-APP01 | YardBook feed truck sync (v4) | TCP | 9100 | Any | Left out | Nothing listens on 9100. Only v5 (9200) is running. It was open to any address. |
| FD-AMA-ACC01 | TEMP vendor VNC | TCP | 5900 | Any | Left out | Nothing listens on 5900. Temporary vendor access on the payroll server, open to any address. |
| FD-AMA-MGT01 | syslog test | UDP | 514 | Any | Left out | Nothing listens on 514. A test that was left behind, open to any address. |
| FD-HER-SCALE1 | Scale SQL | TCP | 51422 | 10.31.50.0/24, 10.20.10.22 | Left out | Old port. SQL Express is on 49712 now, nothing listens on 51422. |
| FD-AMA-HV01 | VaultLine agent control | TCP | 9395 | 10.20.10.30 | Kept | HV01 - VaultLine agent control. |
| FD-AMA-HV01 | VaultLine agent data | TCP | 2500-3300 | 10.20.10.30 | Kept | HV01 - VaultLine agent data. Nothing was listening at 10:40 AM because no backup was running. |
| FD-AMA-HV02 | VaultLine agent control | TCP | 9395 | 10.20.10.30 | Kept | HV02 - VaultLine agent control. |
| FD-AMA-HV02 | VaultLine agent data | TCP | 2500-3300 | 10.20.10.30 | Kept | HV02 - VaultLine agent data. Nothing was listening at 10:40 AM because no backup was running. |
| FD-AMA-SQL01 | VaultLine agent control | TCP | 9395 | 10.20.10.30 | Kept | SQL01 - VaultLine agent control. |
| FD-AMA-SQL01 | VaultLine agent data | TCP | 2500-3300 | 10.20.10.30 | Kept | SQL01 - VaultLine agent data. Nothing was listening at 10:40 AM because no backup was running. |
| FD-AMA-ACC01 | VaultLine agent control | TCP | 9395 | 10.20.10.30 | Kept | ACC01 - VaultLine agent control. |
| FD-AMA-ACC01 | VaultLine agent data | TCP | 2500-3300 | 10.20.10.30 | Kept | ACC01 - VaultLine agent data. Nothing was listening at 10:40 AM because no backup was running. |
| FD-AMA-FS01 | VaultLine agent control | TCP | 9395 | 10.20.10.30 | Kept | FS01 - VaultLine agent control. |
| FD-AMA-FS01 | VaultLine agent data | TCP | 2500-3300 | 10.20.10.30 | Kept | FS01 - VaultLine agent data. Nothing was listening at 10:40 AM because no backup was running. |
| FD-AMA-DOC01 | VaultLine agent control | TCP | 9395 | 10.20.10.30 | Kept | DOC01 - VaultLine agent control. |
| FD-AMA-DOC01 | VaultLine agent data | TCP | 2500-3300 | 10.20.10.30 | Kept | DOC01 - VaultLine agent data. Nothing was listening at 10:40 AM because no backup was running. |
| FD-AMA-HV01 | Hyper-V Replica HTTPS (from HV02) | TCP | 443 | 10.20.10.12 | Kept | HV01 - Hyper-V Replica from HV02. |
| FD-AMA-HV02 | Hyper-V Replica HTTPS (from HV01) | TCP | 443 | 10.20.10.11 | Kept | HV02 - Hyper-V Replica from HV01. |
| FD-AMA-DC01 | NPS RADIUS - APs and VPN gateway | UDP | 1812,1813 | 10.20.10.1, 10.20.30.20-10.20.30.45 | Kept | Split into two rows, VPN gateway and access points. |
| FD-AMA-SQL01 | SQL Server default instance | TCP | 1433 | 10.20.10.0/24, 10.20.20.0/23, 10.31.0.0/16, 10.32.0.0/16, 10.33.0.0/16, 10.34.0.0/16, 10.35.0.0/16 | Kept | SQL01 - SQL Server. |
| FD-AMA-SQL01 | SSRS reports | TCP | 80 | 10.20.0.0/16, 10.31.0.0/16, 10.32.0.0/16, 10.33.0.0/16, 10.34.0.0/16, 10.35.0.0/16 | Kept | SQL01 - Reports. |
| FD-AMA-APP01 | YardBook web/API | TCP | 8443 | 10.20.0.0/16, 10.31.0.0/16, 10.32.0.0/16, 10.33.0.0/16, 10.34.0.0/16, 10.35.0.0/16 | Kept | APP01 - YardBook web and API. |
| FD-AMA-APP01 | YardBook feed truck sync v5 | TCP | 9200 | 10.31.0.0/16, 10.32.0.0/16, 10.33.0.0/16, 10.34.0.0/16, 10.35.0.0/16 | Kept | APP01 - Feed truck sync v5. |
| FD-AMA-ACC01 | LedgerWorks web | TCP | 443 | 10.20.20.0/23, 10.20.60.0/24 | Kept | ACC01 - LedgerWorks web. |
| FD-AMA-ACC01 | LedgerWorks client | TCP | 5650-5652 | 10.20.20.0/23, 10.20.10.26, 10.20.10.27, 10.20.60.0/24 | Kept | ACC01 - LedgerWorks client. |
| FD-AMA-DOC01 | PaperTrail imaging web | TCP | 8080 | 10.20.0.0/16, 10.31.0.0/16, 10.32.0.0/16, 10.33.0.0/16, 10.34.0.0/16, 10.35.0.0/16 | Kept | DOC01 - PaperTrail web. |
| FD-AMA-MGT01 | WSUS | TCP | 8530,8531 | 10.20.0.0/16, 10.31.0.0/16, 10.32.0.0/16, 10.33.0.0/16, 10.34.0.0/16, 10.35.0.0/16 | Kept | MGT01 - WSUS. |
| FD-AMA-MGT01 | Kestrel console | TCP | 8443 | 10.20.0.0/16, 10.31.0.0/16, 10.32.0.0/16, 10.33.0.0/16, 10.34.0.0/16, 10.35.0.0/16 | Kept | MGT01 - Kestrel console. Delete it once Kestrel is gone. |
| FD-AMA-BKP01 | VaultLine server console | TCP | 9392,9393 | 10.20.30.0/24 | Kept | BKP01 - VaultLine console. |
| FD-AMA-BKP01 | VaultLine repository data | TCP | 2500-3300 | 10.20.10.0/24 | Kept | BKP01 - VaultLine repository data. |
| FD-HER-SCALE1 | SQL Browser | UDP | 1434 | 10.31.50.0/24, 10.20.10.22 | Kept | HER SCALE1 - SQL Browser. |
| FD-HER-SCALE1 | Scale indicator | UDP | 10001 | 10.31.50.40 | Kept | HER SCALE1 - Scale indicator. |
| FD-HER-SCALE1 | Scale SQL - NEW port 6/12/25 | TCP | 49712 | 10.31.50.0/24, 10.20.10.22 | Changed | HER SCALE1 - Ticket database. Was one fixed port, now follows the SQL program on whatever port it uses. |
| FD-FRI-SCALE1 | SQL Browser | UDP | 1434 | 10.32.50.0/24, 10.20.10.22 | Kept | FRI SCALE1 - SQL Browser. |
| FD-FRI-SCALE1 | Scale indicator | UDP | 10001 | 10.32.50.40 | Kept | FRI SCALE1 - Scale indicator. |
| FD-FRI-SCALE1 | Scale SQL | TCP | 49688 | 10.32.50.0/24, 10.20.10.22 | Changed | FRI SCALE1 - Ticket database. Was one fixed port, now follows the SQL program on whatever port it uses. |
| FD-VEG-SCALE1 | SQL Browser | UDP | 1434 | 10.33.50.0/24, 10.20.10.22 | Kept | VEG SCALE1 - SQL Browser. |
| FD-VEG-SCALE1 | Scale indicator | UDP | 10001 | 10.33.50.40 | Kept | VEG SCALE1 - Scale indicator. |
| FD-VEG-SCALE1 | Scale SQL | TCP | 50233 | 10.33.50.0/24, 10.20.10.22 | Changed | VEG SCALE1 - Ticket database. Was one fixed port, now follows the SQL program on whatever port it uses. |
| FD-DHT-SCALE1 | SQL Browser | UDP | 1434 | 10.34.50.0/24, 10.20.10.22 | Kept | DHT SCALE1 - SQL Browser. |
| FD-DHT-SCALE1 | Scale indicator | UDP | 10001 | 10.34.50.40 | Kept | DHT SCALE1 - Scale indicator. |
| FD-DHT-SCALE1 | sqlservr.exe | TCP | By program | 10.34.50.0/24, 10.20.10.22 | Kept | DHT SCALE1 - Ticket database. Program rule, path checked against the listener list (port 49801 today). |
| FD-DMS-SCALE1 | SQL Browser | UDP | 1434 | 10.35.50.0/24, 10.20.10.22 | Kept | DMS SCALE1 - SQL Browser. |
| FD-DMS-SCALE1 | Scale indicator | UDP | 10001 | 10.35.50.40 | Kept | DMS SCALE1 - Scale indicator. |
| FD-DMS-SCALE1 | Scale SQL | TCP | 49733 | 10.35.50.0/24, 10.20.10.22 | Changed | DMS SCALE1 - Ticket database. Was one fixed port, now follows the SQL program on whatever port it uses. |
| On purpose not in the CSV, though something listens: NetBIOS 137 to 139, WinRM 47001, IPsec 500 and 4500, mDNS and LLMNR 5353 and 5355, RADIUS 1645 and 1646, and SQL Browser on SQL01 (a default instance does not need it). |   |   |   |   |   |   |
| Tighter than today: remote desktop to servers other than RDS01 and RDS02 is now from the IT subnet and VPN only. Windows allowed it from anywhere. |   |   |   |   |   |   |
| Batching stations are not here. They keep Windows Defender Firewall with the Plains Batch rules. |   |   |   |   |   |   |
