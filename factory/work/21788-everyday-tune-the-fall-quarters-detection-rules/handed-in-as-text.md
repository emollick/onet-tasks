# What the team of AIs handed in, as text

[Back](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## analytics\_rules\_2026-12-14.yaml

[Open the file](output/analytics_rules_2026-12-14.yaml) · YAML, 27 KB

```
# Valley Share Services, LLC
# Analytics rule pack, Microsoft Sentinel, kind Scheduled
# Exported from the repository 2026-12-08 by Earl Zhou
# Same pack goes to all five member workspaces.
# Watchlist "KnownInfra" is in every workspace: the full known infrastructure register, same column names, Ref is the SearchKey.
# The watchlist is refreshed every Friday night. Watchlist values arrive as text.
# Updated 2026-12-11, September to November 2026 tuning pass. Nine rules changed, five as they were. Replaces the 2026-12-08 pack.

---
# VSS-ID-001 history
#   1.0.0 2025-03-18 first version
#   1.1.0 2025-09-10 threshold 5 to 10, branch offices were tripping it
#   1.2.0 2026-12-11 separate thresholds. Outside addresses 10 to 6, the November slow spray (INC-2026-018) stayed under 10.
#     Registered branch addresses 10 to 15, except PL and SQ which stay at 10 (small offices, no noise there)
#     Looks back two hours and counts the last full clock hour, so a round is never split between two runs
id: 4462ebfc-5f91-4ef0-9cfb-ac6e7687a66e
name: VSS-ID-001 Password spray from single IP
description: Failed sign-ins to six or more accounts from one outside address inside a clock hour. Registered branch addresses have their own threshold, 15, or 10 at PL and SQ.
version: 1.2.0
kind: Scheduled
enabled: true
severity: Medium
requiredDataConnectors:
  - connectorId: AzureActiveDirectory
    dataTypes: ["SigninLogs"]
queryFrequency: PT1H
queryPeriod: PT2H
triggerOperator: gt
triggerThreshold: 0
tactics: [CredentialAccess]
relevantTechniques: [T1110.003]
query: |
  let outsideThreshold = 6;
  let branchThreshold = 15;
  let smallBranchThreshold = 10;
  // Counts the last full clock hour, whatever minute the rule runs at. Needs queryPeriod PT2H
  let HourEnd = bin(now(), 1h);
  // Once ReviewBy has passed, or if the row is missing, a branch address is held to the outside threshold
  let BranchEgress = _GetWatchlist("KnownInfra")
      | where Type == "Branch egress IP" and Status == "Active" and todatetime(ReviewBy) + 1d > now()
      | where isnotempty(Value)
      | summarize BranchRef = take_any(tostring(Ref)), BranchMember = take_any(tostring(Member)) by IPAddress = tostring(Value);
  SigninLogs
  | where TimeGenerated >= HourEnd - 1h and TimeGenerated < HourEnd
  | where ResultType in ("50126", "50053", "50055")
  | summarize DistinctAccounts = dcount(UserPrincipalName), FailedAttempts = count(), Accounts = make_set(UserPrincipalName, 50)
      by IPAddress, ASN = AutonomousSystemNumber, Location, HourStart = bin(TimeGenerated, 1h)
  | lookup kind=leftouter BranchEgress on IPAddress
  | extend Threshold = case(isempty(BranchRef), outsideThreshold, BranchMember in ("PL", "SQ"), smallBranchThreshold, branchThreshold)
  | where DistinctAccounts >= Threshold
entityMappings:
  - entityType: IP
    fieldMappings:
      - identifier: Address
        columnName: IPAddress
customDetails:
  DistinctAccounts: DistinctAccounts
  FailedAttempts: FailedAttempts
  ASN: ASN
  Location: Location
eventGroupingSettings:
  aggregationKind: AlertPerResult
incidentConfiguration:
  createIncident: true
---
# VSS-ID-002 history
#   1.0.0 2025-03-18 first version, called "Foreign sign-in"
#   1.0.1 2026-02-11 renamed. Carrier ASNs put on the register, rule itself not changed
#   1.1.0 2026-12-11 leaves out company devices with MFA on a registered Canadian carrier. All conditions must match,
#     a device we do not manage still alerts on the same carrier
id: ad38835e-ddd6-4f55-afa7-3207237751aa
name: VSS-ID-002 Sign-in from outside the United States
description: Successful sign-in where the address is not in the US. Leaves out a compliant device with MFA satisfied, in Canada, on a carrier that is Active in the known infrastructure register.
version: 1.1.0
kind: Scheduled
enabled: true
severity: Medium
requiredDataConnectors:
  - connectorId: AzureActiveDirectory
    dataTypes: ["SigninLogs"]
queryFrequency: PT1H
queryPeriod: PT1H
triggerOperator: gt
triggerThreshold: 0
tactics: [InitialAccess]
relevantTechniques: [T1078.004]
query: |
  let CarrierASN = _GetWatchlist("KnownInfra")
      | where Type == "Carrier ASN" and Status == "Active" and todatetime(ReviewBy) + 1d > now()
      | where isnotempty(Value)
      | project AsnText = tostring(Value)
      | distinct AsnText;
  SigninLogs
  | where ResultType == "0"
  | where isnotempty(Location) and Location != "US"
  | extend ASN = toint(AutonomousSystemNumber), City = tostring(LocationDetails.city),
      DeviceCompliant = tobool(DeviceDetail.isCompliant), MFA = iff(AuthenticationRequirement == "multiFactorAuthentication", "satisfied", "not required")
  // Applied before the summarize, so a second sign-in from an unmanaged device at the same address still alerts
  | where not(Location == "CA" and tostring(ASN) in (CarrierASN) and coalesce(DeviceCompliant, false) and MFA == "satisfied")
  | summarize arg_min(TimeGenerated, *) by UserPrincipalName, IPAddress
  | project TimeGenerated, UserPrincipalName, IPAddress, Location, City, ASN, DeviceCompliant, MFA, App = AppDisplayName
entityMappings:
  - entityType: Account
    fieldMappings:
      - identifier: FullName
        columnName: UserPrincipalName
  - entityType: IP
    fieldMappings:
      - identifier: Address
        columnName: IPAddress
customDetails:
  Location: Location
  City: City
  ASN: ASN
  DeviceCompliant: DeviceCompliant
  MFA: MFA
  App: App
eventGroupingSettings:
  aggregationKind: AlertPerResult
incidentConfiguration:
  createIncident: true
---
# VSS-ID-003 history
#   1.0.0 2025-06-02 first version
id: 76b67451-80b6-4386-969c-803601a5ba50
name: VSS-ID-003 Repeated MFA denials
description: Five or more denied or ignored MFA prompts for one user inside an hour.
version: 1.0.0
kind: Scheduled
enabled: true
severity: High
requiredDataConnectors:
  - connectorId: AzureActiveDirectory
    dataTypes: ["SigninLogs"]
queryFrequency: PT1H
queryPeriod: PT1H
triggerOperator: gt
triggerThreshold: 0
tactics: [CredentialAccess]
relevantTechniques: [T1621]
query: |
  SigninLogs
  | where ResultType == "500121"
  | summarize Denials = count(), Addresses = make_set(IPAddress, 10) by UserPrincipalName, bin(TimeGenerated, 1h)
  | where Denials >= 5
entityMappings:
  - entityType: Account
    fieldMappings:
      - identifier: FullName
        columnName: UserPrincipalName
customDetails:
  Denials: Denials
eventGroupingSettings:
  aggregationKind: AlertPerResult
incidentConfiguration:
  createIncident: true
---
# VSS-ID-004 history
#   1.0.0 2025-03-18 first version
#   1.0.1 2025-07-21 added Set-InboxRule
#   2.0.0 2026-12-11 rewritten. Alerts only on rules that send mail out, delete it, hide it, look for money words
#     or have a throwaway name. Plain sorting rules no longer alert
id: 558298e2-14b0-44d7-9acd-8acde5f6db1d
name: VSS-ID-004 Inbox rule created or changed
description: New or edited inbox rule that forwards or redirects mail, deletes it, moves it to a folder people rarely open, looks for money words, or has a throwaway name.
version: 2.0.0
kind: Scheduled
enabled: true
severity: Medium
requiredDataConnectors:
  - connectorId: Office365
    dataTypes: ["OfficeActivity (Exchange)"]
queryFrequency: PT1H
queryPeriod: PT1H
triggerOperator: gt
triggerThreshold: 0
tactics: [DefenseEvasion, Collection]
relevantTechniques: [T1564.008, T1114.003]
query: |
  let hideFolders = dynamic(["RSS Feeds", "RSS Subscriptions", "Conversation History", "Deleted Items", "Junk Email", "Archive", "Sync Issues"]);
  let moneyWords = dynamic(["invoice", "invoices", "wire", "wires", "payment", "payments", "remittance", "direct deposit"]);
  OfficeActivity
  | where OfficeWorkload == "Exchange" and Operation in ("New-InboxRule", "Set-InboxRule")
  | mv-apply p = todynamic(Parameters) on (summarize Params = make_bag(bag_pack(tostring(p.Name), tostring(p.Value))))
  | extend RuleName = tostring(Params.Name), SubjectContains = tostring(Params.SubjectContainsWords), From = tostring(Params.From),
      MoveToFolder = tostring(Params.MoveToFolder), DeleteMessage = tostring(Params.DeleteMessage), ForwardTo = tostring(Params.ForwardTo),
      RedirectTo = tostring(Params.RedirectTo), ForwardAsAttachmentTo = tostring(Params.ForwardAsAttachmentTo), SoftDelete = tostring(Params.SoftDeleteMessage),
      OtherWords = strcat(tostring(Params.SubjectOrBodyContainsWords), ";", tostring(Params.BodyContainsWords))
  | extend AlertReason = case(
      isnotempty(strcat(ForwardTo, RedirectTo, ForwardAsAttachmentTo)), "Sends mail to another address",
      DeleteMessage =~ "True" or SoftDelete =~ "True", "Deletes mail",
      MoveToFolder has_any (hideFolders), "Moves mail to a folder people rarely open",
      strcat(SubjectContains, ";", OtherWords) has_any (moneyWords), "Looks for money words",
      isnotempty(RuleName) and (strlen(trim(@"\s+", RuleName)) <= 2 or not(RuleName matches regex @"[A-Za-z0-9]")), "Throwaway rule name",
      "")
  | where isnotempty(AlertReason)
  | project TimeGenerated, UserId, ClientIP, Operation, RuleName, SubjectContains, From, MoveToFolder, DeleteMessage, ForwardTo, RedirectTo, ForwardAsAttachmentTo, AlertReason
entityMappings:
  - entityType: Account
    fieldMappings:
      - identifier: FullName
        columnName: UserId
customDetails:
  Operation: Operation
  RuleName: RuleName
  SubjectContains: SubjectContains
  From: From
  MoveToFolder: MoveToFolder
  DeleteMessage: DeleteMessage
  ForwardTo: ForwardTo
  RedirectTo: RedirectTo
  ForwardAsAttachmentTo: ForwardAsAttachmentTo
  AlertReason: AlertReason
eventGroupingSettings:
  aggregationKind: AlertPerResult
incidentConfiguration:
  createIncident: true
---
# VSS-ID-005 history
#   1.0.0 2025-03-18 first version
id: b339a476-9ddc-46f8-afb6-fbfe8de4ab47
name: VSS-ID-005 Privileged directory role assigned
description: Any user given or activating a privileged Entra role.
version: 1.0.0
kind: Scheduled
enabled: true
severity: High
requiredDataConnectors:
  - connectorId: AzureActiveDirectory
    dataTypes: ["AuditLogs"]
queryFrequency: PT1H
queryPeriod: PT1H
triggerOperator: gt
triggerThreshold: 0
tactics: [PrivilegeEscalation]
relevantTechniques: [T1098.003]
query: |
  AuditLogs
  | where OperationName has "Add member to role" and Result == "success"
  | extend Actor = tostring(InitiatedBy.user.userPrincipalName), Target = tostring(TargetResources[0].userPrincipalName),
      Role = tostring(TargetResources[0].modifiedProperties[1].newValue)
  | where Role has_any ("Global Administrator", "User Administrator", "Exchange Administrator", "Security Administrator", "Intune Administrator")
  | project TimeGenerated, Actor, Target, Role, Operation = OperationName
entityMappings:
  - entityType: Account
    fieldMappings:
      - identifier: FullName
        columnName: Actor
customDetails:
  Role: Role
  Target: Target
  Operation: Operation
eventGroupingSettings:
  aggregationKind: AlertPerResult
incidentConfiguration:
  createIncident: true
---
# VSS-EP-001 history
#   1.0.0 2025-04-02 first version
#   1.1.0 2026-12-11 leaves out registered management programs: full path, valid signature, and either SYSTEM
#     (programs registered for every machine) or the registered host
id: 2b5ebaa0-6107-4dc3-ba6a-ce6c0a78250f
name: VSS-EP-001 Encoded PowerShell command
description: PowerShell started with an encoded command. Leaves out management programs that are Active in the known infrastructure register, matched on full path, valid signature and account or host.
version: 1.1.0
kind: Scheduled
enabled: true
severity: High
requiredDataConnectors:
  - connectorId: MicrosoftThreatProtection
    dataTypes: ["DeviceProcessEvents"]
queryFrequency: PT1H
queryPeriod: PT1H
triggerOperator: gt
triggerThreshold: 0
tactics: [Execution]
relevantTechniques: [T1059.001]
query: |
  let MgmtProcess = _GetWatchlist("KnownInfra")
      | where Type == "Management process" and Status == "Active" and todatetime(ReviewBy) + 1d > now()
      | where isnotempty(Value)
      | project MgmtPath = tolower(tostring(Value)), MgmtHost = tolower(tostring(PairedHost)), MgmtMember = tostring(Member);
  // A row with no host counts for every machine only when it is registered for ALL members
  let AnyHostPath = MgmtProcess | where isempty(MgmtHost) and MgmtMember == "ALL" | distinct MgmtPath;
  let HostPath = MgmtProcess | where isnotempty(MgmtHost) | project PairKey = strcat(MgmtPath, "|", MgmtHost)
      | distinct PairKey;
  DeviceProcessEvents
  | where FileName in~ ("powershell.exe", "pwsh.exe")
  | where ProcessCommandLine matches regex @"(?i)\s-e(nc|ncodedcommand|c)?\s+[A-Za-z0-9+/=]{20,}"
  | extend Decoded = base64_decode_tostring(extract(@"([A-Za-z0-9+/=]{20,})", 1, ProcessCommandLine))
  | extend ParentKey = tolower(InitiatingProcessFolderPath), HostKey = tolower(tostring(split(DeviceName, ".")[0]))
  | where not(InitiatingProcessSignatureStatus =~ "Valid" and AccountName =~ "SYSTEM" and ParentKey in (AnyHostPath))
  | where not(InitiatingProcessSignatureStatus =~ "Valid" and strcat(ParentKey, "|", HostKey) in (HostPath))
  | project TimeGenerated, DeviceName, ProcessUser = AccountName, ParentPath = InitiatingProcessFolderPath,
      ParentSignature = InitiatingProcessSignatureStatus, Decoded
entityMappings:
  - entityType: Account
    fieldMappings:
      - identifier: FullName
        columnName: ProcessUser
  - entityType: Host
    fieldMappings:
      - identifier: HostName
        columnName: DeviceName
customDetails:
  ParentPath: ParentPath
  ParentSignature: ParentSignature
  ProcessUser: ProcessUser
  Decoded: Decoded
eventGroupingSettings:
  aggregationKind: AlertPerResult
incidentConfiguration:
  createIncident: true
---
# VSS-EP-002 history
#   1.0.0 2025-04-02 first version
#   1.1.0 2026-12-11 leaves out the registered backup and scanner accounts, only from their registered host and address
id: f3868254-73b7-4490-b23b-2cc4b4174a67
name: VSS-EP-002 Account logon to many hosts
description: One account logging on to eight or more machines inside an hour from one source. Leaves out backup and scanner accounts that are Active in the known infrastructure register, only from their own host and address.
version: 1.1.0
kind: Scheduled
enabled: true
severity: High
requiredDataConnectors:
  - connectorId: WindowsSecurityEvents
    dataTypes: ["SecurityEvent"]
queryFrequency: PT1H
queryPeriod: PT1H
triggerOperator: gt
triggerThreshold: 0
tactics: [LateralMovement]
relevantTechniques: [T1021.002]
query: |
  let ServiceAccount = _GetWatchlist("KnownInfra")
      | where Type == "Service account" and Status == "Active" and todatetime(ReviewBy) + 1d > now()
      // Not the core batch account, which has no reason to reach many machines
      | where Purpose startswith "Backup jobs" or Purpose startswith "Credentialed scan"
      | where isnotempty(Value) and isnotempty(PairedHost) and isnotempty(PairedIP)
      | project PairKey = tolower(strcat(Value, "|", PairedHost, "|", PairedIP))
      | distinct PairKey;
  SecurityEvent
  | where EventID == 4624 and LogonType in (3, 10)
  | where TargetUserName !endswith "$"
  | summarize DistinctHosts = dcount(Computer), Hosts = make_set(Computer, 60) by TargetUserName, SourceHost = WorkstationName, SourceIP = IpAddress, LogonType, bin(TimeGenerated, 1h)
  | where DistinctHosts >= 8
  | where tolower(strcat(TargetUserName, "|", tostring(split(SourceHost, ".")[0]), "|", SourceIP)) !in (ServiceAccount)
entityMappings:
  - entityType: Account
    fieldMappings:
      - identifier: FullName
        columnName: TargetUserName
  - entityType: Host
    fieldMappings:
      - identifier: HostName
        columnName: SourceHost
  - entityType: IP
    fieldMappings:
      - identifier: Address
        columnName: SourceIP
customDetails:
  DistinctHosts: DistinctHosts
  LogonType: LogonType
  SourceHost: SourceHost
  SourceIP: SourceIP
eventGroupingSettings:
  aggregationKind: AlertPerResult
incidentConfiguration:
  createIncident: true
---
# VSS-EP-003 history
#   1.0.0 2025-04-02 first version
id: 2b1e1885-283b-43a6-ac2e-a417b99de255
name: VSS-EP-003 Local Administrators group changed
description: Member added to the local Administrators group.
version: 1.0.0
kind: Scheduled
enabled: true
severity: Medium
requiredDataConnectors:
  - connectorId: WindowsSecurityEvents
    dataTypes: ["SecurityEvent"]
queryFrequency: PT1H
queryPeriod: PT1H
triggerOperator: gt
triggerThreshold: 0
tactics: [Persistence]
relevantTechniques: [T1098]
query: |
  SecurityEvent
  | where EventID == 4732 and TargetUserName == "Administrators"
  | project TimeGenerated, Computer, Account = SubjectUserName, Group = TargetUserName, MemberAdded = iff(isempty(MemberName) or MemberName == "-", MemberSid, MemberName)
entityMappings:
  - entityType: Account
    fieldMappings:
      - identifier: FullName
        columnName: Account
  - entityType: Host
    fieldMappings:
      - identifier: HostName
        columnName: Computer
customDetails:
  Group: Group
  MemberAdded: MemberAdded
eventGroupingSettings:
  aggregationKind: AlertPerResult
incidentConfiguration:
  createIncident: true
---
# VSS-EP-004 history
#   1.0.0 2025-11-05 first version. Test fired at all five members the same day
id: 21e6a46f-1c67-4ea9-8d24-3a163cee5e2c
name: VSS-EP-004 Ransomware canary file touched
description: Any change to a hidden canary file on a file server.
version: 1.0.0
kind: Scheduled
enabled: true
severity: High
requiredDataConnectors:
  - connectorId: MicrosoftThreatProtection
    dataTypes: ["DeviceFileEvents"]
queryFrequency: PT5M
queryPeriod: PT5M
triggerOperator: gt
triggerThreshold: 0
tactics: [Impact]
relevantTechniques: [T1486]
query: |
  DeviceFileEvents
  | where FileName startswith "~vss_canary" or PreviousFileName startswith "~vss_canary"
  | where ActionType in ("FileModified", "FileRenamed", "FileDeleted")
  | project TimeGenerated, DeviceName, Account = InitiatingProcessAccountName, FolderPath, FileName, ActionType, InitiatingProcessFileName
entityMappings:
  - entityType: Account
    fieldMappings:
      - identifier: FullName
        columnName: Account
  - entityType: Host
    fieldMappings:
      - identifier: HostName
        columnName: DeviceName
customDetails:
  FolderPath: FolderPath
  FileName: FileName
  ActionType: ActionType
eventGroupingSettings:
  aggregationKind: AlertPerResult
incidentConfiguration:
  createIncident: true
---
# VSS-NW-001 history
#   1.0.0 2025-05-14 first version
#   1.1.0 2026-12-11 leaves out registered vulnerability scanners, host name and address together. Retired ones still alert
id: fdb119a9-ec80-4bdf-9f29-65b3819ad93b
name: VSS-NW-001 Internal port scan
description: One internal address reaching 100 or more host and port pairs inside an hour. Leaves out vulnerability scanners that are Active in the known infrastructure register, matched on host name and address.
version: 1.1.0
kind: Scheduled
enabled: true
severity: Medium
requiredDataConnectors:
  - connectorId: CefAma
    dataTypes: ["CommonSecurityLog"]
queryFrequency: PT1H
queryPeriod: PT1H
triggerOperator: gt
triggerThreshold: 0
tactics: [Discovery]
relevantTechniques: [T1046]
query: |
  let Scanner = _GetWatchlist("KnownInfra")
      | where Type == "Vulnerability scanner" and Status == "Active" and todatetime(ReviewBy) + 1d > now()
      | where isnotempty(PairedHost) and isnotempty(PairedIP)
      | project PairKey = tolower(strcat(PairedHost, "|", PairedIP))
      | distinct PairKey;
  CommonSecurityLog
  | where ipv4_is_private(SourceIP) and ipv4_is_private(DestinationIP)
  | summarize DistinctTargets = dcount(strcat(DestinationIP, ":", DestinationPort)), SourceHost = take_any(SourceHostName) by SourceIP, bin(TimeGenerated, 1h)
  | where DistinctTargets >= 100
  | where tolower(strcat(tostring(split(SourceHost, ".")[0]), "|", SourceIP)) !in (Scanner)
entityMappings:
  - entityType: Host
    fieldMappings:
      - identifier: HostName
        columnName: SourceHost
  - entityType: IP
    fieldMappings:
      - identifier: Address
        columnName: SourceIP
customDetails:
  DistinctTargets: DistinctTargets
eventGroupingSettings:
  aggregationKind: AlertPerResult
incidentConfiguration:
  createIncident: true
---
# VSS-NW-002 history
#   1.0.0 2025-05-14 first version
#   1.1.0 2026-12-11 leaves out registered backup copies and vendor transfers: destination, host and address together
id: b03da701-c632-476a-9036-3c5f972651da
name: VSS-NW-002 Large outbound transfer
description: More than 500 MB sent to one outside destination inside an hour. Leaves out backup copies and vendor transfers that are Active in the known infrastructure register, matched on destination, host name and address.
version: 1.1.0
kind: Scheduled
enabled: true
severity: Medium
requiredDataConnectors:
  - connectorId: CefAma
    dataTypes: ["CommonSecurityLog"]
queryFrequency: PT1H
queryPeriod: PT1H
triggerOperator: gt
triggerThreshold: 0
tactics: [Exfiltration]
relevantTechniques: [T1567.002, T1048]
query: |
  let KnownTransfer = _GetWatchlist("KnownInfra")
      | where Type in ("Storage destination", "Vendor transfer") and Status == "Active" and todatetime(ReviewBy) + 1d > now()
      | where isnotempty(Value) and isnotempty(PairedHost) and isnotempty(PairedIP)
      | project PairKey = tolower(strcat(Value, "|", PairedHost, "|", PairedIP))
      | distinct PairKey;
  CommonSecurityLog
  | where ipv4_is_private(SourceIP) and not(ipv4_is_private(DestinationIP))
  | summarize SentMB = round(sum(SentBytes) / 1048576.0, 0) by SourceIP, SourceHost = SourceHostName, DestinationHost = DestinationHostName, bin(TimeGenerated, 1h)
  | where SentMB > 500
  | where tolower(strcat(DestinationHost, "|", tostring(split(SourceHost, ".")[0]), "|", SourceIP)) !in (KnownTransfer)
entityMappings:
  - entityType: Host
    fieldMappings:
      - identifier: HostName
        columnName: SourceHost
  - entityType: IP
    fieldMappings:
      - identifier: Address
        columnName: SourceIP
customDetails:
  DestinationHost: DestinationHost
  SentMB: SentMB
eventGroupingSettings:
  aggregationKind: AlertPerResult
incidentConfiguration:
  createIncident: true
---
# VSS-NW-003 history
#   1.0.0 2025-10-01 first version
#   June to August 2026 pass: 71 alerts, no true positives. Left alone for one more quarter
#   1.1.0 2026-12-11 hunting only. 88 alerts, no true positives, second quarter in a row. createIncident set to false,
#     query unchanged and still running. VSS-NW-004 covers T1071
#     If alert 24751 has not been cleared before loading, set createIncident to true (tuning workbook, Follow-up item 4)
id: e323bb2a-bf00-488d-8a22-e4c76237dbe6
name: VSS-NW-003 Lookup of newly registered domain
description: DNS lookup of a domain registered in the last 30 days. Hunting only, does not open incidents.
version: 1.1.0
kind: Scheduled
enabled: true
severity: Low
requiredDataConnectors:
  - connectorId: ASimDnsActivityLogs
    dataTypes: ["DnsEvents"]
queryFrequency: PT1H
queryPeriod: PT1H
triggerOperator: gt
triggerThreshold: 0
tactics: [CommandAndControl]
relevantTechniques: [T1071]
query: |
  let nrd = _GetWatchlist("NewDomainFeed") | project Domain = tostring(SearchKey), DomainAgeDays = toint(AgeDays);
  DnsEvents
  | where SubType == "LookupQuery"
  | extend Domain = tolower(strcat(split(Name, ".")[-2], ".", split(Name, ".")[-1]))
  | join kind=inner nrd on Domain
  | where DomainAgeDays < 30
  | summarize arg_min(TimeGenerated, *) by ClientIP, Domain
  | project TimeGenerated, Computer, ClientIP, Domain, DomainAgeDays
entityMappings:
  - entityType: Host
    fieldMappings:
      - identifier: HostName
        columnName: Computer
  - entityType: IP
    fieldMappings:
      - identifier: Address
        columnName: ClientIP
customDetails:
  Domain: Domain
  DomainAgeDays: DomainAgeDays
eventGroupingSettings:
  aggregationKind: AlertPerResult
incidentConfiguration:
  createIncident: false
---
# VSS-NW-004 history
#   1.0.0 2025-05-14 first version
#   1.0.1 2026-03-03 moved to the new indicator table
id: 3478442b-4a8a-4593-ab40-a9b81a070205
name: VSS-NW-004 Threat intelligence domain match
description: DNS lookup of a domain on the threat intelligence list, confidence 50 or higher.
version: 1.0.1
kind: Scheduled
enabled: true
severity: High
requiredDataConnectors:
  - connectorId: ThreatIntelligence
    dataTypes: ["ThreatIntelIndicators"]
  - connectorId: ASimDnsActivityLogs
    dataTypes: ["DnsEvents"]
queryFrequency: PT1H
queryPeriod: PT1H
triggerOperator: gt
triggerThreshold: 0
tactics: [CommandAndControl, InitialAccess]
relevantTechniques: [T1071, T1566]
query: |
  let ti = ThreatIntelIndicators
      | where ObservableKey == "domain-name:value" and IsActive and ValidUntil > now() and Confidence >= 50
      | summarize arg_max(TimeGenerated, Confidence) by Domain = tolower(ObservableValue)
      | project Domain, Confidence;
  DnsEvents
  | where SubType == "LookupQuery"
  | extend Domain = tolower(Name)
  | join kind=inner ti on Domain
  | project TimeGenerated, Computer, ClientIP, Domain, Confidence
entityMappings:
  - entityType: Host
    fieldMappings:
      - identifier: HostName
        columnName: Computer
  - entityType: IP
    fieldMappings:
      - identifier: Address
        columnName: ClientIP
customDetails:
  Domain: Domain
  Confidence: Confidence
eventGroupingSettings:
  aggregationKind: AlertPerResult
incidentConfiguration:
  createIncident: true
---
# VSS-AP-001 history
#   1.0.0 2026-04-22 first version
#   2.0.0 2026-12-11 real local time. The fixed 4 hour offset was an hour off from November 1, when the clocks went back.
#     Leaves out month-end posting by the registered batch account on its registered host
id: cb01c357-b9c7-4435-b96b-cb8fac9abb0c
name: VSS-AP-001 Core banking access outside hours
description: Core banking session opened before 6:00 am or from 7:00 pm, local time. Leaves out month-end posting by the core batch account on a batch machine that is Active in the known infrastructure register.
version: 2.0.0
kind: Scheduled
enabled: true
severity: Medium
requiredDataConnectors:
  - connectorId: CustomLogsAma
    dataTypes: ["CoreBankingAudit_CL"]
queryFrequency: PT1H
queryPeriod: PT1H
triggerOperator: gt
triggerThreshold: 0
tactics: [InitialAccess]
relevantTechniques: [T1078]
query: |
  let BatchAccount = _GetWatchlist("KnownInfra")
      | where Type == "Service account" and Status == "Active" and todatetime(ReviewBy) + 1d > now()
      | where Purpose startswith "Month-end posting"
      | where isnotempty(Value) and isnotempty(PairedHost)
      | project PairKey = tolower(strcat(Value, "|", PairedHost))
      | distinct PairKey;
  CoreBankingAudit_CL
  | where EventType == "SessionOpen"
  | extend LocalTime = datetime_utc_to_local(TimeGenerated, "America/New_York")
  | extend LocalHour = hourofday(LocalTime)
  | where LocalHour < 6 or LocalHour >= 19
  | where not(Function == "Month-end posting" and tolower(strcat(UserName, "|", tostring(split(HostName, ".")[0]))) in (BatchAccount))
  | project EventTimeUTC = TimeGenerated, UserName, HostName, Function
entityMappings:
  - entityType: Account
    fieldMappings:
      - identifier: FullName
        columnName: UserName
  - entityType: Host
    fieldMappings:
      - identifier: HostName
        columnName: HostName
customDetails:
  EventTimeUTC: EventTimeUTC
  Function: Function
eventGroupingSettings:
  aggregationKind: AlertPerResult
incidentConfiguration:
  createIncident: true
```

## detection\_tuning\_workbook\_2026-09\_to\_2026-11.xlsx

[Open the file](output/detection_tuning_workbook_2026-09_to_2026-11.xlsx) · Excel workbook, 94 KB

**Sheet: Scorecard**

| Detection rule tuning, September 1 to November 30, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Valley Share Services. 13 weeks, days in local time, counted as SEC-07 version 1.4 says. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| All 14 rules together |   | This quarter |   | After the changes |   | Target |   |   |   |   |   |   |   |
| Alerts a week |   | 77.7692 |   | 18.5385 |   | 25 or fewer |   |   |   |   |   |   |   |
| Triage hours a week |   | 10.4769 |   | 5.3869 |   | 6 or fewer |   |   |   |   |   |   |   |
| True positives, exercise included |   | 41 |   | 41 |   | None lost |   |   |   |   |   |   |   |
| Incidents caught by a rule |   | 8 of 9 |   | 9 of 9 |   |   |   |   |   |   |   |   |   |
| Rule | What it watches for | Alerts | Closed true positive | Closed benign positive | Closed false positive | Closed undetermined | Exercise alerts | True positives counted | True positive rate | Alerts a week | Triage hours | Decision | Why |
| VSS-ID-001 | Password spray from one address | 37 | 10 | 25 | 2 | 0 | 1 | 11 | 0.2973 | 2.8462 | 11.9167 | Tune | Missed the slow password spray on November 9 and 10. The rate is fine, the threshold was not. |
| VSS-ID-002 | Sign-in from outside the US | 305 | 6 | 288 | 6 | 5 | 0 | 6 | 0.02 | 23.4615 | 33.7833 | Tune | Mostly staff phones picking up Canadian towers. |
| VSS-ID-003 | Repeated MFA denials | 7 | 3 | 4 | 0 | 0 | 0 | 3 | 0.4286 | 0.5385 | 2.1 | Leave | Few alerts, good rate. |
| VSS-ID-004 | Inbox rule created or changed | 112 | 4 | 106 | 0 | 2 | 0 | 4 | 0.0364 | 8.6154 | 14.1667 | Tune | Alerts on every sorting rule anyone makes. |
| VSS-ID-005 | Privileged role assigned | 22 | 0 | 22 | 0 | 0 | 0 | 0 | 0 | 1.6923 | 2.4333 | Protected | Always alerts, never narrowed (SEC-07 section 5). All 22 were our own administrators. |
| VSS-EP-001 | Encoded PowerShell command | 162 | 2 | 157 | 0 | 3 | 1 | 3 | 0.0189 | 12.4615 | 19.35 | Tune | Mostly our own remote management agent. |
| VSS-EP-002 | One account on many machines | 73 | 1 | 71 | 0 | 1 | 1 | 2 | 0.0278 | 5.6154 | 9.3333 | Tune | Mostly weekend backups and scans. |
| VSS-EP-003 | Local Administrators changed | 18 | 1 | 16 | 0 | 1 | 1 | 2 | 0.1176 | 1.3846 | 3.4333 | Leave | Under 20 alerts, and the rate is over 10%. |
| VSS-EP-004 | Ransomware canary file touched | 0 | 0 | 0 | 0 | 0 | 0 | 0 | n/a | 0 | 0 | Silent | No alerts this quarter, so Earl will test fire it. Also protected, so never narrowed. |
| VSS-NW-001 | Internal port scan | 62 | 1 | 60 | 0 | 1 | 1 | 2 | 0.0328 | 4.7692 | 6.7833 | Tune | Mostly our own vulnerability scanners. |
| VSS-NW-002 | Large outbound transfer | 56 | 1 | 55 | 0 | 0 | 1 | 2 | 0.0357 | 4.3077 | 8.6833 | Tune | Mostly offsite backups and month-end files. |
| VSS-NW-003 | Newly registered domain | 88 | 0 | 0 | 49 | 39 | 0 | 0 | 0 | 6.7692 | 11.7833 | Hunting only | No true positive this quarter or last (71 alerts then). Nothing in the alert tells good from bad. VSS-NW-004 covers the same technique. |
| VSS-NW-004 | Threat list domain match | 11 | 5 | 0 | 5 | 1 | 0 | 5 | 0.5 | 0.8462 | 2.9167 | Protected | Always alerts, never narrowed (SEC-07 section 5). Half were real. |
| VSS-AP-001 | Core banking outside hours | 58 | 1 | 56 | 0 | 1 | 0 | 1 | 0.0175 | 4.4615 | 9.5167 | Tune | An hour off since the clocks changed on November 1, and alerts on the month-end batch. |
| All rules |   | 1011 | 35 | 860 | 62 | 54 | 6 | 41 | 0.0428 | 77.7692 | 136.2 |   |   |
| True positives counted = alerts closed true positive, plus alerts from the October exercise. We closed the exercise alerts as benign positive, so they also show in that column. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| True positive rate = true positives counted, divided by all alerts except undetermined. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A rule is tuned when it had 20 or more alerts and a rate under 10%, or when it missed an incident. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| "After the changes" includes 11 new alerts we expect from the lower spray threshold, with an estimated triage time. See the Backtest sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| It also counts the new-domain rule, VSS-NW-003, as hunting only. If that rule keeps alerting, all rules together come to 25.3 alerts and 6.3 hours a week, just over both targets. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Changes**

| Rule changes for approval |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Nine rules change. The other five are in the new pack exactly as they were. Every exclusion reads the known infrastructure register and stops when its ReviewBy date passes. |   |   |   |   |   |   |   |   |   |
| Rule | Old version | New version | What it did | What it does now | Why | Register references used | What we might miss because of it | How to roll back | Approval |
| VSS-ID-001<br>Password spray from one address | 1.1.0 | 1.2.0 | Alerted at 10 or more accounts failing from one address in an hour, whatever the address. | Outside addresses alert at 6.<br>Counts the last full clock hour, whatever minute the rule runs at.<br>Registered branch addresses alert at 15, or at 10 (as today) at the two smallest members.<br>A branch address that drops off the register is treated as an outside one. | The November slow spray tried 6 to 8 accounts at a time, so it never reached 10. At 6 all five rounds alert.<br>All 24 ordinary branch alerts were 10 to 13 accounts, people mistyping new passwords. The exercise spray from a branch was 22. | KI-001 to KI-008 | A spray from inside a larger branch that stays at 10 to 14 accounts an hour.<br>A spray from outside at 5 or fewer an hour, or spread over many addresses. Today we miss those too. | Load version 1.1.0 of this rule from analytics\_rules\_2026-12-08.yaml. The rule id is the same. To undo only the branch part, set branchThreshold to 10. That puts back about 2 alerts a week. |   |
| VSS-ID-002<br>Sign-in from outside the US | 1.0.1 | 1.1.0 | Alerted on every successful sign-in from outside the US. | Same, but skips a sign-in when all four are true: the device is ours and compliant, MFA was satisfied, the address is in Canada, and the carrier is on the register. | 246 of 305 alerts were company phones on Canadian towers. All six real ones came from devices that were not ours, one of them on a registered carrier. They still alert. | KI-042 to KI-045 | Someone using one of our own phones or laptops in Canada, unlocked or with the code known.<br>A thief who can make a stolen session look like a compliant device. | Load version 1.0.1 of this rule from analytics\_rules\_2026-12-08.yaml. The rule id is the same. To stop one exclusion only, set its register row to Retired. That takes effect at the next Friday refresh. |   |
| VSS-ID-004<br>Inbox rule created or changed | 1.0.1 | 2.0.0 | Alerted on every new or edited inbox rule. | Alerts when the rule sends mail to another address, deletes it, moves it to a folder people rarely open, looks for money words (invoice, wire, payment), or has a throwaway name such as "." or "a".<br>The alert now says which reason applied. | 97 of 112 alerts were plain sorting rules: newsletters, scans, time sheets. All four real ones hid, deleted or forwarded mail. Three board members forwarding mail home still alert. | None. The fields in the alert separate good from bad. | A rule with an ordinary name that moves mail to an ordinary folder and uses none of the money words. | Load version 1.0.1 of this rule from analytics\_rules\_2026-12-08.yaml. The rule id is the same. |   |
| VSS-EP-001<br>Encoded PowerShell command | 1.0.0 | 1.1.0 | Alerted on every encoded PowerShell command. | Same, but skips programs on the register. For the remote management agent the full folder path, a valid signature and the SYSTEM account must all match. For backup software it is the path, the signature and the backup server. | 134 of 162 alerts came from our own management agent or backup software. The fake support call in October used the same file name from the wrong folder, unsigned. It still alerts. | KI-029 to KI-033 | Someone who takes over our remote management system or a backup server and runs commands through it. | Load version 1.0.0 of this rule from analytics\_rules\_2026-12-08.yaml. The rule id is the same. To stop one exclusion only, set its register row to Retired. That takes effect at the next Friday refresh. |   |
| VSS-EP-002<br>One account on many machines | 1.0.0 | 1.1.0 | Alerted when one account logged on to 8 or more machines in an hour. | Same, but skips the backup and scanner accounts when the account, the host and the address all match the register. | 60 of 73 alerts were weekend backups and scans. The exercise used the backup password from a teller PC. That still alerts. | KI-015 to KI-023 | A stolen backup or scanner password used from its own server. | Load version 1.0.0 of this rule from analytics\_rules\_2026-12-08.yaml. The rule id is the same. To stop one exclusion only, set its register row to Retired. That takes effect at the next Friday refresh. |   |
| VSS-NW-001<br>Internal port scan | 1.0.0 | 1.1.0 | Alerted when one internal address reached 100 or more host and port pairs in an hour. | Same, but skips the vulnerability scanners when host name and address both match the register. | 45 of 62 alerts were our scanners. The retired scanner is not skipped. Its old address now belongs to a teller PC, which still alerts. | KI-009, KI-010, KI-012, KI-013, KI-014 | Someone scanning from one of the scanners themselves. | Load version 1.0.0 of this rule from analytics\_rules\_2026-12-08.yaml. The rule id is the same. To stop one exclusion only, set its register row to Retired. That takes effect at the next Friday refresh. |   |
| VSS-NW-002<br>Large outbound transfer | 1.0.0 | 1.1.0 | Alerted when more than 500 MB went to one outside destination in an hour. | Same, but skips offsite backups and month-end vendor files when the destination, the host and the address all match the register. | 46 of 56 alerts were these. The exercise uploaded to the same storage company from a teller PC. That still alerts. | KI-034 to KI-040 | Data copied out from a backup or application server to its usual destination, including to another customer's account at the same storage company. | Load version 1.0.0 of this rule from analytics\_rules\_2026-12-08.yaml. The rule id is the same. To stop one exclusion only, set its register row to Retired. That takes effect at the next Friday refresh. |   |
| VSS-NW-003<br>Newly registered domain | 1.0.0 | 1.1.0 | Alerted on every lookup of a domain less than 30 days old. | Runs as before but no longer opens incidents. Results stay searchable for hunting. | 159 alerts over two quarters and no true positive. Nothing in the alert or on the register separates good from bad. VSS-NW-004 covers the same technique (T1071). | None | An early look at a brand new bad domain that is not yet on the threat list. Nobody is told unless someone goes looking.<br>One alert needs checking first (24751, Follow-up item 4). If it was real, this change cannot go ahead. | Set createIncident back to true, or load version 1.0.0 of this rule from analytics\_rules\_2026-12-08.yaml. The rule id is the same. Either way all rules together come to 25.3 alerts and 6.3 hours a week, just over both targets (25 and 6). |   |
| VSS-AP-001<br>Core banking outside hours | 1.0.0 | 2.0.0 | Alerted on core sessions before 6:00 am or from 7:00 pm, using a fixed 4 hour offset from UTC. | Uses real local time, summer and winter.<br>Also skips month-end posting by the batch account on its registered batch machine. Anything else that account does still alerts. | After November 1 the rule ran an hour early. 27 alerts were staff closing between 6:00 and 7:00 pm. Another 14 were the month-end batch. | KI-024 to KI-028 | Month-end posting misused on the batch machine itself.<br>The clock fix also closes a gap. Since November 1, sessions opened between 5:00 and 6:00 am raised no alert. They will now. | Load version 1.0.0 of this rule from analytics\_rules\_2026-12-08.yaml. The rule id is the same. That also brings back the clock error: in winter, sessions between 5:00 and 6:00 am raise no alert.<br>To undo only the batch exclusion, keep 2.0.0 and set KI-024 to KI-028 to Retired. That takes effect … |   |

**Sheet: Backtest**

| Backtest: the new rules run back over the quarter |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| September 1 to November 30, 2026, 1,011 closed alerts and the hourly failed sign-in counts. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Before and after, by rule |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rule | What it watches for | Alerts before | Alerts dropped | Alerts kept | New alerts expected | Alerts after | Alerts a week, before | Alerts a week, after | Triage hours, before | Triage hours, after | of which estimated for new | True positives before | True positives kept | True positive rate, kept alerts | SEC-07 target for a tuned rule |
| VSS-ID-001 | Password spray from one address | 37 | 24 | 13 | 11 | 24 | 2.8462 | 1.8462 | 11.9167 | 14.2462 | 6.5295 | 11 | 11 | 0.8462 | Met, rate and volume |
| VSS-ID-002 | Sign-in from outside the US | 305 | 246 | 59 | 0 | 59 | 23.4615 | 4.5385 | 33.7833 | 16.9167 | 0 | 6 | 6 | 0.1111 | Met, by rate |
| VSS-ID-003 | Repeated MFA denials | 7 | 0 | 7 | 0 | 7 | 0.5385 | 0.5385 | 2.1 | 2.1 | 0 | 3 | 3 | 0.4286 | Not tuned |
| VSS-ID-004 | Inbox rule created or changed | 112 | 97 | 15 | 0 | 15 | 8.6154 | 1.1538 | 14.1667 | 4.6167 | 0 | 4 | 4 | 0.3077 | Met, rate and volume |
| VSS-ID-005 | Privileged role assigned | 22 | 0 | 22 | 0 | 22 | 1.6923 | 1.6923 | 2.4333 | 2.4333 | 0 | 0 | 0 | 0 | Not tuned |
| VSS-EP-001 | Encoded PowerShell command | 162 | 134 | 28 | 0 | 28 | 12.4615 | 2.1538 | 19.35 | 8.15 | 0 | 3 | 3 | 0.12 | Met, by rate |
| VSS-EP-002 | One account on many machines | 73 | 60 | 13 | 0 | 13 | 5.6154 | 1 | 9.3333 | 3.4 | 0 | 2 | 2 | 0.1667 | Met, rate and volume |
| VSS-EP-003 | Local Administrators changed | 18 | 0 | 18 | 0 | 18 | 1.3846 | 1.3846 | 3.4333 | 3.4333 | 0 | 2 | 2 | 0.1176 | Not tuned |
| VSS-EP-004 | Ransomware canary file touched | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | n/a | Not tuned |
| VSS-NW-001 | Internal port scan | 62 | 45 | 17 | 0 | 17 | 4.7692 | 1.3077 | 6.7833 | 3.3 | 0 | 2 | 2 | 0.125 | Met, rate and volume |
| VSS-NW-002 | Large outbound transfer | 56 | 46 | 10 | 0 | 10 | 4.3077 | 0.7692 | 8.6833 | 3.8 | 0 | 2 | 2 | 0.2 | Met, rate and volume |
| VSS-NW-003 | Newly registered domain | 88 | 88 | 0 | 0 | 0 | 6.7692 | 0 | 11.7833 | 0 | 0 | 0 | 0 | n/a | Met, no incidents |
| VSS-NW-004 | Threat list domain match | 11 | 0 | 11 | 0 | 11 | 0.8462 | 0.8462 | 2.9167 | 2.9167 | 0 | 5 | 5 | 0.5 | Not tuned |
| VSS-AP-001 | Core banking outside hours | 58 | 41 | 17 | 0 | 17 | 4.4615 | 1.3077 | 9.5167 | 4.7167 | 0 | 1 | 1 | 0.0625 | Met, by volume |
| All rules |   | 1011 | 781 | 230 | 11 | 241 | 77.7692 | 18.5385 | 136.2 | 70.0295 | 6.5295 | 41 | 41 | 0.1907 |   |
| Target for all rules together is 25 alerts and 6 triage hours a week. After the changes it is 18.5 alerts and 5.4 hours. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| This counts VSS-NW-003 as hunting only. If it keeps alerting, its 88 alerts and 11.8 hours come back, and all rules together come to 25.3 alerts and 6.3 hours a week, just over both targets. With every branch also left at 10 accounts, it is 27.2 and 6.6. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Every incident in the quarter, and the October exercise |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | What it was | Alerts raised, before |   | Alerts raised, after |   | Rules that catch it after the change (alerts) |   |   |   |   |   |   | Result |   |   |
| INC-2026-012 | Fake login page, stolen mailbox, fake invoice replies | 5 |   | 5 |   | VSS-NW-004 (1), VSS-ID-003 (1), VSS-ID-002 (2), VSS-ID-004 (1) |   |   |   |   |   |   | Still caught, every alert kept |   |   |
| INC-2026-013 | Overnight password spray from one address | 3 |   | 3 |   | VSS-ID-001 (3) |   |   |   |   |   |   | Still caught, every alert kept |   |   |
| INC-2026-014 | Macro in a fake loan document | 2 |   | 2 |   | VSS-EP-001 (1), VSS-NW-004 (1) |   |   |   |   |   |   | Still caught, every alert kept |   |   |
| INC-2026-015 | Stolen session, inbox rules added | 4 |   | 4 |   | VSS-ID-002 (2), VSS-ID-004 (2) |   |   |   |   |   |   | Still caught, every alert kept |   |   |
| INC-2026-016 | Fake support call, false management agent, upload started | 7 |   | 7 |   | VSS-EP-001 (1), VSS-NW-004 (3), VSS-NW-001 (1), VSS-EP-002 (1), VSS-NW-002 (1) |   |   |   |   |   |   | Still caught, every alert kept |   |   |
| INC-2026-017 | Password spray, then a flood of MFA prompts | 10 |   | 10 |   | VSS-ID-001 (7), VSS-ID-003 (2), VSS-ID-002 (1) |   |   |   |   |   |   | Still caught, every alert kept |   |   |
| INC-2026-018 | Slow password spray, every other hour overnight | 0 |   | 5 |   | VSS-ID-001 (5) |   |   |   |   |   |   | Missed before. With the rule running on the hour, as it does today, the first alert would come about 11:05 pm on November 9, nine hours before we found it by hand. |   |   |
| INC-2026-019 | Stolen session, wire mail hidden | 2 |   | 2 |   | VSS-ID-002 (1), VSS-ID-004 (1) |   |   |   |   |   |   | Still caught, every alert kept |   |   |
| INC-2026-020 | Old login used on core at night, made itself administrator | 2 |   | 2 |   | VSS-AP-001 (1), VSS-EP-003 (1) |   |   |   |   |   |   | Still caught, every alert kept |   |   |
| EX-2026-02 | Authorized exercise, six technical steps | 6 |   | 6 |   | VSS-ID-001 (1), VSS-EP-001 (1), VSS-NW-001 (1), VSS-EP-003 (1), VSS-EP-002 (1), VSS-NW-002 (1) |   |   |   |   |   |   | Still caught, every alert kept |   |   |
| 3. Threshold options for VSS-ID-001, from the hourly counts |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Outside addresses: alert at |   | Alerts in the quarter | New, not seen today | Alerts a week | Slow spray rounds caught, of 5 | What it means |   |   |   |   |   |   |   |   |   |
| 10 | Today | 12 | 0 | 0.9231 | 0 | Today. Misses the slow spray completely. |   |   |   |   |   |   |   |   |   |
| 9 |   | 13 | 1 | 1 | 0 | Still misses it. |   |   |   |   |   |   |   |   |   |
| 8 |   | 14 | 2 | 1.0769 | 1 | Catches one round out of five, at 4:00 am. |   |   |   |   |   |   |   |   |   |
| 7 |   | 17 | 5 | 1.3077 | 3 | Catches three rounds. The first is at midnight. |   |   |   |   |   |   |   |   |   |
| 6 | New threshold | 23 | 11 | 1.7692 | 5 | Chosen. Catches all five rounds, the first at 10:00 pm. The other six new alerts are outside addresses that never raised an alert (see Follow-up). |   |   |   |   |   |   |   |   |   |
| 5 |   | 44 | 32 | 3.3846 | 5 | Catches the same five rounds and adds 21 more alerts, mostly from hosting companies. |   |   |   |   |   |   |   |   |   |
| 4 |   | 105 | 93 | 8.0769 | 5 | Also brings in home and mobile addresses, where staff mistype passwords. |   |   |   |   |   |   |   |   |   |
| 3 |   | 253 | 241 | 19.4615 | 5 | The counts start at three, so this is every outside address in the file. |   |   |   |   |   |   |   |   |   |
| Branch addresses: alert at |   | Alerts in the quarter | Ordinary alerts dropped | Alerts a week | Exercise spray still alerts | What it means |   |   |   |   |   |   |   |   |   |
| 10 | Today | 25 | 0 | 1.9231 | Yes | Today. 24 alerts from expired passwords, one from the exercise. |   |   |   |   |   |   |   |   |   |
| 12 |   | 11 | 14 | 0.8462 | Yes | Still 10 ordinary alerts. |   |   |   |   |   |   |   |   |   |
| 13 |   | 5 | 20 | 0.3846 | Yes | Still 4 ordinary alerts. |   |   |   |   |   |   |   |   |   |
| 14 |   | 1 | 24 | 0.0769 | Yes | Clears the ordinary alerts, but sits right against the busiest normal hour (13 accounts). |   |   |   |   |   |   |   |   |   |
| 15 | New threshold, larger members | 1 | 24 | 0.0769 | Yes | Chosen. One step clear of the busiest normal hour, and well under the exercise spray (22). |   |   |   |   |   |   |   |   |   |
| 20 |   | 1 | 24 | 0.0769 | Yes | Same alerts as 15, with a wider blind spot. |   |   |   |   |   |   |   |   |   |
| 23 |   | 0 | 24 | 0 | No | Too high. Would lose the exercise spray, which SEC-07 does not allow. |   |   |   |   |   |   |   |   |   |
| 10 | Kept, two smallest members | 0 | 0 | 0 | n/a | Never went over 6 accounts in an hour, so raising it would gain nothing and leave them less covered. |   |   |   |   |   |   |   |   |   |
| If every branch stayed at 10, all rules together would come to 20.4 alerts and 5.7 hours a week. That still meets the target, as long as VSS-NW-003 is hunting only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 4. How it was done, and what it cannot show |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Each new rule was applied to the fields saved with each closed alert. The exclusions used the register as it stands now, active rows only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The queries themselves have not been run in Sentinel. The check was done on the exported alerts and counts. Earl should run each changed query once before Monday (Follow-up, item 1). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| New alerts for VSS-ID-001 come from the hourly counts. All 37 alerts it raised match those counts exactly, so they are a fair guide. The new query counts one full clock hour at a time, as they do, so a round is never split between two runs. Five of the 11 are the slow spray. We do not know how the … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Triage time for new alerts is an estimate: the average for the VSS-ID-001 alerts we keep, about 36 minutes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| VSS-AP-001 will also raise new alerts in winter, for sessions opened between 5:00 and 6:00 am. The export cannot show how many. In September and October, when the clock was right, there were none in that hour. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| VSS-ID-004 also watches three fields the closed alerts do not hold: redirect address, forward as attachment, and words in the message body. It may alert a little more often than shown. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (1 more rows in the original file)

**Sheet: Alert detail**

| Every alert in the quarter, kept or dropped |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 1,011 alerts. User names, machines, addresses and members are left out. The alert number leads back to the export. |   |   |   |   |   |   |   |   |   |   |
| Alert no. | Created (local) | Rule | What it watches for | Closed as | Exercise | Triage minutes | Keep or drop | Change that drops it | Register reference | Reason |
| 24108 | 2026-09-01 03:19 | VSS-EP-001 | Encoded PowerShell command | Benign Positive |   | 3 | Drop | VSS-EP-001 1.1.0: registered program | KI-029 | Our RMM agent: right folder, signed, runs as SYSTEM |
| 24109 | 2026-09-01 07:59 | VSS-ID-002 | Sign-in from outside the US | Benign Positive |   | 6 | Drop | VSS-ID-002 1.1.0: registered carrier | KI-042 | Company device, MFA, registered Canadian carrier |
| 24110 | 2026-09-01 08:35 | VSS-ID-002 | Sign-in from outside the US | Benign Positive |   | 5 | Drop | VSS-ID-002 1.1.0: registered carrier | KI-042 | Company device, MFA, registered Canadian carrier |
| 24111 | 2026-09-01 08:41 | VSS-ID-004 | Inbox rule created or changed | Benign Positive |   | 4 | Drop | VSS-ID-004 2.0.0: sorting rules |   | Plain sorting rule: nothing sent out, deleted or hidden |
| 24112 | 2026-09-01 08:56 | VSS-NW-003 | Newly registered domain | Undetermined |   | 10 | Drop | VSS-NW-003 1.1.0: hunting only |   | New-domain lookup, no incident opened. Still searchable |
| 24113 | 2026-09-01 10:56 | VSS-EP-001 | Encoded PowerShell command | Benign Positive |   | 5 | Drop | VSS-EP-001 1.1.0: registered program | KI-029 | Our RMM agent: right folder, signed, runs as SYSTEM |
| 24114 | 2026-09-01 11:20 | VSS-NW-003 | Newly registered domain | False Positive |   | 5 | Drop | VSS-NW-003 1.1.0: hunting only |   | New-domain lookup, no incident opened. Still searchable |
| 24115 | 2026-09-01 11:30 | VSS-NW-003 | Newly registered domain | False Positive |   | 6 | Drop | VSS-NW-003 1.1.0: hunting only |   | New-domain lookup, no incident opened. Still searchable |
| 24116 | 2026-09-01 11:59 | VSS-EP-001 | Encoded PowerShell command | Benign Positive |   | 5 | Drop | VSS-EP-001 1.1.0: registered program | KI-029 | Our RMM agent: right folder, signed, runs as SYSTEM |
| 24118 | 2026-09-01 13:29 | VSS-ID-002 | Sign-in from outside the US | Benign Positive |   | 11 | Keep |   |   | Phone or PC we do not manage |
| 24119 | 2026-09-01 14:40 | VSS-NW-003 | Newly registered domain | False Positive |   | 6 | Drop | VSS-NW-003 1.1.0: hunting only |   | New-domain lookup, no incident opened. Still searchable |
| 24120 | 2026-09-01 15:01 | VSS-EP-001 | Encoded PowerShell command | Benign Positive |   | 9 | Keep |   |   | Dell updater, not on the register |
| 24121 | 2026-09-01 15:20 | VSS-ID-004 | Inbox rule created or changed | Benign Positive |   | 7 | Drop | VSS-ID-004 2.0.0: sorting rules |   | Plain sorting rule: nothing sent out, deleted or hidden |
| 24122 | 2026-09-01 16:12 | VSS-ID-002 | Sign-in from outside the US | Benign Positive |   | 3 | Drop | VSS-ID-002 1.1.0: registered carrier | KI-042 | Company device, MFA, registered Canadian carrier |
| 24123 | 2026-09-01 16:50 | VSS-ID-005 | Privileged role assigned | Benign Positive |   | 7 | Keep |   |   | Rule always alerts (protected) |
| 24124 | 2026-09-01 17:54 | VSS-ID-002 | Sign-in from outside the US | Benign Positive |   | 2 | Drop | VSS-ID-002 1.1.0: registered carrier | KI-044 | Company device, MFA, registered Canadian carrier |
| 24125 | 2026-09-02 04:22 | VSS-EP-001 | Encoded PowerShell command | Benign Positive |   | 3 | Drop | VSS-EP-001 1.1.0: registered program | KI-029 | Our RMM agent: right folder, signed, runs as SYSTEM |
| 24126 | 2026-09-02 07:38 | VSS-NW-003 | Newly registered domain | False Positive |   | 12 | Drop | VSS-NW-003 1.1.0: hunting only |   | New-domain lookup, no incident opened. Still searchable |
| 24127 | 2026-09-02 08:17 | VSS-ID-002 | Sign-in from outside the US | Benign Positive |   | 6 | Drop | VSS-ID-002 1.1.0: registered carrier | KI-042 | Company device, MFA, registered Canadian carrier |
| 24128 | 2026-09-02 09:20 | VSS-ID-004 | Inbox rule created or changed | Benign Positive |   | 8 | Drop | VSS-ID-004 2.0.0: sorting rules |   | Plain sorting rule: nothing sent out, deleted or hidden |
| 24130 | 2026-09-02 10:44 | VSS-ID-002 | Sign-in from outside the US | Benign Positive |   | 4 | Drop | VSS-ID-002 1.1.0: registered carrier | KI-045 | Company device, MFA, registered Canadian carrier |
| 24131 | 2026-09-02 15:00 | VSS-ID-005 | Privileged role assigned | Benign Positive |   | 9 | Keep |   |   | Rule always alerts (protected) |
| 24132 | 2026-09-02 15:12 | VSS-EP-001 | Encoded PowerShell command | Benign Positive |   | 3 | Drop | VSS-EP-001 1.1.0: registered program | KI-029 | Our RMM agent: right folder, signed, runs as SYSTEM |
| 24133 | 2026-09-02 18:30 | VSS-ID-002 | Sign-in from outside the US | Benign Positive |   | 6 | Drop | VSS-ID-002 1.1.0: registered carrier | KI-042 | Company device, MFA, registered Canadian carrier |
| 24134 | 2026-09-02 19:22 | VSS-AP-001 | Core banking outside hours | Benign Positive |   | 10 | Keep |   |   | After hours, staff member |
| 24135 | 2026-09-02 20:42 | VSS-ID-002 | Sign-in from outside the US | Benign Positive |   | 6 | Drop | VSS-ID-002 1.1.0: registered carrier | KI-043 | Company device, MFA, registered Canadian carrier |
| 24136 | 2026-09-03 14:10 | VSS-ID-004 | Inbox rule created or changed | Benign Positive |   | 4 | Drop | VSS-ID-004 2.0.0: sorting rules |   | Plain sorting rule: nothing sent out, deleted or hidden |
| 24137 | 2026-09-03 16:11 | VSS-ID-005 | Privileged role assigned | Benign Positive |   | 4 | Keep |   |   | Rule always alerts (protected) |
| 24138 | 2026-09-03 16:12 | VSS-ID-004 | Inbox rule created or changed | Benign Positive |   | 7 | Drop | VSS-ID-004 2.0.0: sorting rules |   | Plain sorting rule: nothing sent out, deleted or hidden |
| 24139 | 2026-09-03 17:01 | VSS-EP-001 | Encoded PowerShell command | Benign Positive |   | 6 | Drop | VSS-EP-001 1.1.0: registered program | KI-029 | Our RMM agent: right folder, signed, runs as SYSTEM |
| 24140 | 2026-09-03 18:23 | VSS-EP-001 | Encoded PowerShell command | Benign Positive |   | 4 | Drop | VSS-EP-001 1.1.0: registered program | KI-029 | Our RMM agent: right folder, signed, runs as SYSTEM |
| 24141 | 2026-09-03 18:25 | VSS-ID-002 | Sign-in from outside the US | Benign Positive |   | 6 | Drop | VSS-ID-002 1.1.0: registered carrier | KI-045 | Company device, MFA, registered Canadian carrier |
| 24142 | 2026-09-03 20:18 | VSS-NW-001 | Internal port scan | Benign Positive |   | 6 | Keep |   |   | Old scanner, now Retired on the register |
| 24143 | 2026-09-04 07:22 | VSS-EP-001 | Encoded PowerShell command | Benign Positive |   | 5 | Drop | VSS-EP-001 1.1.0: registered program | KI-029 | Our RMM agent: right folder, signed, runs as SYSTEM |
| 24146 | 2026-09-04 11:36 | VSS-ID-004 | Inbox rule created or changed | Benign Positive |   | 7 | Drop | VSS-ID-004 2.0.0: sorting rules |   | Plain sorting rule: nothing sent out, deleted or hidden |
| 24147 | 2026-09-04 11:55 | VSS-ID-002 | Sign-in from outside the US | Benign Positive |   | 4 | Drop | VSS-ID-002 1.1.0: registered carrier | KI-042 | Company device, MFA, registered Canadian carrier |
| 24148 | 2026-09-04 12:46 | VSS-ID-004 | Inbox rule created or changed | Benign Positive |   | 12 | Keep |   |   | Sends mail to another address |
| 24149 | 2026-09-04 16:51 | VSS-ID-002 | Sign-in from outside the US | Benign Positive |   | 9 | Keep |   |   | Phone or PC we do not manage |
| 24150 | 2026-09-04 17:16 | VSS-EP-003 | Local Administrators changed | Benign Positive |   | 5 | Keep |   |   | Rule not changed |
| 24151 | 2026-09-04 21:48 | VSS-ID-002 | Sign-in from outside the US | Benign Positive |   | 6 | Drop | VSS-ID-002 1.1.0: registered carrier | KI-044 | Company device, MFA, registered Canadian carrier |
| 24152 | 2026-09-04 22:32 | VSS-EP-001 | Encoded PowerShell command | Benign Positive |   | 4 | Drop | VSS-EP-001 1.1.0: registered program | KI-029 | Our RMM agent: right folder, signed, runs as SYSTEM |
| 24153 | 2026-09-05 13:19 | VSS-EP-001 | Encoded PowerShell command | Benign Positive |   | 5 | Drop | VSS-EP-001 1.1.0: registered program | KI-029 | Our RMM agent: right folder, signed, runs as SYSTEM |
| 24154 | 2026-09-05 13:47 | VSS-ID-002 | Sign-in from outside the US | Benign Positive |   | 3 | Drop | VSS-ID-002 1.1.0: registered carrier | KI-045 | Company device, MFA, registered Canadian carrier |
| 24155 | 2026-09-05 21:42 | VSS-EP-002 | One account on many machines | Benign Positive |   | 5 | Drop | VSS-EP-002 1.1.0: registered account | KI-015 | Backup account from its own server |
| 24156 | 2026-09-05 22:02 | VSS-EP-002 | One account on many machines | Benign Positive |   | 6 | Drop | VSS-EP-002 1.1.0: registered account | KI-017 | Backup account from its own server |
| 24159 | 2026-09-05 22:28 | VSS-EP-002 | One account on many machines | Benign Positive |   | 5 | Drop | VSS-EP-002 1.1.0: registered account | KI-016 | Backup account from its own server |
| 24160 | 2026-09-06 02:16 | VSS-NW-001 | Internal port scan | Benign Positive |   | 3 | Drop | VSS-NW-001 1.1.0: registered scanner | KI-009 | Registered scanner on its own address |
| 24161 | 2026-09-06 02:26 | VSS-NW-001 | Internal port scan | Benign Positive |   | 3 | Drop | VSS-NW-001 1.1.0: registered scanner | KI-010 | Registered scanner on its own address |
| 24162 | 2026-09-06 02:56 | VSS-NW-001 | Internal port scan | Benign Positive |   | 3 | Drop | VSS-NW-001 1.1.0: registered scanner | KI-014 | Registered scanner on its own address |
| 24163 | 2026-09-06 03:24 | VSS-EP-002 | One account on many machines | Benign Positive |   | 6 | Drop | VSS-EP-002 1.1.0: registered account | KI-019 | Scanner account from its own server |
| 24164 | 2026-09-06 03:27 | VSS-EP-002 | One account on many machines | Benign Positive |   | 9 | Drop | VSS-EP-002 1.1.0: registered account | KI-020 | Scanner account from its own server |
| 24165 | 2026-09-06 04:21 | VSS-NW-002 | Large outbound transfer | Benign Positive |   | 6 | Drop | VSS-NW-002 1.1.0: registered transfer | KI-035 | Offsite backup copy from its own server |
| 24166 | 2026-09-06 04:37 | VSS-NW-002 | Large outbound transfer | Benign Positive |   | 6 | Drop | VSS-NW-002 1.1.0: registered transfer | KI-034 | Offsite backup copy from its own server |
| 24167 | 2026-09-06 08:34 | VSS-ID-002 | Sign-in from outside the US | Benign Positive |   | 6 | Drop | VSS-ID-002 1.1.0: registered carrier | KI-042 | Company device, MFA, registered Canadian carrier |
| 24168 | 2026-09-06 09:27 | VSS-ID-002 | Sign-in from outside the US | Benign Positive |   | 5 | Drop | VSS-ID-002 1.1.0: registered carrier | KI-044 | Company device, MFA, registered Canadian carrier |
| 24169 | 2026-09-06 12:28 | VSS-ID-002 | Sign-in from outside the US | Benign Positive |   | 4 | Drop | VSS-ID-002 1.1.0: registered carrier | KI-044 | Company device, MFA, registered Canadian carrier |
| 24170 | 2026-09-06 17:38 | VSS-ID-002 | Sign-in from outside the US | Benign Positive |   | 5 | Drop | VSS-ID-002 1.1.0: registered carrier | KI-045 | Company device, MFA, registered Canadian carrier |

… (954 more rows in the original file)

**Sheet: Follow-up**

| Follow-up items |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| For Earl, Ann and Igor. This sheet names members, machines and addresses, so keep it out of the ops managers' meeting. |   |   |   |   |   |   |
| No. | For | Alerts | What we saw | What to do | Alert numbers | Done |
| Before loading on Monday, December 14 |   |   |   |   |   |   |
| 1 | Earl |   | The changed queries were checked against exported alerts, not run in Sentinel. | Run each of the nine changed queries once in one workspace before loading. VSS-ID-001, VSS-ID-004 and VSS-AP-001 changed the most. |   |   |
| 2 | Earl |   | Seven of the nine changed rules read the KnownInfra watchlist. If ReviewBy does not read as a date there, every exclusion stops and the old noise comes back. | After tonight's refresh, run:<br>\_GetWatchlist("KnownInfra") \| where Status == "Active" and todatetime(ReviewBy) + 1d &gt; now() \| summarize count() by Type<br>Expect 43 rows in all: 8 branch addresses, 5 scanners, 14 service accounts, 5 management processes, 3 storage destinations, 4 vendor … |   |   |
| 3 | Earl |   | VSS-ID-001 now looks back two hours and counts the last full clock hour. The minute it starts at no longer changes what it catches, only how soon it tells us. | Set it to start on the hour, and after loading confirm that it runs a few minutes past, as it does today. Keep it away from the last five minutes of the hour, where late sign-ins could be cut off. |   |   |
| 4 | Ann | 1 | VB-WS-017, the PC in INC-2026-016, looked up the new domain northmarketme.example at 4:21 pm the day before that attack. Closed as a harmless store site. | Check whether the user was sent there. If it was part of the attack, VSS-NW-003 had a true positive and cannot go to hunting only.<br>Earl: until Ann clears this alert, set createIncident to true for VSS-NW-003 before loading. The rule then alerts as it does today. | 24751 |   |
| Look into soon |   |   |   |   |   |   |
| 5 | Ann | 1 | Core session opened at 4:50 am on October 14 as u2031 on LL-WS-031. The user does not remember it, and the badge log shows only the cleaner. Closed undetermined. | Reopen it. Check what the session did and whether the password was used elsewhere. | 24598 |   |
| 6 | Ann | 1 | u4017 ran an encoded PowerShell command on VB-WS-026 on October 7, three weeks before the same user's fake support call (INC-2026-016). The command was cut off in the log. | Pull the full command from Defender if it is still there. If it was bad, INC-2026-016 started earlier than we think. See also the next item. | 24527 |   |
| 7 | Ann | 1 | u4010 ran an encoded PowerShell command on VB-WS-022 at 9:16 am on November 17, 20 days after INC-2026-016. Started from cmd.exe and cut off in the log, the same pattern as 24527. The machine scanned clean. Closed undetermined. | Reopen it. Pull the full command from Defender if it is still there. Check whether VB-WS-022 was one of the 11 machines the stolen helpdesk login reached on October 28. | 25028 |   |
| 8 | Ann | 5 | Five sign-ins at FR from Canadian carriers, on devices we do not manage, that no user confirmed. Closed undetermined: "User not sure" or "Could not reach user". All five opened Exchange Online. The stolen session in INC-2026-019 looked the same.<br>Sep 14: u1012. Oct 1: u1004. Oct 16: u1052. Oct … | Ask each user. Check the device, the session and what was done in the mailbox. If it cannot be explained, revoke sessions and reset the password.<br>Start with u1012, who was also sent repeated MFA prompts just after midnight on November 4 (24866, INC-2026-017). For u1028, a personal phone was … | 24264, 24439, 24611, 24778, 24935 |   |
| 9 | Ann |   | Six outside addresses tried 6 to 9 accounts in an hour and stayed under the old threshold. No success from the same address in the same hour.<br>Sep 12, 12 pm: 203.0.113.102 (Harborlight VPS, US) at FR, 6 accounts, 12 tries<br>Sep 18, 5 pm: 192.0.2.103 (Nordvik Servers BV, NL) at FR, 6 accounts, 17 … | Check the sign-in log for later successes on the accounts they tried. The October 1 address tried each account once, like the Squa Pan spray. | None, they never alerted |   |
| 10 | Earl |   | From November 1 until the new pack loads, VSS-AP-001 raises nothing for core sessions opened between 5:00 and 6:00 am. | Run the new query once over November 1 to December 14 and look at anything in that hour. |   |   |
| 11 | Igor | 1 | Encoded command from u2029 on LL-WS-041 at 5:20 pm on October 20, during the exercise, but not from the testers' machine and not on their list. | Ask Allagash Security Testing if it was theirs. | 24675 |   |
| 12 | Ann | 3 | Three more closed with no answer: an anonymous logon to 8 machines from 10.21.4.77 (FR), a port scan from 10.24.4.88 (VB), and an unknown account made local administrator on FR-WS-018. | Second look if the logs are still there. All three rules still alert. | 24348, 24891, 24987 |   |
| Check and register. These still alert until they are Active on the register |   |   |   |   |   |   |
| 13 | Earl | 13 | Dell Command Update, C:\\Program Files\\Dell\\CommandUpdate\\dcu-cli.exe. Signed, runs as SYSTEM, at all five members. | Register as Management process, Member ALL, PairedHost blank. VSS-EP-001 skips it after the next refresh, no rule change needed. | 24120, 24215, 24266, 24281, 24421, 24498, 24618, 24688, 24747, 24843, 24988, 25137, 25152 |   |
| 14 | Earl | 4 | Company devices on Xplore home internet in New Brunswick (ASN 22995). | Register as Carrier ASN. VSS-ID-002 skips company devices on it after the next refresh. | 24258, 24435, 24683, 24761 |   |
| 15 | Earl | 7 | Print servers looking for printers: LL-PRT01 (10.22.1.21) and FR-PRT01 (10.21.1.21). | Confirm and register with host and address. VSS-NW-001 reads only scanners today, so it also needs a small change at the next pass. | 24218, 24444, 24653, 24844, 24851, 24877, 25033 |   |
| 16 | Earl | 2 | Camera recorders SQ-CAM01 and FR-CAM01 sending clips to cloud.pinecam.example, for police requests. | Confirm, then register as Vendor transfer with host and address. | 24980, 25072 |   |
| 17 | Earl | 2 | Benefits portal sync at 192.0.2.45 trying old mailboxes at FR, one try each. The vendor said it was fixed in October. | Confirm it has stopped. At the lower threshold it will alert sooner if it has not. | 24395, 24738 |   |
| 18 | Earl | 6 | Verizon Wireless phones (ASN 6167) placed in Japan or Germany while the user was at work. | Report the bad locations to Microsoft. Do not register as a carrier: VSS-ID-002 skips only addresses in Canada, so it would not help. | 24315, 24346, 24642, 24700, 24764, 25017 |   |
| 19 | Doris | 19 | Earl's admin account running PowerShell on servers (9) and patching from application servers (10). | Best left alerting. A stolen admin login would look just like this. If it gets tiresome, patch from one dedicated machine and register that. Someone other than Earl should approve it. | 24320, 24343, 24354, 24454, 24512, 24556, 24603, 24616, 24684, 24709, 24753, 24840, 24897, 24904, 24934, 24948, 25053, 25123, 25142 |   |
| 20 | Earl | 6 | Large OneDrive uploads from six different PCs, first syncs and desktop backups. | Best left alerting. There is no fixed machine to pair with, and OneDrive is also a way to take data out. | 24494, 24561, 24696, 25011, 25112, 25139 |   |
| 21 | Earl | 18 | Sign-ins from Canadian carriers on phones or PCs we do not manage. All 18 were confirmed by the user. | Get these devices enrolled. Once they are compliant they stop alerting. | 24118, 24149, 24219, 24287, 24399, 24530, 24564, 24650, 24781, 24812, 24813, 24846, 24899, 24931, 24993, 25006, 25015, 25166 |   |
| Test fire |   |   |   |   |   |   |
| 22 | Earl | 0 | VSS-EP-004, the ransomware canary, raised nothing this quarter. Last test on record is November 5, 2025. | Touch a canary file at each of the five members and confirm the alert arrives. |   |   |
| 23 | Earl |   | The new exclusions should skip only the exact match. | Try two that must still alert: the scanner account from an ordinary PC, and a test upload over 500 MB from a PC to the backup storage address. |   |   |
| Also noticed |   |   |   |   |   |   |
| 24 | Earl |   | All but one of the register rows these rules use have ReviewBy March 31, 2027. If that date passes unreviewed, nearly 50 alerts a week come back at once. About 7 of those are from branch addresses, which drop to the outside threshold of 6, so they would be noisier than they are today. | Review the register during the March tuning pass, before the 31st. |   |   |
| 25 | Doris |   | An edit to the register now changes what we are alerted on. | Decide who may add or change a row, and have a second person check each one. |   |   |
| 26 | Earl |   | A spray of 5 or fewer accounts an hour still gets through. | Test a second rule that counts accounts per address over a full day. It needs the raw sign-in log to size. |   |   |
| 27 | Earl |   | VSS-ID-003, VSS-EP-002, VSS-NW-001 and VSS-NW-002 also count by clock hour but look back only one hour. If one starts partway through an hour, a burst is split between two runs and can stay under the limit. This is how they work today, and their limits did not change. | Check their start times and set them on the hour. At the next pass, give them the same two-hour look-back as VSS-ID-001. |   |   |
| 28 | Earl |   | VSS-ID-004 reads New-InboxRule and Set-InboxRule only. Rules made in desktop Outlook are usually logged as UpdateInboxRules. | Check whether our logs have those, and add them at the next pass. |   |   |
| 29 | Earl |   | VSS-EP-001 matches -e, -ec, -enc and -encodedcommand. PowerShell also accepts other short forms, such as -en and -encod. | Widen the pattern at the next pass. |   |   |
| 30 | Earl | 6 | Two threat list entries keep matching harmless sites: short-ly.example and cdn-tiles.example. | VSS-NW-004 is never narrowed, so ask the feed owner whether these two entries are out of date. | 24526, 24555, 24613, 24875, 24893, 24901 |   |
| 31 | Earl |   | The Portage Lake month-end batch alerted on September 30 and November 30, but not on October 31. The other four did. | Check that the October batch ran. It may simply have run before 7:00 pm. |   |   |
| 32 | Ann |   | 84 alert numbers between 24108 and 25202 are not in the export. | Confirm they are not alerts still open. If they are, the quarter is undercounted. |   |   |
