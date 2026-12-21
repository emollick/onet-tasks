<#
  filter_changes_2026-09-21.ps1
  Exchange Online filter changes from the quarantine review of Monday 9/21/2026
  (mail held 9/14 to 9/20, Tucson time). Standard: IT-STD-014 rev 4, sections 5 and 7.

  Run it in a session already connected to Exchange Online. It does not sign in.

  What it does
    1. Prints the affected settings BEFORE.
    2. Makes 20 changes, C01 to C20. The numbers match the "Filter change" column
       in quarantine_review_2026-09-21.xlsx.
         C01-C03  sender allow entries      C10-C14  lookalike domain blocks
         C04-C05  spoof pair allows         C15-C16  spoof pair blocks
         C06-C07  anti-phish exceptions     C17-C20  phishing address blocks, 90 days
         C08-C09  archive rule exceptions
    3. Prints the same settings AFTER, then a result line for each change.

  It only adds. Nothing existing is removed or edited.
  It is safe to run twice: a change already in place is skipped.
  If one change fails, the rest still run and the failure is listed at the end.
#>

$AntiPhishPolicy = 'RVM Anti-Phish'
$ArchiveRule     = 'RVM - Quarantine archive attachments'
$BlockUntil      = (Get-Date).Date.AddDays(90).ToUniversalTime()   # 12/20/2026 when run on 9/21/2026
$Results         = @()


# ----------------------------------------------------------------------------
# Helpers
# ----------------------------------------------------------------------------

# True if the Tenant Allow/Block List already has this sender entry.
function Test-SenderEntry ([string]$Action, [string]$Value) {
    $hit = Get-TenantAllowBlockListItems -ListType Sender -ErrorAction Stop |
        Where-Object { "$($_.Value)" -eq $Value -and "$($_.Action)" -eq $Action }
    return [bool]$hit
}

# True if the Tenant Allow/Block List already has this spoof pair.
function Test-SpoofPair ([string]$Action, [string]$User, [string]$Infrastructure) {
    $hit = Get-TenantAllowBlockListSpoofItems -ErrorAction Stop |
        Where-Object { "$($_.SpoofedUser)" -eq $User -and
                       "$($_.SendingInfrastructure)" -eq $Infrastructure -and
                       "$($_.Action)" -eq $Action }
    return [bool]$hit
}

# Current exception lists, as plain text.
function Get-PhishDomains   { (Get-AntiPhishPolicy $AntiPhishPolicy -ErrorAction Stop).ExcludedDomains        | ForEach-Object { "$_" } }
function Get-PhishSenders   { (Get-AntiPhishPolicy $AntiPhishPolicy -ErrorAction Stop).ExcludedSenders        | ForEach-Object { "$_" } }
function Get-ArchiveDomains { (Get-TransportRule   $ArchiveRule     -ErrorAction Stop).ExceptIfSenderDomainIs | ForEach-Object { "$_" } }

# Skips the change if it is already in place, otherwise makes it, and records the result.
function Invoke-Change ([string]$Number, [string]$What, [scriptblock]$InPlace, [scriptblock]$Change) {
    try {
        if (& $InPlace) { $status = 'Already in place, skipped' }
        else            { & $Change | Out-Null; $status = 'Done' }
    }
    catch { $status = "FAILED: $($_.Exception.Message)" }
    Write-Host "$Number  $What  -  $status"
    $script:Results += [pscustomobject]@{ Number = $Number; Change = $What; Result = $status; InPlace = $InPlace }
}

