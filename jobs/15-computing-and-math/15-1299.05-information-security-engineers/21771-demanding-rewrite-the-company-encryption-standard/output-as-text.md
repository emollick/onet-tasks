# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## STD-014\_Encryption\_Standard\_v3.0.docx

[Open the file](output/STD-014_Encryption_Standard_v3.0.docx) · Word document, 49 KB

#### STD-014 Encryption Standard

| **Version**     | 3.0, draft for vote                                      |
|-----------------|----------------------------------------------------------|
| **Effective**   | May 1, 2026, if the Council approves it on April 9, 2026 |
| **Owner**       | Director, Security Engineering                           |
| **Approved by** | Standards Council, vote due April 9, 2026                |
| **Replaces**    | Version 2.3, September 1, 2021                           |
| **Next review** | April 2027                                               |

##### 1. Purpose

This standard says what must be true wherever Reedy Fork Mills uses encryption, hashing, signing, certificates or keys. It protects the information we hold, and it keeps plants, stores, payments and trading partners running when a certificate or key has to change.

##### 2. Scope

It covers every system owned or run by Reedy Fork Mills, Inc. and its divisions, in every office, plant, store and cloud account, and every connection to an outside party. It covers systems that others run for us on our behalf. No division, plant or store group is left out.

A cable that carries serial signals inside one building and is joined to nothing else is not a network, so the rules on data in transit do not apply to it.

Words with a set meaning, such as protected data and company-managed device, are in Appendix F.

##### 3. Roles

| **Role**                            | **What it does here**                                                                                                                                                      |
|-------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Director, Security Engineering**  | Owns this standard. Grants exceptions under section 5.                                                                                                                     |
| **Security Engineering**            | Keeps the tables in the appendices and the crypto use register.                                                                                                            |
| **PKI team**                        | Runs our own certificate authority and the account with the public provider. Keeps the certificate list.                                                                   |
| **System owner**                    | Answers for one system in one of our registers, and meets the requirements for it. Retail and plant system owners are system owners with extra duties in 4.2, 4.5 and 4.6. |
| **Application owner**               | Answers for an application’s code and its sign-ins.                                                                                                                        |
| **Key custodian**                   | Holds keys on a key server or in hardware, and carries out their destruction.                                                                                              |
| **B2B Integration**                 | Runs partner connections and keeps the partner list.                                                                                                                       |
| **Government Contracts Compliance** | Keeps validation certificates and the plan of action for government work.                                                                                                  |
| **Legal**                           | Clears key destruction and contract wording.                                                                                                                               |
| **Internal Audit**                  | Tests this standard from the evidence named beside each requirement.                                                                                                       |

##### 4. Requirements

Each requirement has one number, one duty, one role and the evidence that passes or fails it. Limits that change often are in Tables A to E in the appendices.

###### 4.1 Algorithms and records

| **No.**   | **Requirement**                                                                                                                | **Evidence**                                                                                                                                                            |
|-----------|--------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **4.1.1** | System owners shall encrypt, hash and sign only with the algorithms and key sizes Table A allows.                              | The register entry for the system, and a scan or configuration export dated within 12 months that shows the same algorithm and key size.                                |
| **4.1.2** | Application owners shall store passwords only as salted hashes made with a password function in Table A.                       | An export of one stored record per application, showing the function, its work factor and the salt.                                                                     |
| **4.1.3** | System owners shall enter every use of encryption, hashing or signing in the crypto use register within 30 days of going live. | Register entry date compared with the go-live date on the change ticket. Every column filled, with no “default” or “unknown”.                                           |
| **4.1.4** | Security Engineering shall review Table A at least once every 12 months.                                                       | A dated entry in section 8 that names the reviewer’s role and any change. For card systems this also meets PCI DSS 12.3.3, which our card acceptance contract requires. |

###### 4.2 Data in transit

| **No.**   | **Requirement**                                                                                                                                                                         | **Evidence**                                                                                                                                                          |
|-----------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **4.2.1** | System owners shall protect every connection that leaves a company site with a protocol Table B allows.                                                                                 | Scan of the connection from outside, or a configuration export from our end, showing the protocol and version.                                                        |
| **4.2.2** | System owners shall protect protected data on our own networks with a protocol Table B allows.                                                                                          | Configuration export or packet capture from the system, showing the protocol and version.                                                                             |
| **4.2.3** | System owners shall switch off every protocol version Table B does not allow, except on equipment held in a cell under 4.2.4.                                                           | Scan showing the old versions refused.                                                                                                                                |
| **4.2.4** | Plant system owners shall keep equipment whose maker offers no allowed protocol in its own network cell, behind a firewall that blocks everything except a written list of connections. | The equipment’s name in the companion schedule, the maker’s statement, the written list, and a firewall rule export that matches it. Allowed until December 31, 2028. |

###### 4.3 Data at rest

| **No.**   | **Requirement**                                                                                         | **Evidence**                                                                                               |
|-----------|---------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------|
| **4.3.1** | System owners shall encrypt protected data at rest, backups included, with an algorithm Table A allows. | Configuration export from the disk, database, file system or backup job. For card numbers see 4.5 as well. |
| **4.3.2** | Application owners shall keep keys, passwords and access tokens out of source code.                     | A scan of every repository, dated within 90 days, with no live key, password or token in it.               |

###### 4.4 Government work

These requirements come from law and contract: DFARS 252.204-7012 and 252.204-7021, the CMMC Level 2 rules in 32 CFR Part 170, and NIST SP 800-171. **Nobody at Reedy Fork can grant an exception to them.** They apply to every system that stores, handles or sends Controlled Unclassified Information (CUI), in any division. They do not apply elsewhere.

| **No.**   | **Requirement**                                                                                                                                                                                                              | **Evidence**                                                                                                                                                                                                                                |
|-----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **4.4.1** | System owners shall protect CUI, in transit and at rest, only with cryptographic modules that hold an active FIPS 140-3 validation and run in their validated mode. A FIPS 140-2 validation counts until September 21, 2026. | Validation certificate number, module name and version, NIST’s list showing it active on the day of the test, and a configuration export showing the mode is on. A data sheet that says “compliant” fails. The one allowed gap is in 4.4.4. |
| **4.4.2** | Government Contracts Compliance shall check every validation certificate against NIST’s list at least once every 90 days.                                                                                                    | Dated check record naming each certificate and its status.                                                                                                                                                                                  |
| **4.4.3** | System owners shall install a fix the maker rates critical on a CUI system within 7 days of its release, whether or not the fixed build is on the validation certificate.                                                    | The maker’s release date compared with the install date on the change ticket.                                                                                                                                                               |
| **4.4.4** | Government Contracts Compliance shall record every module that runs a build missing from its validation certificate in the operational plan of action within 3 days.                                                         | Plan of action entry naming the module, the build, the reason, what protects us meanwhile and the date a validated build is due. 32 CFR 170.4 calls this a temporary deficiency.                                                            |

###### 4.5 Card numbers

These requirements come from PCI DSS v4.0.1, which our card acceptance contract binds us to. **Nobody at Reedy Fork can grant an exception to them.**

| **No.**   | **Requirement**                                                                                                                                                         | **Evidence**                                                                                         |
|-----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------|
| **4.5.1** | Retail system owners shall make stored card numbers unreadable in the file, field or record itself, whatever disk encryption is also in place. (PCI DSS 3.5.1, 3.5.1.2) | A file or record opened on the running server by an administrator, showing no readable card number.  |
| **4.5.2** | Retail system owners shall hash a card number only with a keyed function from Table A. (PCI DSS 3.5.1.1)                                                                | Code or configuration showing the keyed function, and the key’s entry in the key server or hardware. |
| **4.5.3** | Retail system owners shall store no shortened form of a card number in the same system as a hash of that number. (PCI DSS 3.5.1)                                        | Column list and a sample of 20 records showing no first or last digits.                              |

###### 4.6 Certificates

Who connects decides who issues. A device we manage carries our root and can trust our own certificate authority. A phone, a guest, a contractor or a supplier cannot. An internal address does not change that.

| **No.**    | **Requirement**                                                                                                                                                                                    | **Evidence**                                                                                                                                  |
|------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| **4.6.1**  | The PKI team shall keep one list of every certificate we use, with its issuer, host, expiry, owner and the devices that connect to it.                                                             | The list, dated within 30 days. Ten certificates found by Audit on live systems are all on it. No line has gone unseen for more than 60 days. |
| **4.6.2**  | The PKI team shall issue each certificate from the issuer, and for no longer than the life, that Table C sets for its use.                                                                         | The certificate list checked against Table C for every certificate issued on or after May 1, 2026.                                            |
| **4.6.3**  | System owners shall replace each certificate no later than the point Table C sets.                                                                                                                 | Install date of the new certificate compared with the expiry date of the old one.                                                             |
| **4.6.4**  | Plant system owners shall replace a plant equipment certificate no later than the last planned shutdown that ends before it expires.                                                               | Install date compared with the shutdown calendar. A stop outside the calendar passes only with the VP of Operations’ signature.               |
| **4.6.5**  | The PKI team shall issue each certificate for one use in Table C and, where it identifies us to a partner, for one partner.                                                                        | The certificate list showing one use and one partner on each line. One AS2 certificate may sign and decrypt, for all AS2 partners.            |
| **4.6.6**  | The PKI team shall issue no certificate with a wildcard in its name.                                                                                                                               | No name on the certificate list contains an asterisk.                                                                                         |
| **4.6.7**  | The PKI team shall give every host run by an outside party its own certificate, with a key made on that host.                                                                                      | The serial number on the outside host appears on no other host.                                                                               |
| **4.6.8**  | System owners shall have public certificates renewed automatically from the date Table D sets for the platform.                                                                                    | Renewal log showing the last renewal finished with nobody signed in.                                                                          |
| **4.6.9**  | B2B Integration shall give each partner written notice of a certificate change no later than the notice period on the partner list. Where a contract sets the period, no exception can be granted. | Dated notice compared with the changeover date.                                                                                               |
| **4.6.10** | Legal shall send any contract wording that sets a certificate issuer, certificate life or algorithm to Security Engineering before the contract is signed.                                         | Dated reply from Security Engineering on the contract file, earlier than the signature.                                                       |
| **4.6.11** | The PKI team shall have the next issuing authority live at least 12 months before the current one expires.                                                                                         | Start date of the new authority compared with the expiry of the old one. Keys in new authorities are RSA 3072 bits or larger, per Table A.    |

###### 4.7 Keys

| **No.**   | **Requirement**                                                                                                                                                                    | **Evidence**                                                                                                                 |
|-----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------|
| **4.7.1** | System owners shall keep each key that protects protected data at rest in a hardware module, a security chip, a smart card or a key server on a different machine from the data.   | Key server or hardware inventory listing the key. No copy on the data’s own server.                                          |
| **4.7.2** | System owners shall rotate keys at the interval in Table E.                                                                                                                        | Key server log showing the last two rotation dates.                                                                          |
| **4.7.3** | System owners shall keep every retired key, for decryption only, until no data needs it: every copy is past its retention period and free of legal hold, or has been re-encrypted. | For each retired key: the data it opens, when retention ends, and the key still present. Old media need not be re-encrypted. |
| **4.7.4** | Key custodians shall get Legal’s written clearance before destroying any key.                                                                                                      | Clearance naming the key, dated before the destruction. Duties to preserve evidence are law, so no exception can be granted. |
| **4.7.5** | Key custodians shall destroy a key within 90 days of that clearance.                                                                                                               | Destruction log compared with the clearance date.                                                                            |
| **4.7.6** | System owners shall restore a sample from the oldest backup still inside its retention period at least once every 12 months.                                                       | Restore record showing the backup’s date, the key used and a file that opened.                                               |
| **4.7.7** | Key custodians shall hand over private and secret keys by a method other than email or chat.                                                                                       | The delivery record for each key handed over in the last 12 months names the method.                                         |
| **4.7.8** | System owners shall replace any key, password or token within 7 days of finding it exposed.                                                                                        | Date found on the ticket compared with the date the old one stopped working.                                                 |

##### 5. Exceptions

No exception is in force on the effective date. The plant exception in version 2.3 ends.

- An exception names the system, the requirement, the reason, what protects us meanwhile, the owner and the end date.

- The Director, Security Engineering, can grant one for up to 12 months. The Council can renew it once.

- There is no exception to a law, a regulation or a contract. That rules out 4.4, 4.5, 4.7.4 and any contract notice under 4.6.9.

- There is no exception for a whole division, plant or store group.

- The Director gives the Council the full list of live exceptions at every meeting.

##### 6. Transition

These are the systems known to miss a requirement on May 1, 2026. Each one is named in the companion schedule with its owner. A system that has passed its date and still misses is a finding. Where a law or contract already applies, the date says when we will be back in line. It does not excuse the gap.

| **Requirement**                  | **What misses it**                                                                             | **Last date**                                      |
|----------------------------------|------------------------------------------------------------------------------------------------|----------------------------------------------------|
| **4.1.1**                        | 14 plant certificates signed with SHA-1, at four plants                                        | Summer shutdown: July 5, 2026, or July 12 at Union |
| **4.1.1**                        | 4 older servers signed with SHA-1, then the authority that issued them                         | September 30 and October 30, 2026                  |
| **4.1.1**                        | 4 business partners on 3DES, 2 of them also on SHA-1                                           | May 29, September 30 and December 31, 2026 (two)   |
| **4.1.1, 4.2.3**                 | 1 file transfer partner on a 1024-bit key; 1 site-to-site link on 3DES                         | June 30 and August 31, 2026                        |
| **4.1.2**                        | 1 web application with 310 accounts                                                            | June 30, 2026                                      |
| **4.1.3, 4.6.1**                 | 1 register entry that says “device default”; 2 link certificates not on the list               | May 29, 2026                                       |
| **4.1.3, 4.2.2**                 | Register has no entry for traffic to and from the ERP and payroll databases                    | June 30, 2026                                      |
| **4.2.4**                        | 48 loom controllers at Union, not yet in a cell                                                | July 12, 2026                                      |
| **4.4.1**                        | 1 CUI design share on an unvalidated appliance; 1 CUI portal connection with no module named   | May 29, 2026                                       |
| **4.4.1**                        | 3 enclave systems on FIPS 140-2 validations, which stop counting after September 21            | September 18, 2026                                 |
| **4.5.1 to 4.5.3, 4.7.1, 4.7.2** | Settlement archive and loyalty table                                                           | August 14, 2026                                    |
| **4.6.3**                        | Certificates that expire May 1 to 30, 2026. Each is replaced at least a week before it expires | May 22, 2026                                       |
| **4.6.4**                        | Plant certificates at Cordova that expire before the summer shutdown                           | Signed stop by May 8, 2026                         |
| **4.6.5**                        | Shared client certificate for card settlement and gift cards; the one AS2 certificate          | June 2 and August 17, 2026                         |
| **4.6.6, 4.6.7**                 | 14 installs of the company wildcard, 2 of them at an outside agency                            | May 29 for the agency, July 31, 2026 for the rest  |
| **4.6.11**                       | Next issuing authority not yet live when this takes effect                                     | May 15, 2026                                       |
| **4.7.1, 4.7.2**                 | HR document archive key                                                                        | September 30, 2026                                 |
| **4.7.6**                        | First restore test on every backup set                                                         | October 30, 2026                                   |

