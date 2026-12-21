# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Crossgate\_bulletin\_CB-2026-07.pdf

[Open the file](inputs/Crossgate_bulletin_CB-2026-07.pdf) · PDF, 3 KB

```
Crossgate Trust Services   CB-2026-07
Page 1
Crossgate Trust Services
Customer bulletin CB-2026-07. February 20, 2026
Client authentication is leaving our public TLS certificates
Browser root programs now require public TLS hierarchies to be used for server authentication only.
Crossgate is removing the client authentication purpose (clientAuth, OID 1.3.6.1.5.5.7.3.2) from all
certificates issued under Crossgate TLS RSA CA G4 and its successors.
Date
What changes
October 20, 2025
clientAuth no longer included by default. Available on request.
April 30, 2026
Last day to order, renew or reissue a public TLS certificate with clientAuth.
May 1, 2026
All new, renewed and reissued public TLS certificates carry serverAuth only. No
exceptions.
Certificates issued before May 1, 2026 keep the purposes they were issued with and stay valid until they
expire. We will not revoke them for this reason.
Who needs to act
You need to act if a system presents a Crossgate certificate to prove its own identity to somebody else’s
server. This is usually called mutual TLS. A website that only presents its certificate to visitors is not
affected, even if the certificate lists clientAuth today.
What to use instead
Use your own private CA, or a certificate issued by the party you connect to. Crossgate also sells a
hosted private CA. Its root is not in browser or operating system trust stores.
Automation
Your account includes ACME with external account binding for all domain-validated orders at no charge.
Account 40-11862, Reedy Fork Mills, Inc.
Questions: support@crossgatetrust.com
```

## GOV-003\_How\_We\_Write\_Standards\_v4.0.pdf

[Open the file](inputs/GOV-003_How_We_Write_Standards_v4.0.pdf) · PDF, 4 KB

```
--- page 1 of 2 ---
Reedy Fork Mills, Inc.   GOV-003 v4.0   Internal
Page 1
GOV-003 How we write standards
Version 4.0. Effective January 5, 2026. Owner: Standards Council. Chair: Diana Fields, Internal Audit.
1. What a standard is
A policy says what we care about. A standard says what must be true. A procedure says how to do it.
Keep them apart. Product names, menu paths and commands go in procedures.
A standard covers the whole company unless its scope says otherwise and says why.
2. Layout
Use these headings in this order: Purpose, Scope, Roles, Requirements, Exceptions, Transition,
References, Revision history. Keep the body to 12 pages or fewer, not counting appendices.
3. Writing a requirement
3.1 Give every requirement its own number. One requirement, one “shall”.
3.2 Name the role that has to do it. Do not name people.
3.3 Say what evidence shows it is met. Someone from Audit who was not in the room must be able to
pass or fail it from that evidence.
3.4 Do not use “should”, “where practical”, “strong”, “appropriate”, “industry standard” or “as soon as
possible” in a requirement.
3.5 Put numbers that change often in a table so they can be revised without rewriting the text.
4. Effective dates and transition
4.1 A standard takes effect on the first day of the month after the Council approves it.
4.2 The Council will not approve a requirement that systems are known to miss on the effective date
unless the Transition section gives them a date. The systems must be listed by name in a companion
schedule, each with an owner and a date.
4.3 Work that has to start before the effective date is brought to the Council in the cover note. The
responsible director can start it without waiting.
5. Exceptions
5.1 An exception names the system, the requirement, the reason, what protects us meanwhile, the owner
and the end date.
5.2 An exception lasts no more than 12 months. It can be renewed once, by the Council.
5.3 Nobody at Reedy Fork can grant an exception to a law, a regulation or a contract. If a requirement
comes from one of those, say so in the requirement.
5.4 A whole division, plant or store group cannot be excepted as a class.
6. What comes to the Council

--- page 2 of 2 ---
Reedy Fork Mills, Inc.   GOV-003 v4.0   Internal
Page 2
6.1 The standard, the companion schedule and a cover note of one page. The note says what changes,
who it lands on, what was asked for and turned down, and which decisions are wanted.
6.2 The Council meets on the second Thursday of the month. The next meeting is April 9, 2026. Papers
go out a week ahead.
```

## STD-014\_Encryption\_Standard\_v2.3.docx

[Open the file](inputs/STD-014_Encryption_Standard_v2.3.docx) · Word document, 38 KB

#### STD-014 Encryption Standard

| Item        | Value                              |
|-------------|------------------------------------|
| Version     | 2.3                                |
| Effective   | September 1, 2021                  |
| Owner       | Director, Security Engineering     |
| Approved by | Standards Council, August 12, 2021 |
| Next review | September 2022                     |

##### 1. Purpose

This standard says how Reedy Fork Mills protects information with encryption.

##### 2. Scope

All systems owned or run by Reedy Fork Mills, Inc. and its divisions, in every office, plant, store and cloud account.

##### 3. Roles

Security Engineering owns this standard. System owners follow it. Internal Audit checks it.

##### 4. Requirements

**4.1 Algorithms**

4.1.1 Data shall be encrypted with AES using a key of 128 bits or more. 3DES may be used until December 31, 2023.

4.1.2 RSA keys shall be at least 2048 bits.

4.1.3 SHA-1 should not be used for new systems.

4.1.4 Only strong, industry-standard algorithms shall be used.

**4.2 Data in transit**

4.2.1 Traffic crossing the internet shall use TLS 1.2 or higher.

4.2.2 Internal traffic should be encrypted where practical.

**4.3 Data at rest**

4.3.1 Confidential data shall be encrypted at rest. Disk, database, file or column encryption all satisfy this requirement.

4.3.2 Passwords shall be hashed.

**4.4 Government and card data**

4.4.1 CUI shall be protected with FIPS-compliant encryption.

4.4.2 Stored card numbers shall be encrypted or hashed.

**4.5 Certificates**

4.5.1 All certificates, public or internal, shall be valid for no more than 398 days.

4.5.2 Public-facing and internal web services shall use certificates from the approved public provider.

4.5.3 Certificates shall be replaced 30 days before they expire.

4.5.4 Wildcard certificates may be used to cut down on the number of certificates.

4.5.5 One certificate may serve several purposes where the key usage allows.

**4.6 Keys**

4.6.1 Keys shall be stored securely.

4.6.2 Keys protecting confidential data shall be rotated at least every two years.

4.6.3 Retired keys shall be destroyed within 12 months of rotation.

4.6.4 Private keys shall not be sent by email.

##### 5. Exceptions

Exceptions may be approved by the Director, Security Engineering. Plants are excepted where equipment does not support encryption.

##### 6. Transition

Systems that do not meet this standard shall be brought into line as soon as practical.

##### 7. References

PCI DSS 3.2.1. NIST SP 800-171. NIST SP 800-57. FIPS 140-2.

##### 8. Revision history

| Version | Date           | Change                                    |
|---------|----------------|-------------------------------------------|
| 1.0     | March 2014     | First issue                               |
| 2.0     | June 2018      | TLS 1.0 retired at the internet edge      |
| 2.2     | October 2020   | Certificate life cut from 825 to 398 days |
| 2.3     | September 2021 | 3DES end date added. Titles updated       |

## STD-014\_comments\_2026-03-13.docx

[Open the file](inputs/STD-014_comments_2026-03-13.docx) · Word document, 37 KB

#### STD-014 rewrite: comments so far

Working session March 11, 2026, Elm Street 4B, plus what came in by chat through March 13. Notes by Anna Crawford. These are what people asked for. Nothing here is agreed.

##### Larry Salazar, Plant Engineering

