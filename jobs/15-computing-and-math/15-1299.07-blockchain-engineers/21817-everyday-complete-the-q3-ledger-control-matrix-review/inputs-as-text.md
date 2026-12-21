# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## MT-RCM\_2026-Q3.xlsx

[Open the file](inputs/MT-RCM_2026-Q3.xlsx) · Excel workbook, 21 KB

**Sheet: Summary**

| MilkTrail ledger: risk and control matrix review, Q3 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Henderson Bay Dairy Cooperative, Inc.   Review period 1 July to 30 September 2026   Matrix ref. MT-RCM 2026-Q3 |   |   |   |   |   |   |   |   |
| Risk | Risk statement | Q2 residual | Q2 band | Q3 residual | Q3 band | Change | Above appetite? | Main driver in Q3 |
| R1 | False lot or temperature record accepted on the ledger because too few organizations endorse it | 5 | Moderate |   |   |   |   |   |
| R2 | A stale, shared or compromised identity is used to transact or administer the network | 12 | High |   |   |   |   |   |
| R3 | Chaincode or channel configuration is changed outside governance | 4 | Low |   |   |   |   |   |
| R4 | Ordering service stops and lots cannot be posted or recalled | 15 | Critical |   |   |   |   |   |
| R5 | Ledger or state data cannot be recovered | 12 | High |   |   |   |   |   |
| R6 | Member price or quality data is disclosed to another organization | 4 | Low |   |   |   |   |   |
| R7 | Security events on ledger nodes are not seen or acted on | 3 | Low |   |   |   |   |   |
| R8 | Known weaknesses stay open on nodes or from security assessments | 8 | Moderate |   |   |   |   |   |
|   | Control results | Q2 |   | Q3 |   |   |   |   |
|   | Effective | 18 |   |   |   |   |   |   |
|   | Needs improvement | 1 |   |   |   |   |   |   |
|   | Ineffective | 2 |   |   |   |   |   |   |
|   | Not operated | 2 |   |   |   |   |   |   |
|   | Total controls | 23 |   |   |   |   |   |   |
| Overall statement to the IT Risk Committee (150 words at most) |   |   |   |   |   |   |   |   |
| Reviewer |   | Date |   |   |   |   |   |   |
| Accepted | Elizabeth Gray | Date |   |   |   |   |   |   |

**Sheet: Risks**

| Risk register |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Inherent scores set by the IT Risk Committee on 2026-01-20. Residual scores follow the Method tab. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Risk | Risk statement | Controls | Inherent likelihood | Inherent impact | Inherent score | Q2 residual likelihood | Q2 residual score | Q2 band | Q3 worst control result | Q3 residual likelihood | Q3 residual score | Q3 band | Q3 treatment note |
| R1 | False lot or temperature record accepted on the ledger because too few organizations endorse it | CFG-02, CFG-03 | 3 | 5 | 15 | 1 | 5 | Moderate |   |   |   |   |   |
| R2 | A stale, shared or compromised identity is used to transact or administer the network | IAM-01 to IAM-05 | 4 | 4 | 16 | 3 | 12 | High |   |   |   |   |   |
| R3 | Chaincode or channel configuration is changed outside governance | CFG-01, CHG-01 to CHG-04 | 3 | 4 | 12 | 1 | 4 | Low |   |   |   |   |   |
| R4 | Ordering service stops and lots cannot be posted or recalled | CFG-04 to CFG-06, IAM-03 | 3 | 5 | 15 | 3 | 15 | Critical |   |   |   |   |   |
| R5 | Ledger or state data cannot be recovered | OPS-01, OPS-02 | 3 | 4 | 12 | 3 | 12 | High |   |   |   |   |   |
| R6 | Member price or quality data is disclosed to another organization | PRV-01, PRV-02 | 3 | 4 | 12 | 1 | 4 | Low |   |   |   |   |   |
| R7 | Security events on ledger nodes are not seen or acted on | MON-01 | 3 | 3 | 9 | 1 | 3 | Low |   |   |   |   |   |
| R8 | Known weaknesses stay open on nodes or from security assessments | OPS-03, OPS-04, VUL-01 | 4 | 4 | 16 | 2 | 8 | Moderate |   |   |   |   |   |

**Sheet: Controls**

| Control matrix |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Shaded columns are completed for each quarter. Evidence position: 30 September 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Control | Domain | Risk | Control statement | Test criterion | Population | Owner | Evidence | Q2 result | Population size | Exceptions | Exception rate | Q3 result | Work done, evidence reference and observations | Finding ref. |
| CFG-01 | Configuration | R3 | Changes to a channel need agreement from a majority of its member organizations. | Application/Admins is MAJORITY Admins on the channel, and the Application group and its policies carry mod\_policy Admins. | Channels | Abebe Nguyen | config\_\*.json | Effective |   |   |   |   |   |   |
| CFG-02 | Configuration | R1 | Default endorsement policies need a majority of member organizations. | Application/Endorsement and Application/LifecycleEndorsement are both MAJORITY Endorsement. | Channels | Abebe Nguyen | config\_\*.json | Effective |   |   |   |   |   |   |
| CFG-03 | Configuration | R1 | No single organization can validate its own chaincode transaction. | The endorsement policy in force for the definition cannot be met by fewer than two organizations. | Committed chaincode definitions | Abebe Nguyen | lifecycle\_committed; config\_\*.json | Effective |   |   |   |   |   |   |
| CFG-04 | Configuration | R4 | Loss of one site does not stop ordering. | Five Raft consenters on the channel, and no site hosts three or more of them. | Channels | Abebe Nguyen | config\_\*.json; operations\_evidence, Nodes | Ineffective |   |   |   |   |   |   |
| CFG-05 | Configuration | R4 | Each consenter entry carries the certificate the orderer is using. | client\_tls\_cert and server\_tls\_cert in the entry match (by serial) the active TLS certificate of that orderer in the CA register. | Consenter entries, all channels | Sean James | config\_\*.json; ca\_certificates | Effective |   |   |   |   |   |   |
| CFG-06 | Configuration | R4 | Block cutting and capability levels match the approved baseline. | BatchSize, BatchTimeout and Capabilities equal the values on the Baselines tab. | Channels | Sean James | config\_\*.json | Effective |   |   |   |   |   |   |
| IAM-01 | Identity | R2 | Admin identities belong to one person each. | Assigned to one individual, by name or partner staff number. No MSP has more than three active admins. | Active admin identities | Richard Soto | ca\_certificates | Needs improvement |   |   |   |   |   |   |
| IAM-02 | Identity | R2 | Admin and orderer signing keys are held in a hardware security module. | key\_store is hsm for the enrollment certificate. | Active admin and orderer enrollment certificates | Richard Soto | ca\_certificates | Effective |   |   |   |   |   |   |
| IAM-03 | Identity | R2, R4 | Node and admin certificates are renewed before they expire. | At least 45 days left at quarter end, or a renewal ticket is open. | Active admin, peer and orderer certificates (enrollment and TLS) | Richard Soto | ca\_certificates | Effective |   |   |   |   |   |   |
| IAM-04 | Identity | R2 | Access ends when the person leaves or the system is retired. | Revoked within 5 business days after the deprovision date. | Identities with a deprovision date in the quarter | Richard Soto | ca\_certificates | Effective |   |   |   |   |   |   |
| IAM-05 | Identity | R2 | Peers reject revoked certificates. | The serial is in revocation\_list of the MSP in the channel configuration. | Revoked, unexpired enrollment certificates, counted once for each channel the MSP belongs to | Richard Soto | ca\_certificates; config\_\*.json | Effective |   |   |   |   |   |   |
| CHG-01 | Change | R3 | Chaincode goes live only with an approved change, code review and UAT sign-off. | Change record for that sequence number, with approval and UAT sign-off dated on or before the commit and a code reviewer named. | Definition sequence increments since Q2 close | Roy Valdez | lifecycle\_committed; change\_log; Baselines tab | Effective |   |   |   |   |   |   |
| CHG-02 | Change | R3 | Channel configuration updates are approved and correctly signed. | Change record for that config sequence, approved on or before the update, with signatures that satisfy the mod\_policy of the changed element. | Config sequence increments since Q2 close | Abebe Nguyen | config\_\*.json; change\_log; Baselines tab | Effective |   |   |   |   |   |   |
| CHG-03 | Change | R3 | Duties are separated on production changes. | Approver is neither requester nor implementer. Code reviewer is not the author. | Change records closed in the quarter | Roy Valdez | change\_log | Effective |   |   |   |   |   |   |
| CHG-04 | Change | R3 | Emergency changes are reviewed after the event. | Retrospective review within 2 business days. | Changes of type Emergency in the quarter | Roy Valdez | change\_log | Not operated |   |   |   |   |   |   |
| OPS-01 | Operations | R5 | Each channel has a weekly ledger snapshot in the vault. | Snapshot complete within 48 hours of the scheduled Sunday, and vault copy hash matches. | Scheduled snapshots (Sundays x channels) | Sean James | operations\_evidence, Snapshots | Effective |   |   |   |   |   |   |
| OPS-02 | Operations | R5 | Snapshots are proven by restore. | One test in the quarter: caught up within 4 hours, heights equal, state hash matches. | Channels | Sean James | operations\_evidence, Restore tests | Ineffective |   |   |   |   |   |   |
| OPS-03 | Operations | R8 | Nodes run a supported Fabric patch level. | At or above the minimum version on the Baselines tab. | Nodes | Sean James | operations\_evidence, Nodes | Effective |   |   |   |   |   |   |
| OPS-04 | Operations | R8 | Operations endpoints are closed to unauthenticated clients. | TLS enabled and client certificate required. | Nodes | Sean James | operations\_evidence, Nodes | Effective |   |   |   |   |   |   |
| MON-01 | Monitoring | R7 | High alerts are picked up quickly and tracked. | Acknowledged within 30 minutes and ticket recorded. | High severity alerts in the quarter | Astrid Russell | operations\_evidence, Alerts | Effective |   |   |   |   |   |   |
| PRV-01 | Privacy | R6 | Private data collections enforce membership and survive one peer loss. | memberOnlyRead and memberOnlyWrite true; requiredPeerCount 1 or more. | Private data collections | Stephanie Hicks | lifecycle\_committed | Effective |   |   |   |   |   |   |
| PRV-02 | Privacy | R6 | Collection members match the data-sharing schedule. | Member organizations equal the schedule on the Baselines tab. | Private data collections | Stephanie Hicks | lifecycle\_committed; Baselines tab | Effective |   |   |   |   |   |   |
| VUL-01 | Vulnerability | R8 | Security assessment findings are fixed on time. | Fixed by the due date, confirmed in the configuration or inventory exports. Due from report date: High 30 days, Medium 90, Low 180. | Assessment findings due on or before quarter end | Astrid Russell | SA report; change\_log; exports | Not operated |   |   |   |   |   |   |

**Sheet: Findings**

| Findings log 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One finding per root cause. New findings continue the numbering. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Finding | Raised | Control(s) | Risk(s) | Related refs | Condition | Root cause | Consequence | Corrective action required | Owner | Rating | Target date | Status at Q2 close | Status at Q3 close | Q3 evidence and comment |
| F-26-01 | Q1 | OPS-04 | R8 |   | Operations endpoint on peer0.eng answered without TLS. | Default core.yaml left in place at install. | Metrics and log level open to the ENG network. | Enable TLS and client certificates. | Sean James | High | 2026-05-15 | Closed 2026-05-11 | Closed |   |
| F-26-02 | Q1 | CHG-03 | R3 |   | One config change approved by its requester. | Delegate not set during leave. | Change made without independent approval. | Name a standing delegate approver. | Roy Valdez | Medium | 2026-06-30 | Closed 2026-06-18 | Closed |   |
| F-26-03 | Q2 | IAM-01 | R2 |   | hbdc-ops-admin is an active HBDCMSP admin identity shared by the ledger operations desk. | Set up for out-of-hours cover before named admins were enrolled. | Admin actions cannot be tied to a person. | Revoke hbdc-ops-admin. Enroll a named third admin. | Richard Soto | Medium | 2026-08-31 | Open |   |   |
| F-26-04 | Q2 | CFG-04 | R4 |   | Three of five consenters (orderer1, orderer2, orderer5) are at Watertown. | Canton data room not ready at go-live. | Loss of Watertown stops ordering on both channels. | Move orderer5 to Canton. | Abebe Nguyen | High | 2026-08-31 | Open |   |   |
| F-26-05 | Q2 | IAM-02 | R2 |   | sjames-oadmin key found in a file key store. | Re-enrolled from a laptop. | Orderer admin key could be copied. | Re-enroll in the HSM and destroy the file copy. | Richard Soto | High | 2026-06-15 | Closed 2026-06-12 | Closed |   |
| F-26-06 | Q2 | OPS-02 | R5 |   | No restore test for coldchain in Q2. | Test host had too little disk for coldchain. | Recovery of coldchain unproven. | Extend test host. Test both channels in Q3. | Sean James | High | 2026-09-30 | Open |   |   |

**Sheet: Exceptions register**

| Approved exceptions |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Approved by the Director, IT Risk &amp; Compliance. |   |   |   |   |   |   |
| Exception | Control(s) | Scope | Reason | Condition | Approved | Valid to |
| EX-2026-01 | OPS-03 | orderer1 to orderer5 on Fabric 2.5.11 | Upgrade held until after spring flush. | Upgrade by 31 July. | 2026-04-28 | 2026-07-31 |
| EX-2026-03 | PRV-01 | pdcHaulRates on coldchain, requiredPeerCount 0 | Pickups in no-signal areas failed when LBH peers were slow to answer. | Reconcile missing private data weekly. | 2026-07-27 | 2026-12-31 |
| EX-2026-04 | OPS-03 | peer1.eng on Fabric 2.5.11 | ENG change freeze, warehouse system cutover. | Upgrade by 31 October. | 2026-06-25 | 2026-10-31 |
| EX-2026-05 | CFG-02, CFG-03 | coldchain Application/Endorsement set to ANY, and the chaincode that uses it | ADL peers down after flooding. MAJORITY would leave no spare organization. | Revert to MAJORITY when ADL peers are back. | 2026-07-28 | 2026-08-31 |

