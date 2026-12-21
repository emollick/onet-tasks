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
