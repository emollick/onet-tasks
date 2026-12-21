# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CPPHD-2023-118\_agreement\_extract.pdf

[Open the file](inputs/CPPHD-2023-118_agreement_extract.pdf) · PDF, 3 KB

```
Extract, agreement CPPHD-2023-118
Page 1
Extract for IT: District agreement
From Aisha Griffin, Associate General Counsel. 12 August 2026
You asked which customer agreements say anything about encryption products. I went through all 212 in force.
This is the only one with more than a general duty to protect data. The clauses that matter are below, word for
word. The agreement is worth $3.1 million a year and runs to 31 August 2028.
LABORATORY SERVICES AGREEMENT No. CPPHD-2023-118
Caddo Prairie Public Health District ("District") and Trinity Bend Reference Laboratories
("Laboratory")
9. Protection of District Data
9.1 "District Data" means all information about a person tested at the District's request, in any form.
9.2 Laboratory shall encrypt District Data whenever it is sent outside Laboratory's premises.
9.3 Encryption under 9.2 shall be performed by cryptographic modules validated under the FIPS 140 program,
operated in their approved mode, and covered by a validation certificate listed as Active by the Cryptographic
Module Validation Program. A module that is under test, in process, or listed as Historical or Revoked does not
meet this section.
9.4 Laboratory shall tell the District in writing within 5 business days of learning that 9.3 is not met, and shall
restore compliance within 30 days.
9.5 Failure to restore compliance within that time is a material breach. The District may then end this
Agreement on 10 days' notice.
Exhibit C. Systems that send District Data
System
Laboratory equipment in the path
Electronic lab reporting interface (api-ph)
Load balancer pair B
Nightly case file
Hub firewall, tunnel T-19
District staff see results in the District's own system. They have no accounts on Laboratory's portals.
```

## Corvane\_GX-4\_data\_sheet.pdf

[Open the file](inputs/Corvane_GX-4_data_sheet.pdf) · PDF, 3 KB

```
GX-4 data sheet CV-DS-0419 rev C
Page 1
Corvane GX-4
Point-of-care connectivity gateway. Product data sheet CV-DS-0419, revision C, May 2026
Quantum-ready connectivity for the physician office. The GX-4 links up to eight analyzers to
the laboratory over Ethernet, Wi-Fi or LTE.
Features
TLS 1.3 with X25519MLKEM768 and AES-256-GCM
Firmware, certificates and algorithms updated over the air
Works with 140 analyzer models
Local store for 30 days of results if the line is down
Dual SIM, external antenna option
Specification
Item
Value
Processor and memory
Quad-core 1.6 GHz Arm, 2 GB RAM, 16 GB flash
Ports
2 x Ethernet, 4 x USB, 4 x RS-232
Wireless
Wi-Fi 6, LTE Cat 4
Power
12 V DC, 9 W typical. Battery holds 4 hours
Operating range
0 to 45 C, 10 to 90% humidity
Size and mass
188 x 120 x 41 mm, 0.7 kg
Design life
12 years
Approvals
FCC, UL 62368-1, IEC 61010-1
Start-up and firmware
The GX-4 runs only firmware signed by Corvane. At power-up the boot ROM checks the bootloader signature
against a key fingerprint held in one-time-programmable fuses. The bootloader then checks the operating
image, and the operating image checks over-the-air packages with the same key. Fuses are written on the
production line and cannot be changed afterwards.
Order code
Fuse slot 0
Slot 1
Price
Delivery after order
is fixed
GX4-STD
ECDSA P-256
Not fitted. Cannot be added later
$612
16 weeks
GX4-BT2
ECDSA P-256
LMS (NIST SP 800-208). When slot 1 is fitted,
both signatures must pass
$653
21 weeks
Both order codes run the same firmware release and have the same approvals. Minimum quantity for GX4-BT2
is 250.
Support
Firmware updates for the full design life under a support plan. Analyzer drivers are released monthly.
```

## FW\_GX-4\_order\_configuration.eml

[Open the file](inputs/FW_GX-4_order_configuration.eml) · email, 2 KB

```
From: Beatriz Moreno <bmoreno@trinitybendlabs.com>
To: Infrastructure and Platforms <infra-platforms@trinitybendlabs.com>
Cc: Deepa Kowalski <dkowalski@trinitybendlabs.com>
Date: Tue, 18 Aug 2026 09:42:00 -0500
Subject: FW: GX-4 order TB-PO-77120 - configuration to be fixed by 30 September

Hi,

For your quantum paper. The money for the new office gateways is approved and the order is placed: 640 units, one for every office that has a GX-2. First installs start Monday 8 March 2027 and we run through to July. They stay in the field for the full twelve years like the last lot.

Dmitri needs the order code confirmed by 30 September, see below. The data sheet says quantum-ready on the front, so I plan to confirm GX4-STD. Shout if there is a reason not to. After this committee the next one is 10 December, which is too late.

Beatriz Moreno
Director, Client Site Services

-----Original Message-----
From: Dmitri Ford <dford@corvane-instruments.com>
Sent: Monday, August 17, 2026 4:05 PM
To: Beatriz Moreno <bmoreno@trinitybendlabs.com>
Subject: GX-4 order TB-PO-77120 - configuration to be fixed by 30 September

Beatriz,

Production is holding your slot. We need the order code fixed by Wednesday 30 September. After that the boards are fused and the code cannot be changed.

Delivery runs from 30 September: 16 weeks for GX4-STD (20 January 2027), 21 weeks for GX4-BT2 (24 February 2027). Price per unit is on the data sheet. The quote was made on GX4-STD, so $391,680 for 640.

Regards,
Dmitri Ford
Account Manager, Corvane Instruments
```

## RM-004\_records\_retention\_schedule\_rev11.docx

[Open the file](inputs/RM-004_records_retention_schedule_rev11.docx) · Word document, 38 KB

#### Records Retention Schedule

Trinity Bend Reference Laboratories Document RM-004, revision 11  
Effective 2 March 2026 Owner: Yasmin Morrison, Records Management

##### 1. Purpose

This schedule sets how long each class of record is kept. Periods run from the date the record is created unless the table says otherwise. They meet or exceed the federal, state and accreditation minimums that apply to us.

##### 2. Schedule

| **Class** | **Record**                                | **What it holds**                                                                                | **Keep for**                    |
|-----------|-------------------------------------------|--------------------------------------------------------------------------------------------------|---------------------------------|
| RC-01     | Routine clinical results                  | Name, date of birth, ordering clinician, chemistry, hematology, microbiology and similar results | 2 years                         |
| RC-02     | Pathology and cytology reports            | Name, date of birth, tissue diagnosis, images by reference                                       | 10 years                        |
| RC-03     | Molecular and inherited-condition reports | Name, date of birth, inherited variants found, interpretation, family history where given        | 10 years                        |
| RC-04     | Sequence and variant files                | FASTQ, BAM and VCF files for a named sample; exome, panel and whole genome                       | 2 years                         |
| RC-05     | Relationship test reports                 | Names and DNA profiles of parents and children, case number                                      | 5 years                         |
| RC-06     | Workplace toxicology results              | Name, employer, specimen number, result                                                          | 2 years                         |
| RC-07     | Reportable disease submissions            | Name, address, condition, result. Sent to public health authorities                              | 2 years                         |
| RC-08     | Claims and remittance                     | Name, member number, diagnosis and procedure codes, payment                                      | 10 years                        |
| RC-09     | Test orders                               | Name, date of birth, insurance, tests ordered                                                    | 2 years                         |
| RC-10     | Courier and route records                 | Stop, time, driver, box count                                                                    | 90 days                         |
| RC-11     | Quality control and proficiency testing   | Instrument, lot, control values. No patient details                                              | 2 years                         |
| RC-12     | Method validation and instrument records  | Validation data, service logs. No patient details                                                | Life of the method plus 2 years |
| RC-13     | Test directory and reference intervals    | Published test list, specimen requirements, normal ranges                                        | Permanent                       |
| RC-14     | Personnel and payroll                     | Employee name, Social Security number, pay, bank details                                         | 7 years after leaving           |
| RC-15     | Genetic counseling consent and intake     | Name, family tree, conditions in relatives, consent                                              | 10 years                        |

##### 3. Destruction

Records are destroyed within 90 days of the end of the period, in every place they are held, including outside storage. The business owner confirms destruction to Records Management on form RM-011. Records on legal hold are kept until the hold is released.

##### 4. Legal holds in force on 2 March 2026

| **Hold**   | **Class** | **Scope**                                             | **Placed**      |
|------------|-----------|-------------------------------------------------------|-----------------|
| LH-2024-07 | RC-02     | Pathology reports for 14 named patients, 2019 to 2022 | 11 June 2024    |
| LH-2025-03 | RC-08     | Claims to one payer, calendar 2023                    | 30 January 2025 |
| LH-2025-11 | RC-14     | Two former employees                                  | 8 October 2025  |

##### 5. Revision history

| **Revision** | **Date**         | **Change**                                                  |
|--------------|------------------|-------------------------------------------------------------|
| 9            | 14 January 2024  | RC-15 added                                                 |
| 10           | 20 February 2025 | RC-08 from 7 to 10 years                                    |
| 11           | 2 March 2026     | Holds list updated. RC-04 reviewed with Genomics, no change |

## TW-2024-02\_post-quantum\_watch\_note.docx

[Open the file](inputs/TW-2024-02_post-quantum_watch_note.docx) · Word document, 38 KB

#### Technology watch note TW-2024-02: post-quantum cryptography

Author: Timothy Duncan, Enterprise Architecture  
Date: 19 February 2024  
For: Technology Committee  
Next review: when the standards are final

##### Summary

A large enough quantum computer would break the public-key cryptography that protects most of our connections. None exists. The U.S. standards body, NIST, has draft replacements out for comment. Our position is to watch and wait, to keep moving connections to TLS 1.3, and to retire our oldest equipment first.

##### State of the technology

1.  NIST published three draft standards in August 2023, based on CRYSTALS-Kyber, CRYSTALS-Dilithium and SPHINCS+. A fourth, based on Falcon, is to follow. Final versions are expected later in 2024. Nothing should be bought or built on the drafts.

2.  The best published estimate for breaking RSA-2048 is about 20 million physical qubits running for 8 hours (Gidney and Ekerå, 2019). The largest machines today have about 1,000.

3.  The National Security Agency has given national security systems a path that ends between 2030 and 2033, depending on the type of equipment. NIST has set no end date for RSA or elliptic curves at the strengths we use.

4.  Browsers are testing a hybrid key exchange, X25519Kyber768Draft00. We turned it on for web order entry in December 2023 as a pilot. It worked and has been left on.

5.  Public TLS certificates can last up to 398 days. Google has said it would like 90 days. There is no vote scheduled.

##### What is at risk here

- The main worry is traffic recorded now and decrypted later. TLS 1.3 and any connection with forward secrecy create a fresh key for each session, so a recording of them cannot be opened later. Those connections need no further work.

- The tunnels most at risk are the ones on IKEv1, because it is the oldest protocol we run. Moving them to IKEv2 with certificates deals with it.

- A quantum computer halves the strength of symmetric keys. Every AES-128 connection should go to AES-256 before we spend effort on public-key work.

- How long data must stay secret is taken from the retention schedule. The longer we keep a record class, the higher its priority.

- Digital signatures are not urgent. A signature cannot be forged until the machine exists, and keys can be replaced by a software update when it does.

##### Position

| **Area**                | **Position, February 2024**                 | **Revisit**                       |
|-------------------------|---------------------------------------------|-----------------------------------|
| Standards               | Wait for final versions                     | When published                    |
| Web and API connections | TLS 1.3 everywhere, then treat as done      | Yearly                            |
| Partner tunnels         | Retire IKEv1                                | 2026 audit cycle                  |
| Archive at Stonevault   | AES-256. No action                          | Not planned                       |
| Certificates            | Renew by hand. About 40 public certificates | If the 90-day proposal goes ahead |
| Field equipment         | Out of scope                                | Not planned                       |