**Sheet: Baselines**

| Baselines |   |   |   |   |
|---|---|---|---|---|
| Position at Q2 close (2026-06-30) and approved values. |   |   |   |   |
| Chaincode definitions at Q2 close |   |   |   |   |
| Channel | Chaincode | Version | Sequence | Endorsement policy |
| lottrace | lotregistry | 3.1 | 8 | AND('HBDCMSP.peer', OR('ADLMSP.peer', 'LBHMSP.peer', 'ENGMSP.peer')) |
| lottrace | labresult | 1.9 | 5 | AND('HBDCMSP.peer', 'ADLMSP.peer') |
| lottrace | recall | 2.1 | 4 | /Channel/Application/Endorsement |
| lottrace | premiumcalc | 1.4 | 6 | AND('HBDCMSP.peer', 'ADLMSP.peer') |
| coldchain | tempreading | 1.6 | 6 | /Channel/Application/Endorsement |
| coldchain | haulerevent | 2.0 | 3 | AND('HBDCMSP.peer', 'LBHMSP.peer') |
| coldchain | gaugecal | 1.1 | 2 | /Channel/Application/Endorsement |
| Channels at Q2 close |   |   |   |   |
| Channel | Config sequence | Consenters |   | Member organizations |
| lottrace | 21 | 5 |   | HBDC, LBH, ADL, ENG |
| coldchain | 14 | 5 |   | HBDC, LBH, ADL |
| Approved configuration values, both channels |   |   |   |   |
| Setting | Value |   |   |   |
| BatchSize max\_message\_count | 500 |   |   |   |
| BatchSize absolute\_max\_bytes | 10485760 (10 MB) |   |   |   |
| BatchSize preferred\_max\_bytes | 2097152 (2 MB) |   |   |   |
| BatchTimeout | 2s |   |   |   |
| Channel capability | V2\_0 |   |   |   |
| Orderer capability | V2\_0 |   |   |   |
| Application capability | V2\_5 |   |   |   |
| Minimum Fabric version, all nodes | 2.5.12 |   |   |   |
| Data-sharing schedule DSS-04 |   |   |   |   |
| Collection | Chaincode |   |   | Member organizations |
| pdcCustomerSpec | lotregistry |   |   | HBDC, ENG |
| pdcRawCounts | labresult |   |   | HBDC, ADL |
| pdcMilkPremium | premiumcalc |   |   | HBDC, ADL |
| pdcHaulRates | haulerevent |   |   | HBDC, LBH |
| Organizations and holidays |   |   |   |   |
| Code | MSP ID |   |   | Organization |
| HBDC | HBDCMSP, HBDCOrdererMSP |   |   | Henderson Bay Dairy Cooperative, Inc. |
| LBH | LBHMSP |   |   | Lakeshore Bulk Haulers |
| ADL | ADLMSP |   |   | Adirondack Dairy Laboratories |
| ENG | ENGMSP |   |   | Empire North Grocers Distribution |
| Holidays | 3 July, 7 September |   |   | Not business days |

**Sheet: Method**

| Method |   |
|---|---|
| IT Risk &amp; Compliance, ledger control testing. Version 2.1, January 2026. |   |
| Step | Rule |
| Population | Test every item in the population. No sampling. |
| Exception | An item that does not meet the criterion. Count an item once. An item covered by an approved exception that is still valid at quarter end is not counted; cite the exception in the observations. |
| Effective | No exceptions. |
| Needs improvement | Exceptions in 10% of the population or less. |
| Ineffective | Exceptions in more than 10% of the population. |
| Not operated | Nothing in the population this quarter. |
| Residual likelihood | Take the worst result among the controls listed for the risk, leaving out Not operated. Effective: inherent likelihood less 2. Needs improvement: less 1. Ineffective: no reduction. Never below 1. |
| Residual score | Residual likelihood x inherent impact. Impact is not reduced. |
| Bands | 1 to 4 Low. 5 to 9 Moderate. 10 to 14 High. 15 to 25 Critical. |
| Appetite | Moderate or below. Anything higher needs a treatment note on the Risks tab. |
| Findings | Every Needs improvement or Ineffective result links to a finding. One finding per root cause, listing all controls it affects. If an open finding already covers it, update that finding and do not raise another. |
| Finding rating | High if any control it affects is Ineffective because of it, otherwise Medium. |
| Target date | At the latest, High 30 days and Medium 90 days from the issue date of the matrix. Set an earlier date where the exposure calls for it. |
| Prior findings | Close only on evidence in the quarter-end exports. Otherwise carry forward and say whether overdue. |

## SA-2026-117\_assessment\_report.pdf

[Open the file](inputs/SA-2026-117_assessment_report.pdf) · PDF, 10 KB

```
--- page 1 of 4 ---
SA-2026-117   MilkTrail Ledger Security Assessment   Confidential
Page 1
Genesee Reach Cyber Assurance LLC
MilkTrail Ledger
Security Assessment Report
Client
Henderson Bay Dairy Cooperative, Inc., Watertown, NY
Report number
SA-2026-117
Issue date
14 August 2026 (final)
Fieldwork
20 July to 7 August 2026
Issued to
Elizabeth Gray, Director, IT Risk & Compliance
Astrid Russell, Manager, Security Operations
Classification
Confidential. Not for release to network partners without client approval.

--- page 2 of 4 ---
SA-2026-117   MilkTrail Ledger Security Assessment   Confidential
Page 2
1. Scope and approach
We assessed the MilkTrail permissioned ledger, a Hyperledger Fabric 2.5 network that records milk lots,
laboratory results, cheese vat genealogy and tanker temperatures for Henderson Bay Dairy Cooperative
(HBDC) and three partner organizations: Lakeshore Bulk Haulers (LBH), Adirondack Dairy Laboratories (ADL)
and Empire North Grocers Distribution (ENG).
Area
In scope
Method
Channels
lottrace, coldchain
Configuration block decoded and reviewed. Policy checks
repeated with test identities.
Nodes
5 orderers, 11 peers (peer4.hbdc was
retired during fieldwork)
Network scan from the plant VLAN and partner links.
Version and endpoint review.
Identities
Fabric CA registers for five MSPs
Review of admin enrollments. Replay with a revoked client
certificate.
Chaincode
Seven deployed definitions
Endorsement policy and collection review. Source code was
not in scope.
Plant gateways, the ERP and the partner networks behind their firewalls were out of scope. Tests that could
interrupt lot posting were run on 1 and 2 August outside plant receiving hours.
Ratings
Rating
Meaning
High
Could let a party alter, forge or block ledger records, or run an administrative function, with access it
can readily get.
Medium
Weakens a control that others still back up, or needs uncommon access.
Low
Good-practice gap with limited direct effect.
2. Summary of findings
We raised seven findings: three High, three Medium and one Low. No Critical weakness was found. Ordering,
certificate issue and key storage for named administrators were sound.
Ref
Rating
Finding
Where
SA-01
High
Operations endpoint on LBH peers answers without a client
certificate
peer0.lbh, peer1.lbh
SA-02
High
Default endorsement on coldchain can be met by one
organization
coldchain
SA-03
High
Revoked LBH client certificate is still accepted
lottrace, coldchain
SA-04
Medium
Shared administrator identity
HBDCMSP
SA-05
Medium
Two peers run older Fabric patch levels
peer1.adl, peer1.eng
SA-06
Medium
CouchDB reachable from the plant VLAN
peer1.hbdc
SA-07
Low
No anchor peer defined for ENG
lottrace

--- page 3 of 4 ---
SA-2026-117   MilkTrail Ledger Security Assessment   Confidential
Page 3
3. Findings in detail
SA-01  Operations endpoint on LBH peers answers without a client certificate
Rating: High    Where: peer0.lbh, peer1.lbh
Observation. Port 9443 on both LBH peers served metrics and accepted log-level changes over TLS without
asking for a client certificate.
$ curl -sk -X PUT -d '{"spec":"debug"}' https://peer0.lbh.milktrail.net:9443/logspec
HTTP/1.1 204 No Content
Effect. Anyone on the partner link can read node metrics and turn on debug logging, which writes transaction
detail to disk.
Recommendation. Set operations.tls.clientAuthRequired to true and list the accepted client root CAs on both
peers.
SA-02  Default endorsement on coldchain can be met by one organization
Rating: High    Where: coldchain
Observation. The channel configuration sets Application/Endorsement to ANY Endorsement. Chaincode
without its own policy falls back to it. Using one HBDC test peer we committed a valid temperature record that
no other organization had endorsed. tempreading and gaugecal are affected; haulerevent has its own policy.
HBDC staff told us the setting was made on 29 July as a temporary measure during the ADL outage.
"Endorsement": { "policy": { "type": 3, "value": { "rule": "ANY", "sub_policy": "Endorsement" }
} }
Effect. One organization can write tanker temperatures and gauge calibration results that all members then treat
as agreed. These records support milk acceptance decisions.
Recommendation. Restore MAJORITY as soon as ADL peers are in service. Consider explicit signature
policies for tempreading and gaugecal so a default change cannot weaken them.
SA-03  Revoked LBH client certificate is still accepted
Rating: High    Where: lottrace, coldchain
Observation. The certificate of lbh-dispatch-legacy was revoked at the LBH certificate authority on 21 July.
Peers on both channels still accepted proposals signed with it on 3 August. The revocation list held in the
LBHMSP definition of each channel was dated 19 May.
Error expected: "creator certificate is not valid". Actual result: status 200 on lottrace and on
coldchain.
Effect. Revocation at the CA has no effect on a channel until the list in the channel configuration is updated. A
retired gateway can still submit pickups.
Recommendation. Publish the current LBH list to the MSP definition in each channel. Add this step to the
revocation procedure for every organization.

--- page 4 of 4 ---
SA-2026-117   MilkTrail Ledger Security Assessment   Confidential
Page 4
SA-04  Shared administrator identity
Rating: Medium    Where: HBDCMSP
Observation. The HBDCMSP identity hbdc-ops-admin is used by several people on the ledger operations desk.
Its key is in the hardware module, but the PIN is shared.
Effect. Administrative transactions signed with it cannot be traced to a person.
Recommendation. Revoke the identity and enroll named administrators.
SA-05  Two peers run older Fabric patch levels
Rating: Medium    Where: peer1.adl, peer1.eng
Observation. peer1.adl runs 2.5.9 and peer1.eng runs 2.5.11. Other nodes were at 2.5.12 or 2.5.13, or had an
upgrade scheduled in August.
Effect. Published fixes in later 2.5 releases, including updated Go and library versions, are missing.
Recommendation. Bring both peers to the level of the rest of the network.
SA-06  CouchDB reachable from the plant VLAN
Rating: Medium    Where: peer1.hbdc
Observation. Port 5984 on peer1.hbdc answered from the plant VLAN. Authentication was on.
Effect. An attacker with the CouchDB password could change state data on this peer. Endorsements from it
would then disagree with other peers.
Recommendation. Bind CouchDB to the local interface and block the port at the firewall.
SA-07  No anchor peer defined for ENG
Rating: Low    Where: lottrace
Observation. The ENGMSP section of lottrace had no AnchorPeers value.
Effect. Other organizations may not discover ENG peers through gossip after a restart.
Recommendation. Add peer0.eng.milktrail.net:7051 as anchor peer.
4. Follow-up
Remediation is tracked by Henderson Bay Dairy Cooperative under its own due dates, counted from the issue
date of this report. No retest has been contracted for 2026. We recommend that closure of SA-02 and SA-03 be
confirmed from the decoded configuration of each channel.
```

## ca\_certificates\_20260930.csv

[Open the file](inputs/ca_certificates_20260930.csv) · CSV table, 17 KB

