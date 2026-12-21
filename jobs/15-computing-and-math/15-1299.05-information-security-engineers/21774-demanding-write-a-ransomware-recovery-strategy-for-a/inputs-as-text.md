# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-06-16\_Freeman\_crews\_for\_hand\_collection.eml

[Open the file](inputs/2026-06-16_Freeman_crews_for_hand_collection.eml) · email, 2 KB

```
From: David Freeman <david.freeman@attakapasmt.com>
To: Wei Gonzales <wei.gonzales@attakapasmt.com>
Cc: Zachary Owens <zachary.owens@attakapasmt.com>
Date: Tue, 16 Jun 2026 06:52:00 -0500
Subject: Crews for hand collection

Wei,

You asked what field can do.

I have four crews and trucks. First day out is Thursday the 18th, 06:00. Wednesday is gone on permits, safety meeting and getting the trucks back from Cameron. After that they go every day including the holiday and the weekend.

Each crew needs a laptop with the EFM software on it. FL-02, 03, 05 and 07 all boot up and look fine to me so that is one each. The software is keyed to the machine and the vendor wants five working days to issue a key for a new one, so do not count on more.

What a crew can do in a day: first meter read by 08:00, then one every two hours, so 08:00, 10:00, 12:00, 14:00, 16:00. Five and they are done, heat plan says so. One field area per crew per day. The areas are too far apart to split a day and I will not have them driving the marsh road after dark. Two crews can work the same area if you want.

Two plate changes from Monday the 15th that are on paper, not in the ticket system, because the techs could not sign in:
  MGS-LAC-018   2.000 out, 1.750 in   done 10:40
  BPC-BOS-003   1.250 out, 1.375 in   done 14:15

The power supply at the Church Point repeater is cooked. That is why those five have been out since the 8th. Part is due Wednesday the 24th and I can have it in the day after. Creole 002, 008 and 011 are a radio problem on our side of the fence, part is in the same box.

Who goes where is your call. Just tell me by Wednesday night.

David Freeman
Field Operations, Attakapas Measurement & Telemetry
```

## AMT\_systems\_and\_recovery\_data.xlsx

[Open the file](inputs/AMT_systems_and_recovery_data.xlsx) · Excel workbook, 10 KB

**Sheet: Hosts**

| Host | Role | Platform | Provisioned (GB) | Needs | Used by MGS services | Remarks |
|---|---|---|---|---|---|---|
| AMT-FW01 | Edge firewall, SSL VPN, interconnection endpoint | Appliance |   |   | Yes | Config backup April 30 on FS01 |
| AMT-HV01 / HV02 | Hypervisors, production array 22 TB | Physical |   |   | Yes | 17.1 TB in use |
| AMT-DC01 | Domain controller (all FSMO roles), DNS, certificate authority | Server 2019 | 120 |   | Yes | Single-tier CA, installed on the DC in 2019, moved March 2024 |
| AMT-DC02 | Domain controller, DNS | Server 2019 | 100 | DC01 | Yes |   |
| AMT-SQL01 | SQL Server 2022: FLOWDB (measurement), FLOWRPT (report cache, rebuilt nightly) | Server 2022 | 1750 | DC, DNS | Yes | FLOWDB 1.19 TB on disk |
| AMT-MEAS01 | Measurement application: validation, statements | Server 2022 | 150 | DC, SQL01 | Yes |   |
| AMT-SCADA01 | SCADA host and polling engine (primary) | Server 2019 | 120 | DC, SQL01, COMM01 | Yes | See host notes |
| AMT-SCADA02 | SCADA host (standby) | Server 2019 | 120 | DC, SCADA01 | Yes | Copies project file from SCADA01 hourly |
| AMT-COMM01 | Communications front end: cellular gateway, MGS radio polling | Server 2019 | 100 | DC | Yes | Cellular runs on the carrier private network, no AMT certificates |
| AMT-HIST01 | Historian, trend displays | Server 2019 | 1900 | DC, SCADA01 | Trends only |   |
| AMT-SFTP01 | Customer file exchange | Ubuntu 22.04 | 100 |   | Daily file |   |
| AMT-WEB01 | Customer portal | Ubuntu 22.04 | 120 | SQL01 | Read-only view |   |
| AMT-FS01 | File server: meter files, charts, IT share | Server 2019 | 2900 | DC | Meter files |   |
| AMT-ACCT01 | Accounting | Server 2019 | 250 | DC | No |   |
| AMT-RDS01 | Remote desktop host | Server 2019 | 160 | DC | No |   |
| AMT-MGMT01 | Admin jump host | Server 2022 | 120 | DC | No |   |
| AMT-BKP01 | Backup server and local repository | Physical |   |   | Yes |   |

**Sheet: Certificates**

| Certificate inventory, A. Drummond, April 2026 |   |   |   |   |
|---|---|---|---|---|
| Subject | Issuer | Used for | Valid to | Where installed |
| AMT-ISSUING-CA | self | Root and issuing CA | 2034-03-12 | All domain members, MGS-EDGE-01 |
| amt-fw01.amt.local | AMT-ISSUING-CA | MGS interconnection, AMT end | 2027-02-28 | AMT-FW01 |
| mgs-edge-01.amt.local | AMT-ISSUING-CA | MGS interconnection, MGS end | 2027-02-28 | MGS-EDGE-01 (Mermentau) |
| amt-dc01 / amt-dc02 | AMT-ISSUING-CA | LDAPS, Kerberos | 2027-01-09 | Domain controllers |
| amt-sql01.amt.local | AMT-ISSUING-CA | SQL encryption | 2026-11-30 | AMT-SQL01 |
| amt-scada01 / amt-comm01 | AMT-ISSUING-CA | Mutual TLS, host to front end | 2026-11-30 | SCADA01, COMM01 |
| portal.attakapasmt.com | Public CA | Customer portal | 2026-09-02 | AMT-WEB01 |
| vpn.attakapasmt.com | Public CA | SSL VPN | 2026-09-02 | AMT-FW01 |

**Sheet: Recovery times**

| A. Drummond, June 16. Staff work 06:00 to 18:00 seven days until further notice. Unattended jobs run overnight. |   |   |   |
|---|---|---|---|
| Work | Hours | Who | Basis |
| Isolated recovery network, hypervisor on loaner, clean admin workstations | 6 | Drummond, Gonzales | Estimate |
| Read rate from backup bucket | 150 GB per hour | unattended | Measured Nov 2025. Circuit is sold as 1 Gbps. |
| Directory recovery work after a DC restore | 8 | Drummond, Gonzales | Measured Nov 2025 |
| Additional domain controller, new build and promotion | 3 | Drummond | Measured |
| New certificate authority and server certificates | 4 | Gonzales | Estimate |
| Windows and SQL Server build, patched | 5 | Alexander | Measured |
| FLOWDB: restore full and differential from staged files | 3.5 | unattended | Measured |
| FLOWDB: replay log files | 2 minutes per file | unattended | Measured |
| FLOWDB: integrity check | 4 | unattended | Measured |
| FLOWDB: review of database objects and configuration tables | 3 | Alexander | Estimate |
| COMM01 rebuild | 4 | Owens | Estimate |
| SCADA host rebuild and project load | 6 | Owens | Measured |
| SCADA device table checked against field records | 6 | Owens | Estimate |
| MEAS01 rebuild | 5 | Drummond | Measured |
| Security validation before any outside connection | 8 | Gonzales, Cote Blanche | Estimate |

**Sheet: Recovery platform**

| Item | Detail |
|---|---|
| Loaner server | On site June 17, 17:00. New, never connected. 4.0 TB usable. |
| Internet for recovery | Separate new circuit, live June 17. Not routed to the production network. |
| Production array | 22 TB, 17.1 TB holding encrypted disks. Cannot be reused until it is released and rebuilt. |
| Directory | One forest, one domain (amt.local), functional level 2016. Default Kerberos ticket lifetimes. 37 users. |
| Email and field tickets | Microsoft 365 and the ticket system are hosted elsewhere with separate sign-on. Not affected. |
| People | A. Drummond (infrastructure), L. Alexander (databases), Z. Owens (SCADA), W. Gonzales (security), D. Freeman (field) |

## CB-26-0117\_interim\_findings.pdf

[Open the file](inputs/CB-26-0117_interim_findings.pdf) · PDF, 7 KB

```
--- page 1 of 2 ---
CB-26-0117 interim findings, June 15, 2026
Page 1
INTERIM FINDINGS FOR RECOVERY PLANNING
Cote Blanche Response Group, LLC  |  Matter CB-26-0117  |  Client: Attakapas Measurement & Telemetry, LLC
Prepared by Otis Lawson, lead responder  |  Issued Monday, June 15, 2026, 21:30 CDT
Client's counsel has cleared this paper for use in recovery planning and for sharing its content with affected
customers. All times below are UTC. Work continues; findings may change.
1. Where things stand
Ransomware ran on both hypervisors from 07:10 on June 14. Every virtual machine disk on the production array
was encrypted and the local backup repository on AMT-BKP01 was erased. Deletion calls against the backup
bucket were refused by object lock. The client cut the internet circuit, the VPN and the interconnections at 13:05
the same day and they remain down. No ransom contact has been answered and recovery should not assume a
decryptor.
2. Timeline
UTC
Host
Event
2026-05-20 03:12
AMT-FW01
SSL VPN logon to account fieldops-vpn from a hosting provider address.
Password valid, no second factor. Earliest adversary activity found. VPN logs are
complete from April 1.
2026-05-20 03:40
AMT-RDS01
Interactive session, tool staging.
2026-05-20 05:58
Directory
Account svc-sqlmon2 created using the delegated help desk account hd-join,
then added to a group with replication rights. Seen in the event collector, not on
the domain controllers (their logs were cleared).
2026-05-21 18:40
AMT-DC01 (CA role)
Certificate issued from template AMT-WebServer-Legacy with subject alternative
name administrator@amt.local. Serial 61 00 00 02 9C 4F A1 77. Used to obtain a
ticket as Administrator at 18:43.
2026-05-22 02:14
AMT-DC01
Interactive logon as Administrator. Credential database copied.
2026-05-23 04:20
AMT-SCADA01
Remote service installed.
2026-05-23 04:47
AMT-SCADA01
Script module added inside the host project file (PROD.pxa). The module opens
an outbound connection at service start.
2026-05-27 06:31
AMT-FS01
Share enumeration.
2026-05-28 05:02
AMT-SQL01
Logon with svc-sqlmon2. Exports written to F:\tmp.
2026-05-28 05:14 to
05:27
AMT-RDS01
Files staged to an archive, then sent out (about 10 GB). File list at Appendix B.
2026-06-04 02:55
AMT-SQL01
SQL Agent job syspolicy_purge_history_2 created in msdb. Starts a beacon
every six hours.
2026-06-05 03:18
AMT-SQL01
Unsafe CLR assembly SqlClrHelper and procedure dbo.usp_hlp registered in
database FLOWDB.
2026-06-13 23:50
AMT-BKP01,
AMT-MGMT01
Backup console opened with Administrator.
2026-06-14 07:10
AMT-HV01,
AMT-HV02
Encryption launched over SSH.
3. Hosts
Host
First evidence on the host
(UTC)
Assessment
AMT-RDS01
2026-05-20 03:40
Compromised
AMT-DC01
2026-05-22 02:14
Compromised, SYSTEM level
AMT-DC02
2026-05-22 02:31
Compromised

--- page 2 of 2 ---
CB-26-0117 interim findings, June 15, 2026
Page 2
Host
First evidence on the host
(UTC)
Assessment
AMT-SCADA01
2026-05-23 04:20
Compromised, project file altered
AMT-FS01
2026-05-27 06:31
Accessed, no implant found
AMT-SQL01
2026-05-28 05:02
Compromised
AMT-SCADA02
2026-06-11 02:06
Compromised
AMT-HIST01
2026-06-11 02:09
Accessed
AMT-BKP01, AMT-MGMT01
2026-06-13 23:50
Compromised, repository erased
AMT-HV01, AMT-HV02
2026-06-14 06:58
Compromised
AMT-MEAS01, AMT-COMM01,
AMT-SFTP01, AMT-WEB01, AMT-ACCT01
none before encryption
Not cleared. Logs unavailable.
Field laptops. All eight were imaged on June 15. FL-03 and FL-07 are clean. FL-01, FL-04, FL-06 and FL-08
are encrypted. FL-02 and FL-05 start and run normally but carry the same beacon as AMT-SQL01; they must
not be connected to anything.
4. What was looked for and not found
Measurement records. We compared the settlement tables in FLOWDB with their audit tables through June 13
and found no altered volumes. The meter configuration tables have no audit tables, so we can say nothing about
them.
Customer networks. Flow logs show no adversary traffic over any customer interconnection. Those logs go
back only to June 6.
Appendix B. Supplied as recovered. We have not gone through it file by file.
5. Suggested actions
Disable svc-sqlmon2, fieldops-vpn and hd-join. Reset all domain administrator passwords. Revoke certificate 61
00 00 02 9C 4F A1 77. Restore affected hosts to a point before the first evidence in Section 3.
6. Preservation
Encrypted disks for AMT-DC01, AMT-SQL01, AMT-RDS01, AMT-MGMT01 and AMT-BKP01, and the system
volumes of both hypervisors, must be copied to our evidence unit before the production array is wiped. The unit
arrives Friday, June 19. Allow 30 hours for the copy.
```

## MSA\_AMT-MGS-2023-014\_extract.pdf

