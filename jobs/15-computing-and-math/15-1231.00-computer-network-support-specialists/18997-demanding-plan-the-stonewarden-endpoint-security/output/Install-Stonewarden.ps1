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
        if ($IsServer)             { return (14393, 17763, 20348, 26100) -contains $Build }
        if ($IsLtsc)               { return (17763, 19044) -contains $Build }
        return (19045, 22631, 26100, 26200) -contains $Build
    }
    if ($IsServer) { return (9600, 14393, 17763, 20348) -contains $Build }
    if ($IsLtsc)   { return (17763, 19044) -contains $Build }
    return $Build -eq 19045
}

function Assert-Ready {
    $bad = @()
    if ($env:PROCESSOR_ARCHITECTURE -ne $Pkg.Arch) {
        $bad += "processor is $env:PROCESSOR_ARCHITECTURE, the planned package is for $($Pkg.Arch)"
    }
    if (-not (Test-OsSupported)) { $bad += "Windows build $Build is not supported by $($Pkg.File), update Windows first" }
    if ($IsServer -and $Build -eq 9600 -and -not (Get-HotFix -Id KB2919355 -ErrorAction SilentlyContinue)) {
        $bad += 'Server 2012 R2 needs KB2919355'
    }
    $os = Get-CimInstance Win32_OperatingSystem
    # A 4 GB machine reports a little under 4, so allow for memory the hardware keeps back.
    if (($os.TotalVisibleMemorySize / 1MB) -lt ($Pkg.RamGB - 0.5)) { $bad += "needs $($Pkg.RamGB) GB of memory" }

    $needGB = $Pkg.FreeGB
    if ($Me.Kind -eq 'RELAY') { $needGB += 40 }                 # 25 for a relay, 15 more to serve 7.9
    $disk = Get-CimInstance Win32_LogicalDisk -Filter "DeviceID='$env:SystemDrive'"
    $freeGB = [Math]::Round($disk.FreeSpace / 1GB, 1)
    if ($freeGB -lt $needGB) { $bad += "only $freeGB GB free on $env:SystemDrive, needs $needGB" }

    if ((Get-DotNetRelease) -lt $Pkg.DotNet -and -not $IsServer) { $bad += '.NET Framework is too old' }

    if ($Me.Relay) {
        $relayHost, $relayPort = $Me.Relay.Split(':')
        if (-not (Test-Port $relayHost ([int]$relayPort))) { $bad += "cannot reach the relay $($Me.Relay)" }
    }
    if ($Me.RelayProperty -ne '1' -and -not (Test-Port $EnrollHost 443)) { $bad += "cannot reach $EnrollHost on 443" }

    if (-not $env:SW_TOKEN) { $bad += 'SW_TOKEN is empty, check the RMM secure variable' }
    if ((Get-KestrelCode) -and -not $env:KESTREL_PW) { $bad += 'KESTREL_PW is empty, check the RMM secure variable' }
    if ((Test-KestrelDriver) -and -not (Get-KestrelCode) -and -not (Get-State 'RestartAskedUtc')) {
        $bad += 'the Kestrel driver is running but neither known Kestrel product code is installed'
    }
    if ($bad.Count -gt 0) {
        Complete-Run 30 'NOT_READY' ('Stopped before changing anything further: ' + ($bad -join '; ') + '.')
    }
    Write-Log "Ready: build $Build, $freeGB GB free, $($Pkg.File), features $($Me.Features), group $($Me.PolicyGroup)"
}

function Assert-Window {
    $now = Get-Date
    if ($now -lt $TokenActiveFrom) {
        Complete-Run 21 'TOO_EARLY' 'The enrollment token is not active until January 15, 2026.'
    }
    if ($Me.NotBefore -and $now -lt [datetime]$Me.NotBefore) {
        Complete-Run 21 'TOO_EARLY' "Not to be touched before $($Me.NotBefore). $($Me.Note)"
    }
    if ($Me.Freeze -eq '1' -and $now -ge $FreezeFrom -and $now -lt $FreezeTo) {
        Complete-Run 21 'YEAR_END_FREEZE' 'Stays unchanged from January 23, 5 PM to February 5, 8 AM.'
    }
    if ((@('SERVER', 'HMI', 'SCALE') -contains $Me.Kind) -and -not $WindowConfirmed) {
        Complete-Run 21 'WINDOW_NOT_CONFIRMED' 'Run this with -WindowConfirmed once its window is open (mill down, or server window started).'
    }
}