| enrollment\_id | id\_type | msp\_id | cert\_profile | assigned\_to | serial | not\_before | not\_after | key\_store | status | deprovision\_date | revoked\_on | revocation\_reason | renewal\_ticket |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| anguyen-admin | admin | HBDCMSP | enrollment | Abebe Nguyen | 09b68e45d2c2cc96b39341eb0e2c8a503612f0af | 2026-02-18T13:10Z | 2027-02-18T13:10Z | hsm | active |   |   |   |   |
| hbdc-ops-admin | admin | HBDCMSP | enrollment | Shared - ledger operations desk | 0dfc97024ad70902f91ce64644a37a7b6373bf2b | 2026-01-21T14:54Z | 2027-01-21T14:54Z | hsm | active |   |   |   |   |
| sjames-admin | admin | HBDCMSP | enrollment | Sean James | 0db234d6c823382531d6697ac05ceb7454182fc5 | 2026-02-18T12:55Z | 2027-02-18T12:55Z | hsm | active |   |   |   |   |
| peer0.hbdc.milktrail.net | peer | HBDCMSP | enrollment | Ledger platform | 0a844b45e88a0ddad3eeec058571d6a417882d7e | 2026-03-11T18:04Z | 2027-03-11T18:04Z | file | active |   |   |   |   |
| peer0.hbdc.milktrail.net | peer | HBDCMSP | tls | Ledger platform | 098251b8aa0067ef548830ffbc39eae01b30ef3d | 2026-03-11T16:24Z | 2027-03-11T16:24Z | file | active |   |   |   |   |
| peer1.hbdc.milktrail.net | peer | HBDCMSP | enrollment | Ledger platform | 08169395f56a7d2b7c36bc8b020f40bc7481335d | 2026-03-11T16:55Z | 2027-03-11T16:55Z | file | active |   |   |   |   |
| peer1.hbdc.milktrail.net | peer | HBDCMSP | tls | Ledger platform | 0a905bb9aaf081cfc7fdd9e299637d25b945679a | 2026-03-11T14:46Z | 2027-03-11T14:46Z | file | active |   |   |   |   |
| peer2.hbdc.milktrail.net | peer | HBDCMSP | enrollment | Ledger platform | 0fd757be67f98f475184aa00f6fafb6b2c750b97 | 2026-05-13T17:53Z | 2027-05-13T17:53Z | file | active |   |   |   |   |
| peer2.hbdc.milktrail.net | peer | HBDCMSP | tls | Ledger platform | 0fe7467e335bff98b8a596c986acc8e8deba75a7 | 2026-05-13T20:55Z | 2027-05-13T20:55Z | file | active |   |   |   |   |
| peer3.hbdc.milktrail.net | peer | HBDCMSP | enrollment | Ledger platform | 0ec796b69951f608363ffacf0fbe6d47814401c5 | 2026-05-13T13:54Z | 2027-05-13T13:54Z | file | active |   |   |   |   |
| peer3.hbdc.milktrail.net | peer | HBDCMSP | tls | Ledger platform | 0fd8826f6d4b0c8bbc2caa34cea4bd3a318b68f0 | 2026-05-13T13:16Z | 2027-05-13T13:16Z | file | active |   |   |   |   |
| peer4.hbdc.milktrail.net | peer | HBDCMSP | enrollment | Ledger platform | 0f7e17e8c5d80635eea7fe7ffe71d76867f1c334 | 2026-03-11T16:53Z | 2027-03-11T16:53Z | file | revoked | 2026-07-31 | 2026-08-04 | cessationofoperation |   |
| peer4.hbdc.milktrail.net | peer | HBDCMSP | tls | Ledger platform | 0f355976e056c2d3a1cae35641b22d4a6b872791 | 2026-03-11T20:30Z | 2027-03-11T20:30Z | file | revoked | 2026-07-31 | 2026-08-04 | cessationofoperation |   |
| c88213 | client | HBDCMSP | enrollment | Contractor 88213, ERP integration | 0e07e923c053fdea5f3bbcf46681f80d9062f21a | 2026-06-02T13:54Z | 2027-06-02T13:54Z | file | active | 2026-09-11 |   |   |   |
| gw-adams | client | HBDCMSP | enrollment | Plant gateway, Adams | 0a3e5a83de6402d3b8c436f2764c5b85cd982bd1 | 2026-06-15T14:39Z | 2027-06-15T14:39Z | file | active |   |   |   |   |
| gw-adams-old | client | HBDCMSP | enrollment | Plant gateway, Adams (replaced) | 0ceb60eb9ff8cd13d6693da3df53c757679c3bc6 | 2026-01-13T13:15Z | 2027-01-13T13:15Z | file | revoked | 2026-07-24 | 2026-07-27 | cessationofoperation |   |
| gw-boonville | client | HBDCMSP | enrollment | Plant gateway, Boonville | 0cc5af99583805f693810d7122a4b6a558bac171 | 2026-05-10T18:36Z | 2027-05-10T18:36Z | file | active |   |   |   |   |
| gw-canton | client | HBDCMSP | enrollment | Plant gateway, Canton | 09253ae56d99c62287fc42d13091ec294311416b | 2026-04-27T12:18Z | 2027-04-27T12:18Z | file | active |   |   |   |   |
| gw-canton-old | client | HBDCMSP | enrollment | Plant gateway, Canton (replaced) | 0a589ce0231a1c142d8b5cf890f4e96095ca09d3 | 2025-06-10T15:31Z | 2026-06-10T15:31Z | file | revoked | 2025-11-07 | 2025-11-10 | cessationofoperation |   |
| gw-carthage | client | HBDCMSP | enrollment | Plant gateway, Carthage | 0effcba6f126acf7f8376f817305346dfaa5aa98 | 2026-01-14T15:24Z | 2027-01-14T15:24Z | file | active |   |   |   |   |
| gw-gouverneur | client | HBDCMSP | enrollment | Plant gateway, Gouverneur | 0d940e280bb9c1e42b589b7c0979b6c55d1e7d65 | 2026-01-21T13:11Z | 2027-01-21T13:11Z | file | active |   |   |   |   |
| gw-lafargeville | client | HBDCMSP | enrollment | Plant gateway, LaFargeville (closed) | 0bf117f3de516f7ce49aa725f0c2798ec82af2f4 | 2025-12-16T16:46Z | 2026-12-16T16:46Z | file | revoked | 2026-03-31 | 2026-04-02 | cessationofoperation |   |
| gw-lowville | client | HBDCMSP | enrollment | Plant gateway, Lowville | 0a1b600c4266d0210ebe702ca135707051f1d67e | 2026-06-18T15:39Z | 2027-06-18T15:39Z | file | active |   |   |   |   |
| gw-malone | client | HBDCMSP | enrollment | Plant gateway, Malone | 0d45f1f035a278ec094bae80f9a12c7131e6de2e | 2026-02-26T17:53Z | 2027-02-26T17:53Z | file | active |   |   |   |   |
| gw-massena | client | HBDCMSP | enrollment | Plant gateway, Massena | 0f41b20c4eacebde21890a4d45058cc6cf04878f | 2026-01-12T19:24Z | 2027-01-12T19:24Z | file | active |   |   |   |   |
| gw-ogdensburg | client | HBDCMSP | enrollment | Plant gateway, Ogdensburg | 0f6e2a0fbcf755518924c906047785810fc410c0 | 2026-04-20T19:04Z | 2027-04-20T19:04Z | file | active |   |   |   |   |
| gw-oswego | client | HBDCMSP | enrollment | Plant gateway, Oswego | 0e6852e4f456abfc3c48389dbf840357a6af1dca | 2026-06-14T14:30Z | 2027-06-14T14:30Z | file | active |   |   |   |   |
| gw-potsdam | client | HBDCMSP | enrollment | Plant gateway, Potsdam | 0f4961cd13d584c26b8fb8e183da34483e6561fd | 2026-01-25T13:33Z | 2027-01-25T13:33Z | file | active |   |   |   |   |
| gw-pulaski | client | HBDCMSP | enrollment | Plant gateway, Pulaski | 0eb3b26e197c6b422513cb6c9e1ade67ac650cd3 | 2026-02-11T13:18Z | 2027-02-11T13:18Z | file | active |   |   |   |   |
| gw-rome | client | HBDCMSP | enrollment | Plant gateway, Rome | 0c7883fedc3c050522a41d11db26decd00a13791 | 2026-03-18T13:40Z | 2027-03-18T13:40Z | file | active |   |   |   |   |
| gw-watertown | client | HBDCMSP | enrollment | Plant gateway, Watertown | 0978a7ac945507c7457daada88a7b63d65dbc47f | 2026-01-18T15:08Z | 2027-01-18T15:08Z | file | active |   |   |   |   |
| svc-auditview | client | HBDCMSP | enrollment | Audit read-only viewer | 09c37a5bccf9657416d941e33209550839bf79b9 | 2026-03-13T12:55Z | 2027-03-13T12:55Z | file | active |   |   |   |   |
| svc-erp-lotpost | client | HBDCMSP | enrollment | ERP lot posting service | 0ccf3c58624dcf10fe4cadb5189a9f136888ed42 | 2026-03-27T13:37Z | 2027-03-27T13:37Z | file | active |   |   |   |   |
| svc-erp-pilot | client | HBDCMSP | enrollment | ERP pilot service | 0985e711c8bbf394e50d8ce4965d847faf366ef2 | 2026-02-10T18:38Z | 2027-02-10T18:38Z | file | revoked | 2026-06-12 | 2026-06-15 | cessationofoperation |   |
| svc-premium-batch | client | HBDCMSP | enrollment | Milk premium batch | 0aeb22b9a6bd68dc5498dfa569a101a8e9e8415c | 2026-03-21T15:39Z | 2027-03-21T15:39Z | file | active |   |   |   |   |
| svc-recall-api | client | HBDCMSP | enrollment | Recall desk API | 0b7734bf7a40351252aeda82b333d55d7d0c6c3d | 2026-03-17T19:13Z | 2027-03-17T19:13Z | file | active |   |   |   |   |
| u099731 | client | HBDCMSP | enrollment | Emp. 099731, quality desk | 0940194cbbd7be74a45260604c3373e3de3b9b3e | 2025-06-10T20:21Z | 2026-06-10T20:21Z | file | revoked | 2025-11-07 | 2025-11-10 | affiliationchanged |   |
| u101188 | client | HBDCMSP | enrollment | Emp. 101188, quality desk | 0d72101e5598236cb13538962d3ae084a742d9e1 | 2025-12-09T14:30Z | 2026-12-09T14:30Z | file | revoked | 2026-02-13 | 2026-02-17 | affiliationchanged |   |
| u104471 | client | HBDCMSP | enrollment | Emp. 104471, quality desk | 0bcdb76e45a34a5250ee5df7f00e2aa4f14a1757 | 2026-01-18T12:21Z | 2027-01-18T12:21Z | file | active |   |   |   |   |
| u106254 | client | HBDCMSP | enrollment | Emp. 106254, milk accounting | 0f7f2ee581e761eccd54e5fe331c84812a019f86 | 2026-05-12T15:49Z | 2027-05-12T15:49Z | file | revoked | 2026-08-21 | 2026-09-08 | affiliationchanged |   |
| u108815 | client | HBDCMSP | enrollment | Emp. 108815, milk accounting | 0984060f6c6f5e5a53a0149aac39722d0e919c58 | 2026-01-27T13:06Z | 2027-01-27T13:06Z | file | revoked | 2026-05-15 | 2026-05-18 | affiliationchanged |   |
| u109862 | client | HBDCMSP | enrollment | Emp. 109862, quality desk | 0dc964cd0b683354ded58b2ac159b7b6ef2e3c0d | 2026-01-21T13:48Z | 2027-01-21T13:48Z | file | active |   |   |   |   |
| u110937 | client | HBDCMSP | enrollment | Emp. 110937, quality desk | 0f844fd12b804b17760741e870983e1ed0481b3e | 2026-02-24T18:21Z | 2027-02-24T18:21Z | file | revoked | 2026-07-10 | 2026-07-13 | affiliationchanged |   |
| u112305 | client | HBDCMSP | enrollment | Emp. 112305, quality desk | 0e97a70c7a92a442232dac64e64a365b241ea89f | 2026-01-28T13:59Z | 2027-01-28T13:59Z | file | active |   |   |   |   |
| u113640 | client | HBDCMSP | enrollment | Emp. 113640, quality desk | 0d5d8767ec6305ddea39fc9ac5f3095581bbf90f | 2025-11-18T16:26Z | 2026-11-18T16:26Z | file | revoked | 2026-03-06 | 2026-03-09 | affiliationchanged |   |
| u115790 | client | HBDCMSP | enrollment | Emp. 115790, quality desk | 09886b5eba872fc526ad064cbf3c7f60a50473bc | 2026-05-27T14:46Z | 2027-05-27T14:46Z | file | active |   |   |   |   |
| u117048 | client | HBDCMSP | enrollment | Emp. 117048, quality desk | 0b06172906d062bde4171948142077b99927c6f7 | 2026-02-14T14:56Z | 2027-02-14T14:56Z | file | active |   |   |   |   |
| u120316 | client | HBDCMSP | enrollment | Emp. 120316, quality desk | 090aa1e7c7a4e40ffbb2093470db59c24f1e1161 | 2026-04-28T13:38Z | 2027-04-28T13:38Z | file | active |   |   |   |   |
| anguyen-oadmin | admin | HBDCOrdererMSP | enrollment | Abebe Nguyen | 0f2625d7af25c6662cde864d28ff8ec32ab3376c | 2026-02-18T19:55Z | 2027-02-18T19:55Z | hsm | active |   |   |   |   |
| sjames-oadmin | admin | HBDCOrdererMSP | enrollment | Sean James | 0f21bae1bbd0e9b7848ab9c720bbe41aa146c8c3 | 2026-06-12T13:47Z | 2027-06-12T13:47Z | hsm | active |   |   |   |   |
| orderer1.orderer.milktrail.net | orderer | HBDCOrdererMSP | enrollment | Ledger platform | 0b77cb2ccc012c64b1394207f5f7b3a26c69aaf6 | 2026-03-10T19:15Z | 2027-03-10T19:15Z | hsm | active |   |   |   |   |
| orderer1.orderer.milktrail.net | orderer | HBDCOrdererMSP | tls | Ledger platform | 0b84c106e8094774af8d81bed9538f508cdd624f | 2026-03-10T17:52Z | 2027-03-10T17:52Z | file | active |   |   |   |   |
| orderer2.orderer.milktrail.net | orderer | HBDCOrdererMSP | enrollment | Ledger platform | 0872a5a4a87f6fd7eabba59debae9912c234e187 | 2026-03-10T16:41Z | 2027-03-10T16:41Z | hsm | active |   |   |   |   |
| orderer2.orderer.milktrail.net | orderer | HBDCOrdererMSP | tls | Ledger platform | 0b90d2a4623845296b48e2f4be8a800d2577ac33 | 2025-11-02T13:55Z | 2026-11-02T13:55Z | file | active |   |   |   |   |
| orderer3.orderer.milktrail.net | orderer | HBDCOrdererMSP | enrollment | Ledger platform | 09b45e83eed5327016f1f111f22ab67fadcfb1e1 | 2026-04-21T16:11Z | 2027-04-21T16:11Z | hsm | active |   |   |   |   |
| orderer3.orderer.milktrail.net | orderer | HBDCOrdererMSP | tls | Ledger platform | 0d9bb3666cb901e8f5f9039a936647d814539369 | 2026-04-21T13:51Z | 2027-04-21T13:51Z | file | active |   |   |   |   |
| orderer4.orderer.milktrail.net | orderer | HBDCOrdererMSP | enrollment | Ledger platform | 0e89e30f0795d7153edfc64add9247942376f286 | 2026-03-10T17:10Z | 2027-03-10T17:10Z | hsm | active |   |   |   |   |
| orderer4.orderer.milktrail.net | orderer | HBDCOrdererMSP | tls | Ledger platform | 0febe0a2f1fda181e8e84b94ea5376c9781720cc | 2025-08-29T16:55Z | 2026-08-29T16:55Z | file | expired |   |   |   |   |
| orderer4.orderer.milktrail.net | orderer | HBDCOrdererMSP | tls | Ledger platform | 0cdfa50017fa5217817a7d071d635fc2c638a1fa | 2026-08-21T12:00Z | 2027-08-21T12:00Z | file | active |   |   |   |   |