## certsight\_scan\_2026-07-21.csv

[Open the file](inputs/certsight_scan_2026-07-21.csv) · CSV table, 48 KB

| scan\_id | scanned\_at | direction | address | port | service | protocol | cipher\_suite | key\_exchange\_negotiated | key\_exchange\_groups\_supported | cert\_subject | cert\_serial | cert\_issuer | cert\_chain | cert\_key | cert\_not\_before |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CS-260721-0001 | 2026-07-21 01:05:19 | inbound | irving.sites.trinitybendlabs.com | 443 | https | TLS 1.2 | TLS\_ECDHE\_RSA\_WITH\_AES\_256\_GCM\_SHA384 | secp256r1 | secp256r1;secp384r1 | \*.sites.trinitybendlabs.com | B8102453678EF5B9DAEF | Corvid Public Server CA R2 | public | RSA-2048 | 2026-01-11 |
| CS-260721-0002 | 2026-07-21 01:05:45 | outbound | hl7-tls.larkhillclinics.org | 6661 | mllp tls | TLS 1.3 | TLS\_AES\_256\_GCM\_SHA384 | X25519MLKEM768 | X25519MLKEM768;X25519;secp256r1 | hl7-tls.larkhillclinics.org | 92107C907CBEAC0DDD60 | Corvid Public Server CA R2 | public | RSA-2048 | 2026-04-18 |
| CS-260721-0003 | 2026-07-21 01:06:28 | internal | lims-gen.int.trinitybendlabs.com | 443 | https | TLS 1.2 | TLS\_ECDHE\_RSA\_WITH\_AES\_256\_GCM\_SHA384 | secp256r1 | secp256r1;secp384r1 | lims-gen.int.trinitybendlabs.com | CB7F6F73BE59E534F51F | Trinity Bend Internal Issuing CA 02 | private | ECDSA P-384 | 2025-11-07 |
| CS-260721-0004 | 2026-07-21 01:07:00 | inbound | status.trinitybendlabs.com | 443 | https | TLS 1.2 | TLS\_ECDHE\_RSA\_WITH\_AES\_256\_GCM\_SHA384 | secp256r1 | secp256r1;secp384r1 | status.trinitybendlabs.com | EDA314554F625B65A91D | Corvid Public Server CA R2 | public | RSA-4096 | 2025-08-28 |
| CS-260721-0005 | 2026-07-21 01:07:46 | internal | cam-nvr-1.int.trinitybendlabs.com | 443 | https | TLS 1.2 | TLS\_RSA\_WITH\_AES\_128\_CBC\_SHA256 | RSA | none | cam-nvr-1.int.trinitybendlabs.com | 2909D8AB1E739A8C1E76 | Trinity Bend Internal Issuing CA 02 | private | RSA-2048 | 2025-10-30 |
| CS-260721-0006 | 2026-07-21 01:08:58 | internal | seq-ctl-12.int.trinitybendlabs.com | 443 | https | TLS 1.3 | TLS\_AES\_256\_GCM\_SHA384 | X25519 | X25519;secp256r1;secp384r1 | seq-ctl-12.int.trinitybendlabs.com | EF9FF34BC0A77D1DD865 | Trinity Bend Internal Issuing CA 02 | private | RSA-2048 | 2025-07-13 |
| CS-260721-0007 | 2026-07-21 01:10:05 | outbound | submit.lonestar-tumorregistry.org | 443 | https | TLS 1.3 | TLS\_AES\_256\_GCM\_SHA384 | X25519 | X25519;secp256r1;secp384r1 | submit.lonestar-tumorregistry.org | BF8E28D3E14BE535893B | Meridian Trust Public TLS CA G3 | public | RSA-4096 | 2026-02-17 |
| CS-260721-0008 | 2026-07-21 01:10:44 | internal | pki-web.int.trinitybendlabs.com | 636 | https | TLS 1.3 | TLS\_AES\_256\_GCM\_SHA384 | X25519 | X25519;secp256r1;secp384r1 | pki-web.int.trinitybendlabs.com | 58C8D8AD2FBB25F5E237 | Trinity Bend Internal Issuing CA 02 | private | RSA-2048 | 2025-01-21 |
| CS-260721-0009 | 2026-07-21 01:10:56 | inbound | vpn-ric.trinitybendlabs.com | 443 | https | TLS 1.3 | TLS\_AES\_256\_GCM\_SHA384 | X25519 | X25519;secp256r1;secp384r1 | vpn.trinitybendlabs.com | 538F28F41EC36F2E5FA8 | Corvid Public Server CA R2 | public | ECDSA P-384 | 2026-02-11 |
| CS-260721-0010 | 2026-07-21 01:12:02 | internal | chem-mw-2.int.trinitybendlabs.com | 636 | https | TLS 1.2 | TLS\_ECDHE\_RSA\_WITH\_AES\_256\_GCM\_SHA384 | secp256r1 | secp256r1;secp384r1 | chem-mw-2.int.trinitybendlabs.com | 6B34E998CE0F8DF56D61 | Trinity Bend Internal Issuing CA 02 | private | RSA-2048 | 2026-02-24 |
| CS-260721-0011 | 2026-07-21 01:12:18 | internal | dw-sql-01.int.trinitybendlabs.com | 443 | https | TLS 1.3 | TLS\_AES\_256\_GCM\_SHA384 | X25519 | X25519;secp256r1;secp384r1 | dw-sql-01.int.trinitybendlabs.com | E31E4B1230ED8E7908EE | Trinity Bend Internal Issuing CA 02 | private | RSA-2048 | 2025-05-10 |
| CS-260721-0012 | 2026-07-21 01:13:24 | inbound | locations.trinitybendlabs.com | 443 | https | TLS 1.3 | TLS\_AES\_256\_GCM\_SHA384 | X25519 | X25519;secp256r1;secp384r1 | locations.trinitybendlabs.com | F30428B891E753E4EE2A | Corvid Public Server CA R2 | public | RSA-4096 | 2025-10-03 |
| CS-260721-0013 | 2026-07-21 01:14:01 | outbound | hl7s.brazosforkphysicians.com | 6661 | mllp tls | TLS 1.3 | TLS\_AES\_256\_GCM\_SHA384 | X25519 | X25519;secp256r1;secp384r1 | hl7s.brazosforkphysicians.com | 2F96AA87E5A4BB15D4DC | Meridian Trust Public TLS CA G3 | public | ECDSA P-384 | 2026-01-18 |
| CS-260721-0014 | 2026-07-21 01:14:35 | inbound | garland.sites.trinitybendlabs.com | 443 | https | TLS 1.2 | TLS\_ECDHE\_RSA\_WITH\_AES\_256\_GCM\_SHA384 | secp256r1 | secp256r1;secp384r1 | \*.sites.trinitybendlabs.com | B8102453678EF5B9DAEF | Corvid Public Server CA R2 | public | RSA-2048 | 2026-01-11 |
| CS-260721-0015 | 2026-07-21 01:15:37 | inbound | sftp1.trinitybendlabs.com | 22 | sftp | SSH-2.0 OpenSSH\_8.7 | aes256-gcm@openssh.com | curve25519-sha256 | curve25519-sha256;ecdh-sha2-nistp256;ecdh-sha2-nistp384;diffie-hellman-group14-sha256 | host key |   |   |   | ED25519 |   |
| CS-260721-0016 | 2026-07-21 01:15:59 | internal | backup-01.int.trinitybendlabs.com | 443 | https | TLS 1.3 | TLS\_AES\_256\_GCM\_SHA384 | X25519 | X25519;secp256r1;secp384r1 | backup-01.int.trinitybendlabs.com | 05A5A0809011873F8219 | Trinity Bend Internal Issuing CA 02 | private | RSA-2048 | 2025-06-04 |
| CS-260721-0017 | 2026-07-21 01:16:27 | inbound | connect.trinitybendlabs.com | 443 | https (Northlight edge) | TLS 1.3 | TLS\_AES\_128\_GCM\_SHA256 | X25519MLKEM768 | X25519MLKEM768;X25519;secp256r1 | connect.trinitybendlabs.com | 1C77FC4C011F1BD38F1F | Northlight Edge Certificates E5 | public | ECDSA P-256 | 2026-06-06 |
| CS-260721-0018 | 2026-07-21 01:17:15 | inbound | origin-catalog.trinitybendlabs.com | 443 | https | TLS 1.2 | TLS\_ECDHE\_RSA\_WITH\_AES\_256\_GCM\_SHA384 | secp256r1 | secp256r1;secp384r1 | origin-catalog.trinitybendlabs.com | 2D031C41885221C25F6A | Meridian Trust Public TLS CA G3 | public | RSA-2048 | 2026-01-23 |
| CS-260721-0019 | 2026-07-21 01:17:53 | internal | vcsa-01.int.trinitybendlabs.com | 443 | https | TLS 1.2 | TLS\_ECDHE\_RSA\_WITH\_AES\_256\_GCM\_SHA384 | secp256r1 | secp256r1;secp384r1 | vcsa-01.int.trinitybendlabs.com | 2A33048F11CE2860E835 | Trinity Bend Internal Issuing CA 02 | private | RSA-2048 | 2025-12-02 |
| CS-260721-0020 | 2026-07-21 01:18:26 | inbound | sso.trinitybendlabs.com | 443 | https | TLS 1.3 | TLS\_AES\_256\_GCM\_SHA384 | X25519 | X25519;secp256r1;secp384r1 | sso.trinitybendlabs.com | 5371BD6A2BA11015B11F | Corvid Public Server CA R2 | public | ECDSA P-384 | 2025-10-31 |
| CS-260721-0021 | 2026-07-21 01:19:31 | internal | labelsrv.int.trinitybendlabs.com | 443 | https | TLS 1.2 | TLS\_ECDHE\_RSA\_WITH\_AES\_256\_GCM\_SHA384 | secp256r1 | secp256r1;secp384r1 | labelsrv.int.trinitybendlabs.com | BB76BDC740B0E84C067F | Trinity Bend Internal Issuing CA 02 | private | RSA-2048 | 2025-06-14 |
| CS-260721-0022 | 2026-07-21 01:19:47 | inbound | origin-myresults.trinitybendlabs.com | 443 | https | TLS 1.2 | TLS\_ECDHE\_RSA\_WITH\_AES\_256\_GCM\_SHA384 | secp256r1 | secp256r1;secp384r1 | origin-myresults.trinitybendlabs.com | 103485A1C292BE01E4FC | Meridian Trust Public TLS CA G3 | public | RSA-2048 | 2026-05-09 |
| CS-260721-0023 | 2026-07-21 01:20:32 | internal | panel-cfg.int.trinitybendlabs.com | 8443 | https | TLS 1.3 | TLS\_AES\_256\_GCM\_SHA384 | X25519 | X25519;secp256r1;secp384r1 | panel-cfg.int.trinitybendlabs.com | 84BE6B30DA4CDE6CFC71 | Trinity Bend Internal Issuing CA 02 | private | RSA-2048 | 2024-09-03 |
| CS-260721-0024 | 2026-07-21 01:21:14 | internal | dhcp-ipam.int.trinitybendlabs.com | 443 | https | TLS 1.2 | TLS\_ECDHE\_RSA\_WITH\_AES\_256\_GCM\_SHA384 | secp256r1 | secp256r1;secp384r1 | dhcp-ipam.int.trinitybendlabs.com | 995CFBEB3D9D070DA2D2 | Trinity Bend Internal Issuing CA 02 | private | ECDSA P-384 | 2025-05-03 |
| CS-260721-0025 | 2026-07-21 01:22:29 | inbound | mail-ric.trinitybendlabs.com | 443 | https | TLS 1.3 | TLS\_AES\_256\_GCM\_SHA384 | X25519 | X25519;secp256r1;secp384r1 | mail.trinitybendlabs.com | 2F50540A7EDCA5B4EEC0 | Corvid Public Server CA R2 | public | RSA-4096 | 2026-07-08 |
| CS-260721-0026 | 2026-07-21 01:22:46 | inbound | fortworth.sites.trinitybendlabs.com | 443 | https | TLS 1.2 | TLS\_ECDHE\_RSA\_WITH\_AES\_256\_GCM\_SHA384 | secp256r1 | secp256r1;secp384r1 | \*.sites.trinitybendlabs.com | B8102453678EF5B9DAEF | Corvid Public Server CA R2 | public | RSA-2048 | 2026-01-11 |
| CS-260721-0027 | 2026-07-21 01:23:05 | inbound | remote.trinitybendlabs.com | 443 | https | TLS 1.3 | TLS\_AES\_256\_GCM\_SHA384 | X25519 | X25519;secp256r1;secp384r1 | remote.trinitybendlabs.com | AD5E3B4EDB0C811CC109 | Corvid Public Server CA R2 | public | ECDSA P-256 | 2025-10-10 |
| CS-260721-0028 | 2026-07-21 01:23:51 | internal | build-03.int.trinitybendlabs.com | 443 | https | TLS 1.2 | TLS\_ECDHE\_RSA\_WITH\_AES\_256\_GCM\_SHA384 | secp256r1 | secp256r1;secp384r1 | build-03.int.trinitybendlabs.com | 93E52C4DADBD96776B35 | Trinity Bend Internal Issuing CA 02 | private | RSA-2048 | 2025-05-08 |
| CS-260721-0029 | 2026-07-21 01:24:23 | inbound | genomics-dl.trinitybendlabs.com | 443 | https | TLS 1.3 | TLS\_AES\_256\_GCM\_SHA384 | secp384r1 | secp384r1;secp521r1 | genomics-dl.trinitybendlabs.com | B48E99F73F289509DDDC | Meridian Trust Public TLS CA G3 | public | RSA-4096 | 2025-10-01 |
| CS-260721-0030 | 2026-07-21 01:24:33 | internal | files-02.int.trinitybendlabs.com | 8443 | https | TLS 1.2 | TLS\_ECDHE\_RSA\_WITH\_AES\_256\_GCM\_SHA384 | secp256r1 | secp256r1;secp384r1 | files-02.int.trinitybendlabs.com | 98F788CDE61CD80E149A | Trinity Bend Internal Issuing CA 02 | private | RSA-2048 | 2025-01-09 |
| CS-260721-0031 | 2026-07-21 01:25:41 | inbound | gw.trinitybendlabs.com | 8883 | mqtts | TLS 1.2 | TLS\_ECDHE\_RSA\_WITH\_AES\_256\_GCM\_SHA384 | secp256r1 | secp256r1 | gw.trinitybendlabs.com | 715568B9126BEF73FECD | Corvid Public Server CA R2 | public | RSA-2048 | 2026-06-08 |
| CS-260721-0032 | 2026-07-21 01:26:20 | inbound | richardson.sites.trinitybendlabs.com | 443 | https | TLS 1.2 | TLS\_ECDHE\_RSA\_WITH\_AES\_256\_GCM\_SHA384 | secp256r1 | secp256r1;secp384r1 | \*.sites.trinitybendlabs.com | B8102453678EF5B9DAEF | Corvid Public Server CA R2 | public | RSA-2048 | 2026-01-11 |
| CS-260721-0033 | 2026-07-21 01:27:25 | internal | radius-1.int.trinitybendlabs.com | 443 | https | TLS 1.2 | TLS\_ECDHE\_RSA\_WITH\_AES\_256\_GCM\_SHA384 | secp256r1 | secp256r1;secp384r1 | radius-1.int.trinitybendlabs.com | DDC45EBE6166D02A87C3 | Trinity Bend Internal Issuing CA 02 | private | RSA-3072 | 2025-01-29 |
| CS-260721-0034 | 2026-07-21 01:28:09 | outbound | dispatch.redlinecourier-dfw.com | 443 | https | TLS 1.3 | TLS\_AES\_128\_GCM\_SHA256 | X25519 | X25519;secp256r1;secp384r1 | dispatch.redlinecourier-dfw.com | E42220D8C947E0DEDC8B | Corvid Public Server CA R2 | public | ECDSA P-256 | 2026-02-16 |
| CS-260721-0035 | 2026-07-21 01:29:07 | inbound | catalog.trinitybendlabs.com | 443 | https (Northlight edge) | TLS 1.3 | TLS\_AES\_128\_GCM\_SHA256 | X25519MLKEM768 | X25519MLKEM768;X25519;secp256r1 | catalog.trinitybendlabs.com | 862554017CDF83FD989E | Northlight Edge Certificates E5 | public | ECDSA P-256 | 2026-06-03 |
| CS-260721-0036 | 2026-07-21 01:29:42 | outbound | mx.securepost-relay.com | 25 | smtp starttls | TLS 1.3 | TLS\_AES\_256\_GCM\_SHA384 | X25519 | X25519;secp256r1;secp384r1 | mx.securepost-relay.com | F2A7DCCC06616CD334B4 | Meridian Trust Public TLS CA G3 | public | RSA-2048 | 2026-03-07 |
| CS-260721-0037 | 2026-07-21 01:30:32 | outbound | put.stonevault-archive.com | 443 | https | TLS 1.3 | TLS\_AES\_256\_GCM\_SHA384 | X25519 | X25519;secp256r1;secp384r1 | put.stonevault-archive.com | 13D4654C340B67C01FFF | Meridian Trust Public TLS CA G3 | public | ECDSA P-384 | 2026-04-18 |
| CS-260721-0038 | 2026-07-21 01:31:44 | internal | bms-hvac.int.trinitybendlabs.com | 443 | https | TLS 1.2 | TLS\_RSA\_WITH\_AES\_128\_CBC\_SHA256 | RSA | none | bms-hvac.int.trinitybendlabs.com | F1CCF21FBA0AD497503C | Trinity Bend Internal Issuing CA 02 | private | RSA-2048 | 2026-01-18 |
| CS-260721-0039 | 2026-07-21 01:32:00 | internal | jupyter-gen.int.trinitybendlabs.com | 8443 | https | TLS 1.2 | TLS\_ECDHE\_RSA\_WITH\_AES\_256\_GCM\_SHA384 | secp256r1 | secp256r1;secp384r1 | jupyter-gen.int.trinitybendlabs.com | 5ADC19C9A524A4019D76 | Trinity Bend Internal Issuing CA 02 | private | RSA-2048 | 2026-02-07 |
| CS-260721-0040 | 2026-07-21 01:33:07 | inbound | pay.trinitybendlabs.com | 443 | https | TLS 1.2 | TLS\_ECDHE\_RSA\_WITH\_AES\_256\_GCM\_SHA384 | secp256r1 | secp256r1;secp384r1 | pay.trinitybendlabs.com | 00B9FD149846D5257D76 | Corvid Public Server CA R2 | public | ECDSA P-256 | 2025-11-09 |
| CS-260721-0041 | 2026-07-21 01:33:43 | internal | mon-01.int.trinitybendlabs.com | 8443 | https | TLS 1.2 | TLS\_ECDHE\_RSA\_WITH\_AES\_256\_GCM\_SHA384 | secp256r1 | secp256r1;secp384r1 | mon-01.int.trinitybendlabs.com | E27FB75F3D68A5B45552 | Trinity Bend Internal Issuing CA 02 | private | RSA-2048 | 2024-12-31 |
| CS-260721-0042 | 2026-07-21 01:34:36 | inbound | survey.trinitybendlabs.com | 443 | https | TLS 1.2 | TLS\_ECDHE\_RSA\_WITH\_AES\_256\_GCM\_SHA384 | secp256r1 | secp256r1;secp384r1 | survey.trinitybendlabs.com | 185C68B3E9239E086BC8 | Meridian Trust Public TLS CA G3 | public | RSA-2048 | 2026-03-16 |
| CS-260721-0043 | 2026-07-21 01:35:04 | internal | variant-db.int.trinitybendlabs.com | 443 | https | TLS 1.3 | TLS\_AES\_256\_GCM\_SHA384 | X25519 | X25519;secp256r1;secp384r1 | variant-db.int.trinitybendlabs.com | DAE144F9D4E0438B02A3 | Trinity Bend Internal Issuing CA 02 | private | RSA-2048 | 2025-04-19 |
| CS-260721-0044 | 2026-07-21 01:35:27 | internal | san-dal-01-mgmt.int.trinitybendlabs.com | 8443 | https | TLS 1.2 | TLS\_ECDHE\_RSA\_WITH\_AES\_256\_GCM\_SHA384 | secp256r1 | secp256r1;secp384r1 | san-dal-01-mgmt.int.trinitybendlabs.com | EDE29432457C4AFBD918 | Trinity Bend Internal Issuing CA 02 | private | ECDSA P-384 | 2025-04-17 |
| CS-260721-0045 | 2026-07-21 01:36:34 | internal | ldap-02.int.trinitybendlabs.com | 636 | ldaps | TLS 1.2 | TLS\_ECDHE\_RSA\_WITH\_AES\_256\_GCM\_SHA384 | secp256r1 | secp256r1;secp384r1 | ldap-02.int.trinitybendlabs.com | BD2E909B24F68C7D9490 | Trinity Bend Internal Issuing CA 02 | private | RSA-2048 | 2026-04-17 |
| CS-260721-0046 | 2026-07-21 01:37:23 | internal | files-01.int.trinitybendlabs.com | 443 | https | TLS 1.2 | TLS\_ECDHE\_RSA\_WITH\_AES\_256\_GCM\_SHA384 | secp256r1 | secp256r1;secp384r1 | files-01.int.trinitybendlabs.com | 83F4AF1ACC4A3E5C3B8D | Trinity Bend Internal Issuing CA 02 | private | RSA-2048 | 2026-01-09 |
| CS-260721-0047 | 2026-07-21 01:37:40 | internal | hl7-01.int.trinitybendlabs.com | 636 | https | TLS 1.3 | TLS\_AES\_256\_GCM\_SHA384 | X25519 | X25519;secp256r1;secp384r1 | hl7-01.int.trinitybendlabs.com | 6D9050ED56C13D0A8368 | Trinity Bend Internal Issuing CA 02 | private | RSA-2048 | 2026-03-14 |
| CS-260721-0048 | 2026-07-21 01:38:46 | internal | badge.int.trinitybendlabs.com | 636 | https | TLS 1.2 | TLS\_ECDHE\_RSA\_WITH\_AES\_256\_GCM\_SHA384 | secp256r1 | secp256r1;secp384r1 | badge.int.trinitybendlabs.com | 91B445CF0FFA3960CD2A | Trinity Bend Internal Issuing CA 02 | private | RSA-2048 | 2024-09-30 |
| CS-260721-0049 | 2026-07-21 01:39:14 | inbound | genelink.trinitybendlabs.com | 443 | https | TLS 1.3 | TLS\_AES\_256\_GCM\_SHA384 | X25519 | X25519;secp256r1;secp384r1 | genelink.trinitybendlabs.com | EBFFC5CCD8099EE02CAB | Meridian Trust Public TLS CA G3 | public | ECDSA P-384 | 2025-12-24 |
| CS-260721-0050 | 2026-07-21 01:40:19 | inbound | plano.sites.trinitybendlabs.com | 443 | https | TLS 1.2 | TLS\_ECDHE\_RSA\_WITH\_AES\_256\_GCM\_SHA384 | secp256r1 | secp256r1;secp384r1 | \*.sites.trinitybendlabs.com | B8102453678EF5B9DAEF | Corvid Public Server CA R2 | public | RSA-2048 | 2026-01-11 |
| CS-260721-0051 | 2026-07-21 01:41:21 | inbound | orders-test.trinitybendlabs.com | 443 | https | TLS 1.3 | TLS\_AES\_256\_GCM\_SHA384 | X25519 | X25519;secp256r1;secp384r1 | orders-test.trinitybendlabs.com | 6E9C85E593B4F9A9CC3B | Meridian Trust Public TLS CA G3 | public | RSA-2048 | 2026-01-06 |
| CS-260721-0052 | 2026-07-21 01:42:15 | inbound | claims-test.trinitybendlabs.com | 443 | https | TLS 1.3 | TLS\_AES\_256\_GCM\_SHA384 | X25519 | X25519;secp256r1;secp384r1 | claims-test.trinitybendlabs.com | 8FD8FC2244218BCF1986 | Meridian Trust Public TLS CA G3 | public | RSA-4096 | 2026-06-22 |
| CS-260721-0053 | 2026-07-21 01:43:25 | internal | mon-02.int.trinitybendlabs.com | 636 | https | TLS 1.2 | TLS\_ECDHE\_RSA\_WITH\_AES\_256\_GCM\_SHA384 | secp256r1 | secp256r1;secp384r1 | mon-02.int.trinitybendlabs.com | C68E336AE93663F7EDA5 | Trinity Bend Internal Issuing CA 02 | private | RSA-2048 | 2025-03-19 |
| CS-260721-0054 | 2026-07-21 01:44:32 | inbound | mdm.trinitybendlabs.com | 443 | https | TLS 1.3 | TLS\_AES\_256\_GCM\_SHA384 | X25519 | X25519;secp256r1;secp384r1 | mdm.trinitybendlabs.com | D058B3ABC4AA0DF28D29 | Meridian Trust Public TLS CA G3 | public | RSA-2048 | 2026-04-26 |
| CS-260721-0055 | 2026-07-21 01:44:56 | internal | seq-ctl-13.int.trinitybendlabs.com | 443 | https | TLS 1.2 | TLS\_ECDHE\_RSA\_WITH\_AES\_256\_GCM\_SHA384 | secp256r1 | secp256r1;secp384r1 | seq-ctl-13.int.trinitybendlabs.com | B3AC13AA02A536162526 | Trinity Bend Internal Issuing CA 02 | private | RSA-2048 | 2025-11-22 |
| CS-260721-0056 | 2026-07-21 01:45:48 | inbound | myresults-test.trinitybendlabs.com | 443 | https | TLS 1.2 | TLS\_ECDHE\_RSA\_WITH\_AES\_256\_GCM\_SHA384 | secp256r1 | secp256r1;secp384r1 | myresults-test.trinitybendlabs.com | 90335515C5D368D565A0 | Corvid Public Server CA R2 | public | RSA-2048 | 2025-10-04 |
| CS-260721-0057 | 2026-07-21 01:46:42 | internal | erp-app-2.int.trinitybendlabs.com | 443 | https | TLS 1.2 | TLS\_ECDHE\_RSA\_WITH\_AES\_256\_GCM\_SHA384 | secp256r1 | secp256r1;secp384r1 | erp-app-2.int.trinitybendlabs.com | 5CFA812094E62D085CA0 | Trinity Bend Internal Issuing CA 02 | private | RSA-2048 | 2024-12-07 |
| CS-260721-0058 | 2026-07-21 01:47:15 | internal | airflow.int.trinitybendlabs.com | 443 | https | TLS 1.2 | TLS\_ECDHE\_RSA\_WITH\_AES\_256\_GCM\_SHA384 | secp256r1 | secp256r1;secp384r1 | airflow.int.trinitybendlabs.com | 0A73A23BC7C804FE7719 | Trinity Bend Internal Issuing CA 02 | private | RSA-2048 | 2025-04-05 |
| CS-260721-0059 | 2026-07-21 01:47:43 | internal | middleware-01.int.trinitybendlabs.com | 443 | https | TLS 1.2 | TLS\_ECDHE\_RSA\_WITH\_AES\_256\_GCM\_SHA384 | secp256r1 | secp256r1;secp384r1 | middleware-01.int.trinitybendlabs.com | 044ECCB50D2E3F7BD2D0 | Trinity Bend Internal Issuing CA 02 | private | RSA-3072 | 2024-09-02 |