# ---------------------------------------------------------------------------------------------
# The work
# ---------------------------------------------------------------------------------------------
function Install-DotNet48 {
    $code = Invoke-Installer '.NET Framework 4.8' $script:DotNetPath '/q /norestart'
    if (@(0, 1641, 3010) -notcontains $code) {
        Complete-Run 41 'DOTNET_FAILED' "Setup returned $code. Kestrel is still on."
    }
}

function Update-Latchkey {
    # 5.2.1 could not bind next to the Stonewarden firewall driver (L011). 5.4.3 can.
    $tries = [int](Get-State 'LatchkeyTries')
    if ($tries -ge 2) { Complete-Run 42 'LATCHKEY_FAILED' 'Two tries did not get Latchkey to 5.4.3. Needs hands on it.' }
    Set-State 'LatchkeyTries' ($tries + 1)

    $old = Get-Latchkey
    if ($old) {
        if ($old.Code -notmatch '^\{[0-9A-Fa-f-]{36}\}$') {
            Complete-Run 42 'LATCHKEY_FAILED' 'The old Latchkey client has no Windows Installer code. Take it off by hand, then run again.'
        }
        $code = Invoke-Installer "Latchkey $($old.Version) removal" $MsiExec "/x $($old.Code) /qn /norestart"
        if (@(0, 1605, 1641, 3010) -notcontains $code) {
            Complete-Run 42 'LATCHKEY_FAILED' "Removing the old client returned $code. Stonewarden has not been installed."
        }
    }
    $code = Invoke-Installer 'Latchkey 5.4.3 install' $MsiExec ('/i ' + (Protect-Argument $script:LatchkeyPath) + ' /qn /norestart')
    if (@(0, 1641, 3010) -notcontains $code -or -not (Test-LatchkeyReady)) {
        Request-Restart "Latchkey 5.4.3 did not go on straight after the old one came off (code $code). Will try again after a restart."
    }
}

function Remove-Kestrel([string]$Code) {
    $log = Join-Path $WorkDir 'kestrel_remove.log'
    $arguments = "/x $Code /qn /norestart KPASS=" + (Protect-Argument $env:KESTREL_PW) +
                 ' MsiHiddenProperties=KPASS /l*v ' + (Protect-Argument $log)
    $result = Invoke-Installer 'Kestrel removal' $MsiExec $arguments
    Clear-Secrets $log
    if (@(0, 1605, 1641, 3010) -notcontains $result) {
        Show-LogTail $log
        Complete-Run 40 'KESTREL_REMOVAL_FAILED' "Windows Installer returned $result."
    }
}

function Remove-ServerDefender {
    # If Windows refuses because .NET 4.8 has just left a restart pending, try once more after it.
    $tries = [int](Get-State 'DefenderTries')
    Set-State 'DefenderTries' ($tries + 1)
    Write-Log 'Removing Windows Defender Antivirus from this server so two engines do not run together.'
    $problem = $null
    try {
        $r = Uninstall-WindowsFeature -Name 'Windows-Defender'
        if (-not $r.Success) { $problem = "Windows reported $($r.ExitCode)" }
    } catch { $problem = $_.Exception.Message }
    if ($problem -and $tries -ge 1) { Complete-Run 43 'DEFENDER_REMOVAL_FAILED' $problem }
    if ($problem) { Write-Log "Defender removal will be tried again after the restart: $problem" }
}