… (45 more rows in the original file)

## change\_log\_2026-Q3.csv

[Open the file](inputs/change_log_2026-Q3.csv) · CSV table, 6 KB

| number | type | category | channel | item | version | resulting\_sequence | short\_description | related | requested\_by | code\_author | code\_reviewer | uat\_signoff\_on | approved\_by | approved\_on | implemented\_by |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CHG0048052 | Normal | Node |   | peer0.hbdc, peer1.hbdc |   |   | Upgrade Fabric 2.5.10 to 2.5.12 |   | Sean James |   |   |   | Abebe Nguyen | 2026-07-07 | Sean James |
| CHG0048063 | Normal | Node |   | orderer1 to orderer5 |   |   | Rolling upgrade Fabric 2.5.11 to 2.5.13, one node at a time |   | Sean James |   |   |   | Abebe Nguyen | 2026-07-14 | Sean James |
| CHG0048069 | Normal | Chaincode | lottrace | lotregistry | 3.2 | 9 | Add cheese vat split and merge events |   | Roy Valdez | Logan Fowler | Roy Valdez | 2026-07-17 | Abebe Nguyen | 2026-07-20 | Sean James |
| CHG0048078 | Normal | Chaincode | coldchain | haulerevent | 2.1 | 4 | Record tanker wash certificate on pickup; pdcHaulRates requiredPeerCount 1 to 0 | EX-2026-03 | Roy Valdez | Logan Fowler | Roy Valdez | 2026-07-24 | Abebe Nguyen | 2026-07-28 | Sean James |
| CHG0048086 | Normal | Channel config | coldchain | Application/Endorsement |   | 15 | Set default Endorsement to ANY while ADL peers are down | EX-2026-05 | Sean James |   |   |   | Abebe Nguyen | 2026-07-28 | Sean James |
| CHG0048093 | Normal | Node |   | peer4.hbdc |   |   | Decommission peer4 (LaFargeville plant closed) |   | Sean James |   |   |   | Abebe Nguyen | 2026-07-29 | Sean James |
| CHG0048102 | Standard | Channel config | lottrace | HBDCMSP/MSP |   | 22 | Publish HBDC CRL |   | Richard Soto |   |   |   | Abebe Nguyen | 2026-08-05 | Sean James |
| CHG0048119 | Standard | Channel config | coldchain | HBDCMSP/MSP |   | 16 | Publish HBDC CRL |   | Richard Soto |   |   |   | Abebe Nguyen | 2026-08-05 | Sean James |
| CHG0048127 | Normal | Chaincode | lottrace | labresult | 2.0 | 6 | Somatic cell count units; add retest flag |   | Roy Valdez | Logan Fowler | Roy Valdez | 2026-08-13 | Abebe Nguyen | 2026-08-10 | Sean James |
| CHG0048135 | Normal | Node |   | orderer5 |   |   | Move orderer5 from Watertown to Canton data room; host name unchanged | F-26-04 | Abebe Nguyen |   |   |   | Richard Soto | 2026-08-12 | Sean James |
| CHG0048145 | Normal | Chaincode | coldchain | tempreading | 1.7 | 7 | Batch probe readings per compartment |   | Logan Fowler | Roy Valdez | Logan Fowler | 2026-08-14 | Abebe Nguyen | 2026-08-17 | Sean James |
| CHG0048157 | Normal | Node |   | peer2.hbdc, peer3.hbdc |   |   | Upgrade Fabric 2.5.10 to 2.5.12 |   | Logan Fowler |   |   |   | Sean James | 2026-08-19 | Sean James |
| CHG0048171 | Normal | Channel config | lottrace | Orderer/ConsensusType |   | 23 | Replace orderer4 TLS certificate (old one expires 29 Aug) |   | Sean James |   |   |   | Abebe Nguyen | 2026-08-20 | Sean James |
| CHG0048188 | Standard | Channel config | lottrace | LBHMSP/MSP |   | 24 | Publish LBH CRL | SA-03 | LBH platform desk |   |   |   | Abebe Nguyen | 2026-08-26 | LBH platform desk |
| CHG0048207 | Normal | Chaincode | lottrace | premiumcalc | 1.5 | 7 | October 2026 protein and butterfat premium table |   | Stephanie Hicks | Logan Fowler | Roy Valdez | 2026-08-31 | Abebe Nguyen | 2026-09-01 | Sean James |
| CHG0048223 | Normal | Node |   | peer0.lbh, peer1.lbh |   |   | Require client certificates on operations endpoint | SA-01 | LBH platform desk |   |   |   | Abebe Nguyen | 2026-09-02 | LBH platform desk |
| CHG0048237 | Normal | Node |   | peer1.hbdc |   |   | Bind CouchDB to localhost; block 5984 from plant VLAN | SA-06 | Astrid Russell |   |   |   | Abebe Nguyen | 2026-09-03 | Sean James |
| CHG0048242 | Standard | Channel config | lottrace | HBDCMSP/MSP |   | 25 | Publish HBDC CRL |   | Richard Soto |   |   |   | Abebe Nguyen | 2026-09-09 | Sean James |
| CHG0048257 | Standard | Channel config | coldchain | HBDCMSP/MSP |   | 17 | Publish HBDC CRL |   | Richard Soto |   |   |   | Abebe Nguyen | 2026-09-09 | Sean James |
| CHG0048274 | Normal | Channel config | lottrace | ENGMSP |   | 26 | Publish ENG CRL; define ENG anchor peer | SA-07 | ENG platform desk |   |   |   | Abebe Nguyen | 2026-09-10 | ENG platform desk |
| CHG0048284 | Normal | Chaincode | lottrace | lotregistry | 3.3 | 10 | Traceability lot code source field for shipping events |   | Stephanie Hicks | Logan Fowler | Roy Valdez | 2026-09-11 | Abebe Nguyen | 2026-09-14 | Sean James |
| CHG0048299 | Normal | Node |   | monitoring |   |   | Route ledger High alerts to SOC paging queue |   | Astrid Russell |   |   |   | Abebe Nguyen | 2026-09-16 | Logan Fowler |
| CHG0048317 | Standard | Channel config | lottrace | ADLMSP/MSP |   | 27 | Publish ADL CRL |   | ADL platform desk |   |   |   | Abebe Nguyen | 2026-09-22 | ADL platform desk |
| CHG0048325 | Standard | Channel config | coldchain | ADLMSP/MSP |   | 18 | Publish ADL CRL |   | ADL platform desk |   |   |   | Abebe Nguyen | 2026-09-22 | ADL platform desk |
| CHG0048343 | Normal | Node |   | peer0.eng |   |   | Renew peer0 enrollment and TLS certificates |   | ENG platform desk |   |   |   | Abebe Nguyen | 2026-09-25 |   |
| CHG0048351 | Normal | Node |   | peer1.adl |   |   | Upgrade Fabric 2.5.9 to 2.5.13 | SA-05 | ADL platform desk |   |   |   |   |   |   |

… (more columns in the original file)

## config\_coldchain\_20260930.json

[Open the file](inputs/config_coldchain_20260930.json) · JSON data, 73 KB