… (84 more rows and more columns in the original file)

## data\_connection\_register.xlsx

[Open the file](inputs/data_connection_register.xlsx) · Excel workbook, 16 KB

**Sheet: Connections**

| Trinity Bend Reference Laboratories - data connection register |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Export of 31 July 2026. Owner: Integration and Network teams. Patient records / month = average of April to June 2026, records that identify a patient. 0 = no patient records. |   |   |   |   |   |   |   |   |   |   |   |   |
| Flow ID | Connection | Business owner | Other party | Record class | Patient records / month | Route | Carried on | Our end point | Other end | Protection on the connection itself | Last reviewed | Notes |
| DF-001 | Provider portal - routine results | Client Services | Ordering clinicians | RC-01 | 148210 | Internet | Internet via Northlight | connect.trinitybendlabs.com | Browsers | HTTPS | 2025-11 | Northlight customer since 2021 |
| DF-002 | Provider portal - molecular and inherited reports | Client Services | Ordering clinicians | RC-03 | 5240 | Internet | Internet via Northlight | connect.trinitybendlabs.com | Browsers | HTTPS | 2025-11 | Same front door as DF-001 |
| DF-003 | Patient portal - routine results | Client Services | Patients | RC-01 | 96480 | Internet | Internet via Northlight | myresults.trinitybendlabs.com | Browsers, phone app | HTTPS | 2025-11 |   |
| DF-004 | Patient portal - molecular and inherited reports | Client Services | Patients | RC-03 | 2910 | Internet | Internet via Northlight | myresults.trinitybendlabs.com | Browsers, phone app | HTTPS | 2025-11 | Released after counselor sign-off |
| DF-005 | Test directory and reference intervals | Marketing | Public | RC-13 | 0 | Internet | Internet via Northlight | catalog.trinitybendlabs.com | Browsers | HTTPS | 2024-06 | About 310,000 page views a month |
| DF-006 | Genetic counseling consent and intake forms | Genetic Counseling | Patients | RC-15 | 1860 | Internet | Internet via Northlight | consent.trinitybendlabs.com | Browsers | HTTPS | 2025-09 | Went live Sept 2025 |
| DF-007 | Web order entry | Client Services | Physician offices | RC-09 | 61350 | Internet | Internet | orders.trinitybendlabs.com | Browsers | HTTPS | 2023-12 | PQC pilot done Dec 2023 (TD) |
| DF-008 | Variant file and report download | Genomics | Genetics clinics, academic centers | RC-04 | 4620 | Internet | Internet | genomics-dl.trinitybendlabs.com | Browsers, download client | HTTPS | 2025-03 | VCF and PDF; median file 1.1 GB |
| DF-009 | GeneLink partner API | Genomics | Three hospital genetics programs | RC-03 | 11280 | Internet | Internet | genelink.trinitybendlabs.com | Partner integration engines | HTTPS (OAuth) | 2026-02 | Partners refreshed their integration engines spring 2026 |
| DF-010 | FHIR results API | Integration | 14 EHR vendors and clinic groups | RC-01 | 182340 | Internet | Internet | api.trinitybendlabs.com | Partner integration engines | HTTPS (OAuth) | 2025-08 |   |
| DF-011 | Electronic lab reporting interface | Integration | Caddo Prairie Public Health District | RC-07 | 21430 | Internet | Internet | api-ph.trinitybendlabs.com | District reporting server | HTTPS (mutual) | 2025-10 | See District agreement |
| DF-012 | Point-of-care results from physician offices | Client Site Services | 640 offices, GX-2 gateways | RC-01 | 74160 | Internet | Internet (cellular and office lines) | gw.trinitybendlabs.com | GX-2 gateways | MQTT over TLS | 2025-05 | GX-2 replaced by GX-4 from March 2027 |
| DF-013 | Claims and remittance | Revenue Cycle | Claims clearinghouse | RC-08 | 205700 | Internet | Internet | claims.trinitybendlabs.com | Clearinghouse | HTTPS (mutual) | 2025-01 |   |
| DF-014 | Payroll and HR | Human Resources | HR service provider | RC-14 | 0 | Internet | Internet | (outbound) | hr.paymesa-cloud.com | HTTPS | 2026-01 | 2,310 employees |
| DF-015 | Cancer registry submissions | Pathology | State registry portal | RC-02 | 1940 | Internet | Internet | (outbound) | submit.lonestar-tumorregistry.org | HTTPS | 2024-09 | Monthly batch |
| DF-016 | Video genetic counseling | Genetic Counseling | Video visit provider | RC-15 | 640 | Internet | Internet | (outbound) | visit.clearhollow-telehealth.com | HTTPS / DTLS | 2026-03 |   |
| DF-017 | Esoteric genetic send-outs | Genomics | Halden Genomics (reference lab) | RC-03 | 2130 | Internet | Internet | (outbound) | orders-api.haldengenomics.com | HTTPS | 2025-04 | Their server, their settings |
| DF-018 | Secure email of results | Client Services | Small practices | RC-01 | 3320 | Internet | Internet | (outbound) | mx.securepost-relay.com | SMTP TLS + S/MIME to recipient RSA-2048 certificate | 2024-11 | S/MIME so contents encrypted twice |
| DF-019 | Courier route and pickup times | Logistics | Courier contractor | RC-10 | 0 | Internet | Internet | (outbound) | dispatch.redlinecourier-dfw.com | HTTPS | 2025-06 |   |
| DF-020 | Instrument QC peer group data | Quality | QC peer group program | RC-11 | 0 | Internet | Internet | (outbound) | upload.peerqc-program.org | HTTPS | 2024-10 | No patient identifiers |
| DF-021 | Payer claim files | Revenue Cycle | Two commercial payers | RC-08 | 38450 | Internet | Internet | sftp1.trinitybendlabs.com | acct: tbl-payer01, tbl-payer02 | SFTP + PGP (RSA-4096) | 2025-02 | Encrypted twice |
| DF-022 | Biobank consented participant files | Genomics | University biobank | RC-04 | 1910 | Internet | Internet | sftp1.trinitybendlabs.com | acct: biobank-in | SFTP | 2025-02 |   |
| DF-023 | Employer toxicology result files | Occupational Testing | Third-party administrators | RC-06 | 8240 | Internet | Internet | sftp1.trinitybendlabs.com | acct: tpa-ocs | SFTP | 2024-08 | Old client at their end |
| DF-024 | Clinic group result batches | Integration | Cross Timbers Medical Group | RC-01 | 26180 | Internet | Internet | sftp2.trinitybendlabs.com | acct: ctmg-batch | SFTP | 2026-01 | Moved from sftp1 Jan 2026 |
| DF-025 | Carrier screening result files | Genomics | Fertility clinic group | RC-03 | 2740 | Internet | Internet | sftp2.trinitybendlabs.com | acct: carrier-fg | SFTP | 2026-01 | Moved from sftp1 Jan 2026 |
| DF-026 | Newborn follow-up genetic files | Genomics | Regional follow-up program | RC-03 | 1520 | Internet | Internet | sftp2.trinitybendlabs.com | acct: nbfu-tx | SFTP | 2026-01 | Moved from sftp1 Jan 2026 |
| DF-027 | Health plan quality files | Revenue Cycle | Health plan | RC-01 | 11630 | Internet | Internet | sftp2.trinitybendlabs.com | acct: hplan-q | SFTP | 2026-04 |   |
| DF-028 | HL7 results - routine | Integration | Elm Fork Regional Health | RC-01 | 88120 | Partner VPN | T-01 | hl7-01 | 10.61.4.20 | MLLP, no TLS | 2025-07 |   |
| DF-029 | HL7 results - molecular | Genomics | Elm Fork Regional Health | RC-03 | 3920 | Partner VPN | T-01 | hl7-01 | 10.61.4.21 | MLLP, no TLS | 2025-07 |   |
| DF-030 | HL7 results - routine | Integration | Pecan Creek Health | RC-01 | 41260 | Partner VPN | T-02 | hl7-02 | hl7s.pecancreekhealth.org | MLLP over TLS | 2025-07 |   |
| DF-031 | HL7 results - routine | Integration | Red Bluff Community Hospital | RC-01 | 36540 | Partner VPN | T-03 | hl7-01 | 10.63.0.14 | MLLP, no TLS | 2025-07 |   |
| DF-032 | HL7 results - hereditary cancer panels | Genomics | Red Bluff Community Hospital | RC-03 | 1730 | Partner VPN | T-03 | hl7-01 | 10.63.0.14 | MLLP, no TLS | 2025-07 |   |
| DF-033 | Pediatric exome and panel results | Genomics | Bluestem Children's Hospital | RC-03 | 5610 | Partner VPN | T-04 | hl7-03 | 10.64.9.5 | MLLP, no TLS | 2025-07 | Oldest tunnel we have, 2012 build |
| DF-034 | HL7 results - routine | Integration | Llano Gap Hospital District | RC-01 | 27330 | Partner VPN | T-05 | hl7-02 | 10.65.2.2 | MLLP, no TLS | 2025-07 |   |
| DF-035 | HL7 results - routine | Integration | Sabine Ridge Clinics | RC-01 | 19870 | Partner VPN | T-06 | hl7-02 | 10.66.1.40 | MLLP, no TLS | 2025-07 |   |
| DF-036 | Pathology reports | Pathology | Caprock Surgical Partners | RC-02 | 15240 | Partner VPN | T-07 | hl7-03 | 10.67.3.3 | MLLP, no TLS | 2025-07 | AES-128 on this one |
| DF-037 | HL7 results - routine | Integration | Mill Race Family Health | RC-01 | 23410 | Partner VPN | T-08 | hl7-01 | 10.68.0.9 | MLLP, no TLS | 2025-07 |   |
| DF-038 | Prenatal screening results | Genomics | Mill Race Family Health | RC-03 | 2610 | Partner VPN | T-08 | hl7-01 | 10.68.0.9 | MLLP, no TLS | 2025-07 |   |
| DF-039 | HL7 results - routine | Integration | Tule Draw Medical Center | RC-01 | 12690 | Partner VPN | T-09 | hl7-02 | 10.69.0.6 | MLLP, no TLS | 2025-07 |   |
| DF-040 | HL7 results - routine | Integration | Lark Hill Rural Clinics | RC-01 | 9870 | Partner VPN | T-10 | hl7-04 | hl7-tls.larkhillclinics.org | MLLP over TLS | 2026-05 | Interface engine replaced May 2026 |
| DF-041 | HL7 orders and results | Integration | Bosque Valley Hospital | RC-01 | 17620 | Partner VPN | T-11 | hl7-02 | 10.71.8.8 | MLLP, no TLS | 2025-07 |   |
| DF-042 | HL7 results - routine | Integration | Northgate Trinity Health Alliance | RC-01 | 64080 | Partner VPN | T-12 | hl7-03 | 10.72.4.4 | MLLP, no TLS | 2025-07 |   |
| DF-043 | Oncology genomics results | Genomics | Northgate Trinity Health Alliance | RC-03 | 7230 | Partner VPN | T-12 | hl7-03 | 10.72.4.6 | MLLP, no TLS | 2025-07 |   |
| DF-044 | HL7 results - routine | Integration | Meridian Plains Hospitals | RC-01 | 52470 | Partner VPN | T-13 | hl7-01 | 10.73.1.1 | MLLP, no TLS | 2025-07 |   |
| DF-045 | HL7 results - routine | Integration | Palo Duro Medical System | RC-01 | 30260 | Partner VPN | T-14 | hl7-04 | 10.74.5.2 | MLLP, no TLS | 2025-07 |   |
| DF-046 | Cardiac and hereditary panels | Genomics | Palo Duro Medical System | RC-03 | 3140 | Partner VPN | T-14 | hl7-04 | 10.74.5.2 | MLLP, no TLS | 2025-07 |   |
| DF-047 | HL7 results - routine | Integration | Brazos Fork Physicians | RC-01 | 28790 | Partner VPN | T-15 | hl7-04 | hl7s.brazosforkphysicians.com | MLLP over TLS | 2026-01 |   |
| DF-048 | Embryo and carrier testing results | Genomics | Stillwater Fertility Network | RC-03 | 4390 | Partner VPN | T-16 | hl7-03 | 10.76.2.12 | MLLP, no TLS | 2025-07 |   |
| DF-049 | Workplace toxicology results | Occupational Testing | Ironline Occupational Health | RC-06 | 14930 | Partner VPN | T-17 | hl7-02 | 10.77.0.5 | MLLP, no TLS | 2025-07 |   |
| DF-050 | Relationship test reports | Relationship Testing | Family court services vendor | RC-05 | 1290 | Partner VPN | T-18 | files-02 | 10.78.0.3 | SMB | 2024-12 | Parentage and immigration cases |
| DF-051 | Nightly case file | Integration | Caddo Prairie Public Health District | RC-07 | 18610 | Partner VPN | T-19 | files-02 | 10.79.6.6 | SMB | 2025-10 | See District agreement |
| DF-052 | Outsourced billing | Revenue Cycle | Billing services firm | RC-08 | 44120 | Partner VPN | T-20 | files-01 | 10.80.3.7 | SMB | 2025-07 |   |
| DF-053 | Instrument vendor remote support | Lab Operations | Analyzer manufacturer | RC-12 | 0 | Partner VPN | T-21 | jump-05 | 10.81.0.2 | RDP | 2024-05 | Service logs only |
| DF-054 | HL7 results - routine | Integration | Bluebonnet Crossing Health | RC-01 | 33050 | Partner VPN | T-22 | hl7-01 | 10.82.4.9 | MLLP, no TLS | 2026-04 |   |
| DF-055 | HL7 results - molecular | Genomics | Bluebonnet Crossing Health | RC-03 | 2320 | Partner VPN | T-22 | hl7-01 | 10.82.4.9 | MLLP, no TLS | 2026-04 |   |
| DF-056 | HL7 results - routine | Integration | Concho Bend Clinics | RC-01 | 22140 | Partner VPN | T-23 | hl7-02 | 10.83.1.7 | MLLP, no TLS | 2026-04 |   |
| DF-057 | Rare disease panel results | Genomics | Post Oak Specialty Hospital | RC-03 | 2040 | Partner VPN | T-24 | hl7-03 | 10.84.0.11 | MLLP, no TLS | 2026-04 | Set up with DF-055 and DF-056 in April |