function Install-Stonewarden {
    if (-not (Test-Hash $script:PackagePath $Pkg.Sha)) {
        Complete-Run 31 'PACKAGE_FAILED' 'The package changed on disk after it was checked.'
    }
    $log = Join-Path $WorkDir 'sw_install.log'
    $arguments = '/i ' + (Protect-Argument $script:PackagePath) + ' /qn /norestart /l*v ' + (Protect-Argument $log) +
                 ' ENROLLTOKEN=' + (Protect-Argument $env:SW_TOKEN) +
                 ' GROUP=' + (Protect-Argument $Me.PolicyGroup) +
                 " ADDLOCAL=$($Me.Features.Replace('+', ',')) MsiHiddenProperties=ENROLLTOKEN"
    if ($Me.RelayProperty -eq '1') { $arguments += " RELAY=$($Me.Relay)" }
    if ($Me.Kind -eq 'RELAY')      { $arguments += ' RELAYLEGACY=1' }
    $code = Invoke-Installer "Stonewarden $($Me.Package)" $MsiExec $arguments
    Clear-Secrets $log
    if (@(0, 1641, 3010) -notcontains $code) {
        Show-LogTail $log
        Complete-Run 50 'INSTALL_FAILED' "Setup returned $code. Kestrel is off. See $log."
    }
}

function Get-HealthProblems {
    $bad = @()
    $want = @($Me.Features.Split('+') | Sort-Object)
    $wantsFirewall = $want -contains 'Firewall'
    $boot = Get-LastBoot

    $services = @('SWAgent')
    if ($wantsFirewall) { $services += 'SWFirewall' }
    foreach ($name in $services) {
        $s = Get-Service -Name $name -ErrorAction SilentlyContinue
        if (-not $s -or [string]$s.Status -ne 'Running') { $bad += "service $name is not running" }
    }

    $status = $null
    try { $status = (& $SwCtl status --json | Out-String) | ConvertFrom-Json } catch { }
    if (-not $status) {
        $bad += 'swctl gave no status'
    } else {
        if ("$($status.version)" -notlike "$($Pkg.Line)*") { $bad += "version is $($status.version)" }
        if ($status.group -ne $Me.PolicyGroup) {
            $bad += "it is in group '$($status.group)', not '$($Me.PolicyGroup)' (fix this in the console; in Unassigned all new inbound connections are blocked)"
        }
        $have = @($status.features | Sort-Object)
        if (($have -join ',') -ne ($want -join ',')) { $bad += "features are $($have -join ',')" }
        if ($status.prevention -ne 'active') { $bad += "prevention is $($status.prevention)" }
        if ($wantsFirewall -and $status.firewall -ne 'active') { $bad += "firewall is $($status.firewall)" }
        if ($status.restart_required) { $bad += 'it still wants a restart' }
        $seen = $null
        if ($status.last_checkin) {
            try {
                if ($status.last_checkin -is [datetime]) { $seen = $status.last_checkin.ToUniversalTime() }
                else { $seen = [DateTimeOffset]::Parse($status.last_checkin, [Globalization.CultureInfo]::InvariantCulture).UtcDateTime }
            } catch { }
        }
        if (-not $seen) { $bad += 'it has never checked in' }
        elseif ($seen -lt $boot) { $bad += 'it has not checked in since the last restart' }
        elseif ($seen -lt (Get-Date).ToUniversalTime().AddHours(-24)) { $bad += "last check-in was $seen UTC" }
        if ($Me.RelayProperty -eq '1' -and "$($status.relay)" -notlike "*$($Me.Relay.Split(':')[0])*") {
            $bad += "it is not using relay $($Me.Relay)"
        }
    }

    if (Get-KestrelCode)    { $bad += 'Kestrel is still installed' }
    if (Test-KestrelDriver) { $bad += 'the Kestrel driver is still loaded' }
    if ($IsServer -and (Get-Process -Name MsMpEng -ErrorAction SilentlyContinue)) {
        $bad += 'Windows Defender is running beside Stonewarden'
    }
    if (-not $wantsFirewall) {
        # Batching stations: Plains Batch requires Windows Defender Firewall on, rules untouched.
        if (Get-Service -Name SWFirewall -ErrorAction SilentlyContinue) { $bad += 'the Stonewarden firewall is installed and must not be' }
        $off = @(Get-NetFirewallProfile | Where-Object { [string]$_.Enabled -ne 'True' })
        if ($off.Count -gt 0) { $bad += "Windows Defender Firewall is off for $(($off | ForEach-Object { $_.Name }) -join ', ')" }
    }
    if ($Me.Kind -eq 'RELAY' -and -not (Test-Port '127.0.0.1' 8090)) { $bad += 'the relay is not listening on 8090' }
    if ($Me.Latchkey -eq '1') {
        if (-not (Test-LatchkeyReady)) { $bad += 'Latchkey is missing or older than 5.4.3' }
        $bind = @()
        try {
            $bind = @(Get-WinEvent -FilterHashtable @{ LogName = 'System'; Id = 10317; StartTime = $boot.ToLocalTime() } |
                      Where-Object { $_.Message -like '*lkfilter*' })
        } catch { }                                             # no such events is the good case
        if ($bind.Count -gt 0) { $bad += 'Latchkey could not bind to its adapter (event 10317)' }
    }
    return $bad
}

