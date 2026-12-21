# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 1\_Today\_Preserve-and-Contain.ps1

[Open the file](output/1_Today_Preserve-and-Contain.ps1) · PS1 file, 8 KB

```
<#
  1_Today_Preserve-and-Contain.ps1                      Server: BRR-FS01    Run as: BRR\mhuang-adm, elevated

  WHY IT CANNOT WAIT FOR THURSDAY
    BRR-FS01 holds 64 shadow copies of D:, which is the Windows limit. Each run of the shadow copy task
    (weekdays 7:00 AM and 12:00 noon) deletes the oldest one. Hold Notice 2026-02 covers shadow copies.
    The 26-0131 room audio was written to on 11/3/2026 at 4:12 PM. Only the seven oldest copies
    (10/29 12:00 PM to 11/3 12:00 PM) pre-date that. The last of them goes at noon on Thursday 12/17.

  WHAT IT DOES   (no one loses anything they need for current work)
    1. Saves the shadow copy list, then turns off the shadow copy task so that no more are deleted.
    2. Takes the two held jobs (26-0131, 26-0247) out of the nightly mirror, so the mirror copies stay as they are.
    3. Makes the held jobs read-only for everyone, on D: and E:. 26-0247 was never restricted.
    4. Closes the Mirror share to everyone but Ms. Hall, and blocks the conference room account from every share.
    5. Tests, with a temporary administrators-only share, whether the method that Thursday's script uses to
       close off "Previous Versions" works on this server. If it reports REACHABLE, use -RenameRoot on Thursday.

  WITH -RestrictAeoNow   (needs Ms. Morris's go-ahead: it takes Ms. Sandoval out of 26-0299 at once)
    6. Denies the four AEO jobs to every account that may not have them, until Thursday's script replaces this.

  It deletes no file and no shadow copy. Safe to run twice.
  Without -Apply it only prints what it would do.

    .\1_Today_Preserve-and-Contain.ps1                              preview
    .\1_Today_Preserve-and-Contain.ps1 -Apply
    .\1_Today_Preserve-and-Contain.ps1 -Apply -RestrictAeoNow
#>
#Requires -Version 5.1
#Requires -RunAsAdministrator
[CmdletBinding()]
param([switch]$Apply, [switch]$RestrictAeoNow)

$ErrorActionPreference = 'Stop'
if ($env:COMPUTERNAME -ne 'BRR-FS01') { throw 'Run this on BRR-FS01.' }

$Work  = 'C:\BRR-Access'
if (Test-Path "$Work\jobs.csv") { throw "Thursday's script has already run. This one is no longer needed." }
$Jobs  = 'D:\Data\Jobs\2026'
$Media = 'E:\Media\2026'
$Held  = '26-0131 Saluda Crossing v Broadleaf', '26-0247 Broadleaf Paving corp rep'
$Aeo   = '26-0274 Wateree Resin subpoena', '26-0298 Santee v Edisto Vol I',
         '26-0299 Santee v Edisto Vol II', '26-0306 Santee v Edisto Vol III'

function Step([string]$Text, [scriptblock]$Do) {
    if ($Apply) { Write-Host "DO    $Text"; & $Do } else { Write-Host "WOULD $Text" }
}
function Icacls-Checked {
    & icacls.exe @args | Out-Null
    if ($LASTEXITCODE -ne 0) { throw "icacls failed ($LASTEXITCODE): $args" }
}

# ---- 1. Shadow copies ---------------------------------------------------------------------------------------
$copies = @(Get-CimInstance Win32_ShadowCopy | Sort-Object InstallDate)
Write-Host ("Shadow copies on the server now: {0}. Oldest: {1}" -f $copies.Count, ($copies | Select-Object -First 1).InstallDate)
$early = @($copies | Where-Object { $_.InstallDate -lt [datetime]'2026-11-03 16:12:37' })
Write-Host ("Copies that pre-date the 11/3 write to the 26-0131 room audio: {0} (seven on Monday morning)" -f $early.Count)

Step 'create C:\BRR-Access, administrators only' {
    New-Item -ItemType Directory -Path $Work -Force | Out-Null
    Icacls-Checked $Work /inheritance:r /grant:r '*S-1-5-32-544:(OI)(CI)F' '*S-1-5-18:(OI)(CI)F'
}
Step 'save the shadow copy list' {
    & vssadmin.exe list shadows /for=D: | Out-File "$Work\shadow-copies-$(Get-Date -f yyyyMMdd-HHmm).txt"
}
$vssTasks = @(Get-ScheduledTask | Where-Object { $_.TaskName -like 'ShadowCopyVolume*' })
if (-not $vssTasks) { Write-Warning 'Shadow copy task not found. Look for it in Task Scheduler before going on.' }
foreach ($t in $vssTasks) {
    Step "turn off scheduled task '$($t.TaskName)'" { Disable-ScheduledTask -TaskName $t.TaskName -TaskPath $t.TaskPath | Out-Null }
}

# ---- 2. Nightly mirror leaves the held jobs alone ------------------------------------------------------------
$m = Get-ScheduledTask -TaskName 'Jobs mirror'
$margs = $m.Actions[0].Arguments
if ($margs -notlike '*/XD*') {
    $new = $margs + ' /XD ' + (($Held | ForEach-Object { '"' + $_ + '"' }) -join ' ')
    Step "mirror task: robocopy $new" {
        $a = New-ScheduledTaskAction -Execute $m.Actions[0].Execute -Argument $new
        Set-ScheduledTask -TaskName $m.TaskName -TaskPath $m.TaskPath -Action $a | Out-Null
    }
}

# ---- 3. Held jobs read-only (the write rights that the October restriction on 26-0131 left open, and all of 26-0247) ---
$noWrite = 'BRR\Staff:(OI)(CI)(D,WD,AD,WEA,DC,WA)'
Step '26-0131: remove the separate Change entry for fkealoha on Audio' {
    Icacls-Checked "$Jobs\$($Held[0])\Audio" /remove:g 'BRR\fkealoha'
}
foreach ($h in $Held) {
    foreach ($p in "$Jobs\$h", "$Jobs\$h\Final", "$Media\$($h.Substring(0,7))") {
        Step "no writing, renaming or deleting by staff: $p" { Icacls-Checked $p /deny $noWrite }
    }
}

# ---- 4. Mirror share and conference room -----------------------------------------------------------------------
Step 'Mirror share: Ms. Hall only (Read)' {
    Grant-SmbShareAccess  -Name Mirror -AccountName 'BRR\jhall' -AccessRight Read -Force | Out-Null
    Revoke-SmbShareAccess -Name Mirror -AccountName 'NT AUTHORITY\Authenticated Users' -Force -ErrorAction SilentlyContinue | Out-Null
}
foreach ($s in 'Data', 'Media', 'Mirror', 'Scoping') {
    Step "block conf-room from share $s" { Block-SmbShareAccess -Name $s -AccountName 'BRR\conf-room' -Force | Out-Null }
}

# ---- 5. Will a new share path close off the old shadow copies? --------------------------------------------------
Step 'test the Previous Versions block' {
    New-Item -ItemType Directory -Path 'C:\BRR-Shares' -Force | Out-Null
    if (-not (Test-Path 'C:\BRR-Shares\Data')) { New-Item -ItemType Junction -Path 'C:\BRR-Shares\Data' -Target 'D:\Data' | Out-Null }
    New-SmbShare -Name 'VssTest$' -Path 'C:\BRR-Shares\Data' -FullAccess 'BUILTIN\Administrators' | Out-Null
    try {
        $newest = ($copies | Select-Object -Last 1).InstallDate.ToUniversalTime().ToString("'@GMT-'yyyy.MM.dd-HH.mm.ss")
        $control = [IO.Directory]::Exists("\\localhost\Data\$newest\Jobs")
        $test    = [IO.Directory]::Exists("\\localhost\VssTest`$\$newest\Jobs")
        if     (-not $control) { Write-Warning 'INCONCLUSIVE: the old share did not show the shadow copy either. Check by hand with Previous Versions.' }
        elseif ($test)         { Write-Warning 'REACHABLE: the new path does not hide old shadow copies. Use -RenameRoot on Thursday.' }
        else                   { Write-Host 'BLOCKED: old shadow copies cannot be reached through the new path. No extra switch is needed on Thursday.' }
    } finally { Remove-SmbShare -Name 'VssTest$' -Force }
}

# ---- 6. Optional: AEO jobs closed now --------------------------------------------------------------------------
if ($RestrictAeoNow) {
    # cmorris is on this list because the Exhibit A log has no signature for her. Remove her once she has signed.
    $deny = 'cmorris', 'kdixon', 'fkealoha', 'fsandoval', 'mhuang', 'conf-room', 'svc-portal'
    foreach ($j in $Aeo) {
        foreach ($p in "$Jobs\$j", "$Jobs\$j\Final", "$Media\$($j.Substring(0,7))") {
            foreach ($u in $deny) { Step "deny $u on $p" { Icacls-Checked $p /deny "BRR\${u}:(OI)(CI)(RX)" } }
        }
    }
    if ($Apply) {
        Get-SmbOpenFile | Where-Object { $_.Path -match '26-0274|26-0298|26-0299|26-0306' -and
            $_.ClientUserName -notmatch 'jhall|alittle|bmunoz' } | Close-SmbOpenFile -Force
    }
}

Write-Host ''
Write-Host 'STILL TO DO BY HAND TODAY'
Write-Host '  a. Client portal: remove 26-0274 and 26-0298 from /Rutledge-Gist-LLP/ and save the download log. PortalSync never deletes.'
Write-Host '  b. Cloud backup console: suspend the 30-day expiry. The hold covers backups.'
Write-Host '  c. Conference room PC: sign it off and leave it off the network drives.'
if (-not $Apply) { Write-Host ''; Write-Host 'Preview only. Nothing was changed. Add -Apply to run it.' }
```

## 2\_Thursday\_Apply-Access.ps1

[Open the file](output/2_Thursday_Apply-Access.ps1) · PS1 file, 41 KB

```
<#
  2_Thursday_Apply-Access.ps1        Server: BRR-FS01    Run as: BRR\mhuang-adm, elevated    Thursday 12/17/2026, 7:00 PM

  Puts BRR-FS01 on the Information Access Standard (IAS-1), confines the Attorneys' Eyes Only jobs in
  C/A 3:26-cv-01847, keeps the two held jobs read-only, and starts the record of who opens AEO material.

  ORDER ON THE NIGHT
    0.  Keep 2_ and 3_ in one folder. If they came by e-mail:  Unblock-File .\*.ps1
        1_Today_Preserve-and-Contain.ps1 must already have been run. Note whether it said BLOCKED or REACHABLE.
    1.  .\2_Thursday_Apply-Access.ps1                   preview; writes the plan to C:\BRR-Access\plan.csv
    2.  .\2_Thursday_Apply-Access.ps1 -Apply            add the decision switches below if Ms. Morris has given them
    3.  .\2_Thursday_Apply-Access.ps1 -VerifyOnly       every line must say PASS
    4.  Hand tests listed at the end of the run. Finish before 10:00 PM (mirror) and 11:00 PM (backup).

  DECISION SWITCHES   (leave one out and the tighter answer applies)
    -MorrisExhibitASigned 2026-12-15   date Ms. Morris signed Exhibit A. Gives her Read on the AEO jobs.
    -VolIIIReporter cmorris            she reports 26-0306 on December 22. Needs the switch above.
    -SandovalVolIIApproved             only with Ms. Ford's written agreement (Order, para. 7(e)) and Ms. Sandoval's
                                       signed Exhibit A both in hand. Gives her the scopist's access to 26-0299.
    -ScopistDraft Strict               holds scopists to IAS-1 5.4 as written. Default 'Word' lets them save in Word on
                                       undelivered jobs, which needs the right to delete (Word saves by replacing the file).
  OTHER SWITCHES
    -RenameRoot        only if script 1 said REACHABLE. Renames D:\Data to D:\FirmData and leaves a link at D:\Data.
    -CloseOpenFiles    closes files that are open over the network. Without it the script stops and lists them.
    -Only 26-0307      redo one or more jobs after editing C:\BRR-Access\jobs.csv (new job, new assignment).

  NEW JOBS      Ms. Hall creates the folder as now. Only she and Ms. Morris can use it until it is added:
                add a line to C:\BRR-Access\jobs.csv, then run -Apply -Only <job number>.
                Any new job in 3:26-cv-01847 with AEO testimony gets Class AEO; any in 2025-CP-40-02219 gets HOLD.

  GOING BACK    One wrong job: correct jobs.csv, run -Apply -Only <job>. That is nearly always the right answer.
                All of it:     icacls D:\ /restore C:\BRR-Access\before\D-Data.acl /C
                               icacls E:\ /restore C:\BRR-Access\before\E.acl /C
                               shares: C:\BRR-Access\before\shares.txt and share-access.txt.
                Restoring reopens the AEO and held jobs to everyone. Run -Apply -Only for those six jobs straight after.

  It creates groups, changes permissions and shares. It moves, edits and deletes no file and no shadow copy.
#>
#Requires -Version 5.1
#Requires -RunAsAdministrator
#Requires -Modules ActiveDirectory, SmbShare, ScheduledTasks
[CmdletBinding()]
param(
    [switch]$Apply,
    [switch]$VerifyOnly,
    [string[]]$Only,
    [Nullable[datetime]]$MorrisExhibitASigned,
    [ValidateSet('cmorris')][string]$VolIIIReporter,
    [switch]$SandovalVolIIApproved,
    [ValidateSet('Word', 'Strict')][string]$ScopistDraft = 'Word',
    [switch]$RenameRoot,
    [switch]$CloseOpenFiles
)
$ErrorActionPreference = 'Stop'
if ($env:COMPUTERNAME -ne 'BRR-FS01') { throw 'Run this on BRR-FS01.' }
# Decisions given on an earlier -Apply are remembered. To withdraw one, delete C:\BRR-Access\decisions.xml and run again.
$Work = 'C:\BRR-Access'
if (Test-Path "$Work\decisions.xml") {
    $kept = Import-Clixml "$Work\decisions.xml"
    foreach ($n in 'MorrisExhibitASigned', 'VolIIIReporter', 'SandovalVolIIApproved', 'ScopistDraft') {
        if (-not $PSBoundParameters.ContainsKey($n) -and $kept.$n) { Set-Variable -Name $n -Value $kept.$n }
    }
}
if ($VolIIIReporter -and -not $MorrisExhibitASigned) { throw '-VolIIIReporter cmorris needs -MorrisExhibitASigned.' }
if ($MorrisExhibitASigned -and $MorrisExhibitASigned -gt (Get-Date)) { throw 'The Exhibit A date is in the future.' }
Import-Module ActiveDirectory, SmbShare, ScheduledTasks