[Open the file](inputs/MSA_AMT-MGS-2023-014_extract.pdf) · PDF, 6 KB

```
--- page 1 of 3 ---
MSA AMT-MGS-2023-014, conformed through Amendment 2
Page 1
MASTER SERVICES AGREEMENT No. AMT-MGS-2023-014
between Mermentau Gathering System, LLC ("Customer") and Attakapas Measurement & Telemetry,
LLC ("Contractor"), effective March 1, 2023, as amended by Amendment 2 dated January 15, 2025.
Extract: Articles 1, 4, 9 and 12, Exhibit B and Exhibit C. Articles not reproduced are unchanged.
ARTICLE 1. DEFINITIONS
1.2 "Business Day" means a day other than a Saturday, a Sunday or a federal legal public holiday. A notice
received after 5:00 p.m. Central Time is taken as received on the next Business Day.
1.5 "Custody Meter" means a Meter whose volumes are used in a Monthly Statement. "Check Meter" means a
Meter installed for comparison or operating purposes whose volumes are not used in a Monthly Statement.
1.9 "Interconnection" means the encrypted site-to-site connection between Contractor's hosting network and
Customer's field radio network described in Exhibit C.
1.14 "Security Incident" means unauthorized access to, or loss of availability of, any system on which
Contractor holds Customer Data or through which Contractor reaches a Meter.
ARTICLE 4. SERVICES
4.1 Contractor shall poll each Meter hourly, retain the interval history, validate it, and issue a Monthly
Statement by the eighth Business Day after the close of each month.
4.6 Contractor's field personnel have standing access to Customer's meter stations for collection, inspection and
repair on twelve (12) hours' notice to Customer's control room. No further approval is needed for collection at
the local port of a Meter.
4.7 Contractor shall not send a change of configuration or any output to a Meter or valve except under a field
change ticket.
ARTICLE 9. SECURITY INCIDENTS
9.1 Contractor shall notify Customer within twenty-four (24) hours after it becomes aware of a Security
Incident.
9.2 On discovery of a Security Incident either party may suspend the Interconnection. Suspension is not a
breach.
9.3 Within the time Customer reasonably requires, Contractor shall deliver a recovery strategy covering the
systems through which the Services are provided, the order and dates of their return, the recovery of Meter
history for the period affected, and the conditions on which the Interconnection will be restored.
9.4 The Interconnection shall not be restored until Customer has accepted the recovery strategy in writing.
Customer shall accept it or state its objections within two (2) Business Days after receipt.
9.5 Contractor shall tell Customer, so far as it is then known, what Customer Data and what information about
Customer's systems was taken.
ARTICLE 12. CONFIDENTIALITY
12.1 Each party shall hold the other's Confidential Information in confidence and use it only for the purposes of
this Agreement.

--- page 2 of 3 ---
MSA AMT-MGS-2023-014, conformed through Amendment 2
Page 2
12.3 Customer acknowledges that Contractor serves others. Contractor shall not disclose to Customer the
identity, facilities, meters or volumes of any other customer, and gives each of its customers the same
undertaking. This Section applies during a Security Incident.

--- page 3 of 3 ---
MSA AMT-MGS-2023-014, conformed through Amendment 2
Page 3
EXHIBIT B. METER HISTORY AND ESTIMATES
B-1 Where interval history for a Custody Meter cannot be recovered, Contractor shall estimate the missing
intervals by the method in API MPMS Chapter 21.1 agreed for that Meter, mark them as estimated on the
Monthly Statement, and give Customer the reason.
B-2 Gaps in Check Meter history are noted in the Meter file. They do not alter a Monthly Statement and give
rise to no adjustment.
B-3 History read from the Meter, whether by polling or at the local port, is measured history and is not an
estimate.
EXHIBIT C. INTERCONNECTION
C-1 The Interconnection is an IKEv2/IPsec tunnel between Contractor's firewall (AMT-FW01) and Customer's
firewall at the Lake Arthur control center (MGS-EDGE-01). Each peer authenticates with an X.509 certificate.
Both certificates are issued by Contractor's certificate authority, which Customer's firewall is set to trust for this
purpose.
C-2 Contractor reaches the eighty-eight (88) Meters in Schedule 1 only through the Interconnection and
Customer's field radio network.
C-3 A change to the peer addresses, the encryption settings or the authentication material of the Interconnection
(including a certificate, a pre-shared key or a trusted issuer) requires written notice to Customer describing the
change. Not less than three (3) full Business Days shall fall between the day the notice is received and the day
of the change.
C-4 Customer makes changes to MGS-EDGE-01 only in its standing change windows, Tuesday and Thursday,
1:00 p.m. to 4:00 p.m. Central Time.
C-5 Customer's Vice President, Operations may waive C-3 or C-4 in writing for a particular change.
Signed for Customer: /s/ Danielle Palmer, Vice President, Operations
Signed for Contractor: /s/ Gregory Ortiz, President
```

## SCADA\_host\_notes\_rev6.docx

[Open the file](inputs/SCADA_host_notes_rev6.docx) · Word document, 37 KB

#### SCADA host notes: AMT-SCADA01 / 02

Z. Owens. Rev 6, March 2, 2026. For whoever has to rebuild this when I am on vacation.

##### 1. The project file

Everything the host knows is in one file, D:\Host\PROD.pxa: device list, device table, poll groups, displays, alarm limits and the compiled script modules. It is a single signed binary. You cannot open it and take out one part, and there is no text export of the device table in this version.

The standby copies the file from SCADA01 every hour, on the hour. It is not an independent copy.

##### 2. Device table

The device table holds orifice bore, meter tube ID, DP span and SP span for every meter. It is updated when the field change ticket is closed, not when the work is done. Gas composition is not in the table; it lives in FLOWDB and in the EFM.

Meters marked HM = Y in the meter register take their table from the host. Each time the host service starts, the host sends the table to every HM = Y meter it can reach. If it cannot reach one it sends the table on first contact. The EFM accepts it without a prompt and uses it from the next interval.

Meters marked HM = N are set at the meter. The host reads them and never sends.

HOLD_DOWNLOADS=1 in host.ini stops all sends. It is 0 as installed, and host.ini is read only when the service starts. host.ini is not part of the project file.

##### 3. Polling and history

Hourly poll, all meters. On first contact after an outage the host asks each EFM for every record it has missed and the EFM returns whatever is still in its buffer. Allow about 4 minutes a meter over the MGS radio network, one meter at a time, and under a minute over cellular.

The host writes to FLOWDB. It does not queue, so do not start polling before FLOWDB is up.

A meter in COMM FAIL stays in COMM FAIL until someone fixes the radio or modem. The host does not retry its way out of a dead power supply.

The EFM keeps recording when the host is down. A read at the local port does not clear the buffer.

##### 4. Valve and output points

34 MGS stations have a remote shut-in output. After a restart outputs are in the state saved in the project file until the first scan completes. I always start with OUTPUTS=DISABLED in host.ini and turn them on station by station with the MGS control room on the phone.

##### 5. Accounts

The service runs as amt\svc-scada. EFM access codes are typed into the host once and stored in the project file.

## appendix\_B\_staging\_list.txt

[Open the file](inputs/appendix_B_staging_list.txt) · text, 41 KB