function Confirm-Healthy([int]$WaitMinutes) {
    # The pilot machines took 3 to 8 minutes after the restart to go green.
    $until = (Get-Date).AddMinutes($WaitMinutes)
    while ($true) {
        $bad = @(Get-HealthProblems)
        if ($bad.Count -eq 0) { break }
        if ((Get-Date) -ge $until -or (Get-MinutesLeft) -lt 2) {
            Complete-Run 60 'NOT_HEALTHY' ($bad -join '; ')
        }
        Start-Sleep -Seconds 30
    }
    $extra = ''
    if ($Me.Latchkey -eq '1') { $extra = ' Have the user connect Latchkey once before you close this one.' }
    if ($Me.Kind -eq 'RELAY') {
        $extra = ' Still to check: both packages answer at http://' + $env:COMPUTERNAME + ':8090/pkg/ from another computer at this yard.'
    }
    if ($Mode -eq 'Install') {
        Restore-Sleep
        foreach ($n in @('RestartAskedUtc', 'ExtraRestarts', 'LatchkeyTries', 'DefenderTries')) { Clear-State $n }
        Get-ChildItem $WorkDir -ErrorAction SilentlyContinue |
            Where-Object { @('.msi', '.exe', '.part') -contains $_.Extension } |
            Remove-Item -Force -ErrorAction SilentlyContinue
    }
    Complete-Run 0 'HEALTHY' "Stonewarden $($Me.Package), $($Me.Features), group $($Me.PolicyGroup).$extra"
}

