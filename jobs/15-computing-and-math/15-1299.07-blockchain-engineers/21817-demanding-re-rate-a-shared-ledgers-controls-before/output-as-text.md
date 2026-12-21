# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SCL\_Independent\_Control\_Rating.xlsx

[Open the file](output/SCL_Independent_Control_Rating.xlsx) · Excel workbook, 52 KB

**Sheet: Summary**

| SCL independent control rating, review date November 13, 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| Second rating under MPG-STD-417 rev. 2, for the Ledger Risk Committee on November 24, 2026. Figures on this sheet are read from the other sheets. |   |   |   |   |   |
| Position of each process |   |   |   |   |   |
| Process | Score today | Position today | Score Jan 1 | Position Jan 1 | Recommendation |
| Issuance | 20 | Not permitted | 8 | Within appetite | Start January 1 for 2027 generation, if all December changes are read back as working. |
| Transfer and settlement | 20 | Not permitted | 8 | Within appetite | Start January 1 for vintage 2027 certificates, on the same condition. Older vintages stay in TrackWest. |
| Retirement | 20 | Not permitted | 20 | Not permitted | Hold. Keep in TrackWest to March 31, 2027. |
| Customer solar enrollment | 20 | Not permitted | 20 | Not permitted | Hold, and switch off now. Enroll in the customer system. |
| Control ratings, count |   |   |   |   |   |
| Rating | Owner | Nov 13 (mine) | Jan 1 (mine) |   |   |
| Effective | 39 | 20 | 37 |   |   |
| Partially effective | 5 | 4 | 4 |   |   |
| Ineffective | 0 | 20 | 3 |   |   |
| Different from owner |   | 23 |   |   |   |
| What is on each sheet |   |   |   |   |   |
| Controls | All 44 ratings, the reason, the file that shows it, and the rating on January 1. |   |   |   |   |
| Risks | All 15 risks today and on January 1. Formulas read the control ratings. |   |   |   |   |
| Processes | Position of each process, where held-back business goes, and the result if any change fails. |   |   |   |   |
| Change windows | December 2 and 9 in order with minutes, checks before and after, what is left out, and January. |   |   |   |   |
| New text | Exact settings, code and policy wording for Jose, T-01 to T-18. |   |   |   |   |
| Endorsement test | Current, rejected and proposed policies tested against section 7 and Agreement 4.2. |   |   |   |   |
| Leaver check | Every off-boarding record compared with the channel's revocation lists. |   |   |   |   |
| Retention calc | Working for blockToLive, and the effect of a 1 second timeout. |   |   |   |   |
| Certificates due | Node certificates in use that expire by the end of February 2027. |   |   |   |   |
| Assumptions and open points |   |   |   |   |   |
| 1. "January 1" ratings assume the five December changes run at the planned minutes, are read back from a fresh export, and change rule 2 is amended. Rule 4.3 allows them on that basis only. |   |   |   |   |   |
| 2. Today's date for every rating is November 13. The configuration and chaincode exports were taken November 12 and the certificate inventory November 13. |   |   |   |   |   |
| 3. High Mesa and Cerrillos Flats agree to act as endorsers. Agreement 2.3 allows any Member to be named, and both already have the package installed and approved. Their approvals are needed before December 2. |   |   |   |   |   |
| 4. blockToLive can be changed in place. CHG-26-0379 records that it was, in September. From my knowledge of Fabric, standard 2.5 releases can refuse a definition that changes blockToLive on an existing collection. Rehearse it on a test network by December 1. If it is refused, commit the endorsement … |   |   |   |   |   |
| 5. Sequence 19 removed orderer4 from the voting list. This is inferred from the element version numbers and the four-entry list. The block for sequence 19 will show who signed it. |   |   |   |   |   |
| 6. Signed meter files for 2027 can be held and issued later if the start slips. The process file does not say so directly. |   |   |   |   |   |
| 7. TrackWest's offer lists accounts, transfers and retirements, not new certificates for late December 2026 generation. Soo-ah should get that confirmed with the notice (T-17). |   |   |   |   |   |
| 8. A leaver's certificate is counted as usable if it is in date and not on the channel's list. Whether each person still holds the key is not known. |   |   |   |   |   |
| 9. The gateway switches stop a process for every Member, as Part B5 says. A Member client connecting around the gateway was not tested. |   |   |   |   |   |
| 10. File 11 can be turned back into real customer meter numbers. Treat it as customer information and leave it out of the committee pack (rule 8.2). No meter number is recorded in this workbook or the memo. |   |   |   |   |   |
| 11. Caldera Ridge's report is used only for what it saw in August. Three findings have moved since: F-01 is closed, F-07's fix created the Quebrada problem, and F-03's recommendation should be declined. |   |   |   |   |   |
| Files, by number used in this workbook |   |   |   |   |   |
| 01 Control matrix v3.2    02 MPG-STD-417    03 Caldera Ridge report    04 Channel configuration, sequence 21    05 Chaincode definition    06 Certificate inventory |   |   |   |   |   |
| 07 Node, key and off-boarding register    08 Change log and calendar    09 Daily blocks    10 Operating Agreement and process file    11 Block 1194410 extract    12 TrackWest email |   |   |   |   |   |

**Sheet: Controls**