- Asks that plants be left out of the certificate rules altogether, like last time. Every browser-world change turns into somebody driving to Union with a laptop.

- A stop outside the shutdowns costs a shift. He had three last year and does not want any this year.

- The panels that carry our root will take a certificate from our own CA today. The OEM-image panels will not until somebody loads the root.

- The loom controllers are not getting new firmware. Cordova put theirs in a cell in 2023. Union has the same firewall in a crate, install was pushed for budget.

##### Anna Crawford, Infrastructure

- Our CA is not held to the browser rules. Suggests everything marked internal goes to our own CA on the two-year template we use now, and we stop worrying about it.

- Only company-managed devices have our root. We do not push it to phones or laptops we do not own.

- Hours are in the effort workbook. They do not stretch.

- Likes a flat 30 days before expiry for renewals because everybody remembers it.

##### Layla Porter, Government Contracts Compliance

- We have 11 DLA and prime contracts calling for CMMC Level 2. Assessment is booked for the week of November 9, 2026.

- Wants the standard to say FIPS everywhere, all divisions, so there is nothing to argue about.

- Wants it written down that validated builds in the enclave are never changed without a new validation certificate. That is why the VPN gateway is still on 7.2.4.

- Asks whether certificates on file that say 140-2 are good enough to carry us through the assessment.

##### Diane Stone, Retail Systems

- Our card assessor is in on September 14. Last year's report was clean under the old standard.

- Says the settlement archive is covered because the disks are encrypted, and the loyalty table is covered because a hash cannot be turned back into a card number.

- Worried a flat ban on 3DES switches off 412 card terminals.

- Store controllers only ever talk to our own registers and handhelds.

##### Martha Espinoza, B2B Integration

- Every AS2 partner loads our certificate by hand. Last August's change took five weeks of calls and two partners still missed orders.

- Would like to keep the one edi certificate for everything. It is one date to remember.

- Five partners still send and receive 3DES. Nobody has told them to stop.

##### Diana Fields, Internal Audit

- Wants no exceptions and everything effective the day it passes. The last version had so many outs she could not write a finding against it.

- Wants to be able to test each line without asking us what it means.

##### Luz Moreno, Database and Platform

- Destroys keys on the 12-month mark because 4.6.3 says to. Has never been asked to restore anything older than a year.

- Would rather not re-encrypt old tapes. There are about 2,900.

##### Jacqueline Woods, Legal

- Will send contract wording and the hold list separately.

- A contract amendment with a large customer takes about four months.

## cert\_inventory\_2026-03-13.csv

[Open the file](inputs/cert_inventory_2026-03-13.csv) · CSV table, 115 KB