Work the Director has to finish before May 1 is in the cover note. It covers the CUI connections that use 3DES or an unvalidated tunnel, the enclave gateway fix, the stop on key destruction and the secrets in source code. If any of it slips past May 1, it counts as a miss against this standard from that day.

Certificates issued before May 1, 2026 can run to their own expiry, unless the table above says otherwise.

##### 7. References

- GOV-003 How we write standards, v4.0

- Companion schedule to STD-014 v3.0

- DFARS 252.204-7012 and 252.204-7021; 32 CFR Part 170 (CMMC)

- NIST SP 800-171 Rev. 2, SP 800-57 Part 1 Rev. 5, SP 800-131A Rev. 2; FIPS 140-3

- PCI DSS v4.0.1

- CA/Browser Forum Baseline Requirements for TLS certificates (ballot SC-081v3) and for code signing (ballot CSC-31)

##### 8. Revision history

| **Version** | **Date**              | **Change**                                                                                                    |
|-------------|-----------------------|---------------------------------------------------------------------------------------------------------------|
| **1.0**     | March 2014            | First issue                                                                                                   |
| **2.0**     | June 2018             | TLS 1.0 retired at the internet edge                                                                          |
| **2.2**     | October 2020          | Certificate life cut from 825 to 398 days                                                                     |
| **2.3**     | September 2021        | 3DES end date added. Titles updated                                                                           |
| **3.0**     | May 2026, if approved | Full rewrite. Covers CUI, card data, certificates, keys and partners. Plant exception removed. See Appendix G |

#### Appendices

Security Engineering keeps these tables. The Director can tighten a limit and report it at the next Council meeting. Loosening one needs a Council vote.

##### Appendix A. Table A: algorithms

| **Use**                             | **Allowed**                                                                                                                                             | **For CUI**                                                         | **Not allowed**                                    |
|-------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------|----------------------------------------------------|
| **Encrypting data**                 | AES with 128-bit keys or longer, in GCM, CCM, CBC or XTS mode. ChaCha20-Poly1305                                                                        | AES only, inside a validated module                                 | DES, RC4. 3DES, except as in the next row          |
| **PIN entry on card terminals**     | AES. 3DES with a new key for each transaction (DUKPT), in a PCI-approved terminal, until December 31, 2028                                              | Not used                                                            | 3DES with a fixed key                              |
| **Signatures and key exchange**     | RSA 2048 bits or longer, until December 31, 2030. RSA 3072 or longer, with no end date. ECDSA and ECDH on P-256 or P-384. Ed25519, X25519               | As allowed by the module’s validation certificate                   | RSA under 2048 bits                                |
| **Certificate authority keys**      | RSA 3072 or longer, or P-384. The current issuing authority keeps its 2048-bit key until June 19, 2027                                                  | Same                                                                | RSA 2048 in any authority created from May 1, 2026 |
| **Hashes, including in signatures** | SHA-256, SHA-384, SHA-512, SHA-3                                                                                                                        | Same                                                                | MD5. SHA-1                                         |
| **Keyed hashes**                    | HMAC with SHA-256 or longer, and a key of 128 bits or more                                                                                              | Same, inside a validated module                                     | Any hash of a card number without a key            |
| **Passwords**                       | Argon2id (19 MB, 2 passes or more). bcrypt at cost 12 or more. PBKDF2 with HMAC-SHA-256, 600,000 rounds or more. The company directory’s built-in store | PBKDF2 inside a validated module, or the directory’s built-in store | Any plain hash, salted or not                      |

##### Appendix B. Table B: protocols

| **Connection**                             | **Allowed**                                                                       | **Not allowed**                              |
|--------------------------------------------|-----------------------------------------------------------------------------------|----------------------------------------------|
| **Web, application and database**          | TLS 1.2, TLS 1.3                                                                  | SSL, TLS 1.0, TLS 1.1                        |
| **File transfer and remote login**         | SSH version 2 with keys and signatures from Table A                               | SSH version 1, ssh-rsa signatures with SHA-1 |
| **Site-to-site and remote access tunnels** | IPsec with IKEv2 and AES. Tunnels built on ChaCha20-Poly1305, where no CUI passes | IKEv1. Any tunnel with 3DES                  |
| **Partner messages (AS2)**                 | AES payload, SHA-256 signature, over TLS 1.2 or 1.3                               | 3DES, SHA-1                                  |
| **Email carrying CUI**                     | S/MIME with AES, from a validated module                                          | Plain email                                  |
| **Company and store Wi-Fi**                | WPA2-Enterprise with AES, or WPA3                                                 | WEP, WPA, shared passwords                   |
| **Guest Wi-Fi**                            | WPA2 or WPA3 with a shared password, public data only                             | Any path to a company network                |

##### Appendix C. Table C: certificates

| **Use**                                                   | **Issuer**                                                                                         | **Longest life**                                                                                       | **Replaced by**                                                                    |
|-----------------------------------------------------------|----------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------|
| **Server reached by anyone or anything without our root** | Approved public provider                                                                           | By issue date: 200 days from March 15, 2026. 100 days from March 15, 2027. 47 days from March 15, 2029 | 30 days before expiry. 20 days for a 100-day certificate. 16 days for a 47-day one |
| **Server reached only by company-managed devices**        | Our own authority. The public provider is also allowed, on the terms above                         | 398 days                                                                                               | 30 days before expiry                                                              |
| **Client certificate that identifies us to a partner**    | Our own authority, once the partner has registered it, or the partner’s own authority              | 398 days                                                                                               | 30 days before expiry, or the partner’s notice period if longer                    |
| **AS2 signing and decryption**                            | Self-signed, key in hardware, or our own authority                                                 | 1,095 days. At least 12 months left on delivery where the contract says so                             | 60 days before expiry                                                              |
| **Plant equipment**                                       | Our own authority. If outside laptops connect, a load balancer in front holds a public certificate | 825 days, so one late shutdown does not break it                                                       | Last planned shutdown before expiry (4.6.4)                                        |
| **Code signing**                                          | Approved public provider, key in hardware, every signature timestamped                             | 460 days                                                                                               | 30 days before expiry                                                              |
| **Person (smart card, email)**                            | Our own authority, or a provider the government contract accepts                                   | 3 years                                                                                                | 30 days before expiry                                                              |
| **Issuing authority**                                     | Our own root, kept offline                                                                         | 10 years                                                                                               | Successor live 12 months before expiry (4.6.11)                                    |

A flat 30 days cannot last. On a 47-day certificate it would mean a renewal every 17 days. The shorter windows still leave at least 16 days to fix a failed renewal by hand.

##### Appendix D. Table D: automatic renewal

| **Platform, where the certificate is public**                                                              | **Automatic from** |
|------------------------------------------------------------------------------------------------------------|--------------------|
| **Cloud-managed services**                                                                                 | May 1, 2026        |
| **Load balancers and web servers**                                                                         | March 1, 2027      |
| **Store controllers still on public certificates**                                                         | March 1, 2029      |
| **Application servers that hold certificates in keystore files**                                           | March 1, 2029      |
| **Appliances, partner gateway and any box that cannot renew itself: through a load balancer, or replaced** | March 1, 2029      |

##### Appendix E. Table E: key rotation

| **Key**                                                                             | **Rotated at least every**            |
|-------------------------------------------------------------------------------------|---------------------------------------|
| **Financial, personal, medical, trade secret data, and their backups and archives** | 24 months                             |
| **Stored card numbers, encrypted**                                                  | 12 months                             |
| **Key used to hash card numbers**                                                   | 24 months                             |
| **CUI files, backups and exchange**                                                 | 24 months                             |
| **Password vault**                                                                  | 12 months                             |
| **Disk keys held in a computer’s own security chip**                                | On rebuild                            |
| **Smart card and S/MIME keys**                                                      | With the certificate, 3 years at most |
| **TLS, client, AS2 and code signing keys**                                          | With each new certificate             |
| **Business, internal and operational data**                                         | On hardware replacement               |
| **Any key that has been exposed**                                                   | Within 7 days (4.7.8)                 |

##### Appendix F. Terms


… (the rest is in the original file)

## STD-014\_v3.0\_Companion\_Schedule.xlsx

[Open the file](output/STD-014_v3.0_Companion_Schedule.xlsx) · Excel workbook, 331 KB

**Sheet: Summary**

| STD-014 v3.0 companion schedule |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Draft for the Standards Council, April 9, 2026. Prepared March 26, 2026. Draws on privileged contract and legal hold wording: Legal to clear before it goes out. |   |   |   |   |   |   |
| Where we stand today | Lines | Meet it | Do not | Not shown | Retired | New |
| Certificates | 493 | 399 | 81 | 0 | 11 | 2 |
| Crypto uses | 45 | 28 | 16 | 1 | 0 | 0 |
| Partner connections | 44 | 10 | 33 | 1 | 0 | 0 |
| Why certificates do not |   |   |   |   |   |   |
| Less than 30 days left, not yet renewed |   |   | 39 |   |   |   |
| SHA-1 signature |   |   | 19 |   |   |   |
| Wildcard |   |   | 14 |   |   |   |
| Plant box that expires before its next shutdown |   |   | 7 |   |   |   |
| One certificate doing several jobs |   |   | 2 |   |   |   |
| Hours | This year | 2027 to 28 | 2028 to 29 | 2029 to 30 |   |   |
| Hand renewals if nothing changes | 1625 | 3755 | 4485 | 10690.5 |   |   |
| Hand renewals with this plan | 393 | 612 | 892 | 220 |   |   |
| Hours we have for them | 1150 | 1150 | 1150 | 1150 |   |   |
| If the later work is never funded | 393 | 768 | 1103 | 1916 |   |   |
| Project hours used, of 820 | 791 | 29 left |   |   |   |   |
| Project hours needed later | 394 |   |   |   |   |   |
| What gets done, by finish date | Certificates | Uses | Partners |   |   |   |
| Before May 1, 2026 | 29 | 8 | 1 |   |   |   |
| May and June 2026 | 84 | 3 | 5 |   |   |   |
| July to September 2026 | 130 | 8 | 30 |   |   |   |
| October to December 2026 | 121 | 1 | 3 |   |   |   |
| January to mid-March 2027 | 44 | 0 | 0 |   |   |   |
| After mid-March 2027 | 85 | 2 | 1 |   |   |   |
| No date needed | 0 | 23 | 4 |   |   |   |
| Sheets |   |   |   |   |   |   |
| Do first | The work that starts before April 9, with the last day for each |   |   |   |   |   |
| Certificates | All 491 lines plus two new ones. Change a Treatment and everything follows |   |   |   |   |   |
| Crypto uses | All 45 uses |   |   |   |   |   |
| Partners | All 44 connections, with notice dates |   |   |   |   |   |
| Transition | Every known miss on May 1, by name, owner and date |   |   |   |   |   |
| Workload | Hand renewals by year and by month, partner calls |   |   |   |   |   |
| Project hours | How the 820 are spent, what is left out, what comes later |   |   |   |   |   |
| Plant shutdowns | Every plant box against the shutdown calendar |   |   |   |   |   |
| Settings | Every rate, limit and date. Change them here |   |   |   |   |   |
| Renewal math | The counting behind Workload |   |   |   |   |   |
| Requirements | Short list of v3.0 requirements |   |   |   |   |   |
| Assumptions | What was assumed, what came from outside the folder, what is missing |   |   |   |   |   |
| Blue on cream: an input you can change. Black: a formula or a fact from the source lists. |   |   |   |   |   |   |

**Sheet: Do first**

| Do first: what cannot wait for the April 9 meeting |   |   |   |   |   |
|---|---|---|---|---|---|
| GOV-003 4.3 lets the Director start these now. |   |   |   |   |   |
|   | Last day | What | Why that day | Who | Lines |
| 1 | 2026-03-27 | Register our certificate chain with the bank | Our contract gives 90 days before the certificate in use expires, and it expires June 25. Miss it and the bank can suspend payments from that day. Upload the root and the current issuing CA; the bank portal takes a chain. If the portal refuses, get a waiver from the bank in writing the same day. | B2B Integration, PKI | C-1243, P-30 |
| 2 | 2026-03-27 | Stop destroying encryption keys | Two keys on legal hold are on the calendar: April 30 and June 30. The order has to reach the database team before the first one. Three other key sets have the same fault. | Database and Platform | U-02, U-18, U-25, U-35, U-36 |
| 3 | 2026-03-30 | Patch the enclave VPN gateway and check it for break-in | Out since February 24, rated critical, being used by attackers, facing the internet. CMMC rules let a patched build run ahead of its validation if it is written up in the plan of action (32 CFR 170.4, “temporary deficiency”). If the logs show misuse, the DFARS 72-hour reporting clock starts. | Government Contracts Compliance | U-20 |
| 4 | 2026-03-30 | Start the new issuing CA | Six weeks to build. It has to be live before the June 27 shutdown, the last one before the SHA-1 CA expires December 5. The winter shutdown starts December 24, too late for the 14 plant boxes on it. | PKI | C-1150, C-1336 |
| 5 | 2026-04-03 | Stop sending Stoneline CUI under 3DES | Their contract and DFARS both forbid it today. The enclave file exchange already takes outside parties. The test lab link is the same problem, by April 17. | B2B Integration, Government Contracts Compliance | P-22, U-27, U-23 |
| 6 | 2026-04-03 | Get four spring stops signed | Seven plant certificates run out before the summer shutdown: Danville April 20, Haw Bend April 28, Union May 2 and June 19, Cordova May 12 (two) and June 3. One stop a plant covers them. The VP of Operations has to sign. First stop is April 17. | Plant Engineering | 7 certificates |
| 7 | 2026-04-06 | Register our chain with the card processor | Contract gives 60 days before first use and the certificate ends June 5. Aim for March 31. | B2B Integration, PKI | C-1420, P-34 |
| 8 | 2026-04-17 | Keep up with expiring certificates | 45 public installs expire by April 30. The first is March 30, then account on March 31. Last day for each is on the Certificates sheet. | PKI and owners | 45 certificates |
| 9 | 2026-04-17 | Book the OEM and the firewall install | The OEM has to be at Cordova June 27 and Union July 4 to load our root on three panels. The Union loom firewall goes in during the same July stop and needs budget. | Plant Engineering | C-1491, C-1250, C-1378, U-30 |
| 10 | 2026-04-27 | Order the last Halvorsen certificate, and open the contract | Our provider stops issuing client certificates April 30. A new one lasts 199 days, to about November 12. An amendment takes four months, so Legal starts now. | B2B Integration, Legal | C-1487, P-31 |
| 11 | 2026-04-30 | Replace the 41 keys and passwords found in source code | They have been in plain text since at least January. | Database and Platform | U-44 |

**Sheet: Certificates**