```
Cote Blanche Response Group  |  matter CB-26-0117  |  Appendix B
File list recovered from deleted archive index on AMT-RDS01 (C:\ProgramData\USOShared\d.7z)
Times UTC. Size in bytes. As recovered, not annotated.
--------------------------------------------------------------------------------------------------------------
2026-05-28 05:14:10        277,970  \\AMT-FS01\Admin\Insurance\2024Q1_certificates.pdf
2026-05-28 05:14:11        332,396  \\AMT-FS01\Admin\Insurance\2024Q2_certificates.pdf
2026-05-28 05:14:13        149,475  \\AMT-FS01\Admin\Insurance\2024Q3_certificates.pdf
2026-05-28 05:14:14        396,325  \\AMT-FS01\Admin\Insurance\2024Q4_certificates.pdf
2026-05-28 05:14:16        241,571  \\AMT-FS01\Admin\Insurance\2025Q1_certificates.pdf
2026-05-28 05:14:18        144,767  \\AMT-FS01\Admin\Insurance\2025Q2_certificates.pdf
2026-05-28 05:14:19        122,915  \\AMT-FS01\Admin\Insurance\2025Q3_certificates.pdf
2026-05-28 05:14:21        121,825  \\AMT-FS01\Admin\Insurance\2025Q4_certificates.pdf
2026-05-28 05:14:23         23,803  \\AMT-FS01\Customers\Bosco Production\Contacts.xlsx
2026-05-28 05:14:24      2,219,083  \\AMT-FS01\Customers\Bosco Production\Contract\MSA_signed.pdf
2026-05-28 05:14:25         20,077  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-BOS-001\2026-03_BPC-BOS-001_daily.csv
2026-05-28 05:14:27        413,210  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-BOS-001\BPC-BOS-001_calibration_2025Q4.pdf
2026-05-28 05:14:29         37,894  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-BOS-002\2025-12_BPC-BOS-002_daily.csv
2026-05-28 05:14:31         38,723  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-BOS-002\2026-02_BPC-BOS-002_daily.csv
2026-05-28 05:14:32         29,911  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-BOS-003\2026-03_BPC-BOS-003_daily.csv
2026-05-28 05:14:34         25,728  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-BOS-003\2026-04_BPC-BOS-003_daily.csv
2026-05-28 05:14:35        437,134  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-BOS-003\BPC-BOS-003_calibration_2025Q3.pdf
2026-05-28 05:14:37         27,078  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-BOS-004\2025-12_BPC-BOS-004_daily.csv
2026-05-28 05:14:38         27,401  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-BOS-004\2026-02_BPC-BOS-004_daily.csv
2026-05-28 05:14:39         26,784  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-BOS-005\2025-12_BPC-BOS-005_daily.csv
2026-05-28 05:14:41         11,703  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-BOS-006\2026-02_BPC-BOS-006_daily.csv
2026-05-28 05:14:43         40,865  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-BOS-007\2025-12_BPC-BOS-007_daily.csv
2026-05-28 05:14:44         19,899  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-BOS-008\2026-01_BPC-BOS-008_daily.csv
2026-05-28 05:14:46         14,550  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-BOS-008\2026-03_BPC-BOS-008_daily.csv
2026-05-28 05:14:48         25,295  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-BOS-011\2026-04_BPC-BOS-011_daily.csv
2026-05-28 05:14:49         32,504  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-BOS-012\2026-04_BPC-BOS-012_daily.csv
2026-05-28 05:14:50         20,420  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-BOS-013\2025-12_BPC-BOS-013_daily.csv
2026-05-28 05:14:51         17,827  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-BOS-014\2026-01_BPC-BOS-014_daily.csv
2026-05-28 05:14:53         11,220  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-BOS-015\2026-01_BPC-BOS-015_daily.csv
2026-05-28 05:14:54         16,903  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-BOS-016\2025-12_BPC-BOS-016_daily.csv
2026-05-28 05:14:55         31,775  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-BOS-016\2026-02_BPC-BOS-016_daily.csv
2026-05-28 05:14:57        311,427  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-BOS-016\BPC-BOS-016_calibration_2026Q1.pdf
2026-05-28 05:14:59        262,419  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-BOS-017\BPC-BOS-017_calibration_2025Q3.pdf
2026-05-28 05:15:00         34,049  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-CHP-002\2026-01_BPC-CHP-002_daily.csv
2026-05-28 05:15:02         15,782  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-CHP-002\2026-02_BPC-CHP-002_daily.csv
2026-05-28 05:15:04         38,953  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-CHP-004\2026-02_BPC-CHP-004_daily.csv
2026-05-28 05:15:05         10,711  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-CHP-004\2026-03_BPC-CHP-004_daily.csv
2026-05-28 05:15:07        304,623  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-CHP-004\BPC-CHP-004_calibration_2025Q3.pdf
2026-05-28 05:15:09         37,920  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-CHP-005\2026-01_BPC-CHP-005_daily.csv
2026-05-28 05:15:10         16,578  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-CHP-006\2026-01_BPC-CHP-006_daily.csv
2026-05-28 05:15:12         20,188  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-CHP-007\2026-04_BPC-CHP-007_daily.csv
2026-05-28 05:15:14         24,340  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-CHP-008\2026-01_BPC-CHP-008_daily.csv
2026-05-28 05:15:15         37,042  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-CHP-009\2026-03_BPC-CHP-009_daily.csv
2026-05-28 05:15:16         22,940  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-CHP-009\2026-04_BPC-CHP-009_daily.csv
2026-05-28 05:15:18         19,683  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-CHP-011\2026-04_BPC-CHP-011_daily.csv
2026-05-28 05:15:19         18,164  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-CHP-012\2026-04_BPC-CHP-012_daily.csv
2026-05-28 05:15:21         31,197  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-CHP-013\2026-03_BPC-CHP-013_daily.csv
2026-05-28 05:15:22         40,877  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-CHP-014\2026-02_BPC-CHP-014_daily.csv
2026-05-28 05:15:23         20,915  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-CHP-015\2025-12_BPC-CHP-015_daily.csv
2026-05-28 05:15:25         15,748  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-CHP-015\2026-03_BPC-CHP-015_daily.csv
2026-05-28 05:15:26        592,514  \\AMT-FS01\Customers\Bosco Production\Meter files\BPC-CHP-015\BPC-CHP-015_calibration_2026Q1.pdf
2026-05-28 05:15:28        222,138  \\AMT-FS01\Customers\Bosco Production\Statements\2025-12_statement_final.pdf
2026-05-28 05:15:30      1,538,845  \\AMT-FS01\Customers\Bosco Production\Statements\2025-12_statement_final.xlsx
2026-05-28 05:15:32        460,170  \\AMT-FS01\Customers\Bosco Production\Statements\2026-01_statement_final.pdf
2026-05-28 05:15:33        487,485  \\AMT-FS01\Customers\Bosco Production\Statements\2026-01_statement_final.xlsx
2026-05-28 05:15:35        510,457  \\AMT-FS01\Customers\Bosco Production\Statements\2026-02_statement_final.pdf
2026-05-28 05:15:36        590,625  \\AMT-FS01\Customers\Bosco Production\Statements\2026-02_statement_final.xlsx
2026-05-28 05:15:38        269,891  \\AMT-FS01\Customers\Bosco Production\Statements\2026-03_statement_final.pdf
2026-05-28 05:15:40      1,793,450  \\AMT-FS01\Customers\Bosco Production\Statements\2026-03_statement_final.xlsx
2026-05-28 05:15:41        887,466  \\AMT-FS01\Customers\Bosco Production\Statements\2026-04_statement_final.pdf
2026-05-28 05:15:43      1,607,620  \\AMT-FS01\Customers\Bosco Production\Statements\2026-04_statement_final.xlsx
2026-05-28 05:15:44          1,812  \\AMT-FS01\Customers\Cankton Energy\Comms\CEO_EFM_passwords.txt
2026-05-28 05:15:46         35,172  \\AMT-FS01\Customers\Cankton Energy\Contacts.xlsx
2026-05-28 05:15:47      1,839,212  \\AMT-FS01\Customers\Cankton Energy\Contract\MSA_signed.pdf
2026-05-28 05:15:49         20,167  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-CAN-001\2026-01_CEO-CAN-001_daily.csv
2026-05-28 05:15:51         38,309  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-CAN-001\2026-04_CEO-CAN-001_daily.csv
2026-05-28 05:15:52        176,809  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-CAN-001\CEO-CAN-001_calibration_2025Q4.pdf
2026-05-28 05:15:53         11,630  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-CAN-002\2026-02_CEO-CAN-002_daily.csv
2026-05-28 05:15:55         35,527  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-CAN-002\2026-04_CEO-CAN-002_daily.csv
2026-05-28 05:15:57          9,396  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-CAN-003\2026-02_CEO-CAN-003_daily.csv
2026-05-28 05:15:59         34,943  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-CAN-004\2026-01_CEO-CAN-004_daily.csv
2026-05-28 05:16:00         38,522  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-CAN-005\2026-02_CEO-CAN-005_daily.csv
2026-05-28 05:16:01         16,497  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-CAN-005\2026-03_CEO-CAN-005_daily.csv
2026-05-28 05:16:02         40,424  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-CAN-006\2025-12_CEO-CAN-006_daily.csv
2026-05-28 05:16:04         27,646  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-CAN-006\2026-04_CEO-CAN-006_daily.csv
2026-05-28 05:16:05        374,856  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-CAN-006\CEO-CAN-006_calibration_2025Q3.pdf
2026-05-28 05:16:06         24,144  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-CAN-007\2025-12_CEO-CAN-007_daily.csv
2026-05-28 05:16:08          9,826  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-CAN-007\2026-01_CEO-CAN-007_daily.csv
2026-05-28 05:16:09         32,638  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-CAN-009\2025-12_CEO-CAN-009_daily.csv
2026-05-28 05:16:11         15,665  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-CAN-010\2025-12_CEO-CAN-010_daily.csv
2026-05-28 05:16:12         26,524  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-CAN-010\2026-02_CEO-CAN-010_daily.csv
2026-05-28 05:16:14         11,174  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-MAU-001\2025-12_CEO-MAU-001_daily.csv
2026-05-28 05:16:15         29,472  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-MAU-001\2026-03_CEO-MAU-001_daily.csv
2026-05-28 05:16:17         34,799  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-MAU-001\2026-04_CEO-MAU-001_daily.csv
2026-05-28 05:16:18         14,940  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-MAU-002\2025-12_CEO-MAU-002_daily.csv
2026-05-28 05:16:20         38,348  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-MAU-002\2026-04_CEO-MAU-002_daily.csv
2026-05-28 05:16:21         23,316  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-MAU-003\2026-02_CEO-MAU-003_daily.csv
2026-05-28 05:16:23         21,599  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-MAU-004\2026-01_CEO-MAU-004_daily.csv
2026-05-28 05:16:24         13,534  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-MAU-004\2026-02_CEO-MAU-004_daily.csv
2026-05-28 05:16:25         17,020  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-MAU-004\2026-03_CEO-MAU-004_daily.csv
2026-05-28 05:16:27        428,753  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-MAU-004\CEO-MAU-004_calibration_2025Q4.pdf
2026-05-28 05:16:28        458,069  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-MAU-005\CEO-MAU-005_calibration_2025Q3.pdf
2026-05-28 05:16:30          8,716  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-MAU-006\2026-01_CEO-MAU-006_daily.csv
2026-05-28 05:16:31         26,400  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-MAU-006\2026-03_CEO-MAU-006_daily.csv
2026-05-28 05:16:32         12,435  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-MAU-006\2026-04_CEO-MAU-006_daily.csv
2026-05-28 05:16:34         15,344  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-MAU-007\2026-04_CEO-MAU-007_daily.csv
2026-05-28 05:16:36         22,056  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-MAU-008\2025-12_CEO-MAU-008_daily.csv
2026-05-28 05:16:37         24,042  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-MAU-008\2026-01_CEO-MAU-008_daily.csv
2026-05-28 05:16:39        503,905  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-MAU-008\CEO-MAU-008_calibration_2026Q1.pdf
2026-05-28 05:16:41         36,854  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-MAU-009\2026-02_CEO-MAU-009_daily.csv
2026-05-28 05:16:42         19,332  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-MAU-009\2026-03_CEO-MAU-009_daily.csv
2026-05-28 05:16:44        190,459  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-MAU-009\CEO-MAU-009_calibration_2025Q3.pdf
2026-05-28 05:16:46         37,746  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-MAU-010\2026-03_CEO-MAU-010_daily.csv
2026-05-28 05:16:47         14,331  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-MAU-011\2026-01_CEO-MAU-011_daily.csv
2026-05-28 05:16:48         15,494  \\AMT-FS01\Customers\Cankton Energy\Meter files\CEO-MAU-012\2026-03_CEO-MAU-012_daily.csv
2026-05-28 05:16:50        734,545  \\AMT-FS01\Customers\Cankton Energy\Statements\2025-12_statement_final.pdf
2026-05-28 05:16:51      1,088,099  \\AMT-FS01\Customers\Cankton Energy\Statements\2025-12_statement_final.xlsx
2026-05-28 05:16:52        423,327  \\AMT-FS01\Customers\Cankton Energy\Statements\2026-01_statement_final.pdf
2026-05-28 05:16:53      1,586,478  \\AMT-FS01\Customers\Cankton Energy\Statements\2026-01_statement_final.xlsx
2026-05-28 05:16:55        387,371  \\AMT-FS01\Customers\Cankton Energy\Statements\2026-02_statement_final.pdf
2026-05-28 05:16:56      1,625,764  \\AMT-FS01\Customers\Cankton Energy\Statements\2026-02_statement_final.xlsx
2026-05-28 05:16:58        417,297  \\AMT-FS01\Customers\Cankton Energy\Statements\2026-03_statement_final.pdf
2026-05-28 05:16:59        748,450  \\AMT-FS01\Customers\Cankton Energy\Statements\2026-03_statement_final.xlsx
2026-05-28 05:17:00        820,578  \\AMT-FS01\Customers\Cankton Energy\Statements\2026-04_statement_final.pdf
2026-05-28 05:17:01      1,537,716  \\AMT-FS01\Customers\Cankton Energy\Statements\2026-04_statement_final.xlsx
2026-05-28 05:17:02         84,038  \\AMT-FS01\Customers\Mermentau Gathering\Comms\MGS_interconnection_settings_2024.docx
2026-05-28 05:17:04      4,168,673  \\AMT-FS01\Customers\Mermentau Gathering\Comms\MGS_radio_path_study_2022.pdf
2026-05-28 05:17:05         29,502  \\AMT-FS01\Customers\Mermentau Gathering\Comms\MGS_RTU_access_codes_rev7.xlsx
2026-05-28 05:17:07         33,069  \\AMT-FS01\Customers\Mermentau Gathering\Contacts.xlsx
2026-05-28 05:17:08      1,130,313  \\AMT-FS01\Customers\Mermentau Gathering\Contract\MSA_signed.pdf
2026-05-28 05:17:10         39,186  \\AMT-FS01\Customers\Mermentau Gathering\Meter files\MGS-CRE-003\2026-01_MGS-CRE-003_daily.csv
2026-05-28 05:17:11         15,838  \\AMT-FS01\Customers\Mermentau Gathering\Meter files\MGS-CRE-003\2026-03_MGS-CRE-003_daily.csv
2026-05-28 05:17:12         40,885  \\AMT-FS01\Customers\Mermentau Gathering\Meter files\MGS-CRE-004\2025-12_MGS-CRE-004_daily.csv
2026-05-28 05:17:13         40,355  \\AMT-FS01\Customers\Mermentau Gathering\Meter files\MGS-CRE-004\2026-03_MGS-CRE-004_daily.csv
2026-05-28 05:17:14        429,176  \\AMT-FS01\Customers\Mermentau Gathering\Meter files\MGS-CRE-005\MGS-CRE-005_calibration_2026Q1.pdf
2026-05-28 05:17:16         23,967  \\AMT-FS01\Customers\Mermentau Gathering\Meter files\MGS-CRE-006\2026-02_MGS-CRE-006_daily.csv
2026-05-28 05:17:17         29,954  \\AMT-FS01\Customers\Mermentau Gathering\Meter files\MGS-CRE-006\2026-04_MGS-CRE-006_daily.csv
2026-05-28 05:17:19         11,311  \\AMT-FS01\Customers\Mermentau Gathering\Meter files\MGS-CRE-007\2026-02_MGS-CRE-007_daily.csv
2026-05-28 05:17:20         23,581  \\AMT-FS01\Customers\Mermentau Gathering\Meter files\MGS-CRE-008\2025-12_MGS-CRE-008_daily.csv
2026-05-28 05:17:21         27,052  \\AMT-FS01\Customers\Mermentau Gathering\Meter files\MGS-CRE-008\2026-02_MGS-CRE-008_daily.csv
2026-05-28 05:17:23        595,336  \\AMT-FS01\Customers\Mermentau Gathering\Meter files\MGS-CRE-008\MGS-CRE-008_calibration_2026Q1.pdf
2026-05-28 05:17:24         35,895  \\AMT-FS01\Customers\Mermentau Gathering\Meter files\MGS-CRE-009\2026-04_MGS-CRE-009_daily.csv
2026-05-28 05:17:25        308,935  \\AMT-FS01\Customers\Mermentau Gathering\Meter files\MGS-CRE-011\MGS-CRE-011_calibration_2025Q4.pdf
2026-05-28 05:17:26         26,281  \\AMT-FS01\Customers\Mermentau Gathering\Meter files\MGS-CRE-012\2026-01_MGS-CRE-012_daily.csv
2026-05-28 05:17:27         20,924  \\AMT-FS01\Customers\Mermentau Gathering\Meter files\MGS-CRE-015\2025-12_MGS-CRE-015_daily.csv
2026-05-28 05:17:29         14,458  \\AMT-FS01\Customers\Mermentau Gathering\Meter files\MGS-GCH-002\2025-12_MGS-GCH-002_daily.csv
2026-05-28 05:17:31        446,657  \\AMT-FS01\Customers\Mermentau Gathering\Meter files\MGS-GCH-005\MGS-GCH-005_calibration_2026Q1.pdf
2026-05-28 05:17:33        553,146  \\AMT-FS01\Customers\Mermentau Gathering\Meter files\MGS-GCH-006\MGS-GCH-006_calibration_2026Q1.pdf
2026-05-28 05:17:34         35,818  \\AMT-FS01\Customers\Mermentau Gathering\Meter files\MGS-GCH-007\2026-01_MGS-GCH-007_daily.csv
2026-05-28 05:17:36         35,831  \\AMT-FS01\Customers\Mermentau Gathering\Meter files\MGS-GCH-010\2026-02_MGS-GCH-010_daily.csv
2026-05-28 05:17:37        579,748  \\AMT-FS01\Customers\Mermentau Gathering\Meter files\MGS-GCH-012\MGS-GCH-012_calibration_2025Q4.pdf
2026-05-28 05:17:39         20,616  \\AMT-FS01\Customers\Mermentau Gathering\Meter files\MGS-GCH-014\2026-03_MGS-GCH-014_daily.csv
2026-05-28 05:17:41        382,259  \\AMT-FS01\Customers\Mermentau Gathering\Meter files\MGS-GCH-015\MGS-GCH-015_calibration_2025Q3.pdf
2026-05-28 05:17:42         38,183  \\AMT-FS01\Customers\Mermentau Gathering\Meter files\MGS-GCH-020\2026-02_MGS-GCH-020_daily.csv
2026-05-28 05:17:44         32,379  \\AMT-FS01\Customers\Mermentau Gathering\Meter files\MGS-GCH-021\2026-01_MGS-GCH-021_daily.csv
2026-05-28 05:17:46         10,230  \\AMT-FS01\Customers\Mermentau Gathering\Meter files\MGS-GUE-001\2026-02_MGS-GUE-001_daily.csv
2026-05-28 05:17:48         32,802  \\AMT-FS01\Customers\Mermentau Gathering\Meter files\MGS-GUE-002\2026-01_MGS-GUE-002_daily.csv
2026-05-28 05:17:49         11,746  \\AMT-FS01\Customers\Mermentau Gathering\Meter files\MGS-GUE-004\2026-04_MGS-GUE-004_daily.csv
2026-05-28 05:17:50         33,647  \\AMT-FS01\Customers\Mermentau Gathering\Meter files\MGS-GUE-005\2026-01_MGS-GUE-005_daily.csv
2026-05-28 05:17:52         19,054  \\AMT-FS01\Customers\Mermentau Gathering\Meter files\MGS-GUE-007\2025-12_MGS-GUE-007_daily.csv
2026-05-28 05:17:53         26,246  \\AMT-FS01\Customers\Mermentau Gathering\Meter files\MGS-GUE-009\2025-12_MGS-GUE-009_daily.csv
2026-05-28 05:17:54         33,374  \\AMT-FS01\Customers\Mermentau Gathering\Meter files\MGS-GUE-009\2026-01_MGS-GUE-009_daily.csv
2026-05-28 05:17:56         17,964  \\AMT-FS01\Customers\Mermentau Gathering\Meter files\MGS-GUE-009\2026-02_MGS-GUE-009_daily.csv
2026-05-28 05:17:57         32,963  \\AMT-FS01\Customers\Mermentau Gathering\Meter files\MGS-GUE-012\2026-02_MGS-GUE-012_daily.csv
2026-05-28 05:17:59        455,688  \\AMT-FS01\Customers\Mermentau Gathering\Meter files\MGS-GUE-012\MGS-GUE-012_calibration_2026Q1.pdf
2026-05-28 05:18:00         16,723  \\AMT-FS01\Customers\Mermentau Gathering\Meter files\MGS-GUE-013\2025-12_MGS-GUE-013_daily.csv
2026-05-28 05:18:02         36,938  \\AMT-FS01\Customers\Mermentau Gathering\Meter files\MGS-GUE-013\2026-04_MGS-GUE-013_daily.csv
2026-05-28 05:18:04         39,592  \\AMT-FS01\Customers\Mermentau Gathering\Meter files\MGS-GUE-014\2026-03_MGS-GUE-014_daily.csv
2026-05-28 05:18:05         37,660  \\AMT-FS01\Customers\Mermentau Gathering\Meter files\MGS-GUE-015\2026-04_MGS-GUE-015_daily.csv

… (the rest is in the original file)
```

