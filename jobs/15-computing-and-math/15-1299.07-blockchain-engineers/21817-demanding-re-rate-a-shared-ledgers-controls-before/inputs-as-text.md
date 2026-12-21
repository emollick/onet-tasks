# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 01\_SCL\_Control\_Matrix\_v3.2.xlsx

[Open the file](inputs/01_SCL_Control_Matrix_v3.2.xlsx) · Excel workbook, 16 KB

**Sheet: Cover**

| Southwest Certificate Ledger (SCL) control matrix |   |
|---|---|
| Version | 3.2 |
| Prepared by | Wanda Young, IT Controls |
| Date | November 6, 2026 |
| Standard | MPG-STD-417 rev. 2 |
| Covers | Pilot, March 2 to October 31, 2026 |
| For | Ledger Risk Committee, November 24, 2026 |
| Status | Owner self-assessment. Independent review outstanding. |
| Version history |   |
| 3.0 | Aug 18, 2026. First full matrix. |
| 3.1 | Sep 25, 2026. Updated for Caldera Ridge findings closed to date. |
| 3.2 | Nov 6, 2026. Q3 tests added, off-boarding and certificate checks refreshed. |
| Sheets | Controls: 44 controls with owner test and rating. Risks: 15 risks with owner scoring. Processes: what each process is. |

**Sheet: Controls**

| Control ID | Process | Control | What it has to achieve | Type | Frequency | Owner | Relies on | Key (Y/N) | Owner test and result | Evidence ref. | Owner rating | Last tested |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GV-01 | All | Operating Agreement in force | All seven Members have signed the current Operating Agreement. | Preventive | On change | Ledger Program Office |   | N | Sighted signature pages for all seven Members, rev. 4. | OA rev. 4 | Effective | 2026-10-12 |
| GV-02 | All | Channel configuration changes need wide approval | No channel configuration change can be made by one party. The channel Admins policy is MAJORITY, so four of seven Member administrators must sign. | Preventive | Per change | Platform Engineering | ID-03 | Y | Read Admins policy. MAJORITY of 7 = 4 independent organizations. | Channel config | Effective | 2026-10-23 |
| GV-03 | All | Chaincode definition changes need wide approval | No chaincode definition can be committed by one party. The channel lifecycle policy needs a majority of Members. | Preventive | Per change | Platform Engineering |   | Y | Changed from ANY to MAJORITY after the Caldera Ridge review. Read back Sep 2. | CHG-26-0371 | Effective | 2026-09-02 |
| GV-04 | All | Every configuration update has an approved change ticket | Each channel configuration update traces to a ticket approved before it was applied. | Detective | Per change | Change Management |   | Y | Sampled three of the tickets raised since August. All approved. | Change log | Effective | 2026-10-09 |
| GV-05 | All | Node operator oversight | The managed node operator's annual assurance report is obtained and reviewed, with exceptions followed up. | Detective | Annual | Vendor Management |   | N | 2026 report received Sep 14. No exceptions touching SCL. | VM-2026-118 | Effective | 2026-10-16 |
| ID-01 | All | Identities issued only on approval | Member CAs issue an identity only after the registrar has an approved request. | Preventive | Per event | Identity Services |   | N | 25 of 25 sampled requests approved before issue. | IAM-SCL-Q3 | Effective | 2026-10-24 |
| ID-02 | All | Roles enforced by certificate type | Node OU classification is on for every Member, so a client certificate cannot act as an admin or a peer. | Preventive | Continuous | Platform Engineering |   | N | LlanoWind corrected Aug 27. All seven now on. | CHG-26-0366 | Effective | 2026-08-27 |
| ID-03 | All | Leavers lose ledger access | Anyone who leaves or changes role loses the ability to transact on or read from the ledger within one business day. | Preventive | Per event | Identity Services |   | Y | All closed off-boarding records show the CA revocation completed the same day. 100% on time. | Off-boarding sheet | Effective | 2026-11-05 |
| ID-04 | All | Node certificates renewed in time | Every node certificate is renewed and in service at least 30 days before the old one expires. | Preventive | Monthly | Platform Engineering |   | Y | Inventory checked Nov 6. Latest certificate for every node runs to Feb 2027 or later. | Certificate inventory | Effective | 2026-11-06 |
| ID-05 | All | Administrator certificates recertified | Each Member confirms its list of administrator identities every quarter, and nobody off the list can act as an administrator. | Detective | Quarterly | Identity Services | ID-03 | N | Q3 recertification closed Sep 30. Two administrators per Member confirmed. | IAM-SCL-Q3 | Effective | 2026-09-30 |
| ID-06 | All | Role attribute checked in chaincode | Chaincode checks the caller's scl.role attribute before running a business function. | Preventive | Per transaction | Application Development |   | N | Negative tests run for six roles. All refused. | UAT-311 to 316 | Effective | 2026-10-24 |
| EN-01 | Issuance | Issuance needs three Members | A certificate can be issued only when at least three Members, not all under one party's control, endorse it. | Preventive | Per transaction | Platform Engineering | CU-02 | Y | Read committed policy: 3 of 5 named Members. | Chaincode definition seq 7 | Effective | 2026-10-05 |
| EN-02 | Transfer and settlement | Transfer needs three Members | Ownership of a certificate can change only when at least three Members, not all under one party's control, endorse it. | Preventive | Per transaction | Platform Engineering | CU-02 | Y | Same policy as EN-01. | Chaincode definition seq 7 | Effective | 2026-10-20 |
| EN-03 | Transfer and settlement | Settlement instruction needs three Members | Price, quantity and payee account for a trade can be written or changed only with at least three Members' endorsement, not all under one party's control. | Preventive | Per transaction | Settlement Operations | ID-03 | Y | Same chaincode as EN-01, so 3 of 5 applies. | Chaincode definition seq 7 | Effective | 2026-10-13 |
| EN-04 | Retirement | Retirement needs three Members | A certificate can be retired only when at least three Members, not all under one party's control, endorse it. | Preventive | Per transaction | Platform Engineering | CU-02 | Y | Same policy as EN-01. | Chaincode definition seq 7 | Effective | 2026-10-22 |
| EN-05 | All | Submission rights set correctly | The channel Writers policy lets each Member submit its own transactions without another Member's signature, leaving approval of the content to endorsement. | Preventive | Continuous | Platform Engineering |   | N | Marked down pending a response to Caldera Ridge F-03 (High). | Caldera Ridge F-03 | Partially effective | 2026-10-12 |
| EN-06 | Issuance, Transfer and settlement, Retirement | Endorsement survives loss of an operator | Enough endorsing Members stay available to issue, transfer, settle and retire if any one node operator is down. | Preventive | Continuous | Platform Engineering |   | Y | 3 of 5 needed, so two Members can be down. | Chaincode definition seq 7 | Effective | 2026-10-11 |
| CU-01 | All | Signing keys held in hardware | Peer, orderer and administrator signing keys sit in validated hardware security modules. | Preventive | Continuous | Platform Engineering |   | N | Last software keystore (Las Palomas) retired Oct 17. | CHG-26-0412 | Effective | 2026-10-17 |
| CU-02 | Issuance, Transfer and settlement, Retirement | No operator can endorse alone | No node operator holds enough Members' peer signing keys to satisfy an endorsement policy without another party. | Preventive | On change | Platform Engineering |   | Y | Quebrada holds two of the five endorsing Members' keys. Three are needed. | Key register, Q2 review | Effective | 2026-06-24 |
| CU-03 | All | Two-person key ceremonies | Root CA and HSM partition ceremonies need two officers and are recorded. | Preventive | Per event | Information Security |   | N | Ceremony records KC-01 to KC-09 sighted. | KC-01 to KC-09 | Effective | 2026-10-22 |
| CU-04 | All | HSM backup and restore | HSM backups are taken after each ceremony and a restore is tested each year. | Corrective | Annual | Information Security |   | N | Restore test passed Jun 11. | KC-TEST-26 | Effective | 2026-10-22 |
| OS-01 | All | Ordering survives two node failures | The ordering service keeps cutting blocks with any two ordering nodes down. | Preventive | Continuous | Platform Engineering | ID-04 | Y | Five-node Raft. Tolerates two failures. Failover drill passed Jul 14. | DR-26-07 | Effective | 2026-07-14 |
| OS-02 | All | Ordering survives loss of a site | The ordering service keeps cutting blocks if any one data center is lost. | Preventive | Continuous | Platform Engineering |   | Y | Nodes at three sites, two at most in any one. | DR-26-07 | Effective | 2026-07-14 |
| OS-03 | All | Ordering nodes cannot forge transactions | An ordering node can delay or drop a transaction but cannot change or invent one, because peers check endorsements when they validate. | Preventive | Continuous | Platform Engineering |   | N | Caldera Ridge F-05 noted. Risk accepted by the program. | Caldera Ridge F-05 | Effective | 2026-10-25 |
| OS-04 | All | Ordering nodes authenticate each other | Ordering nodes accept cluster traffic only from nodes whose TLS certificates are current and listed in the channel configuration. | Preventive | Continuous | Platform Engineering | ID-04 | N | Negative test with an unlisted certificate refused. | UAT-340 | Effective | 2026-10-09 |
| OS-05 | All | Batch settings reviewed | Block timeout and batch size are reviewed against the service target each quarter. | Detective | Quarterly | Platform Engineering |   | N | Q3 review: 2 s timeout, 95th percentile commit 3.1 s. | PERF-Q3 | Effective | 2026-10-12 |
| PD-01 | Transfer and settlement | Settlement terms limited to the parties entitled | Only current staff of trading Members and the settlement bank can read price, quantity and payee account. | Preventive | Continuous | Settlement Operations | ID-03 | N | Collection membership read. SAR is not a member. Correct. | Chaincode definition seq 7 | Effective | 2026-10-25 |
| PD-02 | Transfer and settlement | Settlement terms kept 18 months, gone by 24 | Settlement terms stay readable for the 18-month dispute period and are purged no later than 24 months after they are written. | Preventive | Continuous | Settlement Operations |   | Y | blockToLive 3,300,000 / 5,150 blocks a day = 641 days = 21 months. Inside the range. | CHG-26-0379 | Effective | 2026-09-16 |
| PD-03 | Customer solar enrollment | Customer details not disclosed to other Members | Members other than Manzano and Cerrillos Flats cannot learn which customers are enrolled or their details. | Preventive | Continuous | Renewable Programs |   | Y | Looked at a block on the SAR peer. Only SHA-256 hashes are visible, and hashes cannot be reversed. | SAR block extract, Nov 5 | Effective | 2026-11-05 |
| PD-04 | Customer solar enrollment | Customer records deleted on request | A customer's record is removed from every peer within 30 days of a valid request. | Corrective | Per event | Renewable Programs |   | Y | Design reviewed. PurgePrivateData is in the Fabric 2.5 release we run. No requests received yet. | Design DD-SCL-07 s.6 | Effective | 2026-10-17 |
| PD-05 | All | Peer database backups encrypted | Backups of peer state databases are encrypted and access is limited to the backup team. | Preventive | Daily | Infrastructure Operations |   | N | Backup job settings sighted for all Manzano-run peers. | BKP-SCL-10 | Effective | 2026-10-28 |
| PD-06 | Customer solar enrollment | Customer consent recorded | Each enrollment carries a signed consent form held in the customer system. | Preventive | Per event | Renewable Programs |   | N | 40 of 40 sampled consents on file. | RP-CONS-26 | Effective | 2026-10-05 |
| TX-01 | Issuance | Meter readings signed at source | Meter head-end signs each interval file. The gateway refuses unsigned or altered files. | Preventive | Per file | Meter Operations |   | N | Tampered file refused in test. | UAT-221 | Effective | 2026-10-26 |
| TX-02 | Issuance | Issued volume agrees to metered volume | Certificates issued are compared with metered generation each day and differences cleared in five business days. | Detective | Daily | Meter Operations |   | Y | Run daily. Three differences in August and one in October took longer than five days to clear. | REC-ISS-26 | Partially effective | 2026-10-29 |
| TX-03 | Issuance | One certificate block per meter interval | A meter interval cannot be issued twice. | Preventive | Per transaction | Application Development |   | Y | Parallel duplicate test: one valid, one rejected with MVCC\_READ\_CONFLICT. | UAT-231 | Effective | 2026-10-07 |
| TX-04 | Transfer and settlement | Same certificate cannot be transferred twice | Two transfers of one certificate cannot both succeed, and only the current owner can transfer it. | Preventive | Per transaction | Application Development | EN-02 | Y | Parallel transfer test: one valid, one rejected with MVCC\_READ\_CONFLICT. | UAT-242 | Effective | 2026-10-10 |
| TX-05 | Retirement | Same certificate cannot be retired twice | Two retirements of one certificate cannot both succeed. | Preventive | Per transaction | Application Development |   | Y | Retired a certificate, waited for commit, tried again. Second attempt refused with "already retired". Fabric MVCC covers the parallel case. | UAT-251 | Effective | 2026-10-29 |
| TX-06 | Issuance | Monthly supply statement | Issued volume on the ledger is compared with the program's supply statement each month. | Detective | Monthly | Settlement Operations | TX-03 | N | Agreed for each month March to October. | SUP-26-03 to 10 | Effective | 2026-10-23 |
| OP-01 | All | Monitoring and alerting | Node health, block height and certificate age alerts go to the 24x7 operations desk. | Detective | Continuous | Infrastructure Operations |   | N | Test alert raised and answered in 6 minutes. | MON-SCL-04 | Effective | 2026-10-06 |
| OP-02 | All | Incident runbook exercised | The ledger incident runbook is exercised once a year with every Member. | Corrective | Annual | Information Security |   | N | Table-top held Jul 22. Actions closed. | IR-TT-26 | Effective | 2026-10-14 |
| OP-03 | All | Peer rebuild from snapshot | A peer can be rebuilt from a ledger snapshot inside the four-hour recovery target. | Corrective | Semi-annual | Infrastructure Operations |   | Y | Rebuilt peer1.scl.manzanopowergas.com in 2 h 35 min on Aug 19. | DR-26-08 | Effective | 2026-08-19 |
| OP-04 | Issuance, Transfer and settlement, Retirement | Two peers per Member | Every Member runs at least two peers so that one can be patched while the other serves. | Preventive | Continuous | Platform Engineering |   | Y | SAR still runs one peer (Caldera Ridge F-10). Second peer is in SAR's 2027 budget. | Node register | Partially effective | 2026-10-05 |
| OP-05 | All | Patching inside 60 days | Fabric and operating system patches are applied within 60 days of release. | Preventive | Monthly | Platform Engineering |   | Y | Operating systems current. Peers are on 2.5.9 and the next patch level is overdue. | Node register | Partially effective | 2026-10-13 |
| OP-06 | All | Operations endpoints closed to the network | Peer and orderer operations and metrics endpoints need a client certificate and answer only to the monitoring network. | Preventive | Continuous | Infrastructure Operations |   | Y | Marked down on Caldera Ridge F-01 (High). | Caldera Ridge F-01 | Partially effective | 2026-10-20 |