function Show-Settings ([string]$When) {
    Write-Host ''
    Write-Host "==================== SETTINGS $When  ($(Get-Date -Format 'M/d/yyyy h:mm:ss tt')) ===================="
    Write-Host ''
    Write-Host 'Tenant Allow/Block List - senders'
    Get-TenantAllowBlockListItems -ListType Sender -ErrorAction Stop | Sort-Object Action, Value |
        Format-Table Action, Value, ExpirationDate, RemoveAfter, Notes -AutoSize | Out-String -Width 250 | Write-Host
    Write-Host 'Tenant Allow/Block List - spoofed senders'
    Get-TenantAllowBlockListSpoofItems -ErrorAction Stop | Sort-Object Action, SpoofedUser |
        Format-Table Action, SpoofedUser, SendingInfrastructure, SpoofType -AutoSize | Out-String -Width 250 | Write-Host
    Write-Host "$AntiPhishPolicy - ExcludedDomains:  $(@(Get-PhishDomains) -join ', ')"
    Write-Host "$AntiPhishPolicy - ExcludedSenders:  $(@(Get-PhishSenders) -join ', ')"
    Write-Host "$ArchiveRule - ExceptIfSenderDomainIs:  $(@(Get-ArchiveDomains) -join ', ')"
    Write-Host ''
}


# ----------------------------------------------------------------------------
# Check the session first. Stops here, with nothing changed, if something is missing.
# ----------------------------------------------------------------------------
$needed = 'Get-TenantAllowBlockListItems', 'New-TenantAllowBlockListItems',
          'Get-TenantAllowBlockListSpoofItems', 'New-TenantAllowBlockListSpoofItems',
          'Get-AntiPhishPolicy', 'Set-AntiPhishPolicy', 'Get-TransportRule', 'Set-TransportRule'
$missing = $needed | Where-Object { -not (Get-Command $_ -ErrorAction SilentlyContinue) }
if ($missing) {
    Write-Warning "Nothing was changed. Not connected to Exchange Online, or no rights to: $($missing -join ', ')"
    return
}

try {
    Show-Settings 'BEFORE'

    # The three exception lists are written back whole, so each one is read here and
    # added to. An empty list means the read went wrong (all three have entries today).
    $PhishDomains   = @(Get-PhishDomains)
    $PhishSenders   = @(Get-PhishSenders)
    $ArchiveDomains = @(Get-ArchiveDomains)
    if ($PhishDomains.Count -eq 0 -or $PhishSenders.Count -eq 0 -or $ArchiveDomains.Count -eq 0) {
        throw 'An exception list came back empty.'
    }
}
catch {
    Write-Warning "Nothing was changed. Could not read the current settings: $($_.Exception.Message)"
    return
}

Write-Host '==================== CHANGES ===================='


# ----------------------------------------------------------------------------
# ALLOW - senders held as bulk or spam. Single address, drops off 45 days after last use.
# ----------------------------------------------------------------------------

# C01  BidTrellis bid invitations. Active platform (Estimating).
#      7 held as bulk in the week, 1 already released. HD-20934.
Invoke-Change 'C01' 'Allow sender invites@bidtrellis.com' { Test-SenderEntry 'Allow' 'invites@bidtrellis.com' } {
    New-TenantAllowBlockListItems -ListType Sender -Allow -Entries 'invites@bidtrellis.com' -RemoveAfter 45 -Notes 'Review 9/21/2026. Bid invitations, 7 held as bulk wk of 9/14. HD-20934' -ErrorAction Stop
}

# C02  Southwest PlanVault addenda and bid date notices. Active platform (Estimating).
#      4 held as bulk in the week. No ticket.
Invoke-Change 'C02' 'Allow sender addenda@swplanvault.com' { Test-SenderEntry 'Allow' 'addenda@swplanvault.com' } {
    New-TenantAllowBlockListItems -ListType Sender -Allow -Entries 'addenda@swplanvault.com' -RemoveAfter 45 -Notes 'Review 9/21/2026. Addenda notices, 4 held as bulk wk of 9/14' -ErrorAction Stop
}

# C03  Desertaire Supply quotes. Active partner P-1095.
#      3 held as spam in the week, 1 already released. HD-20940 (closed with no filter change).
Invoke-Change 'C03' 'Allow sender quotes@desertaire-supply.com' { Test-SenderEntry 'Allow' 'quotes@desertaire-supply.com' } {
    New-TenantAllowBlockListItems -ListType Sender -Allow -Entries 'quotes@desertaire-supply.com' -RemoveAfter 45 -Notes 'Review 9/21/2026. Quotes, 3 held as spam wk of 9/14. HD-20940' -ErrorAction Stop
}