… (10 more rows in the original file)

**Sheet: Published addresses**

| Addresses published on the two load balancer pairs |   |   |   |
|---|---|---|---|
| Both pairs: Ridgeline ADC 16.4. Pair A and pair B are separate hardware and can run different releases. |   |   |   |
| Address | Load balancer pair | Public IP | What it serves |
| origin-connect.trinitybendlabs.com | dal-adc-a | 203.0.113.201 | Provider portal origin, fetched by Northlight |
| origin-myresults.trinitybendlabs.com | dal-adc-a | 203.0.113.202 | Patient portal origin, fetched by Northlight |
| origin-catalog.trinitybendlabs.com | dal-adc-a | 203.0.113.203 | Test directory origin, fetched by Northlight |
| orders.trinitybendlabs.com | dal-adc-a | 203.0.113.205 | Web order entry |
| genomics-dl.trinitybendlabs.com | dal-adc-a | 203.0.113.206 | Variant file download |
| genelink.trinitybendlabs.com | dal-adc-b | 203.0.113.221 | GeneLink partner API |
| api.trinitybendlabs.com | dal-adc-b | 203.0.113.222 | FHIR results API |
| api-ph.trinitybendlabs.com | dal-adc-b | 203.0.113.223 | Electronic lab reporting, Caddo Prairie PHD only |
| gw.trinitybendlabs.com | dal-adc-b | 203.0.113.224 | Point-of-care gateways |
| claims.trinitybendlabs.com | dal-adc-b | 203.0.113.225 | Clearinghouse |