# ===================================================================================================================
#  1. WHO IS WHO AND WHAT EACH ROLE GETS
# ===================================================================================================================
$Root   = if ($RenameRoot -or (Test-Path 'D:\FirmData')) { 'D:\FirmData' } else { 'D:\Data' }
$Today  = (Get-Date).Date
$Dc     = 'BRR-DC01'

# Role groups. Every human account that uses the server is in ServerUsers; mhuang and conf-room are in none.
$RoleMembers = [ordered]@{
    ServerUsers   = 'cmorris', 'kdixon', 'jhall', 'fkealoha', 'bmunoz', 'alittle', 'fsandoval'
    Owner         = @('cmorris')
    OfficeMgr     = @('kdixon')
    ProdMgr       = @('jhall')
    StaffReporter = @('fkealoha')
    Videographer  = @('bmunoz')
    Freelance     = 'alittle', 'fsandoval'
    Portal        = @('svc-portal')
    'AEO-ProdMgr' = @('jhall')
    'AEO-Owner'   = @()
}
if ($MorrisExhibitASigned) { $RoleMembers['AEO-Owner'] = @('cmorris') }

# Exhibit A signed for 3:26-cv-01847, from the log. Nobody else is ever put on an AEO job, whatever the register says.
$ExhibitA = @('alittle', 'bmunoz', 'jhall')
if ($MorrisExhibitASigned)  { $ExhibitA += 'cmorris' }
if ($SandovalVolIIApproved) { $ExhibitA += 'fsandoval' }

# Open conflicts (IAS-1 section 7). Applies to every job in the case, by case number.
$Conflicts = @{ '3:26-cv-01847' = @('fkealoha') }
$Freelancers = 'alittle', 'fsandoval'

# Job table: Job Register at 12/14/2026, folders as on the server. Class: STD, AEO, or HOLD.
$JobTable = @'
Job,Folder,Case,Reporter,Scopist,Video,Delivered,Class
26-0131,26-0131 Saluda Crossing v Broadleaf,2025-CP-40-02219,fkealoha,fsandoval,bmunoz,2026-05-20,HOLD
26-0164,26-0164 Santee Polymer v Edisto,3:26-cv-01847,fkealoha,jhall,,2026-07-01,STD
26-0238,26-0238 WCC claimant v Cayce Foundry,WCC 2511846,fkealoha,fsandoval,bmunoz,2026-10-16,STD
26-0239,26-0239 Newberry Opera Cafe v Main St Holdings,2026-CP-36-00127,alittle,fsandoval,,2026-10-16,STD
26-0240,26-0240 Camden Feed Store v Tri-County Ins,2025-CP-28-00918,alittle,jhall,,2026-10-16,STD
26-0241,26-0241 Pee Dee Grain v Marlboro Elevator,4:25-cv-02761,fkealoha,,,2026-10-19,STD
26-0242,26-0242 WCC claimant v Two Notch Logistics,WCC 2602215,fkealoha,fsandoval,,2026-10-19,STD
26-0244,26-0244 Sumter Textile v Pinewood Dye Works,3:25-cv-04415,alittle,fsandoval,,2026-10-19,STD
26-0245,26-0245 Blythewood Equine v Carolina Feed,2026-CP-40-01172,fkealoha,fsandoval,,2026-10-22,STD
26-0246,26-0246 Lake Murray Marina v Dreher Docks,2025-CP-36-00341,cmorris,jhall,,2026-10-21,STD
26-0247,26-0247 Broadleaf Paving corp rep,2025-CP-40-02219,alittle,fsandoval,bmunoz,2026-10-16,HOLD
26-0248,26-0248 Midlands Cold Chain v Sandhill Produce,3:26-cv-00492,fkealoha,jhall,bmunoz,2026-10-26,STD
26-0249,26-0249 Batesburg Lumber v Ridge Rail Spur,2026-CP-32-01440,fkealoha,jhall,bmunoz,2026-10-27,STD
26-0250,26-0250 Orangeburg Hospitality v Regent Signs,5:26-cv-00837,cmorris,fsandoval,,2026-10-27,STD
26-0252,26-0252 Congaree Freight v Lexington Cold Storage,2025-CP-32-03117,cmorris,jhall,bmunoz,2026-10-28,STD
26-0253,26-0253 Edisto Coatings 30b6,3:26-cv-01847,alittle,fsandoval,bmunoz,2026-10-30,STD
26-0254,26-0254 Elmwood Title v Five Points Realty,2026-CP-40-02008,alittle,jhall,,2026-11-02,STD
26-0255,26-0255 Kershaw Ambulance v Wateree Motors,2025-CP-28-00763,cmorris,fsandoval,bmunoz,2026-10-30,STD
26-0256,26-0256 WCC claimant v Gaston Poultry,WCC 2514072,fkealoha,,,2026-11-03,STD
26-0257,26-0257 Millwood Partners v Forest Acres Devel,2025-CP-40-05526,fkealoha,jhall,bmunoz,2026-11-03,STD
26-0258,26-0258 Santee Regional Water v Wando Pump,5:25-cv-03308,fkealoha,fsandoval,bmunoz,2026-11-04,STD
26-0259,26-0259 Richland Surgical v Medcor Billing,2026-CP-40-03391,fkealoha,jhall,bmunoz,2026-11-06,STD
26-0261,26-0261 WCC claimant v Two Notch Logistics,WCC 2602215,alittle,fsandoval,bmunoz,2026-11-10,STD
26-0262,26-0262 Batesburg Lumber v Ridge Rail Spur,2026-CP-32-01440,fkealoha,,bmunoz,2026-11-11,STD
26-0263,26-0263 Midlands Cold Chain v Sandhill Produce,3:26-cv-00492,fkealoha,,,2026-11-11,STD
26-0264,26-0264 Millwood Partners v Forest Acres Devel,2025-CP-40-05526,alittle,jhall,,2026-11-10,STD
26-0265,26-0265 Sumter Textile v Pinewood Dye Works,3:25-cv-04415,fkealoha,jhall,bmunoz,2026-11-09,STD
26-0266,26-0266 WCC claimant v Cayce Foundry,WCC 2511846,fkealoha,fsandoval,,2026-11-20,STD
26-0267,26-0267 Palmetto Crane v Bluff Road Steel,3:26-cv-01105,cmorris,fsandoval,bmunoz,2026-11-20,STD
26-0268,26-0268 Elmwood Title v Five Points Realty,2026-CP-40-02008,cmorris,fsandoval,,2026-11-20,STD
26-0269,26-0269 Blythewood Equine v Carolina Feed,2026-CP-40-01172,alittle,,,2026-11-20,STD
26-0270,26-0270 Newberry Opera Cafe v Main St Holdings,2026-CP-36-00127,cmorris,fsandoval,bmunoz,2026-11-20,STD
26-0272,26-0272 WCC claimant v Gaston Poultry,WCC 2514072,alittle,jhall,,2026-11-20,STD
26-0273,26-0273 Orangeburg Hospitality v Regent Signs,5:26-cv-00837,alittle,,,2026-11-23,STD
26-0274,26-0274 Wateree Resin subpoena,3:26-cv-01847,alittle,fsandoval,bmunoz,2026-11-24,AEO
26-0275,26-0275 Lake Murray Marina v Dreher Docks,2025-CP-36-00341,alittle,fsandoval,,2026-11-25,STD
26-0276,26-0276 Pee Dee Grain v Marlboro Elevator,4:25-cv-02761,fkealoha,,,2026-11-30,STD
26-0277,26-0277 Richland Surgical v Medcor Billing,2026-CP-40-03391,alittle,fsandoval,,2026-11-25,STD
26-0278,26-0278 Twelve Mile Roofing v Irmo Plaza,2026-CP-32-00914,cmorris,fsandoval,bmunoz,2026-11-30,STD
26-0279,26-0279 Kershaw Ambulance v Wateree Motors,2025-CP-28-00763,fkealoha,,bmunoz,2026-12-01,STD
26-0280,26-0280 Santee Regional Water v Wando Pump,5:25-cv-03308,cmorris,jhall,,2026-12-01,STD
26-0281,26-0281 Elmwood Title v Five Points Realty,2026-CP-40-02008,alittle,jhall,bmunoz,2026-11-30,STD
26-0282,26-0282 Blythewood Equine v Carolina Feed,2026-CP-40-01172,cmorris,jhall,bmunoz,2026-12-03,STD
26-0284,26-0284 Sumter Textile v Pinewood Dye Works,3:25-cv-04415,fkealoha,fsandoval,bmunoz,2026-12-07,STD
26-0285,26-0285 Palmetto Crane v Bluff Road Steel,3:26-cv-01105,fkealoha,,,2026-12-04,STD
26-0286,26-0286 Richland Surgical v Medcor Billing,2026-CP-40-03391,fkealoha,jhall,,2026-12-07,STD
26-0287,26-0287 Congaree Freight v Lexington Cold Storage,2025-CP-32-03117,cmorris,fsandoval,bmunoz,,STD
26-0288,26-0288 Santee Regional Water v Wando Pump,5:25-cv-03308,alittle,fsandoval,,,STD
26-0289,26-0289 Midlands Cold Chain v Sandhill Produce,3:26-cv-00492,fkealoha,jhall,,2026-12-11,STD
26-0290,26-0290 Batesburg Lumber v Ridge Rail Spur,2026-CP-32-01440,alittle,jhall,,,STD
26-0292,26-0292 Lake Murray Marina v Dreher Docks,2025-CP-36-00341,alittle,jhall,bmunoz,,STD
26-0293,26-0293 Pee Dee Grain v Marlboro Elevator,4:25-cv-02761,fkealoha,jhall,bmunoz,,STD
26-0294,26-0294 Kershaw Ambulance v Wateree Motors,2025-CP-28-00763,cmorris,fsandoval,,,STD
26-0295,26-0295 WCC claimant v Two Notch Logistics,WCC 2602215,fkealoha,fsandoval,,,STD
26-0296,26-0296 Millwood Partners v Forest Acres Devel,2025-CP-40-05526,fkealoha,jhall,bmunoz,,STD
26-0297,26-0297 Orangeburg Hospitality v Regent Signs,5:26-cv-00837,alittle,fsandoval,,,STD
26-0298,26-0298 Santee v Edisto Vol I,3:26-cv-01847,alittle,fsandoval,bmunoz,2026-12-11,AEO
26-0299,26-0299 Santee v Edisto Vol II,3:26-cv-01847,alittle,fsandoval,bmunoz,,AEO
26-0300,26-0300 Newberry Opera Cafe v Main St Holdings,2026-CP-36-00127,cmorris,jhall,bmunoz,,STD
26-0301,26-0301 Camden Feed Store v Tri-County Ins,2025-CP-28-00918,cmorris,fsandoval,bmunoz,,STD
26-0302,26-0302 WCC claimant v Cayce Foundry,WCC 2511846,fkealoha,jhall,bmunoz,,STD
26-0303,26-0303 Twelve Mile Roofing v Irmo Plaza,2026-CP-32-00914,cmorris,,,,STD
26-0304,26-0304 Blythewood Equine v Carolina Feed,2026-CP-40-01172,cmorris,,,,STD
26-0305,26-0305 Orangeburg Hospitality v Regent Signs,5:26-cv-00837,alittle,,,,STD
26-0306,26-0306 Santee v Edisto Vol III,3:26-cv-01847,fkealoha,,bmunoz,,AEO
'@

# Rights: name = Windows rights
$RightsTable = @'
Full=FullControl
Change=Modify
Read=ReadAndExecute
PermRead=ReadPermissions
Deposit=ReadAndExecute,CreateFiles,CreateDirectories
CreateFiles=CreateFiles
NewFolders=CreateDirectories
WriteInPlace=WriteData,AppendData,WriteAttributes,WriteExtendedAttributes
ReadMaint=ReadAndExecute,ChangePermissions,TakeOwnership
FileMaint=ReadAttributes,ReadExtendedAttributes,ReadPermissions,ChangePermissions,TakeOwnership
'@
# Scopes: All = this folder and everything below. Folder = this folder only. FolderFiles = this folder and the files
# directly in it. Files = files only. Below = everything below, not the folder itself. Folders = folders only.

# Firm folders:  path | own list or inherits | who:right:scope ...
# OwnerRights:PermRead takes away the built-in right of a file's creator to change its permissions (IAS-1 3.3).
$FirmTable = @'
.|own|Admins:Full:All System:Full:All OwnerRights:PermRead:All ServerUsers:Read:Folder
Admin|inherits|Owner:Read:Folder OfficeMgr:Read:Folder
Admin\Billing|inherits|Owner:Read:All OfficeMgr:Change:All
Admin\Payroll|inherits|Owner:Read:All OfficeMgr:Change:All
Admin\HR|inherits|Owner:Change:All OfficeMgr:Change:All
Admin\Contracts|inherits|Owner:Change:All OfficeMgr:Change:All
Calendar|inherits|Owner:Change:All OfficeMgr:Change:All ProdMgr:Change:All StaffReporter:Read:All Videographer:Read:All
Templates|inherits|Owner:Read:All OfficeMgr:Read:All ProdMgr:Change:All StaffReporter:Read:All Videographer:Read:All Freelance:Read:All
Intake|inherits|Owner:Read:All Owner:Deposit:Folder ProdMgr:Change:All StaffReporter:Deposit:Folder Videographer:Deposit:Folder Freelance:Deposit:Folder OwnerRights:Change:Below
Jobs|inherits|ServerUsers:Read:Folder Portal:Read:Folder
Jobs\2026|inherits|ServerUsers:Read:Folder Portal:Read:Folder ProdMgr:NewFolders:Folder ProdMgr:Change:Below Owner:Read:Below
'@

# Job folders:  class | folder | who:right:scope ...      RPT, SCP, VID are the job's own groups.
# SCP:Draft is replaced below by the rule for the job (open in Word, or strict).
$JobRules = @'
STD|.|Admins:Full:All System:Full:All OwnerRights:PermRead:All ProdMgr:Change:All Owner:Read:All OfficeMgr:Read:FolderFiles RPT:Read:FolderFiles SCP:Read:FolderFiles VID:Read:FolderFiles Portal:Read:Folder
STD|Steno|RPT:Change:All SCP:Read:All
STD|Audio|RPT:Change:All SCP:Read:All
STD|Exhibits|RPT:Change:All SCP:Read:All VID:Read:All
STD|Draft|RPT:Change:All SCP:Draft
STD|Final|RPT:Read:All OfficeMgr:Read:All VID:Read:All Portal:Read:All
AEO|.|Admins:ReadMaint:Folders Admins:FileMaint:Files System:Full:All OwnerRights:PermRead:All AEO-ProdMgr:Change:All AEO-Owner:Read:All RPT:Read:FolderFiles SCP:Read:FolderFiles VID:Read:FolderFiles
AEO|Steno|RPT:Change:All SCP:Read:All
AEO|Audio|RPT:Change:All SCP:Read:All
AEO|Exhibits|RPT:Change:All SCP:Read:All VID:Read:All
AEO|Draft|RPT:Change:All SCP:Draft
AEO|Final|RPT:Read:All VID:Read:All
HOLD|.|Admins:ReadMaint:All System:Full:All OwnerRights:PermRead:All ProdMgr:Read:All Owner:Read:All OfficeMgr:Read:FolderFiles RPT:Read:FolderFiles VID:Read:FolderFiles Portal:Read:Folder
HOLD|Steno|RPT:Read:All
HOLD|Audio|RPT:Read:All
HOLD|Exhibits|RPT:Read:All VID:Read:All
HOLD|Draft|RPT:Read:All
HOLD|Final|RPT:Read:All OfficeMgr:Read:All VID:Read:All Portal:Read:All
'@