| Certificates: every line in the March 13 export |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Change a Treatment in column O (non-plant public lines) and the dates, the workload and the project hours all move. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cert ID | Name | Issued by | Platform | Site | Reached from | Clients | Signed with | Expires | Last seen | Owner | Requirement | Meets it today? | Why not | Treatment | What has to happen |
| C-1001 | shop.reedyforkmills.com | Crossgate TLS RSA CA G4 | BIG-IP | Greensboro DC | internet | Public / customers | sha256 | 2026-07-13 | 2026-03-12 | Network Services | 4.6.2, 4.6.3, 4.6.8 | Yes |   | AUTO | Renew by hand now, then go automatic at the next renewal. |
| C-1002 | str043.stores.reedyforkmills.com | Crossgate TLS RSA CA G4 | Store controller | Store 043 | internal | Store registers and handhelds (MDM) | sha256 | 2026-06-22 | 2026-03-11 | Store Systems | 4.6.2, 4.6.3 | Yes |   | OWN | Move to our own CA. Every client on it is company-managed. |
| C-1003 | str015.stores.reedyforkmills.com | Crossgate TLS RSA CA G4 | Store controller | Store 015 | internal | Store registers and handhelds (MDM) | sha256 | 2027-03-24 | 2026-03-12 | Store Systems | 4.6.2, 4.6.3 | Yes |   | OWN LATER | Renew once by hand, then move to our own CA at the following renewal. |
| C-1004 | safety-orient.corp.reedyforkmills.com | Crossgate TLS RSA CA G4 | IIS | Greensboro DC | internal | Contractor laptops | sha256 | 2026-11-17 | 2026-03-10 | HR Systems | 4.6.2, 4.6.3, 4.6.8 | Yes |   | AUTO | Put on automatic renewal when it comes due. Must stay public: devices without our root use it. |
| C-1005 | gso-sql-12.corp.reedyforkmills.com | RFM Issuing CA 2 | Windows server | Greensboro DC | internal | Server to server, domain hosts | sha256 | 2026-12-31 | 2026-03-09 | Database Team | 4.6.2, 4.6.3 | Yes |   | AUTOENROLL | Re-enrols itself. PKI points the template at the new issuing CA and sets 398 days by May 29, 2026. |
| C-1006 | fraud-svc.reedyforkmills.com | Crossgate TLS RSA CA G4 | Cloud managed | Azure East US 2 | internet | Public / customers | sha256 | 2026-07-02 | 2026-03-09 | Cloud Team | 4.6.2, 4.6.3, 4.6.8 | Yes |   | CLOUD | None. Already renews itself. |
| C-1007 | gso-srv-236.corp.reedyforkmills.com | RFM Issuing CA 2 | Windows server | Greensboro DC | internal | Domain members | sha256 | 2027-06-19 | 2026-03-13 | Server Team | 4.6.2, 4.6.3 | Yes |   | AUTOENROLL | Re-enrols itself. PKI points the template at the new issuing CA and sets 398 days by May 29, 2026. |
| C-1008 | costing.corp.reedyforkmills.com | Crossgate TLS RSA CA G4 | IIS | Greensboro DC | internal | Domain PCs | sha256 | 2027-02-25 | 2026-03-13 | Business Apps | 4.6.2, 4.6.3, 4.6.8 | Yes |   | AUTO | Put on automatic renewal when it comes due. |
| C-1009 | rcf-opc-01.ot.reedyforkmills.com | RFM Issuing CA 1 | Plant HMI / gateway | Rhyne Creek Finishing | internal | HMI panels, RFM root loaded | sha1 | 2026-12-05 | 2026-03-10 | Plant Systems | 4.1.1, 4.6.4 | No | SHA-1 signature | PLANT RENEW | Replace from the new issuing CA (SHA-256, 825 days). This is the last shutdown before December 5, 2026. Check the panels carry the 2016 root. |
| C-1010 | search.reedyforkmills.com | Crossgate TLS RSA CA G4 | Linux web | Greensboro DC | internet | Public / customers | sha256 | 2027-02-11 | 2026-03-10 | Linux Team | 4.6.2, 4.6.3, 4.6.8 | Yes |   | AUTO | Put on automatic renewal when it comes due. |
| C-1011 | bids-old.reedyforkmills.com | Crossgate TLS RSA CA G4 | IIS | Greensboro DC | internet | Public / customers | sha256 | 2025-05-18 | 2025-05-01 | Web Team | 4.6.1 | Retired | Retired: not seen since New Year and expired | RETIRED | Confirm the host is off, delete the key, take the line off the list. |
| C-1012 | www.reedyforkmills.com | Crossgate TLS RSA CA G4 | BIG-IP | Greensboro DC | internet | Public / customers | sha256 | 2026-12-12 | 2026-03-09 | Network Services | 4.6.2, 4.6.3, 4.6.8 | Yes |   | AUTO | Put on automatic renewal when it comes due. |
| C-1013 | gso-srv-238.corp.reedyforkmills.com | RFM Issuing CA 2 | Windows server | Greensboro DC | internal | Domain members | sha256 | 2027-02-09 | 2026-03-11 | Server Team | 4.6.2, 4.6.3 | Yes |   | AUTOENROLL | Re-enrols itself. PKI points the template at the new issuing CA and sets 398 days by May 29, 2026. |
| C-1014 | gso-sql-18.corp.reedyforkmills.com | RFM Issuing CA 2 | Windows server | Greensboro DC | internal | Server to server, domain hosts | sha256 | 2027-05-16 | 2026-03-13 | Database Team | 4.6.2, 4.6.3 | Yes |   | AUTOENROLL | Re-enrols itself. PKI points the template at the new issuing CA and sets 398 days by May 29, 2026. |
| C-1015 | api2.reedyforkmills.com | Crossgate TLS RSA CA G4 | BIG-IP | Greensboro DC | internet | Public / customers | sha256 | 2026-08-29 | 2026-03-10 | Network Services | 4.6.2, 4.6.3, 4.6.8 | Yes |   | AUTO | Put on automatic renewal when it comes due. |
| C-1016 | rcf-hmi-03.ot.reedyforkmills.com | Crossgate TLS RSA CA G4 | Plant HMI / gateway | Rhyne Creek Finishing | internal | HMI panels, RFM root loaded | sha256 | 2026-12-02 | 2026-03-11 | Plant Systems | 4.6.4 | Yes |   | PLANT OWN | Move to our own CA (new issuing CA, 825 days) at this shutdown. |
| C-1017 | hbs-old.reedyforkmills.com | Crossgate TLS RSA CA G4 | BIG-IP | Greensboro DC | internet | Public / customers | sha256 | 2025-08-03 | 2025-06-07 | Web Team | 4.6.1 | Retired | Retired: not seen since New Year and expired | RETIRED | Confirm the host is off, delete the key, take the line off the list. |
| C-1018 | gso-sql-30.corp.reedyforkmills.com | RFM Issuing CA 2 | Windows server | Greensboro DC | internal | Server to server, domain hosts | sha256 | 2026-04-28 | 2026-03-12 | Database Team | 4.6.2, 4.6.3 | Yes |   | AUTOENROLL | Re-enrols itself. PKI points the template at the new issuing CA and sets 398 days by May 29, 2026. |
| C-1019 | \*.reedyforkmills.com | Crossgate TLS RSA CA G4 | IIS | Greensboro DC | internet | Public / customers | sha256 | 2026-11-07 | 2026-03-11 | Web Team | 4.6.6, 4.6.7, 4.6.8 | No | Wildcard. Its key is also on two hosts run by an outside agency | AUTO | Give each site its own named certificate, renewed automatically. Revoke the wildcard when the last of the 14 is off it. |
| C-1020 | \*.reedyforkmills.com | Crossgate TLS RSA CA G4 | BIG-IP | Greensboro DC | internet | Public / customers | sha256 | 2026-11-07 | 2026-03-09 | Network Services | 4.6.6, 4.6.7, 4.6.8 | No | Wildcard. Its key is also on two hosts run by an outside agency | AUTO | Give each site its own named certificate, renewed automatically. Revoke the wildcard when the last of the 14 is off it. |
| C-1021 | str066.stores.reedyforkmills.com | Crossgate TLS RSA CA G4 | Store controller | Store 066 | internal | Store registers and handhelds (MDM) | sha256 | 2026-08-22 | 2026-03-09 | Store Systems | 4.6.2, 4.6.3 | Yes |   | OWN | Move to our own CA. Every client on it is company-managed. |
| C-1022 | hbs-plc-gw-03.ot.reedyforkmills.com | RFM Issuing CA 2 | Plant HMI / gateway | Haw Bend Spinning | internal | HMI panels, RFM root loaded | sha256 | 2027-06-19 | 2026-03-12 | Plant Systems | 4.6.4 | Yes |   | PLANT RENEW | Replace from the new issuing CA (825 days) at this shutdown. |
| C-1023 | api2.reedyforkmills.com | Crossgate TLS RSA CA G4 | BIG-IP | Greensboro DC | internet | Public / customers | sha256 | 2026-08-29 | 2026-03-09 | Network Services | 4.6.2, 4.6.3, 4.6.8 | Yes |   | AUTO | Put on automatic renewal when it comes due. |
| C-1024 | wms-admin.corp.reedyforkmills.com | Crossgate TLS RSA CA G4 | IIS | Greensboro DC | internal | Company handhelds (MDM) | sha256 | 2026-04-25 | 2026-03-13 | Business Apps | 4.6.2, 4.6.3, 4.6.8 | No | Less than 30 days left | AUTO | Renew by hand now, then go automatic at the next renewal. |
| C-1025 | str058.stores.reedyforkmills.com | Crossgate TLS RSA CA G4 | Store controller | Store 058 | internal | Store registers and handhelds (MDM) | sha256 | 2026-12-19 | 2026-03-13 | Store Systems | 4.6.2, 4.6.3 | Yes |   | OWN LATER | Renew once by hand, then move to our own CA at the following renewal. |
| C-1026 | design-share-ext.reedyforkmills.com | Crossgate TLS RSA CA G4 | Java app server | Greensboro DC | internet | Suppliers | sha256 | 2027-01-21 | 2026-03-12 | ERP Team | 4.6.2, 4.6.3, 4.6.8 | Yes |   | HAND | Renew by hand until automated. Automate by March 1, 2029. |
| C-1027 | str036.stores.reedyforkmills.com | Crossgate TLS RSA CA G4 | Store controller | Store 036 | internal | Store registers and handhelds (MDM) | sha256 | 2027-03-10 | 2026-03-12 | Store Systems | 4.6.2, 4.6.3 | Yes |   | OWN LATER | Renew once by hand, then move to our own CA at the following renewal. |
| C-1028 | fabricfinder.reedyforkmills.com | Crossgate TLS RSA CA G4 | BIG-IP | Greensboro DC | internet | Public / customers | sha256 | 2026-12-12 | 2026-03-09 | Network Services | 4.6.2, 4.6.3, 4.6.8 | Yes |   | AUTO | Put on automatic renewal when it comes due. |
| C-1029 | ucm-sub.corp.reedyforkmills.com | Crossgate TLS RSA CA G4 | Appliance (file upload) | Greensboro DC | internal | Managed laptops | sha256 | 2026-04-29 | 2026-03-11 | Network Services | 4.6.2, 4.6.3 | Yes |   | OWN | Move to our own CA. Every client on it is company-managed. |
| C-1030 | myshift.corp.reedyforkmills.com | Crossgate TLS RSA CA G4 | IIS | Greensboro DC | internal | Associates' personal phones on plant wifi | sha256 | 2026-10-11 | 2026-03-13 | HR Systems | 4.6.2, 4.6.3, 4.6.8 | Yes |   | AUTO | Put on automatic renewal when it comes due. Must stay public: devices without our root use it. |
| C-1031 | contract.reedyforkmills.com | Crossgate TLS RSA CA G4 | IIS | Greensboro DC | internet | Suppliers | sha256 | 2026-10-12 | 2026-03-10 | Sales Systems | 4.6.2, 4.6.3, 4.6.8 | Yes |   | AUTO | Put on automatic renewal when it comes due. |
| C-1032 | ab-test.reedyforkmills.com | Crossgate TLS RSA CA G4 | Cloud managed | Azure East US 2 | internet | Public / customers | sha256 | 2026-07-31 | 2026-03-12 | Cloud Team | 4.6.2, 4.6.3, 4.6.8 | Yes |   | CLOUD | None. Already renews itself. |
| C-1033 | gso-srv-273.corp.reedyforkmills.com | RFM Issuing CA 2 | Windows server | Burlington DR | internal | Domain members | sha256 | 2026-11-12 | 2026-03-13 | Server Team | 4.6.2, 4.6.3 | Yes |   | AUTOENROLL | Re-enrols itself. PKI points the template at the new issuing CA and sets 398 days by May 29, 2026. |
| C-1034 | gso-srv-256.corp.reedyforkmills.com | RFM Issuing CA 2 | Windows server | Burlington DR | internal | Domain members | sha256 | 2027-01-12 | 2026-03-10 | Server Team | 4.6.2, 4.6.3 | Yes |   | AUTOENROLL | Re-enrols itself. PKI points the template at the new issuing CA and sets 398 days by May 29, 2026. |
| C-1035 | press.reedyforkmills.com | Crossgate TLS RSA CA G4 | BIG-IP | Greensboro DC | internet | Public / customers | sha256 | 2026-04-17 | 2026-03-13 | Network Services | 4.6.2, 4.6.3, 4.6.8 | No | Less than 30 days left | AUTO | Renew by hand now, then go automatic at the next renewal. |
| C-1036 | printmgr.corp.reedyforkmills.com | Crossgate TLS RSA CA G4 | IIS | Greensboro DC | internal | Domain PCs; managed laptops | sha256 | 2026-06-14 | 2026-03-11 | Plant Systems | 4.6.2, 4.6.3, 4.6.8 | Yes |   | AUTO | Renew by hand now, then go automatic at the next renewal. |
| C-1037 | ev-charge.reedyforkmills.com | Crossgate TLS RSA CA G4 | Cloud managed | Azure East US 2 | internet | Public / customers | sha256 | 2026-09-01 | 2026-03-12 | Cloud Team | 4.6.2, 4.6.3, 4.6.8 | Yes |   | CLOUD | None. Already renews itself. |
| C-1038 | shipping-desk.corp.reedyforkmills.com | Crossgate TLS RSA CA G4 | IIS | Greensboro DC | internal | Company handhelds (MDM) | sha256 | 2027-02-16 | 2026-03-10 | Server Team | 4.6.2, 4.6.3, 4.6.8 | Yes |   | AUTO | Put on automatic renewal when it comes due. |
| C-1039 | san-mgmt.corp.reedyforkmills.com | Crossgate TLS RSA CA G4 | Appliance (file upload) | Greensboro DC | internal | Domain PCs | sha256 | 2026-11-07 | 2026-03-09 | Network Services | 4.6.2, 4.6.3 | Yes |   | OWN | Move to our own CA. Every client on it is company-managed. |
| C-1040 | str007.stores.reedyforkmills.com | Crossgate TLS RSA CA G4 | Store controller | Store 007 | internal | Store registers and handhelds (MDM) | sha256 | 2026-04-28 | 2026-03-12 | Store Systems | 4.6.2, 4.6.3 | Yes |   | OWN | Move to our own CA. Every client on it is company-managed. |
| C-1041 | gso-sql-32.corp.reedyforkmills.com | RFM Issuing CA 2 | Windows server | Greensboro DC | internal | Server to server, domain hosts | sha256 | 2027-06-19 | 2026-03-13 | Database Team | 4.6.2, 4.6.3 | Yes |   | AUTOENROLL | Re-enrols itself. PKI points the template at the new issuing CA and sets 398 days by May 29, 2026. |
| C-1042 | gso-srv-269.corp.reedyforkmills.com | RFM Issuing CA 2 | Windows server | Greensboro DC | internal | Domain members | sha256 | 2027-06-19 | 2026-03-12 | Server Team | 4.6.2, 4.6.3 | Yes |   | AUTOENROLL | Re-enrols itself. PKI points the template at the new issuing CA and sets 398 days by May 29, 2026. |
| C-1043 | str024.stores.reedyforkmills.com | Crossgate TLS RSA CA G4 | Store controller | Store 024 | internal | Store registers and handhelds (MDM) | sha256 | 2026-09-30 | 2026-03-13 | Store Systems | 4.6.2, 4.6.3 | Yes |   | OWN | Move to our own CA. Every client on it is company-managed. |
| C-1044 | cor-plc-gw-02.ot.reedyforkmills.com | RFM Issuing CA 2 | Plant HMI / gateway | Cordova Weaving | internal | HMI panels, RFM root loaded | sha256 | 2026-07-25 | 2026-03-09 | Plant Systems | 4.6.4 | Yes |   | PLANT RENEW | Replace from the new issuing CA (825 days) at this shutdown. |
| C-1045 | \*.reedyforkmills.com | Crossgate TLS RSA CA G4 | IIS | Greensboro DC | internet | Public / customers | sha256 | 2026-11-07 | 2026-03-09 | Web Team | 4.6.6, 4.6.7, 4.6.8 | No | Wildcard. Its key is also on two hosts run by an outside agency | AUTO | Give each site its own named certificate, renewed automatically. Revoke the wildcard when the last of the 14 is off it. |
| C-1046 | gso-srv-209.corp.reedyforkmills.com | RFM Issuing CA 2 | Windows server | Burlington DR | internal | Domain members | sha256 | 2027-06-19 | 2026-03-09 | Server Team | 4.6.2, 4.6.3 | Yes |   | AUTOENROLL | Re-enrols itself. PKI points the template at the new issuing CA and sets 398 days by May 29, 2026. |
| C-1047 | ddp-svc-01.ot.reedyforkmills.com | Crossgate TLS RSA CA G4 | Plant HMI / gateway | Danville Dye &amp; Print | internal | OEM service laptops | sha256 | 2027-02-18 | 2026-03-10 | Plant Systems | 4.6.2, 4.6.4 | Yes |   | PROXY LATER | Replace by hand at the winter 2026 shutdown. OEM laptops do not carry our root, so it stays public. Put it behind the load balancer before its July 11, 2027 expiry. |
| C-1048 | autodiscover.reedyforkmills.com | Crossgate TLS RSA CA G4 | Linux web | Greensboro DC | internet | Public / customers | sha256 | 2027-02-06 | 2026-03-09 | Linux Team | 4.6.2, 4.6.3, 4.6.8 | Yes |   | AUTO | Put on automatic renewal when it comes due. |
| C-1049 | mattress-tick.reedyforkmills.com | Crossgate TLS RSA CA G4 | IIS | Greensboro DC | internet | Suppliers | sha256 | 2027-02-12 | 2026-03-10 | Web Team | 4.6.2, 4.6.3, 4.6.8 | Yes |   | AUTO | Put on automatic renewal when it comes due. |
| C-1050 | email-svc.reedyforkmills.com | Crossgate TLS RSA CA G4 | Cloud managed | Azure East US 2 | internet | Public / customers | sha256 | 2026-09-02 | 2026-03-12 | Cloud Team | 4.6.2, 4.6.3, 4.6.8 | Yes |   | CLOUD | None. Already renews itself. |
| C-1051 | ddp-hmi-01.ot.reedyforkmills.com | Crossgate TLS RSA CA G4 | Plant HMI / gateway | Danville Dye &amp; Print | internal | HMI panels, RFM root loaded | sha256 | 2026-09-02 | 2026-03-13 | Plant Systems | 4.6.4 | Yes |   | PLANT OWN | Move to our own CA (new issuing CA, 825 days) at this shutdown. |
| C-1052 | forms.reedyforkmills.com | Crossgate TLS RSA CA G4 | IIS | Greensboro DC | internet | Dealers and reps | sha256 | 2027-02-20 | 2026-03-12 | Web Team | 4.6.2, 4.6.3, 4.6.8 | Yes |   | AUTO | Put on automatic renewal when it comes due. |
| C-1053 | und-gw-01.ot.reedyforkmills.com | Crossgate TLS RSA CA G4 | Plant HMI / gateway | Union Denim | internal | HMI panels, RFM root loaded | sha256 | 2027-03-03 | 2026-03-10 | Plant Systems | 4.6.4 | Yes |   | PLANT OWN | Move to our own CA (new issuing CA, 825 days) at this shutdown. |
| C-1054 | gso-srv-234.corp.reedyforkmills.com | RFM Issuing CA 2 | Windows server | Greensboro DC | internal | Domain members | sha256 | 2027-03-03 | 2026-03-11 | Server Team | 4.6.2, 4.6.3 | Yes |   | AUTOENROLL | Re-enrols itself. PKI points the template at the new issuing CA and sets 398 days by May 29, 2026. |
| C-1055 | trade.reedyforkmills.com | Crossgate TLS RSA CA G4 | BIG-IP | Greensboro DC | internet | Public / customers | sha256 | 2027-01-10 | 2026-03-11 | Network Services | 4.6.2, 4.6.3, 4.6.8 | Yes |   | AUTO | Put on automatic renewal when it comes due. |
| C-1056 | str009.stores.reedyforkmills.com | Crossgate TLS RSA CA G4 | Store controller | Store 009 | internal | Store registers and handhelds (MDM) | sha256 | 2026-05-13 | 2026-03-13 | Store Systems | 4.6.2, 4.6.3 | Yes |   | OWN | Move to our own CA. Every client on it is company-managed. |
| C-1057 | invoice-portal.reedyforkmills.com | Crossgate TLS RSA CA G4 | Java app server | Greensboro DC | internet | Customers | sha256 | 2026-10-01 | 2026-03-09 | ERP Team | 4.6.2, 4.6.3, 4.6.8 | Yes |   | HAND | Renew by hand until automated. Automate by March 1, 2029. |