```
{
  "channel_group": {
    "groups": {
      "Application": {
        "groups": {
          "HBDCMSP": {
            "groups": {},
            "mod_policy": "Admins",
            "policies": {
              "Admins": {
                "mod_policy": "Admins",
                "policy": {
                  "type": 1,
                  "value": {
                    "identities": [
                      {
                        "principal": {
                          "msp_identifier": "HBDCMSP",
                          "role": "ADMIN"
                        },
                        "principal_classification": "ROLE"
                      }
                    ],
                    "rule": {
                      "n_out_of": {
                        "n": 1,
                        "rules": [
                          {
                            "signed_by": 0
                          }
                        ]
                      }
                    },
                    "version": 0
                  }
                },
                "version": "0"
              },
              "Endorsement": {
                "mod_policy": "Admins",
                "policy": {
                  "type": 1,
                  "value": {
                    "identities": [
                      {
                        "principal": {
                          "msp_identifier": "HBDCMSP",
                          "role": "PEER"
                        },
                        "principal_classification": "ROLE"
                      }
                    ],
                    "rule": {
                      "n_out_of": {
                        "n": 1,
                        "rules": [
                          {
                            "signed_by": 0
                          }
                        ]
                      }
                    },
                    "version": 0
                  }
                },
                "version": "0"
              },
              "Readers": {
                "mod_policy": "Admins",
                "policy": {
                  "type": 1,
                  "value": {
                    "identities": [
                      {
                        "principal": {
                          "msp_identifier": "HBDCMSP",
                          "role": "ADMIN"
                        },
                        "principal_classification": "ROLE"
                      },
                      {
                        "principal": {
                          "msp_identifier": "HBDCMSP",
                          "role": "PEER"
                        },
                        "principal_classification": "ROLE"
                      },
                      {
                        "principal": {
                          "msp_identifier": "HBDCMSP",
                          "role": "CLIENT"
                        },
                        "principal_classification": "ROLE"
                      }
                    ],
                    "rule": {
                      "n_out_of": {
                        "n": 1,
                        "rules": [
                          {
                            "signed_by": 0
                          },
                          {
                            "signed_by": 1
                          },
                          {
                            "signed_by": 2
                          }
                        ]
                      }
                    },
                    "version": 0
                  }
                },
                "version": "0"
              },
              "Writers": {
                "mod_policy": "Admins",
                "policy": {
                  "type": 1,
                  "value": {
                    "identities": [
                      {
                        "principal": {
                          "msp_identifier": "HBDCMSP",
                          "role": "ADMIN"
                        },
                        "principal_classification": "ROLE"
                      },
                      {
                        "principal": {
                          "msp_identifier": "HBDCMSP",
                          "role": "CLIENT"
                        },
                        "principal_classification": "ROLE"
                      }
                    ],
                    "rule": {
                      "n_out_of": {
                        "n": 1,
                        "rules": [
                          {
                            "signed_by": 0
                          },
                          {
                            "signed_by": 1
                          }
                        ]
                      }
                    },
                    "version": 0
                  }
                },
                "version": "0"
              }
            },
            "values": {
              "MSP": {
                "mod_policy": "Admins",
                "value": {
                  "config": {
                    "admins": [],
                    "crypto_config": {
                      "identity_identifier_hash_function": "SHA256",
                      "signature_hash_family": "SHA2"
                    },
                    "fabric_node_ous": {
                      "admin_ou_identifier": {
                        "certificate": "LS0tLS1CRUdJTiBDRVJUSUZJQ0FURS0tLS0tCk1JSUNFRENDQWJlZ0F3SUJBZ0lVQXhWYWJZTEw2UHM1cytVRHJnN2ptOXRNam9rd0NnWUlLb1pJemowRUF3SXcKZmpFTE1Ba0dBMVVFQmhNQ1ZWTXhFVEFQQmdOVkJBZ01DRTVsZHlCWmIzSnJNUkl3RUFZRFZRUUhEQWxYWVhSbApjblJ2ZDI0eEtEQW1CZ05WQkFvTUgwaGxibVJsY25OdmJpQkNZWGtnUkdGcGNua2dRMjl2Y0dWeVlYUnBkbVV4CkhqQWNCZ05WQkFNTUZXTmhMbWhpWkdNdWJXbHNhM1J5WVdsc0xtNWxkREFlRncweU5EQXlNVEl4TlRBME1EQmEKRncwek9UQXlNRGd4TlRBME1EQmFNSDR4Q3pBSkJnTlZCQVlUQWxWVE1SRXdEd1lEVlFRSURBaE9aWGNnV1c5eQphekVTTUJBR0ExVUVCd3dKVjJGMFpYSjBiM2R1TVNnd0pnWURWUVFLREI5SVpXNWtaWEp6YjI0Z1FtRjVJRVJoCmFYSjVJRU52YjNCbGNtRjBhWFpsTVI0d0hBWURWUVFEREJWallTNW9ZbVJqTG0xcGJHdDBjbUZwYkM1dVpYUXcKV1RBVEJnY3Foa2pPUFFJQkJnZ3Foa2pPUFFNQkJ3TkNBQVFjQW9IRklMOUJaMldzR1d0eHpseWp6VmJPVVN0Zgpib1FidFRNbXpaNW14a1NSV3I3VHZBcmEvNytERmtJNE1QaG9sa05od2hlUFYwT0V4VDZqWXk5TW94TXdFVEFQCkJnTlZIUk1CQWY4RUJUQURBUUgvTUFvR0NDcUdTTTQ5QkFNQ0EwY0FNRVFDSUJIZDF6VTYrQnpPMC8zQW15UTUKSlQyalIxZUVoU1VqenNQZnB0Tmw5WTM3QWlBK2kxemNaWHlPcmVmTUlaNExpQlpjTG1ZWm9WRGdDcGJNcFJIUwp5a0lKQnc9PQotLS0tLUVORCBDRVJUSUZJQ0FURS0tLS0tCg==",
                        "organizational_unit_identifier": "admin"
                      },
                      "client_ou_identifier": {
                        "certificate": "LS0tLS1CRUdJTiBDRVJUSUZJQ0FURS0tLS0tCk1JSUNFRENDQWJlZ0F3SUJBZ0lVQXhWYWJZTEw2UHM1cytVRHJnN2ptOXRNam9rd0NnWUlLb1pJemowRUF3SXcKZmpFTE1Ba0dBMVVFQmhNQ1ZWTXhFVEFQQmdOVkJBZ01DRTVsZHlCWmIzSnJNUkl3RUFZRFZRUUhEQWxYWVhSbApjblJ2ZDI0eEtEQW1CZ05WQkFvTUgwaGxibVJsY25OdmJpQkNZWGtnUkdGcGNua2dRMjl2Y0dWeVlYUnBkbVV4CkhqQWNCZ05WQkFNTUZXTmhMbWhpWkdNdWJXbHNhM1J5WVdsc0xtNWxkREFlRncweU5EQXlNVEl4TlRBME1EQmEKRncwek9UQXlNRGd4TlRBME1EQmFNSDR4Q3pBSkJnTlZCQVlUQWxWVE1SRXdEd1lEVlFRSURBaE9aWGNnV1c5eQphekVTTUJBR0ExVUVCd3dKVjJGMFpYSjBiM2R1TVNnd0pnWURWUVFLREI5SVpXNWtaWEp6YjI0Z1FtRjVJRVJoCmFYSjVJRU52YjNCbGNtRjBhWFpsTVI0d0hBWURWUVFEREJWallTNW9ZbVJqTG0xcGJHdDBjbUZwYkM1dVpYUXcKV1RBVEJnY3Foa2pPUFFJQkJnZ3Foa2pPUFFNQkJ3TkNBQVFjQW9IRklMOUJaMldzR1d0eHpseWp6VmJPVVN0Zgpib1FidFRNbXpaNW14a1NSV3I3VHZBcmEvNytERmtJNE1QaG9sa05od2hlUFYwT0V4VDZqWXk5TW94TXdFVEFQCkJnTlZIUk1CQWY4RUJUQURBUUgvTUFvR0NDcUdTTTQ5QkFNQ0EwY0FNRVFDSUJIZDF6VTYrQnpPMC8zQW15UTUKSlQyalIxZUVoU1VqenNQZnB0Tmw5WTM3QWlBK2kxemNaWHlPcmVmTUlaNExpQlpjTG1ZWm9WRGdDcGJNcFJIUwp5a0lKQnc9PQotLS0tLUVORCBDRVJUSUZJQ0FURS0tLS0tCg==",
                        "organizational_unit_identifier": "client"
                      },
                      "orderer_ou_identifier": {
                        "certificate": "LS0tLS1CRUdJTiBDRVJUSUZJQ0FURS0tLS0tCk1JSUNFRENDQWJlZ0F3SUJBZ0lVQXhWYWJZTEw2UHM1cytVRHJnN2ptOXRNam9rd0NnWUlLb1pJemowRUF3SXcKZmpFTE1Ba0dBMVVFQmhNQ1ZWTXhFVEFQQmdOVkJBZ01DRTVsZHlCWmIzSnJNUkl3RUFZRFZRUUhEQWxYWVhSbApjblJ2ZDI0eEtEQW1CZ05WQkFvTUgwaGxibVJsY25OdmJpQkNZWGtnUkdGcGNua2dRMjl2Y0dWeVlYUnBkbVV4CkhqQWNCZ05WQkFNTUZXTmhMbWhpWkdNdWJXbHNhM1J5WVdsc0xtNWxkREFlRncweU5EQXlNVEl4TlRBME1EQmEKRncwek9UQXlNRGd4TlRBME1EQmFNSDR4Q3pBSkJnTlZCQVlUQWxWVE1SRXdEd1lEVlFRSURBaE9aWGNnV1c5eQphekVTTUJBR0ExVUVCd3dKVjJGMFpYSjBiM2R1TVNnd0pnWURWUVFLREI5SVpXNWtaWEp6YjI0Z1FtRjVJRVJoCmFYSjVJRU52YjNCbGNtRjBhWFpsTVI0d0hBWURWUVFEREJWallTNW9ZbVJqTG0xcGJHdDBjbUZwYkM1dVpYUXcKV1RBVEJnY3Foa2pPUFFJQkJnZ3Foa2pPUFFNQkJ3TkNBQVFjQW9IRklMOUJaMldzR1d0eHpseWp6VmJPVVN0Zgpib1FidFRNbXpaNW14a1NSV3I3VHZBcmEvNytERmtJNE1QaG9sa05od2hlUFYwT0V4VDZqWXk5TW94TXdFVEFQCkJnTlZIUk1CQWY4RUJUQURBUUgvTUFvR0NDcUdTTTQ5QkFNQ0EwY0FNRVFDSUJIZDF6VTYrQnpPMC8zQW15UTUKSlQyalIxZUVoU1VqenNQZnB0Tmw5WTM3QWlBK2kxemNaWHlPcmVmTUlaNExpQlpjTG1ZWm9WRGdDcGJNcFJIUwp5a0lKQnc9PQotLS0tLUVORCBDRVJUSUZJQ0FURS0tLS0tCg==",
                        "organizational_unit_identifier": "orderer"
                      },
                      "peer_ou_identifier": {
                        "certificate": "LS0tLS1CRUdJTiBDRVJUSUZJQ0FURS0tLS0tCk1JSUNFRENDQWJlZ0F3SUJBZ0lVQXhWYWJZTEw2UHM1cytVRHJnN2ptOXRNam9rd0NnWUlLb1pJemowRUF3SXcKZmpFTE1Ba0dBMVVFQmhNQ1ZWTXhFVEFQQmdOVkJBZ01DRTVsZHlCWmIzSnJNUkl3RUFZRFZRUUhEQWxYWVhSbApjblJ2ZDI0eEtEQW1CZ05WQkFvTUgwaGxibVJsY25OdmJpQkNZWGtnUkdGcGNua2dRMjl2Y0dWeVlYUnBkbVV4CkhqQWNCZ05WQkFNTUZXTmhMbWhpWkdNdWJXbHNhM1J5WVdsc0xtNWxkREFlRncweU5EQXlNVEl4TlRBME1EQmEKRncwek9UQXlNRGd4TlRBME1EQmFNSDR4Q3pBSkJnTlZCQVlUQWxWVE1SRXdEd1lEVlFRSURBaE9aWGNnV1c5eQphekVTTUJBR0ExVUVCd3dKVjJGMFpYSjBiM2R1TVNnd0pnWURWUVFLREI5SVpXNWtaWEp6YjI0Z1FtRjVJRVJoCmFYSjVJRU52YjNCbGNtRjBhWFpsTVI0d0hBWURWUVFEREJWallTNW9ZbVJqTG0xcGJHdDBjbUZwYkM1dVpYUXcKV1RBVEJnY3Foa2pPUFFJQkJnZ3Foa2pPUFFNQkJ3TkNBQVFjQW9IRklMOUJaMldzR1d0eHpseWp6VmJPVVN0Zgpib1FidFRNbXpaNW14a1NSV3I3VHZBcmEvNytERmtJNE1QaG9sa05od2hlUFYwT0V4VDZqWXk5TW94TXdFVEFQCkJnTlZIUk1CQWY4RUJUQURBUUgvTUFvR0NDcUdTTTQ5QkFNQ0EwY0FNRVFDSUJIZDF6VTYrQnpPMC8zQW15UTUKSlQyalIxZUVoU1VqenNQZnB0Tmw5WTM3QWlBK2kxemNaWHlPcmVmTUlaNExpQlpjTG1ZWm9WRGdDcGJNcFJIUwp5a0lKQnc9PQotLS0tLUVORCBDRVJUSUZJQ0FURS0tLS0tCg==",
                        "organizational_unit_identifier": "peer"
                      },
                      "enable": true
                    },
                    "intermediate_certs": [],
                    "name": "HBDCMSP",
                    "organizational_unit_identifiers": [],
                    "revocation_list": [
                      "LS0tLS1CRUdJTiBYNTA5IENSTC0tLS0tCk1JSUNhakNDQWhBQ0FRRXdDZ1lJS29aSXpqMEVBd0l3ZmpFTE1Ba0dBMVVFQmhNQ1ZWTXhFVEFQQmdOVkJBZ00KQ0U1bGR5QlpiM0pyTVJJd0VBWURWUVFIREFsWFlYUmxjblJ2ZDI0eEtEQW1CZ05WQkFvTUgwaGxibVJsY25OdgpiaUJDWVhrZ1JHRnBjbmtnUTI5dmNHVnlZWFJwZG1VeEhqQWNCZ05WQkFNTUZXTmhMbWhpWkdNdWJXbHNhM1J5CllXbHNMbTVsZEJjTk1qWXdPVEE1TVRNek1EQXdXaGNOTWpjeE1qTXhNREF3TURBd1dqQ0NBVjh3SlFJVURYSVEKSGxXWUkyeXhOVGlXTFRyZ2hLZEMyZUVYRFRJMk1ESXhOekUwTVRBd01Gb3dKUUlVRFYySForeGpCZDNxT2Z5YQp4Zk1KVllHNytROFhEVEkyTURNd09URTBNVEF3TUZvd0pRSVVDL0VYODk1UmIzemttcWNsOE1KNWpzZ3E4dlFYCkRUSTJNRFF3TWpFME1UQXdNRm93SlFJVUNZUUdEMnh2WGxwVG9CU2FyRGx5TFE2Um5GZ1hEVEkyTURVeE9ERTAKTVRBd01Gb3dKUUlVQ1lYbkVjaTc4NVRsRFl6a2xsMkVmNjgyYnZJWERUSTJNRFl4TlRFME1UQXdNRm93SlFJVQpENFJQMFN1QVN4ZDJCMEhvY0pnK0h0QklHejRYRFRJMk1EY3hNekUwTVRBd01Gb3dKUUlVRE90ZzY1LzR6UlBXCmFUMmozMVBIVjJlY084WVhEVEkyTURjeU56RTBNVEF3TUZvd0pRSVVEMzRYNk1YWUJqWHVwLzUvL25IWGFHZngKd3pRWERUSTJNRGd3TkRFME1UQXdNRm93SlFJVUQzOHU1WUhuWWV6TlZPWCtNeHlFZ1NvQm40WVhEVEkyTURrdwpPREUwTVRBd01Gb3dDZ1lJS29aSXpqMEVBd0lEU0FBd1JRSWdQengwN3RYZHFYdFRUaTN1SDB6aTdjL0FQcWg4Ci9mS2ZuU2kwVDBEM1piRUNJUURTZHVkNStkYWV2UjZ6TEw2VFRETlI3dlU5aUt4MDdRaS9QUUcyaUxrSEJnPT0KLS0tLS1FTkQgWDUwOSBDUkwtLS0tLQo="
                    ],
                    "root_certs": [

… (the rest is in the original file)
```

## config\_lottrace\_20260930.json

[Open the file](inputs/config_lottrace_20260930.json) · JSON data, 87 KB

