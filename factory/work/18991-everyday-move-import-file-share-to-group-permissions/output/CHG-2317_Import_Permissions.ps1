#Requires -Version 5.1
#Requires -RunAsAdministrator
#Requires -Modules ActiveDirectory
<#
.SYNOPSIS
    CHG-2317 - moves \\PHL-FS02\Import to group-based permissions (IT-STD-014 v3).

.DESCRIPTION
    Built from Rosemary Jensen's access sheet of June 15, 2026. All the data is in the
    tables below; the script reads no other file.

    Order of work:
      1. Checks every account, existing group, OU and folder. Stops if one is missing.
      2. Saves the current permissions on the whole share.
      3. Creates 7 role groups and 29 folder groups, and fills them.
      4. Sets permissions on the 16 folders on the sheet, then on the share root.
      5. Clears hand-added entries further down.
      6. Reads everything back and reports anything that is not as planned.

    Not touched: share-level permissions, access-based enumeration, file owners, the
    auditing settings, and the old groups Import Users, Import Supervisors and ISF Team.

.EXAMPLE
    .\CHG-2317_Import_Permissions.ps1 -WhatIf
    Dry run. Does every check and lists every change. Writes only its own log.

.EXAMPLE
    .\CHG-2317_Import_Permissions.ps1
    The real run. Stop the ABI software first; see NOTES.

.NOTES
    Run on PHL-FS02, in an elevated Windows PowerShell 5.1 prompt, as a Domain Admins
    account. If Windows blocks the file because it came by email, run Unblock-File on it.

    STOP THE ABI SOFTWARE BEFORE THE REAL RUN. Step 4 replaces svc-abi's own entries on 01
    and 03 with group membership, and a program that is already signed in does not pick up
    new groups. Its saves could fail from then on. Start it again when the run has finished,
    or when it has been undone, and test a save into 01 and 03. It can stay on for a dry run.

    A DRY RUN DOES NOT TEST EVERYTHING. It does the checks and reads every file, but it does
    not create or fill groups, or save, set, clear or restore permissions. To try the
    permission steps first, run these lines one at a time on FS02, after the dry run. They
    use a scratch folder and the same commands as the script:
        New-Item -ItemType Directory 'D:\PermTest\Import\Sub\Deeper'
        icacls 'D:\PermTest\Import\Sub\Deeper' /grant 'HIF\Domain Users:(OI)(CI)R'
        icacls 'D:\PermTest\Import' /t
        icacls 'D:\PermTest\Import' /save 'C:\ITLogs\CHG-2317\scratch-acl.txt' /t /c /q
        $acl = New-Object System.Security.AccessControl.DirectorySecurity
        $acl.SetAccessRuleProtection($true, $false)
        $rule = 'BUILTIN\Administrators', 'FullControl', 'ContainerInherit, ObjectInherit', 'None', 'Allow'
        $acl.AddAccessRule((New-Object System.Security.AccessControl.FileSystemAccessRule $rule))
        (Get-Item 'D:\PermTest\Import\Sub').SetAccessControl($acl)
        icacls 'D:\PermTest\Import\Sub\Deeper' /reset /q
        icacls 'D:\PermTest\Import' /t
        icacls 'D:\PermTest' /restore 'C:\ITLogs\CHG-2317\scratch-acl.txt' /c
        icacls 'D:\PermTest\Import' /t
    The second listing should show only Administrators on Sub and Deeper. The third should
    match the first. Then delete D:\PermTest.

    Log and saved permissions: C:\ITLogs\CHG-2317\

    TO UNDO the folder permissions, use the OLDEST saved file, and note that the target is
    D:\Shares, one level above the share:
        icacls D:\Shares /restore "C:\ITLogs\CHG-2317\Import-ACL-before-<time>.txt" /c
    The new groups can stay; they do nothing once they are off the folders.

    The script only adds group members, never removes them. Run it again to finish or
    repair this change, not months later: it would put back anyone removed since.
#>
[CmdletBinding(SupportsShouldProcess = $true)]
param()

$ErrorActionPreference = 'Stop'

# ---------------------------------------------------------------------------
# Settings
# ---------------------------------------------------------------------------
$Change    = 'CHG-2317'
$Server    = 'PHL-FS02'
$DC        = 'PHL-DC01'
$ShareRoot = 'D:\Shares\Import'
$ShareUnc  = '\\PHL-FS02\Import'
$RoleOU    = 'OU=Roles,OU=Groups,DC=hif,DC=local'
$FolderOU  = 'OU=File Access,OU=Groups,DC=hif,DC=local'
$LogDir    = "C:\ITLogs\$Change"

# ---------------------------------------------------------------------------
# Tables
# ---------------------------------------------------------------------------

# New role groups (global security).
$RoleGroups = @'
Group|Description
GG-Import-Manager|Import Manager
GG-Import-TeamLeads|Import team leads
GG-Import-EntryWriters|Import entry writers
GG-Import-ISFClerks|Import ISF clerks
GG-Import-Classification|Import classification specialists
GG-Import-PostEntry|Import post-entry analysts
GG-Import-Temps|Import temporary clerks (agency)
'@ | ConvertFrom-Csv -Delimiter '|'