| Control ratings |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Basis: Confirmed = the files support the owner. Carried = the files neither support nor contradict the owner (rule 3.3). Changed = my rating differs. File numbers are listed on the Summary sheet. |   |   |   |   |   |   |   |   |   |   |   |
| ID | Process | Control | Key | Relies on | Owner rating | My rating Nov 13 | Basis | Reason | File that shows it | Rating Jan 1 | What gets it there, or why not |
| GV-01 | All | Operating Agreement in force | N |   | Effective | Effective | Confirmed | The working text of revision 4 says all Members signed, effective October 1. | 10 Part A | Effective | No change. |
| GV-02 | All | Channel configuration changes need wide approval | Y | ID-03 | Effective | Ineffective | Changed | Capped by ID-03 (rule 4.1). mpg.admin.03, whose contract ended September 18, can still sign as a Manzano administrator. The policy itself meets rule 7.4, but the owner's "4 independent organizations" is wrong. Manzano holds the administrator keys for two Members and Quebrada for two, so the easiest … | 04 Application/Admins; 06; 07 HSM partitions, Administrators | Effective | Rises with ID-03 after the December 9 revocation update. |
| GV-03 | All | Chaincode definition changes need wide approval | Y |   | Effective | Effective | Confirmed | MAJORITY Endorsement is in the channel (element version 1, sequence 16). This policy counts peer keys. Quebrada holds three Members' peer keys and needs a fourth from someone else, so the easiest combination is two parties. | 04 Application/LifecycleEndorsement; 07 | Effective | No change. |
| GV-04 | All | Every configuration update has an approved change ticket | Y |   | Effective | Ineffective | Changed | Seven updates took the channel from sequence 14 to 21. The log has tickets for six. Sequence 19 has none. The ordering-node list was at version 2 in August and is at 5 now; tickets explain two of those three changes. orderer4 is no longer on the list, so I infer that sequence 19 removed it. An … | 08 Change log; 04 ConsensusType; 03 Appendix A | Partially effective | Stand-in (rule 4.2): every configuration sequence is matched to a ticket from a fresh export at the close of each window, starting December 2 (New text T-13). It cannot be rated higher on January 1. |
| GV-05 | All | Node operator oversight | N |   | Effective | Effective | Carried | The report was not in the file. It was received September 14, before Quebrada took over Las Palomas's keys on October 17, so it does not cover that change. | 07; 08 CHG-26-0412 | Effective | Carried. |
| ID-01 | All | Identities issued only on approval | N |   | Effective | Effective | Carried | The sample was not supplied. Nothing in the inventory contradicts it. | 06 | Effective | Carried. |
| ID-02 | All | Roles enforced by certificate type | N |   | Effective | Effective | Confirmed | Node OUs are on for all seven Members and both ordering organizations. | 04 fabric\_node\_ous | Effective | No change. |
| ID-03 | All | Leavers lose ledger access | Y |   | Effective | Ineffective | Changed | Revoking at the CA does not shut anyone out. The channel refuses a certificate only when it is on the revocation list in the channel configuration. Manzano's list is dated July 21; Jornada Valley, Llano Estacado and Las Palomas have none. Seven leavers hold certificates the ledger would still … | 04 revocation\_list; 06; 07 Off-boarding. Listed in Leaver check | Effective | Revocation lists on December 9 for four Members, read back. Also needs change rule 2 amended (New text T-09), because a leaver during the freeze could not otherwise be shut out until January 13. Without that amendment I would rate it Partially effective. |
| ID-04 | All | Node certificates renewed in time | Y |   | Effective | Ineffective | Changed | The owner checked the newest certificate issued, not the one in use. The channel still lists the old TLS certificates for orderer2 and orderer3. They expire December 29 at 10:12 and 10:13 am Mountain, inside the freeze. The replacements issued October 20 were delivered but never put in service. The … | 04 ConsensusType/consenters; 06; 08 CHG-26-0421 | Effective | Both replaced December 9. Every node certificate in use would then have 46 days or more left on January 1. The next batch is due in service from January 17 (see Certificates due). |
| ID-05 | All | Administrator certificates recertified | N | ID-03 | Effective | Ineffective | Changed | Capped by ID-03. mpg.admin.03 is off the recertified list but can still act as an administrator. | 06; 07 Administrators; 04 ManzanoMSP revocation\_list | Effective | Rises with ID-03. |
| ID-06 | All | Role attribute checked in chaincode | N |   | Effective | Effective | Carried | The code extracts leave this check out. The owner tested six roles; the inventory has eleven. Test the other five. | 06 attributes; 10 Part C | Effective | Carried. |
| EN-01 | Issuance | Issuance needs three Members | Y | CU-02 | Effective | Ineffective | Changed | Three of five are needed, and since October 17 Quebrada has held the peer keys of three of the five (Jornada Valley, Llano Estacado, Las Palomas). One party can issue. Also capped by CU-02. | 05 signature\_policy; 07 HSM partitions; 08 CHG-26-0412 | Effective | New endorsement policy, December 2 (New text T-01). |
| EN-02 | Transfer and settlement | Transfer needs three Members | Y | CU-02 | Effective | Ineffective | Changed | Transfers use the same 3-of-5 policy as EN-01. Quebrada holds three of the five keys and can approve alone. Also capped by CU-02. | 05 signature\_policy; 07 HSM partitions | Effective | New endorsement policy, December 2 (T-01). |
| EN-03 | Transfer and settlement | Settlement instruction needs three Members | Y | ID-03 | Effective | Ineffective | Changed | The 3-of-5 rule does not apply here. The settlementTerms collection has its own endorsement policy: one of Manzano or High Mesa. That policy governs writes to the collection. Block 1194410 shows the same thing on the customer collection: transactions marked VALID with one endorser. Also capped by … | 05 settlementTerms/endorsement\_policy; 11 | Effective | New collection policy, December 2 (T-02), and ID-03 by December 9. |
| EN-04 | Retirement | Retirement needs three Members | Y | CU-02 | Effective | Ineffective | Changed | Retirements use the same 3-of-5 policy as EN-01. Quebrada holds three of the five keys and can approve alone. Also capped by CU-02. | 05 signature\_policy; 07 HSM partitions | Effective | New endorsement policy, December 2 (T-01). Retirement still stays off because of TX-05. |
| EN-05 | All | Submission rights set correctly | N |   | Partially effective | Effective | Changed (up) | The control asks that each Member can submit its own transactions. ANY Writers does exactly that. Finding F-03 reads submission as approval. A transaction carries one submitter's signature, so MAJORITY would reject every transaction. Do not adopt it. | 04 Application/Writers; 03 F-03, T-03 | Effective | No change. Reply to F-03 at New text T-15. |
| EN-06 | Issuance, Transfer and settlement, Retirement | Endorsement survives loss of an operator | Y |   | Effective | Ineffective | Changed | If Quebrada is down, three of the five endorsers are down. Two are left and three are needed. Issuing, moving and retiring certificates all stop. | 05; 07 Nodes | Effective | New policies leave at least three endorsers if any one operator or site is lost (see Endorsement test). |
| CU-01 | All | Signing keys held in hardware | N |   | Effective | Partially effective | Changed | All keys now in use are in hardware. But the certificates for Las Palomas's two old software keys were revoked only at the CA. Las Palomas has no revocation list in the channel, so a copy of those keys could still endorse. Alone that is one of three endorsements. | 06 (PalomasMSP, superseded); 04 PalomasMSP revocation\_list; 03 F-07 | Effective | Old certificates go on Las Palomas's list December 9. |
| CU-02 | Issuance, Transfer and settlement, Retirement | No operator can endorse alone | Y |   | Effective | Ineffective | Changed | The review was June 24. On October 17 Las Palomas's peer keys moved to a Quebrada partition. Quebrada now holds three of five and needs three. | 07 HSM partitions (QDI-NSH-07/p2, p3, 08/p1, p5); 08 CHG-26-0412 | Effective | New policies name only two Quebrada-held Members (T-01, T-02). |
| CU-03 | All | Two-person key ceremonies | N |   | Effective | Effective | Carried | Ceremony records not supplied. | None supplied | Effective | Carried. |
| CU-04 | All | HSM backup and restore | N |   | Effective | Effective | Carried | Restore record not supplied. | None supplied | Effective | Carried. |
| OS-01 | All | Ordering survives two node failures | Y | ID-04 | Effective | Ineffective | Changed | There are four voting ordering nodes, not five. orderer4 runs at Las Cruces but was never put back on the list. Four nodes need three to agree, so only one can be lost. The July 14 drill was on the old set. Also capped by ID-04. | 04 consenters (four entries); 07 Nodes; 08 CHG-26-0388 | Effective | orderer4 added December 2; ID-04 fixed December 9. Repeat the two-node drill in January. |
| OS-02 | All | Ordering survives loss of a site | Y |   | Effective | Ineffective | Changed | The four voting nodes sit two at ABQ-DC1 and two at RRO-1. Losing either site leaves two, and three are needed. | 04 consenters; 07 Nodes | Effective | orderer4 at Las Cruces makes the split 2-2-1. |
| OS-03 | All | Ordering nodes cannot forge transactions | N |   | Effective | Effective | Confirmed | Peers check endorsements at validation, and an under-endorsed transaction was refused in test T-03. F-05 is about delay, which this control allows for. | 03 F-05, T-03; 05 | Effective | No change. |
| OS-04 | All | Ordering nodes authenticate each other | N | ID-04 | Effective | Ineffective | Changed | Capped by ID-04 (rule 4.1). The check itself works: the unlisted-certificate test was refused, and the four listed certificates are in date until December 29. | 04 consenters; 06; 03 T-04 | Effective | Rises with ID-04. |
| OS-05 | All | Batch settings reviewed | N |   | Effective | Effective | Confirmed | Timeout is 2 s in the channel. The full-volume test gave 2.9 s at the 95th percentile. The next review must include blockToLive (T-14). | 04 BatchTimeout; 08 CHG-26-0383 | Effective | No change. |
| PD-01 | Transfer and settlement | Settlement terms limited to the parties entitled | N | ID-03 | Effective | Ineffective | Changed | Membership is right and SAR is out. But it is capped by ID-03: leavers mpg.settle.05 and lew.trade.03 can still read settlement terms. | 05 member\_orgs\_policy; 06; 07 | Effective | Rises with ID-03. |
| PD-02 | Transfer and settlement | Settlement terms kept 18 months, gone by 24 | Y |   | Effective | Ineffective | Changed | blockToLive counts blocks, and the owner used the pilot block rate. At the production volume in the load test the ledger makes about 27,110 blocks a day. 3,300,000 blocks is then 122 days, about four months. The dispute period is 18. | 05 block\_to\_live; 09 September 22 to 24; 10 Part A 5.2 | Effective | blockToLive 17,300,000, December 2 (T-03). Batch timeout must stay at 2 s. |
| PD-03 | Customer solar enrollment | Customer details not disclosed to other Members | Y |   | Effective | Ineffective | Changed | The hash is of the meter number with nothing secret added, and there are only ten million possible meter numbers. I tested all three key hashes in the block extract. All three gave up their meter number in under four seconds on one processor. Every Member and SAR holds these blocks. | 11; 10 Part B4 and EnrollCustomer | Ineffective | Needs new code (T-08) and 20 working days of regression. Earliest window is January. Hashes already in blocks cannot be removed. |
| PD-04 | Customer solar enrollment | Customer records deleted on request | Y |   | Effective | Ineffective | Changed | PurgePrivateData works only when the channel's Application capability is V2\_5. It is V2\_0. The peer software is new enough; the channel setting is not. | 04 Application/Capabilities; 10 RemoveCustomer | Ineffective | Capability change (45 min, T-07) does not fit in December. First window is January 13. |
| PD-05 | All | Peer database backups encrypted | N |   | Effective | Effective | Carried | The owner sighted settings for Manzano-run peers only, which are four of thirteen. Ask the other operators for theirs. | 07 Nodes | Effective | Carried. |
| PD-06 | Customer solar enrollment | Customer consent recorded | N |   | Effective | Effective | Carried | Sample not supplied. | None supplied | Effective | Carried. |
| TX-01 | Issuance | Meter readings signed at source | N |   | Effective | Effective | Carried | Test record not supplied. | None supplied | Effective | Carried. |
| TX-02 | Issuance | Issued volume agrees to metered volume | Y |   | Partially effective | Partially effective | Carried | Daily results not supplied. The owner's four late differences are known and listed. | None supplied | Partially effective | Carried. |
| TX-03 | Issuance | One certificate block per meter interval | Y |   | Effective | Effective | Confirmed | The code reads the meter-interval key and then writes the same key, so two at once collide and one is rejected. | 10 IssueCertificates | Effective | No change. |
| TX-04 | Transfer and settlement | Same certificate cannot be transferred twice | Y | EN-02 | Effective | Ineffective | Changed | Capped by EN-02 (rule 4.1). The transfer code itself is sound: it reads and rewrites the same certificate record and checks the owner. | 10 TransferCertificates; 05 | Effective | Rises with EN-02. |
| TX-05 | Retirement | Same certificate cannot be retired twice | Y |   | Effective | Ineffective | Changed | The owner tested one retirement after another, not two at once. The check is a database search, which Fabric does not repeat when it validates. Each retirement is written under its own transaction ID, so two at once touch different keys and both pass. Requests for one account can come from two … | 10 Part B3, RetireCertificate, isRetired | Ineffective | Needs new code (T-06) and 20 working days of regression. A single-queue stand-in would lift it only to Partially effective, and R-05 would still be 15. |
| TX-06 | Issuance | Monthly supply statement | N | TX-03 | Effective | Effective | Carried | Statements not supplied. The October statement is cited, but the test date is October 23, before the month closed. | 01 row TX-06 | Effective | Carried. |
| OP-01 | All | Monitoring and alerting | N |   | Effective | Effective | Carried | Alert record not supplied. Confirm that the certificate alert reads the certificate in use, not the newest one issued, and add an alert for a node missing from the voting list. | 08 CHG-26-0405 | Effective | Carried. |
| OP-02 | All | Incident runbook exercised | N |   | Effective | Effective | Carried | Exercise record not supplied. | None supplied | Effective | Carried. |
| OP-03 | All | Peer rebuild from snapshot | Y |   | Effective | Effective | Carried | The log shows the drill took place. The time was not supplied. Repeat it once the ledger has run at production volume. | 08 CHG-26-0355 | Effective | Carried. |
| OP-04 | Issuance, Transfer and settlement, Retirement | Two peers per Member | Y |   | Partially effective | Partially effective | Confirmed | SAR runs one peer. No single Member is needed under the new policies. | 07 Nodes | Partially effective | SAR budget is 2027. |
| OP-05 | All | Patching inside 60 days | Y |   | Partially effective | Partially effective | Confirmed | All 18 nodes are on 2.5.9. Operating-system patching is logged for August and October on Manzano-run hosts. | 07 Nodes; 08 | Partially effective | Peer upgrades move to January. Patching two Members of seven in December would not change the rating. |
| OP-06 | All | Operations endpoints closed to the network | Y |   | Partially effective | Effective | Changed (up) | F-01 was closed September 4 on all peers and ordering nodes, and Caldera Ridge's retest passed September 11. Three hosts came into service after that: orderer4 and Las Palomas's two peers. Check them. A lower rating would not change any decision. | 08 CHG-26-0374; 07 Nodes | Effective | No change. |