# Media and Mirror:  class | drive | who:right:scope ...   ROOT is the top folder; the other classes are single job folders.
$DriveRules = @'
ROOT|Media|Admins:Full:All System:Full:All OwnerRights:PermRead:All Videographer:Change:All ProdMgr:Read:All Owner:Read:All
AEO|Media|Admins:ReadMaint:Folders Admins:FileMaint:Files System:Full:All OwnerRights:PermRead:All VID:Change:All AEO-ProdMgr:Read:All AEO-Owner:Read:All
HOLD|Media|Admins:ReadMaint:All System:Full:All OwnerRights:PermRead:All Videographer:Read:All ProdMgr:Read:All Owner:Read:All
ROOT|Mirror|Admins:Full:All System:Full:All OwnerRights:PermRead:All ProdMgr:Read:All
AEO|Mirror|Admins:ReadMaint:Folders Admins:FileMaint:Files System:Full:All OwnerRights:PermRead:All AEO-ProdMgr:Read:All
HOLD|Mirror|Admins:ReadMaint:All System:Full:All OwnerRights:PermRead:All ProdMgr:Read:All
'@

# ===================================================================================================================
#  2. HELPERS
# ===================================================================================================================
$SidType = [System.Security.Principal.SecurityIdentifier]
$WellKnown = @{ Admins = 'S-1-5-32-544'; System = 'S-1-5-18'; OwnerRights = 'S-1-3-4' }
$SidCache = @{}
$Rights = @{}
foreach ($l in ($RightsTable -split "`r?`n")) { $k, $v = $l -split '=', 2; $Rights[$k] = [System.Security.AccessControl.FileSystemRights]($v -replace ',', ', ') }
$Scopes = @{
    All         = @('ContainerInherit, ObjectInherit', 'None')
    Folder      = @('None', 'None')
    FolderFiles = @('ObjectInherit', 'NoPropagateInherit')
    Files       = @('ObjectInherit', 'InheritOnly')
    Below       = @('ContainerInherit, ObjectInherit', 'InheritOnly')
    Folders     = @('ContainerInherit', 'None')
}
function Say([string]$m) { Write-Host "$(Get-Date -f HH:mm:ss)  $m" }
function Invoke-Icacls { & icacls.exe @args | Out-Null; if ($LASTEXITCODE -ne 0) { throw "icacls failed ($LASTEXITCODE): $args" } }

function Reset-Below([string]$path) {
    # Puts everything at this path back to plain inheritance. Anything that resists is reported here and again by the checks.
    & icacls.exe $path /reset /T /C /L /Q | Out-Null
    if ($LASTEXITCODE -ne 0) { Write-Warning "some items under $path were not reset; see the checks at the end" }
}

function Get-JobPeople($row) {
    # Who is on the job on this date, after conflicts, Exhibit A, and the 30-day limit for freelancers
    $p = @{ RPT = $row.Reporter; SCP = $row.Scopist; VID = $row.Video }
    if ($row.Job -eq '26-0306' -and $VolIIIReporter) { $p.RPT = $VolIIIReporter }
    if ($p.SCP -eq 'jhall') { $p.SCP = '' }                              # she has Change everywhere as production manager
    if ($row.Class -eq 'HOLD') { $p.SCP = '' }                           # nobody corrects a held draft
    foreach ($k in 'RPT', 'SCP', 'VID') {
        $u = $p[$k]; if (-not $u) { continue }
        if ($Conflicts[$row.Case] -contains $u)                     { $p[$k] = ''; continue }
        if ($row.Class -eq 'AEO' -and $ExhibitA -notcontains $u)    { $p[$k] = ''; continue }
        if ($Freelancers -contains $u -and $row.Delivered -and $Today -gt ([datetime]$row.Delivered).AddDays(30)) { $p[$k] = '' }
    }
    if ($row.Job -eq '26-0274' -or $row.Job -eq '26-0298') { if ($p.SCP -eq 'fsandoval') { $p.SCP = '' } }   # the approval is for Vol. II only
    return $p
}
function Get-GroupName([string]$who, [string]$job) {
    if ($who -in 'RPT', 'SCP', 'VID') { "FS-Job-$job-$who" } else { "FS-$who" }
}
function Get-Sid([string]$who, [string]$job) {
    if ($WellKnown[$who]) { return $SidType::new($WellKnown[$who]) }
    $g = Get-GroupName $who $job
    if (-not $SidCache[$g]) { $SidCache[$g] = (Get-ADGroup -Identity $g -Server $Dc).SID }
    return $SidCache[$g]
}
function New-Acl([string]$rules, [bool]$own, [string]$job) {
    $sd = New-Object System.Security.AccessControl.DirectorySecurity
    $sd.SetAccessRuleProtection($own, $false)
    foreach ($r in ($rules -split ' ')) {
        $who, $right, $scope = $r -split ':'
        $s = $Scopes[$scope]
        $sd.AddAccessRule((New-Object System.Security.AccessControl.FileSystemAccessRule(
            (Get-Sid $who $job), $Rights[$right], $s[0], $s[1], 'Allow')))
    }
    return $sd
}
function Get-RulesFor($row, [string]$rules) {
    # Drop the roles nobody holds on this job, and put in the Draft rule
    $p = Get-JobPeople $row
    $draft = if ($ScopistDraft -eq 'Word' -and -not $row.Delivered) { 'SCP:Read:All SCP:CreateFiles:Folder SCP:Change:Files' } else { 'SCP:Read:All SCP:WriteInPlace:Files' }
    $rules = $rules -replace 'SCP:Draft', $draft
    return (($rules -split ' ' | Where-Object { $w = ($_ -split ':')[0]; ($w -notin 'RPT', 'SCP', 'VID') -or $p[$w] }) -join ' ')
}
function Set-AeoAudit([string]$path) {
    $sd = [IO.Directory]::GetAccessControl($path, 'Audit')
    $sd.SetAuditRuleProtection($true, $false)
    $everyone = $SidType::new('S-1-1-0')
    $sd.SetAuditRule((New-Object System.Security.AccessControl.FileSystemAuditRule($everyone,
        'ReadData, WriteData, AppendData, Delete, ChangePermissions, TakeOwnership', 'ObjectInherit', 'InheritOnly', 'Success, Failure')))
    $sd.AddAuditRule((New-Object System.Security.AccessControl.FileSystemAuditRule($everyone,
        'CreateFiles, CreateDirectories, Delete, DeleteSubdirectoriesAndFiles, ChangePermissions, TakeOwnership', 'ContainerInherit', 'None', 'Success, Failure')))
    [IO.Directory]::SetAccessControl($path, $sd)
}
function Get-Table([string]$t) { foreach ($l in ($t -split "`r?`n" | Where-Object { $_ })) { , ($l -split '\|') } }

# ===================================================================================================================
#  3. PLAN: every folder that gets its own rules
# ===================================================================================================================
$jobSource = if (Test-Path "$Work\jobs.csv") { Import-Csv "$Work\jobs.csv" } else { $JobTable | ConvertFrom-Csv }
$AllJobs = @($jobSource)
$Jobs = if ($Only) { @($AllJobs | Where-Object { $Only -contains $_.Job }) } else { $AllJobs }
if ($Only -and $Jobs.Count -ne $Only.Count) { throw 'A job number given with -Only is not in jobs.csv.' }

$Plan = New-Object System.Collections.Generic.List[object]
function Add-Plan($path, $own, $rules, $job, $audit) {
    $Plan.Add([pscustomobject]@{ Path = $path; Own = $own; Rules = $rules; Job = $job; Audit = $audit })
}
if (-not $Only) {
    foreach ($f in (Get-Table $FirmTable)) {
        $p = if ($f[0] -eq '.') { $Root } else { Join-Path $Root $f[0] }
        Add-Plan $p ($f[1] -eq 'own') $f[2] '' $false
    }
    foreach ($d in (Get-Table $DriveRules | Where-Object { $_[0] -eq 'ROOT' })) { Add-Plan "E:\$($d[1])" $true $d[2] '' $false }
}
foreach ($row in $Jobs) {
    $base = Join-Path "$Root\Jobs\2026" $row.Folder
    foreach ($j in (Get-Table $JobRules | Where-Object { $_[0] -eq $row.Class })) {
        $p = if ($j[1] -eq '.') { $base } else { Join-Path $base $j[1] }
        Add-Plan $p ($j[1] -eq '.') (Get-RulesFor $row $j[2]) $row.Job ($row.Class -eq 'AEO' -and $j[1] -eq '.')
    }
    foreach ($d in (Get-Table $DriveRules | Where-Object { $_[0] -eq $row.Class })) {
        $p = if ($d[1] -eq 'Media') { "E:\Media\2026\$($row.Job)" } else { "E:\Mirror\Jobs\2026\$($row.Folder)" }
        if (Test-Path -LiteralPath $p) { Add-Plan $p $true (Get-RulesFor $row $d[2]) $row.Job ($row.Class -eq 'AEO') }
    }
}

# Folders on disk that the table does not know (jobs opened since December 14)
$known = $AllJobs | ForEach-Object { $_.Folder }
$unknown = @(Get-ChildItem -LiteralPath "$Root\Jobs\2026" -Directory -ErrorAction SilentlyContinue | Where-Object { $known -notcontains $_.Name })
if (-not (Test-Path $Root) -and $RenameRoot) { $unknown = @(Get-ChildItem -LiteralPath 'D:\Data\Jobs\2026' -Directory | Where-Object { $known -notcontains $_.Name }) }
foreach ($u in $unknown) { Write-Warning "Not in the job table: $($u.Name). Only Ms. Hall and Ms. Morris will have it until it is added to jobs.csv and run with -Only." }

Say "Planned: $($Plan.Count) folders with their own rules, $($Jobs.Count) jobs. Shared folder root: $Root"
foreach ($row in $Jobs) { $q = Get-JobPeople $row; Write-Host ("   {0} {1,-4} reporter={2,-9} scopist={3,-9} video={4}" -f $row.Job, $row.Class, $q.RPT, $q.SCP, $q.VID) }