| cert\_id | serial | common\_name | issuer | key | sig\_hash | not\_before | not\_after | eku | host | platform | site | exposure | clients | owner\_group | change\_method |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C-1001 | 9E2ED883984B4BF7 | shop.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2025-06-11 | 2026-07-13 | serverAuth, clientAuth | gso-adc-01b | BIG-IP | Greensboro DC | internet | Public / customers | Network Services | manual |
| C-1002 | B0AB1D629E9246EA | str043.stores.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2025-06-22 | 2026-06-22 | serverAuth, clientAuth | str043-ctl | Store controller | Store 043 | internal | Store registers and handhelds (MDM) | Store Systems | manual |
| C-1003 | 3AC8D1A5B691B9C1 | str015.stores.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2026-02-20 | 2027-03-24 | serverAuth | str015-ctl | Store controller | Store 015 | internal | Store registers and handhelds (MDM) | Store Systems | manual |
| C-1004 | 4CB09E7EDE2028C9 | safety-orient.corp.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2025-10-16 | 2026-11-17 | serverAuth, clientAuth | gso-app-154 | IIS | Greensboro DC | internal | Contractor laptops | HR Systems | manual |
| C-1005 | 64FC35D0DEC6DC8B | gso-sql-12.corp.reedyforkmills.com | RFM Issuing CA 2 | RSA 2048 | sha256 | 2024-12-31 | 2026-12-31 | serverAuth, clientAuth | gso-sql-12 | Windows server | Greensboro DC | internal | Server to server, domain hosts | Database Team | autoenroll |
| C-1006 | 8F7771CF44B28A13 | fraud-svc.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2026-01-03 | 2026-07-02 | serverAuth | managed | Cloud managed | Azure East US 2 | internet | Public / customers | Cloud Team | auto |
| C-1007 | E21415735A2E9DB1 | gso-srv-236.corp.reedyforkmills.com | RFM Issuing CA 2 | RSA 2048 | sha256 | 2025-12-13 | 2027-06-19 | serverAuth, clientAuth | gso-srv-236 | Windows server | Greensboro DC | internal | Domain members | Server Team | autoenroll |
| C-1008 | 6DC5E455EAA7B3B3 | costing.corp.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2026-01-24 | 2027-02-25 | serverAuth | gso-app-139 | IIS | Greensboro DC | internal | Domain PCs | Business Apps | manual |
| C-1009 | 33BF60BEA76D34DA | rcf-opc-01.ot.reedyforkmills.com | RFM Issuing CA 1 | RSA 2048 | sha1 | 2025-01-19 | 2026-12-05 | serverAuth | rcf-opc-01 | Plant HMI / gateway | Rhyne Creek Finishing | internal | HMI panels, RFM root loaded | Plant Systems | manual, at the machine |
| C-1010 | DB7CF62EA3E45D30 | search.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2026-02-11 | 2027-02-11 | serverAuth | gso-lnx-039 | Linux web | Greensboro DC | internet | Public / customers | Linux Team | manual |
| C-1011 | 4A034C25374091CA | bids-old.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2024-04-16 | 2025-05-18 | serverAuth, clientAuth | gso-ret-04 | IIS | Greensboro DC | internet | Public / customers | Web Team | manual |
| C-1012 | AB68802E65ED033D | www.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2025-11-10 | 2026-12-12 | serverAuth | gso-adc-02a | BIG-IP | Greensboro DC | internet | Public / customers | Network Services | manual |
| C-1013 | A614BC7EB2A5A366 | gso-srv-238.corp.reedyforkmills.com | RFM Issuing CA 2 | RSA 2048 | sha256 | 2025-02-09 | 2027-02-09 | serverAuth, clientAuth | gso-srv-238 | Windows server | Greensboro DC | internal | Domain members | Server Team | autoenroll |
| C-1014 | 605D232B44196E29 | gso-sql-18.corp.reedyforkmills.com | RFM Issuing CA 2 | RSA 2048 | sha256 | 2025-05-16 | 2027-05-16 | serverAuth, clientAuth | gso-sql-18 | Windows server | Greensboro DC | internal | Server to server, domain hosts | Database Team | autoenroll |
| C-1015 | 8D5B21341BAA3DD7 | api2.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2025-07-28 | 2026-08-29 | serverAuth, clientAuth | gso-adc-01a | BIG-IP | Greensboro DC | internet | Public / customers | Network Services | manual |
| C-1016 | 29202F4BEBB45193 | rcf-hmi-03.ot.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2025-10-31 | 2026-12-02 | serverAuth | rcf-hmi-03 | Plant HMI / gateway | Rhyne Creek Finishing | internal | HMI panels, RFM root loaded | Plant Systems | manual, at the machine |
| C-1017 | 276621EF31F8CCB8 | hbs-old.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2024-07-02 | 2025-08-03 | serverAuth, clientAuth | gso-ret-09 | BIG-IP | Greensboro DC | internet | Public / customers | Web Team | manual |
| C-1018 | BB8D353C671925F3 | gso-sql-30.corp.reedyforkmills.com | RFM Issuing CA 2 | RSA 2048 | sha256 | 2024-04-28 | 2026-04-28 | serverAuth, clientAuth | gso-sql-30 | Windows server | Greensboro DC | internal | Server to server, domain hosts | Database Team | autoenroll |
| C-1019 | AE45CC9999CF44E1 | \*.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2025-10-06 | 2026-11-07 | serverAuth, clientAuth | gso-web-060 | IIS | Greensboro DC | internet | Public / customers | Web Team | manual |
| C-1020 | AE45CC9999CF44E1 | \*.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2025-10-06 | 2026-11-07 | serverAuth, clientAuth | gso-adc-01a | BIG-IP | Greensboro DC | internet | Public / customers | Network Services | manual |
| C-1021 | 280F10028FAF73C2 | str066.stores.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2025-08-22 | 2026-08-22 | serverAuth, clientAuth | str066-ctl | Store controller | Store 066 | internal | Store registers and handhelds (MDM) | Store Systems | manual |
| C-1022 | 074502AC65458413 | hbs-plc-gw-03.ot.reedyforkmills.com | RFM Issuing CA 2 | RSA 2048 | sha256 | 2025-07-08 | 2027-06-19 | serverAuth | hbs-plc-gw-03 | Plant HMI / gateway | Haw Bend Spinning | internal | HMI panels, RFM root loaded | Plant Systems | manual, at the machine |
| C-1023 | 8D5B21341BAA3DD7 | api2.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2025-07-28 | 2026-08-29 | serverAuth, clientAuth | gso-adc-01b | BIG-IP | Greensboro DC | internet | Public / customers | Network Services | manual |
| C-1024 | D4273C8F3B2F1125 | wms-admin.corp.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2025-04-25 | 2026-04-25 | serverAuth, clientAuth | gso-app-136 | IIS | Greensboro DC | internal | Company handhelds (MDM) | Business Apps | manual |
| C-1025 | 403EAAE28A566B2E | str058.stores.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2025-11-17 | 2026-12-19 | serverAuth | str058-ctl | Store controller | Store 058 | internal | Store registers and handhelds (MDM) | Store Systems | manual |
| C-1026 | D6E7C4C59165A46E | design-share-ext.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2025-12-20 | 2027-01-21 | serverAuth | gso-jav-019 | Java app server | Greensboro DC | internet | Suppliers | ERP Team | manual |
| C-1027 | 4FA800C879CA26AD | str036.stores.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2026-02-06 | 2027-03-10 | serverAuth | str036-ctl | Store controller | Store 036 | internal | Store registers and handhelds (MDM) | Store Systems | manual |
| C-1028 | AF0A0713EA221A9E | fabricfinder.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2025-11-10 | 2026-12-12 | serverAuth | gso-adc-02b | BIG-IP | Greensboro DC | internet | Public / customers | Network Services | manual |
| C-1029 | 03F6A2830363F475 | ucm-sub.corp.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2025-03-28 | 2026-04-29 | serverAuth, clientAuth | gso-apl-12 | Appliance (file upload) | Greensboro DC | internal | Managed laptops | Network Services | manual |
| C-1030 | E81ACC29BE7710AE | myshift.corp.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2025-10-11 | 2026-10-11 | serverAuth, clientAuth | gso-app-152 | IIS | Greensboro DC | internal | Associates' personal phones on plant wifi | HR Systems | manual |
| C-1031 | 2B108BCAF36BB78E | contract.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2025-09-10 | 2026-10-12 | serverAuth, clientAuth | gso-web-028 | IIS | Greensboro DC | internet | Suppliers | Sales Systems | manual |
| C-1032 | 9169FF04932231AD | ab-test.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2026-02-01 | 2026-07-31 | serverAuth | managed | Cloud managed | Azure East US 2 | internet | Public / customers | Cloud Team | auto |
| C-1033 | 19ECDA7ED78436F2 | gso-srv-273.corp.reedyforkmills.com | RFM Issuing CA 2 | RSA 2048 | sha256 | 2024-11-12 | 2026-11-12 | serverAuth, clientAuth | gso-srv-273 | Windows server | Burlington DR | internal | Domain members | Server Team | autoenroll |
| C-1034 | DF329BE5740361EA | gso-srv-256.corp.reedyforkmills.com | RFM Issuing CA 2 | RSA 2048 | sha256 | 2025-01-12 | 2027-01-12 | serverAuth, clientAuth | gso-srv-256 | Windows server | Burlington DR | internal | Domain members | Server Team | autoenroll |
| C-1035 | 6A68804BAC938F17 | press.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2025-03-16 | 2026-04-17 | serverAuth, clientAuth | gso-adc-01b | BIG-IP | Greensboro DC | internet | Public / customers | Network Services | manual |
| C-1036 | 3CFAEC701539131B | printmgr.corp.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2025-06-14 | 2026-06-14 | serverAuth, clientAuth | gso-app-115 | IIS | Greensboro DC | internal | Domain PCs; managed laptops | Plant Systems | manual |
| C-1037 | 35824FDAB7A41CEE | ev-charge.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2026-03-05 | 2026-09-01 | serverAuth | managed | Cloud managed | Azure East US 2 | internet | Public / customers | Cloud Team | auto |
| C-1038 | BF2675999916B770 | shipping-desk.corp.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2026-01-15 | 2027-02-16 | serverAuth | gso-app-135 | IIS | Greensboro DC | internal | Company handhelds (MDM) | Server Team | manual |
| C-1039 | 50A185F0A31464FD | san-mgmt.corp.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2025-10-06 | 2026-11-07 | serverAuth, clientAuth | gso-apl-16 | Appliance (file upload) | Greensboro DC | internal | Domain PCs | Network Services | manual |
| C-1040 | D9F5656EF1CE7F35 | str007.stores.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2025-03-27 | 2026-04-28 | serverAuth, clientAuth | str007-ctl | Store controller | Store 007 | internal | Store registers and handhelds (MDM) | Store Systems | manual |
| C-1041 | FBF6FD45255E12D4 | gso-sql-32.corp.reedyforkmills.com | RFM Issuing CA 2 | RSA 2048 | sha256 | 2025-08-30 | 2027-06-19 | serverAuth, clientAuth | gso-sql-32 | Windows server | Greensboro DC | internal | Server to server, domain hosts | Database Team | autoenroll |
| C-1042 | 04D5D68DE9D488C3 | gso-srv-269.corp.reedyforkmills.com | RFM Issuing CA 2 | RSA 2048 | sha256 | 2025-07-18 | 2027-06-19 | serverAuth, clientAuth | gso-srv-269 | Windows server | Greensboro DC | internal | Domain members | Server Team | autoenroll |
| C-1043 | 0C40085F33F6FBC6 | str024.stores.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2025-08-29 | 2026-09-30 | serverAuth, clientAuth | str024-ctl | Store controller | Store 024 | internal | Store registers and handhelds (MDM) | Store Systems | manual |
| C-1044 | 9F1F9B1C9BFBCBA3 | cor-plc-gw-02.ot.reedyforkmills.com | RFM Issuing CA 2 | RSA 2048 | sha256 | 2024-07-25 | 2026-07-25 | serverAuth | cor-plc-gw-02 | Plant HMI / gateway | Cordova Weaving | internal | HMI panels, RFM root loaded | Plant Systems | manual, at the machine |
| C-1045 | AE45CC9999CF44E1 | \*.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2025-10-06 | 2026-11-07 | serverAuth, clientAuth | gso-web-063 | IIS | Greensboro DC | internet | Public / customers | Web Team | manual |
| C-1046 | FDF156BB984ED90C | gso-srv-209.corp.reedyforkmills.com | RFM Issuing CA 2 | RSA 2048 | sha256 | 2026-02-11 | 2027-06-19 | serverAuth, clientAuth | gso-srv-209 | Windows server | Burlington DR | internal | Domain members | Server Team | autoenroll |
| C-1047 | 04D6BE36B11A38A2 | ddp-svc-01.ot.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2026-01-17 | 2027-02-18 | serverAuth | ddp-svc-01 | Plant HMI / gateway | Danville Dye &amp; Print | internal | OEM service laptops | Plant Systems | manual, at the machine |
| C-1048 | 355FC3E4E8C9BDD4 | autodiscover.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2026-02-06 | 2027-02-06 | serverAuth | gso-lnx-033 | Linux web | Greensboro DC | internet | Public / customers | Linux Team | manual |
| C-1049 | 283C44A071671FF0 | mattress-tick.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2026-01-11 | 2027-02-12 | serverAuth | gso-web-036 | IIS | Greensboro DC | internet | Suppliers | Web Team | manual |
| C-1050 | D7DE8E0103E88507 | email-svc.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2026-03-06 | 2026-09-02 | serverAuth | managed | Cloud managed | Azure East US 2 | internet | Public / customers | Cloud Team | auto |
| C-1051 | D075D3F1E58F2F12 | ddp-hmi-01.ot.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2025-08-01 | 2026-09-02 | serverAuth, clientAuth | ddp-hmi-01 | Plant HMI / gateway | Danville Dye &amp; Print | internal | HMI panels, RFM root loaded | Plant Systems | manual, at the machine |
| C-1052 | 85228348FF24CB2D | forms.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2026-01-19 | 2027-02-20 | serverAuth | gso-web-017 | IIS | Greensboro DC | internet | Dealers and reps | Web Team | manual |
| C-1053 | 39047FF0A265975B | und-gw-01.ot.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2026-01-30 | 2027-03-03 | serverAuth | und-gw-01 | Plant HMI / gateway | Union Denim | internal | HMI panels, RFM root loaded | Plant Systems | manual, at the machine |
| C-1054 | 197F60DA2EEF9447 | gso-srv-234.corp.reedyforkmills.com | RFM Issuing CA 2 | RSA 2048 | sha256 | 2025-03-03 | 2027-03-03 | serverAuth, clientAuth | gso-srv-234 | Windows server | Greensboro DC | internal | Domain members | Server Team | autoenroll |
| C-1055 | 6D2617EAACF0EF39 | trade.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2026-01-10 | 2027-01-10 | serverAuth | gso-adc-01b | BIG-IP | Greensboro DC | internet | Public / customers | Network Services | manual |
| C-1056 | 8AA4CA90F3F3B07E | str009.stores.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2025-05-13 | 2026-05-13 | serverAuth, clientAuth | str009-ctl | Store controller | Store 009 | internal | Store registers and handhelds (MDM) | Store Systems | manual |
| C-1057 | EFAE6F73832832E7 | invoice-portal.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2025-08-30 | 2026-10-01 | serverAuth, clientAuth | gso-jav-017 | Java app server | Greensboro DC | internet | Customers | ERP Team | manual |
| C-1058 | DA1ADCA338DA7D49 | gso-srv-228.corp.reedyforkmills.com | RFM Issuing CA 2 | RSA 2048 | sha256 | 2025-10-28 | 2027-06-19 | serverAuth, clientAuth | gso-srv-228 | Windows server | Greensboro DC | internal | Domain members | Server Team | autoenroll |
| C-1059 | A0AAB36654C3EB8F | maint-plan.corp.reedyforkmills.com | Crossgate TLS RSA CA G4 | RSA 2048 | sha256 | 2026-02-25 | 2027-02-25 | serverAuth | gso-app-126 | IIS | Greensboro DC | internal | Company handhelds (MDM) | Server Team | manual |