# ----------------------------------------------------------------------------
# ALLOW - registered services sending as someone else, held by spoof intelligence.
# One address from one service only. This cmdlet takes no note.
# ----------------------------------------------------------------------------

# C04  Old Pueblo Pipe & Supply (P-1168) bills through PaperLane since 9/1/2026 per the register.
#      5 held as external spoof in the week, 1 already released. HD-20938.
Invoke-Change 'C04' 'Allow spoof pair ar@oldpueblopipe.com from paperlanebilling.com' { Test-SpoofPair 'Allow' 'ar@oldpueblopipe.com' 'paperlanebilling.com' } {
    New-TenantAllowBlockListSpoofItems -Identity Default -Action Allow -SpoofedUser 'ar@oldpueblopipe.com' -SendingInfrastructure 'paperlanebilling.com' -SpoofType External -ErrorAction Stop
}

# C05  Trailhead LMS safety training. Approved 8/31/2026 to send as safety@rinconvalleymech.com.
#      6 held as intra-org spoof in the week. HD-20947.
Invoke-Change 'C05' 'Allow spoof pair safety@rinconvalleymech.com from trailheadlms.com' { Test-SpoofPair 'Allow' 'safety@rinconvalleymech.com' 'trailheadlms.com' } {
    New-TenantAllowBlockListSpoofItems -Identity Default -Action Allow -SpoofedUser 'safety@rinconvalleymech.com' -SendingInfrastructure 'trailheadlms.com' -SpoofType Internal -ErrorAction Stop
}


# ----------------------------------------------------------------------------
# ALLOW - held by impersonation protection. Tenant Allow/Block List entries do not
# override impersonation, so these go in the anti-phish policy.
# ----------------------------------------------------------------------------

# C06  Rincon Valley Metals (P-1208), active partner whose domain resembles ours.
#      3 held as domain impersonation in the week (orders@ 2, shop@ 1). No ticket.
#      By domain, because the domain is what was matched.
Invoke-Change 'C06' 'Anti-phish exception for domain rinconvalleymetals.com' { @(Get-PhishDomains) -contains 'rinconvalleymetals.com' } {
    Set-AntiPhishPolicy -Identity $AntiPhishPolicy -ExcludedDomains ($PhishDomains + 'rinconvalleymetals.com') -ErrorAction Stop
}

# C07  Marilyn Pruitt's home address, confirmed by her in HD-20944.
#      3 held as user impersonation in the week. Single address; gmail.com is not allowed.
Invoke-Change 'C07' 'Anti-phish exception for sender mpruitt.home@gmail.com' { @(Get-PhishSenders) -contains 'mpruitt.home@gmail.com' } {
    Set-AntiPhishPolicy -Identity $AntiPhishPolicy -ExcludedSenders ($PhishSenders + 'mpruitt.home@gmail.com') -ErrorAction Stop
}


# ----------------------------------------------------------------------------
# ALLOW - plan set partners held by the archive rule. The rule's exceptions are by domain.
# ----------------------------------------------------------------------------

# C08  Linden & Ames (P-1138), active, Plan sets = Y, engineer of record on 2618.
#      3 zip transmittals held in the week. HD-20966.
Invoke-Change 'C08' 'Archive rule exception for lindenames.com' { @(Get-ArchiveDomains) -contains 'lindenames.com' } {
    $list = $ArchiveDomains + 'lindenames.com'
    Set-TransportRule -Identity $ArchiveRule -ExceptIfSenderDomainIs $list -ErrorAction Stop
    $script:ArchiveDomains = $list      # so C09 adds to this list
}