… (436 more rows and more columns in the original file)

**Sheet: Crypto uses**

| Crypto use register: 45 uses |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Register facts from L. Moreno’s compilation of March 11, 2026. Every line shown. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Use ID | System | Division | Data class | Where | Mechanism | Module and validation | Register owner | Requirement | Meets it today? | Why or why not | What has to happen | Who does it | Next step by | Finished by |
| U-01 | Corporate ERP database | Corporate | Financial, PII | At rest | AES-256, database-level | Vendor library, no certificate on file | Luz Moreno | 4.3.1, 4.7.1, 4.7.2 | Yes | AES-256, key in the HSM, two-year rotation. Data is re-encrypted before the old key goes. | No change. | — | — | — |
| U-02 | Corporate ERP backups | Corporate | Financial, PII | Backup | AES-256 | Backup software, no certificate on file | Luz Moreno | 4.3.1, 4.7.3, 4.7.4 | No | Keys are destroyed after 12 months but the backups are kept 7 years. The 2024 key is already gone, so the 2024 backups cannot be read. | Stop destroying keys today. Keep BKP-ERP-25 and later until the last backup under each one passes 7 years. Tell Legal and Finance the 2024 backups are lost. Do not re-encrypt old tapes. | Luz Moreno | 2026-03-27 | 2026-04-10 |
| U-03 | HR and payroll database | Corporate | PII | At rest | AES-256, column-level | Vendor library, no certificate on file | Luz Moreno | 4.3.1, 4.7.1, 4.7.2 | Yes | As U-01. | No change. | — | — | — |
| U-04 | HR document archive | Corporate | PII | At rest | AES-256, file-level | Archive product, no certificate on file | Luz Moreno | 4.3.1, 4.7.1, 4.7.2 | No | Key sits in the application’s own keystore and rotates every 3 years. The limit is 2. | Move the key to the HSM and rotate it then. Keep old versions, decrypt only, as now. | Luz Moreno | 2026-09-30 | 2026-09-30 |
| U-05 | Employee laptops, corporate | Corporate | Internal | At rest | AES-256 full disk | OS built-in, FIPS mode off | Anna Crawford | 4.1.1 | Yes | AES-256 full disk. FIPS mode is not needed, there is no CUI on these. | No change. | — | — | — |
| U-06 | Corporate file shares | Corporate | Internal | At rest | AES-256, volume | Storage array | Anna Crawford | 4.1.1 | Yes | AES-256. Internal data, so no fixed rotation. | No change. | — | — | — |
| U-07 | Domain sign-in hashes | Corporate | Credentials | Hash | Directory default | OS built-in | Anna Crawford | 4.1.2 | Yes | Table A allows the directory’s built-in store, because it cannot be changed. | No change. | — | — | — |
| U-08 | Supplier portal passwords | Corporate | Credentials | Hash | bcrypt, cost 12 | Application library | Luz Moreno | 4.1.2 | Yes | bcrypt at cost 12 is on Table A. | No change. | — | — | — |
| U-09 | Sample-room web app passwords | Home | Credentials | Hash | MD5, no salt | Application code | Luz Moreno | 4.1.2 | No | MD5 without salt. Not on Table A. | Put bcrypt in the application and force all 310 accounts to set a new password. Delete the old hashes. | Luz Moreno | 2026-06-30 | 2026-06-30 |
| U-10 | Fabric formulation library | Performance Fabrics | Trade secret | At rest | AES-256, file-level | Document system, no certificate on file | Luz Moreno | 4.3.1, 4.7.1, 4.7.2, 4.7.3 | Yes | AES-256, key in the HSM, old keys kept for decryption. | No change. | — | — | — |
| U-11 | Settlement archive | Retail | Cardholder data | At rest | AES-256, LUKS volume encryption on server disks | Linux kernel | Diane Stone | 4.5.1, 4.7.1, 4.7.2 | No | Disk encryption only, on a server that is always up. PCI DSS 3.5.1.2 no longer accepts that. The passphrase is on the same server and never changes. | Encrypt the files themselves with a key in the HSM, rotated yearly. Delete anything past 18 months first. | Diane Stone | 2026-08-14 | 2026-08-14 |
| U-12 | Loyalty match table | Retail | Cardholder data | Hash | SHA-256 of full card number, no salt, no key | Application code | Diane Stone | 4.5.2, 4.5.3 | No | Hash has no key, and the first six and last four digits sit beside it. Only six digits are left to guess, so every number can be worked out. PCI DSS 3.5.1.1 wants a keyed hash. | Delete the first-six and last-four column now. Replace the hash with HMAC-SHA-256, key in the HSM. Agree with the assessor how to convert the 2.3 million old rows; if not agreed, drop them. | Diane Stone | 2026-04-30 | 2026-08-14 |
| U-13 | Online checkout | Retail | Tokens only | At rest | Processor tokens | Processor | Diane Stone | 4.1.1 | Yes | Tokens only. No card number reaches us. | No change. | — | — | — |
| U-14 | Store card terminals | Retail | Cardholder data, PIN | In transit | 3DES DUKPT for PIN, validated P2PE for card data | Terminal hardware, PCI-approved | Diane Stone | 4.1.1 | Yes | Table A allows 3DES for PIN entry in approved terminals until December 31, 2028. | Swap to AES terminals on the 2028 plan. Ask the card processor for a date in writing. | Diane Stone | 2026-12-31 | 2028-12-31 |
| U-15 | Store controller to HQ | Retail | Business | In transit | TLS 1.2 | OS built-in | Diane Stone | 4.2.1 | Yes | TLS 1.2. | No change. | — | — | — |
| U-16 | Store Wi-Fi | Retail | Business | In transit | WPA2-Enterprise, AES-CCMP | Access points | Diane Stone | 4.2.2 | Yes | WPA2-Enterprise with AES. | No change. | — | — | — |
| U-17 | Gift card ledger | Retail | Business | At rest | AES-128, column-level | Database built-in | Diane Stone | 4.1.1, 4.7.3 | Yes | AES-128 is allowed. Data is re-encrypted before the old key is destroyed. | No change. | — | — | — |
| U-18 | Retail data warehouse backups | Retail | Business, PII | Backup | AES-256 | Backup software, no certificate on file | Luz Moreno | 4.3.1, 4.7.3, 4.7.4 | No | Keys destroyed after 12 months, backups kept 3 years. | Stop destroying keys today. Check whether the 2024 key went in January and tell Legal. | Luz Moreno | 2026-03-27 | 2026-04-10 |
| U-19 | Enclave file server | Military Fabrics | CUI | At rest | AES-256 full disk | OS built-in, FIPS mode on. FIPS 140-2 certificate on file (GC-11), active | Layla Porter | 4.4.1, 4.4.2 | Yes | Holds until September 21, 2026. GC-11 is a FIPS 140-2 certificate and leaves the active list that day. | Move to an operating system build with a FIPS 140-3 certificate before the November assessment. | Layla Porter | 2026-06-30 | 2026-09-18 |
| U-20 | Enclave VPN gateway | Military Fabrics | CUI | In transit | AES-256-GCM, IKEv2 | FIPS 140-2 certificate on file (GC-14) lists build 7.2.4 only | Layla Porter | 4.4.1, 4.4.3, 4.4.4 | No | Critical fix out since February 24 and not installed. The flaw is being used, and the gateway faces the internet. | Install 7.2.9 and check the logs for misuse since February 24. Record the gap in the plan of action. Then get to a FIPS 140-3 build: GC-14 is 140-2 and ends September 21. | Layla Porter | 2026-03-30 | 2026-09-18 |
| U-21 | Enclave laptops | Military Fabrics | CUI | At rest | AES-256 full disk | FIPS 140-3 certificate on file (GC-19), active | Layla Porter | 4.4.1, 4.4.2 | Yes | FIPS 140-3 certificate GC-19. | No change. | — | — | — |
| U-22 | Design share, Stokesdale | Military Fabrics | CUI | At rest | AES-256 | NAS appliance. Data sheet says FIPS compliant. No certificate on file | Layla Porter | 4.4.1 | No | “FIPS compliant” on a data sheet is not a validation. No certificate on file. The box is in an open area. | Move the files to the enclave file server, wipe the NAS. Lock it in a cabinet until then. | Layla Porter | 2026-04-03 | 2026-05-29 |
| U-23 | Stokesdale to test lab link | Military Fabrics | CUI | In transit | WireGuard (ChaCha20-Poly1305) | Open source, no certificate on file | Larry Salazar | 4.1.1, 4.4.1 | No | ChaCha20-Poly1305 is not a FIPS algorithm and the software has no certificate. This link carries CUI. | Take CUI off the link. Use the enclave file exchange, or rebuild the link on validated equipment. | Larry Salazar, with Layla Porter | 2026-04-17 | 2026-04-17 |
| U-24 | Enclave secure file exchange | Military Fabrics | CUI | In transit and at rest | AES-256-GCM, TLS 1.2 | FIPS 140-3 certificate on file (GC-21), active | Layla Porter | 4.4.1, 4.4.2 | Yes | FIPS 140-3 certificate GC-21. Old keys kept. | Add Stoneline (P-22) as an outside party. | Layla Porter | 2026-04-03 | 2026-04-03 |
| U-25 | Enclave backups | Military Fabrics | CUI | Backup | AES-256 | FIPS 140-2 certificate on file (GC-12), active | Layla Porter | 4.4.1, 4.7.3, 4.7.4 | No | Keys destroyed after 12 months, backups kept for the contract plus 6 years. GC-12 is also a 140-2 certificate. | Stop destroying keys today and find out which years are already lost. Move to a FIPS 140-3 module. | Layla Porter, with Luz Moreno | 2026-03-27 | 2026-09-18 |
| U-26 | Enclave email | Military Fabrics | CUI | In transit | S/MIME, AES-256 | FIPS 140-3 certificate on file (GC-20), active | Layla Porter | 4.4.1, 4.7.2 | Yes | FIPS 140-3 certificate GC-20. Three years is the limit for personal certificates in Table E. | No change. | — | — | — |
| U-27 | B2B gateway, enclave listener | Military Fabrics | CUI | In transit | AES-256 payload on P-23, 3DES on P-22 | FIPS 140-3 certificate on file (GC-22), active. FIPS mode is set per partner, on for P-23, off for P-22 | Martha Espinoza | 4.1.1, 4.4.1 | No | 3DES, with FIPS mode off, on the Stoneline connection. That data is CUI. | Stop sending CUI to Stoneline this way (see P-22). Lock FIPS mode on for this listener. | Martha Espinoza | 2026-04-03 | 2026-04-03 |
| U-28 | B2B gateway, all other partners | Corporate | Business | In transit | AES or 3DES, see partner list | Same product, FIPS mode off | Martha Espinoza | 4.1.1, 4.1.4 | No | Four business partners still use 3DES and two of them SHA-1. | Move each one by its date: P-17, P-06, P-11, P-26. | Martha Espinoza | 2026-05-29 | 2026-12-31 |
| U-29 | Loom controllers to HMI, Cordova | Denim | Operational | In transit | TLS 1.0 | Controller firmware, no update offered | Larry Salazar | 4.2.3, 4.2.4 | Yes | TLS 1.0 cannot be fixed, but the looms are in their own cell behind a firewall. | Check the firewall rules against a written list. Replace controllers on the 2028 plan. | Larry Salazar | 2026-05-29 | 2028-12-31 |
| U-30 | Loom controllers to HMI, Union | Denim | Operational | In transit | TLS 1.0 | Controller firmware, no update offered | Larry Salazar | 4.2.3, 4.2.4 | No | Same looms, but on the open plant network. | Install the firewall that is in the crate, during the July 4 to 12 shutdown. | Larry Salazar | 2026-07-04 | 2026-07-12 |
| U-31 | Dye recipe server, Rhyne Creek | Denim | Trade secret | In transit | TLS 1.2 | OS built-in | Larry Salazar | 4.2.2 | Yes | TLS 1.2. | No change. | — | — | — |
| U-32 | Plant historian replication | Corporate | Operational | In transit | TLS 1.2 | OS built-in | Larry Salazar | 4.2.3 | Yes | TLS 1.2. | No change. | — | — | — |
| U-33 | Remote maintenance tunnel, Haw Bend | Denim | Operational | In transit | WireGuard (ChaCha20-Poly1305) | Open source | Larry Salazar | 4.1.1, 4.2.1 | Yes | ChaCha20-Poly1305 is fine where there is no CUI, and there is none at this plant. | No change. | — | — | — |
| U-34 | Boiler telemetry | Corporate | Operational | In transit | None, plain Modbus | n/a | Larry Salazar | 4.2.2 | Yes | A serial line that never leaves the boiler house is not a network, so the transit rules do not reach it. | No change. | — | — | — |
| U-35 | Quality records archive | Corporate | Business | At rest | AES-256, file-level | Archive product, no certificate on file | Luz Moreno | 4.7.3, 4.7.4 | No | Files kept 10 years, keys destroyed after 12 months. QRA-23 is due to go June 30, 2026 and it opens files on legal hold. | Cancel the June 30 destruction today. Keep every key until its files pass 10 years and Legal clears it. | Luz Moreno | 2026-03-27 | 2026-03-27 |
| U-36 | EHS incident system backups | Corporate | PII, medical | Backup | AES-256 | Backup software, no certificate on file | Luz Moreno | 4.3.1, 4.7.3, 4.7.4 | No | Backups kept 5 years, keys destroyed after 12 months. BKP-EHS-24 is due to go April 30, 2026 and it opens backups on legal hold. | Cancel the April 30 destruction today. Find out if the key before it was destroyed in April 2025: it may have covered January to April 2024, which is also on hold. | Luz Moreno | 2026-03-27 | 2026-04-03 |
| U-37 | Email archive | Corporate | Internal | At rest | AES-256 | Cloud provider | Anna Crawford | 4.1.1 | Yes | AES-256, provider-managed. | No change. | — | — | — |
| U-38 | Cloud storage, web images | Retail | Public | At rest | AES-256 | Cloud provider | Diane Stone | 4.1.1 | Yes | AES-256. Public images. | No change. | — | — | — |
| U-39 | Cloud database, storefront | Retail | PII | At rest | AES-256 | Cloud provider | Diane Stone | 4.3.1, 4.7.1, 4.7.2, 4.7.3 | Yes | AES-256, our key, yearly, old versions kept. | No change. | — | — | — |
| U-40 | CCTV recordings | Corporate | Internal | At rest | AES-128 | Recorder built-in | Larry Salazar | 4.1.1 | Yes | AES-128 is allowed. Kept 30 days. | No change. | — | — | — |
| U-41 | Mobile devices | Corporate | Internal | At rest | Device default | Device built-in | Anna Crawford | 4.1.1, 4.1.3 | Not shown | Register says “device default”. That cannot be passed or failed. | Export the encryption status of all 2,260 devices from the management system and put the algorithm in the register. | Anna Crawford | 2026-05-29 | 2026-05-29 |
| U-42 | Code signing | Corporate | Integrity | Signature | RSA 4096 and RSA 3072, SHA-256 | HSM | Anna Crawford | 4.1.1, 4.7.1 | Yes | RSA 3072 and 4096 with SHA-256, keys in the HSM. | See certificate lines C-1203 and C-1392 for renewals. | Anna Crawford | 2026-08-12 | 2026-08-12 |
| U-43 | Admin password vault | Corporate | Credentials | At rest | AES-256-GCM | Vault product, no certificate on file | Anna Crawford | 4.3.1, 4.7.1, 4.7.2 | Yes | AES-256-GCM, key in the HSM. | No change. | — | — | — |
| U-44 | Source code secrets | Corporate | Credentials | At rest | None | n/a | Luz Moreno | 4.3.2, 4.7.8 | No | 41 keys and passwords in plain text in 9 repositories, known since January. | Replace all 41, put the new ones in the password vault, take them out of the code and its history. | Luz Moreno | 2026-03-30 | 2026-04-30 |
| U-45 | Guest Wi-Fi | Corporate | Public | In transit | WPA2 with shared password | Access points | Anna Crawford | 4.2.2 | Yes | Guest network, public data only. | No change. | — | — | — |