# Who goes in them. Name is the AD display name and is checked against the account.
# Thuy Nguyen is tnguyen2. The account tnguyen is Tina Nguyen in Export.
$RoleMembers = @'
Group|Account|Name
GG-Import-Manager|rjensen|Rosemary Jensen
GG-Import-TeamLeads|mdrummond|Melissa Drummond
GG-Import-TeamLeads|acarfagno|Anthony Carfagno
GG-Import-TeamLeads|tnguyen2|Thuy Nguyen
GG-Import-EntryWriters|kbrennan|Kathleen Brennan
GG-Import-EntryWriters|mwhitfield|Marcus Whitfield
GG-Import-EntryWriters|praman|Priya Raman
GG-Import-EntryWriters|jdisanto|Joseph DiSanto
GG-Import-EntryWriters|asimmons|Aaliyah Simmons
GG-Import-EntryWriters|dkowalczyk|Daniel Kowalczyk
GG-Import-EntryWriters|gokafor|Grace Okafor
GG-Import-EntryWriters|lbetancourt|Luis Betancourt
GG-Import-EntryWriters|ogallagher|Owen Gallagher
GG-Import-ISFClerks|tholloway|Tiffany Holloway
GG-Import-ISFClerks|bmcglinchey|Brian McGlinchey
GG-Import-ISFClerks|sjpark|Soo-Jin Park
GG-Import-ISFClerks|crosado|Carmen Rosado
GG-Import-Classification|hfeldman|Howard Feldman
GG-Import-Classification|npetrenko|Natalia Petrenko
GG-Import-PostEntry|edougherty|Eileen Dougherty
GG-Import-PostEntry|abaptiste|Andre Baptiste
GG-Import-Temps|jpruitt|Jordan Pruitt
GG-Import-Temps|kstokes|Kayla Stokes
'@ | ConvertFrom-Csv -Delimiter '|'

# Groups that are already in AD and are used here. Their members are not changed.
$ExistingGroups = @(
    'GG-Compliance-Staff'
    'GG-Accounting-Staff'
    'GG-ClientServices-Staff'
    'GG-HR-Staff'
    'GG-Trucking-Dispatch'
    'Domain Users'
)

# Folders that get their own permissions. Order matters: subfolders first, so a
# restricted subfolder is closed before its parent changes.
$Folders = @'
Path|Inheritance
05 Duty Statements\ACH Authorizations|Off
04 Client POA and Contracts\Rate Agreements|Off
08 Team Admin\Reviews|Off
01 Entry Files\Delivery Orders|On
01 Entry Files|Off
02 Classification|Off
03 ISF Filings|Off
04 Client POA and Contracts|Off
05 Duty Statements|Off
06 Post-Entry and Protests|Off
07 Rates and Quotes|Off
08 Team Admin|Off
09 CBP Audits|Off
10 Scans Inbox|Off
11 Templates|Off
12 Archive 2019-2021|Off
'@ | ConvertFrom-Csv -Delimiter '|'