## backup\_configuration.json

[Open the file](inputs/backup_configuration.json) · JSON data, 2 KB

```
{
  "exported": "2026-06-16T07:10:00-05:00",
  "exported_by": "a.drummond",
  "bucket": "amt-bkp-prod",
  "timezone": "America/Chicago",
  "access": {
    "key_id": "AMTBKP-RW-01",
    "stored_on": [
      "AMT-BKP01"
    ],
    "last_rotated": "2024-03-11",
    "status": "active"
  },
  "object_lock": {
    "mode": "compliance",
    "days": 30
  },
  "lifecycle_rules": [
    {
      "id": "to-archive",
      "enabled": true,
      "transition_after_days": 14,
      "storage_class": "ARCHIVE"
    },
    {
      "id": "expire",
      "enabled": true,
      "expire_after_days": 30,
      "counted_from": "object creation",
      "evaluated": "hourly"
    }
  ],
  "archive_retrieval": {
    "tier": "standard",
    "hours": 12,
    "copy_available_days": 7
  },
  "jobs": [
    {
      "name": "VM-NIGHTLY",
      "schedule": "daily from 01:30",
      "scope": "all production VMs",
      "format": "synthetic full, each point stands alone",
      "target": [
        "AMT-BKP01 local repository",
        "amt-bkp-prod"
      ],
      "exclusions": [
        {
          "vm": "AMT-SQL01",
          "disks": [
            "E: (data)",
            "F: (logs and local backups)"
          ],
          "reason": "covered by SQL-NATIVE"
        }
      ]
    },
    {
      "name": "SQL-NATIVE",
      "schedule": {
        "full": "Sunday 23:00",
        "differential": "daily 22:00 except Sunday",
        "log": "hourly on the hour"
      },
      "scope": [
        "FLOWDB"
      ],
      "target": [
        "F:\\SQLBackup",
        "amt-bkp-prod/sql"
      ],
      "upload": "after each backup completes, one retry"
    },
    {
      "name": "SQL-RPT",
      "schedule": "daily 23:30",
      "scope": [
        "FLOWRPT"
      ],
      "target": [
        "F:\\SQLBackup",
        "amt-bkp-prod/sql"
      ]
    }
  ],
  "last_restore_exercise": "2025-11-08"
}
```

## bucket\_inventory\_vm\_2026-06-16.csv

[Open the file](inputs/bucket_inventory_vm_2026-06-16.csv) · CSV table, 31 KB

| restore\_point\_id | vm | object\_created\_local | type | size\_gb | job\_result | storage\_class | note |
|---|---|---|---|---|---|---|---|
| RP-C23A5465 | AMT-SCADA01 | 2026-06-14 02:04:32 | Full (synthetic) | 74.3 | Success | STANDARD |   |
| RP-091560FC | AMT-DC02 | 2026-06-14 01:52:15 | Full (synthetic) | 60.8 | Success | STANDARD |   |
| RP-78BCB78E | AMT-DC01 | 2026-06-14 01:41:13 | Full (synthetic) | 87.6 | Success | STANDARD |   |
| RP-8B2FDB7F | AMT-FS01 | 2026-06-13 05:48:06 | Full (synthetic) | 2218.1 | Success | STANDARD |   |
| RP-587C575B | AMT-HIST01 | 2026-06-13 04:52:55 | Full (synthetic) | 1386.8 | Success | STANDARD |   |
| RP-902B0677 | AMT-ACCT01 | 2026-06-13 04:03:55 | Full (synthetic) | 138.9 | Success | STANDARD |   |
| RP-BB98C145 | AMT-WEB01 | 2026-06-13 03:50:48 | Full (synthetic) | 65.8 | Success | STANDARD |   |
| RP-5B52DEE2 | AMT-SFTP01 | 2026-06-13 03:41:55 | Full (synthetic) | 47.1 | Success | STANDARD |   |
| RP-92532A58 | AMT-RDS01 | 2026-06-13 03:29:04 | Full (synthetic) | 104.5 | Success | STANDARD |   |
| RP-17224FD6 | AMT-MGMT01 | 2026-06-13 03:15:21 | Full (synthetic) | 82.8 | Success | STANDARD |   |
| RP-C73AA189 | AMT-COMM01 | 2026-06-13 03:06:31 | Full (synthetic) | 57.8 | Success | STANDARD |   |
| RP-D202BF96 | AMT-MEAS01 | 2026-06-13 02:55:33 | Full (synthetic) | 96.0 | Success | STANDARD |   |
| RP-6C21A8A7 | AMT-SQL01 | 2026-06-13 02:38:54 | Full (synthetic) | 111.9 | Success | STANDARD | system disk only |
| RP-B87B0C81 | AMT-SCADA02 | 2026-06-13 02:17:30 | Full (synthetic) | 71.0 | Success | STANDARD |   |
| RP-5BF442B8 | AMT-SCADA01 | 2026-06-13 02:04:54 | Full (synthetic) | 73.8 | Success | STANDARD |   |
| RP-D82F886E | AMT-DC02 | 2026-06-13 01:52:43 | Full (synthetic) | 61.0 | Success | STANDARD |   |
| RP-4850843C | AMT-DC01 | 2026-06-13 01:41:41 | Full (synthetic) | 88.1 | Success | STANDARD |   |
| RP-586F2880 | AMT-FS01 | 2026-06-12 05:48:04 | Full (synthetic) | 2209.9 | Success | STANDARD |   |
| RP-C043B484 | AMT-HIST01 | 2026-06-12 04:52:52 | Full (synthetic) | 1385.2 | Success | STANDARD |   |
| RP-C3A5AF27 | AMT-ACCT01 | 2026-06-12 04:03:13 | Full (synthetic) | 138.8 | Success | STANDARD |   |
| RP-76BD241A | AMT-WEB01 | 2026-06-12 03:50:46 | Full (synthetic) | 65.8 | Success | STANDARD |   |
| RP-8C0FEFD9 | AMT-SFTP01 | 2026-06-12 03:41:17 | Full (synthetic) | 46.9 | Success | STANDARD |   |
| RP-F87D3549 | AMT-RDS01 | 2026-06-12 03:29:29 | Full (synthetic) | 103.4 | Success | STANDARD |   |
| RP-B22E675F | AMT-MGMT01 | 2026-06-12 03:15:16 | Full (synthetic) | 83.1 | Success | STANDARD |   |
| RP-6E19F840 | AMT-COMM01 | 2026-06-12 03:06:30 | Full (synthetic) | 58.1 | Success | STANDARD |   |
| RP-BB6093D0 | AMT-MEAS01 | 2026-06-12 02:55:31 | Full (synthetic) | 95.4 | Success | STANDARD |   |
| RP-D6A2EBD4 | AMT-SQL01 | 2026-06-12 02:38:16 | Full (synthetic) | 111.2 | Success | STANDARD | system disk only |
| RP-5E0A327B | AMT-SCADA02 | 2026-06-12 02:17:56 | Full (synthetic) | 70.7 | Success | STANDARD |   |
| RP-B6806C25 | AMT-SCADA01 | 2026-06-12 02:04:30 | Full (synthetic) | 73.6 | Success | STANDARD |   |
| RP-E587B897 | AMT-DC02 | 2026-06-12 01:52:22 | Full (synthetic) | 60.7 | Success | STANDARD |   |
| RP-EEC8C136 | AMT-DC01 | 2026-06-12 01:41:42 | Full (synthetic) | 87.6 | Success | STANDARD |   |
| RP-BB88A534 | AMT-FS01 | 2026-06-11 05:48:58 | Full (synthetic) | 2200.4 | Success | STANDARD |   |
| RP-6F323881 | AMT-HIST01 | 2026-06-11 04:52:14 | Full (synthetic) | 1391.9 | Success | STANDARD |   |
| RP-E73E1023 | AMT-ACCT01 | 2026-06-11 04:03:35 | Full (synthetic) | 138.8 | Success | STANDARD |   |
| RP-1DA43A8A | AMT-WEB01 | 2026-06-11 03:50:26 | Full (synthetic) | 65.4 | Success | STANDARD |   |
| RP-C1EF0DC7 | AMT-SFTP01 | 2026-06-11 03:41:06 | Full (synthetic) | 46.6 | Success | STANDARD |   |
| RP-009FE4A4 | AMT-RDS01 | 2026-06-11 03:29:37 | Full (synthetic) | 103.7 | Success | STANDARD |   |
| RP-B8683A84 | AMT-MGMT01 | 2026-06-11 03:15:45 | Full (synthetic) | 82.7 | Success | STANDARD |   |
| RP-AA05D55A | AMT-COMM01 | 2026-06-11 03:06:05 | Full (synthetic) | 57.8 | Success | STANDARD |   |
| RP-861932DF | AMT-MEAS01 | 2026-06-11 02:55:10 | Full (synthetic) | 95.8 | Success | STANDARD |   |
| RP-8E0F06E3 | AMT-SQL01 | 2026-06-11 02:38:13 | Full (synthetic) | 111.7 | Success | STANDARD | system disk only |
| RP-0C2BDDA1 | AMT-SCADA02 | 2026-06-11 02:17:14 | Full (synthetic) | 71.1 | Success | STANDARD |   |
| RP-51E305B5 | AMT-SCADA01 | 2026-06-11 02:04:09 | Full (synthetic) | 73.6 | Success | STANDARD |   |
| RP-A5159F2A | AMT-DC02 | 2026-06-11 01:52:00 | Full (synthetic) | 61.1 | Success | STANDARD |   |
| RP-679C6F96 | AMT-DC01 | 2026-06-11 01:41:12 | Full (synthetic) | 87.7 | Success | STANDARD |   |
| RP-A9232C14 | AMT-FS01 | 2026-06-10 05:48:05 | Full (synthetic) | 2199.2 | Success | STANDARD |   |
| RP-B19CB2EC | AMT-HIST01 | 2026-06-10 04:52:39 | Full (synthetic) | 1384.3 | Success | STANDARD |   |
| RP-512FDC12 | AMT-ACCT01 | 2026-06-10 04:03:29 | Full (synthetic) | 138.3 | Success | STANDARD |   |
| RP-0425060F | AMT-WEB01 | 2026-06-10 03:50:49 | Full (synthetic) | 65.4 | Success | STANDARD |   |
| RP-04FC5CF6 | AMT-SFTP01 | 2026-06-10 03:41:17 | Full (synthetic) | 46.7 | Success | STANDARD |   |
| RP-63162A27 | AMT-RDS01 | 2026-06-10 03:29:07 | Full (synthetic) | 103.6 | Success | STANDARD |   |
| RP-1EE9BB59 | AMT-MGMT01 | 2026-06-10 03:15:48 | Full (synthetic) | 82.3 | Success | STANDARD |   |
| RP-79E0F025 | AMT-COMM01 | 2026-06-10 03:06:21 | Full (synthetic) | 57.4 | Success | STANDARD |   |
| RP-2EC102FE | AMT-MEAS01 | 2026-06-10 02:55:54 | Full (synthetic) | 95.9 | Success | STANDARD |   |
| RP-BFBBD551 | AMT-SQL01 | 2026-06-10 02:38:49 | Full (synthetic) | 111.8 | Success | STANDARD | system disk only |
| RP-B03A945F | AMT-SCADA02 | 2026-06-10 02:17:39 | Full (synthetic) | 70.5 | Success | STANDARD |   |
| RP-0C9AFE8E | AMT-SCADA01 | 2026-06-10 02:04:21 | Full (synthetic) | 73.7 | Success | STANDARD |   |
| RP-A26C906B | AMT-DC02 | 2026-06-10 01:52:44 | Full (synthetic) | 60.5 | Success | STANDARD |   |
| RP-9D80EC97 | AMT-DC01 | 2026-06-10 01:41:00 | Full (synthetic) | 87.3 | Success | STANDARD |   |