**Sheet: Risks**

| Risk scores |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Residual likelihood = inherent likelihood less 3, 1 or 0 for the lowest-rated key control, never below 1. Score = residual likelihood x impact. Inherent values are the committee's from June 2026. All scores are formulas. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ID | Process | Risk | Inh. L | Inh. I | Inh. score | Key 1 | Key 2 | Key 3 | Lowest key, today | Credit | Resid. L | Score today | Position today | Lowest key, Jan 1 | Credit |
| R-01 | Issuance | One party issues certificates that no generation stands behind. | 4 | 5 | 20 | EN-01 | CU-02 |   | Ineffective | 0 | 4 | 20 | Not permitted | Effective | 3 |
| R-02 | Issuance | The same metered output is certificated twice. | 3 | 4 | 12 | TX-02 | TX-03 |   | Partially effective | 1 | 2 | 8 | Within appetite | Partially effective | 1 |
| R-03 | Transfer and settlement | Certificates are moved out of an owner's account without authority. | 3 | 5 | 15 | EN-02 | TX-04 | CU-02 | Ineffective | 0 | 3 | 15 | Not permitted | Effective | 3 |
| R-04 | Transfer and settlement | Payee, price or quantity is changed by one party and the bank pays on it. | 4 | 5 | 20 | EN-03 | ID-03 |   | Ineffective | 0 | 4 | 20 | Not permitted | Effective | 3 |
| R-05 | Retirement | The same certificate is retired twice and counted against two obligations. | 4 | 5 | 20 | TX-05 | EN-04 |   | Ineffective | 0 | 4 | 20 | Not permitted | Ineffective | 0 |
| R-06 | Customer solar enrollment | Customer identities or details are disclosed to other Members. | 5 | 4 | 20 | PD-03 |   |   | Ineffective | 0 | 5 | 20 | Not permitted | Ineffective | 0 |
| R-07 | Customer solar enrollment | A customer's deletion request cannot be carried out. | 3 | 4 | 12 | PD-04 |   |   | Ineffective | 0 | 3 | 12 | Exception needed | Ineffective | 0 |
| R-08 | Transfer and settlement | Settlement terms are gone before a dispute can be settled. | 4 | 4 | 16 | PD-02 |   |   | Ineffective | 0 | 4 | 16 | Not permitted | Effective | 3 |
| R-09 | All | The ordering service halts and nothing can be committed. | 3 | 5 | 15 | OS-01 | OS-02 | ID-04 | Ineffective | 0 | 3 | 15 | Not permitted | Effective | 3 |
| R-10 | All | A former employee or contractor transacts on the ledger. | 3 | 5 | 15 | ID-03 |   |   | Ineffective | 0 | 3 | 15 | Not permitted | Effective | 3 |
| R-11 | All | The channel rules are changed without proper approval. | 2 | 5 | 10 | GV-02 | GV-03 | GV-04 | Ineffective | 0 | 2 | 10 | Exception needed | Partially effective | 1 |
| R-12 | Issuance, Transfer and settlement, Retirement | Endorsement is unavailable and business stops. | 3 | 4 | 12 | EN-06 | OP-04 |   | Ineffective | 0 | 3 | 12 | Exception needed | Partially effective | 1 |
| R-13 | All | A known software vulnerability is exploited. | 3 | 4 | 12 | OP-05 |   |   | Partially effective | 1 | 2 | 8 | Within appetite | Partially effective | 1 |
| R-14 | All | An operations endpoint is used to disrupt nodes. | 3 | 3 | 9 | OP-06 |   |   | Effective | 3 | 1 | 3 | Within appetite | Effective | 3 |
| R-15 | All | Ledger data cannot be recovered after a failure. | 2 | 5 | 10 | OP-03 |   |   | Effective | 3 | 1 | 5 | Within appetite | Effective | 3 |

… (more columns in the original file)

**Sheet: Processes**