# New folder groups (domain local security) and the role groups that go in them.
# Delivery Orders inherits from 01 Entry Files, so its group holds only the people who
# need more there than they have on 01.
# Templates is for the whole company, warehouse and drivers included, so Domain Users
# goes into its RO group.
$FolderGroups = @'
Group|Folder|Level|Members
DL-FS02-Import-EntryFiles-RW|01 Entry Files|RW|GG-Import-Manager;GG-Import-TeamLeads;GG-Import-EntryWriters
DL-FS02-Import-EntryFiles-RO|01 Entry Files|RO|GG-Import-ISFClerks;GG-Import-Classification;GG-Import-PostEntry;GG-Import-Temps;GG-Compliance-Staff;GG-Accounting-Staff
DL-FS02-Import-DeliveryOrders-RW|01 Entry Files\Delivery Orders|RW|GG-Import-ISFClerks;GG-Import-Temps;GG-Trucking-Dispatch
DL-FS02-Import-Classification-RW|02 Classification|RW|GG-Import-Manager;GG-Import-Classification;GG-Compliance-Staff
DL-FS02-Import-Classification-RO|02 Classification|RO|GG-Import-TeamLeads;GG-Import-EntryWriters;GG-Import-ISFClerks;GG-Import-PostEntry
DL-FS02-Import-ISFFilings-RW|03 ISF Filings|RW|GG-Import-Manager;GG-Import-TeamLeads;GG-Import-ISFClerks;GG-Import-Temps
DL-FS02-Import-ISFFilings-RO|03 ISF Filings|RO|GG-Import-EntryWriters;GG-Import-PostEntry;GG-Compliance-Staff
DL-FS02-Import-ClientPOAandContracts-RW|04 Client POA and Contracts|RW|GG-Import-Manager;GG-Compliance-Staff
DL-FS02-Import-ClientPOAandContracts-RO|04 Client POA and Contracts|RO|GG-Import-TeamLeads;GG-Import-EntryWriters;GG-Import-PostEntry;GG-Accounting-Staff;GG-ClientServices-Staff
DL-FS02-Import-RateAgreements-RW|04 Client POA and Contracts\Rate Agreements|RW|GG-Import-Manager;GG-ClientServices-Staff
DL-FS02-Import-RateAgreements-RO|04 Client POA and Contracts\Rate Agreements|RO|GG-Compliance-Staff;GG-Accounting-Staff
DL-FS02-Import-DutyStatements-RW|05 Duty Statements|RW|GG-Import-Manager;GG-Import-TeamLeads;GG-Accounting-Staff
DL-FS02-Import-DutyStatements-RO|05 Duty Statements|RO|GG-Import-EntryWriters;GG-Import-PostEntry;GG-Compliance-Staff
DL-FS02-Import-ACHAuthorizations-RW|05 Duty Statements\ACH Authorizations|RW|GG-Accounting-Staff
DL-FS02-Import-ACHAuthorizations-RO|05 Duty Statements\ACH Authorizations|RO|GG-Import-Manager
DL-FS02-Import-PostEntryandProtests-RW|06 Post-Entry and Protests|RW|GG-Import-Manager;GG-Import-PostEntry;GG-Compliance-Staff
DL-FS02-Import-PostEntryandProtests-RO|06 Post-Entry and Protests|RO|GG-Import-TeamLeads;GG-Import-EntryWriters;GG-Import-Classification
DL-FS02-Import-RatesandQuotes-RW|07 Rates and Quotes|RW|GG-Import-Manager;GG-ClientServices-Staff
DL-FS02-Import-RatesandQuotes-RO|07 Rates and Quotes|RO|GG-Import-TeamLeads;GG-Accounting-Staff
DL-FS02-Import-TeamAdmin-RW|08 Team Admin|RW|GG-Import-Manager;GG-Import-TeamLeads
DL-FS02-Import-TeamAdmin-RO|08 Team Admin|RO|GG-Import-EntryWriters;GG-Import-ISFClerks;GG-Import-Classification;GG-Import-PostEntry;GG-Import-Temps
DL-FS02-Import-Reviews-RW|08 Team Admin\Reviews|RW|GG-Import-Manager
DL-FS02-Import-Reviews-RO|08 Team Admin\Reviews|RO|GG-HR-Staff
DL-FS02-Import-CBPAudits-RW|09 CBP Audits|RW|GG-Compliance-Staff
DL-FS02-Import-CBPAudits-RO|09 CBP Audits|RO|GG-Import-Manager
DL-FS02-Import-ScansInbox-RW|10 Scans Inbox|RW|GG-Import-Manager;GG-Import-TeamLeads;GG-Import-EntryWriters;GG-Import-ISFClerks;GG-Import-Classification;GG-Import-PostEntry;GG-Import-Temps
DL-FS02-Import-Templates-RW|11 Templates|RW|GG-Import-Manager;GG-Import-TeamLeads;GG-Compliance-Staff
DL-FS02-Import-Templates-RO|11 Templates|RO|Domain Users
DL-FS02-Import-Archive20192021-RO|12 Archive 2019-2021|RO|GG-Import-Manager;GG-Import-TeamLeads;GG-Import-EntryWriters;GG-Import-ISFClerks;GG-Import-Classification;GG-Import-PostEntry;GG-Compliance-Staff;GG-Accounting-Staff
'@ | ConvertFrom-Csv -Delimiter '|'

# Single people and service accounts that go straight into a folder group. Each one is
# recorded in the group's Notes field. Ends is yyyy-mm-dd, the last day it is needed.
$DirectMembers = @'
Group|Account|Name|Ends|Reason
DL-FS02-Import-EntryFiles-RW|svc-abi|svc-abi||Service account. ABI software saves 7501s and releases here.
DL-FS02-Import-ISFFilings-RW|svc-abi|svc-abi||Service account. ABI software saves ISF acceptances here.
DL-FS02-Import-ScansInbox-RW|svc-mfpscan|svc-mfpscan||Service account. Copiers scan to this folder.
DL-FS02-Import-PostEntryandProtests-RW|mdrummond|Melissa Drummond||Works the protests with Post-Entry.
DL-FS02-Import-CBPAudits-RW|edougherty|Eileen Dougherty|2026-09-30|Pulling entries for the audit response.
DL-FS02-Import-CBPAudits-RO|lyoung|Linda Young||Approved by Susan McDonald.
DL-FS02-Import-ClientPOAandContracts-RW|mgonzales|Michelle Gonzales||Files the signed contracts.
DL-FS02-Import-ISFFilings-RO|ewatson|Emily Watson||Checks arrival dates.
'@ | ConvertFrom-Csv -Delimiter '|'

# List rights, "this folder only", so people can get through to a subfolder.
$ListEntries = @'
Folder|Group
01 Entry Files|DL-FS02-Import-DeliveryOrders-RW
08 Team Admin|DL-FS02-Import-Reviews-RO
'@ | ConvertFrom-Csv -Delimiter '|'

# Hand-added entries that were in the June 12 export and are in Rosemary's workbook.
# Anything else found is cleared too, but the log marks it.
$KnownHandAdded = @(
    '01 Entry Files\2024\Brandywine Cocoa Trading'
    '01 Entry Files\2025\Wissahickon Tile Imports'
    '01 Entry Files\2026\Lenape Valley Produce'
    '02 Classification\Textile Rulings'
    '06 Post-Entry and Protests\1101-24-100387'
)

# Accounts that are expected to be disabled when this runs.
$ExpectedDisabled = @('ogallagher')

# ---------------------------------------------------------------------------
# Functions
# ---------------------------------------------------------------------------
$AccessOnly = [System.Security.AccessControl.AccessControlSections]::Access
$SidType    = [System.Security.Principal.SecurityIdentifier]
$SidSystem  = New-Object System.Security.Principal.SecurityIdentifier 'S-1-5-18'
$SidAdmins  = New-Object System.Security.Principal.SecurityIdentifier 'S-1-5-32-544'