… (432 more rows and more columns in the original file)

## contract\_security\_terms\_2026-03-12.pdf

[Open the file](inputs/contract_security_terms_2026-03-12.pdf) · PDF, 4 KB

```
--- page 1 of 2 ---
Reedy Fork Mills, Inc. Legal   Privileged and confidential
Page 1
Security and certificate terms in current contracts
Extracts pulled by Jacqueline Woods, Legal, March 12, 2026. Quoted as signed. Privileged and
confidential. Anything not listed here has no certificate or encryption wording beyond “reasonable
security”.
TM-2022-018 Piedmont Crescent Bank, Treasury Services
9.4 Client shall authenticate to the Service with an X.509 client certificate. Client may use a certificate
issued by a commercial authority or by Client’s own authority, provided the issuing chain has been
registered with Bank.
9.5 Client shall register a replacement certificate or chain not less than ninety (90) days before the
certificate in use expires. Bank may suspend payment origination on expiry of an unreplaced certificate.
MSA-2023-044 Halvorsen Stores, Master Supply Agreement
Exhibit F, 3.1 Supplier shall connect to the Halvorsen Partner Interface using mutual TLS.
Exhibit F, 3.2 Supplier’s client certificate shall chain to a publicly trusted root authority. Certificates issued
by Supplier’s internal authority will be rejected.
Exhibit F, 3.3 Supplier shall give sixty (60) days’ written notice of any change of client certificate.
Exhibit F, 3.6 Interruption of the Partner Interface for more than 24 hours is a service failure under
Section 12 (chargeback of 2% of open orders per day).
Section 21.2 This Agreement, including its exhibits, may be changed only by written amendment signed
by both parties.
RT-2022-007 Tidewater Merchant Services, Card Acceptance
7.2 Merchant’s gateway certificate may be issued by a public authority or a Merchant-operated authority.
The chain shall be registered with Tidewater not less than sixty (60) days before first use.
7.5 Merchant shall comply with the current version of the Payment Card Industry Data Security Standard.
TP-2019-247 Big Elm Stores, Trading Partner Agreement
4.3 The AS2 signing and encryption certificate shall be RSA 2048 bits or stronger, shall have a validity
period of not less than twelve (12) months when delivered, and may be self-signed.
4.4 Changes require forty-five (45) days’ notice.
TP-2020-254 Stoneline Finishing, Subcontract for finishing services
6.1 Finisher receives Controlled Unclassified Information under this Subcontract. The clauses in
Attachment 2 flow down, including DFARS 252.204-7012 and 252.204-7021.
6.2 Each party shall protect CUI in transit as those clauses require.

--- page 2 of 2 ---
Reedy Fork Mills, Inc. Legal   Privileged and confidential
Page 2
SUB-2024-112 Kestrel Ridge Defense, Subcontract
Attachment 2 flows down DFARS 252.204-7012 and 252.204-7021, CMMC Level 2 (third-party
assessment).
8.8 Access to the Exchange Portal uses a client certificate issued by Kestrel Ridge. Kestrel Ridge renews
it.
DLA prime contracts (11), common wording
Contractor shall maintain CMMC Level 2 status for information systems that process, store or transmit
CUI for the life of the contract. DFARS 252.204-7012 and 252.204-7021 apply.
```

## crypto\_use\_register.xlsx

[Open the file](inputs/crypto_use_register.xlsx) · Excel workbook, 10 KB

**Sheet: Uses**