… (320 more rows in the original file)

## field\_change\_tickets\_2026-04-01\_to\_06-13.csv

[Open the file](inputs/field_change_tickets_2026-04-01_to_06-13.csv) · CSV table, 9 KB

| ticket | work\_done\_local | closed\_local | meter\_id | item | old\_value | new\_value | crew | note |
|---|---|---|---|---|---|---|---|---|
| FT-26-1188 | 2026-04-01 10:20 | 2026-04-01 14:16 | MGS-GUE-005 | Orifice bore (in) | 1.125 | 0.875 | Crew 1 | Plate change |
| FT-26-1190 | 2026-04-01 12:20 | 2026-04-01 15:09 | MGS-PEC-006 | Orifice bore (in) | 1.750 | 1.625 | Crew 2 | Annual inspection |
| FT-26-1193 | 2026-04-03 07:30 | 2026-04-03 12:45 | CEO-CAN-009 | Orifice bore (in) | 2.500 | 2.375 | Crew 4 | Annual inspection |
| FT-26-1197 | 2026-04-06 07:00 | 2026-04-06 11:18 | MGS-PEC-010 | Solar panel |   | 30W | Crew 2 |   |
| FT-26-1200 | 2026-04-06 07:45 | 2026-04-06 13:19 | SLM-KAP-011 | Battery |   | 12V 35Ah | Crew 4 |   |
| FT-26-1202 | 2026-04-06 09:50 | 2026-04-06 14:51 | MGS-PEC-002 | Solar panel |   | 30W | Crew 2 |   |
| FT-26-1205 | 2026-04-07 09:00 | 2026-04-07 11:15 | SLM-KAP-007 | Orifice bore (in) | 1.750 | 1.875 | Crew 1 | Annual inspection |
| FT-26-1208 | 2026-04-07 11:00 | 2026-04-07 12:12 | SLM-MIL-007 | Calibration check |   | As found within 0.25% | Crew 1 | No adjustment |
| FT-26-1211 | 2026-04-08 11:45 | 2026-04-08 15:23 | MGS-LAC-008 | Calibration check |   | As found within 0.25% | Crew 2 | No adjustment |
| FT-26-1215 | 2026-04-10 07:20 | 2026-04-10 12:50 | MGS-LAC-013 | Gas composition | SG 0.6151 | SG 0.5857 | Crew 2 | New C6+ analysis |
| FT-26-1218 | 2026-04-13 08:50 | 2026-04-13 11:13 | CEO-CAN-001 | Orifice bore (in) | 1.625 | 1.375 | Crew 4 |   |
| FT-26-1221 | 2026-04-13 11:20 | 2026-04-13 17:04 | MGS-CRE-012 | Battery |   | 12V 18Ah | Crew 2 |   |
| FT-26-1224 | 2026-04-13 12:10 | 2026-04-13 17:43 | MGS-CRE-007 | Calibration check |   | As found within 0.25% | Crew 2 | No adjustment |
| FT-26-1227 | 2026-04-14 11:20 | 2026-04-14 13:35 | CEO-CAN-002 | Calibration check |   | As found within 0.25% | Crew 1 | No adjustment |
| FT-26-1229 | 2026-04-20 12:30 | 2026-04-20 14:35 | SLM-KAP-012 | Battery |   | 12V 18Ah | Crew 4 |   |
| FT-26-1233 | 2026-04-21 12:20 | 2026-04-21 16:40 | BPC-BOS-005 | Orifice bore (in) | 2.125 | 2.250 | Crew 2 | Annual inspection |
| FT-26-1236 | 2026-04-23 07:30 | 2026-04-23 09:40 | BPC-CHP-012 | Orifice bore (in) | 1.625 | 1.375 | Crew 4 | Annual inspection |
| FT-26-1238 | 2026-04-23 10:10 | 2026-04-23 15:25 | MGS-PEC-014 | Gas composition | SG 0.6001 | SG 0.6280 | Crew 2 | New C6+ analysis |
| FT-26-1241 | 2026-04-23 11:10 | 2026-04-23 15:48 | BPC-CHP-006 | Gas composition | SG 0.5935 | SG 0.5911 | Crew 2 | New C6+ analysis |
| FT-26-1245 | 2026-04-24 11:45 | 2026-04-24 17:07 | MGS-CRE-003 | Calibration check |   | As found within 0.25% | Crew 3 | No adjustment |
| FT-26-1248 | 2026-04-27 11:10 | 2026-04-27 12:56 | SLM-MIL-011 | Solar panel |   | 20W | Crew 2 |   |
| FT-26-1251 | 2026-04-28 08:30 | 2026-04-28 14:06 | MGS-GCH-006 | Battery |   | 12V 35Ah | Crew 2 |   |
| FT-26-1253 | 2026-04-29 11:30 | 2026-04-29 12:42 | SLM-MIL-003 | Gas composition | SG 0.6065 | SG 0.6208 | Crew 4 | New C6+ analysis |
| FT-26-1256 | 2026-04-30 12:30 | 2026-04-30 15:24 | BPC-BOS-018 | Orifice bore (in) | 1.500 | 1.625 | Crew 3 | Annual inspection |
| FT-26-1260 | 2026-04-30 10:10 | 2026-04-30 15:52 | SLM-MIL-015 | Calibration check |   | As found within 0.25% | Crew 2 | No adjustment |
| FT-26-1263 | 2026-05-01 08:10 | 2026-05-01 14:05 | BPC-BOS-004 | Gas composition | SG 0.5999 | SG 0.5836 | Crew 2 | New C6+ analysis |
| FT-26-1266 | 2026-05-04 11:30 | 2026-05-04 14:44 | BPC-BOS-009 | Gas composition | SG 0.6018 | SG 0.5976 | Crew 4 | New C6+ analysis |
| FT-26-1268 | 2026-05-06 07:20 | 2026-05-06 12:14 | MGS-LAC-004 | Gas composition | SG 0.5810 | SG 0.5989 | Crew 4 | New C6+ analysis |
| FT-26-1271 | 2026-05-06 10:10 | 2026-05-06 12:56 | MGS-GUE-008 | Gas composition | SG 0.5806 | SG 0.6024 | Crew 1 | New C6+ analysis |
| FT-26-1274 | 2026-05-07 08:45 | 2026-05-07 11:38 | BPC-CHP-002 | Calibration check |   | As found within 0.25% | Crew 1 | No adjustment |
| FT-26-1277 | 2026-05-08 07:20 | 2026-05-08 11:59 | BPC-CHP-005 | Orifice bore (in) | 1.375 | 1.250 | Crew 3 | Plate change |
| FT-26-1280 | 2026-05-08 09:00 | 2026-05-08 14:36 | SLM-KAP-014 | Orifice bore (in) | 1.500 | 1.250 | Crew 1 |   |
| FT-26-1284 | 2026-05-12 10:15 | 2026-05-12 11:46 | CEO-MAU-008 | Battery |   | 12V 35Ah | Crew 1 |   |
| FT-26-1286 | 2026-05-12 10:45 | 2026-05-12 12:12 | BPC-BOS-013 | Gas composition | SG 0.5836 | SG 0.6031 | Crew 4 | New C6+ analysis |
| FT-26-1289 | 2026-05-13 08:10 | 2026-05-13 11:00 | MGS-GUE-015 | Calibration check |   | As found within 0.25% | Crew 2 | No adjustment |
| FT-26-1293 | 2026-05-15 12:20 | 2026-05-15 13:38 | MGS-GCH-018 | Gas composition | SG 0.6120 | SG 0.6195 | Crew 3 | New C6+ analysis |
| FT-26-1295 | 2026-05-15 11:30 | 2026-05-15 13:51 | SLM-KAP-022 | Orifice bore (in) | 1.000 | 1.125 | Crew 4 | Plate change |
| FT-26-1298 | 2026-05-15 12:50 | 2026-05-15 16:16 | BPC-BOS-001 | Calibration check |   | As found within 0.25% | Crew 3 | No adjustment |
| FT-26-1302 | 2026-05-21 09:30 | 2026-05-21 11:10 | MGS-GCH-002 | Battery |   | 12V 35Ah | Crew 3 |   |
| FT-26-1304 | 2026-05-20 14:10 | 2026-05-26 07:50 | BPC-BOS-007 | Orifice bore (in) | 1.500 | 1.625 | Crew 2 | Ticket held for witness signature |
| FT-26-1308 | 2026-05-26 09:00 | 2026-05-26 11:45 | SLM-KAP-024 | New meter commissioned |   |   | Crew 2 | Added to host table |
| FT-26-1310 | 2026-05-26 13:00 | 2026-05-26 16:20 | MGS-CRE-015 | New meter commissioned |   |   | Crew 2 | Added to host table |
| FT-26-1313 | 2026-05-26 10:30 | 2026-05-27 08:12 | MGS-LAC-007 | Orifice bore (in) | 1.250 | 1.500 | Crew 4 | Plate change, low DP |
| FT-26-1316 | 2026-05-27 08:10 | 2026-05-27 12:44 | MGS-LAC-021 | Gas composition | SG 0.6217 | SG 0.6226 | Crew 2 | New C6+ analysis |
| FT-26-1320 | 2026-05-27 09:30 | 2026-05-27 13:16 | BPC-BOS-002 | Calibration check |   | As found within 0.25% | Crew 2 | No adjustment |
| FT-26-1322 | 2026-05-28 08:50 | 2026-05-28 10:18 | BPC-BOS-011 | Solar panel |   | 20W | Crew 3 |   |
| FT-26-1325 | 2026-05-28 09:05 | 2026-05-28 14:09 | SLM-KAP-006 | Orifice bore (in) | 2.250 | 2.000 | Crew 4 |   |
| FT-26-1328 | 2026-05-28 09:50 | 2026-05-28 15:07 | CEO-MAU-001 | Calibration check |   | As found within 0.25% | Crew 4 | No adjustment |
| FT-26-1332 | 2026-05-29 07:10 | 2026-05-29 08:48 | CEO-CAN-007 | Gas composition | SG 0.6063 | SG 0.6154 | Crew 1 | New C6+ analysis |
| FT-26-1334 | 2026-05-29 10:50 | 2026-05-29 15:45 | MGS-CRE-013 | Gas composition | SG 0.6357 | SG 0.6038 | Crew 3 | New C6+ analysis |
| FT-26-1338 | 2026-06-01 09:40 | 2026-06-01 12:11 | CEO-MAU-009 | Orifice bore (in) | 0.750 | 0.875 | Crew 1 |   |
| FT-26-1340 | 2026-06-01 11:15 | 2026-06-01 13:18 | MGS-CRE-009 | Calibration check |   | As found within 0.25% | Crew 2 | No adjustment |
| FT-26-1343 | 2026-06-01 08:45 | 2026-06-01 13:57 | MGS-GCH-012 | Calibration check |   | As found within 0.25% | Crew 1 | No adjustment |
| FT-26-1346 | 2026-06-02 08:20 | 2026-06-02 10:05 | SLM-MIL-013 | Solar panel |   | 20W | Crew 2 |   |
| FT-26-1349 | 2026-06-02 09:00 | 2026-06-02 13:48 | MGS-GUE-012 | EFM replaced | Kestrel FC-3 | Kestrel FC-9 | Crew 4 | Board failure. Old unit scrapped, history pulled first |
| FT-26-1352 | 2026-06-02 11:00 | 2026-06-02 15:31 | MGS-PEC-003 | Orifice bore (in) | 1.750 | 2.000 | Crew 2 | Plate nicked, next size up on truck |
| FT-26-1355 | 2026-06-03 09:45 | 2026-06-03 12:01 | MGS-CRE-006 | Battery |   | 12V 18Ah | Crew 2 |   |
| FT-26-1359 | 2026-06-03 11:15 | 2026-06-03 12:33 | SLM-KAP-019 | Calibration check |   | As found within 0.25% | Crew 4 | No adjustment |
| FT-26-1362 | 2026-06-03 10:20 | 2026-06-03 14:30 | MGS-GCH-017 | EFM replaced | Kestrel FC-9 | Kestrel FC-3 | Crew 4 | Loaner unit in place until FC-9 back from repair |

… (23 more rows in the original file)

## meter\_register\_2026-05-29.xlsx

[Open the file](inputs/meter_register_2026-05-29.xlsx) · Excel workbook, 18 KB