**Sheet: Client sample**

| First-packet capture at the load balancers, 12-18 July 2026 |   |   |   |
|---|---|---|---|
| What each connecting client offered, not what was agreed. Laura Weber, Platform Services |   |   |   |
| Address | Sessions sampled | Sessions whose client offered X25519MLKEM768 (group 4588) | Client |
| origin-connect | 118402 | 118402 | Northlight edge |
| origin-myresults | 73815 | 73815 | Northlight edge |
| origin-catalog | 24117 | 24117 | Northlight edge |
| orders | 41208 | 41067 | Office browsers; the 141 are kiosk PCs at two sites |
| genomics-dl | 1174 | 1171 | Browsers and our download client |
| genelink | 2891 | 2891 | Three partner integration engines |
| api | 52640 | 0 | Java 11 and 17 integration engines |
| api-ph | 6120 | 0 | District server |
| gw | 88210 | 0 | GX-2 firmware 3.8 |
| claims | 18077 | 0 | Clearinghouse |

**Sheet: Leased lines**

| Line | Between | Service | Encryption | Keying | Last changed | Notes |
|---|---|---|---|---|---|---|
| L-1 | Dallas data center - Richardson recovery site | Leased wavelength, 100G | MACsec GCM-AES-256 | MKA, pre-shared CAK, 256-bit from HSM | 2025-11-09 | Carrier-owned fiber |
| L-2 | Dallas data center - Plano genomics lab | Metro Ethernet, 40G | MACsec GCM-AES-256 | MKA, CAK derived from 802.1X EAP-TLS (RSA-2048 certificates, P-256 key exchange) | 2024-02-18 | Carrier-owned fiber; keys renew at each 802.1X session |
| L-3 | Dallas data center - Fort Worth rapid response lab | Metro Ethernet, 10G | MACsec GCM-AES-128 | MKA, pre-shared CAK, 128-bit from HSM | 2023-08-27 | Carrier-owned fiber |

## northlight\_zone\_export.json

[Open the file](inputs/northlight_zone_export.json) · JSON data, 3 KB

```
{
  "export": {
    "account": "trinity-bend-reference-labs",
    "zone": "trinitybendlabs.com",
    "exported_at": "2026-08-03T14:22:09Z",
    "exported_by": "lweber",
    "schema": "nl-zone-4"
  },
  "hostnames": [
    {
      "hostname": "connect.trinitybendlabs.com",
      "proxied": true,
      "edge_certificate": "managed",
      "edge_tls": {
        "minimum_version": "1.2",
        "tls_1_3": true,
        "post_quantum_key_agreement": "on"
      },
      "origin": {
        "type": "public_hostname",
        "address": "origin-connect.trinitybendlabs.com",
        "port": 443,
        "tls_mode": "full_strict",
        "minimum_version": "1.2",
        "key_agreement": "as_selected_by_origin"
      },
      "cache_rule": "bypass"
    },
    {
      "hostname": "myresults.trinitybendlabs.com",
      "proxied": true,
      "edge_certificate": "managed",
      "edge_tls": {
        "minimum_version": "1.2",
        "tls_1_3": true,
        "post_quantum_key_agreement": "on"
      },
      "origin": {
        "type": "public_hostname",
        "address": "origin-myresults.trinitybendlabs.com",
        "port": 443,
        "tls_mode": "full_strict",
        "minimum_version": "1.2",
        "key_agreement": "as_selected_by_origin"
      },
      "cache_rule": "bypass"
    },
    {
      "hostname": "catalog.trinitybendlabs.com",
      "proxied": true,
      "edge_certificate": "managed",
      "edge_tls": {
        "minimum_version": "1.2",
        "tls_1_3": true,
        "post_quantum_key_agreement": "on"
      },
      "origin": {
        "type": "public_hostname",
        "address": "origin-catalog.trinitybendlabs.com",
        "port": 443,
        "tls_mode": "full_strict",
        "minimum_version": "1.2",
        "key_agreement": "as_selected_by_origin"
      },
      "cache_rule": "static-1h"
    },
    {
      "hostname": "consent.trinitybendlabs.com",
      "proxied": true,
      "edge_certificate": "managed",
      "edge_tls": {
        "minimum_version": "1.2",
        "tls_1_3": true,
        "post_quantum_key_agreement": "on"
      },
      "origin": {
        "type": "private_connector",
        "connector_id": "c7e1-dal-02",
        "runs_on": "cnx-dal-02.int.trinitybendlabs.com",
        "direction": "outbound_only",
        "transport": "quic_tls_1_3",
        "key_agreement": "X25519MLKEM768",
        "service": "http://consent-app.int.trinitybendlabs.com:8080"
      },
      "cache_rule": "bypass"
    }
  ],
  "connectors": [
    {
      "connector_id": "c7e1-dal-02",
      "version": "2026.6.1",
      "status": "healthy",
      "since": "2025-09-14"
    }
  ],
  "firewall_rules": [
    {
      "id": "nl-fw-01",
      "action": "challenge",
      "expression": "threat_score > 30"
    },
    {
      "id": "nl-fw-02",
      "action": "block",
      "expression": "country in restricted_list"
    },
    {
      "id": "nl-fw-03",
      "action": "rate_limit",
      "expression": "path starts_with '/login'",
      "limit": "20/min"
    }
  ],
  "origin_access_list_note": "origin addresses accept Northlight address ranges only"
}
```