| Where we use encryption, hashing and signing |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Filled in by system owners, February 2026. Compiled by L. Moreno 3/11/2026. |   |   |   |   |   |   |   |   |   |   |   |   |
| Use ID | System | Division | Data class | Where | Mechanism | Module and validation | Where the key lives | Key rotation | What happens to the old key | Data kept for | Owner | Notes |
| U-01 | Corporate ERP database | Corporate | Financial, PII | At rest | AES-256, database-level | Vendor library, no certificate on file | HSM | Every 2 years | Destroyed 12 months after rotation | Live system, re-encrypted at rotation | Luz Moreno |   |
| U-02 | Corporate ERP backups | Corporate | Financial, PII | Backup | AES-256 | Backup software, no certificate on file | Backup key server | Each January | Destroyed 12 months after rotation | 7 years | Luz Moreno | Old media is not re-encrypted. Key BKP-ERP-24 (2024 backups) destroyed 2026-01-15. BKP-ERP-25 is next, January 2027. |
| U-03 | HR and payroll database | Corporate | PII | At rest | AES-256, column-level | Vendor library, no certificate on file | HSM | Every 2 years | Destroyed 12 months after rotation | Live system, re-encrypted at rotation | Luz Moreno |   |
| U-04 | HR document archive | Corporate | PII | At rest | AES-256, file-level | Archive product, no certificate on file | Application keystore | Every 3 years | Kept, decrypt only | Employment plus 30 years | Luz Moreno |   |
| U-05 | Employee laptops, corporate | Corporate | Internal | At rest | AES-256 full disk | OS built-in, FIPS mode off | TPM, recovery key in directory | On rebuild | Discarded | n/a | Anna Crawford | 5,140 machines |
| U-06 | Corporate file shares | Corporate | Internal | At rest | AES-256, volume | Storage array | Array key manager | Never | n/a | Per schedule | Anna Crawford |   |
| U-07 | Domain sign-in hashes | Corporate | Credentials | Hash | Directory default | OS built-in | n/a | n/a | n/a | n/a | Anna Crawford |   |
| U-08 | Supplier portal passwords | Corporate | Credentials | Hash | bcrypt, cost 12 | Application library | n/a | n/a | n/a | n/a | Luz Moreno |   |
| U-09 | Sample-room web app passwords | Home | Credentials | Hash | MD5, no salt | Application code | n/a | n/a | n/a | n/a | Luz Moreno | 310 accounts, written in 2009 |
| U-10 | Fabric formulation library | Performance Fabrics | Trade secret | At rest | AES-256, file-level | Document system, no certificate on file | HSM | Every 2 years | Kept, decrypt only | 25 years | Luz Moreno | Synced nightly to Burlington DR over P-44 |
| U-11 | Settlement archive | Retail | Cardholder data | At rest | AES-256, LUKS volume encryption on server disks | Linux kernel | Passphrase file on the same server | Never | n/a | 18 months | Diane Stone | Full card numbers in flat files. Mounted whenever the server is up. No other protection on the files. |
| U-12 | Loyalty match table | Retail | Cardholder data | Hash | SHA-256 of full card number, no salt, no key | Application code | n/a | n/a | n/a | 24 months | Diane Stone | 2.3 million rows. Links repeat shoppers across stores. First six and last four stored in the next column. |
| U-13 | Online checkout | Retail | Tokens only | At rest | Processor tokens | Processor | n/a | n/a | n/a | 13 months | Diane Stone | Card number never reaches us |
| U-14 | Store card terminals | Retail | Cardholder data, PIN | In transit | 3DES DUKPT for PIN, validated P2PE for card data | Terminal hardware, PCI-approved | Inside terminal, injected by provider | Per transaction | Handled by provider | n/a | Diane Stone | 412 terminals. Tidewater owns the keys. Swap to AES DUKPT terminals due 2028. |
| U-15 | Store controller to HQ | Retail | Business | In transit | TLS 1.2 | OS built-in | Store controller | With certificate | n/a | n/a | Diane Stone |   |
| U-16 | Store Wi-Fi | Retail | Business | In transit | WPA2-Enterprise, AES-CCMP | Access points | n/a | n/a | n/a | n/a | Diane Stone |   |
| U-17 | Gift card ledger | Retail | Business | At rest | AES-128, column-level | Database built-in | Database keystore | Yearly | Re-encrypted, then destroyed | 7 years | Diane Stone |   |
| U-18 | Retail data warehouse backups | Retail | Business, PII | Backup | AES-256 | Backup software, no certificate on file | Backup key server | Each January | Destroyed 12 months after rotation | 3 years | Luz Moreno | Old media is not re-encrypted |
| U-19 | Enclave file server | Military Fabrics | CUI | At rest | AES-256 full disk | OS built-in, FIPS mode on. FIPS 140-2 certificate on file (GC-11), active | TPM and HSM | On rebuild | Discarded | Contract plus 6 years | Layla Porter |   |
| U-20 | Enclave VPN gateway | Military Fabrics | CUI | In transit | AES-256-GCM, IKEv2 | FIPS 140-2 certificate on file (GC-14) lists build 7.2.4 only | Gateway | Yearly | Destroyed | n/a | Layla Porter | Running 7.2.4. Build 7.2.9 (Feb 24) fixes a sign-in bypass the vendor rates critical and says is being used. Faces the internet. Upgrade on hold, 7.2.9 is not on the certificate. |
| U-21 | Enclave laptops | Military Fabrics | CUI | At rest | AES-256 full disk | FIPS 140-3 certificate on file (GC-19), active | TPM | On rebuild | Discarded | n/a | Layla Porter | 86 machines |
| U-22 | Design share, Stokesdale | Military Fabrics | CUI | At rest | AES-256 | NAS appliance. Data sheet says FIPS compliant. No certificate on file | NAS | Never | n/a | Contract plus 6 years | Layla Porter | NAS sits in the open engineering area |
| U-23 | Stokesdale to test lab link | Military Fabrics | CUI | In transit | WireGuard (ChaCha20-Poly1305) | Open source, no certificate on file | Config file | Never | n/a | n/a | Larry Salazar | Set up during the 2024 lab move |
| U-24 | Enclave secure file exchange | Military Fabrics | CUI | In transit and at rest | AES-256-GCM, TLS 1.2 | FIPS 140-3 certificate on file (GC-21), active | HSM | Yearly | Kept, decrypt only | Contract plus 6 years | Layla Porter | Outside parties can be invited. 11 partners on it today |
| U-25 | Enclave backups | Military Fabrics | CUI | Backup | AES-256 | FIPS 140-2 certificate on file (GC-12), active | Enclave HSM | Each January | Destroyed 12 months after rotation | Contract plus 6 years | Layla Porter | Old media is not re-encrypted |
| U-26 | Enclave email | Military Fabrics | CUI | In transit | S/MIME, AES-256 | FIPS 140-3 certificate on file (GC-20), active | Smart cards | 3 years | Kept, decrypt only | Contract plus 6 years | Layla Porter |   |
| U-27 | B2B gateway, enclave listener | Military Fabrics | CUI | In transit | AES-256 payload on P-23, 3DES on P-22 | FIPS 140-3 certificate on file (GC-22), active. FIPS mode is set per partner, on for P-23, off for P-22 | HSM | With certificate | n/a | 90 days | Martha Espinoza |   |
| U-28 | B2B gateway, all other partners | Corporate | Business | In transit | AES or 3DES, see partner list | Same product, FIPS mode off | HSM | With certificate | Kept, decrypt only | 90 days | Martha Espinoza |   |
| U-29 | Loom controllers to HMI, Cordova | Denim | Operational | In transit | TLS 1.0 | Controller firmware, no update offered | Controller | Never | n/a | n/a | Larry Salazar | 64 looms. Own network cell behind a firewall. Controllers replaced in the 2028 capital plan. |
| U-30 | Loom controllers to HMI, Union | Denim | Operational | In transit | TLS 1.0 | Controller firmware, no update offered | Controller | Never | n/a | n/a | Larry Salazar | 48 looms. Flat plant network, no cell firewall. |
| U-31 | Dye recipe server, Rhyne Creek | Denim | Trade secret | In transit | TLS 1.2 | OS built-in | Server | With certificate | n/a | n/a | Larry Salazar |   |
| U-32 | Plant historian replication | Corporate | Operational | In transit | TLS 1.2 | OS built-in | Historian | With certificate | n/a | n/a | Larry Salazar |   |
| U-33 | Remote maintenance tunnel, Haw Bend | Denim | Operational | In transit | WireGuard (ChaCha20-Poly1305) | Open source | Config file | Yearly | Discarded | n/a | Larry Salazar | No CUI at this plant |
| U-34 | Boiler telemetry | Corporate | Operational | In transit | None, plain Modbus | n/a | n/a | n/a | n/a | n/a | Larry Salazar | Serial to local panel, never leaves the boiler house |
| U-35 | Quality records archive | Corporate | Business | At rest | AES-256, file-level | Archive product, no certificate on file | Backup key server | Every 2 years | Destroyed 12 months after rotation | 10 years | Luz Moreno | Old files are not re-encrypted. Key QRA-23 (2023 and 2024 files) rotated out 2025-06-30, due for destruction 2026-06-30. |
| U-36 | EHS incident system backups | Corporate | PII, medical | Backup | AES-256 | Backup software, no certificate on file | Backup key server | Each April | Destroyed 12 months after rotation | 5 years | Luz Moreno | Old media is not re-encrypted. Key BKP-EHS-24 rotated out 2025-04-30, due for destruction 2026-04-30. |
| U-37 | Email archive | Corporate | Internal | At rest | AES-256 | Cloud provider | Provider-managed | Provider | Provider keeps versions | 7 years | Anna Crawford |   |
| U-38 | Cloud storage, web images | Retail | Public | At rest | AES-256 | Cloud provider | Provider-managed | Provider | Provider keeps versions | 2 years | Diane Stone |   |
| U-39 | Cloud database, storefront | Retail | PII | At rest | AES-256 | Cloud provider | Cloud key vault, our key | Yearly | Old versions kept, decrypt only | 3 years | Diane Stone |   |
| U-40 | CCTV recordings | Corporate | Internal | At rest | AES-128 | Recorder built-in | Recorder | Never | n/a | 30 days | Larry Salazar |   |
| U-41 | Mobile devices | Corporate | Internal | At rest | Device default | Device built-in | Device | On wipe | n/a | n/a | Anna Crawford | 2,260 phones and handhelds |
| U-42 | Code signing | Corporate | Integrity | Signature | RSA 4096 and RSA 3072, SHA-256 | HSM | HSM | With certificate | n/a | n/a | Anna Crawford | See certificate list, Crossgate Code Signing CA G2 |
| U-43 | Admin password vault | Corporate | Credentials | At rest | AES-256-GCM | Vault product, no certificate on file | HSM | Yearly | Re-encrypted, then destroyed | n/a | Anna Crawford |   |
| U-44 | Source code secrets | Corporate | Credentials | At rest | None | n/a | Plain text in 9 repositories | n/a | n/a | n/a | Luz Moreno | Found in the January clean-up, 41 keys and passwords |
| U-45 | Guest Wi-Fi | Corporate | Public | In transit | WPA2 with shared password | Access points | n/a | Quarterly | n/a | n/a | Anna Crawford |   |