**Sheet: Meters**

| Meter register. Exported 2026-05-29 for the May close. |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Meter ID | Station | Customer | Field area | Service | Poll path | EFM model | Log interval (min) | Host-managed table (HM) | Meter tube ID (in) | Orifice bore (in) | Installed |
| MGS-LAC-001 | Sonnier No. 4 | Mermentau Gathering System | Lacassine | Custody | MGS interconnection | Kestrel FC-9 | 30 | N | 6.065 | 2.125 | 2024-07-15 |
| MGS-LAC-002 | Lacassine CDP 7 | Mermentau Gathering System | Lacassine | Custody | MGS interconnection | Kestrel FC-9 | 60 | Y | 4.026 | 2.125 | 2019-09-06 |
| MGS-LAC-003 | Breaux No. 8 | Mermentau Gathering System | Lacassine | Custody | MGS interconnection | Kestrel FC-9 | 15 | Y | 4.026 | 2.125 | 2021-01-05 |
| MGS-LAC-004 | Stelly et al 5 | Mermentau Gathering System | Lacassine | Custody | MGS interconnection | Kestrel FC-9 | 60 | N | 2.067 | 0.75 | 2020-06-05 |
| MGS-LAC-005 | Primeaux Unit 8 | Mermentau Gathering System | Lacassine | Custody | MGS interconnection | Kestrel FC-9 | 60 | N | 4.026 | 1.5 | 2023-02-05 |
| MGS-LAC-006 | Guidry D-7 | Mermentau Gathering System | Lacassine | Custody | MGS interconnection | Kestrel FC-9 | 15 | N | 3.068 | 1.25 | 2022-10-21 |
| MGS-LAC-007 | Landry D-12 | Mermentau Gathering System | Lacassine | Check | MGS interconnection | Kestrel FC-9 | 60 | Y | 3.068 | 1.5 | 2015-09-05 |
| MGS-LAC-008 | Robichaux et al 3 | Mermentau Gathering System | Lacassine | Custody | MGS interconnection | Kestrel FC-9 | 60 | N | 2.067 | 1 | 2024-02-19 |
| MGS-LAC-009 | Boudreaux No. 3 | Mermentau Gathering System | Lacassine | Custody | MGS interconnection | Kestrel FC-9 | 30 | Y | 2.067 | 1 | 2023-03-06 |
| MGS-LAC-010 | Mouton Unit 2 | Mermentau Gathering System | Lacassine | Custody | MGS interconnection | Kestrel FC-9 | 60 | N | 4.026 | 2.375 | 2015-04-02 |
| MGS-LAC-011 | Savoie Unit 2 | Mermentau Gathering System | Lacassine | Custody | MGS interconnection | Kestrel FC-9 | 15 | N | 3.068 | 1.125 | 2022-08-04 |
| MGS-LAC-012 | Guilbeau A-5 | Mermentau Gathering System | Lacassine | Custody | MGS interconnection | Kestrel FC-9 | 60 | Y | 3.068 | 1.125 | 2024-04-23 |
| MGS-LAC-013 | Castille D-9 | Mermentau Gathering System | Lacassine | Check | MGS interconnection | Kestrel FC-9 | 60 | N | 3.068 | 1.25 | 2020-06-07 |
| MGS-LAC-014 | Meaux B-6 | Mermentau Gathering System | Lacassine | Custody | MGS interconnection | Kestrel FC-9 | 30 | Y | 2.067 | 0.75 | 2024-12-02 |
| MGS-LAC-015 | Castille et al 2 | Mermentau Gathering System | Lacassine | Custody | MGS interconnection | Kestrel FC-9 | 60 | N | 2.067 | 0.75 | 2018-04-13 |
| MGS-LAC-016 | Boudreaux C-3 | Mermentau Gathering System | Lacassine | Custody | MGS interconnection | Kestrel FC-9 | 60 | Y | 2.067 | 0.625 | 2018-05-19 |
| MGS-LAC-017 | Stelly et al 3 | Mermentau Gathering System | Lacassine | Custody | MGS interconnection | Kestrel FC-9 | 60 | Y | 4.026 | 1.875 | 2024-11-11 |
| MGS-LAC-018 | Breaux D-8 | Mermentau Gathering System | Lacassine | Custody | MGS interconnection | Kestrel FC-9 | 60 | Y | 4.026 | 2 | 2017-06-01 |
| MGS-LAC-019 | Stelly Unit 1 | Mermentau Gathering System | Lacassine | Custody | MGS interconnection | Kestrel FC-9 | 60 | N | 4.026 | 2 | 2015-07-27 |
| MGS-LAC-020 | Vincent B-1 | Mermentau Gathering System | Lacassine | Custody | MGS interconnection | Kestrel FC-9 | 15 | Y | 2.067 | 1 | 2017-06-18 |
| MGS-LAC-021 | Faulk No. 8 | Mermentau Gathering System | Lacassine | Custody | MGS interconnection | Kestrel FC-9 | 60 | N | 3.068 | 1.625 | 2016-01-20 |
| MGS-LAC-022 | Richard A-8 | Mermentau Gathering System | Lacassine | Custody | MGS interconnection | Kestrel FC-9 | 60 | N | 3.068 | 1.5 | 2024-02-02 |
| MGS-PEC-001 | Meaux et al 4 | Mermentau Gathering System | Pecan Island | Custody | MGS interconnection | Kestrel FC-9 | 60 | N | 4.026 | 1.875 | 2018-07-16 |
| MGS-PEC-002 | Thibodeaux B-1 | Mermentau Gathering System | Pecan Island | Custody | MGS interconnection | Kestrel FC-9 | 60 | Y | 4.026 | 1.75 | 2020-10-09 |
| MGS-PEC-003 | Nunez B-1 | Mermentau Gathering System | Pecan Island | Custody | MGS interconnection | Kestrel FC-9 | 60 | Y | 4.026 | 1.75 | 2022-07-22 |
| MGS-PEC-004 | Castille D-2 | Mermentau Gathering System | Pecan Island | Custody | MGS interconnection | Kestrel FC-9 | 60 | Y | 3.068 | 1.25 | 2019-11-23 |
| MGS-PEC-005 | LeBlanc Unit 9 | Mermentau Gathering System | Pecan Island | Check | MGS interconnection | Orbit 100 | 60 | N | 3.068 | 1.625 | 2004-07-18 |
| MGS-PEC-006 | Hebert Unit 5 | Mermentau Gathering System | Pecan Island | Check | MGS interconnection | Kestrel FC-9 | 60 | Y | 3.068 | 1.625 | 2016-12-24 |
| MGS-PEC-007 | Hebert C-6 | Mermentau Gathering System | Pecan Island | Custody | MGS interconnection | Kestrel FC-9 | 60 | Y | 2.067 | 1 | 2016-08-07 |
| MGS-PEC-008 | Dugas No. 9 | Mermentau Gathering System | Pecan Island | Custody | MGS interconnection | Kestrel FC-9 | 60 | N | 6.065 | 2.75 | 2015-11-26 |
| MGS-PEC-009 | Theriot et al 2 | Mermentau Gathering System | Pecan Island | Custody | MGS interconnection | Kestrel FC-9 | 60 | Y | 4.026 | 2.375 | 2020-03-24 |
| MGS-PEC-010 | Boudreaux Unit 5 | Mermentau Gathering System | Pecan Island | Custody | MGS interconnection | Kestrel FC-9 | 60 | Y | 4.026 | 1.5 | 2019-02-11 |
| MGS-PEC-011 | Faulk B-13 | Mermentau Gathering System | Pecan Island | Custody | MGS interconnection | Kestrel FC-9 | 60 | N | 6.065 | 2.125 | 2024-11-11 |
| MGS-PEC-012 | Savoie et al 5 | Mermentau Gathering System | Pecan Island | Check | MGS interconnection | Orbit 100 | 60 | Y | 2.067 | 0.875 | 2004-01-24 |
| MGS-PEC-013 | Robichaux et al 1 | Mermentau Gathering System | Pecan Island | Custody | MGS interconnection | Kestrel FC-9 | 60 | N | 4.026 | 1.375 | 2019-07-07 |
| MGS-PEC-014 | Theriot Unit 4 | Mermentau Gathering System | Pecan Island | Custody | MGS interconnection | Kestrel FC-9 | 60 | N | 2.067 | 0.875 | 2018-04-13 |
| MGS-GCH-001 | Grand Chenier CDP 8 | Mermentau Gathering System | Grand Chenier | Custody | MGS interconnection | Kestrel FC-3 | 60 | N | 3.068 | 1.75 | 2011-05-06 |
| MGS-GCH-002 | Simon No. 8 | Mermentau Gathering System | Grand Chenier | Custody | MGS interconnection | Kestrel FC-9 | 60 | N | 3.068 | 1.25 | 2021-03-23 |
| MGS-GCH-003 | Grand Chenier CDP 6 | Mermentau Gathering System | Grand Chenier | Custody | MGS interconnection | Kestrel FC-5 | 60 | Y | 3.068 | 1.875 | 2014-07-06 |
| MGS-GCH-004 | Guilbeau et al 3 | Mermentau Gathering System | Grand Chenier | Check | MGS interconnection | Kestrel FC-9 | 60 | Y | 2.067 | 0.75 | 2021-08-25 |
| MGS-GCH-005 | Robichaux et al 4 | Mermentau Gathering System | Grand Chenier | Check | MGS interconnection | Kestrel FC-3 | 60 | N | 4.026 | 1.5 | 2014-02-05 |
| MGS-GCH-006 | Landry A-7 | Mermentau Gathering System | Grand Chenier | Custody | MGS interconnection | Kestrel FC-9 | 60 | N | 4.026 | 2.125 | 2024-11-19 |
| MGS-GCH-007 | Castille B-13 | Mermentau Gathering System | Grand Chenier | Custody | MGS interconnection | Kestrel FC-9 | 60 | Y | 4.026 | 2 | 2024-11-15 |
| MGS-GCH-008 | Nunez C-10 | Mermentau Gathering System | Grand Chenier | Custody | MGS interconnection | Kestrel FC-5 | 60 | Y | 3.068 | 1.625 | 2011-03-05 |
| MGS-GCH-009 | Thibodeaux No. 1 | Mermentau Gathering System | Grand Chenier | Custody | MGS interconnection | Kestrel FC-3 | 60 | N | 4.026 | 1.25 | 2008-01-07 |
| MGS-GCH-010 | Castille C-2 | Mermentau Gathering System | Grand Chenier | Custody | MGS interconnection | Kestrel FC-9 | 60 | Y | 2.067 | 0.875 | 2018-11-16 |
| MGS-GCH-011 | Doucet D-3 | Mermentau Gathering System | Grand Chenier | Custody | MGS interconnection | Kestrel FC-9 | 60 | Y | 4.026 | 1.25 | 2017-02-21 |
| MGS-GCH-012 | Savoie C-6 | Mermentau Gathering System | Grand Chenier | Check | MGS interconnection | Kestrel FC-9 | 60 | N | 4.026 | 1.375 | 2017-02-17 |
| MGS-GCH-013 | Vincent No. 9 | Mermentau Gathering System | Grand Chenier | Custody | MGS interconnection | Kestrel FC-3 | 60 | N | 4.026 | 1.875 | 2014-03-10 |
| MGS-GCH-014 | Stelly Unit 2 | Mermentau Gathering System | Grand Chenier | Check | MGS interconnection | Kestrel FC-9 | 60 | N | 6.065 | 2 | 2024-10-19 |
| MGS-GCH-015 | Dugas D-4 | Mermentau Gathering System | Grand Chenier | Custody | MGS interconnection | Kestrel FC-9 | 60 | Y | 3.068 | 1 | 2024-10-08 |
| MGS-GCH-016 | Trahan et al 3 | Mermentau Gathering System | Grand Chenier | Custody | MGS interconnection | Kestrel FC-9 | 60 | N | 4.026 | 1.5 | 2018-05-07 |
| MGS-GCH-017 | Sonnier No. 9 | Mermentau Gathering System | Grand Chenier | Custody | MGS interconnection | Kestrel FC-9 | 60 | N | 4.026 | 1.5 | 2018-09-26 |
| MGS-GCH-018 | Castille B-3 | Mermentau Gathering System | Grand Chenier | Custody | MGS interconnection | Kestrel FC-9 | 60 | N | 4.026 | 2 | 2019-09-27 |
| MGS-GCH-019 | Simon Unit 9 | Mermentau Gathering System | Grand Chenier | Custody | MGS interconnection | Kestrel FC-3 | 60 | N | 2.067 | 1.125 | 2010-04-18 |
| MGS-GCH-020 | Nunez No. 7 | Mermentau Gathering System | Grand Chenier | Custody | MGS interconnection | Kestrel FC-9 | 30 | N | 4.026 | 1.375 | 2018-06-03 |
| MGS-GCH-021 | Boudreaux et al 3 | Mermentau Gathering System | Grand Chenier | Check | MGS interconnection | Kestrel FC-9 | 60 | Y | 3.068 | 1.25 | 2015-08-01 |
| MGS-CRE-001 | Comeaux et al 3 | Mermentau Gathering System | Creole | Check | MGS interconnection | Kestrel FC-9 | 60 | N | 4.026 | 1.5 | 2015-10-06 |

… (126 more rows in the original file)

**Sheet: EFM history**