```
{
  "channel_group": {
    "groups": {
      "Application": {
        "groups": {
          "HBDCMSP": {
            "groups": {},
            "mod_policy": "Admins",
            "policies": {
              "Admins": {
                "mod_policy": "Admins",
                "policy": {
                  "type": 1,
                  "value": {
                    "identities": [
                      {
                        "principal": {
                          "msp_identifier": "HBDCMSP",
                          "role": "ADMIN"
                        },
                        "principal_classification": "ROLE"
                      }
                    ],
                    "rule": {
                      "n_out_of": {
                        "n": 1,
                        "rules": [
                          {
                            "signed_by": 0
                          }
                        ]
                      }
                    },
                    "version": 0
                  }
                },
                "version": "0"
              },
              "Endorsement": {
                "mod_policy": "Admins",
                "policy": {
                  "type": 1,
                  "value": {
                    "identities": [
                      {
                        "principal": {
                          "msp_identifier": "HBDCMSP",
                          "role": "PEER"
                        },
                        "principal_classification": "ROLE"
                      }
                    ],
                    "rule": {
                      "n_out_of": {
                        "n": 1,
                        "rules": [
                          {
                            "signed_by": 0
                          }
                        ]
                      }
                    },
                    "version": 0
                  }
                },
                "version": "0"
              },
              "Readers": {
                "mod_policy": "Admins",
                "policy": {
                  "type": 1,
                  "value": {
                    "identities": [
                      {
                        "principal": {
                          "msp_identifier": "HBDCMSP",
                          "role": "ADMIN"
                        },
                        "principal_classification": "ROLE"
                      },
                      {
                        "principal": {
                          "msp_identifier": "HBDCMSP",
                          "role": "PEER"
                        },
                        "principal_classification": "ROLE"
                      },
                      {
                        "principal": {
                          "msp_identifier": "HBDCMSP",
                          "role": "CLIENT"
                        },
                        "principal_classification": "ROLE"
                      }
                    ],
                    "rule": {
                      "n_out_of": {
                        "n": 1,
                        "rules": [
                          {
                            "signed_by": 0
                          },
                          {
                            "signed_by": 1
                          },
                          {
                            "signed_by": 2
                          }
                        ]
                      }
                    },
                    "version": 0
                  }
                },
                "version": "0"
              },
              "Writers": {
                "mod_policy": "Admins",
                "policy": {
                  "type": 1,
                  "value": {
                    "identities": [
                      {
                        "principal": {
                          "msp_identifier": "HBDCMSP",
                          "role": "ADMIN"
                        },
                        "principal_classification": "ROLE"
                      },
                      {
                        "principal": {
                          "msp_identifier": "HBDCMSP",
                          "role": "CLIENT"
                        },
                        "principal_classification": "ROLE"
                      }
                    ],
                    "rule": {
                      "n_out_of": {
                        "n": 1,
                        "rules": [
                          {
                            "signed_by": 0
                          },
                          {
                            "signed_by": 1
                          }
                        ]
                      }
                    },
                    "version": 0
                  }
                },
                "version": "0"
              }
            },
            "values": {
              "MSP": {
                "mod_policy": "Admins",
                "value": {
                  "config": {
                    "admins": [],
                    "crypto_config": {
                      "identity_identifier_hash_function": "SHA256",
                      "signature_hash_family": "SHA2"
                    },
                    "fabric_node_ous": {
                      "admin_ou_identifier": {
                        "certificate": "LS0tLS1CRUdJTiBDRVJUSUZJQ0FURS0tLS0tCk1JSUNFRENDQWJlZ0F3SUJBZ0lVQXhWYWJZTEw2UHM1cytVRHJnN2ptOXRNam9rd0NnWUlLb1pJemowRUF3SXcKZmpFTE1Ba0dBMVVFQmhNQ1ZWTXhFVEFQQmdOVkJBZ01DRTVsZHlCWmIzSnJNUkl3RUFZRFZRUUhEQWxYWVhSbApjblJ2ZDI0eEtEQW1CZ05WQkFvTUgwaGxibVJsY25OdmJpQkNZWGtnUkdGcGNua2dRMjl2Y0dWeVlYUnBkbVV4CkhqQWNCZ05WQkFNTUZXTmhMbWhpWkdNdWJXbHNhM1J5WVdsc0xtNWxkREFlRncweU5EQXlNVEl4TlRBME1EQmEKRncwek9UQXlNRGd4TlRBME1EQmFNSDR4Q3pBSkJnTlZCQVlUQWxWVE1SRXdEd1lEVlFRSURBaE9aWGNnV1c5eQphekVTTUJBR0ExVUVCd3dKVjJGMFpYSjBiM2R1TVNnd0pnWURWUVFLREI5SVpXNWtaWEp6YjI0Z1FtRjVJRVJoCmFYSjVJRU52YjNCbGNtRjBhWFpsTVI0d0hBWURWUVFEREJWallTNW9ZbVJqTG0xcGJHdDBjbUZwYkM1dVpYUXcKV1RBVEJnY3Foa2pPUFFJQkJnZ3Foa2pPUFFNQkJ3TkNBQVFjQW9IRklMOUJaMldzR1d0eHpseWp6VmJPVVN0Zgpib1FidFRNbXpaNW14a1NSV3I3VHZBcmEvNytERmtJNE1QaG9sa05od2hlUFYwT0V4VDZqWXk5TW94TXdFVEFQCkJnTlZIUk1CQWY4RUJUQURBUUgvTUFvR0NDcUdTTTQ5QkFNQ0EwY0FNRVFDSUJIZDF6VTYrQnpPMC8zQW15UTUKSlQyalIxZUVoU1VqenNQZnB0Tmw5WTM3QWlBK2kxemNaWHlPcmVmTUlaNExpQlpjTG1ZWm9WRGdDcGJNcFJIUwp5a0lKQnc9PQotLS0tLUVORCBDRVJUSUZJQ0FURS0tLS0tCg==",
                        "organizational_unit_identifier": "admin"
                      },
                      "client_ou_identifier": {
                        "certificate": "LS0tLS1CRUdJTiBDRVJUSUZJQ0FURS0tLS0tCk1JSUNFRENDQWJlZ0F3SUJBZ0lVQXhWYWJZTEw2UHM1cytVRHJnN2ptOXRNam9rd0NnWUlLb1pJemowRUF3SXcKZmpFTE1Ba0dBMVVFQmhNQ1ZWTXhFVEFQQmdOVkJBZ01DRTVsZHlCWmIzSnJNUkl3RUFZRFZRUUhEQWxYWVhSbApjblJ2ZDI0eEtEQW1CZ05WQkFvTUgwaGxibVJsY25OdmJpQkNZWGtnUkdGcGNua2dRMjl2Y0dWeVlYUnBkbVV4CkhqQWNCZ05WQkFNTUZXTmhMbWhpWkdNdWJXbHNhM1J5WVdsc0xtNWxkREFlRncweU5EQXlNVEl4TlRBME1EQmEKRncwek9UQXlNRGd4TlRBME1EQmFNSDR4Q3pBSkJnTlZCQVlUQWxWVE1SRXdEd1lEVlFRSURBaE9aWGNnV1c5eQphekVTTUJBR0ExVUVCd3dKVjJGMFpYSjBiM2R1TVNnd0pnWURWUVFLREI5SVpXNWtaWEp6YjI0Z1FtRjVJRVJoCmFYSjVJRU52YjNCbGNtRjBhWFpsTVI0d0hBWURWUVFEREJWallTNW9ZbVJqTG0xcGJHdDBjbUZwYkM1dVpYUXcKV1RBVEJnY3Foa2pPUFFJQkJnZ3Foa2pPUFFNQkJ3TkNBQVFjQW9IRklMOUJaMldzR1d0eHpseWp6VmJPVVN0Zgpib1FidFRNbXpaNW14a1NSV3I3VHZBcmEvNytERmtJNE1QaG9sa05od2hlUFYwT0V4VDZqWXk5TW94TXdFVEFQCkJnTlZIUk1CQWY4RUJUQURBUUgvTUFvR0NDcUdTTTQ5QkFNQ0EwY0FNRVFDSUJIZDF6VTYrQnpPMC8zQW15UTUKSlQyalIxZUVoU1VqenNQZnB0Tmw5WTM3QWlBK2kxemNaWHlPcmVmTUlaNExpQlpjTG1ZWm9WRGdDcGJNcFJIUwp5a0lKQnc9PQotLS0tLUVORCBDRVJUSUZJQ0FURS0tLS0tCg==",
                        "organizational_unit_identifier": "client"
                      },
                      "orderer_ou_identifier": {
                        "certificate": "LS0tLS1CRUdJTiBDRVJUSUZJQ0FURS0tLS0tCk1JSUNFRENDQWJlZ0F3SUJBZ0lVQXhWYWJZTEw2UHM1cytVRHJnN2ptOXRNam9rd0NnWUlLb1pJemowRUF3SXcKZmpFTE1Ba0dBMVVFQmhNQ1ZWTXhFVEFQQmdOVkJBZ01DRTVsZHlCWmIzSnJNUkl3RUFZRFZRUUhEQWxYWVhSbApjblJ2ZDI0eEtEQW1CZ05WQkFvTUgwaGxibVJsY25OdmJpQkNZWGtnUkdGcGNua2dRMjl2Y0dWeVlYUnBkbVV4CkhqQWNCZ05WQkFNTUZXTmhMbWhpWkdNdWJXbHNhM1J5WVdsc0xtNWxkREFlRncweU5EQXlNVEl4TlRBME1EQmEKRncwek9UQXlNRGd4TlRBME1EQmFNSDR4Q3pBSkJnTlZCQVlUQWxWVE1SRXdEd1lEVlFRSURBaE9aWGNnV1c5eQphekVTTUJBR0ExVUVCd3dKVjJGMFpYSjBiM2R1TVNnd0pnWURWUVFLREI5SVpXNWtaWEp6YjI0Z1FtRjVJRVJoCmFYSjVJRU52YjNCbGNtRjBhWFpsTVI0d0hBWURWUVFEREJWallTNW9ZbVJqTG0xcGJHdDBjbUZwYkM1dVpYUXcKV1RBVEJnY3Foa2pPUFFJQkJnZ3Foa2pPUFFNQkJ3TkNBQVFjQW9IRklMOUJaMldzR1d0eHpseWp6VmJPVVN0Zgpib1FidFRNbXpaNW14a1NSV3I3VHZBcmEvNytERmtJNE1QaG9sa05od2hlUFYwT0V4VDZqWXk5TW94TXdFVEFQCkJnTlZIUk1CQWY4RUJUQURBUUgvTUFvR0NDcUdTTTQ5QkFNQ0EwY0FNRVFDSUJIZDF6VTYrQnpPMC8zQW15UTUKSlQyalIxZUVoU1VqenNQZnB0Tmw5WTM3QWlBK2kxemNaWHlPcmVmTUlaNExpQlpjTG1ZWm9WRGdDcGJNcFJIUwp5a0lKQnc9PQotLS0tLUVORCBDRVJUSUZJQ0FURS0tLS0tCg==",
                        "organizational_unit_identifier": "orderer"
                      },
                      "peer_ou_identifier": {
                        "certificate": "LS0tLS1CRUdJTiBDRVJUSUZJQ0FURS0tLS0tCk1JSUNFRENDQWJlZ0F3SUJBZ0lVQXhWYWJZTEw2UHM1cytVRHJnN2ptOXRNam9rd0NnWUlLb1pJemowRUF3SXcKZmpFTE1Ba0dBMVVFQmhNQ1ZWTXhFVEFQQmdOVkJBZ01DRTVsZHlCWmIzSnJNUkl3RUFZRFZRUUhEQWxYWVhSbApjblJ2ZDI0eEtEQW1CZ05WQkFvTUgwaGxibVJsY25OdmJpQkNZWGtnUkdGcGNua2dRMjl2Y0dWeVlYUnBkbVV4CkhqQWNCZ05WQkFNTUZXTmhMbWhpWkdNdWJXbHNhM1J5WVdsc0xtNWxkREFlRncweU5EQXlNVEl4TlRBME1EQmEKRncwek9UQXlNRGd4TlRBME1EQmFNSDR4Q3pBSkJnTlZCQVlUQWxWVE1SRXdEd1lEVlFRSURBaE9aWGNnV1c5eQphekVTTUJBR0ExVUVCd3dKVjJGMFpYSjBiM2R1TVNnd0pnWURWUVFLREI5SVpXNWtaWEp6YjI0Z1FtRjVJRVJoCmFYSjVJRU52YjNCbGNtRjBhWFpsTVI0d0hBWURWUVFEREJWallTNW9ZbVJqTG0xcGJHdDBjbUZwYkM1dVpYUXcKV1RBVEJnY3Foa2pPUFFJQkJnZ3Foa2pPUFFNQkJ3TkNBQVFjQW9IRklMOUJaMldzR1d0eHpseWp6VmJPVVN0Zgpib1FidFRNbXpaNW14a1NSV3I3VHZBcmEvNytERmtJNE1QaG9sa05od2hlUFYwT0V4VDZqWXk5TW94TXdFVEFQCkJnTlZIUk1CQWY4RUJUQURBUUgvTUFvR0NDcUdTTTQ5QkFNQ0EwY0FNRVFDSUJIZDF6VTYrQnpPMC8zQW15UTUKSlQyalIxZUVoU1VqenNQZnB0Tmw5WTM3QWlBK2kxemNaWHlPcmVmTUlaNExpQlpjTG1ZWm9WRGdDcGJNcFJIUwp5a0lKQnc9PQotLS0tLUVORCBDRVJUSUZJQ0FURS0tLS0tCg==",
                        "organizational_unit_identifier": "peer"
                      },
                      "enable": true
                    },
                    "intermediate_certs": [],
                    "name": "HBDCMSP",
                    "organizational_unit_identifiers": [],
                    "revocation_list": [
                      "LS0tLS1CRUdJTiBYNTA5IENSTC0tLS0tCk1JSUNhakNDQWhBQ0FRRXdDZ1lJS29aSXpqMEVBd0l3ZmpFTE1Ba0dBMVVFQmhNQ1ZWTXhFVEFQQmdOVkJBZ00KQ0U1bGR5QlpiM0pyTVJJd0VBWURWUVFIREFsWFlYUmxjblJ2ZDI0eEtEQW1CZ05WQkFvTUgwaGxibVJsY25OdgpiaUJDWVhrZ1JHRnBjbmtnUTI5dmNHVnlZWFJwZG1VeEhqQWNCZ05WQkFNTUZXTmhMbWhpWkdNdWJXbHNhM1J5CllXbHNMbTVsZEJjTk1qWXdPVEE1TVRNek1EQXdXaGNOTWpjeE1qTXhNREF3TURBd1dqQ0NBVjh3SlFJVURYSVEKSGxXWUkyeXhOVGlXTFRyZ2hLZEMyZUVYRFRJMk1ESXhOekUwTVRBd01Gb3dKUUlVRFYySForeGpCZDNxT2Z5YQp4Zk1KVllHNytROFhEVEkyTURNd09URTBNVEF3TUZvd0pRSVVDL0VYODk1UmIzemttcWNsOE1KNWpzZ3E4dlFYCkRUSTJNRFF3TWpFME1UQXdNRm93SlFJVUNZUUdEMnh2WGxwVG9CU2FyRGx5TFE2Um5GZ1hEVEkyTURVeE9ERTAKTVRBd01Gb3dKUUlVQ1lYbkVjaTc4NVRsRFl6a2xsMkVmNjgyYnZJWERUSTJNRFl4TlRFME1UQXdNRm93SlFJVQpENFJQMFN1QVN4ZDJCMEhvY0pnK0h0QklHejRYRFRJMk1EY3hNekUwTVRBd01Gb3dKUUlVRE90ZzY1LzR6UlBXCmFUMmozMVBIVjJlY084WVhEVEkyTURjeU56RTBNVEF3TUZvd0pRSVVEMzRYNk1YWUJqWHVwLzUvL25IWGFHZngKd3pRWERUSTJNRGd3TkRFME1UQXdNRm93SlFJVUQzOHU1WUhuWWV6TlZPWCtNeHlFZ1NvQm40WVhEVEkyTURrdwpPREUwTVRBd01Gb3dDZ1lJS29aSXpqMEVBd0lEU0FBd1JRSWdQengwN3RYZHFYdFRUaTN1SDB6aTdjL0FQcWg4Ci9mS2ZuU2kwVDBEM1piRUNJUURTZHVkNStkYWV2UjZ6TEw2VFRETlI3dlU5aUt4MDdRaS9QUUcyaUxrSEJnPT0KLS0tLS1FTkQgWDUwOSBDUkwtLS0tLQo="
                    ],
                    "root_certs": [

… (the rest is in the original file)
```

## lifecycle\_committed\_20260930.txt

[Open the file](inputs/lifecycle_committed_20260930.txt) · text, 9 KB