**Sheet: Risks**

| Risk ID | Process | Risk | Inherent likelihood (1-5) | Inherent impact (1-5) | Inherent score | Key controls | Owner residual likelihood | Owner residual score | Owner position |
|---|---|---|---|---|---|---|---|---|---|
| R-01 | Issuance | One party issues certificates that no generation stands behind. | 4 | 5 | 20 | EN-01, CU-02 | 1 | 5 | Within appetite |
| R-02 | Issuance | The same metered output is certificated twice. | 3 | 4 | 12 | TX-02, TX-03 | 2 | 8 | Within appetite |
| R-03 | Transfer and settlement | Certificates are moved out of an owner's account without authority. | 3 | 5 | 15 | EN-02, TX-04, CU-02 | 1 | 5 | Within appetite |
| R-04 | Transfer and settlement | Payee, price or quantity is changed by one party and the bank pays on it. | 4 | 5 | 20 | EN-03, ID-03 | 1 | 5 | Within appetite |
| R-05 | Retirement | The same certificate is retired twice and counted against two obligations. | 4 | 5 | 20 | TX-05, EN-04 | 1 | 5 | Within appetite |
| R-06 | Customer solar enrollment | Customer identities or details are disclosed to other Members. | 5 | 4 | 20 | PD-03 | 2 | 8 | Within appetite |
| R-07 | Customer solar enrollment | A customer's deletion request cannot be carried out. | 3 | 4 | 12 | PD-04 | 1 | 4 | Within appetite |
| R-08 | Transfer and settlement | Settlement terms are gone before a dispute can be settled. | 4 | 4 | 16 | PD-02 | 1 | 4 | Within appetite |
| R-09 | All | The ordering service halts and nothing can be committed. | 3 | 5 | 15 | OS-01, OS-02, ID-04 | 1 | 5 | Within appetite |
| R-10 | All | A former employee or contractor transacts on the ledger. | 3 | 5 | 15 | ID-03 | 1 | 5 | Within appetite |
| R-11 | All | The channel rules are changed without proper approval. | 2 | 5 | 10 | GV-02, GV-03, GV-04 | 1 | 5 | Within appetite |
| R-12 | Issuance, Transfer and settlement, Retirement | Endorsement is unavailable and business stops. | 3 | 4 | 12 | EN-06, OP-04 | 2 | 8 | Within appetite |
| R-13 | All | A known software vulnerability is exploited. | 3 | 4 | 12 | OP-05 | 2 | 8 | Within appetite |
| R-14 | All | An operations endpoint is used to disrupt nodes. | 3 | 3 | 9 | OP-06 | 2 | 6 | Within appetite |
| R-15 | All | Ledger data cannot be recovered after a failure. | 2 | 5 | 10 | OP-03 | 1 | 5 | Within appetite |

**Sheet: Processes**

| Process | What it does | Pilot volume to Oct 31 | Gateway switch |
|---|---|---|---|
| Issuance | Creates one certificate per MWh from signed meter interval files, every day at 02:00. | 1.06 million certificates | scl.process.issuance.enabled |
| Transfer and settlement | Moves certificates between Member accounts and gives High Mesa Trust Bank its payment instruction. | 3,918 trades | scl.process.transfer.enabled |
| Retirement | Takes certificates out of circulation against a renewable portfolio or green tariff obligation. | 611 retirements | scl.process.retirement.enabled |
| Customer solar enrollment | Records rooftop solar customers who assign their certificates to Cerrillos Flats in return for a bill credit. | See block statistics | scl.process.custsolar.enabled |

## 02\_MPG-STD-417\_Ledger\_Control\_Rating\_Standard.pdf

