# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## filter\_changes\_2026-09-21.ps1

[Open the file](output/filter_changes_2026-09-21.ps1) · PS1 file, 17 KB

```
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
```

## quarantine\_review\_2026-09-21.xlsx

[Open the file](output/quarantine_review_2026-09-21.xlsx) · Excel workbook, 29 KB

**Sheet: Review**

| Network message ID | Received (Tucson time) | From | Recipients | Subject | Held as | Decision | Reason | Ticket | Filter change |
|---|---|---|---|---|---|---|---|---|---|
| af084f37-70eb-46d2-9820-87cf94b6ea0a | 2026-09-16 10:55 | ar@arroyorents.com | ap@rinconvalleymech.com | Change of remittance bank details effective 10/01/2026 | Phish (advanced filter) | REFER | Bank change from registered partner. Controller to call. | HD-20960 |   |
| 6ff2b3e5-aa40-45d3-aaa6-da1d08144afc | 2026-09-18 10:32 | accounting@sonoitawater.com | ap@rinconvalleymech.com; cbutler@rinconvalleymech.com | New ACH instructions - please update your records | Spam | REFER | Bank change from registered partner. Controller to call. |   |   |
| f1137929-2dbc-4e6c-90e4-4eb5d26a477c | 2026-09-14 13:40 | invites@bidtrellis.com | estimating@rinconvalleymech.com; lcastillo@rinconvalleymech.com | Invitation to Bid: Flowing Wells Branch Library RTU Replacement - due 10/1 | Bulk | RELEASE | Bid invitations, active platform | HD-20934 | C01 |
| a5ec79b6-d1be-45fc-92f0-9d5b26eae19d | 2026-09-15 08:05 | invites@bidtrellis.com | estimating@rinconvalleymech.com | Bid reminder: Grant Rd Medical Office TI - 14 days remaining | Bulk | RELEASE | Bid invitations, active platform | HD-20934 | C01 |
| d3de06a4-aeaa-4e79-8b85-b28a5c2167e7 | 2026-09-16 09:31 | invites@bidtrellis.com | estimating@rinconvalleymech.com | Invitation to Bid: Houghton Rd Fire Station 2 - Plumbing &amp; HVAC - due 10/6 | Bulk | RELEASE | Bid invitations, active platform | HD-20934 | C01 |
| 5886a3a3-2e2f-4759-a8d3-ee555d58da96 | 2026-09-17 10:18 | invites@bidtrellis.com | estimating@rinconvalleymech.com | Document update: Flowing Wells Branch Library RTU Replacement (3 files) | Bulk | RELEASE | Bid invitations, active platform | HD-20934 | C01 |
| 15c1d862-5536-419c-8542-dbe76f4b3a07 | 2026-09-17 15:02 | invites@bidtrellis.com | lcastillo@rinconvalleymech.com | Pre-bid walk scheduled: Houghton Rd Fire Station 2, 9/24 8:00 AM | Bulk | RELEASE | Bid invitations, active platform | HD-20934 | C01 |
| eb819fec-1be1-47f9-91e2-44a951957e9d | 2026-09-18 07:47 | invites@bidtrellis.com | estimating@rinconvalleymech.com | Invitation to Bid: Vail Cold Storage Expansion - Div 22/23 - due 10/8 | Bulk | RELEASE | Bid invitations, active platform | HD-20934 | C01 |
| 6ea77ded-5a08-4075-8ab0-ff07be06fb2e | 2026-09-17 09:39 | service@cactusfleetupfit.com | dispatch@rinconvalleymech.com | Unit 118 ready for pickup - liftgate repair | Spam | RELEASE | Vehicle repair notice, active partner. Only one held. |   |   |
| fe56e81d-807c-45fc-a37c-a5dcc6dfa328 | 2026-09-18 08:36 | support@catalinacontrols.com | ichavez@rinconvalleymech.com | RE: CC-900 lost schedules after power fail - ticket 7715 | Spam | RELEASE | Support reply, active partner. Only one releasable. |   |   |
| 654a4c87-ee92-4406-a111-ad42d818fc0e | 2026-09-16 13:17 | sales@chollabendhydronics.com | lcastillo@rinconvalleymech.com | Pump selections for Green Valley Clinic central plant | Spam | RELEASE | Requested in ticket. Not in register, so no allow entry. | HD-20969 |   |
| 2cd215b4-2e4e-4b51-9553-677aa1e3c370 | 2026-09-17 09:04 | sales@chollabendhydronics.com | lcastillo@rinconvalleymech.com | RE: Pump selections for Green Valley Clinic central plant - curves | Spam | RELEASE | Requested in ticket. Not in register, so no allow entry. | HD-20969 |   |
| 1c792008-3c67-49a5-a5fa-66a4deb07792 | 2026-09-15 16:05 | reports@copperlinetab.com | job2611@rinconvalleymech.com | Prelim TAB report - Job 2611 AHU-1 thru AHU-4 | Spam | RELEASE | TAB report, active partner. Only one held. |   |   |
| ce8cc1fe-70ff-436f-b5d3-a4b816cd44ef | 2026-09-16 10:26 | quotes@desertaire-supply.com | purchasing@rinconvalleymech.com; lcastillo@rinconvalleymech.com | Quote Q-88240 - VRF branch selectors, lead time 9 wks | Spam | RELEASE | Quote, active partner |   | C03 |
| dca5ef1f-dbd3-4f48-b13a-8fbfbe1c4fe6 | 2026-09-17 14:13 | quotes@desertaire-supply.com | estimating@rinconvalleymech.com | Quote Q-88213 rev 1 - freight added | Spam | RELEASE | Quote, active partner |   | C03 |
| dfebd221-fcbe-4bf9-a614-a848f93c15de | 2026-09-15 04:30 | news@desertmechmonthly.com | ichavez@rinconvalleymech.com | September issue: A2L refrigerant transition checklist | Bulk | RELEASE | Newsletter, requested in ticket | HD-20958 |   |
| 6ef47d8b-1994-4abb-9abd-b25baca99244 | 2026-09-16 12:12 | certs@gilarefrigerant.com | service@rinconvalleymech.com | Reclaim certificate 26-0918 (R-410A, 240 lb) | Spam | RELEASE | Reclaim certificate, active partner. Only one held. |   |   |
| c5771580-1746-4ef0-9895-daadc9409360 | 2026-09-14 19:32 | jarvizu.hvac@gmail.com | hr@rinconvalleymech.com | Application - HVAC Service Technician (req 26-31) | Spam | RELEASE | Job application, PDF resume | HD-20951 |   |
| 837ef291-9f67-445f-a3ce-2cb0f0fbc5d0 | 2026-09-14 20:41 | mpruitt.home@gmail.com | mfox@rinconvalleymech.com | Bonding letter markup | Phish (impersonation user) | RELEASE | Marilyn Pruitt's home address, confirmed in ticket | HD-20944 | C07 |
| 097dc874-0624-4b94-ac90-9f2abebf6d62 | 2026-09-15 21:10 | mpruitt.home@gmail.com | mpruitt@rinconvalleymech.com | print for Weds | Phish (impersonation user) | RELEASE | Marilyn Pruitt's home address, confirmed in ticket | HD-20944 | C07 |
| a4983227-3584-442e-9d7a-93364a8ad321 | 2026-09-17 19:55 | mpruitt.home@gmail.com | mpruitt@rinconvalleymech.com; mfox@rinconvalleymech.com | Fwd: lease on the Park Ave yard | Phish (impersonation user) | RELEASE | Marilyn Pruitt's home address, confirmed in ticket | HD-20944 | C07 |
| ea2c7dca-16eb-4070-9171-2ebb86809941 | 2026-09-14 17:15 | rdelgadillo.tuc@gmail.com | service@rinconvalleymech.com | AC blowing warm at our shop on E 22nd St, need someone this week | Spam | RELEASE | Customer enquiry to service@ |   |   |
| 7929da3d-d938-47cd-a498-fcb3ca09e076 | 2026-09-17 06:40 | tnakai.sheetmetal@gmail.com | hr@rinconvalleymech.com | Sheet metal apprentice - resume attached | Spam | RELEASE | Job application, PDF resume | HD-20951 |   |
| cb5c4849-6f24-4b05-8610-feeaf0f25217 | 2026-09-14 15:36 | transmittals@lindenames.com | job2618@rinconvalleymech.com | Transmittal 014 - Job 2618 IFC mechanical set | Archive rule | RELEASE | Plan set zip, partner marked Y | HD-20966 | C08 |
| ad46ea40-178a-4157-91dc-b320187721eb | 2026-09-16 16:52 | transmittals@lindenames.com | job2618@rinconvalleymech.com; lcastillo@rinconvalleymech.com | Transmittal 015 - Job 2618 revised M-201 thru M-206 | Archive rule | RELEASE | Plan set zip, partner marked Y | HD-20966 | C08 |
| ef173164-0994-40cc-9c39-6b3ebb92a9b8 | 2026-09-18 11:07 | transmittals@lindenames.com | job2618@rinconvalleymech.com | Transmittal 016 - Job 2618 controls sequences and points list | Archive rule | RELEASE | Plan set zip, partner marked Y | HD-20966 | C08 |
| 5dd43878-bb0c-4643-93e6-7657ea0b51c6 | 2026-09-18 15:20 | maintenance@ocotillocourtsmgmt.com | service@rinconvalleymech.com | Unit B-12 swamp cooler to split conversion - can you bid? | Spam | RELEASE | Customer enquiry to service@, photos only |   |   |
| 833e4b0d-71fc-46b3-8f72-7030e9b0b60b | 2026-09-17 14:40 | facilities@ocotillowashusd.org | ichavez@rinconvalleymech.com | Fall break PM schedule - all campuses | Spam | RELEASE | Requested in ticket | HD-20975 |   |
| 117da3ce-18ef-48c7-bbd5-ff82ab34b82e | 2026-09-15 06:02 | ar@oldpueblopipe.com | ap@rinconvalleymech.com | Invoice 311902 from Old Pueblo Pipe &amp; Supply - PO 26-4431 | Phish (spoof external domain) | RELEASE | Invoice through PaperLane, per register | HD-20938 | C04 |
| 98170170-c6b2-4b95-8841-7be4505070d1 | 2026-09-16 06:03 | ar@oldpueblopipe.com | ap@rinconvalleymech.com | Invoice 311951 from Old Pueblo Pipe &amp; Supply - PO 26-4440 | Phish (spoof external domain) | RELEASE | Invoice through PaperLane, per register | HD-20938 | C04 |
| 11e53912-b6aa-459d-8b4e-e9aa85cac4db | 2026-09-17 06:02 | ar@oldpueblopipe.com | ap@rinconvalleymech.com | Credit memo 31206 from Old Pueblo Pipe &amp; Supply - PO 26-4388 | Phish (spoof external domain) | RELEASE | Credit memo through PaperLane, per register | HD-20938 | C04 |
| 9e01fa13-d51f-4085-99d1-70a790d28e35 | 2026-09-18 06:04 | ar@oldpueblopipe.com | ap@rinconvalleymech.com | Invoice 312017 from Old Pueblo Pipe &amp; Supply - PO 26-4452 | Phish (spoof external domain) | RELEASE | Invoice through PaperLane, per register | HD-20938 | C04 |
| d36840f1-bd3f-42f8-8940-224bc4fa07da | 2026-09-19 10:27 | msotelo.plumb@outlook.com | hr@rinconvalleymech.com | req 26-33 Plumbing foreman | Spam | RELEASE | Job application, Word resume | HD-20951 |   |
| b812d29f-df44-4a59-964e-f2e18de828bb | 2026-09-16 17:27 | rfi@pantanoeng.com | job2607@rinconvalleymech.com | RE: RFI 041 - condensate routing at gridline C | Spam | RELEASE | RFI response, active partner. Only one held. |   |   |
| 45459319-446e-48b3-af9a-84f7dd3ee685 | 2026-09-15 12:30 | noreply@paydraw.app | mfox@rinconvalleymech.com | Pay application 6 approved - Kessler-Dunn Builders, Job 2607 | High confidence phish (URL detonation reputation) | RELEASE | PayDraw notice, active platform. Submit, but add no allow entry. | HD-20972 | Submit to Microsoft |
| 767f7a7a-9906-4e50-9cb0-4312ca9021ff | 2026-09-17 12:30 | noreply@paydraw.app | mfox@rinconvalleymech.com | Lien waiver ready to sign - Job 2607 draw 6 | High confidence phish (URL detonation reputation) | RELEASE | PayDraw notice, active platform. Submit, but add no allow entry. | HD-20972 | Submit to Microsoft |
| 8ea4db9f-3206-42ea-b180-4853b2733d73 | 2026-09-17 08:02 | statements@pimafastener.com | ap@rinconvalleymech.com | August statement - account 10442 | Spam | RELEASE | Account statement, active partner. Only one held. |   |   |
| 2ffd722c-d276-4746-8b6e-0895506d0607 | 2026-09-14 05:00 | safety@rinconvalleymech.com | ichavez@rinconvalleymech.com | Training due in 7 days: Refrigerant Handling Refresher | Phish (spoof intra-org) | RELEASE | Trailhead training notice, approved to send as us | HD-20947 | C05 |
| 9bb4860c-765c-45df-8da2-8eeec5c6bc5c | 2026-09-14 05:00 | safety@rinconvalleymech.com | warehouse@rinconvalleymech.com | Training due in 7 days: Forklift Operator Recertification | Phish (spoof intra-org) | RELEASE | Trailhead training notice, approved to send as us | HD-20947 | C05 |
| 79143605-83ee-42ba-8d45-57eb555fce87 | 2026-09-15 05:00 | safety@rinconvalleymech.com | kweber@rinconvalleymech.com | Training assigned: Heat Illness Prevention 2026 | Phish (spoof intra-org) | RELEASE | Trailhead training notice, approved to send as us | HD-20947 | C05 |
| 62ae4e17-9e2a-44cc-99b4-30bdc0c14b86 | 2026-09-15 05:00 | safety@rinconvalleymech.com | cbutler@rinconvalleymech.com | Training assigned: Heat Illness Prevention 2026 | Phish (spoof intra-org) | RELEASE | Trailhead training notice, approved to send as us | HD-20947 | C05 |
| d1efee65-7769-4805-8e10-83e3349c3050 | 2026-09-17 05:00 | safety@rinconvalleymech.com | dispatch@rinconvalleymech.com | Training assigned: Heat Illness Prevention 2026 | Phish (spoof intra-org) | RELEASE | Trailhead training notice, approved to send as us | HD-20947 | C05 |
| f8ff679b-b746-4a95-99fa-ddf74022c388 | 2026-09-18 14:30 | safety@rinconvalleymech.com | thill@rinconvalleymech.com | Weekly completion report - week of 9/14 | Phish (spoof intra-org) | RELEASE | Trailhead training notice, approved to send as us | HD-20947 | C05 |
| 2765b1e5-35b7-4b86-8975-160296be5a65 | 2026-09-15 11:22 | orders@rinconvalleymetals.com | purchasing@rinconvalleymech.com | Order ack 55218 - 24ga spiral duct, Job 2607 | Phish (impersonation domain) | RELEASE | Order acknowledgement, active partner. Not a lookalike. |   | C06 |
| 92e153dc-c2eb-4386-a6cb-fa5e5573ad72 | 2026-09-18 09:15 | orders@rinconvalleymetals.com | purchasing@rinconvalleymech.com | Order ack 55240 - plenum boxes, Job 2618 | Phish (impersonation domain) | RELEASE | Order acknowledgement, active partner. Not a lookalike. |   | C06 |
| e3c132b0-84e1-4532-90ab-400ef6373e3a | 2026-09-16 14:48 | shop@rinconvalleymetals.com | job2607@rinconvalleymech.com; purchasing@rinconvalleymech.com | Fitting tickets ready for pickup - Job 2607 | Phish (impersonation domain) | RELEASE | Fitting tickets, active partner. Not a lookalike. |   | C06 |
| 22eb1959-ff39-433a-ba75-ad7dc4171f80 | 2026-09-15 07:50 | office@sabinopediatricdental.com | service@rinconvalleymech.com | Request for maintenance agreement quote - 3 rooftop units | Spam | RELEASE | Customer enquiry to service@ |   |   |
| d33a6e2c-78fd-4c9b-934e-e39a87564515 | 2026-09-16 08:44 | plans@sandariobuilders.com | estimating@rinconvalleymech.com | Plan set - Ajo Way Warehouse shell, for pricing | Archive rule | RELEASE | Plan set zip, partner marked Y. Only one held. |   |   |
| 5b8cb981-880f-463d-bcfe-68cfbc49d56f | 2026-09-14 09:48 | dispatch@santaritacrane.com | job2607@rinconvalleymech.com | Pick confirmation Sat 9/19 - 90T, Job 2607 RTU set | Spam | RELEASE | Crane pick confirmation, active partner. Only one held. |   |   |
| 23c00a02-ee67-48f1-a1bd-9ca975bbeb65 | 2026-09-18 13:58 | envelopes@signharbor.com | thill@rinconvalleymech.com | Completed: Offer letter - Sheet Metal Journeyman | Bulk | RELEASE | Signed offer letter, active platform. Only one held. |   |   |
| 84a7df7d-b729-4b23-a575-ddaaed713dc1 | 2026-09-17 11:44 | office@stgerardtucson.org | service@rinconvalleymech.com | Water heater leaking in the kitchen | Spam | RELEASE | Customer enquiry to service@, photo only |   |   |
| 94c5e36a-40eb-4873-b6ae-d8a18a148073 | 2026-09-14 16:20 | addenda@swplanvault.com | estimating@rinconvalleymech.com | Addendum 2 posted - Marana Operations Center Phase 1 | Bulk | RELEASE | Plan room notice, active platform |   | C02 |
| 6c0d76f7-9f36-4be4-b72e-c7e64723d392 | 2026-09-16 06:58 | addenda@swplanvault.com | estimating@rinconvalleymech.com | New project in your trade: Green Valley Clinic Central Plant | Bulk | RELEASE | Plan room notice, active platform |   | C02 |
| 485efae9-f099-42c1-9776-25cb7fb794f5 | 2026-09-17 16:21 | addenda@swplanvault.com | estimating@rinconvalleymech.com | Addendum 3 posted - Marana Operations Center Phase 1 | Bulk | RELEASE | Plan room notice, active platform |   | C02 |
| c8d4b3e6-fb9a-4b52-935e-d3a2bdae3aca | 2026-09-18 16:20 | addenda@swplanvault.com | estimating@rinconvalleymech.com | Bid date change - Green Valley Clinic Central Plant now 10/13 | Bulk | RELEASE | Plan room notice, active platform |   | C02 |
| 03dc475e-eaf5-43ee-ad70-b09cbbe78144 | 2026-09-16 06:11 | billing@tanqueverdeinsul.com | ap@rinconvalleymech.com | Invoice TV-7730 from Tanque Verde Insulation - Job 2611 | Phish (spoof external domain) | RELEASE | Invoice through PaperLane, per register. Only one held. |   |   |
| cd8e891d-62d7-4e6b-8b73-ac24d0030efa | 2026-09-15 10:09 | docs@vegaaltacontractors.com | job2611@rinconvalleymech.com | Job 2611 - ASI 07 drawings | Archive rule | RELEASE | Plan set zip, partner marked Y |   | C09 |
| ac862c2f-fdde-46a5-916e-bc6006b14bbb | 2026-09-17 13:33 | docs@vegaaltacontractors.com | job2611@rinconvalleymech.com | Job 2611 - coordination model export wk 38 | Archive rule | RELEASE | Plan set zip, partner marked Y |   | C09 |
| 22acd1d9-e523-47b7-9200-2bc3e235f051 | 2026-09-15 20:18 | dkendrick.weld@yahoo.com | hr@rinconvalleymech.com | Applying for pipefitter/welder position | Spam | RELEASE | Job application, Word and PDF | HD-20951 |   |