```
# MilkTrail ledger - committed chaincode definitions
# Exported 2026-09-30 22:15 ET from cli.hbdc.milktrail.net (Fabric 2.5) by job LEDGER-EXP-04
# The export job prints the decoded endorsement policy and collection membership under each definition.

#------------------------------------------------------------------------------
# CHANNEL lottrace
#------------------------------------------------------------------------------
$ peer lifecycle chaincode querycommitted -C lottrace -n lotregistry --output json
{
  "sequence": 10,
  "version": "3.3",
  "endorsement_plugin": "escc",
  "validation_plugin": "vscc",
  "validation_parameter": "ClUSGhIYCAISAggAEhASDggBEgIIARICCAISAggDGg0SCwoHSEJEQ01TUBADGgwSCgoGQURMTVNQEAMaDBIKCgZMQkhNU1AQAxoMEgoKBkVOR01TUBAD",
  "collections": {
    "config": [
      {
        "Payload": {
          "StaticCollectionConfig": {
            "name": "pdcCustomerSpec",
            "member_orgs_policy": {
              "Payload": {
                "SignaturePolicy": {
                  "rule": {
                    "Type": {
                      "NOutOf": {
                        "n": 1,
                        "rules": [
                          {
                            "Type": {
                              "SignedBy": 0
                            }
                          },
                          {
                            "Type": {
                              "SignedBy": 1
                            }
                          }
                        ]
                      }
                    }
                  },
                  "identities": [
                    {
                      "principal": "CgdIQkRDTVNQ"
                    },
                    {
                      "principal": "CgZFTkdNU1A="
                    }
                  ]
                }
              }
            },
            "required_peer_count": 1,
            "maximum_peer_count": 3,
            "block_to_live": 0,
            "member_only_read": true,
            "member_only_write": true
          }
        }
      }
    ]
  },
  "approvals": {
    "HBDCMSP": true,
    "LBHMSP": true,
    "ADLMSP": true,
    "ENGMSP": true
  }
}
# endorsement policy: AND('HBDCMSP.peer', OR('ADLMSP.peer', 'LBHMSP.peer', 'ENGMSP.peer'))
# collection pdcCustomerSpec: members HBDCMSP, ENGMSP

$ peer lifecycle chaincode querycommitted -C lottrace -n labresult --output json
{
  "sequence": 6,
  "version": "2.0",
  "endorsement_plugin": "escc",
  "validation_plugin": "vscc",
  "validation_parameter": "CisSDBIKCAISAggAEgIIARoNEgsKB0hCRENNU1AQAxoMEgoKBkFETE1TUBAD",
  "collections": {
    "config": [
      {
        "Payload": {
          "StaticCollectionConfig": {
            "name": "pdcRawCounts",
            "member_orgs_policy": {
              "Payload": {
                "SignaturePolicy": {
                  "rule": {
                    "Type": {
                      "NOutOf": {
                        "n": 1,
                        "rules": [
                          {
                            "Type": {
                              "SignedBy": 0
                            }
                          },
                          {
                            "Type": {
                              "SignedBy": 1
                            }
                          }
                        ]
                      }
                    }
                  },
                  "identities": [
                    {
                      "principal": "CgdIQkRDTVNQ"
                    },
                    {
                      "principal": "CgZBRExNU1A="
                    }
                  ]
                }
              }
            },
            "required_peer_count": 1,
            "maximum_peer_count": 3,
            "block_to_live": 1000000,
            "member_only_read": true,
            "member_only_write": true
          }
        }
      }
    ]
  },
  "approvals": {
    "HBDCMSP": true,
    "LBHMSP": true,
    "ADLMSP": true,
    "ENGMSP": true
  }
}
# endorsement policy: AND('HBDCMSP.peer', 'ADLMSP.peer')
# collection pdcRawCounts: members HBDCMSP, ADLMSP

$ peer lifecycle chaincode querycommitted -C lottrace -n recall --output json
{
  "sequence": 4,
  "version": "2.1",
  "endorsement_plugin": "escc",
  "validation_plugin": "vscc",
  "validation_parameter": "EiAvQ2hhbm5lbC9BcHBsaWNhdGlvbi9FbmRvcnNlbWVudA==",
  "collections": {},
  "approvals": {
    "HBDCMSP": true,
    "LBHMSP": true,
    "ADLMSP": true,
    "ENGMSP": true
  }
}
# endorsement policy: channel config policy reference /Channel/Application/Endorsement

$ peer lifecycle chaincode querycommitted -C lottrace -n premiumcalc --output json
{
  "sequence": 7,
  "version": "1.5",
  "endorsement_plugin": "escc",
  "validation_plugin": "vscc",
  "validation_parameter": "CisSDBIKCAISAggAEgIIARoNEgsKB0hCRENNU1AQAxoMEgoKBkFETE1TUBAD",
  "collections": {
    "config": [
      {
        "Payload": {
          "StaticCollectionConfig": {
            "name": "pdcMilkPremium",
            "member_orgs_policy": {
              "Payload": {
                "SignaturePolicy": {
                  "rule": {
                    "Type": {
                      "NOutOf": {
                        "n": 1,
                        "rules": [
                          {
                            "Type": {
                              "SignedBy": 0
                            }
                          },
                          {
                            "Type": {
                              "SignedBy": 1
                            }
                          }
                        ]
                      }
                    }
                  },
                  "identities": [
                    {
                      "principal": "CgdIQkRDTVNQ"
                    },
                    {
                      "principal": "CgZBRExNU1A="
                    }
                  ]
                }
              }
            },
            "required_peer_count": 1,
            "maximum_peer_count": 3,
            "block_to_live": 0,
            "member_only_read": true,
            "member_only_write": true
          }
        }
      }
    ]
  },
  "approvals": {
    "HBDCMSP": true,
    "LBHMSP": true,
    "ADLMSP": true,
    "ENGMSP": true
  }
}
# endorsement policy: AND('HBDCMSP.peer', 'ADLMSP.peer')
# collection pdcMilkPremium: members HBDCMSP, ADLMSP

#------------------------------------------------------------------------------
# CHANNEL coldchain
#------------------------------------------------------------------------------
$ peer lifecycle chaincode querycommitted -C coldchain -n tempreading --output json
{
  "sequence": 7,
  "version": "1.7",
  "endorsement_plugin": "escc",
  "validation_plugin": "vscc",
  "validation_parameter": "EiAvQ2hhbm5lbC9BcHBsaWNhdGlvbi9FbmRvcnNlbWVudA==",
  "collections": {},
  "approvals": {
    "HBDCMSP": true,
    "LBHMSP": true,
    "ADLMSP": true
  }
}
# endorsement policy: channel config policy reference /Channel/Application/Endorsement

$ peer lifecycle chaincode querycommitted -C coldchain -n haulerevent --output json
{
  "sequence": 5,
  "version": "2.1",
  "endorsement_plugin": "escc",
  "validation_plugin": "vscc",
  "validation_parameter": "Cj0SEBIOCAISAggAEgIIARICCAIaDRILCgdIQkRDTVNQEAMaDBIKCgZMQkhNU1AQAxoMEgoKBkFETE1TUBAD",
  "collections": {
    "config": [
      {
        "Payload": {
          "StaticCollectionConfig": {
            "name": "pdcHaulRates",
            "member_orgs_policy": {
              "Payload": {
                "SignaturePolicy": {
                  "rule": {
                    "Type": {
                      "NOutOf": {
                        "n": 1,
                        "rules": [
                          {
                            "Type": {
                              "SignedBy": 0
                            }
                          },
                          {
                            "Type": {
                              "SignedBy": 1
                            }
                          }
                        ]
                      }
                    }
                  },
                  "identities": [
                    {
                      "principal": "CgdIQkRDTVNQ"
                    },
                    {
                      "principal": "CgZMQkhNU1A="
                    }
                  ]
                }
              }
            },
            "required_peer_count": 0,
            "maximum_peer_count": 3,
            "block_to_live": 0,
            "member_only_read": true,
            "member_only_write": true
          }
        }
      }
    ]
  },
  "approvals": {
    "HBDCMSP": true,
    "LBHMSP": true,
    "ADLMSP": true
  }
}
# endorsement policy: OutOf(2, 'HBDCMSP.peer', 'LBHMSP.peer', 'ADLMSP.peer')
# collection pdcHaulRates: members HBDCMSP, LBHMSP

$ peer lifecycle chaincode querycommitted -C coldchain -n gaugecal --output json
{
  "sequence": 2,
  "version": "1.1",
  "endorsement_plugin": "escc",
  "validation_plugin": "vscc",
  "validation_parameter": "EiAvQ2hhbm5lbC9BcHBsaWNhdGlvbi9FbmRvcnNlbWVudA==",
  "collections": {},
  "approvals": {
    "HBDCMSP": true,
    "LBHMSP": true,
    "ADLMSP": true
  }
}
# endorsement policy: channel config policy reference /Channel/Application/Endorsement
```

## operations\_evidence\_2026-Q3.xlsx

[Open the file](inputs/operations_evidence_2026-Q3.xlsx) · Excel workbook, 15 KB

**Sheet: Nodes**

| Node inventory, MilkTrail ledger |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| State at 2026-09-30 22:20 ET. Channel relation from osnadmin (orderers) and peer channel getinfo (peers). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Node | Role | Organization | Site | Fabric version | State database | Operations endpoint TLS | Operations client cert required | CouchDB bind address | lottrace relation | lottrace height | coldchain relation | coldchain height | Last restart |
| orderer1.orderer.milktrail.net | Orderer | HBDC | Watertown | 2.5.13 | n/a | Enabled | Yes | n/a | consenter | 1846212 | consenter | 5210887 | 2026-07-16 21:08 |
| orderer2.orderer.milktrail.net | Orderer | HBDC | Watertown | 2.5.13 | n/a | Enabled | Yes | n/a | consenter | 1846212 | consenter | 5210887 | 2026-07-16 21:31 |
| orderer3.orderer.milktrail.net | Orderer | HBDC | Lowville | 2.5.13 | n/a | Enabled | Yes | n/a | consenter | 1846212 | consenter | 5210887 | 2026-07-16 21:55 |
| orderer4.orderer.milktrail.net | Orderer | HBDC | Syracuse | 2.5.13 | n/a | Enabled | Yes | n/a | consenter | 1846212 | follower | 5210887 | 2026-08-22 06:24 |
| orderer5.orderer.milktrail.net | Orderer | HBDC | Canton | 2.5.13 | n/a | Enabled | Yes | n/a | consenter | 1846212 | consenter | 5210887 | 2026-08-15 08:47 |
| peer0.hbdc.milktrail.net | Peer | HBDC | Watertown | 2.5.12 | CouchDB | Enabled | Yes | 127.0.0.1 | joined | 1846212 | joined | 5210887 | 2026-07-09 20:41 |
| peer1.hbdc.milktrail.net | Peer | HBDC | Watertown | 2.5.12 | CouchDB | Enabled | Yes | 127.0.0.1 | joined | 1846212 | joined | 5210887 | 2026-09-04 19:52 |
| peer2.hbdc.milktrail.net | Peer | HBDC | Lowville | 2.5.12 | CouchDB | Enabled | Yes | 127.0.0.1 | joined | 1846212 | joined | 5210887 | 2026-08-19 21:27 |
| peer3.hbdc.milktrail.net | Peer | HBDC | Syracuse | 2.5.12 | CouchDB | Enabled | Yes | 127.0.0.1 | joined | 1846212 | joined | 5210887 | 2026-08-19 21:49 |
| peer0.lbh.milktrail.net | Peer | LBH | Pulaski | 2.5.13 | CouchDB | Enabled | Yes | 127.0.0.1 | joined | 1846212 | joined | 5210887 | 2026-09-03 13:38 |
| peer1.lbh.milktrail.net | Peer | LBH | Pulaski | 2.5.13 | CouchDB | Enabled | Yes | 127.0.0.1 | joined | 1846212 | joined | 5210887 | 2026-09-03 13:51 |
| peer0.adl.milktrail.net | Peer | ADL | Canton | 2.5.13 | CouchDB | Enabled | Yes | 127.0.0.1 | joined | 1846212 | joined | 5210887 | 2026-08-06 16:12 |
| peer1.adl.milktrail.net | Peer | ADL | Canton | 2.5.9 | CouchDB | Enabled | Yes | 127.0.0.1 | joined | 1846212 | joined | 5210887 | 2026-08-06 16:30 |
| peer0.eng.milktrail.net | Peer | ENG | Utica | 2.5.12 | LevelDB | Enabled | Yes | n/a | joined | 1846212 | not a member |   | 2026-06-18 22:05 |
| peer1.eng.milktrail.net | Peer | ENG | Utica | 2.5.11 | LevelDB | Enabled | Yes | n/a | joined | 1846212 | not a member |   | 2026-03-12 21:40 |

**Sheet: Snapshots**