**Sheet: Partners**

| Partner list: 44 connections |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Notice days for the five “see contract” lines come from Legal’s extract. Change a changeover date and the notice date follows. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Conn ID | Partner | Data class | Protocol | Our certificate in use | Payload | Signature hash | Notice (days) | Requirement | Meets it today? | Why or why not | What has to happen | Who does it | Notice: last day | Finished by |
| P-01 | Ashby &amp; Rowe Department Stores | Business | AS2 | edi.reedyforkmills.com (TLS, signing and decryption) | AES-256 | SHA-256 | 30 | 4.6.5, 4.6.9 | No | One certificate does TLS, signing and decryption. Payload is fine. | Send the new signing certificate by June 15, change over August 17. Partner also trusts the TLS chain, not the single certificate. | Martha Espinoza | 2026-07-18 | 2026-08-17 |
| P-02 | Pinecrest Home Centers | Business | AS2 | edi.reedyforkmills.com (TLS, signing and decryption) | AES-256 | SHA-256 | 30 | 4.6.5, 4.6.9 | No | One certificate does TLS, signing and decryption. Payload is fine. | Send the new signing certificate by June 15, change over August 17. Partner also trusts the TLS chain, not the single certificate. | Martha Espinoza | 2026-07-18 | 2026-08-17 |
| P-03 | Larkspur Outfitters | Business | AS2 | edi.reedyforkmills.com (TLS, signing and decryption) | AES-128 | SHA-256 | 14 | 4.6.5, 4.6.9 | No | One certificate does TLS, signing and decryption. Payload is fine. | Send the new signing certificate by June 15, change over August 17. Partner also trusts the TLS chain, not the single certificate. | Martha Espinoza | 2026-08-03 | 2026-08-17 |
| P-04 | Marlow Uniform Supply | Business | AS2 | edi.reedyforkmills.com (TLS, signing and decryption) | AES-256 | SHA-256 | 45 | 4.6.5, 4.6.9 | No | One certificate does TLS, signing and decryption. Payload is fine. | Send the new signing certificate by June 15, change over August 17. Partner also trusts the TLS chain, not the single certificate. | Martha Espinoza | 2026-07-03 | 2026-08-17 |
| P-05 | Tri-County Linen Service | Business | AS2 | edi.reedyforkmills.com (TLS, signing and decryption) | AES-256 | SHA-256 | 30 | 4.6.5, 4.6.9 | No | One certificate does TLS, signing and decryption. Payload is fine. | Send the new signing certificate by June 15, change over August 17. Partner also trusts the TLS chain, not the single certificate. | Martha Espinoza | 2026-07-18 | 2026-08-17 |
| P-06 | Beckwith Yarns | Business | AS2 | edi.reedyforkmills.com (TLS, signing and decryption) | 3DES | SHA-256 | 30 | 4.6.5, 4.6.9, 4.1.1 | No | One certificate does TLS, signing and decryption. 3DES payload. | Send the new signing certificate by June 15, change over August 17. Partner also trusts the TLS chain, not the single certificate. Switch to AES when their translator goes live in September. | Martha Espinoza | 2026-07-18 | 2026-09-30 |
| P-07 | Southern Loom Supply | Business | AS2 | edi.reedyforkmills.com (TLS, signing and decryption) | AES-256 | SHA-256 | 14 | 4.6.5, 4.6.9 | No | One certificate does TLS, signing and decryption. Payload is fine. | Send the new signing certificate by June 15, change over August 17. Partner also trusts the TLS chain, not the single certificate. | Martha Espinoza | 2026-08-03 | 2026-08-17 |
| P-08 | Grayling Outdoor | Business | AS2 | edi.reedyforkmills.com (TLS, signing and decryption) | AES-256 | SHA-256 | 45 | 4.6.5, 4.6.9 | No | One certificate does TLS, signing and decryption. Payload is fine. | Send the new signing certificate by June 15, change over August 17. Partner also trusts the TLS chain, not the single certificate. | Martha Espinoza | 2026-07-03 | 2026-08-17 |
| P-09 | Hotel Linens of America | Business | AS2 | edi.reedyforkmills.com (TLS, signing and decryption) | AES-128 | SHA-256 | 30 | 4.6.5, 4.6.9 | No | One certificate does TLS, signing and decryption. Payload is fine. | Send the new signing certificate by June 15, change over August 17. Partner also trusts the TLS chain, not the single certificate. | Martha Espinoza | 2026-07-18 | 2026-08-17 |
| P-10 | Delmar Children's Wear | Business | AS2 | edi.reedyforkmills.com (TLS, signing and decryption) | AES-256 | SHA-256 | 30 | 4.6.5, 4.6.9 | No | One certificate does TLS, signing and decryption. Payload is fine. | Send the new signing certificate by June 15, change over August 17. Partner also trusts the TLS chain, not the single certificate. | Martha Espinoza | 2026-07-18 | 2026-08-17 |
| P-11 | Ostrander Chemical | Business | AS2 | edi.reedyforkmills.com (TLS, signing and decryption) | 3DES | SHA-1 | 30 | 4.6.5, 4.6.9, 4.1.1 | No | One certificate does TLS, signing and decryption. 3DES and SHA-1, no plan. | Send the new signing certificate by June 15, change over August 17. Partner also trusts the TLS chain, not the single certificate. Must be on AES and SHA-256 by December 31. If not, orders move to a web portal and the connection closes. | Martha Espinoza | 2026-07-01 | 2026-12-31 |
| P-12 | Fairmont Bedding Retail | Business | AS2 | edi.reedyforkmills.com (TLS, signing and decryption) | AES-128 | SHA-256 | 60 | 4.6.5, 4.6.9 | No | One certificate does TLS, signing and decryption. Payload is fine. | Send the new signing certificate by June 15, change over August 17. Partner also trusts the TLS chain, not the single certificate. | Martha Espinoza | 2026-06-18 | 2026-08-17 |
| P-13 | Cardinal Thread | Business | AS2 | edi.reedyforkmills.com (TLS, signing and decryption) | AES-256 | SHA-256 | 14 | 4.6.5, 4.6.9 | No | One certificate does TLS, signing and decryption. Payload is fine. | Send the new signing certificate by June 15, change over August 17. Partner also trusts the TLS chain, not the single certificate. | Martha Espinoza | 2026-08-03 | 2026-08-17 |
| P-14 | Juniper Street Brands | Business | AS2 | edi.reedyforkmills.com (TLS, signing and decryption) | AES-256 | SHA-256 | 30 | 4.6.5, 4.6.9 | No | One certificate does TLS, signing and decryption. Payload is fine. | Send the new signing certificate by June 15, change over August 17. Partner also trusts the TLS chain, not the single certificate. | Martha Espinoza | 2026-07-18 | 2026-08-17 |
| P-15 | Westlake Workwear | Business | AS2 | edi.reedyforkmills.com (TLS, signing and decryption) | AES-128 | SHA-256 | 30 | 4.6.5, 4.6.9 | No | One certificate does TLS, signing and decryption. Payload is fine. | Send the new signing certificate by June 15, change over August 17. Partner also trusts the TLS chain, not the single certificate. | Martha Espinoza | 2026-07-18 | 2026-08-17 |
| P-16 | Norden Apparel Group | Business | AS2 | edi.reedyforkmills.com (TLS, signing and decryption) | AES-256 | SHA-256 | 45 | 4.6.5, 4.6.9 | No | One certificate does TLS, signing and decryption. Payload is fine. | Send the new signing certificate by June 15, change over August 17. Partner also trusts the TLS chain, not the single certificate. | Martha Espinoza | 2026-07-03 | 2026-08-17 |
| P-17 | Pruitt Packaging | Business | AS2 | edi.reedyforkmills.com (TLS, signing and decryption) | 3DES | SHA-256 | 14 | 4.6.5, 4.6.9, 4.1.1 | No | One certificate does TLS, signing and decryption. 3DES payload. | Send the new signing certificate by June 15, change over August 17. Partner also trusts the TLS chain, not the single certificate. They can switch to AES any time, so ask now and finish by May 29. | Martha Espinoza | 2026-04-01 | 2026-08-17 |
| P-18 | Saluda River Cotton Co-op | Business | AS2 | edi.reedyforkmills.com (TLS, signing and decryption) | AES-128 | SHA-256 | 30 | 4.6.5, 4.6.9 | No | One certificate does TLS, signing and decryption. Payload is fine. | Send the new signing certificate by June 15, change over August 17. Partner also trusts the TLS chain, not the single certificate. | Martha Espinoza | 2026-07-18 | 2026-08-17 |
| P-19 | Hearthside Catalog | Business | AS2 | edi.reedyforkmills.com (TLS, signing and decryption) | AES-256 | SHA-256 | 30 | 4.6.5, 4.6.9 | No | One certificate does TLS, signing and decryption. Payload is fine. | Send the new signing certificate by June 15, change over August 17. Partner also trusts the TLS chain, not the single certificate. | Martha Espinoza | 2026-07-18 | 2026-08-17 |
| P-20 | Coastal Uniform &amp; Safety | Business | AS2 | edi.reedyforkmills.com (TLS, signing and decryption) | AES-256 | SHA-256 | 30 | 4.6.5, 4.6.9 | No | One certificate does TLS, signing and decryption. Payload is fine. | Send the new signing certificate by June 15, change over August 17. Partner also trusts the TLS chain, not the single certificate. | Martha Espinoza | 2026-07-18 | 2026-08-17 |
| P-21 | Big Elm Stores | Business | AS2 | edi.reedyforkmills.com (TLS, signing and decryption) | AES-128 | SHA-256 | 45 | 4.6.5, 4.6.9 | No | One certificate does TLS, signing and decryption. A 200-day public certificate would also break the twelve-month minimum in this contract. | Send the new signing certificate by June 15, change over August 17. Partner also trusts the TLS chain, not the single certificate. | Martha Espinoza | 2026-07-03 | 2026-08-17 |
| P-22 | Stoneline Finishing | CUI | AS2 | edi.reedyforkmills.com (TLS, signing and decryption) | 3DES | SHA-256 | 30 | 4.1.1, 4.4.1 | No | CUI under 3DES with FIPS mode off. The contract and DFARS forbid it, so no exception is possible. Their 2027 date does not help. | Stop sending CUI over AS2. Invite them to the enclave file exchange (U-24) and work there from April 3. Close the AS2 connection. | Martha Espinoza, with Layla Porter | 2026-03-27 | 2026-04-03 |
| P-23 | Mercer Military Outfitters | CUI | AS2 | edi.reedyforkmills.com (TLS, signing and decryption) | AES-256 | SHA-256 | 30 | 4.4.1, 4.6.5, 4.6.9 | No | One certificate does TLS, signing and decryption. CUI payload is AES-256 with FIPS mode on (GC-22), which passes. | Send the new signing certificate by June 15, change over August 17. Partner also trusts the TLS chain, not the single certificate. | Martha Espinoza | 2026-07-18 | 2026-08-17 |
| P-24 | Tabor Trims &amp; Labels | Business | AS2 | edi.reedyforkmills.com (TLS, signing and decryption) | AES-128 | SHA-256 | 14 | 4.6.5, 4.6.9 | No | One certificate does TLS, signing and decryption. Payload is fine. | Send the new signing certificate by June 15, change over August 17. Partner also trusts the TLS chain, not the single certificate. | Martha Espinoza | 2026-08-03 | 2026-08-17 |
| P-25 | Vanderhoek Textiles (NL) | Business | AS2 | edi.reedyforkmills.com (TLS, signing and decryption) | AES-256 | SHA-256 | 30 | 4.6.5, 4.6.9 | No | One certificate does TLS, signing and decryption. Payload is fine. | Send the new signing certificate by June 15, change over August 17. Partner also trusts the TLS chain, not the single certificate. | Martha Espinoza | 2026-07-18 | 2026-08-17 |
| P-26 | Pee Dee Dyestuffs | Business | AS2 | edi.reedyforkmills.com (TLS, signing and decryption) | 3DES | SHA-1 | 30 | 4.6.5, 4.6.9, 4.1.1 | No | One certificate does TLS, signing and decryption. 3DES and SHA-1. | Send the new signing certificate by June 15, change over August 17. Partner also trusts the TLS chain, not the single certificate. Switch to AES and SHA-256 with their new package in Q4. | Martha Espinoza | 2026-07-18 | 2026-12-31 |
| P-27 | Lindley Home Fashions | Business | AS2 | edi.reedyforkmills.com (TLS, signing and decryption) | AES-128 | SHA-256 | 30 | 4.6.5, 4.6.9 | No | One certificate does TLS, signing and decryption. Payload is fine. | Send the new signing certificate by June 15, change over August 17. Partner also trusts the TLS chain, not the single certificate. | Martha Espinoza | 2026-07-18 | 2026-08-17 |
| P-28 | Summit Trail Gear | Business | AS2 | edi.reedyforkmills.com (TLS, signing and decryption) | AES-256 | SHA-256 | 45 | 4.6.5, 4.6.9 | No | One certificate does TLS, signing and decryption. Payload is fine. | Send the new signing certificate by June 15, change over August 17. Partner also trusts the TLS chain, not the single certificate. | Martha Espinoza | 2026-07-03 | 2026-08-17 |
| P-29 | Rowan Pallet &amp; Carton | Business | AS2 | edi.reedyforkmills.com (TLS, signing and decryption) | AES-256 | SHA-256 | 14 | 4.6.5, 4.6.9 | No | One certificate does TLS, signing and decryption. Payload is fine. | Send the new signing certificate by June 15, change over August 17. Partner also trusts the TLS chain, not the single certificate. | Martha Espinoza | 2026-08-03 | 2026-08-17 |
| P-30 | Piedmont Crescent Bank | Financial | HTTPS API, mutual TLS | treas-h2h.reedyforkmills.com (client) | TLS only | SHA-256 | 90 | 4.6.2, 4.6.9 | Yes | Fine today. The contract wants the replacement or its chain registered 90 days before June 25, which is March 27. | Upload our root and current issuing CA to the bank portal by March 27. Go live on our own certificate June 1. | Martha Espinoza, with PKI | 2026-03-27 | 2026-06-01 |
| P-31 | Halvorsen Stores | Business | HTTPS API, mutual TLS | hlv-client.reedyforkmills.com (client) | TLS only | SHA-256 | 60 | 4.6.2, 4.6.9, 4.6.10 | Yes | Fine today. Their contract wants a public root and our provider stops issuing client certificates April 30. | Order one last public client certificate by April 27 and send 60 days’ notice with it. Swap July 13. It lasts to about November 12. Get the contract amended by the end of August to accept our own CA or one they issue. Second notice September 1, live November 2. | Martha Espinoza, with Jacqueline Woods | 2026-04-27 | 2026-11-02 |
| P-32 | Blue Heron Logistics | Business | HTTPS API, mutual TLS | tms-client.reedyforkmills.com (client) | TLS only | SHA-256 | 30 | 4.6.2, 4.6.9 | Yes | Fine today. They pin the thumbprint, so they must load the new one first. | Send the new thumbprint by August 3, live on our own CA September 2. | Martha Espinoza, with PKI | 2026-08-03 | 2026-09-02 |
| P-33 | Carolina Benefit Partners | PII | HTTPS API, mutual TLS | bene-client.reedyforkmills.com (client) | PGP, AES-256 | SHA-256 | 45 | 4.6.2, 4.6.9 | Yes | Fine today. They take any chain we send. | Send our chain by August 4, live on our own CA September 18. | Martha Espinoza, with PKI | 2026-08-04 | 2026-09-18 |
| P-34 | Tidewater Merchant Services | Cardholder data | HTTPS API, mutual TLS | rtl-gw-client.reedyforkmills.com (client) | TLS, plus JWE AES-256-GCM | SHA-256 | 60 | 4.6.2, 4.6.5, 4.6.9 | No | Shares one client certificate with P-35. Our own chain must be registered 60 days before first use and the certificate ends June 5. | Register our root and current issuing CA by March 31 (last day April 6). Live June 2. | Martha Espinoza, with PKI | 2026-03-31 | 2026-06-02 |
| P-35 | Gift card processor (Nutley Prepaid) | Business | HTTPS API, mutual TLS | rtl-gw-client.reedyforkmills.com (client) | TLS only | SHA-256 | 30 | 4.6.2, 4.6.5, 4.6.9 | No | Shares its certificate with the card settlement connection. | Give it its own certificate from our own CA (line N-1). | Martha Espinoza, with PKI | 2026-05-01 | 2026-06-02 |
| P-36 | Ridgeway Customs Brokers | Business | HTTPS API, mutual TLS | customs-api.reedyforkmills.com (client) | TLS only | SHA-256 | 0 | 4.6.2, 4.6.9 | Yes | Fine today. We upload it ourselves. | Move to our own CA before September 11. | Martha Espinoza, with PKI | 2026-08-12 | 2026-08-12 |
| P-37 | Kestrel Ridge Defense | CUI | HTTPS portal, mutual TLS | Client certificate issued to us by Kestrel Ridge | TLS only | SHA-384 | n/a | 4.4.1, 4.6.2 | Not shown | They issue and renew the certificate. But nothing on file shows which FIPS module our end uses. | Name the module and its validation certificate in the register. | Layla Porter | — | 2026-05-29 |
| P-38 | Foxglove Analytics | Business | HTTPS API, key in header | none | TLS only | n/a | n/a | 4.2.1 | Yes | TLS 1.3. No certificate of ours. | No change. | — | — | — |
| P-39 | Yadkin Payroll Tax Filing | PII | SFTP | none (SSH key, Ed25519) | PGP, AES-256 | SHA-256 | n/a | 4.2.1, 4.3.1 | Yes | Ed25519 key, and the files are AES-256 as well. | No change. | — | — | — |
| P-40 | Cotton exchange price feed | Public | SFTP | none (SSH key, RSA 3072) | none | SHA-256 | n/a | 4.2.1 | Yes | RSA 3072, SHA-256. | No change. | — | — | — |
| P-41 | Old Fort Freight Audit | Business | SFTP | none (SSH key, RSA 1024) | none | SHA-1 (ssh-rsa) | n/a | 4.1.1, 4.2.3 | No | RSA 1024 and SHA-1 signatures. Their server is end of life. | New key, RSA 3072 or Ed25519, when their server is replaced in June. If they slip, stop the feed and take files another way. | Martha Espinoza | — | 2026-06-30 |
| P-42 | Danville Municipal Utilities | Business | SFTP | none (SSH key, RSA 2048) | none | SHA-256 | n/a | 4.2.1 | Yes | RSA 2048, SHA-256. Good until the end of 2030. | No change. | — | — | — |
| P-43 | Greige goods mill, Monclova MX | Business | Site-to-site VPN | none (pre-shared key) | 3DES, IKEv1 | SHA-1 | n/a | 4.1.1, 4.2.1, 4.2.3 | No | 3DES, SHA-1 and IKEv1 on a link into the ERP. | Rebuild on AES-256 and IKEv2 when their firewall is swapped in August. Until then limit the tunnel to the ERP ports only. | Anna Crawford | — | 2026-08-31 |
| P-44 | Burlington DR to Greensboro DC | All but CUI | Site-to-site VPN | ikev2 machine certs, RFM Issuing CA 2 | AES-256-GCM, IKEv2 | SHA-384 | n/a | 4.2.1, 4.6.1 | Yes | AES-256-GCM, IKEv2. Its two certificates are not on the certificate list. | Add them to the list by May 29. Re-issue from the new CA before the old one ends June 19, 2027. | Anna Crawford | — | 2027-05-20 |