… (100 more rows in the original file)

**Sheet: Bank changes - Margaret**

| Bank changes for the Controller to check |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Call each partner at the phone number on file, not a number from the message. Then tell IT to release or delete. Both messages stay in quarantine until then. Change no bank details before the call. |   |   |   |   |   |   |   |   |   |
| Partner | Phone on file | Phone last checked | Received (Tucson time) | From | Recipients | Subject | Ticket | Quarantine expires | Result of call: release or delete |
| Arroyo Equipment Rental (P-1020) | 520-555-0134 | 4/4/2026 | 2026-09-16 10:55 | ar@arroyorents.com | ap@rinconvalleymech.com | Change of remittance bank details effective 10/01/2026 | HD-20960 | 2026-10-16 10:55 |   |
| Sonoita Water Treatment (P-1261) | 520-555-0172 | 9/11/2026 | 2026-09-18 10:32 | accounting@sonoitawater.com | ap@rinconvalleymech.com; cbutler@rinconvalleymech.com | New ACH instructions - please update your records |   | 2026-10-18 10:32 |   |
| Fake bank changes, for information |   |   |   |   |   |   |   |   |   |
| These are not from the partner or employee they name. IT is deleting them. No call is needed. |   |   |   |   |   |   |   |   |   |
| Pretends to be | Sent from |   | Received (Tucson time) | Why it is fake | Recipients | Subject |   |   |   |
| Old Pueblo Pipe &amp; Supply | ar@oldpueblopipes.com |   | 2026-09-15 10:14 | Extra "s" in the domain. The real one is oldpueblopipe.com. | ap@rinconvalleymech.com | RE: Past due invoices - our banking information has changed |   |   |   |
| Old Pueblo Pipe &amp; Supply | ar@oldpueblopipes.com |   | 2026-09-16 09:52 | Extra "s" in the domain. The real one is oldpueblopipe.com. | cbutler@rinconvalleymech.com | RE: RE: Past due invoices - please confirm bank update today |   |   |   |
| Lars Castillo | lars.castillo.az@outlook.com |   | 2026-09-18 18:22 | Not an address Lars has confirmed. Asks payroll to change his direct deposit. | payroll@rinconvalleymech.com | Direct deposit change before next payday |   |   |   |