| Ledger snapshot log, Q3 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Scheduled Sundays 02:00 ET on peer3.hbdc for each channel; copied to the Watertown vault. |   |   |   |   |   |   |   |   |
| Scheduled Sunday | Channel | Run started | Status | Last block | Commit hash (first 16) | Vault copy finished | Copy hash match | Operator note |
| 2026-07-05 | lottrace | 2026-07-05 02:00 | Complete | 1665326 | d55b5578ca1125d4 | 2026-07-05 02:59 | Yes |   |
| 2026-07-05 | coldchain | 2026-07-05 02:30 | Complete | 4698539 | 60eb199c3a18edad | 2026-07-05 03:19 | Yes |   |
| 2026-07-12 | lottrace | 2026-07-12 02:00 | Complete | 1680357 | a06591d1fdb81831 | 2026-07-12 03:11 | Yes |   |
| 2026-07-12 | coldchain | 2026-07-12 02:30 | Failed |   |   |   |   | Job timed out. Rerun Monday. |
| 2026-07-12 | coldchain | 2026-07-13 09:15 | Complete | 4739257 | f35cfa078071ac0e | 2026-07-13 10:26 | Yes | Rerun of 12 Jul |
| 2026-07-19 | lottrace | 2026-07-19 02:00 | Complete | 1695680 | 483b6a22e8f493a8 | 2026-07-19 02:59 | Yes |   |
| 2026-07-19 | coldchain | 2026-07-19 02:30 | Complete | 4776121 | c8d6aeb4d2f4cc6c | 2026-07-19 03:37 | Yes |   |
| 2026-07-26 | lottrace | 2026-07-26 02:00 | Complete | 1709707 | 4ccfc0076ff0169e | 2026-07-26 02:45 | Yes |   |
| 2026-07-26 | coldchain | 2026-07-26 02:30 | Complete | 4816656 | 229a3cb156b1432f | 2026-07-26 03:16 | Yes |   |
| 2026-08-02 | lottrace | 2026-08-02 02:00 | Complete | 1724689 | faa17d35f552b940 | 2026-08-02 03:06 | Yes |   |
| 2026-08-02 | coldchain | 2026-08-02 02:30 | Complete | 4856775 | 079df92058e051dd | 2026-08-02 03:34 | Yes |   |
| 2026-08-09 | lottrace | 2026-08-09 02:00 | Complete | 1739101 | 87821389d3e03b75 | 2026-08-09 02:46 | Yes |   |
| 2026-08-09 | coldchain | 2026-08-09 02:30 | Complete | 4899045 | 7fdcc20c589c0693 | 2026-08-09 03:27 | Yes |   |
| 2026-08-16 | lottrace | 2026-08-16 02:00 | Complete | 1753186 | f19ea4c0d4bb397e | 2026-08-16 03:07 | Yes |   |
| 2026-08-16 | coldchain | 2026-08-16 02:30 | Complete | 4938726 | f9f325de5ea60ed9 | 2026-08-16 03:29 | Yes |   |
| 2026-08-23 | lottrace | 2026-08-23 02:00 | Complete | 1767059 | d64b01a870f70634 | 2026-08-23 02:53 | Yes |   |
| 2026-08-23 | coldchain | 2026-08-23 02:30 | Failed |   |   |   |   | Disk 96% full on peer3. Volume extended 25 Aug; not rerun. |
| 2026-08-30 | lottrace | 2026-08-30 02:00 | Complete | 1781716 | ad95a1b9d04db872 | 2026-08-30 02:52 | Yes |   |
| 2026-08-30 | coldchain | 2026-08-30 02:30 | Complete | 5019006 | 49aec440247c58bf | 2026-08-30 03:19 | Yes |   |
| 2026-09-06 | lottrace | 2026-09-06 02:00 | Complete | 1795496 | 0fe63f4bcacd953c | 2026-09-06 03:11 | No | Copy truncated. Next copy 13 Sep. |
| 2026-09-06 | coldchain | 2026-09-06 02:30 | Complete | 5059633 | 17b1709877f564f7 | 2026-09-06 03:37 | Yes |   |
| 2026-09-13 | lottrace | 2026-09-13 02:00 | Complete | 1810851 | 0d05c602cc564c4f | 2026-09-13 02:39 | Yes |   |
| 2026-09-13 | coldchain | 2026-09-13 02:30 | Complete | 5102654 | 17e4501b4e16cf0a | 2026-09-13 03:39 | Yes |   |
| 2026-09-20 | lottrace | 2026-09-20 02:00 | Complete | 1826045 | d4d5df3a5fdc9540 | 2026-09-20 03:10 | Yes |   |
| 2026-09-20 | coldchain | 2026-09-20 02:30 | Complete | 5144450 | 30662a2e0d5bcc00 | 2026-09-20 03:32 | Yes |   |
| 2026-09-27 | lottrace | 2026-09-27 02:00 | Complete | 1840761 | 82101f4e0fff5033 | 2026-09-27 02:42 | Yes |   |
| 2026-09-27 | coldchain | 2026-09-27 02:30 | Complete | 5187256 | a0661716b4282dfc | 2026-09-27 03:39 | Yes |   |

**Sheet: Restore tests**

| Restore tests, Q3 2026 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A clean peer is joined from the vault snapshot and caught up to the live channel. |   |   |   |   |   |   |   |   |   |   |   |   |
| Test ref | Channel | Date | Snapshot used | Target peer | Started | Caught up | Elapsed | Live height at finish | Restored height | State hash match | Run by | Witnessed by |
| RT-2026-05 | lottrace | 2026-08-20 | 2026-08-16 | rt-peer.hbdc (Syracuse) | 09:05 | 12:11 | 3 h 06 min | 1761702 | 1761702 | Yes | Sean James | Astrid Russell |
| RT-2026-06 | coldchain | 2026-08-20 | 2026-08-16 | rt-peer.hbdc (Syracuse) | 13:20 | 15:04 | 1 h 44 min | 4962415 | 4962415 | Yes | Sean James | Astrid Russell |

**Sheet: Alerts**

| Ledger alerts, Q3 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SIEM export, rule group LEDGER. Times ET. Ack = first SOC acknowledgement. |   |   |   |   |   |   |   |   |   |   |   |
| Alert ID | Raised | Rule | Severity | Channel | Node | Detail | Acknowledged | Minutes to ack | Ticket | Closed | Disposition |
| LG-30412 | 2026-07-06 03:12 | AVL-02 Peer down | High | both | peer1.lbh | Peer unreachable 5 min | 2026-07-06 03:21 | 9 | INC0221416 | 2026-07-06 04:02 | Power loss at Pulaski. Restored. |
| LG-30415 | 2026-07-08 11:26 | PERF-01 Endorsement latency | Low | lottrace | peer2.hbdc | p95 2.4 s for 15 min | 2026-07-08 13:01 | 95 |   | 2026-07-08 13:40 | Batch of 9,200 lots. Normal. |
| LG-30418 | 2026-07-12 04:05 | BKP-01 Snapshot failed | High | coldchain | peer3.hbdc | Snapshot request timed out | 2026-07-12 04:22 | 17 | INC0221468 | 2026-07-13 10:40 | Rerun 13 Jul. |
| LG-30421 | 2026-07-16 21:11 | RAFT-02 Leader change | Low | lottrace | orderer3 | Leader moved orderer1 to orderer3 | 2026-07-16 21:51 | 40 |   | 2026-07-17 07:10 | Planned upgrade. |
| LG-30424 | 2026-07-16 21:11 | RAFT-02 Leader change | Low | coldchain | orderer2 | Leader moved orderer1 to orderer2 | 2026-07-16 21:51 | 40 |   | 2026-07-17 07:10 | Planned upgrade. |
| LG-30427 | 2026-07-19 14:38 | SEC-03 Repeated auth failures | High | lottrace | peer0.hbdc | 42 rejected proposals, expired client certificate | 2026-07-19 14:50 | 12 | INC0221488 | 2026-07-19 16:20 | Gateway clock drift, Malone. Corrected. |
| LG-30430 | 2026-07-21 20:40 | GOV-01 Definition commit | Info | lottrace | peer0.hbdc | lotregistry 3.2 sequence 9 committed by HBDCMSP/sjames-admin |   |   |   |   | Logged |
| LG-30433 | 2026-07-27 05:20 | AVL-02 Peer down | High | both | peer0.adl | Peer unreachable 5 min | 2026-07-27 05:26 | 6 | INC0221522 | 2026-08-06 16:45 | Flood in ADL server room. Both peers back 6 Aug. |
| LG-30436 | 2026-07-27 05:21 | AVL-02 Peer down | High | both | peer1.adl | Peer unreachable 5 min | 2026-07-27 05:26 | 5 | INC0221552 | 2026-08-06 16:45 | See previous. |
| LG-30439 | 2026-07-28 20:55 | GOV-01 Definition commit | Info | coldchain | peer0.hbdc | haulerevent 2.1 sequence 4 committed by HBDCMSP/sjames-admin |   |   |   |   | Logged |
| LG-30442 | 2026-07-29 10:20 | GOV-02 Config update | Info | coldchain | peer0.hbdc | Config sequence 15 |   |   |   |   | Logged |
| LG-30445 | 2026-07-29 22:10 | SEC-05 Port scan | High |   | peer1.hbdc | Scan from assessor address range | 2026-07-29 22:14 | 4 | INC0221591 | 2026-07-29 22:31 | Authorized, assessment fieldwork. |
| LG-30448 | 2026-08-03 08:15 | CAP-01 Disk above 85% | Medium |   | peer3.hbdc | Ledger volume 86% | 2026-08-03 10:15 | 120 | INC0221599 | 2026-08-03 15:00 | Volume request raised. |
| LG-30451 | 2026-08-04 10:52 | SEC-05 Port scan | High |   | peer0.lbh | Scan from assessor address range | 2026-08-04 11:00 | 8 | INC0221635 | 2026-08-04 11:10 | Authorized, assessment fieldwork. |
| LG-30454 | 2026-08-05 19:10 | GOV-02 Config update | Info | lottrace | peer0.hbdc | Config sequence 22 |   |   |   |   | Logged |
| LG-30457 | 2026-08-05 19:25 | GOV-02 Config update | Info | coldchain | peer0.hbdc | Config sequence 16 |   |   |   |   | Logged |
| LG-30460 | 2026-08-11 20:35 | GOV-01 Definition commit | Info | lottrace | peer0.hbdc | labresult 2.0 sequence 6 committed by HBDCMSP/sjames-admin |   |   |   |   | Logged |
| LG-30463 | 2026-08-13 15:02 | PERF-01 Endorsement latency | Low | coldchain | peer0.lbh | p95 2.1 s for 15 min | 2026-08-13 16:30 | 88 |   | 2026-08-13 16:30 | Cleared without action. |
| LG-30466 | 2026-08-15 06:09 | AVL-01 Orderer down | High | both | orderer5 | Orderer unreachable 5 min | 2026-08-15 06:12 | 3 | INC0221687 | 2026-08-15 08:55 | Planned move to Canton. |
| LG-30469 | 2026-08-18 20:30 | GOV-01 Definition commit | Info | coldchain | peer0.hbdc | tempreading 1.7 sequence 7 committed by HBDCMSP/sjames-admin |   |   |   |   | Logged |
| LG-30472 | 2026-08-22 06:15 | GOV-02 Config update | Info | lottrace | peer0.hbdc | Config sequence 23 |   |   |   |   | Logged |
| LG-30475 | 2026-08-22 06:27 | RAFT-01 Active nodes below 5 | Medium | coldchain | orderer1 | consensus\_etcdraft\_active\_nodes = 4 | 2026-08-22 07:29 | 62 | INC0221716 | 2026-08-22 07:45 | Maintenance window, orderer4. Closed with the window. |
| LG-30478 | 2026-08-23 04:34 | BKP-01 Snapshot failed | High | coldchain | peer3.hbdc | No space left on device | 2026-08-23 04:55 | 21 | INC0221759 | 2026-08-25 13:15 | Volume extended. |
| LG-30481 | 2026-08-27 11:05 | GOV-02 Config update | Info | lottrace | peer0.hbdc | Config sequence 24 |   |   |   |   | Logged |
| LG-30484 | 2026-09-01 01:17 | SEC-03 Repeated auth failures | High | coldchain | peer0.hbdc | 61 rejected proposals, unknown certificate authority | 2026-09-01 01:31 | 14 | INC0221786 | 2026-09-01 09:35 | Probe vendor test rig on wrong network. Removed. |
| LG-30487 | 2026-09-02 20:45 | GOV-01 Definition commit | Info | lottrace | peer0.hbdc | premiumcalc 1.5 sequence 7 committed by HBDCMSP/sjames-admin |   |   |   |   | Logged |
| LG-30490 | 2026-09-02 20:49 | PERF-02 Chaincode launch slow | Low | lottrace | peer0.adl | premiumcalc container start 48 s | 2026-09-02 22:04 | 75 |   | 2026-09-02 22:30 | First start after upgrade. |
| LG-30493 | 2026-09-06 04:26 | BKP-02 Vault copy mismatch | High | lottrace | peer3.hbdc | Snapshot copy hash mismatch | 2026-09-06 04:52 | 26 | INC0221831 | 2026-09-08 08:50 | Copy truncated. Next scheduled copy good. |
| LG-30496 | 2026-09-09 19:05 | GOV-02 Config update | Info | lottrace | peer0.hbdc | Config sequence 25 |   |   |   |   | Logged |
| LG-30499 | 2026-09-09 19:15 | GOV-02 Config update | Info | coldchain | peer0.hbdc | Config sequence 17 |   |   |   |   | Logged |
| LG-30502 | 2026-09-10 14:20 | GOV-02 Config update | Info | lottrace | peer0.hbdc | Config sequence 26 |   |   |   |   | Logged |
| LG-30505 | 2026-09-11 16:20 | CAP-01 Disk above 85% | Medium |   | peer0.adl | Ledger volume 85% | 2026-09-11 18:05 | 105 | INC0221877 | 2026-09-14 10:00 | ADL desk adding storage in November. |
| LG-30508 | 2026-09-13 17:44 | AVL-02 Peer down | High | lottrace | peer1.eng | Peer unreachable 5 min | 2026-09-13 17:55 | 11 | INC0221922 | 2026-09-13 18:58 | ISP outage, Utica. |
| LG-30511 | 2026-09-15 20:50 | GOV-01 Definition commit | Info | lottrace | peer0.hbdc | lotregistry 3.3 sequence 10 committed by HBDCMSP/sjames-admin |   |   |   |   | Logged |
| LG-30514 | 2026-09-21 02:30 | SEC-03 Repeated auth failures | High | lottrace | peer0.hbdc | 37 rejected proposals, revoked certificate eng-u70411 | 2026-09-21 02:40 | 10 | INC0221953 | 2026-09-21 08:40 | ENG desktop removed from service. |
| LG-30517 | 2026-09-22 15:10 | GOV-02 Config update | Info | lottrace | peer0.hbdc | Config sequence 27 |   |   |   |   | Logged |
| LG-30520 | 2026-09-22 15:25 | GOV-02 Config update | Info | coldchain | peer0.hbdc | Config sequence 18 |   |   |   |   | Logged |
| LG-30523 | 2026-09-24 21:47 | GOV-01 Definition commit | Info | coldchain | peer0.hbdc | haulerevent 2.1 sequence 5 committed by HBDCMSP/hbdc-ops-admin |   |   |   |   | Logged |
| LG-30526 | 2026-09-28 07:33 | PERF-01 Endorsement latency | Low | lottrace | peer1.hbdc | p95 2.2 s for 15 min | 2026-09-28 08:24 | 51 |   | 2026-09-28 08:50 | Cleared without action. |