**Sheet: Transition**

| Transition: every system known to miss a requirement on May 1, 2026 |   |   |   |   |
|---|---|---|---|---|
| Same order as section 6 of the standard, with the lines named. Evidence for GOV-003 4.2. |   |   |   |   |
| Requirement | What misses it | Named lines | Owner | Last date |
| 4.1.1 | 14 plant certificates signed with SHA-1 | C-1009, C-1067, C-1084, C-1089, C-1115, C-1172, C-1199, C-1236, C-1324, C-1361, C-1366, C-1369, C-1379, C-1455 | Plant Systems | 2026-07-12 |
| 4.1.1 | 4 older servers signed with SHA-1, then the authority that issued them (October 30) | C-1244, C-1245, C-1428, C-1458, then C-1150 | Server Team, PKI | 2026-09-30 |
| 4.1.1 | Business partner on 3DES that can switch now | P-17 (AES by this date; new certificate August 17) | Martha Espinoza | 2026-05-29 |
| 4.1.1 | Business partner on 3DES waiting for a new translator | P-06 | Martha Espinoza | 2026-09-30 |
| 4.1.1 | 2 business partners on 3DES and SHA-1 | P-11, P-26 | Martha Espinoza | 2026-12-31 |
| 4.1.1, 4.2.3 | File transfer partner on a 1024-bit key | P-41 | Martha Espinoza | 2026-06-30 |
| 4.1.1, 4.2.3 | Site-to-site link on 3DES and IKEv1 | P-43 | Anna Crawford | 2026-08-31 |
| 4.1.2 | Web application with MD5 passwords, 310 accounts | U-09 | Luz Moreno | 2026-06-30 |
| 4.1.3 | Register entry that says “device default” | U-41 | Anna Crawford | 2026-05-29 |
| 4.6.1 | 2 link certificates not on the certificate list | P-44 | Anna Crawford | 2026-05-29 |
| 4.1.3, 4.2.2 | No register entry for traffic to and from the ERP and payroll databases | New entries to sit beside U-01 and U-03 | Luz Moreno | 2026-06-30 |
| 4.2.4 | 48 loom controllers at Union, no cell | U-30 | Larry Salazar | 2026-07-12 |
| 4.4.1 | CUI design share on an unvalidated appliance | U-22 | Layla Porter | 2026-05-29 |
| 4.4.1 | CUI portal connection with no module named | P-37 | Layla Porter | 2026-05-29 |
| 4.4.1 | 3 enclave systems on FIPS 140-2 validations, which stop counting after September 21 | U-19, U-20, U-25 | Layla Porter | 2026-09-18 |
| 4.5.1, 4.7.1, 4.7.2 | Settlement archive | U-11 | Diane Stone | 2026-08-14 |
| 4.5.2, 4.5.3 | Loyalty match table | U-12 | Diane Stone | 2026-08-14 |
| 4.6.3 | Certificates that expire May 1 to 30. Each has its own date on the Certificates sheet | C-1056, C-1061, C-1079, C-1129, C-1164, C-1167, C-1173, C-1174, C-1187, C-1194, C-1219, C-1247, C-1261, C-1266, C-1276, C-1284, C-1295, C-1300, C-1312, C-1318, C-1339, C-1345, C-1374, C-1396, C-1439, C-1476, C-1477, C-1489 | Owner on each line | 2026-05-22 |
| 4.6.4 | Plant certificates at Cordova that expire before the summer shutdown | C-1221, C-1256, C-1460 | Plant Systems | 2026-05-08 |
| 4.6.5 | Client certificate shared by card settlement and gift cards | C-1420 (P-34, P-35) | Martha Espinoza | 2026-06-02 |
| 4.6.5 | One AS2 certificate for TLS, signing and decryption | C-1463 (P-01 to P-29, except P-22) | Martha Espinoza | 2026-08-17 |
| 4.6.6, 4.6.7 | 14 installs of the wildcard. C-1137 and C-1248, at the agency, by May 29 | C-1019, C-1020, C-1045, C-1095, C-1102, C-1124, C-1137, C-1198, C-1201, C-1212, C-1248, C-1315, C-1357, C-1362 | PKI and owner on each line | 2026-07-31 |
| 4.6.11 | Next issuing authority not yet live | C-1336 | PKI | 2026-05-15 |
| 4.7.1, 4.7.2 | HR document archive key | U-04 | Luz Moreno | 2026-09-30 |
| 4.7.6 | First restore test on every backup set and archive | U-02, U-04, U-18, U-25, U-35, U-36 | Luz Moreno, Layla Porter | 2026-10-30 |