| Position of each process |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| The position is the highest score among the risks listed against the process and those listed against "All" (rule 6.1). 8 or less: may run. 9 to 14: the Chief Risk Officer may allow it for up to 90 days. 15 or more: not permitted, no exception. |   |   |   |   |   |   |
| Process | Score today | Position today | Score Jan 1 | Position Jan 1 | What decides it | Where the business is done from January 1 |
| Issuance | 20 | Not permitted | 8 | Within appetite | Today R-01: Quebrada can issue alone. January 1: R-02, R-12 and R-13 at 8. | SCL, for generation from January 1, 2027. TrackWest has closed set-up for vintage 2027. |
| Transfer and settlement | 20 | Not permitted | 8 | Within appetite | Today R-04: one Member can change a payment. January 1: R-12 and R-13 at 8. | Vintage 2027 on SCL, with the bank paying on ledger instructions. Vintage 2026 and earlier in TrackWest under the extension, paid as they are now. |
| Retirement | 20 | Not permitted | 20 | Not permitted | R-05 at 20 on both dates. Two retirements at once both pass. | TrackWest to March 31, 2027: green tariff on the 15th of each month and the March portfolio retirement of about 742,000 certificates. The March run has to finish before the extension ends March 31. Vintage 2027 is not retired anywhere until new code is in. |
| Customer solar enrollment | 20 | Not permitted | 20 | Not permitted | R-06 at 20 on both dates. Customer meter numbers can be recovered from the shared ledger. | The customer system, where consents are held and bill credits are already paid. Enrollment is not needed for issuance. |
| If a change does not happen: score on January 1 with everything else done |   |   |   |   |   |   |
| What is missing | Issuance | Position | Transfer and settlement | Position | Risks that move | What we do on January 1 |
| orderer4 not added | 15 | Not permitted | 15 | Not permitted | R-09 at 15 | Neither process starts. Older vintages run in TrackWest. Signed 2027 meter files are held and issued once the change is in. |
| Either ordering certificate not replaced | 15 | Not permitted | 15 | Not permitted | R-09 at 15 | Neither process starts. Older vintages run in TrackWest. Signed 2027 meter files are held and issued once the change is in. If orderer4 is in, ordering continues after December 29 with nothing to spare. If it is not, ordering stops. |
| Revocation lists not updated | 15 | Not permitted | 20 | Not permitted | R-10 at 15, R-04 at 20, R-11 at 10 | Neither process starts. Older vintages run in TrackWest. Signed 2027 meter files are held and issued once the change is in. |
| Chaincode definition not committed | 20 | Not permitted | 20 | Not permitted | R-01 and R-04 at 20, R-08 at 16, R-03 at 15, R-12 at 12 | Neither process starts. Older vintages run in TrackWest. Signed 2027 meter files are held and issued once the change is in. |
| Only the blockToLive part fails | 8 | Within appetite | 16 | Not permitted | R-08 at 16 | Issuance starts. Transfer and settlement waits. |
| Change rule 2 not amended | 10 | Exception needed | 15 | Not permitted | R-10 at 10, R-04 at 15 | Issuance only with a Chief Risk Officer exception. Transfer and settlement waits. |
| Ticket reconciliation not running | 10 | Exception needed | 10 | Exception needed | R-11 at 10 | Both need a Chief Risk Officer exception, for up to 90 days. |

**Sheet: Change windows**

| December change windows |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Two windows of 180 minutes. The five changes need 330 of the 360 minutes. Each line needs its own ticket. Minutes are the planned minutes in the change calendar and already include checks and rollback. |   |   |   |   |   |   |   |
| Window | Order | Time (MT) | Change | Minutes | New text | Read back from a fresh export | Why here |
| W-49<br>Wed Dec 2 | 1 | 18:00 to 19:15 | Add orderer4 (Las Cruces) to the voting list | 75 | T-04 | Five consenters in the list, orderer4 with serial 6d6addcc.... A leader is elected and all five nodes are active. | First, while all four current nodes are healthy. It gives a spare node for the certificate swaps on December 9, and if that window is lost, ordering still survives December 29. |
| W-49<br>Wed Dec 2 | 2 | 19:15 to 20:45 | Commit reccert definition sequence 8, package unchanged: two endorsement policies and blockToLive | 90 | T-01, T-02, T-03 | querycommitted shows sequence 8 and the exact values. Test: Quebrada's three peers alone are refused, and one Manzano endorsement on settlement terms is refused. | One commit fixes EN-01 to EN-04, EN-06, CU-02 and PD-02. It takes Las Palomas out as an endorser, so its old software keys stop counting a week before they are revoked. |
| W-50<br>Wed Dec 9 | 1 | 18:00 to 19:00 | Replace orderer2 TLS certificate in the voting list and on the host | 60 | T-05 | Listed serial is 22622ca9..., valid to October 20, 2027. orderer2 rejoins before orderer3 is touched. | Certificates go before revocations because they have a hard stop on December 29 and no later window. |
| W-50<br>Wed Dec 9 | 2 | 19:00 to 20:00 | Replace orderer3 TLS certificate in the voting list and on the host | 60 | T-05 | Listed serial is 2184886f..., valid to October 20, 2027. All five nodes active. | One node at a time, so four of five stay up. |
| W-50<br>Wed Dec 9 | 3 | 20:00 to 20:45 | Revocation lists for Manzano, Jornada Valley, Llano Estacado and Las Palomas | 45 | T-12 | Each listed serial is in the channel configuration. A test submission with mpg.ops.04's second certificate is refused. | December 9 and not December 2 so that mpg.ops.13, who leaves December 4, is included. |
| Total |   |   | W-49 used, of 180 | 165 |   | 15 minutes spare |   |
|   |   |   | W-50 used, of 180 | 165 |   | 15 minutes spare |   |
|   |   |   | Both, of 360 | 330 |   | Neither window has room for another item: the shortest is 45 minutes. |   |
| Before and after the windows |   |   |   |   |   |   |   |
| By |   | Who | Step |   |   |   |   |
| Now |   | Platform Engineering | Turn off scl.process.custsolar.enabled. The switch is not a change and needs no window. |   |   |   |   |
| Now |   | Identity Services | Revoke mpg.ops.04 at the CA by name, which takes in the second certificate. Today it is still marked good. |   |   |   |   |
| Nov 24 |   | Vendor Management | Send the TrackWest notice (T-17) the day the committee agrees. The offer closes 5:00 pm Mountain, Monday, November 30. November 26 and 27 are holidays. |   |   |   |   |
| Nov 25 |   | Change Management | Publish the amended change rules (T-09). If agreed, use them at once for the leavers already revoked at the CA, without waiting for December 9. |   |   |   |   |
| Dec 1 |   | Application Development | Rehearse definition sequence 8 on a test network, above all the blockToLive change (Summary, point 4). |   |   |   |   |
| Dec 1 |   | All seven Members | Approve definition sequence 8. High Mesa and Cerrillos Flats confirm they will endorse, and the gateway is set to collect endorsements from the new list. |   |   |   |   |
| Dec 1 |   | Platform Engineering | Pull the block for sequence 19. Record what it changed and who signed. Raise a late ticket marked as raised after the event. |   |   |   |   |
| Dec 2 and 9 |   | Change Management | At the close of each window, match every configuration sequence to a ticket from a fresh export (T-13). |   |   |   |   |
| Dec 10 |   | Platform Engineering | Export the configuration, chaincode definition and certificate inventory. Give them to the independent reviewer. |   |   |   |   |
| Dec 11 |   | Independent reviewer, then Chief Risk Officer | Rate again from those exports. Confirm or stop the January 1 start, process by process. The freeze starts December 12. |   |   |   |   |
| Left out of December |   |   |   |   |   |   |   |
| Ticket |   | Asked for by | Change | Minutes |   | Why not December |   |
| CHG-26-0440 |   | Infrastructure Operations | Manzano peers 2.5.9 to 2.5.12 | 90 |   | No room. OP-05 stays Partially effective either way, so no score moves. |   |
| CHG-26-0441 |   | Infrastructure Operations | Cerrillos Flats peers 2.5.9 to 2.5.12 | 90 |   | Same as above. |   |
| CHG-26-0446 |   | Settlement Operations | BatchTimeout 2 s to 1 s | 45 |   | Decline. It would raise blocks to roughly 40,600 a day, and terms would be purged after about 14 months, inside the 18-month dispute period. Commit time was 2.9 s at full volume. |   |
| CHG-26-0447 |   | Settlement Operations | Ledger Explorer 4.2 | 60 |   | No room. No risk depends on it. |   |
| To be raised |   | This review | Application capability V2\_0 to V2\_5 | 45 |   | Needed only for customer deletion, and enrollment is held. January. |   |
| To be raised |   | This review | reccert 2.4, new package (T-06, T-08) | 150 |   | Needs 20 working days of regression first. For December 9 that had to start November 9. |   |
| Caldera F-03 |   | Caldera Ridge | Writers policy ANY to MAJORITY | 45 |   | Decline. It would stop every transaction (T-15). |   |
| January, proposed |   |   |   |   |   |   |   |
| Window |   | Minutes | What |   |   |   |   |
| W-02, Jan 13 |   | 45 plus renewals | Node certificates first: 29 in use expire February 16 to 24 and the first must be in service by January 17. The calendar gives no minutes for renewing peer certificates, so Platform Engineering must size this. Then capability V2\_5 (45). |   |   |   |   |
| W-03, Jan 20 |   | 150 | reccert 2.4 with the retirement fix. Regression must start by December 18. Re-rate R-05 from a fresh export before retirement is switched on. |   |   |   |   |
| W-04, Jan 27 |   | 180 | Manzano and Cerrillos Flats peers to 2.5.12 (90 each). If reccert 2.4 slips, it takes this window; regression must then start by December 29. |   |   |   |   |