**Sheet: Ticket answers**

| Suggested answers for the tickets |   |   |   |   |   |
|---|---|---|---|---|---|
| Ticket | Requester | Summary | Messages in this review | When to send | Answer |
| HD-20931 | Crystal Butler | Voicemail in quarantine | DELETE 1 | After delete | That was not a real voicemail. The same fake went to six of our mailboxes with a web page attached. We have deleted it and are blocking the sender. If you are expecting a vendor, please call them. |
| HD-20934 | Lars Castillo | BidTrellis invites not reaching estimating | RELEASE 6, NONE 1 | After the script runs | The six BidTrellis messages still held from last week are released to the people they were sent to. Grant Rd went out on 9/14. BidTrellis invitations are now allowed, so they should come straight through. |
| HD-20938 | Crystal Butler | Old Pueblo Pipe invoices missing | RELEASE 4, NONE 1 | After the script runs | Invoices 311902, 311951 and 312017 and credit memo 31206 are released. 311874 went out on 9/14. Old Pueblo's invoices through PaperLane are now allowed. Separately, two messages asking you to change Old Pueblo's bank details came from oldpueblopipes.com, with an extra "s". They are fake and deleted. |
| HD-20940 | Kai Weber | Walk-up: purchasing waiting on Desertaire quote | NONE 1 | Closed, no answer needed | Q-88213 was released on 9/14. Tonight's script also fixes the filter (C03). |
| HD-20944 | Marilyn Pruitt | My own email from home is being blocked | RELEASE 3 | After the script runs | Your three messages from mpruitt.home@gmail.com are released: the bonding letter, the 9/16 agenda and the Park Ave lease. That address is now allowed. Someone else wrote to four staff as you from mpruitt.office@gmail.com. Those are deleted and the address is blocked. |
| HD-20947 | Tamika Hill | Safety training reminders not showing up | RELEASE 6 | After the script runs | Last week's six Trailhead messages are released, including the Heat Illness Prevention assignments. Trailhead is now allowed to send as safety@, so reminders should arrive normally before 9/30. |
| HD-20951 | Tamika Hill | Applicants going to quarantine | RELEASE 4, LEAVE 1 | After release | Four applications are released: Arvizu, Nakai, Sotelo and Danielle K. A fifth, from Chris B (cb.hvacpro@gmail.com), only links to a resume, so it stays held. If you are interested, ask him to send a PDF or Word file. We cannot allow all of gmail.com. Anyone can use it, including the person posing … |
| HD-20953 | Ingrid Chavez | Catalina Controls update file | DELETE 1 | Today, needed by 9/24 | We never release program files from email. The sender is genuine, so please ask Catalina to upload the CC-900 updater at drop.rinconvalleymech.com, where it is scanned. Their 9/18 reply about lost schedules is released. |
| HD-20958 | Ingrid Chavez | Trade newsletter | RELEASE 1 | After release | The September issue is released. Later issues may be held again. Open a ticket if you want one released. |
| HD-20960 | Crystal Butler | Release Arroyo Rental letter | REFER 1 | Today | We are not releasing this yet. Any bank change has to be checked first, so Margaret is calling Arroyo at the number on file. Please do not change their bank details until she tells you. |
| HD-20963 | Lars Castillo | Kessler-Dunn RFP | DELETE 3 | After delete | This is not from Kessler-Dunn. It came from kesslerdunn-bids.com and their real domain is kesslerdunn.com. All three copies are deleted and the domain is being blocked. To check for a real RFP, call them at 520-555-0171. |
| HD-20966 | Lars Castillo | Linden &amp; Ames drawings never arrive | RELEASE 3 | After the script runs | Transmittals 014, 015 and 016 on 2618 are released to the job mailbox. 015 has revised M-201 to M-206, so please check the sleeve layout against it. Zip files from Linden &amp; Ames now come straight through. |
| HD-20969 | Lars Castillo | New pump rep - Cholla Bend Hydronics | RELEASE 2 | After release | Both Cholla Bend emails are released, with the selections and the curves. We can only allow senders in the partner register, and Cholla Bend is not in it. If we will be buying from them, ask Accounting to add them. Until then, open a ticket if anything is missing. |
| HD-20972 | Margaret Fox | PayDraw notices | RELEASE 2 | Today, waiver due Wednesday 9/23 | Both PayDraw notices are released: the pay app 6 approval and the draw 6 lien waiver. Microsoft wrongly marked them as high confidence phish and we cannot set an exception for that. We have reported it. The next one may be held too, so tell us when you expect it. |
| HD-20975 | Ingrid Chavez | School district schedule | RELEASE 1 | After release | The fall break PM schedule from Ocotillo Wash is released to your inbox. |