**Sheet: Workload**

| Renewal workload: this year and the years ahead |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Hand renewals of public certificates, plus anything moved from public to our own CA. Years run March 15 to March 14. |   |   |   |   |   |   |
| Hours by hand | Mar 2026 to Mar 2027 | Mar 2027 to Mar 2028 | Mar 2028 to Mar 2029 | Mar 2029 to Mar 2030 |   |   |
| Longest public certificate (days) | 200 | 100 | 100 | 47 |   |   |
| If nothing changes | 1625 | 3755 | 4485 | 10690.5 | Over from year 1 | One pass by hand today is 954 hours. FY25 actual was 948. |
| With this plan | 393 | 612 | 892 | 220 | Fits every year |   |
| Hours we have | 1150 | 1150 | 1150 | 1150 |   |   |
| Left over with this plan | 757 | 538 | 258 | 930 |   |   |
| Short if nothing changes | -475 | -2605 | -3335 | -9540.5 |   |   |
| If the later work is never funded | 393 | 768 | 1103 | 1916 | Breaks in 2029 | See Project hours, “Later work”. |
| With this plan, by platform | Mar 2026 to Mar 2027 | Mar 2027 to Mar 2028 | Mar 2028 to Mar 2029 | Mar 2029 to Mar 2030 | Installs |   |
| BIG-IP | 32 | 0 | 0 | 0 | 52 |   |
| IIS | 75 | 0 | 0 | 0 | 88 |   |
| Linux web | 12 | 0 | 0 | 0 | 36 |   |
| Java app server | 125 | 355 | 395 | 60 | 27 |   |
| Store controller | 28 | 64 | 92 | 92 | 46 |   |
| Appliance (file upload) | 56 | 160 | 180 | 44 | 19 |   |
| Plant HMI / gateway | 56 | 0 | 192 | 0 | 26 |   |
| B2B gateway | 9 | 33 | 33 | 24 | 9 |   |
| Cloud managed | 0 | 0 | 0 | 0 | 34 |   |
| Total | 393 | 612 | 892 | 220 | 337 |   |
| If nothing changes, by platform | Mar 2026 to Mar 2027 | Mar 2027 to Mar 2028 | Mar 2028 to Mar 2029 | Mar 2029 to Mar 2030 |   |   |
| BIG-IP | 172 | 412 | 496 | 1152 |   |   |
| IIS | 444 | 1047 | 1245 | 2964 |   |   |
| Linux web | 96 | 210 | 252 | 607.5 |   |   |
| Java app server | 255 | 500 | 665 | 1475 |   |   |
| Store controller | 172 | 354 | 430 | 1048 |   |   |
| Appliance (file upload) | 140 | 276 | 360 | 844 |   |   |
| Plant HMI / gateway | 304 | 872 | 944 | 2360 |   |   |
| B2B gateway | 42 | 84 | 93 | 240 |   |   |
| Cloud managed | 0 | 0 | 0 | 0 |   |   |
| Total | 1625 | 3755 | 4485 | 10690.5 |   |   |
| This year, month by month | Hand renewals | Project work | Both |   |   |   |
| 2026-03-01 | 22.5 | 6 | 28.5 |   |   | April to June run near 200 hours a month. The year’s average is 164 (1,150 plus 820, over 12). The new CA and the shutdowns set that pace. |
| 2026-04-01 | 78.5 | 142 | 220.5 |   |   |   |
| 2026-05-01 | 39 | 162.5 | 201.5 |   |   |   |
| 2026-06-01 | 25 | 170 | 195 |   |   |   |
| 2026-07-01 | 12 | 62.5 | 74.5 |   |   |   |
| 2026-08-01 | 3 | 46 | 49 |   |   |   |
| 2026-09-01 | 27 | 44.5 | 71.5 |   |   |   |
| 2026-10-01 | 18 | 41 | 59 |   |   |   |
| 2026-11-01 | 23 | 34.5 | 57.5 |   |   |   |
| 2026-12-01 | 77 | 44 | 121 |   |   |   |
| 2027-01-01 | 18 | 17.5 | 35.5 |   |   |   |
| 2027-02-01 | 28 | 20.5 | 48.5 |   |   |   |
| 2027-03-01 | 22 | 0 | 22 |   |   |   |
| Total | 393 | 791 | 1184 |   |   |   |
| Partner calls (B2B Integration’s hours, outside the 1,150) | Mar 2026 to Mar 2027 | Mar 2027 to Mar 2028 | Mar 2028 to Mar 2029 | Mar 2029 to Mar 2030 | Partners |   |
| Keep the one edi certificate, as today | 87 | 174 | 174 | 522 | 29 | Every AS2 partner loads it by hand, every time. |
| Separate signing certificate, three-year life | 42 | 0 | 0 | 42 | 28 | Stoneline has moved to the enclave file exchange by then, so 28. |
| Plant boxes already on our own CA (outside the 1,150) | Spring 2026 | Summer 2026 | Winter 2026 | Total |   |   |
| Hours at the machine | 24 | 176 | 128 | 328 |   | Anna leaves these out of her number, so they need a home. Plant Systems and PKI share them. |

(2 charts on this sheet)

**Sheet: Project hours**

| Project hours: how the 820 get spent |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Installs are counted live from the Certificates sheet. Setup hours drop to zero if nothing uses them. |   |   |   |   |   |   |
|   | This year, to mid-March 2027 | Setup | Installs | Per install | Hours | Why |
| 1 | New issuing CA under the existing root | 80 |   |   | 80 | The SHA-1 CA dies December 5, 2026 and the current one June 19, 2027. Must be live before the June 27 shutdown. Start now, six weeks. |
| 2 | Web servers, Linux: automatic renewal | 30 | 36 | 0.5 | 48 | Cheap and quick, so first. |
| 3 | Web servers, Windows: automatic renewal | 110 | 88 | 1.5 | 242 | Includes 11 internal sites that phones, contractors and guests use. Cheaper than moving the rest to our own CA and it takes out 6 wildcard installs. |
| 4 | Load balancers: automatic renewal | 90 | 52 | 1 | 142 | Shop, checkout, sign-in. Also where later proxy work lands. |
| 5 | Plant boxes: move to our own CA | 0 | 24 | 3.75 | 90 | Public certificates can no longer last from one shutdown to the next. Includes 6 hours each to load our root on three OEM panels. |
| 6 | Partner certificates: own CA, split and re-issue | 0 | 8 | 3 | 24 | Seven client certificates and the new AS2 signing certificate. |
| 7 | Application servers used only by our own devices | 0 | 12 | 3 | 36 | 3 hours each ends a 5-hour renewal several times a year. |
| 8 | Appliances used only by our own devices | 0 | 11 | 3 | 33 | They cannot renew themselves. On our own CA it is once a year. |
| 9 | Store controllers due by the end of September | 0 | 32 | 3 | 96 | 32 of 46. Last in line, so first to give way if something overruns. |
| 10 | Automation added by you (application servers or stores set to AUTO) | 0 | 0 |   | 0 | Zero in this plan. |
| 11 | Own-CA moves added by you (Windows web servers set to OWN) | 0 | 0 |   | 0 | Zero in this plan. |
|   | Total |   |   |   | 791 |   |
|   | Hours we have |   |   |   | 820 |   |
|   | Left for overruns |   |   |   | 29 | Thin. If it goes, stop moving stores: each one not moved frees 3 hours and can stay on a public certificate by hand. |
|   | Asked for, not this year |   |   |   | Hours | Why |
|   | Discovery scanner |   |   |   | 60 | Anna calls it nice to have. It would take the whole margin and about 10 more stores. |
|   | Automatic renewal on application servers |   |   |   | 220 | The 15 that must stay public fit in the hand hours until March 2029. |
|   | Later work, needs hours we do not have yet | Setup | Installs | Per install | Hours | Needed by |
|   | Remaining store controllers to our own CA | 0 | 14 | 3 | 42 | August 2027. Each moves when its 199-day certificate comes due |
|   | Two OEM service boxes behind the load balancer | 0 | 2 | 12 | 24 | May 28, 2027, before their July 11 expiry |
|   | Application servers: automatic renewal | 160 | 15 | 4 | 220 | March 1, 2029, before the 47-day limit |
|   | Appliances behind the load balancer, or replaced | 0 | 8 | 12 | 96 | March 1, 2029. Check each one works behind a proxy; that is not known |
|   | AS2 web address behind the load balancer | 0 | 1 | 12 | 12 | March 1, 2029 |
|   | Total later work |   |   |   | 394 |   |
|   | Hours back for each hour spent, at the 100-day limit | Hours by hand, one pass | Passes a year | Hours by hand after | Cost | Hours saved a year per hour spent |
|   | Application servers, move 12 to our own CA | 60 | 4.6203 | 59.5109 | 36 | 6.0473 |
|   | Web servers, Linux, 36 | 54 | 4.6203 | 0 | 48 | 5.1978 |
|   | Web servers, Windows, 88 | 264 | 4.6203 | 0 | 242 | 5.0403 |
|   | Appliances, move 11 to our own CA | 44 | 4.6203 | 43.6413 | 33 | 4.8379 |
|   | Load balancers, 52 | 104 | 4.6203 | 0 | 142 | 3.3838 |
|   | Stores, move 46 to our own CA | 92 | 4.6203 | 91.25 | 138 | 2.4189 |
|   | Stores, automate 46 | 92 | 4.6203 | 0 | 186 | 2.2853 |
|   | Application servers, automate 15 | 75 | 4.6203 | 0 | 220 | 1.5751 |
|   | Appliances, 8 behind the load balancer | 32 | 4.6203 | 0 | 96 | 1.5401 |
|   | Setup hours by month (type over to re-plan) | New CA | Linux | Windows | Load bal. |   |
|   | 2026-04-01 | 50 | 30 | 20 | 0 |   |
|   | 2026-05-01 | 30 | 0 | 90 | 0 |   |
|   | 2026-06-01 | 0 | 0 | 0 | 90 |   |

**Sheet: Plant shutdowns**