# C09  Vega Alta Contractors (P-1284), active, Plan sets = Y, GC on 2611.
#      2 zips held in the week. No ticket.
Invoke-Change 'C09' 'Archive rule exception for vegaaltacontractors.com' { @(Get-ArchiveDomains) -contains 'vegaaltacontractors.com' } {
    $list = $ArchiveDomains + 'vegaaltacontractors.com'
    Set-TransportRule -Identity $ArchiveRule -ExceptIfSenderDomainIs $list -ErrorAction Stop
    $script:ArchiveDomains = $list
}


# ----------------------------------------------------------------------------
# BLOCK - lookalike domains. Whole domain, no expiry.
# ----------------------------------------------------------------------------

# C10  Lookalike of ours (mecn for mech). 2 fake wire requests in Margaret Fox's name.
Invoke-Change 'C10' 'Block domain rinconvalleymecn.com' { Test-SenderEntry 'Block' 'rinconvalleymecn.com' } {
    New-TenantAllowBlockListItems -ListType Sender -Block -Entries 'rinconvalleymecn.com' -NoExpiration -Notes 'Review 9/21/2026. Lookalike of ours, fake wire requests' -ErrorAction Stop
}

# C11  Lookalike of Old Pueblo Pipe & Supply (oldpueblopipe.com). 2 fake bank changes.
Invoke-Change 'C11' 'Block domain oldpueblopipes.com' { Test-SenderEntry 'Block' 'oldpueblopipes.com' } {
    New-TenantAllowBlockListItems -ListType Sender -Block -Entries 'oldpueblopipes.com' -NoExpiration -Notes 'Review 9/21/2026. Lookalike of Old Pueblo Pipe, fake bank change' -ErrorAction Stop
}

# C12  Lookalike of Kessler-Dunn Builders (kesslerdunn.com). 3 fake RFPs. HD-20963.
Invoke-Change 'C12' 'Block domain kesslerdunn-bids.com' { Test-SenderEntry 'Block' 'kesslerdunn-bids.com' } {
    New-TenantAllowBlockListItems -ListType Sender -Block -Entries 'kesslerdunn-bids.com' -NoExpiration -Notes 'Review 9/21/2026. Lookalike of Kessler-Dunn, fake RFP. HD-20963' -ErrorAction Stop
}

# C13  Lookalike of Desertaire Supply (desertaire-supply.com). 1 fake overdue statement.
Invoke-Change 'C13' 'Block domain desertairesupply.co' { Test-SenderEntry 'Block' 'desertairesupply.co' } {
    New-TenantAllowBlockListItems -ListType Sender -Block -Entries 'desertairesupply.co' -NoExpiration -Notes 'Review 9/21/2026. Lookalike of Desertaire Supply, fake statement' -ErrorAction Stop
}

# C14  Lookalike of the SignHarbor platform (signharbor.com). 2 fake signature requests.
Invoke-Change 'C14' 'Block domain signharbor-docs.com' { Test-SenderEntry 'Block' 'signharbor-docs.com' } {
    New-TenantAllowBlockListItems -ListType Sender -Block -Entries 'signharbor-docs.com' -NoExpiration -Notes 'Review 9/21/2026. Lookalike of SignHarbor, fake signature request' -ErrorAction Stop
}


# ----------------------------------------------------------------------------
# BLOCK - mail forging a real address. Blocks the pair only, so the real sender
# is not affected. This cmdlet takes no note.
# ----------------------------------------------------------------------------

# C15  Our hr@ address forged from hostbrix.net. 5 fake handbook messages.
Invoke-Change 'C15' 'Block spoof pair hr@rinconvalleymech.com from hostbrix.net' { Test-SpoofPair 'Block' 'hr@rinconvalleymech.com' 'hostbrix.net' } {
    New-TenantAllowBlockListSpoofItems -Identity Default -Action Block -SpoofedUser 'hr@rinconvalleymech.com' -SendingInfrastructure 'hostbrix.net' -SpoofType Internal -ErrorAction Stop
}