[Open the file](inputs/02_MPG-STD-417_Ledger_Control_Rating_Standard.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
MPG-STD-417 rev. 2   Internal
Page 1
Manzano Power & Gas
Rating controls and risks on shared ledgers
Standard
Revision
In force
Owner
Approved by
MPG-STD-417
2
July 1, 2026
Enterprise Risk
Donald Cunningham, Chief Risk Officer
1. Purpose and reach
1.1  This standard sets how Manzano Power & Gas rates controls, scores risks and decides whether a
business process may run on a ledger it shares with other organizations. It applies to the Southwest
Certificate Ledger (SCL) and to any later shared ledger.
1.2  The IT Controls team keeps the control matrix and the control owners rate themselves. Before a
process goes into production, an engineer who does not own any of the controls rates them again.
The second rating is the one the Ledger Risk Committee uses.
1.3  Where this standard and a Member agreement differ, the stricter one applies.
2. Words used here
Word
Meaning
Member
An organization with its own MSP on the channel.
Party
One or more Members counted together under section 7.
Operator
The organization that runs a Member's nodes or holds the activation for its keys. It can be the
Member itself.
Critical write
Issuing a certificate, changing its owner, writing or changing a settlement instruction, or retiring a
certificate.
Review date
The date of the configuration and certificate exports used for the rating.
3. Evidence
3.1  Rate what is configured and running on the review date. An owner's description, a design document or a
past test is support, not proof.
3.2  An outside assessment is evidence for the date it was carried out.
3.3  Where the evidence supplied neither supports nor contradicts the owner, carry the owner's rating
forward and mark it "carried". Do not mark a control down for that reason alone.
3.4  For each rating that differs from the owner's, record the new rating, the reason and the file that shows it.

--- page 2 of 3 ---
MPG-STD-417 rev. 2   Internal
Page 2
4. Rating a control
Rating
Use it when
Effective
The control does what the matrix says it has to achieve, for everything it covers, at the volume
the process will run at in production.
Partially effective
It does so for most of what it covers. The exceptions are known and listed, and they could not
by themselves bring about the risk.
Ineffective
It does not do what it has to achieve, or the exceptions could by themselves bring about the
risk. An access control is Ineffective while anyone it should have shut out can still act.
4.1  Reliance. The matrix shows where one control relies on another. A control cannot be rated higher than
the control it relies on.
4.2  Stand-in controls. A manual or temporary measure can lift an Ineffective control to Partially effective
and no further. It has to be running before it is counted.
4.3  Future dates. A control can be shown at a better rating on a future date only when the fix has a place in
an open change window before that date, at the planned minutes, and the result will be read back
from a fresh export.
5. Scoring a risk
5.1  Inherent score is inherent likelihood times inherent impact, each from 1 to 5. The committee set the
inherent values in the matrix in June 2026 and they are not reopened in a control review.
5.2  Residual likelihood is inherent likelihood less the credit below, and never less than 1. The credit comes
from the lowest-rated key control listed against the risk. Impact does not change.
Lowest-rated key control
Credit
Effective
3
Partially effective
1
Ineffective
0
5.3  Residual score is residual likelihood times inherent impact.
6. Deciding whether a process may run
6.1  Decide each process on its own. Its position is the highest residual score among the risks listed against
it, together with the risks listed against "All".
Highest residual score
Position
8 or less
Within appetite. The process may run in production.
9 to 14
Exception needed. The Chief Risk Officer may allow it for up to 90 days, with stand-in
controls named.
15 or more
Not permitted in production. No exception is available.

--- page 3 of 3 ---
MPG-STD-417 rev. 2   Internal
Page 3
6.2  A recommendation to the committee states the position today and on the proposed start date, what has
to be done in between, and what happens if it is not done.
6.3  Where a process is held back, the recommendation says where that business will be done in the
meantime.
7. Counting parties
7.1  Two Members count as one party where one owns more than half of the other or both have the same
majority owner.
7.2  Two Members count as one party for a signature where the same operator holds the activation for the
keys that make it. Look at the keys that make that particular signature: peer keys for endorsement,
administrator keys for configuration.
7.3  A critical write needs endorsement by at least three Members that between them make up at least two
parties. Work it out for the easiest combination the policy accepts, not the usual one.
7.4  A change to the channel configuration or to a chaincode definition needs at least two parties.
8. Records
8.1  Keep the completed matrix, the exports it was rated from and the committee minute for seven years.
8.2  Keep customer information out of committee papers. Refer to records by count or ledger reference.
Revision history
Rev.
Date
Change
1
February 11, 2026
First issue for the SCL pilot.
2
July 1, 2026
Section 7 added. Rule on future dates added at 4.3. Section 6 changed from one
decision for the whole ledger to one for each process.
```

## 03\_Caldera\_Ridge\_SCL\_Security\_Assessment\_Aug2026.pdf

[Open the file](inputs/03_Caldera_Ridge_SCL_Security_Assessment_Aug2026.pdf) · PDF, 18 KB

```
--- page 1 of 9 ---
Security assessment of the Southwest
Certificate Ledger
Prepared for Manzano Power & Gas, Albuquerque, New Mexico
Report no.
Issue
Date
Lead assessor
CRA-2026-0817
Final
August 21, 2026
Sven Wagner, Caldera Ridge Assurance LLC
Fieldwork ran from August 3 to 14, 2026. Configuration findings describe the channel at configuration
sequence 14, exported on August 12, 2026. Confidential to Manzano Power & Gas and the Members of the
ledger.

--- page 2 of 9 ---
CRA-2026-0817   Caldera Ridge Assurance LLC   Confidential
2
1. Summary
Caldera Ridge Assurance assessed the design, configuration and operation of the Southwest Certificate Ledger
(SCL), a Hyperledger Fabric 2.5 network that will become the record for renewable energy certificates traded
among seven Member organizations. The ledger has run as a pilot since March 2, 2026 alongside the existing
TrackWest registry.
The network is built on sound choices and the team answered our requests quickly. We raise twelve findings,
three of them High. None was exploited during our work. We recommend the High findings are closed before
the ledger is used for live settlement.
Severity
Count
Findings
High
3
F-01, F-02, F-03
Medium
4
F-04, F-05, F-06, F-07
Low
4
F-08, F-09, F-10, F-11
Information
1
F-12
2. Scope and approach
In scope were the channel scl-main, its ordering service, the peers of all seven Members, the reccert
chaincode definition, member certificate authorities and key storage. We interviewed platform staff at
Manzano and Quebrada Digital Infrastructure, read configuration exports, and ran authenticated tests from the
Manzano network.
We did not review chaincode source line by line, test Member back-office systems, or review the contracts
between Members. We read the endorsement policy of the chaincode definition as a whole. We relied on the
node and key register for who holds which key.
3. The network as we found it
Ordering node
Site
Run by
In consenter set
orderer0
ABQ-DC1
Manzano
Yes
orderer1
ABQ-DC1
Manzano
Yes
orderer2
RRO-1
Quebrada
Yes
orderer3
RRO-1
Quebrada
Yes
orderer4
ABQ-DC2
Manzano
Yes
Ordering uses Raft. Five consenters over three sites give a quorum of three, so the service carries on after the
loss of any two nodes or any single site.
Member
MSP
Peers
Peer signing keys held by
Manzano Power & Gas
ManzanoMSP
2
Manzano HSM
Cerrillos Flats Solar, LLC
CerrillosMSP
2
Manzano HSM

--- page 3 of 9 ---
CRA-2026-0817   Caldera Ridge Assurance LLC   Confidential
3
Member
MSP
Peers
Peer signing keys held by
Jornada Valley Electric Cooperative
JornadaMSP
2
Quebrada HSM
Llano Estacado Wind Partners, LP
LlanoWindMSP
2
Quebrada HSM
Las Palomas Municipal Utility
PalomasMSP
2
Own software keystore
Southwest Attribute Registry
SARMSP
1
Own HSM
High Mesa Trust Bank
HighMesaMSP
2
Own HSM
The reccert chaincode policy asks for endorsement from three of five named Members: Manzano, Jornada
Valley, Llano Estacado, Las Palomas and SAR.
4. What works well
•
Endorsement is spread over several organizations. Quebrada hosts two of the five endorsing Members, so
it cannot reach three by itself.
•
Member CAs are separate, and root keys are kept offline.
•
Manzano's revocation list is present in the channel configuration and covers everyone who had been
off-boarded with a revocation request by July 21.
•
Customer details for the solar program stay in a private collection. Other Members receive only SHA-256
hashes, so the details are not exposed on the shared ledger.
•
Off-boarding requests are raised by HR on the last working day and the CA step is completed the same
day.
5. Findings
F-01  Operations endpoints open on the server network
Item
Detail
Severity
High
What we found
The operations and metrics ports (9443) of all thirteen peers and five ordering nodes answered
without a client certificate from any host on the server network.
Why it matters
An intruder on the network could read health and version data and change log levels, or use
profiling output to plan an attack.
Recommendation
Require client certificates on these ports and limit them to the monitoring subnet.
Manzano response
Accepted. Infrastructure Operations, September 15.

--- page 4 of 9 ---
CRA-2026-0817   Caldera Ridge Assurance LLC   Confidential
4
F-02  Node roles not enforced for one Member
Item
Detail
Severity
High
What we found
Node OU classification was off in LlanoWindMSP. Any certificate from that Member's CA was
treated as a plain member, and admin rights depended on a static list.
Why it matters
A client certificate from this Member could be accepted where a peer is expected.
Recommendation
Turn on node OUs for LlanoWindMSP in line with the other six Members.
Manzano response
Accepted. Platform Engineering, August 31.
F-03  One Member can write to the ledger
Item
Detail
Severity
High
What we found
The channel Writers policy is ANY Writers. A client belonging to any single Member can
therefore submit a transaction to the ordering service with no other Member's agreement.
Why it matters
A single Member, or an attacker using one of its client certificates, can write to the shared
ledger.
Recommendation
Change the channel Writers policy from ANY to MAJORITY so that at least four Members must
approve each submission.
Manzano response
Under review. Platform Engineering to respond before the November committee.
F-04  One Member can commit a chaincode definition
Item
Detail
Severity
Medium
What we found
The LifecycleEndorsement policy was ANY Endorsement. One Member could commit a new
chaincode definition, including a weaker endorsement policy.
Why it matters
The agreed endorsement rule could be replaced by one Member.
Recommendation
Change the policy to MAJORITY Endorsement.
Manzano response
Accepted. Platform Engineering, September 4.

--- page 5 of 9 ---
CRA-2026-0817   Caldera Ridge Assurance LLC   Confidential
5
F-05  Ordering service trusts its own nodes
Item
Detail
Severity
Medium
What we found
Raft keeps going when nodes fail but is not designed to withstand an ordering node that acts in
bad faith. Such a node could delay or leave out transactions.
Why it matters
Selective delay of a Member's transactions.
Recommendation
Record the risk. Consider a Byzantine fault tolerant ordering service when the network next
moves to a new major release.
Manzano response
Risk recorded. No action in 2026.
F-06  Settlement terms never purged
Item
Detail
Severity
Medium
What we found
The settlementTerms collection had blockToLive 0, which keeps price and payee data for
ever. The Operating Agreement sets a 24-month limit.
Why it matters
Commercial terms held longer than Members agreed.
Recommendation
Set blockToLive to a value that meets the 18-month and 24-month limits in the agreement.
Manzano response
Accepted. Application Development, September 18.
F-07  Peer keys in software for one Member
Item
Detail
Severity
Medium
What we found
Las Palomas keeps its peer signing keys in a file-based keystore on the peer host.
Why it matters
A copy of the host file system is enough to endorse as Las Palomas.
Recommendation
Move the keys into a validated HSM.
Manzano response
Accepted. Las Palomas has no HSM capacity for this load. Platform Engineering to find a hosted
option by October 31.

--- page 6 of 9 ---
CRA-2026-0817   Caldera Ridge Assurance LLC   Confidential
6
F-08  Default database passwords
Item
Detail
Severity
Low
What we found
CouchDB on four Quebrada-hosted peers used the installer's default password. The port was
not reachable from outside the host.
Why it matters
Local users could alter a peer's state database.
Recommendation
Set unique passwords.
Manzano response
Accepted. Quebrada, September 30.
F-09  No age alert for ordering node certificates
Item
Detail
Severity
Low
What we found
Alerts cover peer certificates but not those of ordering nodes.
Why it matters
A certificate could run out unnoticed.
Recommendation
Extend the alert to ordering nodes.
Manzano response
Accepted. Infrastructure Operations, October 16.
F-10  Single peer at SAR
Item
Detail
Severity
Low
What we found
Southwest Attribute Registry runs one peer.
Why it matters
SAR cannot endorse while it is being patched.
Recommendation
Add a second peer.
Manzano response
Accepted in principle. SAR to budget for 2027.
F-11  Peer software one patch behind
Item
Detail
Severity
Low
What we found
Peers run 2.5.9. Later patch releases in the 2.5 line are available.
Why it matters
Known defects stay open for longer than policy allows.
Recommendation
Plan the upgrade.
Manzano response
Accepted. Infrastructure Operations, date to be set.

--- page 7 of 9 ---
CRA-2026-0817   Caldera Ridge Assurance LLC   Confidential
7
F-12  Site closure planned
Item
Detail
Severity
Information
What we found
ABQ-DC2 closes at the end of September and orderer4 will move to Las Cruces.
Why it matters
None if the move is done with care.
Recommendation
Run the failover drill again after the move.
Manzano response
Noted.
6. Next steps
We offer one retest of each High finding at no further charge until December 31, 2026. Please send evidence
of closure to the lead assessor.

--- page 8 of 9 ---
CRA-2026-0817   Caldera Ridge Assurance LLC   Confidential
8
Appendix A. Configuration element versions at sequence 14
Fabric raises the version of a configuration element each time that element is changed. We list the versions we
saw so that later changes can be followed.
Element
Version
Setting at sequence 14
Orderer / ConsensusType
2
etcdraft, five consenters
Orderer / BatchTimeout
1
2s
Orderer / BatchSize
1
500 messages, 2 MB preferred
Orderer / Capabilities
0
V2_0
Application / Capabilities
0
V2_0
Channel / Capabilities
0
V2_0
Application / Admins
0
MAJORITY Admins
Application / Endorsement
0
MAJORITY Endorsement
Application / LifecycleEndorsement
0
ANY Endorsement
Application / Writers
0
ANY Writers
ManzanoMSP / MSP
1
Revocation list dated July 21, 2026
CerrillosMSP / MSP
0
No revocation list
JornadaMSP / MSP
0
No revocation list
LlanoWindMSP / MSP
0
No revocation list. Node OUs off
PalomasMSP / MSP
0
No revocation list
SARMSP / MSP
0
No revocation list
HighMesaMSP / MSP
0
No revocation list
All Members / AnchorPeers
0
One anchor peer each
Appendix B. Severity scale
Severity
Meaning
High
Could lead directly to loss of integrity, confidentiality or service. Close before live use.
Medium
Weakens an important safeguard or needs another failure to cause harm.
Low
Good practice not followed, with limited effect.
Information
No weakness. Worth knowing.

--- page 9 of 9 ---
CRA-2026-0817   Caldera Ridge Assurance LLC   Confidential
9
Appendix C. Tests run
Ref.
Test
Result
T-01
Submit with an expired client certificate
Refused
T-02
Submit with a certificate on Manzano's revocation list
Refused
T-03
Invoke with one endorsement against a three-of-five policy
(issuance function)
Marked
ENDORSEMENT_POLICY_FAILURE
T-04
Join an ordering node using an unlisted TLS certificate
Refused
T-05
Read settlementTerms from the SAR peer
Refused, not a collection member
T-06
Stop any two of five ordering nodes
Blocks continued
T-07
Write to the ledger with a peer certificate from one Member as
client
Refused by Writers policy
```

## 04\_scl-main\_channel\_config\_seq21.json

[Open the file](inputs/04_scl-main_channel_config_seq21.json) · JSON data, 134 KB

```
{
  "channel_group": {
    "groups": {
      "Application": {
        "groups": {
          "ManzanoMSP": {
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
                          "msp_identifier": "ManzanoMSP",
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
                          "msp_identifier": "ManzanoMSP",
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
                          "msp_identifier": "ManzanoMSP",
                          "role": "ADMIN"
                        },
                        "principal_classification": "ROLE"
                      },
                      {
                        "principal": {
                          "msp_identifier": "ManzanoMSP",
                          "role": "PEER"
                        },
                        "principal_classification": "ROLE"
                      },
                      {
                        "principal": {
                          "msp_identifier": "ManzanoMSP",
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
                          "msp_identifier": "ManzanoMSP",
                          "role": "ADMIN"
                        },
                        "principal_classification": "ROLE"
                      },
                      {
                        "principal": {
                          "msp_identifier": "ManzanoMSP",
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
              "AnchorPeers": {
                "mod_policy": "Admins",
                "value": {
                  "anchor_peers": [
                    {
                      "host": "peer0.scl.manzanopowergas.com",
                      "port": 7051
                    }
                  ]
                },
                "version": "0"
              },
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
                        "certificate": "LS0tLS1CRUdJTiBDRVJUSUZJQ0FURS0tLS0tCk1JSUNIRENDQWNPZ0F3SUJBZ0lVU1BZUDZZMVJnY0VtZEhtRjZnQ3A5WTJiRnVvd0NnWUlLb1pJemowRUF3SXcKWlRFTE1Ba0dBMVVFQmhNQ1ZWTXhFekFSQmdOVkJBZ01DazVsZHlCTlpYaHBZMjh4SERBYUJnTlZCQW9NRTAxaApibnBoYm04Z1VHOTNaWElnSmlCSFlYTXhJekFoQmdOVkJBTU1HbU5oTG5OamJDNXRZVzU2WVc1dmNHOTNaWEpuCllYTXVZMjl0TUI0WERUSTJNREl3TXpFMU1EQXdNRm9YRFRReE1ERXpNREUxTURBd01Gb3daVEVMTUFrR0ExVUUKQmhNQ1ZWTXhFekFSQmdOVkJBZ01DazVsZHlCTlpYaHBZMjh4SERBYUJnTlZCQW9NRTAxaGJucGhibThnVUc5MwpaWElnSmlCSFlYTXhJekFoQmdOVkJBTU1HbU5oTG5OamJDNXRZVzU2WVc1dmNHOTNaWEpuWVhNdVkyOXRNRmt3CkV3WUhLb1pJemowQ0FRWUlLb1pJemowREFRY0RRZ0FFYkprNFY1bU53TC9HK0V1cUdtL21OYUcwNGdzbFVoZk4KbXYxOWtqcjdWVytVaFFGUkFXa2R5WXVmQy9qR3NrUkhzY0hhRFh0TzQ3akljRUJaN2VUOW9xTlJNRTh3RWdZRApWUjBUQVFIL0JBZ3dCZ0VCL3dJQkFUQU9CZ05WSFE4QkFmOEVCQU1DQVlZd0tRWURWUjBPQkNJRUlOM1hZcm9KCktPYWhGa0NYSWozQWk2M0xBUTdUM21WMWhZTk9sU21McjZQSE1Bb0dDQ3FHU000OUJBTUNBMGNBTUVRQ0lEajYKN1JkRjZHcFVBQzJmQk5XVHhMZCtheHEvUGVCM3VTcS8yNm53Sk9VcUFpQXU3YjZOdjlzTG1haWM4eDZlTkFlUApDbEtXOFdrZ2k5RFpNbEY4RmVlZUZnPT0KLS0tLS1FTkQgQ0VSVElGSUNBVEUtLS0tLQo=",
                        "organizational_unit_identifier": "admin"
                      },
                      "client_ou_identifier": {
                        "certificate": "LS0tLS1CRUdJTiBDRVJUSUZJQ0FURS0tLS0tCk1JSUNIRENDQWNPZ0F3SUJBZ0lVU1BZUDZZMVJnY0VtZEhtRjZnQ3A5WTJiRnVvd0NnWUlLb1pJemowRUF3SXcKWlRFTE1Ba0dBMVVFQmhNQ1ZWTXhFekFSQmdOVkJBZ01DazVsZHlCTlpYaHBZMjh4SERBYUJnTlZCQW9NRTAxaApibnBoYm04Z1VHOTNaWElnSmlCSFlYTXhJekFoQmdOVkJBTU1HbU5oTG5OamJDNXRZVzU2WVc1dmNHOTNaWEpuCllYTXVZMjl0TUI0WERUSTJNREl3TXpFMU1EQXdNRm9YRFRReE1ERXpNREUxTURBd01Gb3daVEVMTUFrR0ExVUUKQmhNQ1ZWTXhFekFSQmdOVkJBZ01DazVsZHlCTlpYaHBZMjh4SERBYUJnTlZCQW9NRTAxaGJucGhibThnVUc5MwpaWElnSmlCSFlYTXhJekFoQmdOVkJBTU1HbU5oTG5OamJDNXRZVzU2WVc1dmNHOTNaWEpuWVhNdVkyOXRNRmt3CkV3WUhLb1pJemowQ0FRWUlLb1pJemowREFRY0RRZ0FFYkprNFY1bU53TC9HK0V1cUdtL21OYUcwNGdzbFVoZk4KbXYxOWtqcjdWVytVaFFGUkFXa2R5WXVmQy9qR3NrUkhzY0hhRFh0TzQ3akljRUJaN2VUOW9xTlJNRTh3RWdZRApWUjBUQVFIL0JBZ3dCZ0VCL3dJQkFUQU9CZ05WSFE4QkFmOEVCQU1DQVlZd0tRWURWUjBPQkNJRUlOM1hZcm9KCktPYWhGa0NYSWozQWk2M0xBUTdUM21WMWhZTk9sU21McjZQSE1Bb0dDQ3FHU000OUJBTUNBMGNBTUVRQ0lEajYKN1JkRjZHcFVBQzJmQk5XVHhMZCtheHEvUGVCM3VTcS8yNm53Sk9VcUFpQXU3YjZOdjlzTG1haWM4eDZlTkFlUApDbEtXOFdrZ2k5RFpNbEY4RmVlZUZnPT0KLS0tLS1FTkQgQ0VSVElGSUNBVEUtLS0tLQo=",
                        "organizational_unit_identifier": "client"
                      },
                      "enable": true,
                      "orderer_ou_identifier": {
                        "certificate": "LS0tLS1CRUdJTiBDRVJUSUZJQ0FURS0tLS0tCk1JSUNIRENDQWNPZ0F3SUJBZ0lVU1BZUDZZMVJnY0VtZEhtRjZnQ3A5WTJiRnVvd0NnWUlLb1pJemowRUF3SXcKWlRFTE1Ba0dBMVVFQmhNQ1ZWTXhFekFSQmdOVkJBZ01DazVsZHlCTlpYaHBZMjh4SERBYUJnTlZCQW9NRTAxaApibnBoYm04Z1VHOTNaWElnSmlCSFlYTXhJekFoQmdOVkJBTU1HbU5oTG5OamJDNXRZVzU2WVc1dmNHOTNaWEpuCllYTXVZMjl0TUI0WERUSTJNREl3TXpFMU1EQXdNRm9YRFRReE1ERXpNREUxTURBd01Gb3daVEVMTUFrR0ExVUUKQmhNQ1ZWTXhFekFSQmdOVkJBZ01DazVsZHlCTlpYaHBZMjh4SERBYUJnTlZCQW9NRTAxaGJucGhibThnVUc5MwpaWElnSmlCSFlYTXhJekFoQmdOVkJBTU1HbU5oTG5OamJDNXRZVzU2WVc1dmNHOTNaWEpuWVhNdVkyOXRNRmt3CkV3WUhLb1pJemowQ0FRWUlLb1pJemowREFRY0RRZ0FFYkprNFY1bU53TC9HK0V1cUdtL21OYUcwNGdzbFVoZk4KbXYxOWtqcjdWVytVaFFGUkFXa2R5WXVmQy9qR3NrUkhzY0hhRFh0TzQ3akljRUJaN2VUOW9xTlJNRTh3RWdZRApWUjBUQVFIL0JBZ3dCZ0VCL3dJQkFUQU9CZ05WSFE4QkFmOEVCQU1DQVlZd0tRWURWUjBPQkNJRUlOM1hZcm9KCktPYWhGa0NYSWozQWk2M0xBUTdUM21WMWhZTk9sU21McjZQSE1Bb0dDQ3FHU000OUJBTUNBMGNBTUVRQ0lEajYKN1JkRjZHcFVBQzJmQk5XVHhMZCtheHEvUGVCM3VTcS8yNm53Sk9VcUFpQXU3YjZOdjlzTG1haWM4eDZlTkFlUApDbEtXOFdrZ2k5RFpNbEY4RmVlZUZnPT0KLS0tLS1FTkQgQ0VSVElGSUNBVEUtLS0tLQo=",
                        "organizational_unit_identifier": "orderer"
                      },
                      "peer_ou_identifier": {
                        "certificate": "LS0tLS1CRUdJTiBDRVJUSUZJQ0FURS0tLS0tCk1JSUNIRENDQWNPZ0F3SUJBZ0lVU1BZUDZZMVJnY0VtZEhtRjZnQ3A5WTJiRnVvd0NnWUlLb1pJemowRUF3SXcKWlRFTE1Ba0dBMVVFQmhNQ1ZWTXhFekFSQmdOVkJBZ01DazVsZHlCTlpYaHBZMjh4SERBYUJnTlZCQW9NRTAxaApibnBoYm04Z1VHOTNaWElnSmlCSFlYTXhJekFoQmdOVkJBTU1HbU5oTG5OamJDNXRZVzU2WVc1dmNHOTNaWEpuCllYTXVZMjl0TUI0WERUSTJNREl3TXpFMU1EQXdNRm9YRFRReE1ERXpNREUxTURBd01Gb3daVEVMTUFrR0ExVUUKQmhNQ1ZWTXhFekFSQmdOVkJBZ01DazVsZHlCTlpYaHBZMjh4SERBYUJnTlZCQW9NRTAxaGJucGhibThnVUc5MwpaWElnSmlCSFlYTXhJekFoQmdOVkJBTU1HbU5oTG5OamJDNXRZVzU2WVc1dmNHOTNaWEpuWVhNdVkyOXRNRmt3CkV3WUhLb1pJemowQ0FRWUlLb1pJemowREFRY0RRZ0FFYkprNFY1bU53TC9HK0V1cUdtL21OYUcwNGdzbFVoZk4KbXYxOWtqcjdWVytVaFFGUkFXa2R5WXVmQy9qR3NrUkhzY0hhRFh0TzQ3akljRUJaN2VUOW9xTlJNRTh3RWdZRApWUjBUQVFIL0JBZ3dCZ0VCL3dJQkFUQU9CZ05WSFE4QkFmOEVCQU1DQVlZd0tRWURWUjBPQkNJRUlOM1hZcm9KCktPYWhGa0NYSWozQWk2M0xBUTdUM21WMWhZTk9sU21McjZQSE1Bb0dDQ3FHU000OUJBTUNBMGNBTUVRQ0lEajYKN1JkRjZHcFVBQzJmQk5XVHhMZCtheHEvUGVCM3VTcS8yNm53Sk9VcUFpQXU3YjZOdjlzTG1haWM4eDZlTkFlUApDbEtXOFdrZ2k5RFpNbEY4RmVlZUZnPT0KLS0tLS1FTkQgQ0VSVElGSUNBVEUtLS0tLQo=",
                        "organizational_unit_identifier": "peer"
                      }
                    },
                    "intermediate_certs": [],
                    "name": "ManzanoMSP",
                    "organizational_unit_identifiers": [],
                    "revocation_list": [
                      "LS0tLS1CRUdJTiBYNTA5IENSTC0tLS0tCk1JSUJ0VENDQVZvQ0FRRXdDZ1lJS29aSXpqMEVBd0l3WlRFTE1Ba0dBMVVFQmhNQ1ZWTXhFekFSQmdOVkJBZ00KQ2s1bGR5Qk5aWGhwWTI4eEhEQWFCZ05WQkFvTUUwMWhibnBoYm04Z1VHOTNaWElnSmlCSFlYTXhJekFoQmdOVgpCQU1NR21OaExuTmpiQzV0WVc1NllXNXZjRzkzWlhKbllYTXVZMjl0RncweU5qQTNNakV5TXpFd01EQmFGdzB5Ck56QTNNakV5TXpFd01EQmFNSUhETUNVQ0ZGNVNvYXFvOG93T0w3cldCNEF6QndjQ2wyYndGdzB5TmpBM01UQXkKTWpNeE1UaGFNQ1VDRkRyOUc5WHFvOWxHd1dSejVBWUVxWWFocjNSVUZ3MHlOakExTURneU1qRTBNRGxhTUNVQwpGRkU5bVBGLzdhMngvNWk1dGdYMk41UVYwS0FkRncweU5qQTJNall5TURBeU5UVmFNQ1VDRkRwaHAxYUU2My9aCnIySjlBcWx5VGhOd0JpSk5GdzB5TmpBMk1USXlNVFF3TXpGYU1DVUNGR29BdUxIUXNPQVVRMXBmcEFwK2k2K2sKajNGWkZ3MHlOakEyTVRJeU1UUXdNekZhTUFvR0NDcUdTTTQ5QkFNQ0Ewa0FNRVlDSVFDOU5ZVzE5YitUWXJvYQpTSWoyM2s4Znpuc284QXZVeGNGcU9iMElQL28rR2dJaEFPZUVnNjF6MEsvRU9ra2hqalhjd285T3N0a3RiTUt5CllJTTBhaEllMExnWgotLS0tLUVORCBYNTA5IENSTC0tLS0tCg=="
                    ],
                    "root_certs": [

… (the rest is in the original file)
```

## 05\_scl\_chaincode\_committed.json

[Open the file](inputs/05_scl_chaincode_committed.json) · JSON data, 11 KB

```
{
  "_export": {
    "tool": "peer lifecycle chaincode querycommitted / queryapproved, decoded by scl-export 1.4",
    "channel": "scl-main",
    "peer": "peer0.scl.manzanopowergas.com",
    "taken_at": "2026-11-12T16:48:20Z"
  },
  "chaincode_definitions": [
    {
      "name": "reccert",
      "sequence": 7,
      "version": "2.3",
      "committed_at": "2026-09-16T01:22:37Z",
      "endorsement_plugin": "escc",
      "validation_plugin": "vscc",
      "init_required": false,
      "package_id": "reccert_2.3:a414e63c34a93cf41dd82040b5dff8ae25d94aa3625c0978bdf12dda85aed696",
      "validation_parameter": {
        "signature_policy": {
          "identities": [
            {
              "principal": {
                "msp_identifier": "ManzanoMSP",
                "role": "PEER"
              },
              "principal_classification": "ROLE"
            },
            {
              "principal": {
                "msp_identifier": "JornadaMSP",
                "role": "PEER"
              },
              "principal_classification": "ROLE"
            },
            {
              "principal": {
                "msp_identifier": "LlanoWindMSP",
                "role": "PEER"
              },
              "principal_classification": "ROLE"
            },
            {
              "principal": {
                "msp_identifier": "PalomasMSP",
                "role": "PEER"
              },
              "principal_classification": "ROLE"
            },
            {
              "principal": {
                "msp_identifier": "SARMSP",
                "role": "PEER"
              },
              "principal_classification": "ROLE"
            }
          ],
          "rule": {
            "n_out_of": {
              "n": 3,
              "rules": [
                {
                  "signed_by": 0
                },
                {
                  "signed_by": 1
                },
                {
                  "signed_by": 2
                },
                {
                  "signed_by": 3
                },
                {
                  "signed_by": 4
                }
              ]
            }
          },
          "version": 0
        }
      },
      "collections": {
        "config": [
          {
            "static_collection_config": {
              "name": "settlementTerms",
              "member_orgs_policy": {
                "signature_policy": {
                  "identities": [
                    {
                      "principal": {
                        "msp_identifier": "ManzanoMSP",
                        "role": "MEMBER"
                      },
                      "principal_classification": "ROLE"
                    },
                    {
                      "principal": {
                        "msp_identifier": "CerrillosMSP",
                        "role": "MEMBER"
                      },
                      "principal_classification": "ROLE"
                    },
                    {
                      "principal": {
                        "msp_identifier": "JornadaMSP",
                        "role": "MEMBER"
                      },
                      "principal_classification": "ROLE"
                    },
                    {
                      "principal": {
                        "msp_identifier": "LlanoWindMSP",
                        "role": "MEMBER"
                      },
                      "principal_classification": "ROLE"
                    },
                    {
                      "principal": {
                        "msp_identifier": "PalomasMSP",
                        "role": "MEMBER"
                      },
                      "principal_classification": "ROLE"
                    },
                    {
                      "principal": {
                        "msp_identifier": "HighMesaMSP",
                        "role": "MEMBER"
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
                        },
                        {
                          "signed_by": 3
                        },
                        {
                          "signed_by": 4
                        },
                        {
                          "signed_by": 5
                        }
                      ]
                    }
                  },
                  "version": 0
                }
              },
              "required_peer_count": 1,
              "maximum_peer_count": 3,
              "block_to_live": "3300000",
              "member_only_read": true,
              "member_only_write": true,
              "endorsement_policy": {
                "signature_policy": {
                  "identities": [
                    {
                      "principal": {
                        "msp_identifier": "ManzanoMSP",
                        "role": "PEER"
                      },
                      "principal_classification": "ROLE"
                    },
                    {
                      "principal": {
                        "msp_identifier": "HighMesaMSP",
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
                        },
                        {
                          "signed_by": 1
                        }
                      ]
                    }
                  },
                  "version": 0
                }
              }
            }
          },
          {
            "static_collection_config": {
              "name": "customerSolar",
              "member_orgs_policy": {
                "signature_policy": {
                  "identities": [
                    {
                      "principal": {
                        "msp_identifier": "ManzanoMSP",
                        "role": "MEMBER"
                      },
                      "principal_classification": "ROLE"
                    },
                    {
                      "principal": {
                        "msp_identifier": "CerrillosMSP",
                        "role": "MEMBER"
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
              "required_peer_count": 0,
              "maximum_peer_count": 2,
              "block_to_live": "0",
              "member_only_read": true,
              "member_only_write": true,
              "endorsement_policy": {
                "signature_policy": {
                  "identities": [
                    {
                      "principal": {
                        "msp_identifier": "ManzanoMSP",
                        "role": "PEER"
                      },
                      "principal_classification": "ROLE"
                    },
                    {
                      "principal": {
                        "msp_identifier": "CerrillosMSP",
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
                        },
                        {
                          "signed_by": 1
                        }
                      ]
                    }
                  },
                  "version": 0
                }
              }
            }
          },
          {
            "static_collection_config": {
              "name": "auditNotes",
              "member_orgs_policy": {
                "signature_policy": {
                  "identities": [
                    {
                      "principal": {
                        "msp_identifier": "ManzanoMSP",
                        "role": "MEMBER"
                      },
                      "principal_classification": "ROLE"
                    },
                    {
                      "principal": {
                        "msp_identifier": "SARMSP",
                        "role": "MEMBER"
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
              "required_peer_count": 0,
              "maximum_peer_count": 1,
              "block_to_live": "0",
              "member_only_read": true,
              "member_only_write": true,
              "endorsement_policy": null
            }
          }
        ]
      },
      "approvals": {
        "ManzanoMSP": true,
        "CerrillosMSP": true,
        "JornadaMSP": true,
        "LlanoWindMSP": true,
        "PalomasMSP": true,
        "SARMSP": true,
        "HighMesaMSP": true
      },
      "package_installed_on": [
        "peer0.scl.manzanopowergas.com",
        "peer1.scl.manzanopowergas.com",
        "peer0.scl.cerrillosflats.com",
        "peer1.scl.cerrillosflats.com",
        "peer0.scl.jornadavalley.coop",
        "peer1.scl.jornadavalley.coop",
        "peer0.scl.llanowindpartners.com",
        "peer1.scl.llanowindpartners.com",
        "peer0.scl.laspalomasutility.org",
        "peer1.scl.laspalomasutility.org",
        "peer0.scl.swattributes.org",
        "peer0.scl.highmesatrust.com",
        "peer1.scl.highmesatrust.com"
      ]
    }
  ]
}
```

## 06\_scl\_cert\_inventory\_2026-11-13.csv

[Open the file](inputs/06_scl_cert_inventory_2026-11-13.csv) · CSV table, 48 KB

| msp\_id | issuing\_ca | enrollment\_id | cert\_type | ou | attributes | serial | subject\_key\_id | not\_before | not\_after | ca\_status | revoked\_at | revocation\_reason |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| ManzanoMSP | tlsca-manzano | peer0.scl.manzanopowergas.com | tls | peer |   | 760970946f314040031c6f9b6e5db1bbff03debb | f74b9e0c147e3bef419ef83d1ed3d137e89f9d6d10cb06b01a3d4e61dcf0f6b0 | 2026-02-21T18:26:55Z | 2027-02-21T18:26:55Z | good |   |   |
| ManzanoMSP | ca-manzano | peer0.scl.manzanopowergas.com | enrollment | peer |   | 3aca0f5b111186baa0956dceffed3ce524dd25cd | 55c4ba84b7406b84ac0500d9698ecad06ad26b29b1b1f0240bf579a0bd8abfe0 | 2026-02-24T17:47:45Z | 2027-02-24T17:47:45Z | good |   |   |
| ManzanoMSP | ca-manzano | peer1.scl.manzanopowergas.com | enrollment | peer |   | 4aa179ff90e286a0e623d79ca550841fc2e14de4 | abaf4c98b36eb0f5f616d36bea6fe14a170cac48b7d5336ed419159da82b2320 | 2026-02-19T16:02:22Z | 2027-02-19T16:02:22Z | good |   |   |
| ManzanoMSP | tlsca-manzano | peer1.scl.manzanopowergas.com | tls | peer |   | 1b9a4947ec2d6d33799fe3d903d37521960d4872 | c1cca27ebfbd94b2a936b2194be93d07b862e511ee47a3f42c3f2255ce4cf738 | 2026-02-19T16:14:15Z | 2027-02-19T16:14:15Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.admin.01 | enrollment | admin | scl.role=org.admin | 783d1829d7a9fd51de213687d540bd76dc700213 | 98ff974c6d3e4418f9ee5e172bb0b6e75d2bf877bf19132bdfb8e26f564c958d | 2026-03-19T18:47:11Z | 2027-03-19T18:47:11Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.admin.02 | enrollment | admin | scl.role=org.admin | 479c361756bf570c0546f9d81e8b6453eaf09278 | c573c9fa703f27232b737de10745f3dd8fd0ef083bf93fcf25c6a3c611057980 | 2026-03-21T14:39:06Z | 2027-03-21T14:39:06Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.admin.03 | enrollment | admin | scl.role=org.admin | 16a59e37766e96947d7a33896757d373696ec25f | 8a55307bb5e651fa33c15b7c21659f6f806c6edff977006f510dccdaec2df1f0 | 2026-03-30T21:37:04Z | 2027-03-30T21:37:04Z | revoked | 2026-09-18T21:50:12Z | cessationofoperation |
| ManzanoMSP | ca-manzano | mpg.meter.01 | enrollment | client | scl.role=meter.ops | 598c55a515a6aa21b6f44e52f4074f4baa3720f9 | d78577bbdcad05fc84668550e0753c651d1c3c1d795081d5ca6d44386858e6b7 | 2026-06-18T17:58:38Z | 2027-06-18T17:58:38Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.meter.01 | enrollment | client | scl.role=meter.ops | 2c92f075661e3e0f1dd6ec12b4f21f78239d7905 | 5aa12022e6a3c888758c3b19ad1361b2c21351138141dd88f3956a77cc5c32ad | 2026-09-15T17:54:46Z | 2027-09-15T17:54:46Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.meter.02 | enrollment | client | scl.role=meter.ops | 61df24b37e72caf69023568b26e6ceaced640e87 | 3d41bd078a15d2bf5348f6ee421782ae9cfc7a7d8bc7462c9143023299b1d4a5 | 2026-05-02T18:16:17Z | 2027-05-02T18:16:17Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.meter.03 | enrollment | client | scl.role=meter.ops | 56c9dd1da14fbf471eb21c8e71b6f06c51268346 | 369fc54f8ed1c717a526a4c98c8c00e781ce5a4f078f19afdf83308152338438 | 2026-04-19T16:43:07Z | 2027-04-19T16:43:07Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.meter.04 | enrollment | client | scl.role=meter.ops | 16ba436a122c91d6663ce22d6ca545541150a28f | 528faee733204df029ed8c609052b1ce2205d37d906be0958c1390b96be8c846 | 2026-06-13T22:29:12Z | 2027-06-13T22:29:12Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.meter.05 | enrollment | client | scl.role=meter.ops | 5e52a1aaa8f28c0e2fbad60780330707029766f0 | ae0652ef85dc086ae144afd23260d5c2f9e9b5e84e342457b394728dfd250a9e | 2026-03-05T20:52:28Z | 2027-03-05T20:52:28Z | revoked | 2026-07-10T22:31:18Z | affiliationchanged |
| ManzanoMSP | ca-manzano | mpg.meter.06 | enrollment | client | scl.role=meter.ops | 35dafc83085928113d4a56cceea1b5299bbdcd0d | 5296284dbc75866396004d4c67ca93d83f07d058e868bb4854981353612ae38b | 2026-05-02T15:36:21Z | 2027-05-02T15:36:21Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.meter.07 | enrollment | client | scl.role=meter.ops | 72e5d004fff0f6fe43cf8f020a085e6b15c212d9 | 7067de8021852252eb78a6746713df6994ef5ad77491dfde165417f639223a9c | 2026-04-28T18:12:37Z | 2027-04-28T18:12:37Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.meter.07 | enrollment | client | scl.role=meter.ops | 60655f163093f95c9b1aebd0f0659866d47b9555 | 876cf68333963334b8d7eaf1f3362dac341842947d8abb0c6a7f0e937eed5ad1 | 2026-09-16T16:29:48Z | 2027-09-16T16:29:48Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.meter.08 | enrollment | client | scl.role=meter.ops | 5852217ad6bdadf42c9102e77af7cac97c5103ff | 14b7694fb56c29510aaa281392939db1ce108bd442703e732cf948e9fec5e31d | 2026-03-05T20:54:20Z | 2027-03-05T20:54:20Z | revoked | 2026-10-30T22:17:44Z | cessationofoperation |
| ManzanoMSP | ca-manzano | mpg.meter.09 | enrollment | client | scl.role=meter.ops | 36bca204aae547281ef2b1c925be7ec55208bace | 14d62c173688866cdb928f9df3c986323e41714bac29f94d959ce99b63b4b8c2 | 2026-03-09T14:56:30Z | 2027-03-09T14:56:30Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.meter.10 | enrollment | client | scl.role=meter.ops | 19b7b25d132bf5fb05f6ef0a60caab1558efdef1 | 14735c9c30adcd789b9d493ed781033e759cfa9c03adfe144e857e351919b9f8 | 2026-03-08T15:33:47Z | 2027-03-08T15:33:47Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.meter.11 | enrollment | client | scl.role=meter.ops | 52241ddfcd598d57f628ff0978db81d160d98f26 | 05e123b4c1341394e3e7ba3227b65051ee4c57056adda76a7b36f665fcdb434c | 2026-04-16T18:50:16Z | 2027-04-16T18:50:16Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.meter.12 | enrollment | client | scl.role=meter.ops | 68cf5ce8ceaff1d27c5eb72e5fc73eb38509e094 | 286427c44e1888b59fb565e15ce8ae51026f16a5156bf48a8ca4d64417019585 | 2026-03-13T17:37:56Z | 2027-03-13T17:37:56Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.ops.01 | enrollment | client | scl.role=issuance.ops | 43bc09e06f72e6cf32d9cab295fb29bd8a160a40 | 6bd25754c8bff8a46cf249550ae453b5bcba6b189a84f56d96781042ef2d691a | 2026-03-24T22:13:21Z | 2027-03-24T22:13:21Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.ops.02 | enrollment | client | scl.role=issuance.ops | 26fe86d803e88da688b78955ef0fde8c3c54e973 | e1160cfd0a0b36c781d4f4fe57d1b8a0d5db04e1ac93997151a53ffa98550885 | 2026-03-26T18:05:16Z | 2027-03-26T18:05:16Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.ops.03 | enrollment | client | scl.role=issuance.ops | 592c600a6a975f6a698dbb9390af9364ca7ea81d | 68d4b271f24fe9cd445230617ec4ad98d9a8e72dda110f08a07e05d41c80e67d | 2026-03-22T20:34:33Z | 2027-03-22T20:34:33Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.ops.04 | enrollment | client | scl.role=issuance.ops | 3afd1bd5eaa3d946c16473e40604a986a1af7454 | 79d37c53f02c7463b6dd0b69a4f156796ec943ec034447c97f5e7255e446af1f | 2026-03-04T17:43:46Z | 2027-03-04T17:43:46Z | revoked | 2026-05-08T22:14:09Z | cessationofoperation |
| ManzanoMSP | ca-manzano | mpg.ops.04 | enrollment | client | scl.role=issuance.ops | 5b27af904feb3ae3a3334ffadb29c5e33e0860d9 | e7482e3f41d5c8c325486c4e9c87cea5354dc32583c37d229005d084258a5611 | 2026-04-22T16:41:34Z | 2027-04-22T16:41:34Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.ops.05 | enrollment | client | scl.role=issuance.ops | 753057fe89582bd8e570ab4a2efe1ad6bc748b6b | d1ea7de43ba84f4ba09fc46904f4ebef506283cc8b3a18eebca5e0b3aebe6c31 | 2026-05-03T21:41:31Z | 2027-05-03T21:41:31Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.ops.06 | enrollment | client | scl.role=issuance.ops | 6d930ef696be41a0cc8d477b3591fc16e6dc2c2d | 4f5693b79a788f0193f2eaee58a345dc456b7b0f5cd7c4c726271cb746ba4d25 | 2026-03-27T15:07:52Z | 2027-03-27T15:07:52Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.ops.07 | enrollment | client | scl.role=issuance.ops | 40839f9a27dd011ab31ed180886adde2abdd38d2 | f2abab264035fcf5c2bb66cfddb0d5013d5a97bd27b9f6f25a71a46a412b6a9c | 2026-03-02T17:17:56Z | 2027-03-02T17:17:56Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.ops.07 | enrollment | client | scl.role=issuance.ops | 4040b58a8e7448c86b5b3e6005df05b00190888f | 98c33e4641532f4c75e802356796386bf33a84822e9bec631f77ab34c84023cc | 2026-08-12T17:04:56Z | 2027-08-12T17:04:56Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.ops.08 | enrollment | client | scl.role=issuance.ops | 3065dc91fa9f5f998d32143caec52c0fa20f078b | b9e4d8588790190d1c4b9c0227f611d149ebbf2ff4551547797b1505072b4d3c | 2026-05-16T21:51:15Z | 2027-05-16T21:51:15Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.ops.09 | enrollment | client | scl.role=issuance.ops | 7207ab3efd1e9d569cb10e81be5808f197b8c78d | ae0b314be5d71600d9f1eebeefa3b44ee3ddef8ca4919b64576479abe76d5f53 | 2026-03-02T21:27:40Z | 2027-03-02T21:27:40Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.ops.10 | enrollment | client | scl.role=issuance.ops | 533a6ee0cd21b5f65c5664eadd65788fb52d2c30 | f521fd82f085b3e05a905d36e99189645ddd9e1cf9218a0dbdd3e5a859cf69b8 | 2026-06-23T18:30:06Z | 2027-06-23T18:30:06Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.ops.11 | enrollment | client | scl.role=issuance.ops | 2eae9e747476fb42ffcbe7d8aa85864528284c7d | 933d3307080c526144a4459788d9ab41736c7912a2bbcdda120d379f87e9dffd | 2026-06-08T16:36:45Z | 2027-06-08T16:36:45Z | revoked | 2026-10-16T21:28:03Z | cessationofoperation |
| ManzanoMSP | ca-manzano | mpg.ops.12 | enrollment | client | scl.role=issuance.ops | 58385be260818a9e771e94afd7361c8434240361 | 8d5c00ee001badd44b0f53712fba3e283165004f82fe8590af2b67efd197638a | 2026-05-07T20:09:12Z | 2027-05-07T20:09:12Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.ops.13 | enrollment | client | scl.role=issuance.ops | 58a148b10f7db202d87272be7ca2a5fd3ca7f452 | 72428600baed6b44653db2b32f5ab9ac28553e560d8414775605f35708420f81 | 2026-07-06T20:58:14Z | 2027-07-06T20:58:14Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.ops.14 | enrollment | client | scl.role=issuance.ops | 5439338a7564f1f8528f3b1648d358431fd9f80f | 389b4645eab9d3658ab8e7f95604acfbaf7008d24204f0109c4696a2cb18c8dd | 2026-05-03T17:45:06Z | 2027-05-03T17:45:06Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.ops.15 | enrollment | client | scl.role=issuance.ops | 3734b60107235f9e1601c164777fb0dc4089df5a | 0d92c5674c1bdd60ddec37f8ddf859854550cad03f80c3331826c65f098ee97d | 2026-05-25T19:44:44Z | 2027-05-25T19:44:44Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.ops.15 | enrollment | client | scl.role=issuance.ops | 68425f1a1e657dd6dec70c263c5e1585b83c0fe6 | 07d64e9426447a9e318b9af9a208069bde2f362ea56301bae6e6027ffc42eed0 | 2026-07-03T21:09:36Z | 2027-07-03T21:09:36Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.rdonly.01 | enrollment | client | scl.role=reader | 4cd746154a0c2f108f7ef83f113e9278037bfcea | 06cd216b34459bccd5cceff17841ffdc0b5cb351ef9bbc39c9a304ed5faa75dd | 2026-03-04T19:00:00Z | 2027-03-04T19:00:00Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.rdonly.02 | enrollment | client | scl.role=reader | 2b5e4806ee682e27860c307accbfb0b49c25cd17 | bc21e15b7193d0ddce20cdbd580bd1fc8bbcb28383745ca7d2d64c02cc8d38ec | 2026-04-22T16:50:52Z | 2027-04-22T16:50:52Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.rdonly.03 | enrollment | client | scl.role=reader | 185e2e12ed827e1f38bbc43d32e033c2758fcddf | fd819878c475f36ed5b1b19ba62573fb88c5f2612bbce8af17e83debcc0c378f | 2026-05-11T21:01:28Z | 2027-05-11T21:01:28Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.rdonly.04 | enrollment | client | scl.role=reader | 39cbff21beffb510e2b724cd0100a512a25fa929 | 20a1601cb128c92bc539f3cb5c9aad87cb8730a1878d6062d27e3d16ef1192e1 | 2026-06-23T16:52:29Z | 2027-06-23T16:52:29Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.rdonly.05 | enrollment | client | scl.role=reader | 35c7ac5c0596c53a08abff1248c7427d894ecce6 | 86203f2b0775fe3adc97308dd2276875a524ea21bbc837678e3793711b88b7f2 | 2026-03-04T22:24:25Z | 2027-03-04T22:24:25Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.rdonly.06 | enrollment | client | scl.role=reader | 5239c9444a5292039ad2af0331e89aac791b5b6a | 2b32b01ac14f0b4e2b72b157cee6ac5eba4e4925786153f3462df692d250d17e | 2026-03-12T20:45:01Z | 2027-03-12T20:45:01Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.rdonly.07 | enrollment | client | scl.role=reader | 56397d68668a3e2068b1fbc854815e469cb2fcc5 | f979934eb061d47482751cc56561bd7e4ac751ee09d1d51ad0f37e3e4cc9f669 | 2026-03-10T20:03:26Z | 2027-03-10T20:03:26Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.rdonly.08 | enrollment | client | scl.role=reader | 6d6d6d97a51727a861500fa5fd85f6277b9daa54 | f7412caf8f5670785e2403ce77e0ae55d555fdcced7d9c9a498865470f2e3711 | 2026-03-04T15:27:40Z | 2027-03-04T15:27:40Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.rdonly.09 | enrollment | client | scl.role=reader | 513d98f17fedadb1ff98b9b605f6379415d0a01d | cd871a79044a3b9c65c6217b2463bec9808fd81d3949476db2f177756fb73be6 | 2026-03-11T20:14:18Z | 2027-03-11T20:14:18Z | revoked | 2026-06-26T20:02:55Z | cessationofoperation |
| ManzanoMSP | ca-manzano | mpg.rdonly.10 | enrollment | client | scl.role=reader | 65ec0aa8e49614efeb16410fb0c6d4001b391fa1 | 0a12a21eed4a2e3696dd180718b1256314fcb2c6add92c9e724e0784e0b1c186 | 2026-04-24T19:54:15Z | 2027-04-24T19:54:15Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.rdonly.11 | enrollment | client | scl.role=reader | 39715ecdfdc3b1d7b406c750a7dd51fcc0368495 | 6d12aa1f42873b180927f687a68b36ffc9b4f45fd6c6b3f0f926789882856aa7 | 2026-04-16T22:19:22Z | 2027-04-16T22:19:22Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.rdonly.12 | enrollment | client | scl.role=reader | 2af24e06c7cafcd87879a5fc139f1f9007b4de7e | 355fb5e2845b215d5b5dd80065868d41e7be0e8b7470b933f3d65274e3f6021a | 2026-06-23T14:45:50Z | 2027-06-23T14:45:50Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.rdonly.13 | enrollment | client | scl.role=reader | 67eb8ea95668f558743de6d59a53208dc1424a27 | 2e06f489b5116b95fd08aa98921ea1524c01d0ac501c8fad216c0570e5293332 | 2026-03-26T22:10:08Z | 2027-03-26T22:10:08Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.rdonly.14 | enrollment | client | scl.role=reader | 7509699b88f5e4529f7726eb26c4339713744eb1 | 6d9c5ec8a462b8291db29de2ee8a8c6df283e0bc6495d714d8902ef027163554 | 2026-04-29T15:03:27Z | 2026-10-30T18:49:32Z | revoked | 2026-09-25T20:11:36Z | cessationofoperation |
| ManzanoMSP | ca-manzano | mpg.rdonly.15 | enrollment | client | scl.role=reader | 1db7fcf1e823c22fc3fd0931a2dcc5144965f5aa | 69342860d5bf27f41dae26217719ea74e2241f1becaf057c72674d05dcefd41b | 2026-06-09T14:17:19Z | 2027-06-09T14:17:19Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.rdonly.16 | enrollment | client | scl.role=reader | 5e5aaff38e6ef1a942dcf0887920514d2f1687e8 | 8d252d2378aa717c16175d434d37348391601f21c0c576cd188c7cb5e6230a80 | 2026-04-17T19:34:28Z | 2027-04-17T19:34:28Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.rdonly.16 | enrollment | client | scl.role=reader | 3ceffa436ea63262971b3b56ecccdcb28e1ffd9b | 3861c9a4fb8fa2815b33208f2b34dfcb15fa59037cea5e0c013e5b5171616de0 | 2026-08-10T14:44:19Z | 2027-08-10T14:44:19Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.rdonly.17 | enrollment | client | scl.role=reader | 6c66af0cd1de03f46084009ad523f2dff886f327 | 447a3c95804a0215bcab7bc1c10a3b3b5b8e81c1d5b5f0b43e07520c4a4e6ae8 | 2026-03-16T18:44:57Z | 2027-03-16T18:44:57Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.rdonly.18 | enrollment | client | scl.role=reader | 480ddd2f4342513589b09ebe24263d38dea2016e | 4612798d57164fffabb3d98502444bbed8ab34a980a93346c36270f534bf44dd | 2026-03-18T17:18:46Z | 2027-03-18T17:18:46Z | good |   |   |
| ManzanoMSP | ca-manzano | mpg.rdonly.18 | enrollment | client | scl.role=reader | 11eea21a0acf954e0bdaaa38b042ec46d15c8e28 | fe3bc0a16005f0f2d8234bd2f579b60d101a1d8c524dab2fb23a72d56358486b | 2026-09-27T18:32:33Z | 2027-09-27T18:32:33Z | good |   |   |

… (152 more rows in the original file)

## 07\_SCL\_Node\_Key\_Offboarding\_Register.xlsx

[Open the file](inputs/07_SCL_Node_Key_Offboarding_Register.xlsx) · Excel workbook, 11 KB

**Sheet: Nodes**

| Node | MSP | Role | Site | Fabric version | Signing key partition | TLS key | In service since | Note |
|---|---|---|---|---|---|---|---|---|
| peer0.scl.manzanopowergas.com | ManzanoMSP | Peer | ABQ-DC1 | 2.5.9 | MPG-LUNA-01/p1 | Host file system | 2026-02-23 |   |
| peer1.scl.manzanopowergas.com | ManzanoMSP | Peer | LCR-DR | 2.5.9 | MPG-LUNA-03/p1 | Host file system | 2026-02-23 |   |
| peer0.scl.cerrillosflats.com | CerrillosMSP | Peer | ABQ-DC1 | 2.5.9 | MPG-LUNA-01/p4 | Host file system | 2026-02-24 |   |
| peer1.scl.cerrillosflats.com | CerrillosMSP | Peer | LCR-DR | 2.5.9 | MPG-LUNA-03/p4 | Host file system | 2026-02-24 |   |
| peer0.scl.jornadavalley.coop | JornadaMSP | Peer | RRO-1 | 2.5.9 | QDI-NSH-07/p2 | Host file system | 2026-02-25 |   |
| peer1.scl.jornadavalley.coop | JornadaMSP | Peer | RRO-1 | 2.5.9 | QDI-NSH-07/p2 | Host file system | 2026-02-25 |   |
| peer0.scl.llanowindpartners.com | LlanoWindMSP | Peer | RRO-1 | 2.5.9 | QDI-NSH-07/p3 | Host file system | 2026-02-25 |   |
| peer1.scl.llanowindpartners.com | LlanoWindMSP | Peer | RRO-1 | 2.5.9 | QDI-NSH-08/p1 | Host file system | 2026-02-25 |   |
| peer0.scl.laspalomasutility.org | PalomasMSP | Peer | RRO-1 | 2.5.9 | QDI-NSH-08/p5 | Host file system | 2026-10-17 | Moved from Las Palomas server room, CHG-26-0412 |
| peer1.scl.laspalomasutility.org | PalomasMSP | Peer | RRO-1 | 2.5.9 | QDI-NSH-08/p5 | Host file system | 2026-10-17 | Moved from Las Palomas server room, CHG-26-0412 |
| peer0.scl.swattributes.org | SARMSP | Peer | SAF-1 | 2.5.9 | SAR-LUNA-01/p1 | Host file system | 2026-02-26 | One peer only |
| peer0.scl.highmesatrust.com | HighMesaMSP | Peer | ABQ-HM | 2.5.9 | HMB-PAY-02/p6 | Host file system | 2026-02-27 |   |
| peer1.scl.highmesatrust.com | HighMesaMSP | Peer | ELP-2 | 2.5.9 | HMB-PAY-04/p6 | Host file system | 2026-02-27 |   |
| orderer0.scl.manzanopowergas.com | MPGOrdererMSP | Orderer | ABQ-DC1 | 2.5.9 | MPG-LUNA-01/p2 | Host file system | 2026-02-23 |   |
| orderer1.scl.manzanopowergas.com | MPGOrdererMSP | Orderer | ABQ-DC1 | 2.5.9 | MPG-LUNA-01/p2 | Host file system | 2026-02-23 |   |
| orderer2.scl.quebradadigital.net | QDIOrdererMSP | Orderer | RRO-1 | 2.5.9 | QDI-NSH-07/p1 | Host file system | 2026-02-25 |   |
| orderer3.scl.quebradadigital.net | QDIOrdererMSP | Orderer | RRO-1 | 2.5.9 | QDI-NSH-08/p2 | Host file system | 2026-02-25 |   |
| orderer4.scl.manzanopowergas.com | MPGOrdererMSP | Orderer | LCR-DR | 2.5.9 | MPG-LUNA-03/p2 | Host file system | 2026-09-25 | New host. Was at ABQ-DC2. CHG-26-0388 |

**Sheet: Sites**

| Code | Place | Run by | Note |
|---|---|---|---|
| ABQ-DC1 | Albuquerque, Jefferson St NE | Manzano Power &amp; Gas |   |
| ABQ-DC2 | Albuquerque, South Valley | Manzano Power &amp; Gas | Closed Sep 30, 2026 |
| LCR-DR | Las Cruces | Manzano Power &amp; Gas | Recovery site |
| RRO-1 | Rio Rancho | Quebrada Digital Infrastructure | Hosted under MSA-QDI-2025-02 |
| SAF-1 | Santa Fe | Southwest Attribute Registry |   |
| ABQ-HM | Albuquerque, downtown | High Mesa Trust Bank |   |
| ELP-2 | El Paso, TX | High Mesa Trust Bank | Colocation cage, bank-run |

**Sheet: HSM partitions**

| Partition | Validation | Partition officer (holds activation) | Used for | Assigned |
|---|---|---|---|---|
| MPG-LUNA-01/p1 | FIPS 140-2 L3 | Manzano Power &amp; Gas, Information Security | Manzano peer | 2026-02-18 |
| MPG-LUNA-01/p2 | FIPS 140-2 L3 | Manzano Power &amp; Gas, Information Security | Ordering nodes | 2026-02-18 |
| MPG-LUNA-01/p4 | FIPS 140-2 L3 | Manzano Power &amp; Gas, Information Security | Cerrillos Flats peer | 2026-02-18 |
| MPG-LUNA-02/p1 | FIPS 140-2 L3 | Manzano Power &amp; Gas, Information Security | Manzano administrators | 2026-02-18 |
| MPG-LUNA-02/p4 | FIPS 140-2 L3 | Manzano Power &amp; Gas, Information Security | Cerrillos Flats administrators | 2026-02-18 |
| MPG-LUNA-03/p1 | FIPS 140-2 L3 | Manzano Power &amp; Gas, Information Security | Manzano peer | 2026-02-19 |
| MPG-LUNA-03/p2 | FIPS 140-2 L3 | Manzano Power &amp; Gas, Information Security | Ordering node | 2026-09-24 |
| MPG-LUNA-03/p4 | FIPS 140-2 L3 | Manzano Power &amp; Gas, Information Security | Cerrillos Flats peer | 2026-02-19 |
| QDI-NSH-07/p1 | FIPS 140-2 L3 | Quebrada Digital Infrastructure | Ordering node | 2026-02-20 |
| QDI-NSH-07/p2 | FIPS 140-2 L3 | Quebrada Digital Infrastructure | Jornada Valley peers | 2026-02-20 |
| QDI-NSH-07/p3 | FIPS 140-2 L3 | Quebrada Digital Infrastructure | Llano Estacado peer | 2026-02-20 |
| QDI-NSH-07/p6 | FIPS 140-2 L3 | Quebrada Digital Infrastructure | Jornada Valley administrators | 2026-02-20 |
| QDI-NSH-07/p7 | FIPS 140-2 L3 | Quebrada Digital Infrastructure | Llano Estacado administrators | 2026-02-20 |
| QDI-NSH-08/p1 | FIPS 140-2 L3 | Quebrada Digital Infrastructure | Llano Estacado peer | 2026-02-20 |
| QDI-NSH-08/p2 | FIPS 140-2 L3 | Quebrada Digital Infrastructure | Ordering node | 2026-02-20 |
| QDI-NSH-08/p5 | FIPS 140-2 L3 | Quebrada Digital Infrastructure | Las Palomas peers | 2026-10-17 |
| PMU-YH-01 | FIPS 140-2 L3 | Las Palomas Municipal Utility | Las Palomas administrators | 2026-02-24 |
| SAR-LUNA-01/p1 | FIPS 140-2 L3 | Southwest Attribute Registry | SAR peer | 2026-02-23 |
| SAR-LUNA-01/p2 | FIPS 140-2 L3 | Southwest Attribute Registry | SAR administrators | 2026-02-23 |
| HMB-PAY-02/p6 | FIPS 140-2 L3 | High Mesa Trust Bank | High Mesa peer | 2026-02-25 |
| HMB-PAY-04/p6 | FIPS 140-2 L3 | High Mesa Trust Bank | High Mesa peer | 2026-02-25 |
| HMB-PAY-02/p7 | FIPS 140-2 L3 | High Mesa Trust Bank | High Mesa administrators | 2026-02-25 |

**Sheet: Administrators**

| Administrator identity | MSP | Key partition | Recertified |
|---|---|---|---|
| mpg.admin.01 | ManzanoMSP | MPG-LUNA-02/p1 | 2026-09-30 |
| mpg.admin.02 | ManzanoMSP | MPG-LUNA-02/p1 | 2026-09-30 |
| cfs.admin.01 | CerrillosMSP | MPG-LUNA-02/p4 | 2026-09-30 |
| cfs.admin.02 | CerrillosMSP | MPG-LUNA-02/p4 | 2026-09-30 |
| jve.admin.01 | JornadaMSP | QDI-NSH-07/p6 | 2026-09-30 |
| jve.admin.02 | JornadaMSP | QDI-NSH-07/p6 | 2026-09-30 |
| lew.admin.01 | LlanoWindMSP | QDI-NSH-07/p7 | 2026-09-30 |
| lew.admin.02 | LlanoWindMSP | QDI-NSH-07/p7 | 2026-09-30 |
| pmu.admin.01 | PalomasMSP | PMU-YH-01 | 2026-09-30 |
| pmu.admin.02 | PalomasMSP | PMU-YH-01 | 2026-09-30 |
| sar.admin.01 | SARMSP | SAR-LUNA-01/p2 | 2026-09-30 |
| sar.admin.02 | SARMSP | SAR-LUNA-01/p2 | 2026-09-30 |
| hmb.admin.01 | HighMesaMSP | HMB-PAY-02/p7 | 2026-09-30 |
| hmb.admin.02 | HighMesaMSP | HMB-PAY-02/p7 | 2026-09-30 |

**Sheet: Off-boarding**

| Ref. | MSP | Identity | Change | Last day | Revoked at CA | CA command | Status |
|---|---|---|---|---|---|---|---|
| OFF-26-011 | ManzanoMSP | mpg.ops.04 | Leaver | 2026-05-08 | 2026-05-08 | revoke.serial | Closed |
| OFF-26-014 | ManzanoMSP | mpg.settle.02 | Leaver | 2026-06-12 | 2026-06-12 | revoke.name | Closed |
| OFF-26-015 | ManzanoMSP | mpg.rdonly.09 | Leaver | 2026-06-26 | 2026-06-26 | revoke.name | Closed |
| OFF-26-017 | ManzanoMSP | mpg.meter.05 | Role change, ledger access ends | 2026-07-10 | 2026-07-10 | revoke.name | Closed |
| OFF-26-019 | JornadaMSP | jve.ops.02 | Leaver | 2026-07-31 | 2026-07-31 | revoke.name | Closed |
| OFF-26-021 | JornadaMSP | jve.rdonly.01 | Leaver | 2026-08-21 | 2026-08-21 | revoke.name | Closed |
| OFF-26-022 | ManzanoMSP | mpg.settle.05 | Leaver | 2026-08-28 | 2026-08-28 | revoke.name | Closed |
| OFF-26-023 | HighMesaMSP | hmb.settle.04 | Leaver | 2026-09-04 | 2026-09-04 | revoke.name | Closed |
| OFF-26-025 | ManzanoMSP | mpg.admin.03 | Contract end | 2026-09-18 | 2026-09-18 | revoke.name | Closed |
| OFF-26-026 | ManzanoMSP | mpg.rdonly.14 | Leaver | 2026-09-25 | 2026-09-25 | revoke.name | Closed |
| OFF-26-027 | LlanoWindMSP | lew.trade.03 | Leaver | 2026-09-30 | 2026-09-30 | revoke.name | Closed |
| OFF-26-029 | ManzanoMSP | mpg.settle.06 | Role change, ledger access stays | 2026-10-09 |   |   | Closed, no action |
| OFF-26-030 | ManzanoMSP | mpg.ops.11 | Leaver | 2026-10-16 | 2026-10-16 | revoke.name | Closed |
| OFF-26-032 | ManzanoMSP | mpg.meter.08 | Leaver | 2026-10-30 | 2026-10-30 | revoke.name | Closed |
| OFF-26-034 | ManzanoMSP | mpg.ops.13 | Leaver | 2026-12-04 |   |   | Open, not yet due |

## 08\_SCL\_Change\_Log\_and\_Calendar.xlsx

[Open the file](inputs/08_SCL_Change_Log_and_Calendar.xlsx) · Excel workbook, 10 KB

**Sheet: Change log**

| Ticket | Date | Raised by | Change | Type | Config sequence after change | Status |
|---|---|---|---|---|---|---|
| CHG-26-0349 | 2026-08-12 | Platform Engineering | Configuration baseline exported for Caldera Ridge | Read only | 14 | Closed |
| CHG-26-0355 | 2026-08-19 | Infrastructure Operations | Rebuild Manzano peer1 from snapshot (drill) | Server |   | Closed |
| CHG-26-0358 | 2026-08-21 | Infrastructure Operations | August operating system patches, Manzano-run hosts | Server |   | Closed |
| CHG-26-0366 | 2026-08-27 | Platform Engineering | Turn on node OUs in LlanoWindMSP (Caldera Ridge F-02) | Channel configuration | 15 | Closed |
| CHG-26-0371 | 2026-09-02 | Platform Engineering | LifecycleEndorsement policy from ANY to MAJORITY (F-04) | Channel configuration | 16 | Closed |
| CHG-26-0374 | 2026-09-04 | Infrastructure Operations | Client certificate on operations and metrics endpoints, all peers and ordering nodes. Monitoring subnet only (F-01) | Server |   | Closed. Caldera Ridge retest passed Sep 11 |
| CHG-26-0376 | 2026-09-08 | Platform Engineering | Replace orderer0 TLS certificate in consenter set | Channel configuration | 17 | Closed |
| CHG-26-0377 | 2026-09-09 | Platform Engineering | Replace orderer1 TLS certificate in consenter set | Channel configuration | 18 | Closed |
| CHG-26-0379 | 2026-09-15 | Application Development | reccert definition seq 7. Sets blockToLive on settlementTerms to 3,300,000 (F-06). Package unchanged | Chaincode definition |   | Closed |
| CHG-26-0383 | 2026-09-21 | Platform Engineering | Load test LT-0922, Sep 22 to 24, full forecast volume on the pilot channel | Test |   | Closed. 95th percentile commit 2.9 s |
| CHG-26-0388 | 2026-09-24 | Infrastructure Operations | Move orderer4 from ABQ-DC2 to new host at LCR-DR ahead of DC2 closure. New TLS certificate | Server |   | Closed. Node up, block height matches |
| CHG-26-0391 | 2026-09-28 | Infrastructure Operations | Change default CouchDB passwords, Quebrada-hosted peers (F-08) | Server |   | Closed |
| CHG-26-0395 | 2026-09-30 | Facilities | Close ABQ-DC2 | Server |   | Closed |
| CHG-26-0402 | 2026-10-08 | Platform Engineering | HighMesaMSP: second anchor peer and revocation list | Channel configuration | 20 | Closed |
| CHG-26-0405 | 2026-10-13 | Infrastructure Operations | Certificate age alert added for ordering nodes (F-09) | Monitoring |   | Closed |
| CHG-26-0412 | 2026-10-17 | Platform Engineering | Move Las Palomas peers and peer signing keys from software keystore to Quebrada HSM at RRO-1 (F-07) | Server and keys |   | Closed. Key check passed |
| CHG-26-0418 | 2026-10-19 | Infrastructure Operations | October operating system patches, Manzano-run hosts | Server |   | Closed |
| CHG-26-0421 | 2026-10-20 | Platform Engineering | Renew TLS certificates for orderer2 and orderer3. New key pairs | Certificates |   | Closed. Certificates issued, delivered to Quebrada |
| CHG-26-0427 | 2026-10-29 | Platform Engineering | CerrillosMSP: second anchor peer | Channel configuration | 21 | Closed |
| CHG-26-0433 | 2026-11-05 | Renewable Programs | Block extract from SAR peer for control PD-03 | Read only |   | Closed |
| CHG-26-0436 | 2026-11-12 | Platform Engineering | Configuration and chaincode definition exports for committee review | Read only | 21 | Closed |

**Sheet: Windows**

| Window | Date | Time (MT) | Minutes | Status |
|---|---|---|---|---|
| W-49 | 2026-12-02 | 18:00 to 21:00 | 180 | Open for approval |
| W-50 | 2026-12-09 | 18:00 to 21:00 | 180 | Open for approval |
| Freeze | 2026-12-12 | to Jan 8, 2027 |   | No changes |
| W-02 | 2027-01-13 | 18:00 to 21:00 | 180 | Open |
| W-03 | 2027-01-20 | 18:00 to 21:00 | 180 | Open |
| W-04 | 2027-01-27 | 18:00 to 21:00 | 180 | Open |
| Rules for SCL changes |   |   |   |   |
| 1. Changes to the ledger run in these windows and nowhere else. |   |   |   |   |
| 2. The freeze covers channel configuration, chaincode, node software and certificates. Only incident repair is exempt. The gateway switches may be turned on or off at any time and are not a change. |   |   |   |   |
| 3. Changes in one window run one after another. The planned minutes already include checks and a rollback reserve. |   |   |   |   |
| 4. One ticket, one subject. Revocation lists for any number of Members are one subject. A chaincode definition commit is one subject whatever it alters. Each ordering node is its own ticket. |   |   |   |   |
| 5. Company holidays: November 26 and 27, December 24 and 25, January 1. |   |   |   |   |

**Sheet: Planned minutes**

| Kind of change | Minutes | Note |
|---|---|---|
| Add an ordering node to, or remove one from, the consenter set | 75 | One node at a time |
| Replace an ordering node's TLS certificate in the consenter set and on the host | 60 | Per node |
| MSP data: revocation lists, CA certificates | 45 | Each Member signs for its own MSP |
| Channel policy, capability or batch setting | 45 | Each |
| Chaincode definition commit, package unchanged | 90 | Every endorsing Member approves first |
| Chaincode definition commit, new package | 150 | Needs a 20-working-day regression cycle finished before the window |
| Peer software, per Member | 90 |   |
| Explorer or reporting upgrade | 60 |   |

**Sheet: Requested**

| Ticket | Window | Change | Minutes | Asked for by | Status |
|---|---|---|---|---|---|
| CHG-26-0440 | W-49 | Manzano peers 2.5.9 to 2.5.12 | 90 | Infrastructure Operations | Pencilled |
| CHG-26-0441 | W-49 | Cerrillos Flats peers 2.5.9 to 2.5.12 | 90 | Infrastructure Operations | Pencilled |
| CHG-26-0446 | W-50 | BatchTimeout 2 s to 1 s | 45 | Settlement Operations (M. Hunter) | Pencilled |
| CHG-26-0447 | W-50 | Ledger Explorer 4.2 | 60 | Settlement Operations (M. Hunter) | Pencilled |

## 09\_scl\_blocks\_daily.csv

[Open the file](inputs/09_scl_blocks_daily.csv) · CSV table, 11 KB

| date\_utc | first\_block | last\_block | blocks | tx\_valid | tx\_customer\_enrollments | run\_label |
|---|---|---|---|---|---|---|
| 2026-03-02 | 24 | 3989 | 3966 | 4459 | 0 | pilot |
| 2026-03-03 | 3990 | 7947 | 3958 | 4448 | 0 | pilot |
| 2026-03-04 | 7948 | 11787 | 3840 | 4288 | 0 | pilot |
| 2026-03-05 | 11788 | 15771 | 3984 | 4433 | 0 | pilot |
| 2026-03-06 | 15772 | 19516 | 3745 | 4222 | 0 | pilot |
| 2026-03-07 | 19517 | 23222 | 3706 | 4120 | 0 | pilot |
| 2026-03-08 | 23223 | 26651 | 3429 | 3814 | 0 | pilot |
| 2026-03-09 | 26652 | 30727 | 4076 | 4605 | 0 | pilot |
| 2026-03-10 | 30728 | 34722 | 3995 | 4502 | 0 | pilot |
| 2026-03-11 | 34723 | 38678 | 3956 | 4463 | 0 | pilot |
| 2026-03-12 | 38679 | 42598 | 3920 | 4377 | 0 | pilot |
| 2026-03-13 | 42599 | 46760 | 4162 | 4720 | 0 | pilot |
| 2026-03-14 | 46761 | 50328 | 3568 | 3944 | 0 | pilot |
| 2026-03-15 | 50329 | 53860 | 3532 | 3895 | 0 | pilot |
| 2026-03-16 | 53861 | 57760 | 3900 | 4349 | 0 | pilot |
| 2026-03-17 | 57761 | 61884 | 4124 | 4648 | 0 | pilot |
| 2026-03-18 | 61885 | 65888 | 4004 | 4504 | 0 | pilot |
| 2026-03-19 | 65889 | 69765 | 3877 | 4356 | 0 | pilot |
| 2026-03-20 | 69766 | 73788 | 4023 | 4554 | 0 | pilot |
| 2026-03-21 | 73789 | 77330 | 3542 | 3997 | 0 | pilot |
| 2026-03-22 | 77331 | 80804 | 3474 | 3853 | 0 | pilot |
| 2026-03-23 | 80805 | 84839 | 4035 | 4539 | 0 | pilot |
| 2026-03-24 | 84840 | 88727 | 3888 | 4397 | 0 | pilot |
| 2026-03-25 | 88728 | 92539 | 3812 | 4305 | 0 | pilot |
| 2026-03-26 | 92540 | 96548 | 4009 | 4504 | 0 | pilot |
| 2026-03-27 | 96549 | 100497 | 3949 | 4423 | 0 | pilot |
| 2026-03-28 | 100498 | 104104 | 3607 | 3971 | 0 | pilot |
| 2026-03-29 | 104105 | 107552 | 3448 | 3822 | 0 | pilot |
| 2026-03-30 | 107553 | 111329 | 3777 | 4211 | 0 | pilot |
| 2026-03-31 | 111330 | 115195 | 3866 | 4373 | 0 | pilot |
| 2026-04-01 | 115196 | 119610 | 4415 | 5029 | 0 | pilot |
| 2026-04-02 | 119611 | 124217 | 4607 | 5300 | 0 | pilot |
| 2026-04-03 | 124218 | 128894 | 4677 | 5349 | 0 | pilot |
| 2026-04-04 | 128895 | 133040 | 4146 | 4684 | 0 | pilot |
| 2026-04-05 | 133041 | 137102 | 4062 | 4554 | 0 | pilot |
| 2026-04-06 | 137103 | 141710 | 4608 | 5259 | 0 | pilot |
| 2026-04-07 | 141711 | 146332 | 4622 | 5295 | 0 | pilot |
| 2026-04-08 | 146333 | 150774 | 4442 | 5050 | 0 | pilot |
| 2026-04-09 | 150775 | 155471 | 4697 | 5372 | 0 | pilot |
| 2026-04-10 | 155472 | 159675 | 4204 | 4787 | 0 | pilot |
| 2026-04-11 | 159676 | 163807 | 4132 | 4717 | 0 | pilot |
| 2026-04-12 | 163808 | 167799 | 3992 | 4559 | 0 | pilot |
| 2026-04-13 | 167800 | 172388 | 4589 | 5284 | 0 | pilot |
| 2026-04-14 | 172389 | 176965 | 4577 | 5280 | 0 | pilot |
| 2026-04-15 | 176966 | 181539 | 4574 | 5207 | 0 | pilot |
| 2026-04-16 | 181540 | 186209 | 4670 | 5344 | 0 | pilot |
| 2026-04-17 | 186210 | 190895 | 4686 | 5386 | 0 | pilot |
| 2026-04-18 | 190896 | 194817 | 3922 | 4425 | 0 | pilot |
| 2026-04-19 | 194818 | 198744 | 3927 | 4375 | 0 | pilot |
| 2026-04-20 | 198745 | 203074 | 4330 | 4918 | 0 | pilot |
| 2026-04-21 | 203075 | 207534 | 4460 | 5081 | 0 | pilot |
| 2026-04-22 | 207535 | 212053 | 4519 | 5167 | 0 | pilot |
| 2026-04-23 | 212054 | 216487 | 4434 | 5020 | 0 | pilot |
| 2026-04-24 | 216488 | 221094 | 4607 | 5307 | 0 | pilot |
| 2026-04-25 | 221095 | 225290 | 4196 | 4705 | 0 | pilot |
| 2026-04-26 | 225291 | 229374 | 4084 | 4634 | 0 | pilot |
| 2026-04-27 | 229375 | 234075 | 4701 | 5376 | 0 | pilot |
| 2026-04-28 | 234076 | 238381 | 4306 | 4920 | 0 | pilot |
| 2026-04-29 | 238382 | 242937 | 4556 | 5228 | 0 | pilot |

… (197 more rows in the original file)

## 10\_SCL\_Operating\_Agreement\_and\_Process\_Narratives.docx

[Open the file](inputs/10_SCL_Operating_Agreement_and_Process_Narratives.docx) · Word document, 41 KB

Operating Agreement rev. 4 (working text) and process narratives. Compiled by the Ledger Program Office for the production readiness file, October 30, 2026.

#### Part A. Operating Agreement, revision 4

Signed by all Members, effective October 1, 2026. Schedules on fees and insurance are left out of this copy.

##### 1. Members

| **Member**                          | **MSP**      | **Role on the ledger**                                 | **Ownership**                       |
|-------------------------------------|--------------|--------------------------------------------------------|-------------------------------------|
| Manzano Power & Gas                 | ManzanoMSP   | Utility, program lead. About 5,900 employees           | Investor owned                      |
| Cerrillos Flats Solar, LLC          | CerrillosMSP | Rooftop and community solar aggregator                 | Wholly owned by Manzano Power & Gas |
| Jornada Valley Electric Cooperative | JornadaMSP   | Cooperative utility                                    | Member owned                        |
| Llano Estacado Wind Partners, LP    | LlanoWindMSP | Wind generator                                         | Private partnership                 |
| Las Palomas Municipal Utility       | PalomasMSP   | City utility                                           | City of Las Palomas                 |
| Southwest Attribute Registry        | SARMSP       | Independent registrar, reviews issuance and retirement | Nonprofit                           |
| High Mesa Trust Bank                | HighMesaMSP  | Settlement bank                                        | Publicly traded                     |

##### 2. Writing to the ledger

2.1 The Members rely on four critical writes: issuing a certificate, changing its owner, writing or changing a settlement instruction, and retiring a certificate.

2.2 Each critical write must carry the endorsement of no fewer than three Members.

2.3 Any Member may be named as an endorser. All seven have installed and approved the current chaincode package.

##### 3. Governance

3.1 Channel configuration and chaincode definitions are changed only by the signatures the channel policies call for. The program lead prepares each update and keeps a ticket for it.

3.2 Each Member looks after its own certificate authority and the identities it issues.

##### 4. Running nodes

4.1 A Member may run its own nodes or appoint an operator. The program lead keeps the register of nodes, sites and key holders.

4.2 The four critical writes must carry on when any one site, or any one operator, is out of service.

##### 5. Settlement terms

5.1 Price, quantity and payee account for a trade are shared among the trading Members and the settlement bank. They must not be given to the Southwest Attribute Registry.

5.2 A Member may dispute a settlement for 18 months after the trade. The terms must stay readable for that time. They must be purged no later than 24 months after they are written.

5.3 From the production date the settlement bank pays on the instruction recorded on the ledger, with no separate confirmation.

##### 6. Customers of the solar program

6.1 The identity and details of an enrolled customer are for Manzano Power & Gas and Cerrillos Flats only.

6.2 Records are kept while the customer is enrolled. When a customer asks, the record is removed from every peer within 30 days.

##### 7. Retirement

7.1 A certificate may be retired once. A retired certificate cannot be transferred, sold or counted again.

7.2 A certificate may be active in one registry at a time. A Member that moves certificates between registries closes them in the first before opening them in the second.

#### Part B. Process narratives

##### B1. Issuance

Meter Operations signs one interval file per meter per day. At 02:00 the gateway service submits an IssueCertificates transaction for each interval block from the day before. The chaincode builds the block key from the meter number and interval start, checks that the key is empty, and writes it. The reply from at least three endorsing peers is gathered by the gateway before the transaction goes to the ordering service.

##### B2. Transfer and settlement

The seller and buyer agree terms outside the ledger. A settlement operator at either trading Member or at the bank submits RecordTerms, which writes price, quantity and payee account to the settlementTerms private collection under the trade number. TransferCertificates then reads each certificate record, checks that the seller owns it and that it has not been retired, and writes it back with the new owner. High Mesa Trust Bank reads the terms at 16:00 each business day and pays. During the pilot the bank reads the terms but makes no payment.

##### B3. Retirement

A Member retires certificates to meet a portfolio or green tariff obligation. Requests come from Settlement Operations at Manzano and from other Members' own client applications, sometimes for the same trading account. The RetireCertificate function checks that the certificate exists and has not been retired, then writes a retirement record. The certificate record itself is left as it is. Active balances are worked out as certificates issued less certificates with a retirement record.

Green tariff retirements run on the 15th of each month. The annual portfolio retirement runs in March. For compliance year 2026 it covers about 742,000 certificates of vintage 2026, and the filing is due on April 1, 2027.

##### B4. Customer solar enrollment

A customer service representative at Cerrillos Flats enrolls a customer once the consent form is signed. The EnrollCustomer function writes one record to the customerSolar private collection. The key is the letters CS, a colon and the meter number. Electric meter numbers have eight digits and start with 4. The value is a short JSON record with fields in this order: acct (billing account, ten digits starting 20), kwDc (array size to one decimal), rate (one of 1A, 1B or 1C) and zip.

Enrollment went live with real customers on May 11, 2026 because bill credits had already been promised. It is not needed for issuance. The bill credit itself is paid from the customer system.

##### B5. Gateway switches

Each process has its own switch in the gateway. Platform Engineering can turn a process on or off for all Members in a few minutes. Turning a process off stops new transactions and leaves the records in place.

#### Part C. Chaincode extracts, reccert 2.3

Shortened for this file. Error handling after each call is left out.

##### IssueCertificates

> key, \_ := stub.CreateCompositeKey("CERT", \[\]string{meterNo, intervalStart})
>
> existing, \_ := stub.GetState(key)
>
> if existing != nil {
>
> return fmt.Errorf("interval %s %s already issued", meterNo, intervalStart)
>
> }
>
> return stub.PutState(key, certJSON)

##### TransferCertificates (inner step, per certificate)

> b, \_ := stub.GetState(certKey)
>
> json.Unmarshal(b, &cert)
>
> if cert.Owner != seller { return errNotOwner }
>
> if isRetired(stub, cert.Serial) { return errRetired }
>
> cert.Owner = buyer
>
> return stub.PutState(certKey, toJSON(cert))

##### RetireCertificate and isRetired

> func isRetired(stub shim.ChaincodeStubInterface, serial string) bool {
>
> q := fmt.Sprintf(\`{"selector":{"docType":"retirement","serial":"%s"}}\`, serial)
>
> it, \_ := stub.GetQueryResult(q)
>
> defer it.Close()
>
> return it.HasNext()
>
> }
>
> func (c \*RecCert) RetireCertificate(ctx Ctx, certKey, obligation string) error {
>
> stub := ctx.GetStub()
>
> b, \_ := stub.GetState(certKey)
>
> json.Unmarshal(b, &cert)
>
> if isRetired(stub, cert.Serial) {
>
> return fmt.Errorf("certificate %s already retired", cert.Serial)
>
> }
>
> rec := Retirement{DocType: "retirement", ID: stub.GetTxID(),
>
> Serial: cert.Serial, Obligation: obligation}
>
> return stub.PutState("RET:"+rec.ID, toJSON(rec))
>
> }

##### EnrollCustomer and RemoveCustomer

> m, \_ := stub.GetTransient()
>
> key := "CS:" + string(m\["meter"\])
>
> if h, \_ := stub.GetPrivateDataHash("customerSolar", key); h != nil { return errExists }
>
> return stub.PutPrivateData("customerSolar", key, m\["record"\])
>
> // RemoveCustomer
>
> return stub.PurgePrivateData("customerSolar", "CS:"+string(m\["meter"\]))

#### Part D. Production forecast

From January 1, 2027 the program expects 85,000 valid transactions on an average day, against about 6,000 in the pilot. Most of the increase is interval issuance from meters not in the pilot. The hourly pattern stays the same. Load test LT-0922 ran the full forecast volume for three days on the current settings.

| **Transaction type**          | **Pilot, per day** | **Production, per day** |
|-------------------------------|--------------------|-------------------------|
| Issuance                      | 5,300              | 77,600                  |
| Transfer and settlement       | 620                | 6,900                   |
| Retirement                    | 3                  | 90                      |
| Customer enrollment and other | 60                 | 410                     |
| Total                         | about 6,000        | 85,000                  |

#### Part E. Cutover plan, draft 5

| **When**               | **Step**                                                                                                             |
|------------------------|----------------------------------------------------------------------------------------------------------------------|
| Tue Nov 24, 2026       | Ledger Risk Committee decides                                                                                        |
| Dec 2 and 9            | Last change windows of the year                                                                                      |
| Thu Dec 31, 17:00      | Balances of vintage 2026 and earlier exported from TrackWest and closed there (1,284,310 certificates on October 31) |
| Thu Dec 31, 20:00      | Those balances opened on SCL                                                                                         |
| Fri Jan 1, 2027, 00:05 | All four gateway switches set to production. Bank begins paying on ledger instructions                               |
| Sat Jan 2, 02:00       | First production issuance, for generation on January 1                                                               |
| From Jan 4             | Daily call for two weeks                                                                                             |

Certificates created on SCL during the pilot are test entries. They carry no entitlement, and the gateway leaves them out of every production balance.

## 11\_block\_1194410\_extract\_SAR\_peer.json

[Open the file](inputs/11_block_1194410_extract_SAR_peer.json) · JSON data, 4 KB

```
{
  "_note": "Block fetched from peer0.scl.swattributes.org (SARMSP) by the registry reviewer, 2026-11-05. Trimmed to the enrollment transactions.",
  "channel_id": "scl-main",
  "header": {
    "number": "1194410",
    "previous_hash": "FI3pxaekTRnlbNmuGlVL9nhHr7DFj24S+imsfd/KmUA=",
    "data_hash": "GKw+c0PwFokMUQ6T+TUmEWnZ4/VlQ2Qpgw+vCTT0+OQ="
  },
  "transactions": [
    {
      "tx_id": "5311ca026e974d9dcbd7e76537fbc5acf00ede592c2e78f2c3edf43f68dbb3e1",
      "timestamp": "2026-10-21T16:40:21.759960122Z",
      "creator_msp": "CerrillosMSP",
      "validation_code": "VALID",
      "endorsers": [
        "CerrillosMSP"
      ],
      "ns_rwset": [
        {
          "namespace": "reccert",
          "rwset": {
            "reads": [],
            "range_queries_info": [],
            "writes": [],
            "metadata_writes": []
          },
          "collection_hashed_rwset": [
            {
              "collection_name": "customerSolar",
              "hashed_rwset": {
                "hashed_reads": [
                  {
                    "key_hash": "0JlUzIk1N8wy1HF6st/b0WOIC4X6hX7ybn0bmL3RD2E=",
                    "version": null
                  }
                ],
                "hashed_writes": [
                  {
                    "is_delete": false,
                    "key_hash": "0JlUzIk1N8wy1HF6st/b0WOIC4X6hX7ybn0bmL3RD2E=",
                    "value_hash": "onfHKiBznCY2e9B5ugCopMEh1j5DUtX/Ys2KZYWd+ao="
                  }
                ],
                "metadata_writes": []
              },
              "pvt_rwset_hash": "PNmpYvMUJW/RHU1o5h93LwIuHOet/oj4pIR5JuUMd1E="
            }
          ]
        }
      ]
    },
    {
      "tx_id": "8a44a744928394ef5e670d5f48df0c3fa21e0d57eba030497ec8523d5e86afeb",
      "timestamp": "2026-10-21T16:40:22.764628114Z",
      "creator_msp": "CerrillosMSP",
      "validation_code": "VALID",
      "endorsers": [
        "CerrillosMSP"
      ],
      "ns_rwset": [
        {
          "namespace": "reccert",
          "rwset": {
            "reads": [],
            "range_queries_info": [],
            "writes": [],
            "metadata_writes": []
          },
          "collection_hashed_rwset": [
            {
              "collection_name": "customerSolar",
              "hashed_rwset": {
                "hashed_reads": [
                  {
                    "key_hash": "3mfGWAr25WUXjXS6Hxe0Jr3V0CcmHujg6p2+omsCWJs=",
                    "version": null
                  }
                ],
                "hashed_writes": [
                  {
                    "is_delete": false,
                    "key_hash": "3mfGWAr25WUXjXS6Hxe0Jr3V0CcmHujg6p2+omsCWJs=",
                    "value_hash": "vHfbV05RrU9G7w17WflzYlXcjLLZn1fRhK7QLLbLzz8="
                  }
                ],
                "metadata_writes": []
              },
              "pvt_rwset_hash": "WIjy0ATLEeE+aseKGn0GfmteSl//8jxxojoXSJQF+IQ="
            }
          ]
        }
      ]
    },
    {
      "tx_id": "b2b9d09254dc90f878ed29e49ad34412cd5c66ea16efc7fabae4cf56d5f4961a",
      "timestamp": "2026-10-21T16:42:53.374614683Z",
      "creator_msp": "CerrillosMSP",
      "validation_code": "VALID",
      "endorsers": [
        "CerrillosMSP"
      ],
      "ns_rwset": [
        {
          "namespace": "reccert",
          "rwset": {
            "reads": [],
            "range_queries_info": [],
            "writes": [],
            "metadata_writes": []
          },
          "collection_hashed_rwset": [
            {
              "collection_name": "customerSolar",
              "hashed_rwset": {
                "hashed_reads": [
                  {
                    "key_hash": "56wzzIpTgVYaBqsaSL865nshxF9sEzvflNz/wMCcL7g=",
                    "version": null
                  }
                ],
                "hashed_writes": [
                  {
                    "is_delete": false,
                    "key_hash": "56wzzIpTgVYaBqsaSL865nshxF9sEzvflNz/wMCcL7g=",
                    "value_hash": "H4dQa86GylQxIAJ+9S1mJmdTYF2EaOyExVFJ2iCYN3g="
                  }
                ],
                "metadata_writes": []
              },
              "pvt_rwset_hash": "zldiRodKyejb4Tk53oFSh5hjKp9o3EEPtz3pJRfPXTw="
            }
          ]
        }
      ]
    }
  ]
}
```

## 12\_RE\_TrackWest\_contract\_end.eml

[Open the file](inputs/12_RE_TrackWest_contract_end.eml) · email, 2 KB

```
From: Soo-ah Carlson <soo-ah.carlson@manzanopowergas.com>
To: Priya Ferguson <priya.ferguson@manzanopowergas.com>
Cc: Marcus Hunter <marcus.hunter@manzanopowergas.com>, Yolanda Ortiz <yolanda.ortiz@manzanopowergas.com>
Date: Fri, 13 Nov 2026 15:22:08 -0700
Subject: RE: TrackWest contract end

Priya,

TrackWest came back this afternoon. Agreement TW-2019-044 ends on December 31. They will extend once, on these terms:

- Three months, to March 31, 2027. $115,500 flat. No shorter term and no refund if we leave early.
- Written notice by 5:00 pm Mountain on Monday November 30. Their staff move to another product in December, so they won't reopen it after that.
- The extension covers accounts, transfers and retirements for vintage 2026 and earlier. They have switched off set-up for vintage 2027 and won't turn it back on.
- Without an extension, all accounts close at midnight on December 31. After that we get a data export and nothing else.

I can send the notice the same day I get a yes. It's inside your signing limit, so it doesn't need to go to procurement.

Soo-ah Carlson
Vendor Management
Manzano Power & Gas


On Thu, Nov 12, 2026 at 10:41, Marcus Hunter wrote:
> Soo-ah, Priya,
>
> I'd like to avoid paying for TrackWest if we can. We have budgeted nothing
> for it in 2027 and the desk does not want to work two systems. Everything
> in the matrix is green apart from the five ambers.
>
> Separately, I've asked Jose for the 1 second block timeout in the December 9
> window. Traders notice the wait now and it will matter more when the bank
> is paying on the ledger.
>
> Marcus Hunter
> Settlement Operations
>
>
> On Wed, Nov 11, 2026 at 16:05, Yolanda Ortiz wrote:
>> Soo-ah, please check the retirement side when you talk to them. The
>> March portfolio retirement is all vintage 2026 and the PRC filing is due
>> April 1. Green tariff retirements go on the 15th of every month.
>>
>> Solar enrollment is adding about 35 customers each weekday on SCL and
>> I'd like that to keep going through year end.
>>
>> Yolanda Ortiz
>> Renewable Programs
```