| Plant shutdowns: every plant box, and when it gets its certificate |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Dates come from Plant Engineering’s calendar, rev C, through the Settings sheet. |   |   |   |   |   |   |   |   |
| Boxes by plant |   | Spring 2026 stop | Summer 2026 | Winter 2026 | Total | Note |   |   |
| Cordova Weaving |   | 3 | 8 | 7 | 18 | Spring stop by May 8, before three expire May 12 to June 3 |   |   |
| Haw Bend Spinning |   | 1 | 7 | 6 | 14 | Spring stop by April 24, before April 28 |   |   |
| Rhyne Creek Finishing |   | 0 | 13 | 0 | 13 | One shutdown a year, so all 13 go in June |   |   |
| Union Denim |   | 2 | 8 | 5 | 15 | Spring stop by April 30, before May 2. Loom firewall goes in during the July shutdown |   |   |
| Danville Dye &amp; Print |   | 1 | 2 | 4 | 7 | Spring stop by April 17, before April 20. The first one |   |   |
| Stokesdale Technical |   | 0 | 1 | 4 | 5 | No spring stop. Badge list required |   |   |
| Total |   | 7 | 39 | 26 | 72 |   |   |   |
| Seven boxes are done twice: the spring stop uses the current issuing CA, which itself ends June 19, 2027, so they go again in winter. Hours marked Outside are not in the 1,150. |   |   |   |   |   |   |   |   |
| Cert ID | Name | Plant | Expires | When | Date | What gets done | Hours | Counted in |
| C-1460 | cor-hmi-01.ot.reedyforkmills.com | Cordova Weaving | 2026-05-12 | Spring 2026 | 2026-05-08 | Move to our own CA | 3 | 820 |
| C-1256 | cor-hmi-02.ot.reedyforkmills.com | Cordova Weaving | 2026-06-03 | Spring 2026 | 2026-05-08 | Move to our own CA | 3 | 820 |
| C-1221 | cor-plc-gw-04.ot.reedyforkmills.com | Cordova Weaving | 2026-05-12 | Spring 2026 | 2026-05-08 | Replace, current issuing CA | 8 | Outside |
| C-1168 | ddp-plc-gw-02.ot.reedyforkmills.com | Danville Dye &amp; Print | 2026-04-20 | Spring 2026 | 2026-04-17 | Replace, current issuing CA | 8 | Outside |
| C-1157 | hbs-hmi-01.ot.reedyforkmills.com | Haw Bend Spinning | 2026-04-28 | Spring 2026 | 2026-04-24 | Move to our own CA | 3 | 820 |
| C-1478 | und-hmi-01.ot.reedyforkmills.com | Union Denim | 2026-06-19 | Spring 2026 | 2026-04-30 | Move to our own CA | 3 | 820 |
| C-1305 | und-plc-gw-04.ot.reedyforkmills.com | Union Denim | 2026-05-02 | Spring 2026 | 2026-04-30 | Replace, current issuing CA | 8 | Outside |
| C-1452 | cor-hist-01.ot.reedyforkmills.com | Cordova Weaving | 2026-11-30 | Summer 2026 | 2026-06-27 | Move to our own CA | 3 | 820 |
| C-1092 | cor-hmi-04.ot.reedyforkmills.com | Cordova Weaving | 2026-09-17 | Summer 2026 | 2026-06-27 | Move to our own CA | 3 | 820 |
| C-1491 | cor-hmi-07.ot.reedyforkmills.com | Cordova Weaving | 2026-10-28 | Summer 2026 | 2026-06-27 | OEM loads our root, then move to our own CA | 9 | 820 |
| C-1324 | cor-opc-01.ot.reedyforkmills.com | Cordova Weaving | 2026-12-05 | Summer 2026 | 2026-06-27 | Replace SHA-1 certificate | 8 | Outside |
| C-1361 | cor-opc-02.ot.reedyforkmills.com | Cordova Weaving | 2026-12-05 | Summer 2026 | 2026-06-27 | Replace SHA-1 certificate | 8 | Outside |
| C-1084 | cor-opc-03.ot.reedyforkmills.com | Cordova Weaving | 2026-12-05 | Summer 2026 | 2026-06-27 | Replace SHA-1 certificate | 8 | Outside |
| C-1172 | cor-opc-04.ot.reedyforkmills.com | Cordova Weaving | 2026-12-05 | Summer 2026 | 2026-06-27 | Replace SHA-1 certificate | 8 | Outside |
| C-1044 | cor-plc-gw-02.ot.reedyforkmills.com | Cordova Weaving | 2026-07-25 | Summer 2026 | 2026-06-27 | Replace, new issuing CA | 8 | Outside |
| C-1429 | ddp-hist-01.ot.reedyforkmills.com | Danville Dye &amp; Print | 2026-12-11 | Summer 2026 | 2026-06-27 | Move to our own CA | 3 | 820 |
| C-1051 | ddp-hmi-01.ot.reedyforkmills.com | Danville Dye &amp; Print | 2026-09-02 | Summer 2026 | 2026-06-27 | Move to our own CA | 3 | 820 |
| C-1114 | hbs-hist-01.ot.reedyforkmills.com | Haw Bend Spinning | 2026-10-14 | Summer 2026 | 2026-06-27 | Move to our own CA | 3 | 820 |
| C-1302 | hbs-hmi-02.ot.reedyforkmills.com | Haw Bend Spinning | 2026-08-21 | Summer 2026 | 2026-06-27 | Move to our own CA | 3 | 820 |
| C-1455 | hbs-opc-01.ot.reedyforkmills.com | Haw Bend Spinning | 2026-12-05 | Summer 2026 | 2026-06-27 | Replace SHA-1 certificate | 8 | Outside |
| C-1379 | hbs-opc-02.ot.reedyforkmills.com | Haw Bend Spinning | 2026-12-05 | Summer 2026 | 2026-06-27 | Replace SHA-1 certificate | 8 | Outside |
| C-1115 | hbs-opc-03.ot.reedyforkmills.com | Haw Bend Spinning | 2026-12-05 | Summer 2026 | 2026-06-27 | Replace SHA-1 certificate | 8 | Outside |
| C-1073 | hbs-plc-gw-02.ot.reedyforkmills.com | Haw Bend Spinning | 2026-10-31 | Summer 2026 | 2026-06-27 | Replace, new issuing CA | 8 | Outside |
| C-1229 | hbs-svc-01.ot.reedyforkmills.com | Haw Bend Spinning | 2026-12-08 | Summer 2026 | 2026-06-27 | Renew the public certificate by hand | 8 | 1,150 |
| C-1323 | rcf-gw-01.ot.reedyforkmills.com | Rhyne Creek Finishing | 2027-02-26 | Summer 2026 | 2026-06-27 | Move to our own CA | 3 | 820 |
| C-1329 | rcf-hist-01.ot.reedyforkmills.com | Rhyne Creek Finishing | 2027-01-15 | Summer 2026 | 2026-06-27 | Move to our own CA | 3 | 820 |
| C-1263 | rcf-hmi-01.ot.reedyforkmills.com | Rhyne Creek Finishing | 2026-08-11 | Summer 2026 | 2026-06-27 | Move to our own CA | 3 | 820 |
| C-1122 | rcf-hmi-02.ot.reedyforkmills.com | Rhyne Creek Finishing | 2026-08-11 | Summer 2026 | 2026-06-27 | Move to our own CA | 3 | 820 |
| C-1016 | rcf-hmi-03.ot.reedyforkmills.com | Rhyne Creek Finishing | 2026-12-02 | Summer 2026 | 2026-06-27 | Move to our own CA | 3 | 820 |
| C-1009 | rcf-opc-01.ot.reedyforkmills.com | Rhyne Creek Finishing | 2026-12-05 | Summer 2026 | 2026-06-27 | Replace SHA-1 certificate | 8 | Outside |
| C-1067 | rcf-opc-02.ot.reedyforkmills.com | Rhyne Creek Finishing | 2026-12-05 | Summer 2026 | 2026-06-27 | Replace SHA-1 certificate | 8 | Outside |
| C-1199 | rcf-opc-03.ot.reedyforkmills.com | Rhyne Creek Finishing | 2026-12-05 | Summer 2026 | 2026-06-27 | Replace SHA-1 certificate | 8 | Outside |
| C-1335 | rcf-plc-gw-01.ot.reedyforkmills.com | Rhyne Creek Finishing | 2027-06-19 | Summer 2026 | 2026-06-27 | Replace, new issuing CA | 8 | Outside |
| C-1251 | rcf-plc-gw-02.ot.reedyforkmills.com | Rhyne Creek Finishing | 2027-01-17 | Summer 2026 | 2026-06-27 | Replace, new issuing CA | 8 | Outside |
| C-1350 | rcf-plc-gw-03.ot.reedyforkmills.com | Rhyne Creek Finishing | 2027-06-19 | Summer 2026 | 2026-06-27 | Replace, new issuing CA | 8 | Outside |
| C-1308 | rcf-plc-gw-04.ot.reedyforkmills.com | Rhyne Creek Finishing | 2027-06-09 | Summer 2026 | 2026-06-27 | Replace, new issuing CA | 8 | Outside |
| C-1257 | rcf-recipe-01.ot.reedyforkmills.com | Rhyne Creek Finishing | 2027-03-19 | Summer 2026 | 2026-06-27 | Move to our own CA | 3 | 820 |
| C-1290 | stk-plc-gw-04.ot.reedyforkmills.com | Stokesdale Technical | 2026-09-20 | Summer 2026 | 2026-06-27 | Replace, new issuing CA | 8 | Outside |
| C-1246 | und-hmi-02.ot.reedyforkmills.com | Union Denim | 2026-10-06 | Summer 2026 | 2026-07-04 | Move to our own CA | 3 | 820 |
| C-1378 | und-hmi-05.ot.reedyforkmills.com | Union Denim | 2026-11-09 | Summer 2026 | 2026-07-04 | OEM loads our root, then move to our own CA | 9 | 820 |
| C-1250 | und-hmi-06.ot.reedyforkmills.com | Union Denim | 2026-11-09 | Summer 2026 | 2026-07-04 | OEM loads our root, then move to our own CA | 9 | 820 |
| C-1089 | und-opc-01.ot.reedyforkmills.com | Union Denim | 2026-12-05 | Summer 2026 | 2026-07-04 | Replace SHA-1 certificate | 8 | Outside |
| C-1236 | und-opc-02.ot.reedyforkmills.com | Union Denim | 2026-12-05 | Summer 2026 | 2026-07-04 | Replace SHA-1 certificate | 8 | Outside |
| C-1369 | und-opc-03.ot.reedyforkmills.com | Union Denim | 2026-12-05 | Summer 2026 | 2026-07-04 | Replace SHA-1 certificate | 8 | Outside |
| C-1366 | und-opc-04.ot.reedyforkmills.com | Union Denim | 2026-12-05 | Summer 2026 | 2026-07-04 | Replace SHA-1 certificate | 8 | Outside |
| C-1179 | und-plc-gw-02.ot.reedyforkmills.com | Union Denim | 2026-10-22 | Summer 2026 | 2026-07-04 | Replace, new issuing CA | 8 | Outside |
| C-1459 | cor-gw-01.ot.reedyforkmills.com | Cordova Weaving | 2027-02-09 | Winter 2026 | 2026-12-24 | Move to our own CA | 3 | 820 |
| C-1460 | cor-hmi-01.ot.reedyforkmills.com | Cordova Weaving | 2026-05-12 | Winter 2026 | 2026-12-24 | Second visit: new issuing CA, 825 days | 8 | 1,150 |

… (24 more rows in the original file)

**Sheet: Settings**

| Settings |   |   |   |   |   |
|---|---|---|---|---|---|
| Blue figures on cream are inputs. Change one and every other sheet follows. |   |   |   |   |   |
| Dates and limits | Value |   |   |   | Where it comes from |
| Status shown as of | 2026-03-26 |   |   |   | Date of this schedule. Set to May 1, 2026 to see what would miss on the effective date if nothing is renewed first. |
| First working day for renewals | 2026-03-27 |   |   |   | Day after this schedule |
| Standard takes effect | 2026-05-01 |   |   |   | GOV-003 4.1, if approved April 9 |
| Public limit drops to 100 days; project hours end | 2027-03-15 |   |   |   | CA/Browser Forum ballot SC-081v3. Anna’s hours run to mid-March 2027 |
| Year 2 ends | 2028-03-15 |   |   |   | One year later |
| Public limit drops to 47 days | 2029-03-15 |   |   |   | CA/Browser Forum ballot SC-081v3 |
| Year 4 ends | 2030-03-15 |   |   |   | One year later |
| Public certificate life now (days) | 199 |   |   |   | Limit is 200 since March 15, 2026. One day under, to be safe |
| From March 15, 2027 | 99 |   |   |   | Limit 100 |
| From March 15, 2029 | 46 |   |   |   | Limit 47 |
| Replace this many days before expiry, now | 30 |   |   |   | Table C of the standard |
| 100-day certificates | 20 |   |   |   | Table C |
| 47-day certificates | 16 |   |   |   | Table C |
| Our own CA, ordinary certificates (days) | 398 |   |   |   | Table C |
| Our own CA, plant certificates: days between replacements | 730 |   |   |   | Every second year, at a shutdown. Life limit is 825 days, so a late shutdown does not cut it short |
| AS2 signing certificate (days) | 1095 |   |   |   | Table C |
| Last day for this year’s moves and automation | 2027-02-26 |   |   |   | Two weeks before the 100-day limit starts |
| Last day to end hand renewal of public certificates | 2029-03-01 |   |   |   | Table D. Two weeks before the 47-day limit starts |
| Hours a year for hand renewals | 1150 |   |   |   | pki\_effort\_FY26, People |
| Project hours to mid-March 2027 | 820 |   |   |   | pki\_effort\_FY26, People |
| FY25 hand renewals, actual | 948 |   |   |   | pki\_effort\_FY26, People |
| Move one install to our own CA | 3 |   |   |   | pki\_effort\_FY26, Other work |
| Stand up a new issuing CA | 80 |   |   |   | pki\_effort\_FY26, Other work |
| Put one box behind the load balancer | 12 |   |   |   | pki\_effort\_FY26, Other work |
| Load our root on an OEM panel | 6 |   |   |   | pki\_effort\_FY26, Other work |
| Partner calls, hours per partner per change | 1.5 |   |   |   | pki\_effort\_FY26, B2B gateway comment. B2B Integration’s time |
| Platform | Hand renewal, hours per install | Automation: setup hours | Automation: hours per install | Automatic renewal ready by | Comment |
| BIG-IP | 2 | 90 | 1 | 2026-07-01 | Each node counts |
| IIS | 3 | 110 | 1.5 | 2026-05-29 | Works for internal names too |
| Linux web | 1.5 | 30 | 0.5 | 2026-04-27 | First, because it is cheapest |
| Java app server | 5 | 160 | 4 | 2026-11-02 | Not funded this year. Date only matters if you set a line to AUTO |
| Store controller | 2 | 140 | 1 | 2026-11-02 | Cheaper to move to our own CA. Date as above |
| Appliance (file upload) | 4 |   |   |   | No automation |
| Plant HMI / gateway | 8 |   |   |   | No automation |
| B2B gateway | 3 |   |   |   | No automation |
| Cloud managed | 0 | 0 | 0 | 2026-03-27 | Already automatic |
| Treatment | Days between hand renewals after the move |   |   |   | What it means |
| AUTO | 0 |   |   |   | Automatic renewal on the public certificate |
| OWN | 368 |   |   |   | Move to our own CA this year, then renew by hand once a year |
| OWN LATER | 368 |   |   |   | One more hand renewal, then move to our own CA after mid-March 2027 |
| PARTNER OWN | 368 |   |   |   | Client certificate for a partner connection, moving to our own CA |

… (the rest is in the original file)

## STD-014\_v3.0\_Council\_cover\_note.docx

[Open the file](output/STD-014_v3.0_Council_cover_note.docx) · Word document, 39 KB

#### STD-014 v3.0, encryption standard: cover note

**To:** Standards Council **From:** Pamela Stallworth, Director, Security Engineering **For:** April 9, 2026 Internal, privileged

##### Cannot wait for April 9 (GOV-003 4.3 lets the Director start these now)

| **Last day**      | **What**                                                                                                                                        | **Who**         |
|-------------------|-------------------------------------------------------------------------------------------------------------------------------------------------|-----------------|
| **Fri, March 27** | Register our certificate chain with Piedmont Crescent Bank. If we miss the 90-day notice, the bank can suspend payments on June 25              | B2B, PKI        |
| **Fri, March 27** | Stop destroying old encryption keys. Two due to go April 30 and June 30 open records on legal hold                                              | Database        |
| **Mon, March 30** | Patch the military enclave’s VPN gateway and check it for a break-in. Attackers are using the flaw; the fix came out February 24                | Gov’t Contracts |
| **Mon, March 30** | Start our new certificate authority (six weeks). Fourteen plant boxes must move to it in the June and July shutdowns                            | PKI             |
| **Fri, April 3**  | Stop sending controlled government data (CUI) to Stoneline under 3DES. Take it off the Stokesdale test lab link by April 17. DFARS forbids both | B2B, Plants     |
| **Fri, April 3**  | VP of Operations signs one stop at each of four plants, April 17 to May 8. Seven certificates expire before summer shutdown                     | Plants          |
| **Mon, April 6**  | Register our chain with Tidewater for card settlement, 60 days before June 5                                                                    | B2B, PKI        |
| **Mon, April 27** | Order Halvorsen’s last public client certificate; our provider stops April 30. Legal opens the contract amendment now                           | B2B, Legal      |

Also: 45 public certificates expire by April 30, the first on March 30. The 2024 ERP backups can no longer be read, because their key was destroyed January 15. They were due to be kept seven years, so Legal and Finance need to know. And 41 keys and passwords sit in plain text in our source code; they are replaced by April 30.

##### What changes, and who it lands on

- **Certificates (PKI, B2B Integration, Plants).** Our own authority serves devices we manage; anything else uses a public one. Public certificates now last 200 days, then 100 from March 2027 and 47 from March 2029. Renewing by hand would take 3,755 hours in the year from March 2027, and we have 1,150. The plan needs 612. Getting there uses 791 of this year’s 820 project hours.

- **Keys (Database).** A key is kept as long as the data it opens, and Legal clears every destruction.

- **Government work (Gov’t Contracts).** Only currently validated FIPS modules. Three we rely on lapse September 21, seven weeks before the CMMC assessment.

- **Card data (Retail).** Disk encryption and a plain hash no longer count. Both systems are fixed by August 14; the assessor comes September 14.

##### Asked for and turned down

| **Who**             | **Asked for**                                                      | **Answer**                                                                                                                                                     |
|---------------------|--------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Larry Salazar**   | Plants left out                                                    | No. Plants get 825-day certificates changed at shutdowns, after this spring’s four stops                                                                       |
| **Anna Crawford**   | All internal names on our own authority; a flat 30 days; a scanner | No. 23 internal installs serve phones, guests, contractors or panels without our root. 30 days works only until March 2027. No hours for the scanner this year |
| **Layla Porter**    | FIPS everywhere; validated builds never change                     | No. FIPS for CUI only. Critical fixes go in within 7 days, with the gap written up                                                                             |
| **Diane Stone**     | Disk encryption and the loyalty hash accepted                      | No. The 412 card terminals do keep 3DES until 2028                                                                                                             |
| **Martha Espinoza** | One certificate for everything                                     | No. One more round of partner calls this summer, then none for AS2 partners until 2029                                                                         |
| **Diana Fields**    | No exceptions; effective the day it passes                         | Not under GOV-003 4.1 and 4.2. None are in force on day one, and every line can be tested                                                                      |
| **Luz Moreno**      | Keys destroyed at 12 months                                        | No. But the 2,900 old tapes do not need re-encrypting                                                                                                          |

##### Decisions we need

1.  Approve v3.0 from May 1, 2026, with its dated list of systems that miss it. We recommend yes.

2.  Accept two old technologies until December 31, 2028: 3DES for PINs in card terminals, and TLS 1.0 on 112 looms kept behind firewalls. They are written in because an exception cannot run that long.

3.  Fund the Union loom firewall install for the July 4 shutdown. The firewall is there; we have no price for the work.

4.  Set aside 394 more project hours: 66 in 2027 and 328 by March 1, 2029. Without them hand renewals reach 1,916 hours in 2029.