# C16  Santa Rita Crane's (P-1237) real dispatch@ address forged from cloudpeg.net. 1 fake invoice.
Invoke-Change 'C16' 'Block spoof pair dispatch@santaritacrane.com from cloudpeg.net' { Test-SpoofPair 'Block' 'dispatch@santaritacrane.com' 'cloudpeg.net' } {
    New-TenantAllowBlockListSpoofItems -Identity Default -Action Block -SpoofedUser 'dispatch@santaritacrane.com' -SendingInfrastructure 'cloudpeg.net' -SpoofType External -ErrorAction Stop
}


# ----------------------------------------------------------------------------
# BLOCK - other phishing that reached three or more mailboxes. Single address, 90 days.
# ----------------------------------------------------------------------------

# C17  Fake voicemail with a web page attached. 6 mailboxes. HD-20931.
Invoke-Change 'C17' 'Block sender notify@voxnote-delivery.com, 90 days' { Test-SenderEntry 'Block' 'notify@voxnote-delivery.com' } {
    New-TenantAllowBlockListItems -ListType Sender -Block -Entries 'notify@voxnote-delivery.com' -ExpirationDate $BlockUntil -Notes 'Review 9/21/2026. Phish, 6 mailboxes, wk of 9/14. HD-20931' -ErrorAction Stop
}

# C18  Fake IT Helpdesk password expiry. 4 mailboxes.
Invoke-Change 'C18' 'Block sender office@brightforkdental.com, 90 days' { Test-SenderEntry 'Block' 'office@brightforkdental.com' } {
    New-TenantAllowBlockListItems -ListType Sender -Block -Entries 'office@brightforkdental.com' -ExpirationDate $BlockUntil -Notes 'Review 9/21/2026. Phish, 4 mailboxes, wk of 9/14' -ErrorAction Stop
}

# C19  Posing as Marilyn Pruitt ("Are you at your desk?"). 4 mailboxes.
#      Not her address: HD-20944 says mpruitt.home@gmail.com is the only one she uses.
Invoke-Change 'C19' 'Block sender mpruitt.office@gmail.com, 90 days' { Test-SenderEntry 'Block' 'mpruitt.office@gmail.com' } {
    New-TenantAllowBlockListItems -ListType Sender -Block -Entries 'mpruitt.office@gmail.com' -ExpirationDate $BlockUntil -Notes 'Review 9/21/2026. Posing as M Pruitt, 4 mailboxes, wk of 9/14. See HD-20944' -ErrorAction Stop
}

# C20  Fake contractor license renewal fee. 3 mailboxes.
Invoke-Change 'C20' 'Block sender renewals@azroc-renewals.com, 90 days' { Test-SenderEntry 'Block' 'renewals@azroc-renewals.com' } {
    New-TenantAllowBlockListItems -ListType Sender -Block -Entries 'renewals@azroc-renewals.com' -ExpirationDate $BlockUntil -Notes 'Review 9/21/2026. Phish, 3 mailboxes, wk of 9/14' -ErrorAction Stop
}


# ----------------------------------------------------------------------------
# After, and the result of each change
# ----------------------------------------------------------------------------
try   { Show-Settings 'AFTER' }
catch { Write-Warning "The changes above were attempted, but the settings could not be read back: $($_.Exception.Message)" }

$summary = foreach ($r in $Results) {
    try   { if (& $r.InPlace) { $found = 'Yes' } else { $found = 'NO' } }
    catch { $found = 'Could not check' }
    [pscustomobject]@{ Number = $r.Number; InPlaceNow = $found; Change = $r.Change; Result = $r.Result }
}
Write-Host '==================== RESULT ===================='
$summary | Format-Table Number, InPlaceNow, Change, Result -AutoSize | Out-String -Width 250 | Write-Host

$notOk = @($summary | Where-Object { $_.InPlaceNow -ne 'Yes' })
if ($notOk.Count -eq 0) {
    Write-Host "All $(@($summary).Count) changes are in place."
}
else {
    Write-Warning "Not confirmed: $(($notOk | ForEach-Object { $_.Number }) -join ', '). If Result says Done, the list may just be slow to update: wait a few minutes and run the script again. It skips whatever is already in place."
}