## sftp\_sessions\_2026-07.csv

[Open the file](inputs/sftp_sessions_2026-07.csv) · CSV table, 30 KB

| start\_time | server | account | client\_banner | kex\_agreed | cipher | files | bytes |
|---|---|---|---|---|---|---|---|
| 2026-07-01 00:32:51 | sftp2.trinitybendlabs.com | ctmg-batch | SSH-2.0-OpenSSH\_9.7 | sntrup761x25519-sha512@openssh.com | aes256-gcm@openssh.com | 10 | 384099546 |
| 2026-07-01 02:13:01 | sftp2.trinitybendlabs.com | ctmg-batch | SSH-2.0-OpenSSH\_9.7 | sntrup761x25519-sha512@openssh.com | aes256-gcm@openssh.com | 10 | 150012038 |
| 2026-07-01 03:52:19 | sftp1.trinitybendlabs.com | tpa-ocs | SSH-2.0-OpenSSH\_7.4 | curve25519-sha256 | aes256-gcm@openssh.com | 7 | 471809743 |
| 2026-07-01 14:04:27 | sftp1.trinitybendlabs.com | tpa-ocs | SSH-2.0-OpenSSH\_7.4 | curve25519-sha256 | aes256-gcm@openssh.com | 13 | 875920910 |
| 2026-07-02 00:18:10 | sftp2.trinitybendlabs.com | carrier-fg | SSH-2.0-OpenSSH\_9.6 | sntrup761x25519-sha512@openssh.com | aes256-gcm@openssh.com | 3 | 162239848 |
| 2026-07-02 01:38:54 | sftp2.trinitybendlabs.com | hplan-q | SSH-2.0-OpenSSH\_10.0 | sntrup761x25519-sha512@openssh.com | aes256-gcm@openssh.com | 1 | 353609439 |
| 2026-07-02 07:00:30 | sftp2.trinitybendlabs.com | hplan-q | SSH-2.0-OpenSSH\_10.0 | sntrup761x25519-sha512@openssh.com | aes256-gcm@openssh.com | 11 | 19761785 |
| 2026-07-02 08:26:16 | sftp2.trinitybendlabs.com | carrier-fg | SSH-2.0-OpenSSH\_9.6 | sntrup761x25519-sha512@openssh.com | aes256-gcm@openssh.com | 5 | 795291184 |
| 2026-07-02 09:02:15 | sftp1.trinitybendlabs.com | tpa-ocs | SSH-2.0-OpenSSH\_7.4 | curve25519-sha256 | aes256-gcm@openssh.com | 8 | 857203709 |
| 2026-07-02 11:34:56 | sftp2.trinitybendlabs.com | carrier-fg | SSH-2.0-OpenSSH\_9.6 | sntrup761x25519-sha512@openssh.com | aes256-gcm@openssh.com | 5 | 123402784 |
| 2026-07-02 16:54:21 | sftp2.trinitybendlabs.com | hplan-q | SSH-2.0-OpenSSH\_10.0 | sntrup761x25519-sha512@openssh.com | aes256-gcm@openssh.com | 13 | 668497331 |
| 2026-07-02 20:42:13 | sftp2.trinitybendlabs.com | nbfu-tx | SSH-2.0-OpenSSH\_8.0 | curve25519-sha256 | aes256-gcm@openssh.com | 2 | 212458054 |
| 2026-07-02 22:02:49 | sftp2.trinitybendlabs.com | ctmg-batch | SSH-2.0-OpenSSH\_9.7 | sntrup761x25519-sha512@openssh.com | aes256-gcm@openssh.com | 13 | 705412142 |
| 2026-07-03 01:17:23 | sftp1.trinitybendlabs.com | tbl-payer02 | SSH-2.0-OpenSSH\_9.6p1 Ubuntu-3ubuntu13 | curve25519-sha256 | aes256-gcm@openssh.com | 6 | 403017974 |
| 2026-07-03 06:48:16 | sftp2.trinitybendlabs.com | ctmg-batch | SSH-2.0-OpenSSH\_9.7 | sntrup761x25519-sha512@openssh.com | aes256-gcm@openssh.com | 11 | 523548674 |
| 2026-07-03 07:25:01 | sftp2.trinitybendlabs.com | ctmg-batch | SSH-2.0-OpenSSH\_9.7 | sntrup761x25519-sha512@openssh.com | aes256-gcm@openssh.com | 4 | 580571941 |
| 2026-07-03 15:02:16 | sftp2.trinitybendlabs.com | ctmg-batch | SSH-2.0-OpenSSH\_9.7 | sntrup761x25519-sha512@openssh.com | aes256-gcm@openssh.com | 13 | 548297819 |
| 2026-07-03 16:00:07 | sftp2.trinitybendlabs.com | hplan-q | SSH-2.0-OpenSSH\_10.0 | sntrup761x25519-sha512@openssh.com | aes256-gcm@openssh.com | 4 | 750120463 |
| 2026-07-03 20:58:20 | sftp2.trinitybendlabs.com | carrier-fg | SSH-2.0-OpenSSH\_9.6 | sntrup761x25519-sha512@openssh.com | aes256-gcm@openssh.com | 13 | 869401615 |
| 2026-07-03 22:58:01 | sftp2.trinitybendlabs.com | hplan-q | SSH-2.0-OpenSSH\_10.0 | sntrup761x25519-sha512@openssh.com | aes256-gcm@openssh.com | 9 | 452730530 |
| 2026-07-03 23:39:20 | sftp1.trinitybendlabs.com | tpa-ocs | SSH-2.0-OpenSSH\_7.4 | curve25519-sha256 | aes256-gcm@openssh.com | 14 | 288850043 |
| 2026-07-04 00:45:51 | sftp2.trinitybendlabs.com | carrier-fg | SSH-2.0-OpenSSH\_9.6 | sntrup761x25519-sha512@openssh.com | aes256-gcm@openssh.com | 14 | 375394756 |
| 2026-07-04 03:54:08 | sftp2.trinitybendlabs.com | hplan-q | SSH-2.0-OpenSSH\_10.0 | sntrup761x25519-sha512@openssh.com | aes256-gcm@openssh.com | 9 | 235078498 |
| 2026-07-04 10:12:44 | sftp1.trinitybendlabs.com | tbl-payer01 | SSH-2.0-OpenSSH\_9.3 | curve25519-sha256 | aes256-gcm@openssh.com | 6 | 468622528 |
| 2026-07-04 11:08:02 | sftp1.trinitybendlabs.com | tbl-payer02 | SSH-2.0-OpenSSH\_9.6p1 Ubuntu-3ubuntu13 | curve25519-sha256 | aes256-gcm@openssh.com | 2 | 847777577 |
| 2026-07-04 14:49:33 | sftp1.trinitybendlabs.com | tpa-ocs | SSH-2.0-OpenSSH\_7.4 | curve25519-sha256 | aes256-gcm@openssh.com | 10 | 415003646 |
| 2026-07-05 01:02:54 | sftp2.trinitybendlabs.com | carrier-fg | SSH-2.0-OpenSSH\_9.6 | sntrup761x25519-sha512@openssh.com | aes256-gcm@openssh.com | 10 | 482877033 |
| 2026-07-05 03:51:29 | sftp2.trinitybendlabs.com | carrier-fg | SSH-2.0-OpenSSH\_9.6 | sntrup761x25519-sha512@openssh.com | aes256-gcm@openssh.com | 12 | 25150992 |
| 2026-07-05 09:52:24 | sftp2.trinitybendlabs.com | hplan-q | SSH-2.0-OpenSSH\_10.0 | sntrup761x25519-sha512@openssh.com | aes256-gcm@openssh.com | 5 | 288139852 |
| 2026-07-05 23:29:37 | sftp1.trinitybendlabs.com | tbl-payer02 | SSH-2.0-OpenSSH\_9.6p1 Ubuntu-3ubuntu13 | curve25519-sha256 | aes256-gcm@openssh.com | 3 | 478003782 |
| 2026-07-06 06:26:12 | sftp1.trinitybendlabs.com | tbl-payer01 | SSH-2.0-OpenSSH\_9.3 | curve25519-sha256 | aes256-gcm@openssh.com | 4 | 593848427 |
| 2026-07-06 12:15:55 | sftp2.trinitybendlabs.com | hplan-q | SSH-2.0-OpenSSH\_10.0 | sntrup761x25519-sha512@openssh.com | aes256-gcm@openssh.com | 11 | 667148652 |
| 2026-07-06 23:38:34 | sftp2.trinitybendlabs.com | nbfu-tx | SSH-2.0-OpenSSH\_8.0 | curve25519-sha256 | aes256-gcm@openssh.com | 14 | 14225028 |
| 2026-07-07 09:06:09 | sftp1.trinitybendlabs.com | tbl-payer01 | SSH-2.0-OpenSSH\_9.3 | curve25519-sha256 | aes256-gcm@openssh.com | 7 | 222699703 |
| 2026-07-07 10:57:11 | sftp2.trinitybendlabs.com | ctmg-batch | SSH-2.0-OpenSSH\_9.7 | sntrup761x25519-sha512@openssh.com | aes256-gcm@openssh.com | 1 | 619667015 |
| 2026-07-07 11:01:44 | sftp2.trinitybendlabs.com | ctmg-batch | SSH-2.0-OpenSSH\_9.7 | sntrup761x25519-sha512@openssh.com | aes256-gcm@openssh.com | 7 | 238311571 |
| 2026-07-07 13:01:14 | sftp1.trinitybendlabs.com | tbl-payer02 | SSH-2.0-OpenSSH\_9.6p1 Ubuntu-3ubuntu13 | curve25519-sha256 | aes256-gcm@openssh.com | 4 | 313195887 |
| 2026-07-07 15:14:24 | sftp2.trinitybendlabs.com | ctmg-batch | SSH-2.0-OpenSSH\_9.7 | sntrup761x25519-sha512@openssh.com | aes256-gcm@openssh.com | 2 | 214089462 |
| 2026-07-07 18:26:47 | sftp2.trinitybendlabs.com | carrier-fg | SSH-2.0-OpenSSH\_9.6 | sntrup761x25519-sha512@openssh.com | aes256-gcm@openssh.com | 8 | 885385306 |
| 2026-07-07 21:07:01 | sftp1.trinitybendlabs.com | tpa-ocs | SSH-2.0-OpenSSH\_7.4 | curve25519-sha256 | aes256-gcm@openssh.com | 7 | 305722265 |
| 2026-07-07 23:50:26 | sftp2.trinitybendlabs.com | carrier-fg | SSH-2.0-OpenSSH\_9.6 | sntrup761x25519-sha512@openssh.com | aes256-gcm@openssh.com | 12 | 377341303 |
| 2026-07-08 00:10:38 | sftp2.trinitybendlabs.com | ctmg-batch | SSH-2.0-OpenSSH\_9.7 | sntrup761x25519-sha512@openssh.com | aes256-gcm@openssh.com | 2 | 491438401 |
| 2026-07-08 06:52:29 | sftp2.trinitybendlabs.com | ctmg-batch | SSH-2.0-OpenSSH\_9.7 | sntrup761x25519-sha512@openssh.com | aes256-gcm@openssh.com | 10 | 840191958 |
| 2026-07-08 07:03:09 | sftp1.trinitybendlabs.com | biobank-in | SSH-2.0-OpenSSH\_9.6 | curve25519-sha256 | aes256-gcm@openssh.com | 1 | 615956469 |
| 2026-07-08 07:19:29 | sftp2.trinitybendlabs.com | ctmg-batch | SSH-2.0-OpenSSH\_9.7 | sntrup761x25519-sha512@openssh.com | aes256-gcm@openssh.com | 3 | 888082129 |
| 2026-07-08 08:54:43 | sftp2.trinitybendlabs.com | ctmg-batch | SSH-2.0-OpenSSH\_9.7 | sntrup761x25519-sha512@openssh.com | aes256-gcm@openssh.com | 2 | 853308785 |
| 2026-07-08 21:20:10 | sftp1.trinitybendlabs.com | tpa-ocs | SSH-2.0-OpenSSH\_7.4 | curve25519-sha256 | aes256-gcm@openssh.com | 1 | 145549962 |
| 2026-07-09 01:22:55 | sftp1.trinitybendlabs.com | tpa-ocs | SSH-2.0-OpenSSH\_7.4 | curve25519-sha256 | aes256-gcm@openssh.com | 11 | 173449538 |
| 2026-07-09 02:05:13 | sftp1.trinitybendlabs.com | tbl-payer02 | SSH-2.0-OpenSSH\_9.6p1 Ubuntu-3ubuntu13 | curve25519-sha256 | aes256-gcm@openssh.com | 12 | 100790603 |
| 2026-07-09 06:11:51 | sftp2.trinitybendlabs.com | nbfu-tx | SSH-2.0-OpenSSH\_8.0 | curve25519-sha256 | aes256-gcm@openssh.com | 14 | 616334996 |
| 2026-07-09 09:55:13 | sftp2.trinitybendlabs.com | ctmg-batch | SSH-2.0-OpenSSH\_9.7 | sntrup761x25519-sha512@openssh.com | aes256-gcm@openssh.com | 9 | 49633279 |
| 2026-07-09 12:37:37 | sftp1.trinitybendlabs.com | tpa-ocs | SSH-2.0-OpenSSH\_7.4 | curve25519-sha256 | aes256-gcm@openssh.com | 13 | 477191554 |
| 2026-07-09 15:13:44 | sftp1.trinitybendlabs.com | tpa-ocs | SSH-2.0-OpenSSH\_7.4 | curve25519-sha256 | aes256-gcm@openssh.com | 14 | 161828420 |
| 2026-07-09 17:16:55 | sftp2.trinitybendlabs.com | ctmg-batch | SSH-2.0-OpenSSH\_9.7 | sntrup761x25519-sha512@openssh.com | aes256-gcm@openssh.com | 1 | 145692060 |
| 2026-07-09 17:51:49 | sftp2.trinitybendlabs.com | carrier-fg | SSH-2.0-OpenSSH\_9.6 | sntrup761x25519-sha512@openssh.com | aes256-gcm@openssh.com | 6 | 421033408 |
| 2026-07-09 18:45:00 | sftp1.trinitybendlabs.com | tbl-payer02 | SSH-2.0-OpenSSH\_9.6p1 Ubuntu-3ubuntu13 | curve25519-sha256 | aes256-gcm@openssh.com | 6 | 141729518 |
| 2026-07-09 20:34:52 | sftp1.trinitybendlabs.com | biobank-in | SSH-2.0-OpenSSH\_9.6 | curve25519-sha256 | aes256-gcm@openssh.com | 4 | 22196937 |
| 2026-07-10 00:57:51 | sftp2.trinitybendlabs.com | carrier-fg | SSH-2.0-OpenSSH\_9.6 | sntrup761x25519-sha512@openssh.com | aes256-gcm@openssh.com | 14 | 302398959 |
| 2026-07-10 01:09:46 | sftp2.trinitybendlabs.com | carrier-fg | SSH-2.0-OpenSSH\_9.6 | sntrup761x25519-sha512@openssh.com | aes256-gcm@openssh.com | 8 | 174785584 |