**Sheet: New text**

| Exact settings, code and wording |   |   |   |   |
|---|---|---|---|---|
| For Jose to draft from. Paste values as written. Full certificate serials are given; take the certificate files themselves from the issuing CA. |   |   |   |   |
| Ref. | What | Now | New value or text | When |
| T-01 | reccert chaincode endorsement policy (definition sequence 8, version 2.3, same package ID) | Three of five: Manzano, Jornada, Llano Estacado, Las Palomas, SAR | OutOf(3, 'ManzanoMSP.peer', 'CerrillosMSP.peer', 'SARMSP.peer', 'HighMesaMSP.peer', 'JornadaMSP.peer', 'LlanoWindMSP.peer') | W-49, Dec 2 |
| T-02 | settlementTerms collection endorsement policy | OR of Manzano, High Mesa (one signature) | OutOf(3, 'ManzanoMSP.peer', 'CerrillosMSP.peer', 'HighMesaMSP.peer', 'JornadaMSP.peer', 'LlanoWindMSP.peer')<br>SAR must not be added: Agreement 5.1 bars it from settlement terms. | W-49, Dec 2, same commit |
| T-03 | settlementTerms blockToLive | 3300000 | 17300000<br>About 638 days (21 months) at 27,110 blocks a day. | W-49, Dec 2, same commit |
| T-01 to T-03 as one file | Collections file for the commit. customerSolar and auditNotes are unchanged but must be included. | Sequence 7 | \[<br>{"name":"settlementTerms",<br>"policy":"OR('ManzanoMSP.member','CerrillosMSP.member','JornadaMSP.member','LlanoWindMSP.member','PalomasMSP.member','HighMesaMSP.member')",<br>"requiredPeerCount":1, "maxPeerCount":3, "blockToLive":17300000,<br>"memberOnlyRead":true, … | W-49, Dec 2 |
| T-04 | Voting list (ConsensusType consenters): add a fifth entry | Four entries: orderer0 to orderer3 | host: orderer4.scl.manzanopowergas.com<br>port: 7050<br>client\_tls\_cert and server\_tls\_cert: the TLS certificate with serial<br>6d6addccddbc53e747714241c27a017379caff1b<br>(issued September 22, 2026, valid to September 22, 2027) | W-49, Dec 2 |
| T-05 | Voting list: replace the certificates for orderer2 and orderer3 (client and server entries) | orderer2: 37fdab31be624fd609c51e039fe93750ae136d74<br>orderer3: 51b772d2f944bff4248836f6a2fad73f52037973<br>Both expire December 29, 2026 | orderer2: 22622ca934cb8eae547dfb2437ff47abfb7785bd<br>orderer3: 2184886f1c91b6e86187c36199e631f91ae971a2<br>(both issued October 20, 2026, valid to October 20, 2027; install the matching new keys on each host) | W-50, Dec 9 |
| T-06 | RetireCertificate and isRetired, reccert 2.4 | Database search, then a record under RET: plus the transaction ID | func retKey(stub shim.ChaincodeStubInterface, serial string) (string, error) {<br>return stub.CreateCompositeKey("RETIRE", \[\]string{serial})<br>}<br>func isRetired(stub shim.ChaincodeStubInterface, serial string) (bool, error) {<br>k, err := retKey(stub, serial)<br>if err != nil { return false, err … | Regression from Dec 18 at the latest for Jan 20 |
| T-07 | Application capability | V2\_0 | Application / Capabilities: V2\_5<br>Leave Channel and Orderer capabilities at V2\_0. All 13 peers are on 2.5.9, so all can read V2\_5. | W-02, Jan 13 |
| T-08 | EnrollCustomer and RemoveCustomer, reccert 2.4 | Key is CS: plus the meter number. Nothing secret in key or record. | key := "CS:" + string(m\["ref"\])<br>// ref is computed by the Cerrillos Flats client, never on the ledger:<br>//   hex( HMAC-SHA256( K, meter number ) )<br>// K is a random 256-bit key held only by Manzano and Cerrillos Flats in their HSMs.<br>// The record gets one more field: "salt", 32 random … | Not before January. Enrollment should return only after the decision on hashes already shared. |
| T-09 | Rules for SCL changes, rules 1 and 2 | 1. Changes to the ledger run in these windows and nowhere else.<br>2. The freeze covers channel configuration, chaincode, node software and certificates. Only incident repair is exempt. The gateway switches may be turned on or off at any time and are not a change. | 1. Changes to the ledger run in these windows and nowhere else, except as rule 2 allows.<br>2. The freeze covers channel configuration, chaincode, node software and certificates. Two things are exempt: incident repair, and adding revoked certificates to a Member's revocation list in the channel … | Decision on Nov 24 |
| T-10 | Off-boarding procedure, when a record may be closed | Closed when the CA revocation is complete | An off-boarding record is closed only when all three are attached:<br>(a) the CA record showing every certificate for that identity revoked. Revoke by name, not by serial number;<br>(b) the channel configuration export showing each of those serial numbers on the Member's revocation list, unless the … | Before Dec 2 |
| T-11 | Key custody (add to the key register procedure) | No rule. CU-02 is reviewed when someone asks | Before a Member's peer or administrator keys move to a different operator or partition officer, Platform Engineering works out section 7 of MPG-STD-417 again for every endorsement policy, every collection policy, the lifecycle policy and the Admins policy, using the new key holder. The move is … | Before Dec 2 |
| T-12 | Serials for the revocation lists. Each list replaces the one before, so keep earlier entries. | Manzano: list of July 21. Jornada, Llano Estacado, Las Palomas: none | ManzanoMSP, add to the five on the July 21 list:<br>5b27af904feb3ae3a3334ffadb29c5e33e0860d9  mpg.ops.04 (second certificate; revoke at CA first)<br>24d65a6eac5aa5502d1630ffa6610905f10bb960  mpg.settle.05<br>16a59e37766e96947d7a33896757d373696ec25f  … | W-50, Dec 9. Earlier if T-09 is agreed |
| T-13 | Ticket check for GV-04 (stand-in) | A sample of three tickets | At the close of each change window, and on the first business day of each month, Change Management exports the channel configuration and lists every configuration sequence since the last check. Each sequence must match one ticket approved before it was applied, and the version number of each … | Running from Dec 2 |
| T-14 | Batch timeout and retention (add to the OS-05 quarterly review) | BatchTimeout 2s. No link to retention | BatchTimeout stays at 2s. No change to BatchTimeout or BatchSize may be approved unless the same ticket shows blockToLive on settlementTerms recalculated from measured blocks a day, giving between 549 and 730 days. Each month, work out the average blocks a day over the last 30 days. If it is below … | From Jan 1 |
| T-15 | Reply to Caldera Ridge F-03 | Under review | Not accepted. The channel Writers policy decides who may submit a transaction, not who approves it. A transaction carries the signature of one submitter, so a MAJORITY rule could never be met and every transaction would be refused. Approval is set by the endorsement policies, which are being … | By Nov 24 |
| T-16 | Certificate renewal procedure and test for ID-04 | Newest certificate issued runs to February 2027 or later | A node certificate counts as renewed only when it is in use. For an ordering node, that means its serial number is in the channel's consenter list in a fresh export and the node presents it. For a peer, it means the node presents it. Renewal is in service at least 30 days before the old certificate … | Before Jan 13 |
| T-17 | Notice to TrackWest | Agreement TW-2019-044 ends December 31, 2026 | Manzano Power &amp; Gas extends agreement TW-2019-044 for three months, from January 1 to March 31, 2027, for a flat fee of \$115,500, on the terms you gave us on November 13, 2026. The extension covers accounts, transfers and retirements for vintage 2026 and earlier. Please confirm receipt, and … | Send Nov 24. Must arrive by 5:00 pm MT, Nov 30 |
| T-18 | Cutover plan, draft 5 | Move 1,284,310 certificates to SCL on December 31. Four switches to production. | Delete both December 31 steps. Balances of vintage 2026 and earlier stay open in TrackWest and are not opened on SCL.<br>Fri Jan 1, 2027, 00:05: scl.process.issuance.enabled and scl.process.transfer.enabled set to production, for vintage 2027 only, if the Chief Risk Officer confirmed the start on … | After Nov 24 |

**Sheet: Endorsement test**

| Endorsement policies tested |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Parties: Manzano and Cerrillos Flats count as one (ownership, and Manzano holds both keys). Jornada Valley, Llano Estacado and Las Palomas count as one (Quebrada holds the peer keys). SAR and High Mesa stand alone. The columns on loss show how many endorsers are left. |   |   |   |   |   |   |   |   |   |   |
| Policy | Endorsers | Signatures needed | Fewest parties | Easiest combination | Left if Manzano is down | Left if Quebrada is down | Left if SAR is down | Left if High Mesa is down | Meets 7.3 and 4.2? | Comment |
| Issue, transfer, retire: today | Manzano, Jornada Valley, Llano Estacado, Las Palomas, SAR | 3 | 1 | Jornada Valley + Llano Estacado + Las Palomas | 4 | 2 | 4 | 5 | No | Quebrada can act alone, and nothing works without it. |
| Settlement terms: today | Manzano, High Mesa | 1 | 1 | Manzano | 1 | 2 | 2 | 1 | No | One Member is enough. |
| Add High Mesa only, 3 of 6 | Manzano, Jornada Valley, Llano Estacado, Las Palomas, SAR, High Mesa | 3 | 1 | Jornada Valley + Llano Estacado + Las Palomas | 5 | 3 | 5 | 5 | No | Rejected. Quebrada can still act alone. |
| All Members, 3 of 7 | Manzano, Cerrillos Flats, Jornada Valley, Llano Estacado, Las Palomas, SAR, High Mesa | 3 | 1 | Jornada Valley + Llano Estacado + Las Palomas | 5 | 4 | 6 | 6 | No | Rejected. Quebrada can still act alone. |
| All Members, 4 of 7 | Manzano, Cerrillos Flats, Jornada Valley, Llano Estacado, Las Palomas, SAR, High Mesa | 4 | 2 | Manzano + Cerrillos Flats + Jornada Valley + Llano Estacado | 5 | 4 | 6 | 6 | Yes | Passes, but has no slack: with Quebrada down, every other Member must answer, and SAR has one peer. |
| Issue, transfer, retire: proposed (T-01) | Manzano, Cerrillos Flats, SAR, High Mesa, Jornada Valley, Llano Estacado | 3 | 2 | Manzano + Cerrillos Flats + SAR | 4 | 4 | 5 | 5 | Yes | Recommended. Still works with Quebrada and SAR's one peer both down. Las Palomas can return when its keys leave Quebrada. |
| Settlement terms, 3 of 6 without SAR | Manzano, Cerrillos Flats, High Mesa, Jornada Valley, Llano Estacado, Las Palomas | 3 | 1 | Jornada Valley + Llano Estacado + Las Palomas | 4 | 3 | 6 | 5 | No | Rejected. Quebrada can act alone. |
| Settlement terms, 4 of 6 without SAR | Manzano, Cerrillos Flats, High Mesa, Jornada Valley, Llano Estacado, Las Palomas | 4 | 2 | Manzano + Cerrillos Flats + Jornada Valley + Llano Estacado | 4 | 3 | 6 | 5 | No | Rejected. Stops if Quebrada is down. |
| Settlement terms: proposed (T-02) | Manzano, Cerrillos Flats, High Mesa, Jornada Valley, Llano Estacado | 3 | 2 | Manzano + Cerrillos Flats + High Mesa | 3 | 3 | 5 | 4 | Yes | Recommended. SAR is kept out, as Agreement 5.1 requires. |
| Sites: the only site loss that removes a whole Member is RRO-1 (three Quebrada-hosted Members, same as Quebrada down) or SAF-1 (SAR). Manzano, Cerrillos Flats and High Mesa each have peers at two sites. Both proposed policies pass. |   |   |   |   |   |   |   |   |   |   |
| Change of channel configuration (four of seven administrators): Manzano holds two, Quebrada two, the other three hold their own. Easiest is two parties. Meets 7.4. |   |   |   |   |   |   |   |   |   |   |
| Change of chaincode definition (four of seven Members' peers): Quebrada's three plus one other is two parties. Meets 7.4. |   |   |   |   |   |   |   |   |   |   |
| In Fabric, a collection's own endorsement policy replaces the chaincode policy for writes to that collection. That is why the 3-of-5 rule never covered settlement terms. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Leaver check**

| Leavers and the channel's revocation lists |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Each off-boarding record compared with the certificate inventory (06) and the revocation lists decoded from the channel configuration (04). Accepted means in date and not on the channel's list on November 13. |   |   |   |   |   |   |   |   |   |
| Ref. | Member | Identity | Certificate serial (first 16) | Last day | CA status | Expires | On channel list? | Accepted on Nov 13? | Note |
| OFF-26-011 | ManzanoMSP | mpg.ops.04 | 3afd1bd5eaa3d946 | 2026-05-08 | revoked | 2027-03-04 | Yes | No |   |
| OFF-26-011 | ManzanoMSP | mpg.ops.04 | 5b27af904feb3ae3 | 2026-05-08 | good | 2027-04-22 | No | Yes | Register shows revoke.serial, which covered one certificate of two. This one was never revoked. |
| OFF-26-014 | ManzanoMSP | mpg.settle.02 | 3a61a75684eb7fd9 | 2026-06-12 | revoked | 2027-03-04 | Yes | No |   |
| OFF-26-014 | ManzanoMSP | mpg.settle.02 | 6a00b8b1d0b0e014 | 2026-06-12 | revoked | 2027-04-22 | Yes | No |   |
| OFF-26-015 | ManzanoMSP | mpg.rdonly.09 | 513d98f17fedadb1 | 2026-06-26 | revoked | 2027-03-11 | Yes | No |   |
| OFF-26-017 | ManzanoMSP | mpg.meter.05 | 5e52a1aaa8f28c0e | 2026-07-10 | revoked | 2027-03-05 | Yes | No |   |
| OFF-26-019 | JornadaMSP | jve.ops.02 | 13395eb34c7b6da7 | 2026-07-31 | revoked | 2027-03-16 | No | Yes | Jornada Valley has no list. |
| OFF-26-021 | JornadaMSP | jve.rdonly.01 | 19ef3b2c229dba7f | 2026-08-21 | revoked | 2026-09-12 | No | No | Certificate has expired. |
| OFF-26-022 | ManzanoMSP | mpg.settle.05 | 24d65a6eac5aa550 | 2026-08-28 | revoked | 2027-03-09 | No | Yes | Can still read settlement terms. |
| OFF-26-023 | HighMesaMSP | hmb.settle.04 | 14019a88beedad03 | 2026-09-04 | revoked | 2027-03-10 | Yes | No |   |
| OFF-26-025 | ManzanoMSP | mpg.admin.03 | 16a59e37766e9694 | 2026-09-18 | revoked | 2027-03-30 | No | Yes | Administrator. Contract ended. |
| OFF-26-026 | ManzanoMSP | mpg.rdonly.14 | 7509699b88f5e452 | 2026-09-25 | revoked | 2026-10-30 | No | No | Certificate has expired. |
| OFF-26-027 | LlanoWindMSP | lew.trade.03 | 7a6250515e3da539 | 2026-09-30 | revoked | 2027-03-18 | No | Yes | Llano Estacado has no list. Can still read settlement terms. |
| OFF-26-029 | ManzanoMSP | mpg.settle.06 | 7a25dd19a26f1060 | 2026-10-09 | good | 2027-03-09 | No | Yes, as intended | Access stays. Confirm the settlement role still fits the new job. |
| OFF-26-030 | ManzanoMSP | mpg.ops.11 | 2eae9e747476fb42 | 2026-10-16 | revoked | 2027-06-08 | No | Yes |   |
| OFF-26-032 | ManzanoMSP | mpg.meter.08 | 5852217ad6bdadf4 | 2026-10-30 | revoked | 2027-03-05 | No | Yes |   |
| OFF-26-034 | ManzanoMSP | mpg.ops.13 | 58a148b10f7db202 | 2026-12-04 | good | 2027-07-06 | No | Yes, as intended | Leaves December 4. Due off by December 7 under the amended rule 2, and on the December 9 list at the latest. |
| CHG-26-0412 | PalomasMSP | peer0.scl.laspalomasutility.org | 2c1598aee1bf1778 | 2026-10-17 | revoked | 2027-02-19 | No | Yes | Old software key, replaced by the hardware move. Las Palomas has no list. |
| CHG-26-0412 | PalomasMSP | peer1.scl.laspalomasutility.org | 72e75107e088513b | 2026-10-17 | revoked | 2027-02-19 | No | Yes | Old software key, replaced by the hardware move. Las Palomas has no list. |
| Leavers the ledger would still accept |   |   |   |   |   |   |   | 7 | Plus the two old Las Palomas peer certificates above. |

**Sheet: Retention calc**

| How long settlement terms last |   |   |   |   |   |
|---|---|---|---|---|---|
| blockToLive counts blocks, so the time depends on how many blocks a day the ledger makes. Agreement 5.2: readable for 18 months, purged by 24. Shaded cells are inputs. |   |   |   |   |   |
| Blocks a day | Blocks | Transactions |   |   | Source |
| Load test, 2026-09-22 | 27109 | 84919 |   |   | 09. Full forecast volume, 2 s timeout |
| Load test, 2026-09-23 | 27071 | 84914 |   |   | 09. Full forecast volume, 2 s timeout |
| Load test, 2026-09-24 | 27151 | 85911 |   |   | 09. Full forecast volume, 2 s timeout |
| Load test average (production rate) | 27110.3 | 85248 |   |   | Forecast is 85,000 transactions a day |
| Owner's figure (pilot) | 5150 | 6000 |   |   | 01 PD-02. Pilot rate for July to September |
| Estimate at a 1 s timeout | 40600 | 85248 |   |   | My estimate. A block closes one timeout after its first transaction; scaled from the measured 2 s rate |
| Result |   |   |   |   |   |
| blockToLive | Blocks a day | Days | Months | 18 to 24 months? |   |
| 3300000 | 5150 | 640.777 | 21.0522 | Yes | Owner's calculation |
| 3300000 | 27110.3 | 121.725 | 3.9992 | No | What would happen in production |
| 17300000 | 27110.3 | 638.133 | 20.9654 | Yes | Proposed value |
| 17300000 | 40600 | 426.108 | 13.9995 | No | Proposed value if the timeout went to 1 s. This is why CHG-26-0446 is declined |
| Proposed value stays inside 549 to 730 days if blocks a day are between | 23698.6 | 31511.8 |   |   | The monthly check in T-14 acts earlier, at 24,000 and 31,000 |

**Sheet: Certificates due**

| Node certificates in use that expire by the end of February 2027 |   |   |   |   |   |
|---|---|---|---|---|---|
| The voting-list certificates for orderer2 and orderer3 come first. The rest are the next batch, with the date each must be replaced to meet the 30-day rule. |   |   |   |   |   |
| Node | Member | Type | Expires (Mountain) | In service by (30 days) | Last open window before that date |
| orderer2.scl.quebradadigital.net | QDIOrdererMSP | tls | Dec 29, 2026 10:12 | 2026-11-29 | None. First window is December 2, after the 30-day mark. Planned for December 9. |
| orderer3.scl.quebradadigital.net | QDIOrdererMSP | tls | Dec 29, 2026 10:13 | 2026-11-29 | None. First window is December 2, after the 30-day mark. Planned for December 9. |
| peer0.scl.cerrillosflats.com | CerrillosMSP | tls | Feb 16, 2027 07:35 | 2027-01-17 | W-02, January 13 |
| peer0.scl.highmesatrust.com | HighMesaMSP | tls | Feb 16, 2027 13:14 | 2027-01-17 | W-02, January 13 |
| peer0.scl.highmesatrust.com | HighMesaMSP | enrollment | Feb 17, 2027 07:49 | 2027-01-18 | W-02, January 13 |
| orderer2.scl.quebradadigital.net | QDIOrdererMSP | enrollment | Feb 17, 2027 11:10 | 2027-01-18 | W-02, January 13 |
| peer1.scl.cerrillosflats.com | CerrillosMSP | enrollment | Feb 17, 2027 12:08 | 2027-01-18 | W-02, January 13 |
| peer1.scl.jornadavalley.coop | JornadaMSP | tls | Feb 18, 2027 08:25 | 2027-01-19 | W-02, January 13 |
| orderer3.scl.quebradadigital.net | QDIOrdererMSP | enrollment | Feb 18, 2027 11:26 | 2027-01-19 | W-02, January 13 |
| peer1.scl.llanowindpartners.com | LlanoWindMSP | enrollment | Feb 18, 2027 14:49 | 2027-01-19 | W-02, January 13 |
| peer1.scl.manzanopowergas.com | ManzanoMSP | enrollment | Feb 19, 2027 09:02 | 2027-01-20 | W-02, January 13 |
| peer1.scl.manzanopowergas.com | ManzanoMSP | tls | Feb 19, 2027 09:14 | 2027-01-20 | W-02, January 13 |
| peer0.scl.llanowindpartners.com | LlanoWindMSP | tls | Feb 19, 2027 12:18 | 2027-01-20 | W-02, January 13 |
| peer0.scl.jornadavalley.coop | JornadaMSP | tls | Feb 19, 2027 13:05 | 2027-01-20 | W-02, January 13 |
| orderer1.scl.manzanopowergas.com | MPGOrdererMSP | enrollment | Feb 20, 2027 08:02 | 2027-01-21 | W-03, January 20 |
| peer0.scl.llanowindpartners.com | LlanoWindMSP | enrollment | Feb 20, 2027 09:42 | 2027-01-21 | W-03, January 20 |
| peer1.scl.llanowindpartners.com | LlanoWindMSP | tls | Feb 20, 2027 12:48 | 2027-01-21 | W-03, January 20 |
| peer1.scl.cerrillosflats.com | CerrillosMSP | tls | Feb 20, 2027 15:39 | 2027-01-21 | W-03, January 20 |
| peer0.scl.manzanopowergas.com | ManzanoMSP | tls | Feb 21, 2027 11:26 | 2027-01-22 | W-03, January 20 |
| orderer4.scl.manzanopowergas.com | MPGOrdererMSP | enrollment | Feb 21, 2027 14:39 | 2027-01-22 | W-03, January 20 |
| peer1.scl.highmesatrust.com | HighMesaMSP | enrollment | Feb 22, 2027 07:57 | 2027-01-23 | W-03, January 20 |
| orderer0.scl.manzanopowergas.com | MPGOrdererMSP | enrollment | Feb 22, 2027 08:17 | 2027-01-23 | W-03, January 20 |
| peer0.scl.cerrillosflats.com | CerrillosMSP | enrollment | Feb 22, 2027 14:24 | 2027-01-23 | W-03, January 20 |
| peer0.scl.swattributes.org | SARMSP | tls | Feb 22, 2027 15:51 | 2027-01-23 | W-03, January 20 |
| peer1.scl.highmesatrust.com | HighMesaMSP | tls | Feb 23, 2027 13:41 | 2027-01-24 | W-03, January 20 |
| peer0.scl.swattributes.org | SARMSP | enrollment | Feb 24, 2027 07:09 | 2027-01-25 | W-03, January 20 |
| peer0.scl.manzanopowergas.com | ManzanoMSP | enrollment | Feb 24, 2027 10:47 | 2027-01-25 | W-03, January 20 |
| peer1.scl.laspalomasutility.org | PalomasMSP | tls | Feb 24, 2027 11:40 | 2027-01-25 | W-03, January 20 |
| peer0.scl.jornadavalley.coop | JornadaMSP | enrollment | Feb 24, 2027 14:08 | 2027-01-25 | W-03, January 20 |
| peer1.scl.jornadavalley.coop | JornadaMSP | enrollment | Feb 24, 2027 15:43 | 2027-01-25 | W-03, January 20 |
| peer0.scl.laspalomasutility.org | PalomasMSP | tls | Feb 24, 2027 15:46 | 2027-01-25 | W-03, January 20 |
| Administrator certificates expiring February 17 to 27 also need renewing: cfs.admin.01, cfs.admin.02, jve.admin.02, lew.admin.02, hmb.admin.01, hmb.admin.02. |   |   |   |   |   |

## SCL\_Memo\_Ledger\_Risk\_Committee.docx

[Open the file](output/SCL_Memo_Ledger_Risk_Committee.docx) · Word document, 41 KB

**To:** Ledger Risk Committee  
**From:** \[Reviewer's name\], Ledger Engineering, independent reviewer under MPG-STD-417  
**Date:** November 20, 2026, for decision November 24  
**Evidence:** configuration, certificates and registers as of November 13, 2026

#### Recommendation

**Start two of the four processes on January 1 and hold the other two.** Start issuance, and transfer and settlement, for certificates from 2027 generation only. Their start depends on five changes made on December 2 and 9 and shown to have worked by December 11. Hold retirement and customer solar enrollment, because neither can be made safe before the year-end change freeze.

Today all four processes score 20. The standard allows no process to run in production at 15 or more, and no exception is available at that level.

| **Process**                   | **Today**         | **January 1, if the changes work** | **Recommendation**     | **Where the business is done from January 1**                  |
|-------------------------------|-------------------|------------------------------------|------------------------|----------------------------------------------------------------|
| **Issuance**                  | 20, not permitted | 8, within appetite                 | Start, with conditions | On the ledger, for 2027 generation                             |
| **Transfer and settlement**   | 20, not permitted | 8, within appetite                 | Start, with conditions | 2027 certificates on the ledger; 2026 and earlier in TrackWest |
| **Retirement**                | 20, not permitted | 20, not permitted                  | Hold                   | TrackWest, to March 31                                         |
| **Customer solar enrollment** | 20, not permitted | 20, not permitted                  | Hold; switch off now   | The customer system, which already pays the bill credits       |

#### What the committee is asked to decide on November 24

1.  **The start.** Approve January 1 for issuance and for transfer and settlement, with the Chief Risk Officer to confirm or stop each on December 11, after I have rated the ledger again from fresh exports.

2.  **TrackWest.** Extend the old registry for three months, to March 31, for \$115,500. Nothing is budgeted for it in 2027. Written notice must arrive by 5:00 pm on Monday, November 30, before we will know whether the December changes worked.

3.  **The December windows.** Give both to the five changes below. They need 330 of the 360 minutes, so the four requests already pencilled in move out.

4.  **Former staff.** Let the ledger's list of cancelled certificates be updated on any day, including during the freeze. Otherwise anyone who leaves after December 9 keeps access until January 13, and transfer and settlement could not start.

5.  **Solar customers.** Keep enrollment off the ledger, and have Legal or Privacy decide what we owe the customers already recorded there.

#### Why the ledger is not ready today

The control owners rated 39 of the 44 controls Effective and 5 Partially effective. I rate 20 Effective, 4 Partially effective and 20 Ineffective. I rated 21 lower than the owners and two higher. Most of the gap comes from six facts:

- **One company can approve certificates alone.** Issuing, transferring or retiring a certificate needs three of five named Members to approve. Since October 17 our hosting contractor, Quebrada Digital Infrastructure, has held the approval keys of three of them. If Quebrada fails, these processes also stop.

- **One Member can change a payment.** The payee, price and quantity need only one approval, from Manzano or the bank. From January 1 the bank would pay on that record with no separate check.

- **The ledger would stop on December 29.** It runs on four voting computers, not the five reported, and needs three. Two of the four have security certificates that expire that morning, during the freeze. The replacements were issued but never installed.

- **Seven people who have left still hold certificates the ledger would accept.** One is an administrator. Their certificates were cancelled at the issuer, or in one case missed, but the ledger was never told.

- **Settlement records would be erased after four months.** Members may dispute a trade for 18 months. The setting was worked out at pilot volume, and production makes about five times as many blocks a day.

- **One change to the ledger's rules has no ticket.** It appears to be the one that removed the fifth voting computer.

#### What has to happen first

| **Window**     | **Change, in order**                                            | **Minutes** | **What it fixes**                                                           |
|----------------|-----------------------------------------------------------------|-------------|-----------------------------------------------------------------------------|
| **December 2** | 1\. Add the fifth voting computer, in Las Cruces                | 75          | The ledger survives the loss of any two computers or any one site           |
|                | 2\. Commit new approval rules and a new retention setting       | 90          | No one company can approve alone or stop the ledger; records last 21 months |
| **December 9** | 3\. Install the new certificate on the first Quebrada computer  | 60          | The ledger keeps running, with a spare, after December 29                   |
|                | 4\. Install the new certificate on the second                   | 60          | The same. One computer at a time, so ordering never stops                   |
|                | 5\. Update the lists of cancelled certificates for four Members | 45          | Former staff are shut out                                                   |

**All five are needed.** If any one fails, neither process starts on January 1. The one exception is the retention setting: if only that fails, issuance can start and transfer and settlement waits. It is also the part I am least sure the software will accept, so it should be rehearsed by December 1. The new approval rules need High Mesa Trust Bank and Cerrillos Flats to act as approvers, and all seven Members should approve them by December 1.

**One check must also be running from December 2.** After each window, someone who did not make the changes matches every change on the ledger to an approved ticket. Without it, both processes would score 10 and need a Chief Risk Officer exception.

#### Why two processes wait

**Retirement.** If two requests to retire the same certificate arrive together, both succeed, and one certificate counts against two obligations. The owner tested one request after another, not both at once. The repair is new code with 20 working days of testing, so January 20 is the realistic earliest, if testing starts by December 18. I would rate it again before it is switched on. Green tariff retirements fall on the 15th of every month. The March portfolio retirement, about 742,000 certificates, supports the April 1 filing. Both need certificates of 2026 or earlier, and a certificate may be active in only one registry. So **the certificates due to move on December 31 (1,284,310 at October 31) should stay in TrackWest.** Settlement Operations asked to avoid running two systems. I see no safe way to do that before the repair is proven.

**Customer solar enrollment.** The ledger shares a scrambled form of each customer's meter number with every Member. I took the three in our sample and recovered all three meter numbers in under four seconds on an ordinary computer. The ledger holds 4,812 enrollments to November 12, and about 35 more are added each weekday. The scrambled copies cannot be taken back. We also cannot yet delete a customer's record on request, because that function is not turned on. The switch needs no change window, so it should go off now.

#### If the December changes do not all work

On January 1 TrackWest carries all business in certificates from 2026 and earlier. TrackWest will not take 2027 certificates, so we hold the signed 2027 meter files and issue from them once the ledger passes. Trades in 2027 certificates wait. The next change window is January 13.

**If the committee declines the extension,** TrackWest closes at midnight on December 31. The 2026 certificates would then have nowhere they could safely be retired, starting with the January 15 green tariff run. I recommend against that even if every December change succeeds.

#### One outside recommendation we should decline

Caldera Ridge rated as High that one Member can submit a transaction alone (finding F-03), and advised requiring a majority. Submitting is not approving. Each transaction carries one submitter's signature, so that rule would block every transaction. The new approval rules deal with the concern behind it. The workbook has a reply, along with every rating, score and setting.