## hold\_list\_2026-03-16.eml

[Open the file](inputs/hold_list_2026-03-16.eml) · email, 1 KB

```
From: Jacqueline Woods <jacqueline.woods@reedyforkmills.com>
To: Pamela Stallworth <pamela.stallworth@reedyforkmills.com>
Cc: Luz Moreno <luz.moreno@reedyforkmills.com>
Date: Mon, 16 Mar 2026 11:42:08 -0400
Subject: Hold list and retention, for 014

Pamela,

Here's what's on hold as of today. Contract wording went to Anna last week.

LH-2023-02  Dorsett v. Reedy Fork (wage claim). Payroll records 2019 to 2022. Copies were exported and handed to outside counsel, who keeps them. Nothing further needed from IT.

LH-2025-06  Cordova loom 14 injury. Incident, inspection and medical records for Cordova from January 2024 on, live and backup copies. Issued June 9, 2025. Trial date October 2026. Nothing in scope may be destroyed, altered or made unreadable until I release it.

LH-2025-11  Sunfade claim, outdoor fabric. Quality test records for style 7714, 2023 and 2024. Those sit in the quality records archive. Issued November 18, 2025. Open. Same terms.

Retention periods on Luz's register match the schedule we filed, so please don't shorten those. Tax and payroll are the ones outsiders come asking for.

Jacqueline

Jacqueline Woods
Associate General Counsel
Reedy Fork Mills, Inc., Greensboro, NC
```

## partner\_connections.xlsx

[Open the file](inputs/partner_connections.xlsx) · Excel workbook, 10 KB

**Sheet: Connections**