… (154 more rows in the original file)

## vendor\_letters\_2026.pdf

[Open the file](inputs/vendor_letters_2026.pdf) · PDF, 12 KB

```
--- page 1 of 6 ---
Vendor letters on post-quantum readiness, June to July 2026
Page 1
Northlight
Edge delivery and application security
6 July 2026
Our reference: NL-CS-88213
To: Trinity Bend Reference Laboratories, Infrastructure and Platforms
Your sites are post-quantum protected
Thank you for asking about post-quantum readiness. Post-quantum key agreement (X25519MLKEM768)
has been on for every Trinity Bend hostname on Northlight since March 2025. That covers connect,
myresults, catalog and, since it launched, consent.
In June, 93.4% of visits to your hostnames used it. The remainder came from older browsers.
Your patient and provider traffic is protected from harvest-now, decrypt-later attacks, end to end.
You do not need to take any action.
For customers who want to go further, Northlight also supports X25519MLKEM768 when it fetches from an
origin. Northlight offers it on every origin connection and the origin selects. Traffic over a Northlight private
connector always uses it.
We hold FIPS 140-3 validated modules at the edge. Details are in the trust portal.
Customer Success, Northlight

--- page 2 of 6 ---
Vendor letters on post-quantum readiness, June to July 2026
Page 2
Stonevault Archive
Long-term storage for regulated records
14 July 2026
Our reference: SV-2026-3307
To: Trinity Bend Reference Laboratories, Infrastructure and Platforms
Quantum computing and your archive
Several health care customers have asked whether a quantum computer could open the records they keep with us. The
answer is no. Every object is encrypted with AES-256-GCM before it leaves your premises. NIST regards AES-256
as secure against quantum attack, and we hold no key that could open your data.
Because your data is under AES-256, no action is needed on either of your containers.
The annex sets out how objects are sealed, and what we hold for you, as you asked.
Annex A. Sealing modes
Mode
Object contents
Data key, one per object
Where the sealed data key is
kept
R (default)
AES-256-GCM
Sealed to the customer's RSA-3072 public key
(RSA-OAEP)
In the object header, with the
object
S
AES-256-GCM
Sealed with an AES-256 master key that stays in the
customer's own HSM (AES key wrap)
In the object header, with the
object
Containers SEQ and CLIN were created in Mode R in February 2019. The mode of a container can be changed for
new objects at any time. Objects already stored keep their header until they are re-wrapped. Re-wrapping replaces the
header only and does not move the contents. Headers replaced in this way are erased from all copies within 30 days.
Annex B. Objects held on 30 June 2026
Created
SEQ (sequence and variant files)
CLIN (clinical and pathology documents)
2019
310,000
2,204,000
2020
402,000
2,318,000
2021
478,000
2,561,000
2022
521,000
2,640,000
2023
566,000
2,702,000
January to June 2024
291,000
1,377,000
July to December 2024
299,000
1,398,000
2025
612,000
2,846,000
January to June 2026
318,000
1,441,000
Total
3,797,000
19,487,000
No expiry rule is set on either container.
Compliance Office, Stonevault Archive

--- page 3 of 6 ---
Vendor letters on post-quantum readiness, June to July 2026
Page 3
CertSight
Certificate and encryption intelligence
23 July 2026
Our reference: CS-260721
To: Trinity Bend Reference Laboratories, Infrastructure and Platforms
Quantum readiness summary, scan of 21 July 2026
CertSight scanned 143 addresses that Trinity Bend runs or connects to. Your quantum readiness score is
71 out of 100.
Grade
Addresses
Meaning
A
28
Quantum ready. TLS 1.3, forward secrecy and a strong certificate
B
23
Good. Move to TLS 1.3 to reach grade A. Includes 2 SSH addresses, which are not
scored
C
88
RSA-2048 certificate. Highest quantum risk
D
4
No forward secrecy
What to do first. RSA-2048 is the first key a quantum computer will break. Re-issue the certificates
graded C and D with RSA-4096 or ECDSA P-384 keys. This alone would bring your score to about 94.
What is already done. Addresses graded A use TLS 1.3 with forward secrecy. Each session has its own
key, so recorded traffic cannot be decrypted later.
The full results are in the attached CSV file.
CertSight Assessment Team

--- page 4 of 6 ---
Vendor letters on post-quantum readiness, June to July 2026
Page 4
Palisade Networks
Secure connectivity
29 June 2026
Our reference: PN-TB-2026-041
To: Trinity Bend Reference Laboratories, Infrastructure and Platforms
Post-quantum VPN options for PalisadeOS
You asked what PalisadeOS offers today and what is coming.
PalisadeOS 11.1 (your hub)
PalisadeOS 12.1
Availability
Current long-term release, supported to
2029
Generally available since 5 May 2026
Post-quantum pre-shared key,
RFC 8784
Yes, IKEv2 only (since 10.2)
Yes, IKEv2 only
ML-KEM in IKEv2, RFC 9370
No
Yes, if both ends run it
Module validation
FIPS 140-3, certificate Active
Submitted. On the Modules in Process
list. No date
With RFC 8784 set to mandatory, a tunnel will not come up without the extra key. Set to optional, it comes
up without the key if the other end does not have it loaded.
We recommend that all customers retire IKEv1. It is no longer maintained by the IETF and will be removed
in a future release.
PalisadeOS 11.1 tunnels that use IKEv2 with AES-256 already have quantum-resistant encryption.
Product Security, Palisade Networks

--- page 5 of 6 ---
Vendor letters on post-quantum readiness, June to July 2026
Page 5
Ridgeline Systems
Application delivery
8 July 2026
Our reference: RS-PSIRT-2026-19
To: Trinity Bend Reference Laboratories, Infrastructure and Platforms
Ridgeline ADC release and validation status
This replaces our letter of January 2026.
Release
Status
Post-quantum key exchange
Cryptographic module
16.4 (installed on both of
your pairs)
Supported to June 2028
X25519Kyber768Draft00, as a
technology preview
FIPS 140-2 Level 1,
certificate Active
17.1
Long-term release,
supported to 2031
None
FIPS 140-3 Level 1,
certificate Active
17.5
Generally available since 2
June 2026
X25519MLKEM768 and
SecP256r1MLKEM768
FIPS 140-3 submitted. On the
Modules in Process list. No
date
A high-availability pair must run the same release on both units. Separate pairs may differ. The technology preview
in 16.4 will not be updated.
Release 16.4 is FIPS validated and fully supported, so there is no need to upgrade before 2028.
Product Security, Ridgeline Systems

--- page 6 of 6 ---
Vendor letters on post-quantum readiness, June to July 2026
Page 6
QuantaLane
Quantum key distribution
20 July 2026
Our reference: QL-PROP-0772
To: Trinity Bend Reference Laboratories, Infrastructure and Platforms
Protecting your Dallas to Richardson line
Trinity Bend copies every patient record across leased fiber to its Richardson recovery site. That line is
your single largest quantum exposure. Quantum key distribution (QKD) closes it with keys protected by the
laws of physics.
You may have been told to wait for mathematical replacements instead. Consider three points.
1. The new NIST algorithms are unproven. One candidate, SIKE, was broken in 2022 on a single
processor core.
2. HIPAA requires covered entities to use quantum-safe encryption for patient data by 2030.
3. The National Security Agency is moving its own systems off today's public-key encryption. QKD gets
you there now.
We propose a 12-month trial on the Richardson line for $186,000, starting in October.
Solutions Team, QuantaLane
```

## vpn\_tunnel\_export\_2026-07-31.csv

[Open the file](inputs/vpn_tunnel_export_2026-07-31.csv) · CSV table, 5 KB