# ---------------------------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------------------------
$lock = $null
$haveLock = $false
try {
    $me64 = [Security.Principal.WindowsIdentity]::GetCurrent()
    $admin = (New-Object Security.Principal.WindowsPrincipal($me64)).IsInRole([Security.Principal.WindowsBuiltInRole]::Administrator)
    if (-not $admin) { [Console]::Out.WriteLine('RESULT=ERROR | Run this as Local System or an administrator.'); exit 10 }

    if (-not (Test-Path $WorkDir)) { New-Item -ItemType Directory -Path $WorkDir -Force | Out-Null }
    # Only SYSTEM and Administrators may write where installers are run from.
    & (Join-Path $env:windir 'System32\icacls.exe') $WorkDir /inheritance:r /grant:r '*S-1-5-18:(OI)(CI)F' '*S-1-5-32-544:(OI)(CI)F' /Q | Out-Null

    $Me = $PlanCsv | ConvertFrom-Csv | Where-Object { $_.Computer -eq $env:COMPUTERNAME } | Select-Object -First 1
    if (-not $Me) {
        Complete-Run 20 'NOT_IN_PLAN' 'This computer is not in the rollout plan, so nothing was done.'
    }
    if ($Me.Action -eq 'None') { Complete-Run 20 'GETS_NOTHING' "$($Me.Note) Nothing was done." }

    $lock = New-Object Threading.Mutex($false, 'Global\FrioDrawStonewardenRollout')
    try { $haveLock = $lock.WaitOne(0) } catch { $haveLock = $true }   # left behind by a killed job
    if (-not $haveLock) { Complete-Run 10 'ALREADY_RUNNING' 'Another copy of this job is running here.' }

    $osInfo   = Get-CimInstance Win32_OperatingSystem
    $Build    = [int]$osInfo.BuildNumber
    $IsServer = ([int]$osInfo.ProductType -ne 1)
    $edition  = (Get-ItemProperty 'HKLM:\SOFTWARE\Microsoft\Windows NT\CurrentVersion').EditionID
    $IsLtsc   = ("$edition" -like '*EnterpriseS*')              # EnterpriseS and IoTEnterpriseS are LTSC
    $Pkg      = $Packages[$Me.Package]
    Write-Log "---- $Mode on $env:COMPUTERNAME ($($Me.Kind), $($Me.Site)), PowerShell $($PSVersionTable.PSVersion) ----"

    $installed = Get-StonewardenVersion

    if ($Mode -eq 'Verify') {
        if (-not $installed) { Complete-Run 60 'NOT_HEALTHY' 'Stonewarden is not installed.' }
        Confirm-Healthy 2
    }

    if ($Mode -eq 'Stage') {
        if ($installed) { Complete-Run 0 'STAGED' "Stonewarden $installed is already on, so no files are needed." }
        if ((@('HMI', 'SCALE') -contains $Me.Kind)) { Assert-Window }
        Get-AllFiles
        Disable-Sleep
        Assert-Ready
        Complete-Run 0 'STAGED' 'Files are on the disk and checked. Kestrel is still on.'
    }

    # ---- Install ----
    if (Test-RestartStillOwed) { Request-Restart 'The last step is waiting on a restart that has not happened yet.' }

    if ($installed) {
        # Second or later pass, or one of Jordan's pilot machines. TESTVM only needs Defender taken off.
        if (Test-ServerDefenderInstalled) {
            Assert-Window
            Remove-ServerDefender
            Request-Restart 'Windows Defender has been removed.'
        }
        Confirm-Healthy 20
    }

    # Between the two restarts Kestrel is already off, so finishing beats stopping.
    $midway = [bool](Get-State 'RestartAskedUtc')
    if (-not $midway) { Assert-Window }
    $script:PackagePath = $null; $script:LatchkeyPath = $null; $script:DotNetPath = $null
    Assert-Ready                                                # before copying, so a bad machine fails fast
    Get-AllFiles
    Disable-Sleep
    Assert-Ready                                                # again, now the files have used their space
    if ((Get-MinutesLeft) -lt 30) {
        Complete-Run 32 'RUN_AGAIN' 'Copying used up most of this job. The files are here now, so run it again.'
    }

    # Pass 1
    $changed = $false
    if ((Get-DotNetRelease) -lt $Pkg.DotNet) { Install-DotNet48;  $changed = $true }
    if (-not (Test-LatchkeyReady))           { Update-Latchkey;   $changed = $true }
    $kestrel = Get-KestrelCode
    if ($kestrel)                            { Remove-Kestrel $kestrel; $changed = $true }
    if (Test-ServerDefenderInstalled)        { Remove-ServerDefender;   $changed = $true }
    if ($changed) { Request-Restart 'Kestrel is off and everything setup needs is in place.' }

    # Pass 2. Setup refuses to run while kvfilter.sys is loaded or Windows has a restart pending.
    $pending = @(Get-PendingRestart)
    $driver  = Test-KestrelDriver
    $extra   = [int](Get-State 'ExtraRestarts')
    $onlyRenames = ($pending.Count -eq 1 -and $pending[0] -eq 'FileRename')
    if ($driver -or $pending.Count -gt 0) {
        $why = @($pending)
        if ($driver) { $why += 'KestrelDriver' }
        if ($extra -lt 1 -and -not ($onlyRenames -and $midway -and -not $driver)) {
            Set-State 'ExtraRestarts' ($extra + 1)
            Request-Restart "Windows still has a restart pending ($($why -join ', '))."
        }
        if ($driver -or -not $onlyRenames) {
            Complete-Run 70 'RESTART_LOOP' "Still pending after two restarts: $($why -join ', '). Needs a person."
        }
        Write-Log 'Leftover file renames are still listed after a restart. Going ahead, setup will decide.'
    }
    Install-Stonewarden
    Request-Restart 'Stonewarden is installed. Protection starts after this restart.'
}
catch {
    Write-Log ("Line {0}: {1}" -f $_.InvocationInfo.ScriptLineNumber, $_.Exception.Message)
    Complete-Run 99 'ERROR' $_.Exception.Message
}
finally {
    if ($lock) {
        if ($haveLock) { try { $lock.ReleaseMutex() } catch { } }
        $lock.Dispose()
    }
}
