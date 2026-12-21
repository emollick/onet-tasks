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
        $sys = New-ScheduledTaskPrincipal -UserId 'SYSTEM' -LogonType ServiceAccount -RunLevel Highest
        $set = New-ScheduledTaskSettingsSet -MultipleInstances IgnoreNew -ExecutionTimeLimit (New-TimeSpan -Hours 1) -StartWhenAvailable
        $cmd = "-NoProfile -NonInteractive -ExecutionPolicy Bypass -File `"$Work\3_Access-Upkeep.ps1`" -Mode "
        $every5 = New-ScheduledTaskTrigger -Once -At $Today -RepetitionInterval (New-TimeSpan -Minutes 5) -RepetitionDuration (New-TimeSpan -Days 3650)
        Register-ScheduledTask -TaskName 'BRR access - moved files' -Principal $sys -Settings $set -Trigger $every5 -Action (New-ScheduledTaskAction -Execute 'powershell.exe' -Argument ($cmd + 'Repair')) -Force | Out-Null
        Register-ScheduledTask -TaskName 'BRR access - daily' -Principal $sys -Settings $set -Trigger (New-ScheduledTaskTrigger -Daily -At '12:10 AM') -Action (New-ScheduledTaskAction -Execute 'powershell.exe' -Argument ($cmd + 'Daily')) -Force | Out-Null
    }
}
finally {
    if (-not $Only) {
        Say 'starting PortalSync and the mirror again'
        Start-Service PortalSync -ErrorAction Continue
        Enable-ScheduledTask -TaskName 'Jobs mirror' -TaskPath (Get-ScheduledTask -TaskName 'Jobs mirror').TaskPath | Out-Null
    }
    Stop-Transcript | Out-Null
}
Test-Result

if (-not $Only) {
    Write-Host @'

HAND TESTS BEFORE YOU LEAVE   (ask one person from each role to sign in by VPN, or use Properties > Security > Advanced > Effective Access)
  1. Drag a test file from Intake to a job's Draft, then to Final. Within five minutes Ms. Dixon must be able to open it in
     Final. C:\BRR-Access\upkeep-yyyyMM.log shows the repair. Delete the test file.
  2. Ms. Sandoval, from S:\Jobs\2026 (R: is gone): open a draft in 26-0288 in Word, save, close. 26-0274, 26-0298 and
     26-0299 must not be listed.
  3. Mr. Munoz: Remote Desktop to BRR-FS01, run the encoder on one file in E:\Media\2026.
  4. Ms. Dixon: open a certified PDF in Final for 26-0289. The Santee AEO jobs must not be listed.
  5. Conference room PC: S:, V: and \\BRR-FS01\Mirror must all refuse.
  6. Open one 26-0298 file as Ms. Hall, then find event 4663 in the Security log. That is the record Ms. Ford asked for.
  7. PortalSync.log: no upload and no error loop on the closed jobs.
FRIDAY MORNING
  Everyone signs out on Thursday and signs in fresh on Friday. New group membership is only read at sign-in.
  Check the 10:00 PM mirror log and the 11:00 PM backup result (svc-backup relies on its Backup Operators right).
'@
}