| tunnel\_id | peer\_name | peer\_ip | built | ike\_version | ike\_mode | auth\_method | credential\_source | ike\_proposal | esp\_proposal | pfs\_group | ppk\_config | ppk\_in\_last\_sa | peer\_platform | peer\_rfc8784\_support | last\_rekey |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| T-01 | Elm Fork Regional Health | 203.0.113.17 | 2014 | IKEv1 | main | pre-shared-key | KMS-generated, 256-bit (2022 re-key) | aes256-sha256-group14 | aes256-sha256 | group14 | n/a | n/a | PalisadeOS 10.4 | yes | 2026-07-31 12:16 |
| T-02 | Pecan Creek Health | 198.51.100.24 | 2015 | IKEv1 | main | pre-shared-key | KMS-generated, 256-bit (2022 re-key) | aes256-sha256-group14 | aes256-sha256 | group14 | n/a | n/a | PalisadeOS 11.0 | yes | 2026-07-31 03:15 |
| T-03 | Red Bluff Community Hospital | 203.0.113.31 | 2013 | IKEv1 | main | pre-shared-key | KMS-generated, 256-bit (2022 re-key) | aes256-sha256-group14 | aes256-sha256 | group14 | n/a | n/a | Harrow VPN 6.1 | no | 2026-07-31 13:07 |
| T-04 | Bluestem Children's Hospital | 198.51.100.38 | 2012 | IKEv1 | main | pre-shared-key | KMS-generated, 256-bit (2023 re-key) | aes256-sha256-group14 | aes256-sha256 | group14 | n/a | n/a | PalisadeOS 10.4 | yes | 2026-07-31 07:35 |
| T-05 | Llano Gap Hospital District | 203.0.113.45 | 2016 | IKEv1 | main | pre-shared-key | KMS-generated, 256-bit (2022 re-key) | aes256-sha256-group14 | aes256-sha256 | group14 | n/a | n/a | Stratus Edge 9.2 | yes | 2026-07-31 03:09 |
| T-06 | Sabine Ridge Clinics | 198.51.100.52 | 2016 | IKEv1 | main | pre-shared-key | KMS-generated, 256-bit (2022 re-key) | aes256-sha256-group14 | aes256-sha256 | group14 | n/a | n/a | Harrow VPN 6.1 | no | 2026-07-31 10:42 |
| T-07 | Caprock Surgical Partners | 203.0.113.59 | 2015 | IKEv1 | main | pre-shared-key | KMS-generated, 256-bit (2022 re-key) | aes128-sha256-group14 | aes128-sha256 | group14 | n/a | n/a | PalisadeOS 10.4 | yes | 2026-07-31 00:54 |
| T-08 | Mill Race Family Health | 198.51.100.66 | 2017 | IKEv1 | main | pre-shared-key | Set by site at install, 9 characters | aes256-sha256-group14 | aes256-sha256 | group14 | n/a | n/a | Stratus Edge 9.2 | yes | 2026-07-31 00:53 |
| T-09 | Tule Draw Medical Center | 203.0.113.73 | 2017 | IKEv1 | main | pre-shared-key | Set by site at install, 11 characters | aes256-sha256-group14 | aes256-sha256 | group14 | n/a | n/a | PalisadeOS 10.4 | yes | 2026-07-31 02:50 |
| T-10 | Lark Hill Rural Clinics | 198.51.100.80 | 2016 | IKEv1 | main | pre-shared-key | Set by site at install, 8 characters | aes256-sha256-group14 | aes256-sha256 | group14 | n/a | n/a | Harrow VPN 6.1 | no | 2026-07-31 08:53 |
| T-11 | Bosque Valley Hospital | 203.0.113.87 | 2018 | IKEv1 | main | rsa-signature | RSA-2048 certificate, internal CA 02 | aes256-sha256-group14 | aes256-sha256 | group14 | n/a | n/a | PalisadeOS 11.0 | yes | 2026-07-31 02:21 |
| T-12 | Northgate Trinity Health Alliance | 198.51.100.94 | 2020 | IKEv2 | - | pre-shared-key | KMS-generated, 256-bit (2024 re-key) | aes256-sha384-group20 | aes256-gcm | group20 | off | no | PalisadeOS 11.1 | yes | 2026-07-31 01:05 |
| T-13 | Meridian Plains Hospitals | 203.0.113.101 | 2020 | IKEv2 | - | pre-shared-key | KMS-generated, 256-bit (2024 re-key) | aes256-sha384-group20 | aes256-gcm | group20 | off | no | Stratus Edge 10.0 | yes | 2026-07-31 12:16 |
| T-14 | Palo Duro Medical System | 198.51.100.108 | 2021 | IKEv2 | - | pre-shared-key | KMS-generated, 256-bit (2024 re-key) | aes256-sha384-group19 | aes256-gcm | group19 | off | no | Harrow VPN 7.0 | no | 2026-07-31 07:13 |
| T-15 | Brazos Fork Physicians | 203.0.113.115 | 2021 | IKEv2 | - | pre-shared-key | KMS-generated, 256-bit (2024 re-key) | aes256-sha384-group20 | aes256-gcm | group20 | off | no | PalisadeOS 11.0 | yes | 2026-07-31 03:04 |
| T-16 | Stillwater Fertility Network | 198.51.100.122 | 2022 | IKEv2 | - | pre-shared-key | KMS-generated, 256-bit (2024 re-key) | aes256-sha384-group20 | aes256-gcm | group20 | off | no | PalisadeOS 11.1 | yes | 2026-07-31 13:12 |
| T-17 | Ironline Occupational Health | 203.0.113.129 | 2021 | IKEv2 | - | pre-shared-key | KMS-generated, 256-bit (2024 re-key) | aes256-sha384-group19 | aes128-gcm | group19 | off | no | Stratus Edge 10.0 | yes | 2026-07-31 07:38 |
| T-18 | Family court services vendor | 198.51.100.136 | 2023 | IKEv2 | - | certificate | ECDSA P-384, internal CA 02 | aes256-sha384-group20 | aes256-gcm | group20 | off | no | PalisadeOS 11.0 | yes | 2026-07-31 01:06 |
| T-19 | Caddo Prairie Public Health District | 203.0.113.143 | 2023 | IKEv2 | - | certificate | ECDSA P-384, internal CA 02 | aes256-sha384-group20 | aes256-gcm | group20 | off | no | PalisadeOS 11.1 | yes | 2026-07-31 11:21 |
| T-20 | Billing services firm | 198.51.100.150 | 2023 | IKEv2 | - | certificate | RSA-3072, internal CA 02 | aes256-sha384-group20 | aes256-gcm | group20 | off | no | Stratus Edge 10.0 | yes | 2026-07-31 01:36 |
| T-21 | Analyzer manufacturer | 203.0.113.157 | 2022 | IKEv2 | - | certificate | ECDSA P-384, internal CA 02 | aes256-sha384-group20 | aes256-gcm | group20 | off | no | Harrow VPN 7.0 | no | 2026-07-31 13:05 |
| T-22 | Bluebonnet Crossing Health | 198.51.100.164 | 2026 | IKEv2 | - | certificate | ECDSA P-384, internal CA 02 | aes256-sha384-group20 | aes256-gcm | group20 | mandatory | yes | PalisadeOS 11.1 | yes | 2026-07-31 01:17 |
| T-23 | Concho Bend Clinics | 203.0.113.171 | 2026 | IKEv2 | - | certificate | ECDSA P-384, internal CA 02 | aes256-sha384-group20 | aes256-gcm | group20 | mandatory | yes | PalisadeOS 11.1 | yes | 2026-07-31 10:49 |
| T-24 | Post Oak Specialty Hospital | 198.51.100.178 | 2026 | IKEv2 | - | certificate | ECDSA P-384, internal CA 02 | aes256-sha384-group20 | aes256-gcm | group20 | optional | no | PalisadeOS 11.0 | yes | 2026-07-31 01:22 |

… (more columns in the original file)

## work\_items\_and\_windows.xlsx

[Open the file](inputs/work_items_and_windows.xlsx) · Excel workbook, 8 KB

**Sheet: Work items**

| Candidate work, network and platform teams |   |   |   |   |   |
|---|---|---|---|---|---|
| Estimates by Arjun Wagner and Laura Weber, 14 August 2026. 28 engineer-days are free between 14 September and the freeze on 20 November. W-01 and W-02 are pencilled in and use all 28. |   |   |   |   |   |
| Days after the freeze are allocated at the 10 December committee. |   |   |   |   |   |
| Item | Work | Engineer-days | Unit days | Change no. | Notes |
| W-01 | Re-issue certificates CertSight graded C or D as RSA-4096 | 11.5 for the batch | 11.5 | CHG-30398 | Public and internal certificates |
| W-02 | Move IKEv1 tunnels to IKEv2 with certificate authentication | 1.5 per tunnel; 11 tunnels = 16.5 | 1.5 | CHG-30417 | Closes audit finding IA-2025-14 (IKEv1 to be gone by 31 March 2027). Adding a post-quantum pre-shared key (PPK, RFC 8784) in the same change is +0.5 per tunnel and needs W-03 first and a peer that supports it |
| W-03 | PPK key handling: generation in KMS, escrow, exchange procedure with peers | 3.0 once | 3 |   | Needed before the next PPK tunnel. April's three were done by hand and the procedure was never written |
| W-04 | Turn on PPK, mandatory, on a tunnel that is already IKEv2 | 1.0 per tunnel | 1 |   | Needs W-03 and a peer that supports RFC 8784 |
| W-05 | Hub firewall to PalisadeOS 12.1, then ML-KEM on tunnels | 8.0, then 1.5 per tunnel | 8 |   | All tunnels share the hub. Peer must also run a release with ML-KEM; none does yet |
| W-06 | Load balancer pair to Ridgeline 17.1 | 6.0 per pair | 6 |   |   |
| W-07 | Load balancer pair to Ridgeline 17.5 with X25519MLKEM768 on | 7.0 per pair | 7 |   | Applies to every address on the pair |
| W-08 | Move a published address from one load balancer pair to the other | 1.5 per address | 1.5 |   |   |
| W-09 | Northlight private connector for an origin now fetched over the Internet | 2.0 per hostname | 2 |   | As done for consent in 2025 |
| W-10 | Stonevault: switch new objects from Mode R to Mode S | 4.0 once | 4 |   | Both containers. Key held in our HSM |
| W-11 | Stonevault: re-wrap objects already stored to Mode S | 1.0 per 400,000 objects | 1 |   | Needs W-10 first |
| W-12 | Stonevault: run the expiry job on a container | 0.5 per container | 0.5 |   | Not run since the contract began in 2019 |
| W-13 | sftp1 to OpenSSH 9.9, as sftp2 | 3.0 | 3 |   | Server side only |
| W-14 | Change MACsec keying on a leased line (802.1X or pre-shared CAK) | 1.0 per line | 1 |   | Both ends are ours. Sunday, no outage window needed |
| W-15 | Automated certificate issue and renewal (ACME) for public certificates | 12.0 | 12 |   | Public certificates are renewed by hand today, about 1.25 hours each |
| W-16 | QuantaLane key distribution trial on the Richardson line | 15.0 | 15 |   | Plus \$186,000 for a 12-month trial |

**Sheet: Change windows**

| Change windows to year end |   |   |   |   |   |
|---|---|---|---|---|---|
| One hub firewall window takes up to four tunnels. Work that needs no outage window can run any week. |   |   |   |   |   |
| Change no. | From | To | Scope | Planned | Status |
| CHG-30398 | 2026-09-19 | 2026-09-20 | Load balancer pair B | W-01 certificate re-issue, public batch | Pencilled |
| - | 2026-09-26 | 2026-09-27 | Load balancer pair A | Open |   |
| CHG-30417a | 2026-10-17 | 2026-10-18 | Hub firewall | W-02 tunnels T-01 to T-04 | Pencilled |
| - | 2026-10-24 | 2026-10-25 | Load balancer pair B | Open |   |
| CHG-30417b | 2026-10-31 | 2026-11-01 | Hub firewall | W-02 tunnels T-05 to T-08 | Pencilled |
| - | 2026-11-07 | 2026-11-08 | Load balancer pair A | Open |   |
| CHG-30417c | 2026-11-14 | 2026-11-15 | Hub firewall | W-02 tunnels T-09 to T-11 | Pencilled |
| - | 2026-11-20 | 2027-01-04 | All | Year-end change freeze |   |