| Circular buffer. One record is written per log interval; when the buffer is full the oldest record is overwritten. |   |   |   |
|---|---|---|---|
| Changing the log interval clears the buffer. Memory is fixed; it cannot be extended in the field. |   |   |   |
| EFM model | Interval records held | Local port | Remarks |
| Orbit 100 | 168 | RS-232 | Oldest units in service. No card slot. |
| Kestrel FC-3 | 240 | RS-232 |   |
| Kestrel FC-5 | 384 | RS-232 / USB |   |
| Kestrel FC-9 | 840 | USB / Ethernet | Standard since 2015 |

## poll\_status\_2026-06-13\_0630.csv

[Open the file](inputs/poll_status_2026-06-13_0630.csv) · CSV table, 9 KB

| meter\_id | poll\_path | status | history\_complete\_through\_local | consecutive\_failed\_polls | last\_error |
|---|---|---|---|---|---|
| BPC-BOS-001 | Cellular | OK | 2026-06-13 06:00 | 0 |   |
| BPC-BOS-002 | Cellular | OK | 2026-06-13 05:00 | 1 |   |
| BPC-BOS-003 | Cellular | OK | 2026-06-13 06:00 | 0 |   |
| BPC-BOS-004 | Cellular | OK | 2026-06-13 06:00 | 0 |   |
| BPC-BOS-005 | Cellular | OK | 2026-06-13 05:00 | 1 |   |
| BPC-BOS-006 | Cellular | OK | 2026-06-13 06:00 | 0 |   |
| BPC-BOS-007 | Cellular | OK | 2026-06-13 06:00 | 0 |   |
| BPC-BOS-008 | Cellular | OK | 2026-06-13 06:00 | 0 |   |
| BPC-BOS-009 | Cellular | OK | 2026-06-13 06:00 | 0 |   |
| BPC-BOS-010 | Cellular | OK | 2026-06-13 06:00 | 0 |   |
| BPC-BOS-011 | Cellular | OK | 2026-06-13 05:00 | 1 |   |
| BPC-BOS-012 | Cellular | OK | 2026-06-13 06:00 | 0 |   |
| BPC-BOS-013 | Cellular | OK | 2026-06-13 06:00 | 0 |   |
| BPC-BOS-014 | Cellular | OK | 2026-06-13 06:00 | 0 |   |
| BPC-BOS-015 | Cellular | OK | 2026-06-13 06:00 | 0 |   |
| BPC-BOS-016 | Cellular | OK | 2026-06-13 06:00 | 0 |   |
| BPC-BOS-017 | Cellular | OK | 2026-06-13 06:00 | 0 |   |
| BPC-BOS-018 | Cellular | OK | 2026-06-13 05:00 | 1 |   |
| CEO-CAN-001 | Cellular | OK | 2026-06-13 06:00 | 0 |   |
| CEO-CAN-002 | Cellular | OK | 2026-06-13 05:00 | 1 |   |
| CEO-CAN-003 | Cellular | OK | 2026-06-13 06:00 | 0 |   |
| CEO-CAN-004 | Cellular | OK | 2026-06-13 06:00 | 0 |   |
| CEO-CAN-005 | Cellular | OK | 2026-06-13 06:00 | 0 |   |
| CEO-CAN-006 | Cellular | OK | 2026-06-13 06:00 | 0 |   |
| CEO-CAN-007 | Cellular | OK | 2026-06-13 06:00 | 0 |   |
| CEO-CAN-008 | Cellular | OK | 2026-06-13 06:00 | 0 |   |
| CEO-CAN-009 | Cellular | OK | 2026-06-13 06:00 | 0 |   |
| CEO-CAN-010 | Cellular | OK | 2026-06-13 06:00 | 0 |   |
| BPC-CHP-001 | Cellular | COMM FAIL | 2026-06-08 17:00 | 109 | NO CARRIER |
| BPC-CHP-002 | Cellular | OK | 2026-06-13 06:00 | 0 |   |
| BPC-CHP-003 | Cellular | OK | 2026-06-13 06:00 | 0 |   |
| BPC-CHP-004 | Cellular | COMM FAIL | 2026-06-08 17:00 | 109 | NO CARRIER |
| BPC-CHP-005 | Cellular | OK | 2026-06-13 06:00 | 0 |   |
| BPC-CHP-006 | Cellular | OK | 2026-06-13 05:00 | 1 |   |
| BPC-CHP-007 | Cellular | COMM FAIL | 2026-06-08 17:00 | 109 | NO CARRIER |
| BPC-CHP-008 | Cellular | COMM FAIL | 2026-06-08 17:00 | 109 | NO CARRIER |
| BPC-CHP-009 | Cellular | OK | 2026-06-13 06:00 | 0 |   |
| BPC-CHP-010 | Cellular | OK | 2026-06-13 06:00 | 0 |   |
| BPC-CHP-011 | Cellular | OK | 2026-06-13 06:00 | 0 |   |
| BPC-CHP-012 | Cellular | OK | 2026-06-13 06:00 | 0 |   |
| BPC-CHP-013 | Cellular | COMM FAIL | 2026-06-08 17:00 | 109 | NO CARRIER |
| BPC-CHP-014 | Cellular | OK | 2026-06-13 06:00 | 0 |   |
| BPC-CHP-015 | Cellular | OK | 2026-06-13 06:00 | 0 |   |
| MGS-CRE-001 | MGS interconnection | OK | 2026-06-13 06:00 | 0 |   |
| MGS-CRE-002 | MGS interconnection | COMM FAIL | 2026-06-08 21:00 | 105 | RADIO TIMEOUT |
| MGS-CRE-003 | MGS interconnection | OK | 2026-06-13 06:00 | 0 |   |
| MGS-CRE-004 | MGS interconnection | OK | 2026-06-13 06:00 | 0 |   |
| MGS-CRE-005 | MGS interconnection | OK | 2026-06-13 06:00 | 0 |   |
| MGS-CRE-006 | MGS interconnection | OK | 2026-06-13 06:00 | 0 |   |
| MGS-CRE-007 | MGS interconnection | OK | 2026-06-13 05:00 | 1 |   |
| MGS-CRE-008 | MGS interconnection | COMM FAIL | 2026-06-06 15:00 | 159 | RADIO TIMEOUT |
| MGS-CRE-009 | MGS interconnection | OK | 2026-06-13 06:00 | 0 |   |
| MGS-CRE-010 | MGS interconnection | OK | 2026-06-13 06:00 | 0 |   |
| MGS-CRE-011 | MGS interconnection | COMM FAIL | 2026-06-08 21:00 | 105 | RADIO TIMEOUT |
| MGS-CRE-012 | MGS interconnection | OK | 2026-06-13 06:00 | 0 |   |
| MGS-CRE-013 | MGS interconnection | OK | 2026-06-13 06:00 | 0 |   |
| MGS-CRE-014 | MGS interconnection | OK | 2026-06-13 05:00 | 1 |   |
| MGS-CRE-015 | MGS interconnection | OK | 2026-06-13 06:00 | 0 |   |
| MGS-GCH-001 | MGS interconnection | OK | 2026-06-13 06:00 | 0 |   |

… (125 more rows in the original file)

## sql\_backup\_history\_2026-05-31\_to\_06-14.csv

[Open the file](inputs/sql_backup_history_2026-05-31_to_06-14.csv) · CSV table, 70 KB