$DryRun  = [bool]$WhatIfPreference
$Stamp   = Get-Date -Format 'yyyyMMdd-HHmmss'
$LogFile = Join-Path $LogDir ('Import-{0}-{1}.log' -f $(if ($DryRun) { 'dryrun' } else { 'run' }), $Stamp)
$AclFile = Join-Path $LogDir "Import-ACL-before-$Stamp.txt"

# -WhatIf:$false below is deliberate: the log must be written in a dry run as well.
function Write-Log {
    param([string]$Message, [string]$Level = 'INFO')
    $line = '{0}  {1,-6} {2}' -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'), $Level, $Message
    Add-Content -LiteralPath $LogFile -Value $line -Encoding UTF8 -WhatIf:$false -Confirm:$false
    # ShouldProcess already shows WHATIF lines on screen.
    if ($Level -ne 'WHATIF') {
        $colour = 'Gray'
        if ($Level -eq 'DONE')  { $colour = 'Green' }
        if ($Level -eq 'WARN')  { $colour = 'Yellow' }
        if ($Level -eq 'ERROR') { $colour = 'Red' }
        Write-Host $line -ForegroundColor $colour
    }
}

function Get-GroupByName {
    param([string]$Name)
    Get-ADGroup -Filter "SamAccountName -eq '$Name'" -Properties member, info, Description -Server $DC
}

function New-Rule {
    param([System.Security.Principal.SecurityIdentifier]$Sid, [string]$Level)
    $inherit = [System.Security.AccessControl.InheritanceFlags]'ContainerInherit, ObjectInherit'
    switch ($Level) {
        'Full'  { $rights = [System.Security.AccessControl.FileSystemRights]::FullControl }
        'RW'    { $rights = [System.Security.AccessControl.FileSystemRights]::Modify }
        'RO'    { $rights = [System.Security.AccessControl.FileSystemRights]::ReadAndExecute }
        'List'  { $rights = [System.Security.AccessControl.FileSystemRights]::ReadAndExecute
                  $inherit = [System.Security.AccessControl.InheritanceFlags]::None }
        default { throw "Unknown permission level '$Level'." }
    }
    New-Object System.Security.AccessControl.FileSystemAccessRule(
        $Sid, $rights, $inherit,
        [System.Security.AccessControl.PropagationFlags]::None,
        [System.Security.AccessControl.AccessControlType]::Allow)
}

function Get-RuleKey {
    param($Rule)
    '{0}|{1}|{2}|{3}|{4}' -f $Rule.IdentityReference.Value, [int]$Rule.AccessControlType,
        [int]$Rule.FileSystemRights, [int]$Rule.InheritanceFlags, [int]$Rule.PropagationFlags
}

# The entries one folder should have, as Name / Sid / Level. Path '' is the share root.
# In a dry run Sid is empty for groups that do not exist yet.
function Get-PlannedEntries {
    param([string]$Path, [string]$Inheritance)
    if ($Inheritance -eq 'Off') {
        [pscustomobject]@{ Name = 'SYSTEM';                 Sid = $SidSystem; Level = 'Full' }
        [pscustomobject]@{ Name = 'BUILTIN\Administrators'; Sid = $SidAdmins; Level = 'Full' }
    }
    if ($Path -eq '') {
        [pscustomobject]@{ Name = 'Domain Users'; Sid = $GroupMap['Domain Users'].SID; Level = 'List' }
        return
    }
    foreach ($g in $FolderGroups) {
        if ($g.Folder -eq $Path) {
            [pscustomobject]@{ Name = $g.Group; Sid = $GroupMap[$g.Group].SID; Level = $g.Level }
        }
    }
    foreach ($e in $ListEntries) {
        if ($e.Folder -eq $Path) {
            [pscustomobject]@{ Name = $e.Group; Sid = $GroupMap[$e.Group].SID; Level = 'List' }
        }
    }
}

# True if the folder already has exactly these entries and this inheritance setting.
function Test-FolderAcl {
    param([string]$FullPath, $Entries, [string]$Inheritance)
    if (@($Entries | Where-Object { -not $_.Sid }).Count -gt 0) { return $false }
    $acl = (Get-Item -LiteralPath $FullPath -Force).GetAccessControl($AccessOnly)
    if ($acl.AreAccessRulesProtected -ne ($Inheritance -eq 'Off')) { return $false }
    $have = @($acl.GetAccessRules($true, $false, $SidType) | ForEach-Object { Get-RuleKey $_ } | Sort-Object)
    $want = @($Entries | ForEach-Object { Get-RuleKey (New-Rule -Sid $_.Sid -Level $_.Level) } | Sort-Object)
    return (($have -join ';') -eq ($want -join ';'))
}