| Trading partner and outside connections |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B2B Integration, M. Espinoza. Pulled 3/12/2026. Where it says see contract, Legal has the wording. |   |   |   |   |   |   |   |   |   |   |   |   |
| Conn ID | Partner | What moves | Protocol | Data class | Our certificate in use | How partner trusts it | Change notice (days) | Payload encryption | Signature hash | Transport | Contract ref | Notes |
| P-01 | Ashby &amp; Rowe Department Stores | Orders, ASNs, invoices | AS2 | Business | edi.reedyforkmills.com (TLS, signing and decryption) | Our certificate loaded by hand | 30 | AES-256 | SHA-256 | HTTPS, TLS 1.2 | TP-2017-107 |   |
| P-02 | Pinecrest Home Centers | Orders, ASNs, invoices | AS2 | Business | edi.reedyforkmills.com (TLS, signing and decryption) | Our certificate loaded by hand | 30 | AES-256 | SHA-256 | HTTPS, TLS 1.2 | TP-2018-114 |   |
| P-03 | Larkspur Outfitters | Orders, ASNs, invoices | AS2 | Business | edi.reedyforkmills.com (TLS, signing and decryption) | Our certificate loaded by hand | 14 | AES-128 | SHA-256 | HTTPS, TLS 1.2 | TP-2019-121 |   |
| P-04 | Marlow Uniform Supply | Orders, ASNs, invoices | AS2 | Business | edi.reedyforkmills.com (TLS, signing and decryption) | Our certificate loaded by hand | 45 | AES-256 | SHA-256 | HTTPS, TLS 1.2 | TP-2020-128 |   |
| P-05 | Tri-County Linen Service | Orders, ASNs, invoices | AS2 | Business | edi.reedyforkmills.com (TLS, signing and decryption) | Our certificate loaded by hand | 30 | AES-256 | SHA-256 | HTTPS, TLS 1.2 | TP-2021-135 |   |
| P-06 | Beckwith Yarns | POs out, invoices in | AS2 | Business | edi.reedyforkmills.com (TLS, signing and decryption) | Our certificate loaded by hand | 30 | 3DES | SHA-256 | HTTPS, TLS 1.2 | TP-2022-142 | Says AES needs their new translator, go-live Sept 2026 |
| P-07 | Southern Loom Supply | POs out, invoices in | AS2 | Business | edi.reedyforkmills.com (TLS, signing and decryption) | Our certificate loaded by hand | 14 | AES-256 | SHA-256 | HTTPS, TLS 1.2 | TP-2023-149 |   |
| P-08 | Grayling Outdoor | Orders, ASNs, invoices | AS2 | Business | edi.reedyforkmills.com (TLS, signing and decryption) | Our certificate loaded by hand | 45 | AES-256 | SHA-256 | HTTPS, TLS 1.2 | TP-2024-156 |   |
| P-09 | Hotel Linens of America | Orders, ASNs, invoices | AS2 | Business | edi.reedyforkmills.com (TLS, signing and decryption) | Our certificate loaded by hand | 30 | AES-128 | SHA-256 | HTTPS, TLS 1.2 | TP-2016-163 |   |
| P-10 | Delmar Children's Wear | Orders, ASNs, invoices | AS2 | Business | edi.reedyforkmills.com (TLS, signing and decryption) | Our certificate loaded by hand | 30 | AES-256 | SHA-256 | HTTPS, TLS 1.2 | TP-2017-170 |   |
| P-11 | Ostrander Chemical | POs out, invoices in | AS2 | Business | edi.reedyforkmills.com (TLS, signing and decryption) | Our certificate loaded by hand | 30 | 3DES | SHA-1 | HTTPS, TLS 1.2 | TP-2018-177 | No plan yet |
| P-12 | Fairmont Bedding Retail | Orders, ASNs, invoices | AS2 | Business | edi.reedyforkmills.com (TLS, signing and decryption) | Our certificate loaded by hand | 60 | AES-128 | SHA-256 | HTTPS, TLS 1.2 | TP-2019-184 |   |
| P-13 | Cardinal Thread | POs out, invoices in | AS2 | Business | edi.reedyforkmills.com (TLS, signing and decryption) | Our certificate loaded by hand | 14 | AES-256 | SHA-256 | HTTPS, TLS 1.2 | TP-2020-191 |   |
| P-14 | Juniper Street Brands | Orders, ASNs, invoices | AS2 | Business | edi.reedyforkmills.com (TLS, signing and decryption) | Our certificate loaded by hand | 30 | AES-256 | SHA-256 | HTTPS, TLS 1.2 | TP-2021-198 |   |
| P-15 | Westlake Workwear | Orders, ASNs, invoices | AS2 | Business | edi.reedyforkmills.com (TLS, signing and decryption) | Our certificate loaded by hand | 30 | AES-128 | SHA-256 | HTTPS, TLS 1.2 | TP-2022-205 |   |
| P-16 | Norden Apparel Group | Orders, ASNs, invoices | AS2 | Business | edi.reedyforkmills.com (TLS, signing and decryption) | Our certificate loaded by hand | 45 | AES-256 | SHA-256 | HTTPS, TLS 1.2 | TP-2023-212 |   |
| P-17 | Pruitt Packaging | POs out, invoices in | AS2 | Business | edi.reedyforkmills.com (TLS, signing and decryption) | Our certificate loaded by hand | 14 | 3DES | SHA-256 | HTTPS, TLS 1.2 | TP-2024-219 | Can switch any time, nobody has asked |
| P-18 | Saluda River Cotton Co-op | POs out, invoices in | AS2 | Business | edi.reedyforkmills.com (TLS, signing and decryption) | Our certificate loaded by hand | 30 | AES-128 | SHA-256 | HTTPS, TLS 1.2 | TP-2016-226 |   |
| P-19 | Hearthside Catalog | Orders, ASNs, invoices | AS2 | Business | edi.reedyforkmills.com (TLS, signing and decryption) | Our certificate loaded by hand | 30 | AES-256 | SHA-256 | HTTPS, TLS 1.2 | TP-2017-233 |   |
| P-20 | Coastal Uniform &amp; Safety | Orders, ASNs, invoices | AS2 | Business | edi.reedyforkmills.com (TLS, signing and decryption) | Our certificate loaded by hand | 30 | AES-256 | SHA-256 | HTTPS, TLS 1.2 | TP-2018-240 |   |
| P-21 | Big Elm Stores | Orders, ASNs, invoices | AS2 | Business | edi.reedyforkmills.com (TLS, signing and decryption) | Our certificate loaded by hand | see contract | AES-128 | SHA-256 | HTTPS, TLS 1.2 | TP-2019-247 |   |
| P-22 | Stoneline Finishing | Finishing specs and test data for military duck (drawings attached) | AS2 | CUI | edi.reedyforkmills.com (TLS, signing and decryption) | Our certificate loaded by hand | 30 | 3DES | SHA-256 | HTTPS, TLS 1.2 | TP-2020-254 | Their ERP vendor quotes 2027 |
| P-23 | Mercer Military Outfitters | Cut tickets and marked spec sheets, DLA orders | AS2 | CUI | edi.reedyforkmills.com (TLS, signing and decryption) | Our certificate loaded by hand | 30 | AES-256 | SHA-256 | HTTPS, TLS 1.2 | TP-2021-261 |   |
| P-24 | Tabor Trims &amp; Labels | POs out, invoices in | AS2 | Business | edi.reedyforkmills.com (TLS, signing and decryption) | Our certificate loaded by hand | 14 | AES-128 | SHA-256 | HTTPS, TLS 1.2 | TP-2022-268 |   |
| P-25 | Vanderhoek Textiles (NL) | Orders, ASNs, invoices | AS2 | Business | edi.reedyforkmills.com (TLS, signing and decryption) | Our certificate loaded by hand | 30 | AES-256 | SHA-256 | HTTPS, TLS 1.2 | TP-2023-275 |   |
| P-26 | Pee Dee Dyestuffs | POs out, invoices in | AS2 | Business | edi.reedyforkmills.com (TLS, signing and decryption) | Our certificate loaded by hand | 30 | 3DES | SHA-1 | HTTPS, TLS 1.2 | TP-2024-282 | Replacing EDI package, Q4 2026 |
| P-27 | Lindley Home Fashions | Orders, ASNs, invoices | AS2 | Business | edi.reedyforkmills.com (TLS, signing and decryption) | Our certificate loaded by hand | 30 | AES-128 | SHA-256 | HTTPS, TLS 1.2 | TP-2016-289 |   |
| P-28 | Summit Trail Gear | Orders, ASNs, invoices | AS2 | Business | edi.reedyforkmills.com (TLS, signing and decryption) | Our certificate loaded by hand | 45 | AES-256 | SHA-256 | HTTPS, TLS 1.2 | TP-2017-296 |   |
| P-29 | Rowan Pallet &amp; Carton | POs out, invoices in | AS2 | Business | edi.reedyforkmills.com (TLS, signing and decryption) | Our certificate loaded by hand | 14 | AES-256 | SHA-256 | HTTPS, TLS 1.2 | TP-2018-303 |   |
| P-30 | Piedmont Crescent Bank | Payments, positive pay, statements | HTTPS API, mutual TLS | Financial | treas-h2h.reedyforkmills.com (client) | Chain uploaded to bank portal | see contract | TLS only | SHA-256 | TLS 1.2 | TM-2022-018 |   |
| P-31 | Halvorsen Stores | Inventory, orders, chargebacks | HTTPS API, mutual TLS | Business | hlv-client.reedyforkmills.com (client) | see contract | see contract | TLS only | SHA-256 | TLS 1.3 | MSA-2023-044 | Largest Home division customer, 17% of sales |
| P-32 | Blue Heron Logistics | Tenders, tracking | HTTPS API, mutual TLS | Business | tms-client.reedyforkmills.com (client) | Thumbprint pinned | 30 | TLS only | SHA-256 | TLS 1.2 | LOG-2021-009 |   |
| P-33 | Carolina Benefit Partners | Eligibility files | HTTPS API, mutual TLS | PII | bene-client.reedyforkmills.com (client) | Any chain we send them | 45 | PGP, AES-256 | SHA-256 | TLS 1.2 | HR-2020-031 |   |
| P-34 | Tidewater Merchant Services | Card settlement | HTTPS API, mutual TLS | Cardholder data | rtl-gw-client.reedyforkmills.com (client) | see contract | see contract | TLS, plus JWE AES-256-GCM | SHA-256 | TLS 1.2 | RT-2022-007 |   |
| P-35 | Gift card processor (Nutley Prepaid) | Gift card activations | HTTPS API, mutual TLS | Business | rtl-gw-client.reedyforkmills.com (client) | Chain, any issuer | 30 | TLS only | SHA-256 | TLS 1.2 | RT-2022-011 | Same certificate as P-34 |
| P-36 | Ridgeway Customs Brokers | Entry filings | HTTPS API, mutual TLS | Business | customs-api.reedyforkmills.com (client) | We upload it ourselves | 0 | TLS only | SHA-256 | TLS 1.2 | LOG-2023-015 |   |
| P-37 | Kestrel Ridge Defense | Technical data package exchange | HTTPS portal, mutual TLS | CUI | Client certificate issued to us by Kestrel Ridge | Their own CA | n/a | TLS only | SHA-384 | TLS 1.2 | SUB-2024-112 | Connects from the enclave |
| P-38 | Foxglove Analytics | Web analytics feed | HTTPS API, key in header | Business | none | n/a | n/a | TLS only | n/a | TLS 1.3 | MK-2024-003 |   |
| P-39 | Yadkin Payroll Tax Filing | Quarterly filings | SFTP | PII | none (SSH key, Ed25519) | Host key | n/a | PGP, AES-256 | SHA-256 | SSH | HR-2019-006 |   |
| P-40 | Cotton exchange price feed | Prices in | SFTP | Public | none (SSH key, RSA 3072) | Host key | n/a | none | SHA-256 | SSH | CM-2018-002 |   |
| P-41 | Old Fort Freight Audit | Freight bills | SFTP | Business | none (SSH key, RSA 1024) | Host key | n/a | none | SHA-1 (ssh-rsa) | SSH | LOG-2014-001 | Their server is end of life, replacement due June 2026 |
| P-42 | Danville Municipal Utilities | Meter readings | SFTP | Business | none (SSH key, RSA 2048) | Host key | n/a | none | SHA-256 | SSH | UT-2020-004 |   |
| P-43 | Greige goods mill, Monclova MX | ERP access | Site-to-site VPN | Business | none (pre-shared key) | n/a | n/a | 3DES, IKEv1 | SHA-1 | IPsec | JV-2015-001 | Their firewall is being swapped in August 2026 |
| P-44 | Burlington DR to Greensboro DC | Replication | Site-to-site VPN | All but CUI | ikev2 machine certs, RFM Issuing CA 2 | Our chain | n/a | AES-256-GCM, IKEv2 | SHA-384 | IPsec | internal |   |