# ===================================================================================================================
#  4. VERIFY   (also run at the end of -Apply)
# ===================================================================================================================
function Test-Result {
    $script:bad = 0
    function Check([string]$what, [bool]$ok, [string]$more) {
        if ($ok) { Write-Host "PASS  $what" } else { $script:bad++; Write-Host "FAIL  $what  $more" -ForegroundColor Red }
    }
    function Key($sd) { (($sd.GetAccessRules($true, $false, $SidType) | ForEach-Object {
        "$($_.IdentityReference.Value)/$([int]$_.FileSystemRights)/$([int]$_.InheritanceFlags)/$([int]$_.PropagationFlags)/$($_.AccessControlType)" } | Sort-Object) -join ';') }

    $wrong = @(foreach ($x in $Plan) {
        $have = [IO.Directory]::GetAccessControl($x.Path, 'Access')
        $want = New-Acl $x.Rules $x.Own $x.Job
        if ((Key $have) -ne (Key $want) -or $have.AreAccessRulesProtected -ne $x.Own) { $x.Path }
    })
    Check "permissions on $($Plan.Count) folders match the plan" ($wrong.Count -eq 0) ($wrong -join ' | ')

    if (-not $Only) {
        # Nothing but the new groups, administrators, SYSTEM and Owner Rights may appear anywhere
        $ok = @{}; foreach ($v in $WellKnown.Values) { $ok[$v] = 1 }
        Get-ADGroup -Filter "Name -like 'FS-*'" -Server $Dc | ForEach-Object { $ok[$_.SID.Value] = 1 }
        $stray = @(Get-ChildItem -LiteralPath $Root, 'E:\Media', 'E:\Mirror' -Recurse -Force | ForEach-Object {
            $i = $_
            foreach ($r in $i.GetAccessControl('Access').GetAccessRules($true, $true, $SidType)) {
                if (-not $ok[$r.IdentityReference.Value]) { $i.FullName; break }
            }
        })
        Check 'no old group and no named account left on any file or folder' ($stray.Count -eq 0) "$($stray.Count) found, first: $($stray | Select-Object -First 3)"
        $usersOnE = @([IO.Directory]::GetAccessControl('E:\', 'Access').GetAccessRules($true, $true, $SidType) | Where-Object { $_.IdentityReference.Value -eq 'S-1-5-32-545' })
        Check 'ordinary users removed from E:\' ($usersOnE.Count -eq 0)

        $sh = Get-SmbShare | Where-Object { $_.Name -in 'Data', 'Media', 'Mirror', 'Scoping' }
        Check 'Scoping share gone, three shares hide what a person cannot open' (@($sh).Count -eq 3 -and @($sh | Where-Object { $_.FolderEnumerationMode -ne 'AccessBased' }).Count -eq 0)
        $open = @($sh | Get-SmbShareAccess | Where-Object { $_.AccessControlType -eq 'Allow' -and $_.AccountName -match 'Everyone|Authenticated|Domain Users' })
        Check 'no share open to everyone' ($open.Count -eq 0)

        $adm = @(Get-LocalGroupMember Administrators | ForEach-Object { $_.Name })
        Check 'bmunoz is not a server administrator' ($adm -notcontains 'BRR\bmunoz')
        Check 'bmunoz can sign in by Remote Desktop' (@(Get-LocalGroupMember 'Remote Desktop Users' | ForEach-Object { $_.Name }) -contains 'BRR\bmunoz')
        $aud = & auditpol.exe /get /subcategory:'{0CCE921D-69AE-11D9-BED3-505054503030}' /r | Where-Object { $_ } | ConvertFrom-Csv
        Check 'file access recording is on' ($aud.'Inclusion Setting' -match 'Success') 'A domain policy may be turning it off. Run gpupdate /force and check again.'
        $vt = @(Get-ScheduledTask | Where-Object { $_.TaskName -like 'ShadowCopyVolume*' -and $_.State -ne 'Disabled' })
        Check 'shadow copy task is off (held copies are not being deleted)' ($vt.Count -eq 0)
        Check 'held jobs are left out of the mirror' ((Get-ScheduledTask -TaskName 'Jobs mirror').Actions[0].Arguments -match '/XD.*26-0131.*26-0247')
        foreach ($n in 'BRR access - moved files', 'BRR access - daily') { Check "scheduled task '$n' exists" ([bool](Get-ScheduledTask -TaskName $n -ErrorAction SilentlyContinue)) }
        Check 'PortalSync is running' ((Get-Service PortalSync).Status -eq 'Running')

        # Old permissions live on in old shadow copies. They must not be reachable through the share.
        $tokens = @(Get-CimInstance Win32_ShadowCopy | ForEach-Object { $_.InstallDate.ToUniversalTime().ToString("'@GMT-'yyyy.MM.dd-HH.mm.ss") })
        $ctl = @($tokens | Where-Object { [IO.Directory]::Exists("\\localhost\D`$\$_\Data\Jobs") }).Count
        $hit = @($tokens | Where-Object { [IO.Directory]::Exists("\\localhost\Data\$_\Jobs") }).Count
        Check "old shadow copies: $ctl visible to an administrator, $hit through the Data share" ($ctl -gt 0 -and $hit -eq 0) 'If the first number is 0 the test proves nothing; check by hand. If the second is not 0, see -RenameRoot.'
        $zone = & vssadmin.exe list shadows /for=D: | Select-String 'Shadow Copy ID'
        Write-Host "      shadow copies kept: $(@($zone).Count)"
    }
    if (Test-Path "$Work\before\held-files.csv") {
        $was = Import-Csv "$Work\before\held-files.csv"
        $chg = @($was | Where-Object { $f = Get-Item -LiteralPath ($_.Path -replace '^D:\\Data\\', "$Root\") -ErrorAction SilentlyContinue
            -not $f -or "$($f.Length)" -ne $_.Length -or $f.LastWriteTimeUtc.ToString('o') -ne $_.Written })
        Check "$(@($was).Count) held files: same size and date as before the change" ($chg.Count -eq 0) (($chg | ForEach-Object { $_.Path }) -join ' | ')
    }
    if ($script:bad) { Write-Host "$($script:bad) CHECK(S) FAILED. Do not let the certification be signed until they are cleared." -ForegroundColor Red }
    else { Write-Host 'ALL CHECKS PASSED' -ForegroundColor Green }
}
if ($VerifyOnly) { Test-Result; return }
if (-not $Apply) {
    New-Item -ItemType Directory -Path $Work -Force | Out-Null
    $Plan | Select-Object Path, Own, Rules, Audit | Export-Csv "$Work\plan.csv" -NoTypeInformation -Encoding UTF8
    Say "Preview only. The plan is in $Work\plan.csv. Nothing else was changed. Add -Apply to run it."
    return
}

# ===================================================================================================================
#  5. APPLY
# ===================================================================================================================
New-Item -ItemType Directory -Path "$Work\before" -Force | Out-Null
Invoke-Icacls $Work /inheritance:r /grant:r '*S-1-5-32-544:(OI)(CI)F' '*S-1-5-18:(OI)(CI)F'
Start-Transcript -Path "$Work\run-$(Get-Date -f yyyyMMdd-HHmmss).txt" | Out-Null
try {
    if (-not $Only) {
        # ---- Checks before anything is touched
        if (-not (Test-Path (Join-Path $PSScriptRoot '3_Access-Upkeep.ps1'))) { throw '3_Access-Upkeep.ps1 must be in the same folder as this script.' }
        if (@(Get-ScheduledTask | Where-Object { $_.TaskName -like 'ShadowCopyVolume*' -and $_.State -ne 'Disabled' }).Count) { throw 'The shadow copy task is still on. Run 1_Today_Preserve-and-Contain.ps1 -Apply first.' }
        if ((& cmd.exe /c 'quser 2>nul') -match 'bmunoz') { throw 'Mr. Munoz is signed in on this server. Have him finish and sign out; his old rights last as long as his session.' }
        $busy = @(Get-SmbOpenFile | Where-Object { $_.ClientUserName -notmatch 'mhuang-adm|\$$' })
        if ($busy.Count -and -not $CloseOpenFiles) { $busy | Format-Table ClientUserName, Path -AutoSize | Out-Host; throw 'Files are open. Ask those people to save and sign out, or use -CloseOpenFiles.' }

        # ---- Keep the present state (first run only)
        if (-not (Test-Path "$Work\before\D-Data.acl")) {
            Say 'saving the present permissions, shares, tasks and audit policy'
            & icacls.exe 'D:\Data' /save "$Work\before\D-Data.acl" /T /C /L /Q | Out-Null
            & icacls.exe 'E:\' /save "$Work\before\E.acl" /T /C /L /Q | Out-Null
            Get-SmbShare | Format-List * | Out-File "$Work\before\shares.txt"
            Get-SmbShare | Get-SmbShareAccess | Format-Table -AutoSize | Out-File "$Work\before\share-access.txt"
            Get-LocalGroupMember Administrators | Out-File "$Work\before\administrators.txt"
            & auditpol.exe /backup /file:"$Work\before\audit.csv" | Out-Null
            foreach ($t in @(Get-ScheduledTask -TaskName 'Jobs mirror')) { Export-ScheduledTask -TaskName $t.TaskName -TaskPath $t.TaskPath | Out-File "$Work\before\task-mirror.xml" }
            Copy-Item 'C:\Program Files\PortalSync\PortalSync.ini', 'C:\Program Files\PortalSync\PortalSync.log' "$Work\before" -ErrorAction SilentlyContinue
            $AllJobs | Where-Object { $_.Class -eq 'HOLD' } | ForEach-Object { "D:\Data\Jobs\2026\$($_.Folder)"; "E:\Media\2026\$($_.Job)"; "E:\Mirror\Jobs\2026\$($_.Folder)" } |
                Where-Object { Test-Path -LiteralPath $_ } | ForEach-Object { Get-ChildItem -LiteralPath $_ -Recurse -File -Force -Attributes !ReparsePoint } |
                ForEach-Object { [pscustomobject]@{ Path = $_.FullName; Length = $_.Length; Written = $_.LastWriteTimeUtc.ToString('o') } } |
                Sort-Object Path -Unique | Export-Csv "$Work\before\held-files.csv" -NoTypeInformation -Encoding UTF8
        }
        if (-not (Test-Path "$Work\jobs.csv")) { $AllJobs | Export-Csv "$Work\jobs.csv" -NoTypeInformation -Encoding UTF8 }

        # ---- Quiet the server
        Say 'pausing PortalSync and the mirror, closing network sessions'
        Stop-Service PortalSync
        Disable-ScheduledTask -TaskName 'Jobs mirror' -TaskPath (Get-ScheduledTask -TaskName 'Jobs mirror').TaskPath | Out-Null
        Get-SmbSession | Where-Object { $_.ClientUserName -notmatch 'mhuang-adm' } | Close-SmbSession -Force -ErrorAction SilentlyContinue
        if ($RenameRoot -and -not (Test-Path 'D:\FirmData')) {
            foreach ($s in 'Data', 'Scoping') { if (Get-SmbShare -Name $s -ErrorAction SilentlyContinue) { Remove-SmbShare -Name $s -Force } }
            Say 'renaming D:\Data to D:\FirmData, with a link at the old name for PortalSync and the mirror'
            Rename-Item -LiteralPath 'D:\Data' -NewName 'FirmData'
            New-Item -ItemType Junction -Path 'D:\Data' -Target 'D:\FirmData' | Out-Null
        }
    }

    [pscustomobject]@{ MorrisExhibitASigned = $MorrisExhibitASigned; VolIIIReporter = $VolIIIReporter
        SandovalVolIIApproved = [bool]$SandovalVolIIApproved; ScopistDraft = $ScopistDraft } | Export-Clixml "$Work\decisions.xml"

    # ---- Groups
    Say 'groups'
    function Sync-Group([string]$name, [string[]]$members, [string]$about) {
        if (-not (Get-ADGroup -Filter "Name -eq '$name'" -Server $Dc)) {
            New-ADGroup -Name $name -SamAccountName $name -GroupScope Global -GroupCategory Security -Description $about -Server $Dc
        }
        $now = @(Get-ADGroupMember -Identity $name -Server $Dc | ForEach-Object { $_.SamAccountName })
        $add = @($members | Where-Object { $_ -and $now -notcontains $_ }); $del = @($now | Where-Object { $members -notcontains $_ })
        if ($add) { Add-ADGroupMember -Identity $name -Members $add -Server $Dc }
        if ($del) { Remove-ADGroupMember -Identity $name -Members $del -Server $Dc -Confirm:$false }
    }
    foreach ($r in $RoleMembers.Keys) {
        if ($Only -and -not ($r -like 'AEO-*' -and $Jobs.Class -contains 'AEO')) { continue }
        Sync-Group "FS-$r" $RoleMembers[$r] 'BRR-FS01 access, IAS-1'
    }
    foreach ($row in $Jobs) {
        $p = Get-JobPeople $row
        foreach ($k in 'RPT', 'SCP', 'VID') {
            $g = "FS-Job-$($row.Job)-$k"
            if ($p[$k]) { Sync-Group $g @($p[$k]) "BRR-FS01 job $($row.Job)" }
            elseif (Get-ADGroup -Filter "Name -eq '$g'" -Server $Dc) { Sync-Group $g @() '' }
        }
    }

    # ---- Permissions. Everything is closed first, then opened folder by folder.
    if (-not $Only) {
        Say 'D: closing, then opening'
        [IO.Directory]::SetAccessControl($Root, (New-Acl $Plan[0].Rules $true ''))
        Reset-Below "$Root\*"
        foreach ($d in 'E:\Mirror', 'E:\Media') {
            $x = $Plan | Where-Object { $_.Path -eq $d }
            [IO.Directory]::SetAccessControl($d, (New-Acl $x.Rules $true ''))
            Reset-Below "$d\*"
        }
        Invoke-Icacls 'E:\' /remove:g '*S-1-5-32-545' '*S-1-3-0'
        Invoke-Icacls 'E:\' /grant:r 'BRR\FS-Videographer:(RX)'            # lets Mr. Munoz browse to E:\Media on the server
    } else {
        foreach ($x in ($Plan | Where-Object { $_.Own })) { Reset-Below $x.Path }
    }
    foreach ($x in $Plan) {
        if (-not (Test-Path -LiteralPath $x.Path)) { Write-Warning "Missing folder: $($x.Path)"; continue }
        [IO.Directory]::SetAccessControl($x.Path, (New-Acl $x.Rules $x.Own $x.Job))
        if ($x.Audit) { Set-AeoAudit $x.Path }
    }
    foreach ($row in $Jobs) {                                              # let the job's videographer see the Video link on S:
        $link = "$Root\Jobs\2026\$($row.Folder)\Video"
        if ((Get-JobPeople $row).VID -and (Test-Path -LiteralPath $link)) { Invoke-Icacls $link /grant "BRR\FS-Job-$($row.Job)-VID:(RX)" /L /Q }
    }

    if (-not $Only) {
        # ---- Shares
        Say 'shares'
        $sharePath = $Root
        if ($Root -eq 'D:\Data') {
            # Old shadow copies keep the old permissions. A share that starts at a path they do not contain cannot reach them.
            New-Item -ItemType Directory -Path 'C:\BRR-Shares' -Force | Out-Null
            if (-not (Test-Path 'C:\BRR-Shares\Data')) { New-Item -ItemType Junction -Path 'C:\BRR-Shares\Data' -Target 'D:\Data' | Out-Null }
            $sharePath = 'C:\BRR-Shares\Data'
        }
        if (Get-SmbShare -Name Data -ErrorAction SilentlyContinue) { Remove-SmbShare -Name Data -Force }
        New-SmbShare -Name Data -Path $sharePath -FullAccess 'BUILTIN\Administrators' -ChangeAccess 'BRR\FS-ServerUsers' -FolderEnumerationMode AccessBased -CachingMode None | Out-Null
        if (Get-SmbShare -Name Scoping -ErrorAction SilentlyContinue) { Remove-SmbShare -Name Scoping -Force }
        foreach ($s in 'Media', 'Mirror') {
            Set-SmbShare -Name $s -FolderEnumerationMode AccessBased -CachingMode None -Force
            Grant-SmbShareAccess -Name $s -AccountName 'BUILTIN\Administrators' -AccessRight Full -Force | Out-Null
            Grant-SmbShareAccess -Name $s -AccountName 'BRR\FS-ProdMgr' -AccessRight Read -Force | Out-Null
            foreach ($a in 'Everyone', 'NT AUTHORITY\Authenticated Users', 'BRR\jhall') { Revoke-SmbShareAccess -Name $s -AccountName $a -Force -ErrorAction SilentlyContinue | Out-Null }
        }
        # V: is mapped at logon for people who no longer have anything on it. Read on the share keeps the logon script quiet;
        # the folder permissions still give them nothing.
        Grant-SmbShareAccess -Name Media -AccountName 'BRR\FS-ServerUsers' -AccessRight Read -Force | Out-Null
        Grant-SmbShareAccess -Name Media -AccountName 'BRR\FS-Videographer' -AccessRight Change -Force | Out-Null

        # ---- Mr. Munoz: Remote Desktop yes, administrator no
        Say 'server administrators'
        if (@(Get-LocalGroupMember 'Remote Desktop Users' | ForEach-Object { $_.Name }) -notcontains 'BRR\bmunoz') { Add-LocalGroupMember -Group 'Remote Desktop Users' -Member 'BRR\bmunoz' }
        if (@(Get-LocalGroupMember 'Administrators' | ForEach-Object { $_.Name }) -contains 'BRR\bmunoz') { Remove-LocalGroupMember -Group 'Administrators' -Member 'BRR\bmunoz' }

        # ---- Record of access. File System auditing, 1 GB log, full logs are kept and not overwritten.
        Say 'recording of access to AEO material'
        & auditpol.exe /set /subcategory:'{0CCE921D-69AE-11D9-BED3-505054503030}' /success:enable /failure:enable | Out-Null
        if ($LASTEXITCODE) { throw 'auditpol failed' }
        & wevtutil.exe sl Security /ms:1073741824 /rt:true /ab:true
        if ($LASTEXITCODE) { throw 'wevtutil failed' }

        # ---- Upkeep tasks
        Say 'upkeep tasks'
        Copy-Item (Join-Path $PSScriptRoot '3_Access-Upkeep.ps1') $Work -Force
        if ($Root -ne 'D:\Data') { Write-Host '      upkeep uses D:\Data, which is a link to D:\FirmData' }

… (the rest is in the original file)
```

## 3\_Access-Upkeep.ps1

[Open the file](output/3_Access-Upkeep.ps1) · PS1 file, 6 KB

```
<#
  3_Access-Upkeep.ps1                                   Installed on BRR-FS01 by 2_Thursday_Apply-Access.ps1
                                                        Runs as SYSTEM from C:\BRR-Access. Nobody needs to start it.
  -Mode Repair   every 5 minutes
      A file dragged from one folder to another on the same drive keeps the permissions of the folder it came
      from. This puts each moved file onto the permissions of the folder it is now in, so Ms. Hall can go on
      dragging files from Intake, and from Draft to Final, in Explorer.
  -Mode Daily    12:10 AM
      Ends a freelancer's access after the thirtieth day following delivery (IAS-1, 5.2), and writes the
      previous day's record of who opened AEO material to C:\BRR-Access\AEO-access-log.

  It reads C:\BRR-Access\jobs.csv. Keep the Delivered column there in step with the Job Register.
  Held jobs are never touched.
#>
#Requires -Version 5.1
param([Parameter(Mandatory = $true)][ValidateSet('Repair', 'Daily')][string]$Mode)

$ErrorActionPreference = 'Stop'
$Work = 'C:\BRR-Access'
$JobsRoot = 'D:\Data\Jobs\2026'
$Log  = "$Work\upkeep-$(Get-Date -f yyyyMM).log"
$Sid  = [System.Security.Principal.SecurityIdentifier]
function Log([string]$m) { "$(Get-Date -f 'yyyy-MM-dd HH:mm:ss')  $m" | Out-File $Log -Append -Encoding utf8 }

$rows = @(Import-Csv "$Work\jobs.csv")

# Rights per account, added up, so two lists can be compared
function Get-Expected([string]$Parent, [bool]$ForFolder) {
    $h = @{}
    foreach ($r in [IO.Directory]::GetAccessControl($Parent, 'Access').GetAccessRules($true, $true, $Sid)) {
        $f = [int]$r.InheritanceFlags                                    # 1 = passes to folders, 2 = passes to files
        $hit = if ($ForFolder) { ($f -band 1) -ne 0 } else { ($f -band 2) -ne 0 }
        if ($hit) { $k = "$($r.AccessControlType):$($r.IdentityReference.Value)"; $h[$k] = [int]$h[$k] -bor [int]$r.FileSystemRights }
    }
    return $h
}
function Get-Actual($Acl) {
    $h = @{}
    foreach ($r in $Acl.GetAccessRules($true, $true, $Sid)) {
        $k = "$($r.AccessControlType):$($r.IdentityReference.Value)"
        if ([int]$r.PropagationFlags -band 2) { continue }               # inherit-only: does not apply to the object itself
        $h[$k] = [int]$h[$k] -bor [int]$r.FileSystemRights
    }
    return $h
}
function Get-Key($h) { (($h.Keys | Sort-Object | ForEach-Object { "$_=$($h[$_])" }) -join ';') }

if ($Mode -eq 'Repair') {
    foreach ($row in ($rows | Where-Object { $_.Class -ne 'HOLD' })) {
        $job = Join-Path $JobsRoot $row.Folder
        if (-not (Test-Path -LiteralPath $job)) { continue }
        foreach ($area in 'Steno', 'Audio', 'Exhibits', 'Draft', 'Final') {
            $top = Join-Path $job $area
            if (-not (Test-Path -LiteralPath $top)) { continue }
            # folders first, then files, so that each is compared with a parent that is already right
            $items = @(Get-ChildItem -LiteralPath $top -Recurse -Force -Attributes !ReparsePoint |
                       Sort-Object @{ Expression = { -not $_.PSIsContainer } }, FullName)
            foreach ($i in $items) {
                try {
                    $want = Get-Key (Get-Expected ([IO.Path]::GetDirectoryName($i.FullName)) $i.PSIsContainer)
                    $have = Get-Key (Get-Actual ($i.GetAccessControl('Access')))
                    if ($want -ne $have) {
                        & icacls.exe $i.FullName /reset /C /Q /L | Out-Null
                        if ($LASTEXITCODE -eq 0) { Log "repaired  $($i.FullName)" } else { Log "FAILED    $($i.FullName)" }
                    }
                    if ($row.Class -eq 'AEO' -and -not $i.PSIsContainer) {
                        $s = $i.GetAccessControl('Audit')
                        if ($s.GetAuditRules($true, $true, $Sid).Count -eq 0) {
                            $s.AddAuditRule((New-Object System.Security.AccessControl.FileSystemAuditRule(
                                ([System.Security.Principal.SecurityIdentifier]'S-1-1-0'), 'ReadData, WriteData, AppendData, Delete, ChangePermissions, TakeOwnership', 'Success')))
                            $i.SetAccessControl($s); Log "recording switched on  $($i.FullName)"
                        }
                    }
                } catch { Log "ERROR     $($i.FullName)  $($_.Exception.Message)" }   # usually a file in use or just moved; next run retries
            }
        }
    }
}

if ($Mode -eq 'Daily') {
    $freelance = 'alittle', 'fsandoval'
    foreach ($row in ($rows | Where-Object { $_.Class -ne 'HOLD' -and $_.Delivered })) {
        if ((Get-Date).Date -le ([datetime]$row.Delivered).AddDays(30)) { continue }
        $job = Join-Path $JobsRoot $row.Folder
        if (-not (Test-Path -LiteralPath $job)) { continue }
        foreach ($pair in @(@('RPT', $row.Reporter), @('SCP', $row.Scopist))) {
            if ($freelance -notcontains $pair[1]) { continue }
            $grp = "BRR\FS-Job-$($row.Job)-$($pair[0])"
            foreach ($p in @($job) + @('Steno', 'Audio', 'Exhibits', 'Draft', 'Final' | ForEach-Object { Join-Path $job $_ })) {
                $has = [IO.Directory]::GetAccessControl($p, 'Access').GetAccessRules($true, $false, [System.Security.Principal.NTAccount]) |
                       Where-Object { $_.IdentityReference.Value -eq $grp }
                if ($has) { & icacls.exe $p /remove:g $grp /C /Q | Out-Null; Log "access ended  $($pair[1])  $p  (exit $LASTEXITCODE)" }
            }
        }
    }

    # Record of who opened AEO material yesterday
    $dir = "$Work\AEO-access-log"; New-Item -ItemType Directory -Path $dir -Force | Out-Null
    $pattern = '\\(' + ((@($rows | Where-Object { $_.Class -eq 'AEO' }) | ForEach-Object { [regex]::Escape($_.Job) }) -join '|') + ')'
    $from = (Get-Date).Date.AddDays(-1); $to = (Get-Date).Date
    $events = @(Get-WinEvent -FilterHashtable @{ LogName = 'Security'; Id = 4663; StartTime = $from; EndTime = $to } -ErrorAction SilentlyContinue)
    $out = foreach ($e in $events) {
        $d = @{}; foreach ($n in ([xml]$e.ToXml()).Event.EventData.Data) { $d[$n.Name] = $n.'#text' }
        if ($d.ObjectName -match $pattern) {
            [pscustomobject]@{ Time = $e.TimeCreated; Account = "$($d.SubjectDomainName)\$($d.SubjectUserName)"; File = $d.ObjectName; AccessMask = $d.AccessMask; Program = $d.ProcessName }
        }
    }
    $file = "$dir\AEO-access-$($from.ToString('yyyy-MM-dd')).csv"
    if ($out) { $out | Export-Csv $file -NoTypeInformation -Encoding UTF8 } else { 'No access recorded' | Out-File $file -Encoding utf8 }
    Log "access record written: $file, $(@($out).Count) entries"
}
```

## BRR-FS01\_Access\_Today-and-After.xlsx

[Open the file](output/BRR-FS01_Access_Today-and-After.xlsx) · Excel workbook, 72 KB

**Sheet: Summary**

| BRR-FS01: who can do what, today and after the change |   |   |   |   |   |
|---|---|---|---|---|---|
| Today = server exports of Monday, December 14, 2026. After = Friday morning, December 18, 2026, worked out from the rule tables in 2\_Thursday\_Apply-Access.ps1 for every file and folder in the exports. |   |   |   |   |   |
| Person or account | Jobs open to them today | Jobs open after | Jobs they can change today | Jobs they can change after | What changes for them |
| C. Morris (Owner, reporter) | 65 | 61 | 62 | 16 | Keeps Read on every job except the AEO jobs, which wait for her signed Exhibit A. Change on the jobs she reports. Billing and Payroll become read-only. |
| K. Dixon (Office manager) | 65 | 61 | 62 | 0 | Job sheet and Final on every job except AEO. For AEO invoices Ms. Hall gives her the page counts. |
| J. Hall (Production manager) | 65 | 65 | 65 | 63 | Change on every job except the two held ones (read). No longer able to alter permissions. Loses Read on HR. |
| F. Kealoha (Staff reporter) | 65 | 25 | 63 | 24 | Her own jobs only. Nothing in 3:26-cv-01847. |
| B. Munoz (Videographer) | 65 | 32 | 65 | 30 | No longer a server administrator. Video on every job he records; reads job sheet, exhibits and Final. |
| A. Little (Freelance reporter) | 65 | 14 | 64 | 14 | His jobs until the 30th day after delivery. Eight delivered jobs close now. |
| F. Sandoval (Freelance scopist) | 65 | 14 | 64 | 14 | Her jobs until the 30th day after delivery. No AEO job. |
| M. Huang (Everyday account) | 65 | 0 | 0 | 0 | No access to files. |
| Admin accounts (mhuang-adm, Administrator) | 65 | 61 | 65 | 59 | Maintenance. Cannot open AEO files without changing their permissions first. |
| conf-room (Conference room PC) | 65 | 0 | 0 | 0 | No access to anything. |
| svc-portal (Client portal service) | 65 | 61 | 0 | 0 | Final only, and not on AEO jobs. |
| svc-backup (Backup service) | 65 | 65 | 0 | 0 | Unchanged. Uses the backup right, not folder permissions. |
| There are 65 jobs. "Open" counts any part of a job by any route, including the mirror copy. |   |   |   |   |   |
| Words used |   |   |   |   |   |
| None | Cannot open it. Over the network, cannot see that it is there. |   |   |   |   |
| Read | Open and copy. |   |   |   |   |
| Change | Create, edit, rename and delete. |   |   |   |   |
| Full | Change, and can also alter who has access. |   |   |   |   |
| Correct | Open and edit in place; cannot add, rename or delete (IAS-1, 5.4). |   |   |   |   |
| Deposit | Put files in; afterward see, edit and remove only one's own. |   |   |   |   |
| Upkeep only | Can repair permissions; cannot open the files. |   |   |   |   |
| Backup | Reads everything in order to back it up. |   |   |   |   |
| Read \* | Read, but can alter the permissions and so give himself or herself more. For the administrators this is intended. |   |   |   |   |
| Change 2, Read 1 files | The files in that folder do not all have the same permissions today. |   |   |   |   |
| Change † | Scopist on an undelivered job. Goes beyond IAS-1 5.4 so that Word can save. Needs Ms. Morris's decision (memorandum, item 6). |   |   |   |   |
| None ‡ | Becomes Read once Ms. Morris has signed Exhibit A and script 2 is run with the date. |   |   |   |   |
| Assumptions |   |   |   |   |   |
| •  No one signs Exhibit A, and Ms. Ford agrees to nothing further, before Thursday. Script 2 has switches for both. |   |   |   |   |   |
| •  26-0274 is treated as AEO (re-designated November 30), although the Job Register still says CONFIDENTIAL. |   |   |   |   |   |
| •  26-0247 is treated as held. It is the same case as 26-0131, although neither the register nor the folder name says so. |   |   |   |   |   |
| •  26-0258, 26-0280 and 26-0288 (Santee Regional Water District) and the Wateree Motors jobs are different matters and follow the ordinary rules. |   |   |   |   |   |
| •  The whole folder of an AEO job is closed to Ms. Dixon, job sheet included, because the Order limits the place where AEO material is kept (para. 9(a)). |   |   |   |   |   |
| •  26-0238, 26-0239 and 26-0240 reached 60 days after delivery on December 15 and are due to leave the server (IAS-1, 5.5). This change does not move them. |   |   |   |   |   |

**Sheet: Firm folders**

| Folder | On the server | IAS-1 | C. Morris<br>Owner, reporter |   | K. Dixon<br>Office manager |   | J. Hall<br>Production manager |   | F. Kealoha<br>Staff reporter |   | B. Munoz<br>Videographer |   | A. Little<br>Freelance reporter |   | F. Sandoval<br>Freelance scopist |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|   |   |   | Today | After | Today | After | Today | After | Today | After | Today | After | Today | After | Today |
| S:\\Admin\\Billing | D:\\Data\\Admin\\Billing | 4 | Change | Read | Change | Change | None | None | None | None | Full | None | None | None | None |
| S:\\Admin\\Payroll | D:\\Data\\Admin\\Payroll | 4 | Change | Read | Change | Change | None | None | None | None | Full | None | None | None | None |
| S:\\Admin\\HR | D:\\Data\\Admin\\HR | 4 | Change | Change | Change | Change | Read | None | None | None | Full | None | None | None | None |
| S:\\Admin\\Contracts | D:\\Data\\Admin\\Contracts | 4 | Change | Change | Change | Change | None | None | None | None | Full | None | None | None | None |
| S:\\Calendar | D:\\Data\\Calendar | 4 | Change | Change | Change | Change | Change | Change | Change | Read | Full | Read | Change | None | Change |
| S:\\Templates | D:\\Data\\Templates | 4 | Change | Read | Change | Read | Change | Change | Change | Read | Full | Read | Change | Read | Change |
| S:\\Intake | D:\\Data\\Intake | 4 | Change | Read, Deposit | Change | None | Change | Change | Change | Deposit | Full | Deposit | Change | Deposit | Change |
| S:\\Jobs\\2026 (list of jobs) | D:\\Data\\Jobs\\2026 | 3.2 | Change | Read | Change | Read | Change | Change (new job folders) | Change | Read | Full | Read | Change | Read | Change |
| V:\\ (Media drive) | E:\\Media | 6 | Read | Read | Read | None | Read | Read | Read | None | Full | Change | Read | None | Read |
| Mirror drive | E:\\Mirror | 6 | Read | None | Read | None | Read | Read | Read | None | Full | None | Read | None | Read |
| S:\\Jobs\\2026: "Read" here means the list only. After the change each person sees only the jobs he or she can open. What each can do inside a job is on the Jobs sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V:\\ row is the general rule. Held and AEO videos are narrower: see the Video rows on the Jobs sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ms. Morris has Deposit in Intake as well as the owner's Read, because she also reports jobs (IAS-1, 5.1: the greater of two roles). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Ms. Hall's Read on Admin\\HR today comes from an entry in her own name. IAS-1 gives the production manager None there, so it ends. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| V: is still mapped at sign-in for Ms. Kealoha, Mr. Little and Ms. Sandoval, but will be empty for them. IAS-1 section 6 gives them None. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Jobs**

| Job | Folder | Rules | What | C. Morris<br>Owner, reporter |   | K. Dixon<br>Office manager |   | J. Hall<br>Production manager |   | F. Kealoha<br>Staff reporter |   | B. Munoz<br>Videographer |   | A. Little<br>Freelance reporter |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
|   |   |   |   | Today | After | Today | After | Today | After | Today | After | Today | After | Today | After |
| 26-0131 | 26-0131 Saluda Crossing v Broadleaf | Held | Job sheet | Read | Read | Read | Read | Read \* | Read | Read | Read | Read \* | Read | Read | None |
| 26-0131 | 26-0131 Saluda Crossing v Broadleaf | Held | Steno | Read | Read | Read | None | Read | Read | Read \* | Read | Read \* | None | Read | None |
| 26-0131 | 26-0131 Saluda Crossing v Broadleaf | Held | Audio | Read | Read | Read | None | Read | Read | Change | Read | Read \* | None | Read | None |
| 26-0131 | 26-0131 Saluda Crossing v Broadleaf | Held | Exhibits | Read | Read | Read | None | Read \* | Read | Read | Read | Read \* | Read | Read | None |
| 26-0131 | 26-0131 Saluda Crossing v Broadleaf | Held | Draft | Read | Read | Read | None | Read | Read | Read \* | Read | Read \* | None | Read | None |
| 26-0131 | 26-0131 Saluda Crossing v Broadleaf | Held | Final | Read | Read | Read | Read | Change 1, Read 2 files | Read | Read | Read | Change 1, Read 2 files | Read | Read | None |
| 26-0131 | 26-0131 Saluda Crossing v Broadleaf | Held | Video (E:\\Media) | Read | Read | Read | None | Read | Read | Read | None | Full | Read | Read | None |
| 26-0131 | 26-0131 Saluda Crossing v Broadleaf | Held | Mirror copy (E:\\Mirror) | Read | None | Read | None | Read | Read | Read | None | Full | None | Read | None |
| 26-0164 | 26-0164 Santee Polymer v Edisto | Standard | Job sheet | Change | Read | Change | Read | Full | Change | Change | None | Full | None | Change | None |
| 26-0164 | 26-0164 Santee Polymer v Edisto | Standard | Steno | Change | Read | Change | None | Full | Change | Change | None | Full | None | Change | None |
| 26-0164 | 26-0164 Santee Polymer v Edisto | Standard | Audio | Change | Read | Change | None | Full | Change | Change | None | Full | None | Change | None |
| 26-0164 | 26-0164 Santee Polymer v Edisto | Standard | Exhibits | Change | Read | Change | None | Full | Change | Change | None | Full | None | Change | None |
| 26-0164 | 26-0164 Santee Polymer v Edisto | Standard | Draft | Change | Read | Change | None | Full | Change | Change | None | Full | None | Change | None |
| 26-0164 | 26-0164 Santee Polymer v Edisto | Standard | Final | Change 2, Read 1 files | Read | Change 2, Read 1 files | Read | Change | Change | Change 2, Read 1 files | None | Full | None | Change 2, Read 1 files | None |
| 26-0164 | 26-0164 Santee Polymer v Edisto | Standard | Mirror copy (E:\\Mirror) | Read | None | Read | None | Read | Read | Read | None | Full | None | Read | None |
| 26-0238 | 26-0238 WCC claimant v Cayce Foundry | Standard | Job sheet | Change | Read | Change | Read | Full | Change | Change | Read | Full | Read | Change | None |
| 26-0238 | 26-0238 WCC claimant v Cayce Foundry | Standard | Steno | Change | Read | Change | None | Full | Change | Change | Change | Full | None | Change | None |
| 26-0238 | 26-0238 WCC claimant v Cayce Foundry | Standard | Audio | Change | Read | Change | None | Full | Change | Change | Change | Full | None | Change | None |
| 26-0238 | 26-0238 WCC claimant v Cayce Foundry | Standard | Exhibits | Change | Read | Change | None | Full | Change | Change | Change | Full | Read | Change | None |
| 26-0238 | 26-0238 WCC claimant v Cayce Foundry | Standard | Draft | Change | Read | Change | None | Full | Change | Change | Change | Full | None | Change | None |
| 26-0238 | 26-0238 WCC claimant v Cayce Foundry | Standard | Final | Change 2, Read 1 files | Read | Change 2, Read 1 files | Read | Change | Change | Change 2, Read 1 files | Read | Full | Read | Change 2, Read 1 files | None |
| 26-0238 | 26-0238 WCC claimant v Cayce Foundry | Standard | Video (E:\\Media) | Read | Read | Read | None | Read | Read | Read | None | Full | Change | Read | None |
| 26-0238 | 26-0238 WCC claimant v Cayce Foundry | Standard | Mirror copy (E:\\Mirror) | Read | None | Read | None | Read | Read | Read | None | Full | None | Read | None |
| 26-0239 | 26-0239 Newberry Opera Cafe v Main St Holdings | Standard | Job sheet | Change | Read | Change | Read | Full | Change | Change | None | Full | None | Change | None |
| 26-0239 | 26-0239 Newberry Opera Cafe v Main St Holdings | Standard | Steno | Change | Read | Change | None | Full | Change | Change | None | Full | None | Change | None |
| 26-0239 | 26-0239 Newberry Opera Cafe v Main St Holdings | Standard | Audio | Change | Read | Change | None | Full | Change | Change | None | Full | None | Change | None |
| 26-0239 | 26-0239 Newberry Opera Cafe v Main St Holdings | Standard | Exhibits | Change | Read | Change | None | Full | Change | Change | None | Full | None | Change | None |
| 26-0239 | 26-0239 Newberry Opera Cafe v Main St Holdings | Standard | Draft | Change | Read | Change | None | Full | Change | Change | None | Full | None | Change | None |
| 26-0239 | 26-0239 Newberry Opera Cafe v Main St Holdings | Standard | Final | Change 2, Read 1 files | Read | Change 2, Read 1 files | Read | Change | Change | Change 2, Read 1 files | None | Full | None | Change 2, Read 1 files | None |
| 26-0239 | 26-0239 Newberry Opera Cafe v Main St Holdings | Standard | Mirror copy (E:\\Mirror) | Read | None | Read | None | Read | Read | Read | None | Full | None | Read | None |
| 26-0240 | 26-0240 Camden Feed Store v Tri-County Ins | Standard | Job sheet | Change | Read | Change | Read | Full | Change | Change | None | Full | None | Change | None |
| 26-0240 | 26-0240 Camden Feed Store v Tri-County Ins | Standard | Steno | Change | Read | Change | None | Full | Change | Change | None | Full | None | Change | None |
| 26-0240 | 26-0240 Camden Feed Store v Tri-County Ins | Standard | Audio | Change | Read | Change | None | Full | Change | Change | None | Full | None | Change | None |
| 26-0240 | 26-0240 Camden Feed Store v Tri-County Ins | Standard | Exhibits | Change | Read | Change | None | Full | Change | Change | None | Full | None | Change | None |
| 26-0240 | 26-0240 Camden Feed Store v Tri-County Ins | Standard | Draft | Change | Read | Change | None | Full | Change | Change | None | Full | None | Change | None |
| 26-0240 | 26-0240 Camden Feed Store v Tri-County Ins | Standard | Final | Change 2, Read 1 files | Read | Change 2, Read 1 files | Read | Change | Change | Change 2, Read 1 files | None | Full | None | Change 2, Read 1 files | None |
| 26-0240 | 26-0240 Camden Feed Store v Tri-County Ins | Standard | Mirror copy (E:\\Mirror) | Read | None | Read | None | Read | Read | Read | None | Full | None | Read | None |
| 26-0241 | 26-0241 Pee Dee Grain v Marlboro Elevator | Standard | Job sheet | Change | Read | Change | Read | Full | Change | Change | Read | Full | None | Change | None |
| 26-0241 | 26-0241 Pee Dee Grain v Marlboro Elevator | Standard | Steno | Change | Read | Change | None | Full | Change | Change | Change | Full | None | Change | None |
| 26-0241 | 26-0241 Pee Dee Grain v Marlboro Elevator | Standard | Audio | Change | Read | Change | None | Full | Change | Change | Change | Full | None | Change | None |
| 26-0241 | 26-0241 Pee Dee Grain v Marlboro Elevator | Standard | Exhibits | Change | Read | Change | None | Full | Change | Change | Change | Full | None | Change | None |
| 26-0241 | 26-0241 Pee Dee Grain v Marlboro Elevator | Standard | Draft | Change | Read | Change | None | Full | Change | Change | Change | Full | None | Change | None |
| 26-0241 | 26-0241 Pee Dee Grain v Marlboro Elevator | Standard | Final | Change 2, Read 1 files | Read | Change 2, Read 1 files | Read | Change | Change | Change 2, Read 1 files | Read | Full | None | Change 2, Read 1 files | None |
| 26-0241 | 26-0241 Pee Dee Grain v Marlboro Elevator | Standard | Mirror copy (E:\\Mirror) | Read | None | Read | None | Read | Read | Read | None | Full | None | Read | None |
| 26-0242 | 26-0242 WCC claimant v Two Notch Logistics | Standard | Job sheet | Change | Read | Change | Read | Full | Change | Change | Read | Full | None | Change | None |
| 26-0242 | 26-0242 WCC claimant v Two Notch Logistics | Standard | Steno | Change | Read | Change | None | Full | Change | Change | Change | Full | None | Change | None |
| 26-0242 | 26-0242 WCC claimant v Two Notch Logistics | Standard | Audio | Change | Read | Change | None | Full | Change | Change | Change | Full | None | Change | None |
| 26-0242 | 26-0242 WCC claimant v Two Notch Logistics | Standard | Exhibits | Change | Read | Change | None | Full | Change | Change | Change | Full | None | Change | None |
| 26-0242 | 26-0242 WCC claimant v Two Notch Logistics | Standard | Draft | Change | Read | Change | None | Full | Change | Change | Change | Full | None | Change | None |
| 26-0242 | 26-0242 WCC claimant v Two Notch Logistics | Standard | Final | Change 2, Read 1 files | Read | Change 2, Read 1 files | Read | Change | Change | Change 2, Read 1 files | Read | Full | None | Change 2, Read 1 files | None |
| 26-0242 | 26-0242 WCC claimant v Two Notch Logistics | Standard | Mirror copy (E:\\Mirror) | Read | None | Read | None | Read | Read | Read | None | Full | None | Read | None |
| 26-0244 | 26-0244 Sumter Textile v Pinewood Dye Works | Standard | Job sheet | Change | Read | Change | Read | Full | Change | Change | None | Full | None | Change | None |
| 26-0244 | 26-0244 Sumter Textile v Pinewood Dye Works | Standard | Steno | Change | Read | Change | None | Full | Change | Change | None | Full | None | Change | None |
| 26-0244 | 26-0244 Sumter Textile v Pinewood Dye Works | Standard | Audio | Change | Read | Change | None | Full | Change | Change | None | Full | None | Change | None |
| 26-0244 | 26-0244 Sumter Textile v Pinewood Dye Works | Standard | Exhibits | Change | Read | Change | None | Full | Change | Change | None | Full | None | Change | None |
| 26-0244 | 26-0244 Sumter Textile v Pinewood Dye Works | Standard | Draft | Change | Read | Change | None | Full | Change | Change | None | Full | None | Change | None |
| 26-0244 | 26-0244 Sumter Textile v Pinewood Dye Works | Standard | Final | Change 2, Read 1 files | Read | Change 2, Read 1 files | Read | Change | Change | Change 2, Read 1 files | None | Full | None | Change 2, Read 1 files | None |
| 26-0244 | 26-0244 Sumter Textile v Pinewood Dye Works | Standard | Mirror copy (E:\\Mirror) | Read | None | Read | None | Read | Read | Read | None | Full | None | Read | None |

… (429 more rows and more columns in the original file)

**Sheet: Assignments**

| Job | Folder | Case no. | Rules | Reporter<br>(register) | Scopist<br>(register) | Video<br>(register) | Delivered | Freelancers' last day | Reporter<br>after | Scopist<br>after | Video<br>after | Why it differs from the register |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 26-0131 | 26-0131 Saluda Crossing v Broadleaf | 2025-CP-40-02219 | Held | F. Kealoha | F. Sandoval | B. Munoz | 2026-05-20 | 2026-06-19 | F. Kealoha | nobody | B. Munoz | F. Sandoval: more than 30 days since delivery. IAS-1 5.2. Hold Notice 2026-02: read-only for everyone. |
| 26-0164 | 26-0164 Santee Polymer v Edisto | 3:26-cv-01847 | Standard | F. Kealoha | J. Hall |   | 2026-07-01 |   | nobody | as production manager |   | F. Kealoha: open conflict in this case (disclosed 9/8/2026, not reviewed). IAS-1 s.7. |
| 26-0238 | 26-0238 WCC claimant v Cayce Foundry | WCC 2511846 | Standard | F. Kealoha | F. Sandoval | B. Munoz | 2026-10-16 | 2026-11-15 | F. Kealoha | nobody | B. Munoz | F. Sandoval: more than 30 days since delivery. IAS-1 5.2. |
| 26-0239 | 26-0239 Newberry Opera Cafe v Main St Holdings | 2026-CP-36-00127 | Standard | A. Little | F. Sandoval |   | 2026-10-16 | 2026-11-15 | nobody | nobody |   | A. Little and F. Sandoval: more than 30 days since delivery. IAS-1 5.2. |
| 26-0240 | 26-0240 Camden Feed Store v Tri-County Ins | 2025-CP-28-00918 | Standard | A. Little | J. Hall |   | 2026-10-16 | 2026-11-15 | nobody | as production manager |   | A. Little: more than 30 days since delivery. IAS-1 5.2. |
| 26-0241 | 26-0241 Pee Dee Grain v Marlboro Elevator | 4:25-cv-02761 | Standard | F. Kealoha |   |   | 2026-10-19 |   | F. Kealoha |   |   |   |
| 26-0242 | 26-0242 WCC claimant v Two Notch Logistics | WCC 2602215 | Standard | F. Kealoha | F. Sandoval |   | 2026-10-19 | 2026-11-18 | F. Kealoha | nobody |   | F. Sandoval: more than 30 days since delivery. IAS-1 5.2. |
| 26-0244 | 26-0244 Sumter Textile v Pinewood Dye Works | 3:25-cv-04415 | Standard | A. Little | F. Sandoval |   | 2026-10-19 | 2026-11-18 | nobody | nobody |   | A. Little and F. Sandoval: more than 30 days since delivery. IAS-1 5.2. |
| 26-0245 | 26-0245 Blythewood Equine v Carolina Feed | 2026-CP-40-01172 | Standard | F. Kealoha | F. Sandoval |   | 2026-10-22 | 2026-11-21 | F. Kealoha | nobody |   | F. Sandoval: more than 30 days since delivery. IAS-1 5.2. |
| 26-0246 | 26-0246 Lake Murray Marina v Dreher Docks | 2025-CP-36-00341 | Standard | C. Morris | J. Hall |   | 2026-10-21 |   | C. Morris | as production manager |   |   |
| 26-0247 | 26-0247 Broadleaf Paving corp rep | 2025-CP-40-02219 | Held | A. Little | F. Sandoval | B. Munoz | 2026-10-16 | 2026-11-15 | nobody | nobody | B. Munoz | A. Little and F. Sandoval: more than 30 days since delivery. IAS-1 5.2. Hold Notice 2026-02: read-only for everyone. |
| 26-0248 | 26-0248 Midlands Cold Chain v Sandhill Produce | 3:26-cv-00492 | Standard | F. Kealoha | J. Hall | B. Munoz | 2026-10-26 |   | F. Kealoha | as production manager | B. Munoz |   |
| 26-0249 | 26-0249 Batesburg Lumber v Ridge Rail Spur | 2026-CP-32-01440 | Standard | F. Kealoha | J. Hall | B. Munoz | 2026-10-27 |   | F. Kealoha | as production manager | B. Munoz |   |
| 26-0250 | 26-0250 Orangeburg Hospitality v Regent Signs | 5:26-cv-00837 | Standard | C. Morris | F. Sandoval |   | 2026-10-27 | 2026-11-26 | C. Morris | nobody |   | F. Sandoval: more than 30 days since delivery. IAS-1 5.2. |
| 26-0252 | 26-0252 Congaree Freight v Lexington Cold Storage | 2025-CP-32-03117 | Standard | C. Morris | J. Hall | B. Munoz | 2026-10-28 |   | C. Morris | as production manager | B. Munoz |   |
| 26-0253 | 26-0253 Edisto Coatings 30b6 | 3:26-cv-01847 | Standard | A. Little | F. Sandoval | B. Munoz | 2026-10-30 | 2026-11-29 | nobody | nobody | B. Munoz | A. Little and F. Sandoval: more than 30 days since delivery. IAS-1 5.2. |
| 26-0254 | 26-0254 Elmwood Title v Five Points Realty | 2026-CP-40-02008 | Standard | A. Little | J. Hall |   | 2026-11-02 | 2026-12-02 | nobody | as production manager |   | A. Little: more than 30 days since delivery. IAS-1 5.2. |
| 26-0255 | 26-0255 Kershaw Ambulance v Wateree Motors | 2025-CP-28-00763 | Standard | C. Morris | F. Sandoval | B. Munoz | 2026-10-30 | 2026-11-29 | C. Morris | nobody | B. Munoz | F. Sandoval: more than 30 days since delivery. IAS-1 5.2. |
| 26-0256 | 26-0256 WCC claimant v Gaston Poultry | WCC 2514072 | Standard | F. Kealoha |   |   | 2026-11-03 |   | F. Kealoha |   |   |   |
| 26-0257 | 26-0257 Millwood Partners v Forest Acres Devel | 2025-CP-40-05526 | Standard | F. Kealoha | J. Hall | B. Munoz | 2026-11-03 |   | F. Kealoha | as production manager | B. Munoz |   |
| 26-0258 | 26-0258 Santee Regional Water v Wando Pump | 5:25-cv-03308 | Standard | F. Kealoha | F. Sandoval | B. Munoz | 2026-11-04 | 2026-12-04 | F. Kealoha | nobody | B. Munoz | F. Sandoval: more than 30 days since delivery. IAS-1 5.2. |
| 26-0259 | 26-0259 Richland Surgical v Medcor Billing | 2026-CP-40-03391 | Standard | F. Kealoha | J. Hall | B. Munoz | 2026-11-06 |   | F. Kealoha | as production manager | B. Munoz |   |
| 26-0261 | 26-0261 WCC claimant v Two Notch Logistics | WCC 2602215 | Standard | A. Little | F. Sandoval | B. Munoz | 2026-11-10 | 2026-12-10 | nobody | nobody | B. Munoz | A. Little and F. Sandoval: more than 30 days since delivery. IAS-1 5.2. |
| 26-0262 | 26-0262 Batesburg Lumber v Ridge Rail Spur | 2026-CP-32-01440 | Standard | F. Kealoha |   | B. Munoz | 2026-11-11 |   | F. Kealoha |   | B. Munoz |   |
| 26-0263 | 26-0263 Midlands Cold Chain v Sandhill Produce | 3:26-cv-00492 | Standard | F. Kealoha |   |   | 2026-11-11 |   | F. Kealoha |   |   |   |
| 26-0264 | 26-0264 Millwood Partners v Forest Acres Devel | 2025-CP-40-05526 | Standard | A. Little | J. Hall |   | 2026-11-10 | 2026-12-10 | nobody | as production manager |   | A. Little: more than 30 days since delivery. IAS-1 5.2. |
| 26-0265 | 26-0265 Sumter Textile v Pinewood Dye Works | 3:25-cv-04415 | Standard | F. Kealoha | J. Hall | B. Munoz | 2026-11-09 |   | F. Kealoha | as production manager | B. Munoz |   |
| 26-0266 | 26-0266 WCC claimant v Cayce Foundry | WCC 2511846 | Standard | F. Kealoha | F. Sandoval |   | 2026-11-20 | 2026-12-20 | F. Kealoha | F. Sandoval |   |   |
| 26-0267 | 26-0267 Palmetto Crane v Bluff Road Steel | 3:26-cv-01105 | Standard | C. Morris | F. Sandoval | B. Munoz | 2026-11-20 | 2026-12-20 | C. Morris | F. Sandoval | B. Munoz |   |
| 26-0268 | 26-0268 Elmwood Title v Five Points Realty | 2026-CP-40-02008 | Standard | C. Morris | F. Sandoval |   | 2026-11-20 | 2026-12-20 | C. Morris | F. Sandoval |   |   |
| 26-0269 | 26-0269 Blythewood Equine v Carolina Feed | 2026-CP-40-01172 | Standard | A. Little |   |   | 2026-11-20 | 2026-12-20 | A. Little |   |   |   |
| 26-0270 | 26-0270 Newberry Opera Cafe v Main St Holdings | 2026-CP-36-00127 | Standard | C. Morris | F. Sandoval | B. Munoz | 2026-11-20 | 2026-12-20 | C. Morris | F. Sandoval | B. Munoz |   |
| 26-0272 | 26-0272 WCC claimant v Gaston Poultry | WCC 2514072 | Standard | A. Little | J. Hall |   | 2026-11-20 | 2026-12-20 | A. Little | as production manager |   |   |
| 26-0273 | 26-0273 Orangeburg Hospitality v Regent Signs | 5:26-cv-00837 | Standard | A. Little |   |   | 2026-11-23 | 2026-12-23 | A. Little |   |   |   |
| 26-0274 | 26-0274 Wateree Resin subpoena | 3:26-cv-01847 | AEO | A. Little | F. Sandoval | B. Munoz | 2026-11-24 | 2026-12-24 | A. Little | nobody | B. Munoz | F. Sandoval: Exhibit A not returned; a third person beyond the two the Order allows (para. 7(c)). |
| 26-0275 | 26-0275 Lake Murray Marina v Dreher Docks | 2025-CP-36-00341 | Standard | A. Little | F. Sandoval |   | 2026-11-25 | 2026-12-25 | A. Little | F. Sandoval |   |   |
| 26-0276 | 26-0276 Pee Dee Grain v Marlboro Elevator | 4:25-cv-02761 | Standard | F. Kealoha |   |   | 2026-11-30 |   | F. Kealoha |   |   |   |
| 26-0277 | 26-0277 Richland Surgical v Medcor Billing | 2026-CP-40-03391 | Standard | A. Little | F. Sandoval |   | 2026-11-25 | 2026-12-25 | A. Little | F. Sandoval |   |   |
| 26-0278 | 26-0278 Twelve Mile Roofing v Irmo Plaza | 2026-CP-32-00914 | Standard | C. Morris | F. Sandoval | B. Munoz | 2026-11-30 | 2026-12-30 | C. Morris | F. Sandoval | B. Munoz |   |
| 26-0279 | 26-0279 Kershaw Ambulance v Wateree Motors | 2025-CP-28-00763 | Standard | F. Kealoha |   | B. Munoz | 2026-12-01 |   | F. Kealoha |   | B. Munoz |   |
| 26-0280 | 26-0280 Santee Regional Water v Wando Pump | 5:25-cv-03308 | Standard | C. Morris | J. Hall |   | 2026-12-01 |   | C. Morris | as production manager |   |   |
| 26-0281 | 26-0281 Elmwood Title v Five Points Realty | 2026-CP-40-02008 | Standard | A. Little | J. Hall | B. Munoz | 2026-11-30 | 2026-12-30 | A. Little | as production manager | B. Munoz |   |
| 26-0282 | 26-0282 Blythewood Equine v Carolina Feed | 2026-CP-40-01172 | Standard | C. Morris | J. Hall | B. Munoz | 2026-12-03 |   | C. Morris | as production manager | B. Munoz |   |
| 26-0284 | 26-0284 Sumter Textile v Pinewood Dye Works | 3:25-cv-04415 | Standard | F. Kealoha | F. Sandoval | B. Munoz | 2026-12-07 | 2027-01-06 | F. Kealoha | F. Sandoval | B. Munoz |   |
| 26-0285 | 26-0285 Palmetto Crane v Bluff Road Steel | 3:26-cv-01105 | Standard | F. Kealoha |   |   | 2026-12-04 |   | F. Kealoha |   |   |   |
| 26-0286 | 26-0286 Richland Surgical v Medcor Billing | 2026-CP-40-03391 | Standard | F. Kealoha | J. Hall |   | 2026-12-07 |   | F. Kealoha | as production manager |   |   |
| 26-0287 | 26-0287 Congaree Freight v Lexington Cold Storage | 2025-CP-32-03117 | Standard | C. Morris | F. Sandoval | B. Munoz | not yet | 30 days after delivery | C. Morris | F. Sandoval | B. Munoz |   |
| 26-0288 | 26-0288 Santee Regional Water v Wando Pump | 5:25-cv-03308 | Standard | A. Little | F. Sandoval |   | not yet | 30 days after delivery | A. Little | F. Sandoval |   |   |
| 26-0289 | 26-0289 Midlands Cold Chain v Sandhill Produce | 3:26-cv-00492 | Standard | F. Kealoha | J. Hall |   | 2026-12-11 |   | F. Kealoha | as production manager |   |   |
| 26-0290 | 26-0290 Batesburg Lumber v Ridge Rail Spur | 2026-CP-32-01440 | Standard | A. Little | J. Hall |   | not yet | 30 days after delivery | A. Little | as production manager |   |   |
| 26-0292 | 26-0292 Lake Murray Marina v Dreher Docks | 2025-CP-36-00341 | Standard | A. Little | J. Hall | B. Munoz | not yet | 30 days after delivery | A. Little | as production manager | B. Munoz |   |
| 26-0293 | 26-0293 Pee Dee Grain v Marlboro Elevator | 4:25-cv-02761 | Standard | F. Kealoha | J. Hall | B. Munoz | not yet |   | F. Kealoha | as production manager | B. Munoz |   |
| 26-0294 | 26-0294 Kershaw Ambulance v Wateree Motors | 2025-CP-28-00763 | Standard | C. Morris | F. Sandoval |   | not yet | 30 days after delivery | C. Morris | F. Sandoval |   |   |
| 26-0295 | 26-0295 WCC claimant v Two Notch Logistics | WCC 2602215 | Standard | F. Kealoha | F. Sandoval |   | not yet | 30 days after delivery | F. Kealoha | F. Sandoval |   |   |
| 26-0296 | 26-0296 Millwood Partners v Forest Acres Devel | 2025-CP-40-05526 | Standard | F. Kealoha | J. Hall | B. Munoz | not yet |   | F. Kealoha | as production manager | B. Munoz |   |
| 26-0297 | 26-0297 Orangeburg Hospitality v Regent Signs | 5:26-cv-00837 | Standard | A. Little | F. Sandoval |   | not yet | 30 days after delivery | A. Little | F. Sandoval |   |   |
| 26-0298 | 26-0298 Santee v Edisto Vol I | 3:26-cv-01847 | AEO | A. Little | F. Sandoval | B. Munoz | 2026-12-11 | 2027-01-10 | A. Little | nobody | B. Munoz | F. Sandoval: Exhibit A not returned; a third person beyond the two the Order allows (para. 7(c)). |
| 26-0299 | 26-0299 Santee v Edisto Vol II | 3:26-cv-01847 | AEO | A. Little | F. Sandoval | B. Munoz | not yet | 30 days after delivery | A. Little | nobody | B. Munoz | F. Sandoval: Exhibit A not returned; a third person beyond the two the Order allows (para. 7(c)). |
| 26-0300 | 26-0300 Newberry Opera Cafe v Main St Holdings | 2026-CP-36-00127 | Standard | C. Morris | J. Hall | B. Munoz | not yet |   | C. Morris | as production manager | B. Munoz |   |

… (6 more rows in the original file)

**Sheet: Other routes**

| Route | Today | After Thursday | How it is done |
|---|---|---|---|
| Data share (S:) | Everyone, full. Shows every folder name. | The seven people who use the server; not the conference room or Mr. Huang's everyday account. Each sees only what he or she can open. Files cannot be kept offline. | Script 2 |
| Scoping share (R:) | Everyone, full. A second way into all 2026 jobs. | Removed. Ms. Sandoval uses S:\\Jobs\\2026, which she already has. | Script 2 |
| Media share (V:) | Everyone, full, limited by folder permission to staff. | Mr. Munoz Change; Ms. Hall and Ms. Morris Read. Empty for the rest. | Script 2 |
| Mirror share | Every account, including the conference room, can read last night's copy of every job, AEO included. | Ms. Hall, read. | Closed by script 1; made permanent by script 2 |
| Previous Versions (64 shadow copies of D:) | Old copies keep old permissions. Every account can open 26-0274 in copies from 11/13 on, and 26-0298 steno and audio in the two 12/9 copies. | Not reachable from the network. All copies are kept because of the hold. No new ones are made until the hold is settled. | Script 1 stops deletion; script 2 closes the route and tests it |
| Files dragged between folders | Keep the permissions of the folder they came from. 92 of the 96 Word and ASCII files in Final can be changed by all staff today. | Put right automatically within five minutes. Ms. Hall works as before. | Script 3, every 5 minutes |
| Server administrators | Domain administrators and Mr. Munoz. He can open and change anything on the server. | Domain administrators only. Mr. Munoz signs in by Remote Desktop and runs the encoder as an ordinary user with Change on E:\\Media. | Script 2 |
| Administrators and AEO files | Can open them. | Cannot open them without first changing the permissions, and that is recorded. They cannot be shut out completely. | Script 2 |
| svc-backup | Reads everything through the Backup Operators right. | The same. Backups are encrypted, the firm holds the key, and they expire after 30 days (Order, para. 10). E:\\Mirror is not backed up. | No change. Ask the provider to suspend expiry for the hold |
| Client portal (internet) | Certified transcripts of 26-0274 (published 11/24) and 26-0298 (12/11) are in the Rutledge Gist folder. PortalSync never removes anything. | PortalSync cannot read any AEO job, so nothing more is published. The two files must be removed on the portal itself. | Script 2, and by hand on the portal |
| Remote Desktop on the server | n/a | Mr. Munoz can see job folder names in D:\\Data when signed in on the server itself. Name hiding works only over the network. He still cannot open what he is not assigned. | Known limit |

**Sheet: AEO exposure to date**

| Job | Where | Who could open it, besides Mr. Little, Mr. Munoz and Ms. Hall | From | Until |
|---|---|---|---|---|
| 26-0274 Wateree Resin (AEO since November 30) | D: job folder | Every account on the network: Ms. Morris, Ms. Dixon, Ms. Kealoha, Ms. Sandoval, Mr. Huang, conf-room, svc-portal, svc-backup, administrators. The certified PDF: staff and svc-portal only. | 11/12/2026, 5:15 PM | The change |
| 26-0274 | Video on E:\\Media | Ms. Morris, Ms. Dixon, Ms. Kealoha, Ms. Sandoval, administrators | 11/12/2026, 5:06 PM | The change |
| 26-0274 | Mirror share | Every account on the network, conference room included | 11/12/2026, 10:00 PM | Script 1 |
| 26-0274 | Previous Versions (shadow copies) | As for the job folder | 11/13/2026, 7:00 AM | The change |
| 26-0274 | Client portal | Holders of the Rutledge Gist portal sign-in; the portal vendor | 11/24/2026, 9:38 AM | Removal by hand |
| 26-0298 Vol. I | D: steno, audio, exhibits | Every account on the network | 12/8/2026, 5:14 PM | 12/9/2026, about 4:40 PM (Ms. Hall's change) |
| 26-0298 | D: job folder after Ms. Hall's change | Ms. Sandoval, administrators | 12/9/2026, about 4:40 PM | The change |
| 26-0298 | D: Final, certified PDF (missed by Ms. Hall's change) | Ms. Morris, Ms. Dixon, Ms. Kealoha, Ms. Sandoval, svc-portal | 12/11/2026, 10:40 AM | The change |
| 26-0298 | Video on E:\\Media | Ms. Morris, Ms. Dixon, Ms. Kealoha, Ms. Sandoval, administrators | 12/8/2026, 5:36 PM | The change |
| 26-0298 | Mirror share | Every account on the network, conference room included | 12/8/2026, 10:00 PM | Script 1 |
| 26-0298 | Previous Versions (shadow copies) | Steno, audio: every account, in the two copies of 12/9. Certified PDF: staff, in copies from 12/11 noon | 12/9/2026, 7:00 AM | The change |
| 26-0298 | Client portal | Holders of the Rutledge Gist portal sign-in; the portal vendor | 12/11/2026, 10:40 AM | Removal by hand |
| 26-0299 Vol. II | D: job folder | Ms. Sandoval, administrators | 12/9/2026, 5:53 PM | The change |
| 26-0299 | Video on E:\\Media | Ms. Morris, Ms. Dixon, Ms. Kealoha, Ms. Sandoval, administrators | 12/9/2026, 5:32 PM | The change |
| 26-0299 | Mirror share | Every account on the network, conference room included | 12/9/2026, 10:00 PM | Script 1 |
| 26-0306 Vol. III | D:, E: and mirror | Folder open to every account, but there is no testimony in it yet | n/a | The change |
| From the dates on the files, the permissions exported December 14, the task schedule, and PortalSync.log. "Every account" follows from the Domain Users and Users entries. Files were not being recorded as opened, so this shows who could open them, not who did. |   |   |   |   |

## Certification\_of\_Access\_Controls\_2026-12-18.docx

[Open the file](output/Certification_of_Access_Controls_2026-12-18.docx) · Word document, 39 KB

**IN THE UNITED STATES DISTRICT COURT**

**FOR THE DISTRICT OF SOUTH CAROLINA**

**COLUMBIA DIVISION**

[TABLE]

I, Carol Morris, am the Owner of Broad River Reporting & Video, LLC (the “Reporting Firm”). I make this certification under paragraph 9(d) of the Confidentiality Order entered September 14, 2026. *Where a printed statement would not be accurate as it stands, words have been added in italics. No printed words have been removed.*

1\. The AEO Material held by the Reporting Firm consists of the following: the transcript in every state of completion, stenographic notes, audio, video and exhibits of (a) the deposition of Wateree Resin Supply Co., November 12, 2026 (job 26-0274); (b) the deposition of Santee’s director of formulation, Volume I, December 8, 2026 (job 26-0298); and (c) Volume II, December 9, 2026 (job 26-0299). Volume III is set for December 22, 2026 (job 26-0306) and has not been taken. Its folders are restricted in the same way.

2\. The persons listed below are the only persons who have access, or who are able to obtain access, to the AEO Material, in any location and in any form*, except as stated below the table*.

| **Name**      | **Position**                | **Date Exhibit A signed** |
|---------------|-----------------------------|---------------------------|
| Austin Little | Court reporter (contractor) | November 10, 2026         |
| Brandon Munoz | Videographer                | November 10, 2026         |
| Jennifer Hall | Production manager          | December 7, 2026          |

> *Administrators. Miguel Huang, network support, holds the administrator account for the server. A second administrator account is kept for emergencies. As the permissions stand, neither can open AEO Material. An administrator could change the permissions and then open it, and that would be recorded. Mr. Huang has not signed Exhibit A.*
>
> *Backups and older versions. Encrypted backups are held by a cloud provider. The Reporting Firm holds the key (Order, paragraph 10). Older versions of the server’s files are being kept because of a duty to preserve evidence in another matter. Users cannot reach them over the network.*
>
> *Other devices. This certification covers the Reporting Firm’s server, its mirror and its backups. The Reporting Firm has not examined personal computers or removable media for copies.*

3\. Each person listed in paragraph 2 signed Exhibit A before receiving access to any AEO Material*, except Jennifer Hall. Ms. Hall had access to the Wateree Resin deposition from November 12, 2026. It was re-designated Attorneys’ Eyes Only on November 30, 2026, and she signed on December 7, 2026. She signed before Volumes I and II were taken*.

4\. No AEO Material has been placed on, or copied to, any client portal or other location reachable from the internet*, except two certified transcripts. A program on the server publishes certified transcripts to the client portal automatically. It published the Wateree Resin transcript on November 24, 2026, before the re-designation, and the Volume I transcript on December 11, 2026. Both went to the portal folder of Rutledge Gist LLP. Both were removed from the portal on December \_\_\_\_, 2026. The program no longer has access to AEO Material*.

5\. Before the restriction described in paragraph 2 took effect on December 17, 2026, the following other persons and accounts were able to open AEO Material:

> \(a\) Carol Morris, owner; Karen Dixon, office manager; Fatima Kealoha, staff reporter; and Folake Sandoval, freelance scopist. Ms. Kealoha disclosed on September 8, 2026 that her husband is employed by Edisto Coatings, LLC. She signed Exhibit A on December 9, 2026, but is excluded by paragraph 8 of the Order and no longer has access.
>
> \(b\) Miguel Huang, through his everyday account and his administrator account; and the emergency administrator account.
>
> \(c\) The conference room computer. It signs in automatically and is used by visiting counsel and witnesses.
>
> \(d\) The accounts that run the client portal program and the backup program.
>
> The Wateree Resin deposition could be opened by all of them from November 12, 2026, Volume I from December 8, and Volume II from December 9. A restriction placed on Volumes I and II on December 9 did not cover the certified transcript, the video, the nightly mirror or older versions.

6\. No person other than those listed in paragraph 2 has viewed or copied any AEO Material*, except as follows. Folake Sandoval worked on all three depositions as scopist, from November 14 to at least December 11, 2026, and had not returned a signed Exhibit A. Karen Dixon opens certified transcripts to prepare invoices, and has said that this includes the jobs in this action. The server copied AEO Material automatically to its mirror, older versions, backups and the client portal. The opening of files was not recorded before the date in paragraph 5, so the Reporting Firm cannot say whether any other person or account named there viewed or copied AEO Material. I have / have not \[strike one\] viewed AEO Material myself*.

7\. Access to the AEO Material is being recorded from the date stated in paragraph 5*, on the server and its mirror. Access to backups is not part of that record*.

I declare under penalty of perjury under the laws of the United States that the foregoing is true and correct. 28 U.S.C. § 1746.

Signed: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: December 18, 2026  
  
Name: Carol Morris Title: Owner

## Memo\_to\_C\_Morris\_2026-12-14.docx

[Open the file](output/Memo_to_C_Morris_2026-12-14.docx) · Word document, 39 KB

**MEMORANDUM**

**To:** Carol Morris **Date:** December 14, 2026  
**From:** Miguel Huang **Re:** Thursday’s file server change and the Santee certification

The change is ready for Thursday at 7:00 p.m. Three parts of your request cannot be carried out as written: Ms. Kealoha cannot be the standby reporter, you cannot have AEO access until you sign Exhibit A, and Ms. Ford’s certification is not true as she worded it. Two matters cannot wait for Thursday.

**This cannot wait for Thursday**

**1. Held evidence is being deleted. May I run script 1 today?** The 26-0131 room audio was written to on November 3 at 4:12 p.m., after your hold. My October restriction left Ms. Kealoha able to change that folder, Ms. Hall the Final folder, and Mr. Munoz the video. The server does not show who wrote to the audio, or what changed. The only earlier versions we have are in seven shadow copies. The server deletes its oldest copy every weekday at 7:00 a.m. and noon, and the last of the seven goes at noon on Thursday. Script 1 stops that and deletes nothing. It also makes both held jobs read-only, closes the nightly mirror to all but Ms. Hall, and shuts the conference room computer out of the server.

Some held material is already gone: every shadow copy from before noon on October 29, and every backup more than 30 days old. Job 26-0247 is in the same case and was never restricted, though its files show no change since the hold. I will ask the backup provider to suspend deletion. Please tell the firm’s counsel today. No one should try to repair the audio.

**2. Ms. Ford is owed a written notice, before the certification.** The Order (para. 11) allows three business days after we learn that AEO material was open to someone not entitled to it. Counting from this morning, that is Thursday. Ms. Hall’s e-mail of Friday already mentions Ms. Sandoval’s missing Exhibit A, so I would send it by **Wednesday, December 16**. Every account could open this material, including the conference room computer that visiting counsel and witnesses use. Two AEO transcripts, 26-0274 and Vol. I, are also on the client portal, in the folder of Ms. Ford’s own firm. I will remove them as soon as you agree. Paragraph 5 of the certification and the “AEO exposure to date” sheet have the facts for the notice. Counsel should see it first.

Ms. Hall’s own change last Wednesday did not finish 26-0298 and 26-0299. It missed the certified transcript, the video, the nightly mirror and the older versions. Job 26-0274 was never restricted, and the register still calls it CONFIDENTIAL although it was re-designated AEO on November 30. **I recommend closing all four AEO jobs today** to everyone but Mr. Little, Mr. Munoz and Ms. Hall. Script 1 has a switch for it. It takes Ms. Sandoval off Vol. II at once (item 5).

**What I need you to decide, by Wednesday**

| **Question**                                                                                                                                                                                                                                                                   | **What I recommend**                                                                                                                                                         | **If I do not hear**                                                            |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------|
| **3. Who reports Vol. III on December 22?** Ms. Kealoha’s husband works for Edisto. The Order (para. 8) excludes her, and signing Exhibit A does not cure that. Our standard also closes all six jobs in the case to her. Her September 8 disclosure still awaits your review. | You take it, once you have signed Exhibit A. Ms. Hall says you are free. Otherwise, engage an outside reporter who signs first.                                              | No reporter has access to 26-0306.                                              |
| **4. Your own access.** The log has no Exhibit A from you in this case. You and Ms. Hall would fill the two places the Order allows beyond the reporter and videographer (para. 7(c)).                                                                                         | Sign by Wednesday and give me the date. I will add you on Thursday and to the certification.                                                                                 | You have no access to the four AEO jobs.                                        |
| **5. Who scopes Vol. II, due December 21?** Ms. Sandoval is in it now. She has not returned Exhibit A and would be a third person.                                                                                                                                             | Take her off today and have Ms. Hall, who has signed, scope it. If you want Ms. Sandoval, ask Ms. Ford now for written agreement under para. 7(e). She must also sign first. | She is removed on Thursday.                                                     |
| **6. Scopists and Word (IAS-1, 5.4).** Word saves by replacing the file. A scopist who cannot delete or replace a draft will, I expect, be unable to save it.                                                                                                                  | Allow it on undelivered jobs only: six jobs, all Ms. Sandoval’s. The nightly mirror and backup protect the drafts.                                                           | I allow it, so that she can work on Friday. One switch restores 5.4 as written. |
| **7. My administrator account.** I cannot be shut out completely. I will not be able to open AEO files without changing permissions, which is recorded.                                                                                                                        | Let me sign Exhibit A, and ask Ms. Ford for her agreement under para. 7(e).                                                                                                  | The certification discloses it as it stands.                                    |

**The certification**

Statements 2, 3, 4 and 6 are not true as printed. I kept Ms. Ford’s wording and added the exceptions in italics. It is signed under penalty of perjury, so counsel should read it first. You must complete the two highlighted places: the date the transcripts came off the portal, and whether you have viewed AEO material yourself. It also assumes that no one’s computer has been checked for copies. I suggest asking Ms. Sandoval, Ms. Dixon and Ms. Kealoha in writing. **Please do not sign until I confirm on Friday morning that the change passed its checks.** If items 3 to 5 change who has access, I will correct it first.

**What people will notice on Friday**

- **Everyone** signs out on Thursday by 7:00 p.m. and signs in fresh on Friday. “Previous Versions” is off until the hold is settled. Ms. Hall can restore last night’s copy from the mirror.

- **Ms. Dixon** cannot open the AEO jobs. Vol. I is on this week’s invoice run, so Ms. Hall must give her the page count.

- **Ms. Hall** drags files exactly as now. A moved file may take up to five minutes to open for others. AEO files should go straight into the job, not through Intake. She delivers Vol. II by encrypted drive, as Ms. Ford asks.

- **Ms. Sandoval** uses S: in place of R:. **Mr. Munoz** keeps his sign-in and encoder but is no longer an administrator. He should not start a batch on Thursday evening.

- **Mr. Little** loses eight jobs delivered more than 30 days ago. His access to 26-0274 ends after December 24.

**Not yet proven.** I checked the new rules against every file in this morning’s exports, but the scripts have not been run on the server. Thursday begins with a preview and ends with automatic checks and hand tests. If one fails and I cannot clear it that night, I will tell you before you sign anything.