| backup\_set\_id | database\_name | type | backup\_start\_local | backup\_finish\_local | first\_lsn | last\_lsn | checkpoint\_lsn | database\_backup\_lsn | differential\_base\_lsn | is\_copy\_only | size\_gb | location | bucket\_status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 88413 | FLOWDB | LOG | 2026-05-31 00:00:03 | 2026-05-31 00:00:44 | 48211000004682700001 | 48211000010029200001 | 48211000010029200001 | 48190000004412000037 |   | 0 | 0.71 | sql/FLOWDB/log/FLOWDB\_20260531\_0000.trn | OK |
| 88414 | FLOWDB | LOG | 2026-05-31 01:00:05 | 2026-05-31 01:01:02 | 48211000010029200001 | 48211000013498200001 | 48211000013498200001 | 48190000004412000037 |   | 0 | 0.62 | sql/FLOWDB/log/FLOWDB\_20260531\_0100.trn | OK |
| 88415 | FLOWDB | LOG | 2026-05-31 02:00:02 | 2026-05-31 02:00:58 | 48211000013498200001 | 48211000015637100001 | 48211000015637100001 | 48190000004412000037 |   | 0 | 0.56 | sql/FLOWDB/log/FLOWDB\_20260531\_0200.trn | OK |
| 88416 | FLOWDB | LOG | 2026-05-31 03:00:06 | 2026-05-31 03:00:33 | 48211000015637100001 | 48211000017540500001 | 48211000017540500001 | 48190000004412000037 |   | 0 | 0.42 | sql/FLOWDB/log/FLOWDB\_20260531\_0300.trn | OK |
| 88417 | FLOWDB | LOG | 2026-05-31 04:00:05 | 2026-05-31 04:00:26 | 48211000017540500001 | 48211000022746000001 | 48211000022746000001 | 48190000004412000037 |   | 0 | 0.64 | sql/FLOWDB/log/FLOWDB\_20260531\_0400.trn | OK |
| 88418 | FLOWDB | LOG | 2026-05-31 05:00:03 | 2026-05-31 05:01:11 | 48211000022746000001 | 48211000023872200001 | 48211000023872200001 | 48190000004412000037 |   | 0 | 0.48 | sql/FLOWDB/log/FLOWDB\_20260531\_0500.trn | OK |
| 88419 | FLOWDB | LOG | 2026-05-31 06:00:02 | 2026-05-31 06:00:37 | 48211000023872200001 | 48211000025945200001 | 48211000025945200001 | 48190000004412000037 |   | 0 | 0.70 | sql/FLOWDB/log/FLOWDB\_20260531\_0600.trn | OK |
| 88420 | FLOWDB | LOG | 2026-05-31 07:00:03 | 2026-05-31 07:00:29 | 48211000025945200001 | 48211000031386500001 | 48211000031386500001 | 48190000004412000037 |   | 0 | 0.53 | sql/FLOWDB/log/FLOWDB\_20260531\_0700.trn | OK |
| 88421 | FLOWDB | LOG | 2026-05-31 08:00:06 | 2026-05-31 08:00:27 | 48211000031386500001 | 48211000033509200001 | 48211000033509200001 | 48190000004412000037 |   | 0 | 0.63 | sql/FLOWDB/log/FLOWDB\_20260531\_0800.trn | OK |
| 88422 | FLOWDB | LOG | 2026-05-31 09:00:02 | 2026-05-31 09:00:46 | 48211000033509200001 | 48211000038865100001 | 48211000038865100001 | 48190000004412000037 |   | 0 | 0.59 | sql/FLOWDB/log/FLOWDB\_20260531\_0900.trn | OK |
| 88423 | FLOWDB | LOG | 2026-05-31 10:00:05 | 2026-05-31 10:00:24 | 48211000038865100001 | 48211000042974600001 | 48211000042974600001 | 48190000004412000037 |   | 0 | 0.48 | sql/FLOWDB/log/FLOWDB\_20260531\_1000.trn | OK |
| 88424 | FLOWDB | LOG | 2026-05-31 11:00:03 | 2026-05-31 11:00:55 | 48211000042974600001 | 48211000047246900001 | 48211000047246900001 | 48190000004412000037 |   | 0 | 0.41 | sql/FLOWDB/log/FLOWDB\_20260531\_1100.trn | OK |
| 88425 | FLOWDB | LOG | 2026-05-31 12:00:06 | 2026-05-31 12:00:50 | 48211000047246900001 | 48211000052605900001 | 48211000052605900001 | 48190000004412000037 |   | 0 | 0.43 | sql/FLOWDB/log/FLOWDB\_20260531\_1200.trn | OK |
| 88426 | FLOWDB | LOG | 2026-05-31 13:00:02 | 2026-05-31 13:01:05 | 48211000052605900001 | 48211000055632500001 | 48211000055632500001 | 48190000004412000037 |   | 0 | 0.55 | sql/FLOWDB/log/FLOWDB\_20260531\_1300.trn | OK |
| 88427 | FLOWDB | LOG | 2026-05-31 14:00:01 | 2026-05-31 14:00:22 | 48211000055632500001 | 48211000059618100001 | 48211000059618100001 | 48190000004412000037 |   | 0 | 0.41 | sql/FLOWDB/log/FLOWDB\_20260531\_1400.trn | OK |
| 88428 | FLOWDB | LOG | 2026-05-31 15:00:06 | 2026-05-31 15:01:08 | 48211000059618100001 | 48211000064358500001 | 48211000064358500001 | 48190000004412000037 |   | 0 | 0.65 | sql/FLOWDB/log/FLOWDB\_20260531\_1500.trn | OK |
| 88429 | FLOWDB | LOG | 2026-05-31 16:00:03 | 2026-05-31 16:01:09 | 48211000064358500001 | 48211000066944200001 | 48211000066944200001 | 48190000004412000037 |   | 0 | 0.39 | sql/FLOWDB/log/FLOWDB\_20260531\_1600.trn | OK |
| 88430 | FLOWDB | LOG | 2026-05-31 17:00:02 | 2026-05-31 17:01:12 | 48211000066944200001 | 48211000071142300001 | 48211000071142300001 | 48190000004412000037 |   | 0 | 0.41 | sql/FLOWDB/log/FLOWDB\_20260531\_1700.trn | OK |
| 88431 | FLOWDB | LOG | 2026-05-31 18:00:04 | 2026-05-31 18:00:34 | 48211000071142300001 | 48211000076389900001 | 48211000076389900001 | 48190000004412000037 |   | 0 | 0.65 | sql/FLOWDB/log/FLOWDB\_20260531\_1800.trn | OK |
| 88432 | FLOWDB | LOG | 2026-05-31 19:00:02 | 2026-05-31 19:00:34 | 48211000076389900001 | 48211000078408300001 | 48211000078408300001 | 48190000004412000037 |   | 0 | 0.60 | sql/FLOWDB/log/FLOWDB\_20260531\_1900.trn | OK |
| 88433 | FLOWDB | LOG | 2026-05-31 20:00:02 | 2026-05-31 20:00:43 | 48211000078408300001 | 48211000082549400001 | 48211000082549400001 | 48190000004412000037 |   | 0 | 0.43 | sql/FLOWDB/log/FLOWDB\_20260531\_2000.trn | OK |
| 88434 | FLOWDB | LOG | 2026-05-31 21:00:06 | 2026-05-31 21:00:51 | 48211000082549400001 | 48211000086214800001 | 48211000086214800001 | 48190000004412000037 |   | 0 | 0.53 | sql/FLOWDB/log/FLOWDB\_20260531\_2100.trn | OK |
| 88435 | FLOWDB | LOG | 2026-05-31 22:00:06 | 2026-05-31 22:00:37 | 48211000086214800001 | 48211000089495000001 | 48211000089495000001 | 48190000004412000037 |   | 0 | 0.70 | sql/FLOWDB/log/FLOWDB\_20260531\_2200.trn | OK |
| 88436 | FLOWDB | LOG | 2026-05-31 23:00:06 | 2026-05-31 23:00:52 | 48211000089495000001 | 48212000004519400001 | 48212000004519400001 | 48190000004412000037 |   | 0 | 0.69 | sql/FLOWDB/log/FLOWDB\_20260531\_2300.trn | OK |
| 88437 | FLOWDB | FULL | 2026-05-31 23:01:04 | 2026-05-31 23:52:00 | 48212000009082900001 | 48212000013958300001 | 48212000009082900037 | 48190000004412000037 |   | 0 | 594.60 | sql/FLOWDB/full/FLOWDB\_20260531.bak | OK |
| 88438 | FLOWRPT | FULL | 2026-05-31 23:30:02 | 2026-05-31 23:33:02 | 31000000000881200001 | 31000000000884000001 | 31000000000881200037 |   |   | 0 | 18.49 | sql/FLOWRPT/FLOWRPT\_20260531.bak | OK |
| 88439 | FLOWDB | LOG | 2026-06-01 00:00:06 | 2026-06-01 00:00:36 | 48212000004519400001 | 48212000016241400001 | 48212000016241400001 | 48212000009082900037 |   | 0 | 0.42 | sql/FLOWDB/log/FLOWDB\_20260601\_0000.trn | OK |
| 88440 | FLOWDB | LOG | 2026-06-01 01:00:03 | 2026-06-01 01:01:06 | 48212000016241400001 | 48212000017657900001 | 48212000017657900001 | 48212000009082900037 |   | 0 | 0.60 | sql/FLOWDB/log/FLOWDB\_20260601\_0100.trn | OK |
| 88441 | FLOWDB | LOG | 2026-06-01 02:00:02 | 2026-06-01 02:00:27 | 48212000017657900001 | 48212000023066100001 | 48212000023066100001 | 48212000009082900037 |   | 0 | 0.44 | sql/FLOWDB/log/FLOWDB\_20260601\_0200.trn | OK |
| 88442 | FLOWDB | LOG | 2026-06-01 03:00:04 | 2026-06-01 03:00:34 | 48212000023066100001 | 48212000028167600001 | 48212000028167600001 | 48212000009082900037 |   | 0 | 0.68 | sql/FLOWDB/log/FLOWDB\_20260601\_0300.trn | OK |
| 88443 | FLOWDB | LOG | 2026-06-01 04:00:01 | 2026-06-01 04:00:54 | 48212000028167600001 | 48212000031871800001 | 48212000031871800001 | 48212000009082900037 |   | 0 | 0.70 | sql/FLOWDB/log/FLOWDB\_20260601\_0400.trn | OK |
| 88444 | FLOWDB | LOG | 2026-06-01 05:00:06 | 2026-06-01 05:01:14 | 48212000031871800001 | 48212000037019700001 | 48212000037019700001 | 48212000009082900037 |   | 0 | 0.47 | sql/FLOWDB/log/FLOWDB\_20260601\_0500.trn | OK |
| 88445 | FLOWDB | LOG | 2026-06-01 06:00:03 | 2026-06-01 06:00:46 | 48212000037019700001 | 48212000042763600001 | 48212000042763600001 | 48212000009082900037 |   | 0 | 0.38 | sql/FLOWDB/log/FLOWDB\_20260601\_0600.trn | OK |
| 88446 | FLOWDB | LOG | 2026-06-01 07:00:04 | 2026-06-01 07:00:39 | 48212000042763600001 | 48212000047078100001 | 48212000047078100001 | 48212000009082900037 |   | 0 | 0.66 | sql/FLOWDB/log/FLOWDB\_20260601\_0700.trn | OK |
| 88447 | FLOWDB | LOG | 2026-06-01 08:00:02 | 2026-06-01 08:00:26 | 48212000047078100001 | 48212000051177300001 | 48212000051177300001 | 48212000009082900037 |   | 0 | 0.64 | sql/FLOWDB/log/FLOWDB\_20260601\_0800.trn | OK |
| 88448 | FLOWDB | LOG | 2026-06-01 09:00:02 | 2026-06-01 09:00:42 | 48212000051177300001 | 48212000055745000001 | 48212000055745000001 | 48212000009082900037 |   | 0 | 0.53 | sql/FLOWDB/log/FLOWDB\_20260601\_0900.trn | OK |
| 88449 | FLOWDB | LOG | 2026-06-01 10:00:06 | 2026-06-01 10:01:01 | 48212000055745000001 | 48212000060633100001 | 48212000060633100001 | 48212000009082900037 |   | 0 | 0.40 | sql/FLOWDB/log/FLOWDB\_20260601\_1000.trn | OK |
| 88450 | FLOWDB | LOG | 2026-06-01 11:00:06 | 2026-06-01 11:00:59 | 48212000060633100001 | 48212000066108700001 | 48212000066108700001 | 48212000009082900037 |   | 0 | 0.49 | sql/FLOWDB/log/FLOWDB\_20260601\_1100.trn | OK |
| 88451 | FLOWDB | LOG | 2026-06-01 12:00:06 | 2026-06-01 12:00:29 | 48212000066108700001 | 48212000068678900001 | 48212000068678900001 | 48212000009082900037 |   | 0 | 0.53 | sql/FLOWDB/log/FLOWDB\_20260601\_1200.trn | OK |
| 88452 | FLOWDB | LOG | 2026-06-01 13:00:05 | 2026-06-01 13:01:15 | 48212000068678900001 | 48212000071846000001 | 48212000071846000001 | 48212000009082900037 |   | 0 | 0.64 | sql/FLOWDB/log/FLOWDB\_20260601\_1300.trn | OK |
| 88453 | FLOWDB | LOG | 2026-06-01 14:00:01 | 2026-06-01 14:01:11 | 48212000071846000001 | 48212000076221400001 | 48212000076221400001 | 48212000009082900037 |   | 0 | 0.47 | sql/FLOWDB/log/FLOWDB\_20260601\_1400.trn | OK |
| 88454 | FLOWDB | LOG | 2026-06-01 15:00:01 | 2026-06-01 15:00:56 | 48212000076221400001 | 48212000077365300001 | 48212000077365300001 | 48212000009082900037 |   | 0 | 0.39 | sql/FLOWDB/log/FLOWDB\_20260601\_1500.trn | OK |
| 88455 | FLOWDB | LOG | 2026-06-01 16:00:04 | 2026-06-01 16:00:58 | 48212000077365300001 | 48212000081723200001 | 48212000081723200001 | 48212000009082900037 |   | 0 | 0.42 | sql/FLOWDB/log/FLOWDB\_20260601\_1600.trn | OK |
| 88456 | FLOWDB | LOG | 2026-06-01 17:00:05 | 2026-06-01 17:00:52 | 48212000081723200001 | 48212000086853300001 | 48212000086853300001 | 48212000009082900037 |   | 0 | 0.58 | sql/FLOWDB/log/FLOWDB\_20260601\_1700.trn | OK |
| 88457 | FLOWDB | LOG | 2026-06-01 18:00:01 | 2026-06-01 18:00:28 | 48212000086853300001 | 48213000001297300001 | 48213000001297300001 | 48212000009082900037 |   | 0 | 0.68 | sql/FLOWDB/log/FLOWDB\_20260601\_1800.trn | OK |
| 88458 | FLOWDB | LOG | 2026-06-01 19:00:01 | 2026-06-01 19:00:25 | 48213000001297300001 | 48213000003077500001 | 48213000003077500001 | 48212000009082900037 |   | 0 | 0.51 | sql/FLOWDB/log/FLOWDB\_20260601\_1900.trn | OK |
| 88459 | FLOWDB | LOG | 2026-06-01 20:00:05 | 2026-06-01 20:00:39 | 48213000003077500001 | 48213000005079600001 | 48213000005079600001 | 48212000009082900037 |   | 0 | 0.39 | sql/FLOWDB/log/FLOWDB\_20260601\_2000.trn | OK |
| 88460 | FLOWDB | LOG | 2026-06-01 21:00:06 | 2026-06-01 21:00:28 | 48213000005079600001 | 48213000006282300001 | 48213000006282300001 | 48212000009082900037 |   | 0 | 0.63 | sql/FLOWDB/log/FLOWDB\_20260601\_2100.trn | OK |
| 88461 | FLOWDB | LOG | 2026-06-01 22:00:01 | 2026-06-01 22:01:05 | 48213000006282300001 | 48213000010595500001 | 48213000010595500001 | 48212000009082900037 |   | 0 | 0.70 | sql/FLOWDB/log/FLOWDB\_20260601\_2200.trn | OK |
| 88462 | FLOWDB | DIFF | 2026-06-01 22:01:08 | 2026-06-01 22:07:15 | 48213000013690300001 | 48213000019290700001 | 48213000013690300037 | 48212000009082900037 | 48212000009082900037 | 0 | 8.76 | sql/FLOWDB/diff/FLOWDB\_20260601.dif | OK |
| 88463 | FLOWDB | LOG | 2026-06-01 23:00:06 | 2026-06-01 23:00:53 | 48213000010595500001 | 48213000022302600001 | 48213000022302600001 | 48212000009082900037 |   | 0 | 0.61 | sql/FLOWDB/log/FLOWDB\_20260601\_2300.trn | OK |
| 88464 | FLOWRPT | FULL | 2026-06-01 23:30:02 | 2026-06-01 23:33:02 | 31003000000881200001 | 31003000000884000001 | 31003000000881200037 |   |   | 0 | 18.46 | sql/FLOWRPT/FLOWRPT\_20260601.bak | OK |
| 88465 | FLOWDB | LOG | 2026-06-02 00:00:03 | 2026-06-02 00:00:47 | 48213000022302600001 | 48213000026571700001 | 48213000026571700001 | 48212000009082900037 |   | 0 | 0.39 | sql/FLOWDB/log/FLOWDB\_20260602\_0000.trn | OK |
| 88466 | FLOWDB | LOG | 2026-06-02 01:00:05 | 2026-06-02 01:00:34 | 48213000026571700001 | 48213000029104900001 | 48213000029104900001 | 48212000009082900037 |   | 0 | 0.52 | sql/FLOWDB/log/FLOWDB\_20260602\_0100.trn | OK |
| 88467 | FLOWDB | LOG | 2026-06-02 02:00:01 | 2026-06-02 02:00:56 | 48213000029104900001 | 48213000035043200001 | 48213000035043200001 | 48212000009082900037 |   | 0 | 0.54 | sql/FLOWDB/log/FLOWDB\_20260602\_0200.trn | OK |
| 88468 | FLOWDB | LOG | 2026-06-02 03:00:04 | 2026-06-02 03:00:55 | 48213000035043200001 | 48213000038444100001 | 48213000038444100001 | 48212000009082900037 |   | 0 | 0.39 | sql/FLOWDB/log/FLOWDB\_20260602\_0300.trn | OK |
| 88469 | FLOWDB | LOG | 2026-06-02 04:00:04 | 2026-06-02 04:01:08 | 48213000038444100001 | 48213000040776400001 | 48213000040776400001 | 48212000009082900037 |   | 0 | 0.39 | sql/FLOWDB/log/FLOWDB\_20260602\_0400.trn | OK |
| 88470 | FLOWDB | LOG | 2026-06-02 05:00:02 | 2026-06-02 05:00:38 | 48213000040776400001 | 48213000044726500001 | 48213000044726500001 | 48212000009082900037 |   | 0 | 0.46 | sql/FLOWDB/log/FLOWDB\_20260602\_0500.trn | OK |
| 88471 | FLOWDB | LOG | 2026-06-02 06:00:03 | 2026-06-02 06:00:38 | 48213000044726500001 | 48213000049043200001 | 48213000049043200001 | 48212000009082900037 |   | 0 | 0.63 | sql/FLOWDB/log/FLOWDB\_20260602\_0600.trn | OK |

… (309 more rows in the original file)
