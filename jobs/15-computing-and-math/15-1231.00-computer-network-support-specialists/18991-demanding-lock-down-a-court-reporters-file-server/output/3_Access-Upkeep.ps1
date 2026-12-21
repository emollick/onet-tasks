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