# Says what is wrong with an item that should only inherit. Returns '' if nothing is.
# AllowedSids is checked only when it is given (it cannot be in a dry run).
function Get-ItemFault {
    param($Item, $AllowedSids)
    $acl = $Item.GetAccessControl($AccessOnly)
    $own = @($acl.GetAccessRules($true, $false, $SidType))
    if ($own.Count -gt 0) {
        $names = foreach ($r in $own) {
            $n = $r.IdentityReference.Value
            try { $n = $r.IdentityReference.Translate([System.Security.Principal.NTAccount]).Value } catch { }
            '{0} {1} {2}' -f $r.AccessControlType, $n, $r.FileSystemRights
        }
        return 'own entries: ' + ($names -join '; ')
    }
    if ($acl.AreAccessRulesProtected) { return 'inheritance is off' }
    if ($AllowedSids) {
        foreach ($r in $acl.GetAccessRules($false, $true, $SidType)) {
            if ($AllowedSids -notcontains $r.IdentityReference.Value) {
                return 'old inherited entry: ' + $r.IdentityReference.Value
            }
        }
    }
    return ''
}

# Looks at every file and folder that should only inherit and returns the ones that do not.
# Items that cannot be read go into $Unreadable.
function Find-Strays {
    param([switch]$CheckInherited)
    $script:Scanned = 0
    $areas = @([pscustomobject]@{ Path = ''; Inheritance = 'Off' }) + @($Folders)
    foreach ($area in $areas) {
        $allowed = $null
        if ($CheckInherited) {
            $entries = @(Get-PlannedEntries -Path $area.Path -Inheritance $area.Inheritance)
            if ($area.Inheritance -eq 'On') {
                $entries += @(Get-PlannedEntries -Path (Split-Path $area.Path -Parent) -Inheritance 'Off')
            }
            $allowed = @($entries | Where-Object { $_.Level -ne 'List' } | ForEach-Object { $_.Sid.Value })
        }
        $top    = $ShareRoot
        $nested = @()
        $gci    = @{ LiteralPath = $top; Force = $true; ErrorAction = 'SilentlyContinue'; ErrorVariable = 'listErrors' }
        if ($area.Path -eq '') {
            $gci.File = $true
        } else {
            $top = Join-Path $ShareRoot $area.Path
            $gci.LiteralPath = $top
            $gci.Recurse = $true
            $nested = @($Folders | Where-Object { $_.Path -like "$($area.Path)\*" } |
                        ForEach-Object { Join-Path $ShareRoot $_.Path })
        }
        Get-ChildItem @gci | ForEach-Object {
            $item = $_
            foreach ($n in $nested) {
                if ($item.FullName -eq $n -or
                    $item.FullName.StartsWith("$n\", [System.StringComparison]::OrdinalIgnoreCase)) { return }
            }
            $script:Scanned++
            try {
                $fault = Get-ItemFault -Item $item -AllowedSids $allowed
            } catch {
                # A file deleted while we look is not a problem.
                if (Test-Path -LiteralPath $item.FullName) {
                    $Unreadable.Add("$($item.FullName) - $($_.Exception.Message)")
                }
                return
            }
            if ($fault) {
                [pscustomobject]@{ Item = $item; Path = $item.FullName; Fault = $fault; Allowed = $allowed }
            }
        }
        foreach ($e in $listErrors) { $Unreadable.Add("$($e.TargetObject) - $($e.Exception.Message)") }
    }
}

# Runs icacls and returns its exit code and text. icacls writes failures to the error
# stream, which would stop the script part-way if it were not handled here.
function Invoke-Icacls {
    param([string[]]$Arguments)
    $ErrorActionPreference = 'Continue'
    $text = (& "$env:SystemRoot\System32\icacls.exe" $Arguments 2>&1 | ForEach-Object { "$_" }) -join ' '
    $code = $LASTEXITCODE
    $failed = 0
    if ($text -match 'Failed processing (\d+) files') { $failed = [int]$Matches[1] }
    [pscustomobject]@{ Ok = ($code -eq 0 -and $failed -eq 0); Text = $text; Code = $code }
}

# ---------------------------------------------------------------------------
# 1. Checks. Nothing is changed in this section.
# ---------------------------------------------------------------------------
if ($env:COMPUTERNAME -ne $Server) {
    Write-Host "This script must run on $Server. This is $env:COMPUTERNAME. Nothing was changed." -ForegroundColor Red
    exit 1
}
if (-not (Test-Path -LiteralPath $LogDir)) {
    $null = New-Item -ItemType Directory -Path $LogDir -Force -WhatIf:$false -Confirm:$false
}

Write-Log "$Change - Import share permissions. Dry run: $DryRun. User: $env:USERDOMAIN\$env:USERNAME"

$Problems   = New-Object 'System.Collections.Generic.List[string]'
$Unreadable = New-Object 'System.Collections.Generic.List[string]'
$AdMembers  = @{}    # name in the tables -> AD user or group
$GroupMap   = @{}    # group name -> AD group

$me = [System.Security.Principal.WindowsIdentity]::GetCurrent()
if (@($me.Groups | Where-Object { $_.Value -match '^S-1-5-21-.+-512$' }).Count -eq 0) {
    $Problems.Add("$($me.Name) is not signed in as a member of Domain Admins.")
}

try {
    $null = Get-ADDomain -Server $DC
} catch {
    Write-Log "Cannot reach $DC : $($_.Exception.Message). Nothing was changed." 'ERROR'
    exit 1
}

foreach ($ou in $RoleOU, $FolderOU) {
    try { $null = Get-ADOrganizationalUnit -Identity $ou -Server $DC }
    catch { $Problems.Add("OU not found: $ou") }
}

foreach ($person in (@($RoleMembers) + @($DirectMembers) | Sort-Object Account -Unique)) {
    $user = Get-ADUser -Filter "SamAccountName -eq '$($person.Account)'" -Properties DisplayName -Server $DC
    if (-not $user) {
        $Problems.Add("Account not found: $($person.Account) ($($person.Name))")
        continue
    }
    if ($user.DisplayName -ne $person.Name) {
        $Problems.Add("Account $($person.Account) belongs to '$($user.DisplayName)', not '$($person.Name)'.")
    }
    if (-not $user.Enabled) {
        if ($ExpectedDisabled -contains $person.Account) {
            Write-Log "$($person.Name) ($($person.Account)) is still disabled. Added to the groups anyway; enable the account on June 29."
        } else {
            Write-Log "$($person.Name) ($($person.Account)) is disabled. Check that this person should still get access." 'WARN'
        }
    }
    $AdMembers[$person.Account] = $user
}

foreach ($name in $ExistingGroups) {
    $group = Get-GroupByName $name
    if (-not $group) { $Problems.Add("Existing group not found: $name"); continue }
    $GroupMap[$name]  = $group
    $AdMembers[$name] = $group
}

$NewGroups = @(
    foreach ($g in $RoleGroups) {
        [pscustomobject]@{ Name = $g.Group; Scope = 'Global'; OU = $RoleOU; Description = $g.Description }
    }
    foreach ($g in $FolderGroups) {
        $word = 'read'
        if ($g.Level -eq 'RW') { $word = 'edit' }
        [pscustomobject]@{ Name = $g.Group; Scope = 'DomainLocal'; OU = $FolderOU
                           Description = "$ShareUnc\$($g.Folder) - $word" }
    }
)
foreach ($g in $NewGroups) {
    $group = Get-GroupByName $g.Name
    if ($group) {
        if ("$($group.GroupScope)" -ne $g.Scope -or "$($group.GroupCategory)" -ne 'Security' -or
            $group.DistinguishedName -ne "CN=$($g.Name),$($g.OU)") {
            $Problems.Add("$($g.Name) already exists but is the wrong type or in the wrong OU: $($group.DistinguishedName)")
        }
        $GroupMap[$g.Name]  = $group
        $AdMembers[$g.Name] = $group
    }
}

if (-not (Test-Path -LiteralPath $ShareRoot -PathType Container)) {
    $Problems.Add("Folder not found: $ShareRoot")
} else {
    foreach ($f in $Folders) {
        $full = Join-Path $ShareRoot $f.Path
        if (-not (Test-Path -LiteralPath $full -PathType Container)) { $Problems.Add("Folder not found: $full") }
    }
    # Once the old groups are off the root, a first-level folder that is not in the table
    # would be closed to everyone but administrators.
    foreach ($d in (Get-ChildItem -LiteralPath $ShareRoot -Directory -Force)) {
        if (@($Folders.Path) -notcontains $d.Name) {
            $Problems.Add("'$($d.Name)' is at the top of the share but not on the access sheet. Everyone would lose it.")
        }
    }
    $loose = @(Get-ChildItem -LiteralPath $ShareRoot -File -Force)
    if ($loose.Count -gt 0) {
        Write-Log ("$($loose.Count) loose file(s) at the top of the share will be open to administrators only. " +
                   "Move them into a folder first if anyone needs them: " + (@($loose.Name) -join ', ')) 'WARN'
    }
}

$HandAdded = @()
if ($Problems.Count -eq 0) {
    Write-Log 'Reading the permissions on every file and folder. This can take a while.'
    $HandAdded = @(Find-Strays)
    Write-Log "$($script:Scanned) items read. $($HandAdded.Count) have entries of their own or inheritance off."
    foreach ($s in $HandAdded) {
        $relative = $s.Path.Substring($ShareRoot.Length + 1)
        if ($KnownHandAdded -contains $relative) {
            Write-Log "Hand-added, in the June 12 export: $relative ($($s.Fault))"
        } else {
            Write-Log "Hand-added, NOT in the June 12 export or the workbook: $relative ($($s.Fault))" 'WARN'
        }
    }
    foreach ($u in $Unreadable) { $Problems.Add("Cannot read: $u") }
}

if ($Problems.Count -gt 0) {
    foreach ($p in $Problems) { Write-Log $p 'ERROR' }
    Write-Log "$($Problems.Count) problem(s) found. Stopped. Nothing was changed." 'ERROR'
    exit 1
}
Write-Log 'All checks passed.'

# ---------------------------------------------------------------------------
# From here on the script makes changes.
# ---------------------------------------------------------------------------
try {

    # -- 2. Save the current permissions ------------------------------------
    if ($PSCmdlet.ShouldProcess($ShareRoot, "Save all current permissions to $AclFile")) {
        $result = Invoke-Icacls @($ShareRoot, '/save', $AclFile, '/t', '/c', '/q')
        if (-not $result.Ok -or -not (Test-Path -LiteralPath $AclFile) -or (Get-Item -LiteralPath $AclFile).Length -eq 0) {
            throw "Saving the current permissions failed (icacls code $($result.Code)): $($result.Text)"
        }
        Write-Log "Permissions saved to $AclFile. $($result.Text)" 'DONE'
    } elseif ($DryRun) {
        Write-Log "Would save all current permissions to $AclFile" 'WHATIF'
    } else {
        throw 'The current permissions were not saved, so nothing else was done.'
    }

    # -- 3. Create the groups -----------------------------------------------
    foreach ($g in $NewGroups) {
        $group = $GroupMap[$g.Name]
        if ($group) {
            Write-Log "Group already there: $($g.Name)"
            if ($group.Description -ne $g.Description) {
                if ($PSCmdlet.ShouldProcess($g.Name, "Set description '$($g.Description)'")) {
                    Set-ADGroup -Identity $group.DistinguishedName -Description $g.Description -Server $DC
                    Write-Log "Description set: $($g.Name)" 'DONE'
                } elseif ($DryRun) { Write-Log "Would set the description of $($g.Name)" 'WHATIF' }
            }
            continue
        }
        if ($PSCmdlet.ShouldProcess($g.Name, "Create $($g.Scope) security group in $($g.OU)")) {
            New-ADGroup -Name $g.Name -SamAccountName $g.Name -GroupScope $g.Scope -GroupCategory Security `
                -Path $g.OU -Description $g.Description -Server $DC
            $group = Get-GroupByName $g.Name
            if (-not $group) { throw "$($g.Name) was created but cannot be read back from $DC." }
            $GroupMap[$g.Name]  = $group
            $AdMembers[$g.Name] = $group
            Write-Log "Group created: $($g.Name)" 'DONE'
        } elseif ($DryRun) {
            Write-Log "Would create $($g.Scope) group $($g.Name) in $($g.OU) - $($g.Description)" 'WHATIF'
        }
    }

    # -- Fill the groups ------------------------------------------------------
    $Today = (Get-Date).Date
    $Memberships = @(
        foreach ($m in $RoleMembers) { [pscustomobject]@{ Group = $m.Group; Member = $m.Account } }
        foreach ($g in $FolderGroups) {
            foreach ($m in $g.Members.Split(';')) { [pscustomobject]@{ Group = $g.Group; Member = $m } }
        }
        foreach ($d in $DirectMembers) {
            if ($d.Ends -and $Today -gt [datetime]$d.Ends) {
                Write-Log "$($d.Name) not added to $($d.Group): the end date $($d.Ends) has passed." 'WARN'
            } else {
                [pscustomobject]@{ Group = $d.Group; Member = $d.Account }
            }
        }
    )
    foreach ($set in ($Memberships | Group-Object Group)) {
        $have = @()
        if ($GroupMap[$set.Name]) { $have = @($GroupMap[$set.Name].member | Where-Object { $_ }) }
        $want = @()
        foreach ($m in $set.Group) {
            $object = $AdMembers[$m.Member]
            if ($object) { $want += $object.DistinguishedName }
            if ($object -and $have -contains $object.DistinguishedName) { continue }
            if ($PSCmdlet.ShouldProcess($set.Name, "Add member $($m.Member)")) {
                if (-not $object) { throw "$($m.Member) is missing, so it cannot go into $($set.Name)." }
                Add-ADGroupMember -Identity $set.Name -Members $object.DistinguishedName -Server $DC
                Write-Log "Member added: $($m.Member) -> $($set.Name)" 'DONE'
            } elseif ($DryRun) { Write-Log "Would add $($m.Member) to $($set.Name)" 'WHATIF' }
        }
        foreach ($dn in $have) {
            if ($want -notcontains $dn) { Write-Log "$($set.Name) also holds $dn, which is not in this change. Left alone." 'WARN' }
        }
    }

    # -- Notes field for single people and service accounts -------------------
    foreach ($d in $DirectMembers) {
        if ($d.Ends -and $Today -gt [datetime]$d.Ends) { continue }
        $ends = 'no end date'
        if ($d.Ends) { $ends = 'ends ' + ([datetime]$d.Ends).ToString('M/d/yyyy', [cultureinfo]::InvariantCulture) }
        $note = "$($d.Name) ($($d.Account)) - $Change - $ends - $($d.Reason)"
        $old  = ''
        $group = Get-GroupByName $d.Group
        if ($group -and $group.info) { $old = ([string]$group.info).TrimEnd() }
        if ($old.Contains("($($d.Account)) - $Change")) { continue }
        $new = $note
        if ($old) { $new = "$old`r`n$note" }
        if ($PSCmdlet.ShouldProcess($d.Group, "Add to Notes: $note")) {
            Set-ADGroup -Identity $d.Group -Replace @{ info = $new } -Server $DC
            Write-Log "Notes updated on $($d.Group): $note" 'DONE'
        } elseif ($DryRun) { Write-Log "Would add to Notes on $($d.Group): $note" 'WHATIF' }
    }

    # Every group must exist before any folder is touched.
    if (-not $DryRun) {
        foreach ($g in $NewGroups) {
            if (-not $GroupMap[$g.Name]) { throw "$($g.Name) does not exist. No folder permissions were changed." }
        }
    }

    # -- 4. Set the folder permissions, share root last -----------------------
    # Entries are written by SID, so FS02 does not have to look the new names up.
    # Only the permissions are written. Owner and auditing stay as they are.
    foreach ($f in (@($Folders) + @([pscustomobject]@{ Path = ''; Inheritance = 'Off' }))) {
        $full = $ShareRoot
        if ($f.Path) { $full = Join-Path $ShareRoot $f.Path }
        $entries = @(Get-PlannedEntries -Path $f.Path -Inheritance $f.Inheritance)
        $text = "inheritance $($f.Inheritance); " + (@($entries | ForEach-Object { "$($_.Name)=$($_.Level)" }) -join ', ')

        if (Test-FolderAcl -FullPath $full -Entries $entries -Inheritance $f.Inheritance) {
            Write-Log "Already right: $full"
            continue
        }
        if ($PSCmdlet.ShouldProcess($full, "Replace permissions: $text")) {
            $acl = New-Object System.Security.AccessControl.DirectorySecurity
            $acl.SetAccessRuleProtection(($f.Inheritance -eq 'Off'), $false)
            foreach ($e in $entries) { $acl.AddAccessRule((New-Rule -Sid $e.Sid -Level $e.Level)) }
            (Get-Item -LiteralPath $full -Force).SetAccessControl($acl)
            Write-Log "Permissions set: $full - $text" 'DONE'
        } elseif ($DryRun) { Write-Log "Would set $full - $text" 'WHATIF' }
    }

    # -- 5. Clear hand-added entries further down -----------------------------
    if ($DryRun) {
        foreach ($s in $HandAdded) {
            $null = $PSCmdlet.ShouldProcess($s.Path, "Clear, $($s.Fault)")
            Write-Log "Would clear $($s.Path) ($($s.Fault))" 'WHATIF'
        }
    } else {
        Write-Log 'Looking for entries to clear further down. This can take a while.'
        foreach ($s in (@(Find-Strays -CheckInherited) | Sort-Object { $_.Path.Length })) {
            if (-not (Test-Path -LiteralPath $s.Path)) { continue }
            # Clearing a folder also corrects what is inside it, so look again first.
            $fault = Get-ItemFault -Item $s.Item -AllowedSids $s.Allowed
            if (-not $fault) { continue }
            if ($PSCmdlet.ShouldProcess($s.Path, "Clear, $fault")) {
                $result = Invoke-Icacls @($s.Path, '/reset', '/q')
                if ($result.Ok) { Write-Log "Cleared: $($s.Path) ($fault)" 'DONE' }
                else            { Write-Log "Could not clear $($s.Path): $($result.Text)" 'ERROR' }
            }
        }
    }

    # -- 6. Read it all back --------------------------------------------------
    if ($DryRun) {
        Write-Log "Dry run finished. Nothing was changed. Log: $LogFile"
        Write-Log 'Not tested: creating and filling groups, and saving, setting, clearing or restoring permissions. See the notes at the top of the script.'
        Write-Log 'Stop the ABI software before the real run.'
        exit 0
    }

    Write-Log 'Checking the result.'
    $Faults = New-Object 'System.Collections.Generic.List[string]'
    foreach ($set in ($Memberships | Group-Object Group)) {
        $have = @((Get-GroupByName $set.Name).member)
        foreach ($m in $set.Group) {
            $object = $AdMembers[$m.Member]
            if ($have -notcontains $object.DistinguishedName) { $Faults.Add("$($m.Member) is not in $($set.Name)") }
        }
    }
    foreach ($f in (@($Folders) + @([pscustomobject]@{ Path = ''; Inheritance = 'Off' }))) {
        $full = $ShareRoot
        if ($f.Path) { $full = Join-Path $ShareRoot $f.Path }
        $entries = @(Get-PlannedEntries -Path $f.Path -Inheritance $f.Inheritance)
        if (-not (Test-FolderAcl -FullPath $full -Entries $entries -Inheritance $f.Inheritance)) {
            $Faults.Add("Permissions are not as planned: $full")
        }
    }
    $Unreadable.Clear()
    foreach ($s in @(Find-Strays -CheckInherited)) { $Faults.Add("$($s.Path) - $($s.Fault)") }
    foreach ($u in $Unreadable) { $Faults.Add("Cannot read: $u") }

    if ($Faults.Count -gt 0) {
        foreach ($x in $Faults) { Write-Log $x 'ERROR' }
        Write-Log "Finished with $($Faults.Count) fault(s), listed above. Run the script again, or undo with:" 'ERROR'
        Write-Log "  icacls D:\Shares /restore `"$AclFile`" /c" 'ERROR'
        Write-Log 'Start the ABI software once the second run or the undo has finished.' 'ERROR'
        exit 2
    }
    Write-Log "Finished. Groups, folders and $($script:Scanned) items below them are as planned." 'DONE'
    Write-Log 'Now start the ABI software and test a save from it into 01 and 03.'
    Write-Log 'Then test a scan from a copier, move that scan from 10 into 01, and check that its permissions match 01.'
    Write-Log 'Anyone still signed in must sign out and back in to pick up the new groups.'
    Write-Log "To undo: icacls D:\Shares /restore `"$AclFile`" /c   (after a second run, use the oldest file)"
    exit 0

} catch {
    Write-Log "Stopped: $($_.Exception.Message) (line $($_.InvocationInfo.ScriptLineNumber))" 'ERROR'
    Write-Log "The change is incomplete. Fix the cause and run the script again, or undo with:" 'ERROR'
    Write-Log "  icacls D:\Shares /restore `"<oldest Import-ACL-before file in $LogDir>`" /c" 'ERROR'
    if (-not $DryRun) { Write-Log 'Start the ABI software once the second run or the undo has finished.' 'ERROR' }
    exit 1
}