## pki\_effort\_FY26.xlsx

[Open the file](inputs/pki_effort_FY26.xlsx) · Excel workbook, 8 KB

**Sheet: Rates**

| PKI effort, worked up from FY25 tickets |   |   |   |   |   |
|---|---|---|---|---|---|
| A. Crawford, 3/13/2026. Count rows in the certificate list, not unique serials. Anything not seen since New Year is gone, skip it. |   |   |   |   |   |
| Platform (as named in the certificate list) | Manual renewal, hours per install | Can it be automated? | Automation: one-time setup hours | Automation: hours per install | Comment |
| BIG-IP | 2 | Yes | 90 | 1 | Each node is its own install even when the pair shares a certificate |
| IIS | 3 | Yes | 110 | 1.5 | Works for internal names too, we control the DNS |
| Linux web | 1.5 | Yes | 30 | 0.5 |   |
| Java app server | 5 | Yes | 160 | 4 | Keystores, and every one is a little different |
| Store controller | 2 | Yes | 140 | 1 |   |
| Appliance (file upload) | 4 | No |   |   | Web page upload only |
| Plant HMI / gateway | 8 | No |   |   | Somebody has to be at the machine, includes the drive |
| B2B gateway | 3 | No |   |   | Plus partner calls, about 1.5 hours per partner per change. That comes out of Martha's group, not mine |
| Cloud managed | 0 | Already is |   |   |   |

**Sheet: Other work**

| Job | Hours | Comment |
|---|---|---|
| Move one install from a Crossgate certificate to our own CA | 3 | Any platform. After that it still has to be renewed by hand at the same hours as before, on whatever life we give it (IIS on our own CA renews itself) |
| Stand up a new issuing CA under the existing root | 80 | Key ceremony, templates, revocation, push to devices. Six weeks start to finish |
| Discovery scanner rollout | 60 | Nice to have |
| Put one appliance or plant box behind a BIG-IP | 12 | Only if the box can live with a proxy in front of it |
| Load the RFM root on an OEM panel image | 6 | Needs the OEM on site during a shutdown |

**Sheet: People**

| Item | Hours | Comment |
|---|---|---|
| Hours a year we can spend on hand renewals | 1150 | Crossgate certificates plus anything moved from Crossgate to our own CA. What is already on our own CA today is outside this number |
| Project hours from now to mid-March 2027 | 820 | All the one-time work has to fit in here. No more heads this fiscal year, I asked |
| FY25 hand renewals, actual | 948 | About one pass through everything |

## plant\_shutdowns\_2026-2027.xlsx

[Open the file](inputs/plant_shutdowns_2026-2027.xlsx) · Excel workbook, 6 KB

**Sheet: Shutdowns**

| Plant shutdowns 2026 and 2027 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Plant Engineering, L. Salazar, rev C, 2/27/2026. A stop outside these dates costs a shift and needs the VP of Operations to sign. |   |   |   |   |   |   |   |   |   |   |   |
| Plant | Town | Pattern | Summer 2026 starts | Summer 2026 ends | Winter 2026 starts | Winter 2026 ends | Summer 2027 starts | Summer 2027 ends | Winter 2027 starts | Winter 2027 ends | Notes |
| Cordova Weaving | Cordova, NC | Two a year | 2026-06-27 | 2026-07-05 | 2026-12-24 | 2027-01-03 | 2027-07-03 | 2027-07-11 | 2027-12-24 | 2028-01-02 |   |
| Haw Bend Spinning | Graham, NC | Two a year | 2026-06-27 | 2026-07-05 | 2026-12-24 | 2027-01-03 | 2027-07-03 | 2027-07-11 | 2027-12-24 | 2028-01-02 |   |
| Rhyne Creek Finishing | Mount Holly, NC | One a year | 2026-06-27 | 2026-07-05 |   |   | 2027-07-03 | 2027-07-11 |   |   | Continuous range, runs through Christmas |
| Union Denim | Union, SC | Two a year | 2026-07-04 | 2026-07-12 | 2026-12-24 | 2027-01-03 | 2027-07-03 | 2027-07-11 | 2027-12-24 | 2028-01-02 |   |
| Danville Dye &amp; Print | Danville, VA | Two a year | 2026-06-27 | 2026-07-05 | 2026-12-24 | 2027-01-03 | 2027-07-03 | 2027-07-11 | 2027-12-24 | 2028-01-02 |   |
| Stokesdale Technical | Stokesdale, NC | Two a year | 2026-06-27 | 2026-07-05 | 2026-12-24 | 2027-01-03 | 2027-07-03 | 2027-07-11 | 2027-12-24 | 2028-01-02 | Military Fabrics, badge list required |
| Eden Distribution | Eden, NC | Nights |   |   |   |   |   |   |   |   | No production, any weeknight |
| Burlington Home Sewing | Burlington, NC | Weekends |   |   |   |   |   |   |   |   | No plant boxes on the certificate list |
| Asheboro Towel | Asheboro, NC | Weekends |   |   |   |   |   |   |   |   | No plant boxes on the certificate list |
