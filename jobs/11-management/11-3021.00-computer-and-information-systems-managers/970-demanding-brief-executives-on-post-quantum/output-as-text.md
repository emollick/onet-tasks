# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TW-2026-08\_post-quantum\_briefing.docx

[Open the file](output/TW-2026-08_post-quantum_briefing.docx) · Word document, 43 KB

Technology Committee, Thursday, September 10, 2026. Ticket TW-2026-08. From: Infrastructure and Platforms. Replaces watch note TW-2024-02.

No quantum computer can read our traffic today. But someone can record it now, keep it, and open it once a large enough machine exists. **We have 63 connections that carry data outside our buildings, and 41 of them could be opened that way.** They carry about 1.47 million patient records a month. Of these, 78,830 are genetic or DNA records, which stay sensitive for life.

The two jobs pencilled in for this fall would not help. One changes nothing, and the other would expose about 240,000 more records a month. **We recommend a different plan for the same 28 days. It halves the records exposed and cuts the genetic ones by 86%, to 11,310 a month.**

Two dates fall before the December 10 meeting, so the committee needs to act now. After **September 21**, an encryption certificate that a \$3.1 million-a-year agreement depends on stops counting. On **September 30**, the design of 640 new office gateways is fixed for their 12-year life.

#### 1. What has changed since February 2024

The replacement methods are now final standards, and products have them. The estimated size of machine needed has fallen about twentyfold. The U.S. standards body, NIST, has proposed end dates for today's methods. Some advice in our 2024 note has been overtaken, and some was wrong for us.

| **The 2024 note said**                                                                | **Where that stands now**                                                                                        |
|---------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------|
| The standards are drafts, so wait                                                     | **Overtaken.** NIST published final standards in August 2024.                                                    |
| Breaking today's encryption needs 20 million qubits (the units of a quantum computer) | **Overtaken.** A May 2025 estimate is under 1 million. No machine is close to that yet.                          |
| NIST has set no end date                                                              | **Overtaken.** Its draft plan phases out RSA-2048 after 2030 and all of today's public-key methods after 2035.   |
| Our web-order pilot works and stays on                                                | **Overtaken.** It used a draft that browsers have dropped. It now protects no one.                               |
| Public certificates last 398 days                                                     | **Overtaken.** 200 days now, 100 from March 2027, 47 from March 2029. We renew 44 by hand.                       |
| Modern web encryption (TLS 1.3, forward secrecy) cannot be opened later               | **Wrong.** A quantum computer breaks the step that sets each session's key. Both features leave that step open.  |
| Our oldest partner tunnels (IKEv1) are most at risk; move them to certificates        | **Wrong for 7 of the 11.** Strong shared keys protect those seven today, and certificates would take that away.  |
| Replace AES-128 with AES-256 first                                                    | **Wrong.** AES-128 is sound against this threat.                                                                 |
| The longer we keep a record, the higher its priority                                  | **Wrong for genetics.** We keep sequence files for 2 years. They describe a person and their relatives for life. |
| The Stonevault archive needs no action                                                | **Wrong.** Each file travels with its own key, sealed by a method a quantum computer breaks.                     |
| Digital signatures can wait, and field equipment is out of scope                      | **Wrong** for equipment with a key burned into the chip, such as the new gateways.                               |

Two points still stand. No such machine exists, and traffic recorded now is still the main worry.

#### 2. Where we are exposed

We count a connection as exposed if someone who records it today, outside our buildings, could read it once a large quantum computer exists. We judged each one by what it was actually using in July, not by what the register or a vendor says.

| **Position**                 | **Connections exposed** | **Patient records a month** | **Genetic or DNA** |
|------------------------------|-------------------------|-----------------------------|--------------------|
| Today                        | 41 of 63                | 1,467,740                   | 78,830             |
| After the two pencilled jobs | 50 of 63                | 1,707,360                   | 90,090             |
| After the work we propose    | 24 of 63                | 737,320                     | 11,310             |

A record that crosses two connections counts twice, so use these figures to compare positions, not to count patients. Four of the 41 connections carry no patient records.

**The genetic and DNA records matter most.** They identify a person and their relatives for life, and they cannot be changed after a leak. They leave us by five routes:

| **Genetic and DNA records a month**                                        | **Exposed today** | **After our plan** |
|----------------------------------------------------------------------------|-------------------|--------------------|
| Sequence files on the Plano lab line, then to the archive (14,260 on each) | 28,520            | 0                  |
| Private tunnels to hospitals, clinics and a court services vendor          | 20,700            | 5,750              |
| Provider and patient portals, and variant file downloads                   | 12,770            | 0                  |
| GeneLink, to three hospital genetics programs                              | 11,280            | 0                  |
| Send-outs to Halden, the university biobank and the newborn program        | 5,560             | 5,560              |
| **Total**                                                                  | **78,830**        | **11,310**         |

Pathology and clinical documents sent to the archive come next (240,310 a month). After them come claims (288,270), where the clearinghouse link is the weakest we have: one broken key would open everything recorded under it.

**Several vendor letters do not hold for us.** Northlight, Stonevault and Ridgeline each say we need to do nothing. Northlight protects the first half of each portal visit, but our own equipment leaves the second half exposed. Stonevault's file encryption is strong, but the key travels with the file. Ridgeline's certificate is about to lapse. QuantaLane calls the Richardson recovery line our largest risk; that line is not exposed at all.

#### 3. What to do with the 28 days

**Drop the certificate re-issue (11.5 days).** Certificates prove who we are. Replacing them closes no exposure.

**Put off the tunnel move (16.5 days) and change it.** As designed, it would expose 239,620 more records a month, 11,260 of them genetic. The audit finding behind it is not due until March 31, 2027. We would do it in the first quarter, adding a post-quantum key in the same change.

In their place we propose the work below. Our web addresses sit behind two separate sets of front-door equipment, called pair A and pair B. Records are per month.

| **Work we propose**                                                        | **Days** | **When**                | **What it does**                                                          |
|----------------------------------------------------------------------------|----------|-------------------------|---------------------------------------------------------------------------|
| Upgrade pair B                                                             | 6.0      | Sep 19-20               | Keeps us within the Caddo Prairie agreement. Closes no exposure.          |
| Upgrade pair A                                                             | 7.0      | Sep 26-27               | Protects both portals, web orders and variant downloads: 318,810 records. |
| Change the keys on the Plano line                                          | 1.0      | Oct 4                   | Protects 14,260 raw sequence records.                                     |
| Change how archive files are sealed                                        | 4.0      | By Oct 9                | Protects 254,570 new records.                                             |
| Delete expired sequence files                                              | 0.5      | Oct 16                  | Removes about 2.7 million files kept past 2 years.                        |
| Write the tunnel key procedure, then add post-quantum keys to five tunnels | 8.0      | Oct 17-18, Oct 31-Nov 1 | Protects 131,500 records, 14,950 of them genetic or DNA.                  |
| Move GeneLink from pair B to pair A                                        | 1.5      | Oct 24-25               | Protects 11,280 inherited-condition reports.                              |
| **Total**                                                                  | **28.0** |                         | **Protects 730,420 records, 67,520 of them genetic or DNA**               |

The plan has no spare days. It puts 13 of the 28 into the first two weeks, and Laura Weber has yet to confirm she has the people. If not, pair A moves to November 7-8. The five tunnel partners have not been asked yet. If three or more cannot commit by October 9, we will upgrade our older file transfer server instead (3 days, 40,360 records a month).

##### What will still be exposed afterward

- **24 connections and 737,320 records a month.** More than half are claims to the clearinghouse (205,700) and results to 14 record-system vendors and clinic groups (182,340). Both wait on the other side to upgrade. We will write to them now.

- **11,310 genetic records a month.** Of these, 6,790 wait on Halden, Palo Duro and the newborn program. The other 4,520 (prenatal results to Mill Race, biobank files) we can fix in 2027.

- **Both Caddo Prairie links** (40,040 a month), and office gateway results (74,160) until the new units go in from March to July 2027.

- **Portal users on old browsers,** about 6.6% of visits by Northlight's count. These are on top of the figures above.

- **Whatever has already been recorded,** and about 21.5 million older archive files at Stonevault. Re-sealing those files would take about 54 days.

#### 4. Decisions needed on September 10

| **Decision**                                                            | **We recommend**                                                                                                                                                                                                                                                                                                                                                                  | **Needed by**                                |
|-------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------|
| **1. Replace the two pencilled jobs with the plan above**               | Yes. Pair B must be upgraded in the September 19-20 window. The Caddo Prairie agreement requires encryption with an active federal (FIPS) certificate. Pair B's is an older type, which NIST retires after September 21. We would then have 30 days to comply, and our next window, October 24-25, is two days too late. The District could end the agreement on 10 days' notice. | **Sep 10.** Work starts Sep 14               |
| **2. Order the GX4-BT2 gateway, not the GX4-STD**                       | Yes. It costs \$26,240 more (\$41 a unit), \$417,920 in total. The standard unit checks its software against one burned-in key that a quantum computer could forge, and it can never be changed. BT2 adds a second, safe one. It arrives February 24, 12 days before the first installs.                                                                                          | **Sep 10.** Corvane needs the code by Sep 30 |
| **3. Accept that pair A will run software not yet federally validated** | Yes. The validated release has no post-quantum protection. Only the Caddo Prairie agreement requires validation, and its traffic does not use pair A. Legal should confirm that this does not affect our breach-reporting position.                                                                                                                                               | **Sep 10.** Upgrade is Sep 26-27             |
| **4. Agree to delete the expired sequence files**                       | Yes. Our retention schedule already requires it, but deletion cannot be undone. The lab director's team and Legal should sign first.                                                                                                                                                                                                                                              | Sign-off by **Oct 9**                        |

**No decision needed:** we will decline QuantaLane's \$186,000 trial. It would protect a line that is not exposed, and we know of no HIPAA rule of the kind its letter cites.

**Coming on December 10:** a request for about 45 days in 2027. It covers the tunnel move for the audit (21.5 days), certificate automation (12), and moving the gateway address to pair A before March 8.

#### 5. What we will watch, and what would change our course

| **We are watching**               | **If this happens**                                                                      | **We would**                                                                      |
|-----------------------------------|------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------|
| NIST's list of validated products | The post-quantum release for pair B, or for our tunnel hub, is validated                 | Upgrade it, and start closing the Caddo Prairie links                             |
| NIST's September 21 date          | NIST extends it                                                                          | Do pair A first. Pair B loses its urgency                                         |
| Estimates and machines            | A credible estimate puts a working machine before 2030, or NIST brings its dates forward | Ask for more days at once, and set partners a deadline                            |
| Partners' software                | The clearinghouse or record-system vendors are ready                                     | Move that address to pair A (1.5 days each)                                       |
| The new methods                   | A serious flaw is found in ML-KEM, the main new standard                                 | Fall back on the old method, which runs alongside it, and switch to NIST's backup |

The workbook lists every connection, the plan, each vendor's claims and the published sources behind this paper. The status of each vendor's certificate is the vendor's own statement.

## TW-2026-08\_post-quantum\_workbook.xlsx

[Open the file](output/TW-2026-08_post-quantum_workbook.xlsx) · Excel workbook, 49 KB

**Sheet: Summary**

| Post-quantum exposure: results |   |   |   |   |
|---|---|---|---|---|
| Ticket TW-2026-08. Supports the Technology Committee briefing for September 10, 2026. Figures on this sheet are formulas on the other sheets. |   |   |   |   |
| The three positions |   |   |   |   |
| Measure | Today | After the two pencilled jobs | After the proposed work | Change, today to proposed |
| Connections exposed | 41 | 50 | 24 | -17 |
| of which carry patient records | 37 | 46 | 21 | -16 |
| Patient records a month exposed | 1467740 | 1707360 | 737320 | -730420 |
| of which genetic or DNA records | 78830 | 90090 | 11310 | -67520 |
| Share of patient records leaving our buildings that is exposed | 0.6373 | 0.7414 | 0.3202 |   |
| Connections in the register | 67 |   |   |   |
| of which leave our buildings | 63 |   |   |   |
| Patient records a month leaving our buildings | 2302980 |   |   |   |
| Patient records a month exposed, by record class |   |   |   |   |
| Record class | Today | After the two pencilled jobs | After the proposed work | Change, today to proposed |
| RC-03 Molecular and inherited-condition reports (genetic or DNA) | 42490 | 53750 | 9400 | -33090 |
| RC-04 Sequence and variant files (genetic or DNA) | 35050 | 35050 | 1910 | -33140 |
| RC-05 Relationship test reports (genetic or DNA) | 1290 | 1290 | 0 | -1290 |
| RC-15 Genetic counseling consent and intake (genetic or DNA) | 0 | 0 | 0 | 0 |
| RC-02 Pathology and cytology reports | 242250 | 257490 | 1940 | -240310 |
| RC-08 Claims and remittance | 288270 | 288270 | 288270 | 0 |
| RC-01 Routine clinical results | 733830 | 946950 | 372590 | -361240 |
| RC-09 Test orders | 61350 | 61350 | 0 | -61350 |
| RC-07 Reportable disease submissions | 40040 | 40040 | 40040 | 0 |
| RC-06 Workplace toxicology results | 23170 | 23170 | 23170 | 0 |
| Total | 1467740 | 1707360 | 737320 | -730420 |
| How to read these figures |   |   |   |   |
| Exposed means: someone who records the connection today, outside our buildings, could read it once a large quantum computer exists. All layers have to fail. A connection counts as exposed if any leg of it outside our buildings fails. |   |   |   |   |
| Records are the register's April to June 2026 monthly average. A record that travels over two connections counts twice. For example, the same 14,260 sequence records a month cross the Plano line and then go to the archive. Use the figures to compare positions, not as a count of patients. |   |   |   |   |
| A connection is marked by what its normal sessions use. Some users of a "No" connection still connect with old software. Northlight reports 6.6% of portal visits in June did. If that share holds evenly across the portals and consent forms, about 16,800 records a month (6.6% of 254,700) stay … |   |   |   |   |
| Nothing here recalls traffic that has already been recorded. The work protects what is sent after each change. |   |   |   |   |
| The proposed position assumes no partner upgrades anything on its own. It does assume the five tunnel partners load the key we send them. |   |   |   |   |

**Sheet: Connections**

| Every connection in the register, marked exposed or not |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Register export of July 31, 2026. All 67 connections. Filter on columns J, L and N. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Flow ID | Connection | Other party | Record class | What the records are | Patient records / month | Genetic or DNA record? | Route | Carried on | Exposed today? | Why | Exposed after the two pencilled jobs? | Why | Exposed after the proposed work? | What closes it, or what is still needed | Evidence |
| DF-001 | Provider portal - routine results | Ordering clinicians | RC-01 | Routine clinical results | 148210 | No | Internet | Internet via Northlight | Yes | Browser to Northlight is post-quantum. The second leg, Northlight to our origin-connect address, crosses the Internet with ordinary (TLS 1.2, secp256r1) key exchange, which a quantum computer breaks. | Yes | No change. W-01 replaces the certificate, not the key exchange. | No | Closed by W-07. Northlight already offers post-quantum key exchange on every fetch; pair A will accept it. | Scan 0017; Northlight export; Scan 0081; Client sample |
| DF-002 | Provider portal - molecular and inherited reports | Ordering clinicians | RC-03 | Molecular and inherited-condition reports | 5240 | Yes | Internet | Internet via Northlight | Yes | Same two legs as DF-001. The second leg, Northlight to origin-connect, crosses the Internet with ordinary (TLS 1.2, secp256r1) key exchange, which a quantum computer breaks. | Yes | No change. W-01 replaces the certificate, not the key exchange. | No | Closed by W-07. Northlight already offers post-quantum key exchange on every fetch; pair A will accept it. | Scan 0017; Northlight export; Scan 0081; Client sample |
| DF-003 | Patient portal - routine results | Patients | RC-01 | Routine clinical results | 96480 | No | Internet | Internet via Northlight | Yes | Browser to Northlight is post-quantum. The second leg, Northlight to our origin-myresults address, crosses the Internet with ordinary (TLS 1.2, secp256r1) key exchange, which a quantum computer breaks. | Yes | No change. W-01 replaces the certificate, not the key exchange. | No | Closed by W-07. Northlight already offers post-quantum key exchange on every fetch; pair A will accept it. | Scan 0087; Northlight export; Scan 0022; Client sample |
| DF-004 | Patient portal - molecular and inherited reports | Patients | RC-03 | Molecular and inherited-condition reports | 2910 | Yes | Internet | Internet via Northlight | Yes | Same two legs as DF-003. The second leg, Northlight to origin-myresults, crosses the Internet with ordinary (TLS 1.2, secp256r1) key exchange, which a quantum computer breaks. | Yes | No change. W-01 replaces the certificate, not the key exchange. | No | Closed by W-07. Northlight already offers post-quantum key exchange on every fetch; pair A will accept it. | Scan 0087; Northlight export; Scan 0022; Client sample |
| DF-005 | Test directory and reference intervals | Public | RC-13 | Test directory | 0 | No | Internet | Internet via Northlight | Yes | Second leg, Northlight to origin-catalog, uses ordinary key exchange. The content is public, so nothing is lost if it is read. | Yes | No change. W-01 replaces the certificate, not the key exchange. | No | Closed by W-07. Northlight already offers post-quantum key exchange on every fetch; pair A will accept it. | Scan 0035; Northlight export; Scan 0018; Client sample |
| DF-006 | Genetic counseling consent and intake forms | Patients | RC-15 | Genetic counseling consent and intake | 1860 | Yes | Internet | Internet via Northlight | No | Both legs are post-quantum: browser to Northlight, and Northlight to us through the private connector (X25519MLKEM768). The last hop is inside our data center. | No | No change. Neither job touches it. | No | No change needed. | Scan 0105; Northlight export |
| DF-007 | Web order entry | Physician offices | RC-09 | Test orders | 61350 | No | Internet | Internet | Yes | The 2023 pilot no longer protects anyone. Our end offers only the withdrawn draft (X25519Kyber768Draft00); browsers now offer its final form (X25519MLKEM768), so sessions fall back to X25519. | Yes | No change. Neither job touches it. | No | Closed by W-07. 99.7% of sampled sessions already offer it. Kiosk PCs at two sites (141 of 41,208 sessions) do not. | Scan 0107; Client sample |
| DF-008 | Variant file and report download | Genetics clinics, academic centers | RC-04 | Sequence and variant files | 4620 | Yes | Internet | Internet | Yes | Ordinary key exchange (secp384r1). CertSight graded this A. | Yes | No change. Neither job touches it. | No | Closed by W-07. 1,171 of 1,174 sampled sessions already offer it. | Scan 0029; Client sample |
| DF-009 | GeneLink partner API | Three hospital genetics programs | RC-03 | Molecular and inherited-condition reports | 11280 | Yes | Internet | Internet | Yes | Ordinary key exchange (X25519). CertSight graded this A. All three partners already offer post-quantum key exchange; our end does not. | Yes | No change. Neither job touches it. | No | Closed by W-08, moving the address from pair B to the upgraded pair A. | Scan 0049; Client sample |
| DF-010 | FHIR results API | 14 EHR vendors and clinic groups | RC-01 | Routine clinical results | 182340 | No | Internet | Internet | Yes | Ordinary key exchange (secp256r1). None of the client systems offers post-quantum key exchange (0 of 52,640 sessions). | Yes | No change. W-01 replaces the certificate, not the key exchange. | Yes | Still exposed. The 14 EHR vendors and clinic groups must upgrade first. Then move the address to pair A (1.5 days). | Scan 0103; Client sample |
| DF-011 | Electronic lab reporting interface | Caddo Prairie Public Health District | RC-07 | Reportable disease submissions | 21430 | No | Internet | Internet | Yes | Ordinary key exchange (secp384r1). The District server does not offer post-quantum key exchange (0 of 6,120 sessions). | Yes | No change. Neither job touches it. | Yes | Still exposed. District agreement 9.3 needs a validated module, and no validated Ridgeline release has post-quantum key exchange. Closes when 17.5 is validated and the District's server supports it. | Scan 0108; Client sample |
| DF-012 | Point-of-care results from physician offices | 640 offices, GX-2 gateways | RC-01 | Routine clinical results | 74160 | No | Internet | Internet (cellular and office lines) | Yes | Ordinary key exchange (secp256r1). GX-2 gateways do not offer anything else (0 of 88,210 sessions). | Yes | No change. W-01 replaces the certificate, not the key exchange. | Yes | Still exposed until each GX-2 is replaced by a GX-4 (March to July 2027). Address must move to pair A before March 8, 2027 (1.5 days), or the GX-4 gateways gain nothing. | Scan 0031; Client sample |
| DF-013 | Claims and remittance | Claims clearinghouse | RC-08 | Claims and remittance | 205700 | No | Internet | Internet | Yes | No forward secrecy: session keys are sent under the RSA-2048 certificate key. Breaking that one key opens every session recorded under it. The weakest connection we have. | Yes | No change. RSA-4096 falls to a quantum computer as RSA-2048 does, and the session keys would still be sent under it. | Yes | Still exposed. The clearinghouse must upgrade first. Ask now for forward secrecy as a first step. | Scan 0111; Client sample |
| DF-014 | Payroll and HR | HR service provider | RC-14 | Personnel and payroll | 0 | No | Internet | Internet | No | Post-quantum key exchange (X25519MLKEM768). AES-128 is sound. Carries no patient records but does carry Social Security and bank details. | No | No change. Neither job touches it. | No | No change needed. | Scan 0096 |
| DF-015 | Cancer registry submissions | State registry portal | RC-02 | Pathology and cytology reports | 1940 | No | Internet | Internet | Yes | Ordinary key exchange (X25519) on the registry's server. CertSight graded this A. | Yes | No change. Neither job touches it. | Yes | Still exposed. Only the registry can change its server. Letter to send. | Scan 0007 |
| DF-016 | Video genetic counseling | Video visit provider | RC-15 | Genetic counseling consent and intake | 640 | Yes | Internet | Internet | No | Post-quantum key exchange measured on the HTTPS side. The video stream itself (DTLS) was not scanned; ask the provider. If it is not post-quantum, add 640 records a month. | No | No change. Neither job touches it. | No | No work for us. Ask the provider to confirm the video stream. | Scan 0098 |
| DF-017 | Esoteric genetic send-outs | Halden Genomics (reference lab) | RC-03 | Molecular and inherited-condition reports | 2130 | Yes | Internet | Internet | Yes | Ordinary key exchange (TLS 1.2, secp256r1) on Halden's server. | Yes | No change. Neither job touches it. | Yes | Still exposed. Only Halden can change its server. Letter to send; genetic records, so press it. | Scan 0061 |
| DF-018 | Secure email of results | Small practices | RC-01 | Routine clinical results | 3320 | No | Internet | Internet | Yes | Both layers fail. The mail link uses X25519, and the message is sealed to an RSA-2048 key. Encrypting twice does not help when a quantum computer breaks both. | Yes | No change. Neither job touches it. | Yes | Still exposed. Depends on the relay and on recipients' keys. Steer practices to the provider portal. | Scan 0036 |
| DF-019 | Courier route and pickup times | Courier contractor | RC-10 | Courier and route records | 0 | No | Internet | Internet | Yes | Ordinary key exchange (X25519). No patient records. | Yes | No change. Neither job touches it. | Yes | Still exposed, no patient records. No action planned. | Scan 0034 |
| DF-020 | Instrument QC peer group data | QC peer group program | RC-11 | Quality control | 0 | No | Internet | Internet | Yes | Ordinary key exchange (secp256r1). No patient records. | Yes | No change. Neither job touches it. | Yes | Still exposed, no patient records. No action planned. | Scan 0091 |
| DF-021 | Payer claim files | Two commercial payers | RC-08 | Claims and remittance | 38450 | No | Internet | Internet | Yes | Both layers fail. sftp1 offers only ordinary key exchange (curve25519), and the PGP layer is sealed with RSA-4096. | Yes | No change. Neither job touches it. | Yes | Still exposed. W-13 (3.0 days) would close it; first in reserve. Both payers' software is ready. | SFTP log, July; Scan 0015 |
| DF-022 | Biobank consented participant files | University biobank | RC-04 | Sequence and variant files | 1910 | Yes | Internet | Internet | Yes | sftp1 offers only ordinary key exchange (curve25519), although this partner's software (OpenSSH 9.6) could do better. | Yes | No change. Neither job touches it. | Yes | Still exposed. W-13 (3.0 days) would close it; first in reserve. The partner's software is ready. | SFTP log, July; Scan 0015 |
| DF-023 | Employer toxicology result files | Third-party administrators | RC-06 | Workplace toxicology results | 8240 | No | Internet | Internet | Yes | sftp1 offers only ordinary key exchange, and this partner's software (OpenSSH 7.4) could not use anything else. | Yes | No change. Neither job touches it. | Yes | Still exposed, even after W-13. The administrator must replace its old software (OpenSSH 7.4). | SFTP log, July; Scan 0015 |
| DF-024 | Clinic group result batches | Cross Timbers Medical Group | RC-01 | Routine clinical results | 26180 | No | Internet | Internet | No | All 62 July sessions used post-quantum key exchange (sntrup761x25519). | No | No change. Neither job touches it. | No | No change needed. | SFTP log, July; Scan 0124 |
| DF-025 | Carrier screening result files | Fertility clinic group | RC-03 | Molecular and inherited-condition reports | 2740 | Yes | Internet | Internet | No | All 27 July sessions used post-quantum key exchange (sntrup761x25519). | No | No change. Neither job touches it. | No | No change needed. | SFTP log, July; Scan 0124 |
| DF-026 | Newborn follow-up genetic files | Regional follow-up program | RC-03 | Molecular and inherited-condition reports | 1520 | Yes | Internet | Internet | Yes | sftp2 supports post-quantum key exchange but this partner's software (OpenSSH 8.0) does not. All 13 July sessions used curve25519. Moving it to sftp2 did not protect it. | Yes | No change. Neither job touches it. | Yes | Still exposed. The partner must upgrade its SFTP software to OpenSSH 9.0 or later. No work for us. Letter to send; genetic records, so press it. | SFTP log, July; Scan 0124 |
| DF-027 | Health plan quality files | Health plan | RC-01 | Routine clinical results | 11630 | No | Internet | Internet | No | All 31 July sessions used post-quantum key exchange (sntrup761x25519). | No | No change. Neither job touches it. | No | No change needed. | SFTP log, July; Scan 0124 |
| DF-028 | HL7 results - routine | Elm Fork Regional Health | RC-01 | Routine clinical results | 88120 | No | Partner VPN | T-01 | No | The tunnel is on IKEv1 with a random 256-bit shared key. On IKEv1 that key is mixed into the encryption keys, so a quantum computer cannot work them out. | Yes | Newly exposed. W-02 replaces the strong shared key with certificates, so the encryption keys then rest on ordinary key exchange alone. | No | Stays protected. W-02 is put off and will only be done together with a PPK. | Tunnel export T-01 |
| DF-029 | HL7 results - molecular | Elm Fork Regional Health | RC-03 | Molecular and inherited-condition reports | 3920 | Yes | Partner VPN | T-01 | No | The tunnel is on IKEv1 with a random 256-bit shared key. On IKEv1 that key is mixed into the encryption keys, so a quantum computer cannot work them out. | Yes | Newly exposed. W-02 replaces the strong shared key with certificates, so the encryption keys then rest on ordinary key exchange alone. | No | Stays protected. W-02 is put off and will only be done together with a PPK. | Tunnel export T-01 |
| DF-030 | HL7 results - routine | Pecan Creek Health | RC-01 | Routine clinical results | 41260 | No | Partner VPN | T-02 | No | The tunnel is on IKEv1 with a random 256-bit shared key. On IKEv1 that key is mixed into the encryption keys, so a quantum computer cannot work them out. The TLS inside it is ordinary and would not protect on its own. | Yes | Newly exposed. W-02 replaces the strong shared key with certificates, so the encryption keys then rest on ordinary key exchange alone. The TLS inside is ordinary and does not save it. | No | Stays protected. W-02 is put off and will only be done together with a PPK. | Scan 0138; Tunnel export T-02 |
| DF-031 | HL7 results - routine | Red Bluff Community Hospital | RC-01 | Routine clinical results | 36540 | No | Partner VPN | T-03 | No | The tunnel is on IKEv1 with a random 256-bit shared key. On IKEv1 that key is mixed into the encryption keys, so a quantum computer cannot work them out. | Yes | Newly exposed. W-02 replaces the strong shared key with certificates, so the encryption keys then rest on ordinary key exchange alone. | No | Stays protected. W-02 is put off and will only be done together with a PPK. | Tunnel export T-03 |
| DF-032 | HL7 results - hereditary cancer panels | Red Bluff Community Hospital | RC-03 | Molecular and inherited-condition reports | 1730 | Yes | Partner VPN | T-03 | No | The tunnel is on IKEv1 with a random 256-bit shared key. On IKEv1 that key is mixed into the encryption keys, so a quantum computer cannot work them out. | Yes | Newly exposed. W-02 replaces the strong shared key with certificates, so the encryption keys then rest on ordinary key exchange alone. | No | Stays protected. W-02 is put off and will only be done together with a PPK. | Tunnel export T-03 |
| DF-033 | Pediatric exome and panel results | Bluestem Children's Hospital | RC-03 | Molecular and inherited-condition reports | 5610 | Yes | Partner VPN | T-04 | No | The tunnel is on IKEv1 with a random 256-bit shared key. On IKEv1 that key is mixed into the encryption keys, so a quantum computer cannot work them out. | Yes | Newly exposed. W-02 replaces the strong shared key with certificates, so the encryption keys then rest on ordinary key exchange alone. | No | Stays protected. W-02 is put off and will only be done together with a PPK. | Tunnel export T-04 |
| DF-034 | HL7 results - routine | Llano Gap Hospital District | RC-01 | Routine clinical results | 27330 | No | Partner VPN | T-05 | No | The tunnel is on IKEv1 with a random 256-bit shared key. On IKEv1 that key is mixed into the encryption keys, so a quantum computer cannot work them out. | Yes | Newly exposed. W-02 replaces the strong shared key with certificates, so the encryption keys then rest on ordinary key exchange alone. | No | Stays protected. W-02 is put off and will only be done together with a PPK. | Tunnel export T-05 |
| DF-035 | HL7 results - routine | Sabine Ridge Clinics | RC-01 | Routine clinical results | 19870 | No | Partner VPN | T-06 | No | The tunnel is on IKEv1 with a random 256-bit shared key. On IKEv1 that key is mixed into the encryption keys, so a quantum computer cannot work them out. | Yes | Newly exposed. W-02 replaces the strong shared key with certificates, so the encryption keys then rest on ordinary key exchange alone. | No | Stays protected. W-02 is put off and will only be done together with a PPK. | Tunnel export T-06 |
| DF-036 | Pathology reports | Caprock Surgical Partners | RC-02 | Pathology and cytology reports | 15240 | No | Partner VPN | T-07 | No | The tunnel is on IKEv1 with a random 256-bit shared key. On IKEv1 that key is mixed into the encryption keys, so a quantum computer cannot work them out. AES-128 is not a weakness here. | Yes | Newly exposed. W-02 replaces the strong shared key with certificates, so the encryption keys then rest on ordinary key exchange alone. | No | Stays protected. W-02 is put off and will only be done together with a PPK. | Tunnel export T-07 |
| DF-037 | HL7 results - routine | Mill Race Family Health | RC-01 | Routine clinical results | 23410 | No | Partner VPN | T-08 | Yes | IKEv1 mixes the shared key into the encryption keys, but this one was typed in at install and is only 9 characters, short enough to guess once the key exchange is broken. | Yes | Still exposed. W-02 removes the short key but puts ordinary key exchange with certificates in its place. | Yes | Still exposed until it moves to IKEv2 with a PPK (2.0 days) in January to March 2027. | Tunnel export T-08 |
| DF-038 | Prenatal screening results | Mill Race Family Health | RC-03 | Molecular and inherited-condition reports | 2610 | Yes | Partner VPN | T-08 | Yes | IKEv1 mixes the shared key into the encryption keys, but this one was typed in at install and is only 9 characters, short enough to guess once the key exchange is broken. | Yes | Still exposed. W-02 removes the short key but puts ordinary key exchange with certificates in its place. | Yes | Still exposed until it moves to IKEv2 with a PPK (2.0 days) in January to March 2027. | Tunnel export T-08 |
| DF-039 | HL7 results - routine | Tule Draw Medical Center | RC-01 | Routine clinical results | 12690 | No | Partner VPN | T-09 | Yes | IKEv1 mixes the shared key into the encryption keys, but this one was typed in at install and is only 11 characters, short enough to guess once the key exchange is broken. | Yes | Still exposed. W-02 removes the short key but puts ordinary key exchange with certificates in its place. | Yes | Still exposed until it moves to IKEv2 with a PPK (2.0 days) in January to March 2027. | Tunnel export T-09 |
| DF-040 | HL7 results - routine | Lark Hill Rural Clinics | RC-01 | Routine clinical results | 9870 | No | Partner VPN | T-10 | No | The tunnel key is weak (8 characters), but the TLS inside it is post-quantum (X25519MLKEM768), so the contents stay closed. | No | Still protected, only because of the post-quantum TLS inside the tunnel. | No | Stays protected. | Scan 0002; Tunnel export T-10 |
| DF-041 | HL7 orders and results | Bosque Valley Hospital | RC-01 | Routine clinical results | 17620 | No | Partner VPN | T-11 | Yes | IKEv1 with an RSA-2048 certificate. The encryption keys rest on ordinary key exchange. | Yes | Still exposed. IKEv2 with certificates rests on the same kind of key exchange. | Yes | Still exposed until it moves to IKEv2 with a PPK (2.0 days) in January to March 2027. | Tunnel export T-11 |
| DF-042 | HL7 results - routine | Northgate Trinity Health Alliance | RC-01 | Routine clinical results | 64080 | No | Partner VPN | T-12 | Yes | IKEv2 uses the shared key only to prove identity, not to make the encryption keys. Those rest on ordinary key exchange. Being random and 256-bit does not help. | Yes | No change. Neither job touches it. | No | Closed by W-04: PPK, mandatory, on T-12. | Tunnel export T-12 |
| DF-043 | Oncology genomics results | Northgate Trinity Health Alliance | RC-03 | Molecular and inherited-condition reports | 7230 | Yes | Partner VPN | T-12 | Yes | IKEv2 uses the shared key only to prove identity, not to make the encryption keys. Those rest on ordinary key exchange. Being random and 256-bit does not help. | Yes | No change. Neither job touches it. | No | Closed by W-04: PPK, mandatory, on T-12. | Tunnel export T-12 |
| DF-044 | HL7 results - routine | Meridian Plains Hospitals | RC-01 | Routine clinical results | 52470 | No | Partner VPN | T-13 | Yes | IKEv2 uses the shared key only to prove identity, not to make the encryption keys. Those rest on ordinary key exchange. Being random and 256-bit does not help. | Yes | No change. Neither job touches it. | No | Closed by W-04: PPK, mandatory, on T-13. | Tunnel export T-13 |
| DF-045 | HL7 results - routine | Palo Duro Medical System | RC-01 | Routine clinical results | 30260 | No | Partner VPN | T-14 | Yes | IKEv2 uses the shared key only to prove identity, not to make the encryption keys. Those rest on ordinary key exchange. Being random and 256-bit does not help. | Yes | No change. Neither job touches it. | Yes | Still exposed. Palo Duro's firewall (Harrow VPN 7.0) does not support PPK. Palo Duro must upgrade first. | Tunnel export T-14 |
| DF-046 | Cardiac and hereditary panels | Palo Duro Medical System | RC-03 | Molecular and inherited-condition reports | 3140 | Yes | Partner VPN | T-14 | Yes | IKEv2 uses the shared key only to prove identity, not to make the encryption keys. Those rest on ordinary key exchange. Being random and 256-bit does not help. | Yes | No change. Neither job touches it. | Yes | Still exposed. Palo Duro's firewall (Harrow VPN 7.0) does not support PPK. Palo Duro must upgrade first. | Tunnel export T-14 |
| DF-047 | HL7 results - routine | Brazos Fork Physicians | RC-01 | Routine clinical results | 28790 | No | Partner VPN | T-15 | Yes | IKEv2 uses the shared key only to prove identity, not to make the encryption keys. Those rest on ordinary key exchange. Being random and 256-bit does not help. The TLS inside it is also ordinary (X25519). | Yes | No change. Neither job touches it. | Yes | Still exposed. W-04 on T-15 (1.0 day), after the freeze. | Scan 0013; Tunnel export T-15 |
| DF-048 | Embryo and carrier testing results | Stillwater Fertility Network | RC-03 | Molecular and inherited-condition reports | 4390 | Yes | Partner VPN | T-16 | Yes | IKEv2 uses the shared key only to prove identity, not to make the encryption keys. Those rest on ordinary key exchange. Being random and 256-bit does not help. | Yes | No change. Neither job touches it. | No | Closed by W-04: PPK, mandatory, on T-16. | Tunnel export T-16 |
| DF-049 | Workplace toxicology results | Ironline Occupational Health | RC-06 | Workplace toxicology results | 14930 | No | Partner VPN | T-17 | Yes | IKEv2 uses the shared key only to prove identity, not to make the encryption keys. Those rest on ordinary key exchange. Being random and 256-bit does not help. | Yes | No change. Neither job touches it. | Yes | Still exposed. W-04 on T-17 (1.0 day), after the freeze. | Tunnel export T-17 |
| DF-050 | Relationship test reports | Family court services vendor | RC-05 | Relationship test reports | 1290 | Yes | Partner VPN | T-18 | Yes | IKEv2 with certificates. The encryption keys rest on ordinary key exchange. No post-quantum key (PPK) is loaded. | Yes | No change. Neither job touches it. | No | Closed by W-04: PPK, mandatory, on T-18. | Tunnel export T-18 |
| DF-051 | Nightly case file | Caddo Prairie Public Health District | RC-07 | Reportable disease submissions | 18610 | No | Partner VPN | T-19 | Yes | IKEv2 with certificates. The encryption keys rest on ordinary key exchange. No post-quantum key (PPK) is loaded. | Yes | No change. Neither job touches it. | Yes | Still exposed. W-04 on T-19 (1.0 day), after Palisade confirms in writing that PPK stays inside the validated module's approved mode. | Tunnel export T-19 |
| DF-052 | Outsourced billing | Billing services firm | RC-08 | Claims and remittance | 44120 | No | Partner VPN | T-20 | Yes | IKEv2 with certificates. The encryption keys rest on ordinary key exchange. No post-quantum key (PPK) is loaded. | Yes | No change. Neither job touches it. | Yes | Still exposed. W-04 on T-20 (1.0 day). First substitute if another tunnel slips. | Tunnel export T-20 |
| DF-053 | Instrument vendor remote support | Analyzer manufacturer | RC-12 | Instrument records | 0 | No | Partner VPN | T-21 | Yes | IKEv2 with certificates. The encryption keys rest on ordinary key exchange. No post-quantum key (PPK) is loaded. No patient records. | Yes | No change. Neither job touches it. | Yes | Still exposed, no patient records. The manufacturer's firewall does not support PPK. | Tunnel export T-21 |
| DF-054 | HL7 results - routine | Bluebonnet Crossing Health | RC-01 | Routine clinical results | 33050 | No | Partner VPN | T-22 | No | IKEv2 with a post-quantum pre-shared key (PPK) set to mandatory, and in use in the last session. | No | No change. Neither job touches it. | No | Stays protected. | Tunnel export T-22 |
| DF-055 | HL7 results - molecular | Bluebonnet Crossing Health | RC-03 | Molecular and inherited-condition reports | 2320 | Yes | Partner VPN | T-22 | No | IKEv2 with a post-quantum pre-shared key (PPK) set to mandatory, and in use in the last session. | No | No change. Neither job touches it. | No | Stays protected. | Tunnel export T-22 |
| DF-056 | HL7 results - routine | Concho Bend Clinics | RC-01 | Routine clinical results | 22140 | No | Partner VPN | T-23 | No | IKEv2 with a post-quantum pre-shared key (PPK) set to mandatory, and in use in the last session. | No | No change. Neither job touches it. | No | Stays protected. | Tunnel export T-23 |
| DF-057 | Rare disease panel results | Post Oak Specialty Hospital | RC-03 | Molecular and inherited-condition reports | 2040 | Yes | Partner VPN | T-24 | Yes | Set up in April with T-22 and T-23, but its PPK is "optional" and was not used in the last session. The tunnel came up without it, so it is an ordinary tunnel. | Yes | No change. Neither job touches it. | No | Closed by W-04: PPK changed from optional to mandatory on T-24, with the key loaded at both ends. | Tunnel export T-24 |

… (10 more rows in the original file)

**Sheet: 28-day plan**

| The 28 engineer-days, September 14 to November 20, 2026 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Days are the August 14 estimates, unchanged. Closed figures count patient records a month. |   |   |   |   |   |   |   |   |   |   |
| Order | Item | Work | Engineer-days | Change window | Window or work dates | Team | Records / month closed | of which genetic or DNA | Why it is in, and what it depends on | If it slips |
| 1 | W-06 | Load balancer pair B to Ridgeline 17.1 | 6 | CHG-30398 (re-scoped from W-01) | Sep 19-20. Prepare Sep 14-18 | Platform (Weber) | 0 | 0 | Closes no exposure. It keeps us inside agreement CPPHD-2023-118, clause 9.3 (\$3.1 million a year). Pair B carries api-ph. Its release, 16.4, has only a FIPS 140-2 certificate, and NIST moves all of those to Historical after September 21, 2026. 17.1 has an Active FIPS 140-3 certificate. Before the … | The next pair B window, October 24-25, falls after the 30 days to restore compliance (October 22 if counted from September 22). Open an extra window on October 3-4 or 10-11. Legal must write to the District within 5 business days. |
| 2 | W-07 | Load balancer pair A to Ridgeline 17.5, X25519MLKEM768 on | 7 | Open, pair A | Sep 26-27. Prepare Sep 21-25 | Platform (Weber) | 318810 | 12770 | Largest single gain: both portals, web orders, variant downloads. Turn on TLS 1.3 for the three origin addresses and remove the old Kyber draft setting. 17.5 is not yet FIPS validated. No agreement needs that on pair A, and pair A's present certificate lapses on September 21 anyway. | Move to November 7-8 (pair A). Decide by September 23. If pair B overruns, pair B comes first. |
| 3 | W-14 | Plano line (L-2): change keying to a pre-shared key from our HSM | 1 | None needed (Sunday) | Sunday, Oct 4 | Network (Wagner) | 14260 | 14260 | Raw sequence files. Best value on the list: one day. Both ends are ours. | Any later Sunday. |
| 4 | W-10 | Stonevault: new objects from Mode R to Mode S, both containers | 4 | None needed | Sep 28 - Oct 9 | Platform (Weber) | 254570 | 14260 | Stops each file travelling with a key a quantum computer can open. The master key stays in our HSM. Back it up before the switch: without it we cannot open our own archive. | Any week before November 20. |
| 5 | W-03 | Write the procedure for handling post-quantum tunnel keys (PPK) | 3 | None needed | Sep 28 - Oct 9 | Network (Wagner) | 0 | 0 | Needed before any more PPK tunnels. April's three were done by hand, and one of them (T-24) does not work. Also needed for the 2027 audit work. | Tunnels move to the next hub window. |
| 6 | W-12 | Stonevault: run the expiry job on container SEQ only | 0.5 | None needed | Oct 16, after sign-off by Oct 9 | Platform (Weber) | 0 | 0 | Removes about 2.7 million sequence files past their 2-year limit (see Archive sheet). RM-004 already requires it. Deletion cannot be undone, so Genomics (form RM-011) and Legal (no hold) sign first. Not run on CLIN: nothing there is 10 years old yet. | Any week before November 20. |
| 7 | W-04 | PPK, mandatory, on T-24 Post Oak Specialty Hospital | 1 | CHG-30417a (re-scoped from W-02) | Oct 17-18 | Network (Wagner) | 2040 | 2040 | Rare disease results. The tunnel was meant to have this in April. | Hub window Oct 31 - Nov 1 or Nov 14-15. |
| 8 | W-04 | PPK, mandatory, on T-12 Northgate Trinity Health Alliance | 1 | CHG-30417a | Oct 17-18 | Network (Wagner) | 71310 | 7230 | Most genetic records of any tunnel (oncology genomics), plus routine results. | As above. |
| 9 | W-04 | PPK, mandatory, on T-16 Stillwater Fertility Network | 1 | CHG-30417a | Oct 17-18 | Network (Wagner) | 4390 | 4390 | Embryo and carrier results. | As above. |
| 10 | W-08 | Move genelink from pair B to pair A | 1.5 | Open, pair B | Oct 24-25 | Platform (Weber) | 11280 | 11280 | Inherited-condition reports. All three partners are ready now. Pair B cannot have post-quantum key exchange and stay validated, so the address moves instead. | Nov 7-8 (pair A). It must follow W-07. |
| 11 | W-04 | PPK, mandatory, on T-13 Meridian Plains Hospitals | 1 | CHG-30417b (re-scoped from W-02) | Oct 31 - Nov 1 | Network (Wagner) | 52470 | 0 | Most records of any remaining tunnel that supports PPK. | Nov 14-15. T-20 (billing, 44,120 records) is the substitute. |
| 12 | W-04 | PPK, mandatory, on T-18 family court services vendor | 1 | CHG-30417b | Oct 31 - Nov 1 | Network (Wagner) | 1290 | 1290 | Few records, but they are DNA profiles of parents and children in court cases. | Nov 14-15. |
|   |   | Total | 28 |   |   |   | 730420 | 67520 | Check: equals today minus proposed on the Summary sheet. |   |
|   |   | Available | 28 |   |   |   | 730420 | 67520 |   |   |
|   |   | Left over | 0 |   |   |   | 0 | 0 |   |   |
| Reserve: W-13 (sftp1 upgrade, 3.0 days, ours alone). If by October 9 three or more of the five tunnel partners have not confirmed a date, do W-13 in place of three tunnels. It closes 40,360 records a month, 1,910 of them genetic. |   |   |   |   |   |   |   |   |   |   |
| Why five tunnels and not W-13 from the start: the last three tunnel days (T-24, T-13, T-18) close 55,800 records a month, 3,330 of them genetic or DNA. W-13 takes the same three days. |   |   |   |   |   |   |   |   |   |   |
| The first two weeks are heavy: 13.0 of the 28 days fall between September 14 and 27, all on the platform team. The files do not say how many engineers that team has. Laura Weber needs to confirm this before September 14. If she cannot, W-07 moves to November 7-8. |   |   |   |   |   |   |   |   |   |   |
| The November 14-15 hub window is kept empty as the fallback for tunnels. |   |   |   |   |   |   |   |   |   |   |
| The two pencilled jobs |   |   |   |   |   |   |   |   |   |   |
|   | Item | Work | Days | Decision |   | Why |   |   |   |   |
|   | W-01 | Re-issue certificates CertSight graded C or D as RSA-4096 | 11.5 | Drop |   | Closes nothing. Certificates prove identity; they do not protect recorded traffic, except on claims, where RSA-4096 falls too. Of the 92 addresses graded C or D, 60 are internal and 6 belong to other parties, so we could not re-issue those 6. Normal renewals go on as today. |   |   |   |   |
|   | W-02 | Move IKEv1 tunnels to IKEv2 with certificates, 11 tunnels | 16.5 | Put off and change |   | As designed it takes away the one thing protecting T-01 to T-07 and exposes 239,620 more records a month, 11,260 of them genetic. It does nothing for T-08, T-09 and T-11. Do it in January to March 2027 with a PPK in the same change (2.0 days a tunnel). Audit finding IA-2025-14 is not due until … |   |   |   |   |
| Other items not chosen |   |   |   |   |   |   |   |   |   |   |
|   | Item | Work | Days | Decision |   | Why |   |   |   |   |
|   | W-05 | Hub firewall to PalisadeOS 12.1 with ML-KEM | 8 | Not now |   | 12.1 is not FIPS validated, and the hub carries the District's tunnel T-19, so upgrading would breach clause 9.3. No partner runs ML-KEM yet either. |   |   |   |   |
|   | W-09 | Northlight private connector, per hostname | 2 | Not needed |   | Would fix the portals only. W-07 fixes the same addresses and web orders and variant downloads as well. |   |   |   |   |
|   | W-11 | Re-wrap stored archive objects to Mode S | 1 | After the freeze |   | 1.0 day per 400,000 objects. SEQ needs about 3.1 days once expired files are gone. CLIN needs about 51. It protects the stored copy, not anything already recorded. See Archive sheet. |   |   |   |   |
|   | W-13 | sftp1 to OpenSSH 9.9 | 3 | First in reserve |   | Closes DF-021 and DF-022, not DF-023. |   |   |   |   |
|   | W-15 | Automated certificate renewal | 12 | After the freeze |   | Not a quantum job, but needed before March 15, 2027, when the maximum certificate life drops to 100 days. See After the freeze. |   |   |   |   |
|   | W-16 | QuantaLane key distribution trial | 15 | Decline |   | The Richardson line already uses 256-bit pre-shared keys with no public-key step. The trial would spend \$186,000 and 15 days on a line that is not exposed. |   |   |   |   |

**Sheet: After the freeze**

| What the December 10 committee will be asked for |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Days use the same August 14 estimates. Nothing here is committed. |   |   |   |   |   |   |
| Priority | Work | Item | Engineer-days | Needed by | Records / month | Why, and what it depends on |
| 1 | Move T-01, T-02, T-04, T-05, T-07, T-08, T-09 and T-11 to IKEv2 with PPK | W-02 with PPK | 16 | Mar 31, 2027 (audit) | 237810 | 8 tunnels at 2.0 days. Closes T-08, T-09 and T-11 and keeps the other five protected. All eight partners' firewalls support it. |
| 1 | Move T-03 Red Bluff and T-06 Sabine Ridge to IKEv2 with PPK | W-02 with PPK | 4 | Mar 31, 2027 (audit) | 58140 | 2 tunnels at 2.0 days. Their Harrow VPN 6.1 does not support PPK. Ask both now to upgrade. If they cannot by March, ask Internal Audit for more time: moving them without a PPK would expose 58,140 records a month that are protected today. |
| 1 | Move T-10 Lark Hill to IKEv2 | W-02 | 1.5 | Mar 31, 2027 (audit) | 9870 | Can go without a PPK, because the TLS inside the tunnel is post-quantum. |
| 1 | Move gw (office gateways) from pair B to pair A | W-08 | 1.5 | Mar 8, 2027 | 74160 | GX-4 supports post-quantum key exchange; pair B will not. Without this the new gateways connect the old way. |
| 1 | Automated certificate issue and renewal | W-15 | 12 | Mar 15, 2027 | 0 | Maximum public certificate life drops to 100 days. See the table below. |
| 2 | Re-wrap stored sequence files (SEQ) | W-11 | 3.1 | Early 2027 | 0 | After W-10 and W-12. Takes the RSA-sealed keys out of the stored sequence files. |
| 2 | PPK on T-15, T-17, T-19 and T-20 | W-04 | 4 | Mid 2027 | 106450 | 4 tunnels at 1.0 day. T-19 needs Palisade's written confirmation first (District clause 9.3). |
| 2 | sftp1 to OpenSSH 9.9 | W-13 | 3 | Mid 2027 | 40360 | If not already done from reserve. |
|   | Total |   | 45.1 |   |   | Excludes CLIN re-wrapping (about 51 days) and moving api and claims to pair A, which wait on others. |
| Letters to send now. No engineer-days |   |   |   |   |   |   |
| Flow | Who | Records / month | Genetic or DNA? | What to ask |   |   |
| DF-013 | Claims clearinghouse | 205700 | No | Turn on forward secrecy (ECDHE) now. Give a date for X25519MLKEM768. |   |   |
| DF-010 | 14 EHR vendors and clinic groups | 182340 | No | Give a date for X25519MLKEM768 in their integration engines (Java 11 and 17 today). |   |   |
| DF-017 | Halden Genomics | 2130 | Yes | Turn on X25519MLKEM768 on orders-api. |   |   |
| DF-046 | Palo Duro Medical System | 3140 | Yes | Move from Harrow VPN 7.0 to a release with RFC 8784. |   |   |
| DF-026 | Regional follow-up program (nbfu-tx) | 1520 | Yes | Upgrade its SFTP client from OpenSSH 8.0 to 9.0 or later. This alone closes the connection. |   |   |
| DF-023 | Third-party administrators (tpa-ocs) | 8240 | No | Upgrade its SFTP client from OpenSSH 7.4. Also needs W-13. |   |   |
| DF-015 | State cancer registry | 1940 | No | Turn on X25519MLKEM768. |   |   |
| DF-016 | Video visit provider | 640 | Yes | Confirm that the video stream (DTLS), not only the web page, uses post-quantum key exchange. |   |   |
| DF-011 | Caddo Prairie Public Health District (through Legal) | 21430 | No | Give a date for post-quantum support on its server. |   |   |
| Why certificate automation cannot wait past March 2027 |   |   |   |   |   |   |
|   | Public certificates we renew by hand | Maximum life, days | Hours each | Renewals a year | Days of work a year | Basis |
|   | From March 15, 2026: 44 certificates | 200 | 1.25 | 80.3 | 12.5469 | CA/Browser Forum ballot SC-081v3. Our own scan shows it: certificates issued since then run 199 days. Renewals at the maximum life; real renewals run earlier. 8-hour day. |
|   | From March 15, 2027: 44 certificates | 100 | 1.25 | 160.6 | 25.0938 | Same ballot. Renewals at the maximum life; real renewals run earlier. 8-hour day. |
|   | From March 15, 2029: 44 certificates | 47 | 1.25 | 341.702 | 53.391 | Same ballot. Renewals at the maximum life; real renewals run earlier. 8-hour day. |
| Renew before the freeze: 9 of these certificates expire between November 20 and January 4. origin-myresults Nov 24; orders Nov 30; sso Dec 2; autodiscover Dec 2; pay Dec 11; origin-connect Dec 23; supply Dec 23; gw Dec 24; kitorder Dec 31. A further 18 expire between September 14 and November 19, … |   |   |   |   |   |   |

**Sheet: Vendor claims**

| What each vendor has told us, and whether it holds for us |   |   |   |   |
|---|---|---|---|---|
| Letters of June and July 2026, the Corvane data sheet (May 2026) and the Corvane email of August 17, 2026. |   |   |   |   |
| Vendor | What they told us | Holds for us? | Why | What we do |
| Northlight | Post-quantum key agreement has been on for every Trinity Bend hostname since March 2025. | Yes | For the leg from the browser to Northlight. The zone export and the July 21 scan both show it on all four hostnames. | Keep it on. |
| Northlight | Our patient and provider traffic is protected "end to end". No action is needed. | No | For connect, myresults and catalog, Northlight fetches from our own address over the Internet with ordinary key exchange. Only consent, on the private connector, is protected all the way. 252,840 portal records a month are exposed. | Upgrade pair A (W-07). |
| Northlight | 93.4% of visits in June used it. | Partly | We have no figures of our own to check it. The other 6.6% of visits are not protected, and the work we propose does not change that. | Ask for the split by hostname. Consider when to turn old browsers away. |
| Northlight | It offers X25519MLKEM768 on every origin connection and the origin selects. | Yes | In our July capture, all 216,334 Northlight sessions to the three origins offered it. Our end did not accept. | W-07. |
| Northlight | Private connector traffic always uses it. | Yes | The export shows X25519MLKEM768 on the consent connector. | None. |
| Northlight | FIPS 140-3 validated modules at the edge. | Not checked | No certificate number given. It does not affect the District agreement: District staff have no portal accounts. | Get the certificate number for the file. |
| Stonevault | A quantum computer could not open our archive, because every object is under AES-256. | No | AES-256 is sound. But in Mode R each file carries its own AES key, sealed to our RSA-3072 public key, in its header. A quantum computer opens RSA-3072, then the file. Their own Annex A shows this. | Change to Mode S (W-10). |
| Stonevault | No action is needed on either container. | No | 254,570 records a month go out this way, and 23.3 million objects are already stored this way. | W-10 and W-12 now. W-11 for SEQ after the freeze. |
| Stonevault | They hold no key that could open our data. | Partly | True today. But they hold the sealed keys next to the files, and those can be opened once a quantum computer exists. | As above. |
| Stonevault | The mode can be changed at any time. Re-wrapped headers are erased from all copies within 30 days. | Yes, on their word | Annex A describes it. It helps the stored copies. It does nothing for a copy someone recorded on the way. | Ask for written confirmation of erasure after each run. |
| Stonevault | No expiry rule is set on either container. | Yes | And that is our problem. RM-004 says sequence files are destroyed after 2 years, everywhere they are held. About 2.7 million are past that. | W-12 on SEQ. |
| CertSight | RSA-2048 certificates are the highest quantum risk. Re-issue them as RSA-4096 or ECDSA P-384 first. | No | A quantum computer breaks all three. Except on claims, the certificate only proves who we are; recorded traffic is opened through the key exchange, which re-issuing does not touch. | Drop W-01. |
| CertSight | Addresses graded A are done. Forward secrecy means recorded traffic cannot be decrypted later. | No | Forward secrecy stops a stolen certificate key from opening old sessions. It does not stop a quantum computer, which breaks each session's key exchange. Graded A and exposed: orders, genelink, genomics-dl, the cancer registry and the Stonevault upload. | Do not use the grade as a measure of exposure. |
| CertSight | Grade C is the highest quantum risk. | No | Two addresses graded C use post-quantum key exchange and are protected: Lark Hill and the video visit provider. The grade reads the certificate, not the key exchange. | Ask CertSight to score key exchange. Its raw scan data is good and we have used it. |
| CertSight | Re-issuing would raise our score from 71 to about 94. | Yes, but it does not matter | The score would rise. Exposure would not change by a single record. | None. |
| Palisade | PalisadeOS 11.1 tunnels on IKEv2 with AES-256 already have quantum-resistant encryption. | No | The cipher is resistant. The key exchange that sets its keys is not. Eleven of our 13 IKEv2 tunnels on this release are exposed; only T-22 and T-23 are not. | Add PPK (W-03, W-04). |
| Palisade | Retire IKEv1. | Partly | Right for support and for the audit finding. Wrong as a quantum step for us: seven IKEv1 tunnels are protected today by strong shared keys, and lose that on IKEv2 with certificates. | Retire it by March 31, 2027, with a PPK in the same change. |
| Palisade | 11.1 supports a post-quantum pre-shared key (RFC 8784) on IKEv2. | Yes | T-22 and T-23 have run it since April. The partner must support it too. Five partners do not: T-03, T-06 and T-10 (Harrow 6.1), T-14 and T-21 (Harrow 7.0). | W-04 on five tunnels. |
| Palisade | Set to optional, a tunnel comes up without the key if the other end has not loaded it. | Yes | This is what happened on T-24. | Always set to mandatory. |
| Palisade | 12.1 has ML-KEM and is available now. | Yes, but not usable | 12.1 is not validated, and the hub carries the District tunnel T-19. No partner runs ML-KEM. | Watch for validation. |
| Palisade | 11.1 has an Active FIPS 140-3 certificate. | Yes, to confirm | No certificate number given. The District tunnel depends on it. | Get the number and check it on the NIST list before September 10. Ask in writing whether PPK stays in approved mode. |
| Ridgeline | 16.4 is FIPS validated and fully supported, so there is no need to upgrade before 2028. | No | Its certificate is FIPS 140-2. NIST moves every FIPS 140-2 certificate to Historical after September 21, 2026. The District agreement says a Historical certificate does not count. | Pair B to 17.1 on September 19-20 (W-06). |
| Ridgeline | 16.4 has post-quantum key exchange as a technology preview. | No | It is the withdrawn draft. Browsers and partners offer the final form, so the two never match. Web orders has had no protection from it for some time. | Replace with 17.5 on pair A. |
| Ridgeline | 17.1 has an Active FIPS 140-3 certificate and no post-quantum key exchange. | Yes, to confirm | It fits pair B, where validation matters most. No certificate number given. | Get the number and check it on the NIST list before September 10. |
| Ridgeline | 17.5 has X25519MLKEM768. FIPS 140-3 is submitted, with no date. | Yes | It fits pair A, where no agreement asks for validation. | W-07. When validated, move pair B too. |
| QuantaLane | The Richardson line is our single largest quantum exposure. | No | It is not exposed. MACsec there uses a 256-bit key from our HSM, with no public-key step. | Decline. |
| QuantaLane | The new NIST algorithms are unproven. SIKE was broken in 2022. | No | SIKE was broken, but NIST never chose it, and its mathematics is different from ML-KEM. ML-KEM came through years of open public review and is now FIPS 203. It is also used alongside the old method, so both must fail. | None. |
| QuantaLane | HIPAA requires quantum-safe encryption for patient data by 2030. | No | We know of no such rule. The Security Rule sets no quantum requirement and no 2030 date; nor did the January 2025 proposed update. Legal should confirm. | Ask QuantaLane for the citation. |
| QuantaLane | The NSA is moving off today's public-key encryption. QKD gets us there now. | No | The first half is true. But the NSA is moving to the new algorithms (CNSA 2.0), and says it does not recommend QKD for national security systems unless its limitations are overcome. | Decline the \$186,000 trial. |
| Corvane | The GX-4 is "quantum-ready", with X25519MLKEM768. | Partly | True for the connection, once our end supports it. Not true for the start-up check. On GX4-STD that rests on one ECDSA P-256 key burned into the chip, which a quantum computer can forge. | Order GX4-BT2. |
| Corvane | Firmware, certificates and algorithms are updated over the air. | Partly | Not the start-up key. The same data sheet says the fuses "cannot be changed afterwards" and the second slot "cannot be added later". The units are to stay until 2039. | Order GX4-BT2. |
| Corvane | The order code must be fixed by September 30. GX4-BT2 takes 21 weeks. | Yes | \$653 against \$612 is \$41 a unit, or \$26,240 for 640. Delivery February 24, 2027, 12 days before the first installs on March 8. Our 640 units clear the 250 minimum. | Committee to decide on September 10. |

**Sheet: Tunnels**

| The 24 partner tunnels |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From the tunnel export of July 31, 2026. "Tunnel protected" looks at the tunnel alone; T-10 and T-15 also carry TLS inside (see last column). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Tunnel | Partner | IKE | How it authenticates | Shared key or certificate | PPK setting | PPK in last session | Partner firewall | Partner supports PPK? | Records / month | Genetic or DNA | Tunnel protected today? | Tunnel after W-02 as pencilled | What we propose |
| T-01 | Elm Fork Regional Health | IKEv1 | pre-shared-key | KMS-generated, 256-bit (2022 re-key) | n/a | n/a | PalisadeOS 10.4 | Yes | 92040 | 3920 | Yes | No | Leave as is until January to March 2027, then IKEv2 with PPK (2.0 days) |
| T-02 | Pecan Creek Health | IKEv1 | pre-shared-key | KMS-generated, 256-bit (2022 re-key) | n/a | n/a | PalisadeOS 11.0 | Yes | 41260 | 0 | Yes | No | Leave as is until January to March 2027, then IKEv2 with PPK (2.0 days) |
| T-03 | Red Bluff Community Hospital | IKEv1 | pre-shared-key | KMS-generated, 256-bit (2022 re-key) | n/a | n/a | Harrow VPN 6.1 | No | 38270 | 1730 | Yes | No | Leave as is. Partner must upgrade first; then IKEv2 with PPK (2.0 days) |
| T-04 | Bluestem Children's Hospital | IKEv1 | pre-shared-key | KMS-generated, 256-bit (2023 re-key) | n/a | n/a | PalisadeOS 10.4 | Yes | 5610 | 5610 | Yes | No | Leave as is until January to March 2027, then IKEv2 with PPK (2.0 days) |
| T-05 | Llano Gap Hospital District | IKEv1 | pre-shared-key | KMS-generated, 256-bit (2022 re-key) | n/a | n/a | Stratus Edge 9.2 | Yes | 27330 | 0 | Yes | No | Leave as is until January to March 2027, then IKEv2 with PPK (2.0 days) |
| T-06 | Sabine Ridge Clinics | IKEv1 | pre-shared-key | KMS-generated, 256-bit (2022 re-key) | n/a | n/a | Harrow VPN 6.1 | No | 19870 | 0 | Yes | No | Leave as is. Partner must upgrade first; then IKEv2 with PPK (2.0 days) |
| T-07 | Caprock Surgical Partners | IKEv1 | pre-shared-key | KMS-generated, 256-bit (2022 re-key) | n/a | n/a | PalisadeOS 10.4 | Yes | 15240 | 0 | Yes | No | Leave as is until January to March 2027, then IKEv2 with PPK (2.0 days) |
| T-08 | Mill Race Family Health | IKEv1 | pre-shared-key | Set by site at install, 9 characters | n/a | n/a | Stratus Edge 9.2 | Yes | 26020 | 2610 | No | No | IKEv2 with PPK, January to March 2027 (2.0 days) |
| T-09 | Tule Draw Medical Center | IKEv1 | pre-shared-key | Set by site at install, 11 characters | n/a | n/a | PalisadeOS 10.4 | Yes | 12690 | 0 | No | No | IKEv2 with PPK, January to March 2027 (2.0 days) |
| T-10 | Lark Hill Rural Clinics | IKEv1 | pre-shared-key | Set by site at install, 8 characters | n/a | n/a | Harrow VPN 6.1 | No | 9870 | 0 | No | No | IKEv2, January to March 2027 (1.5 days). Contents protected by the post-quantum TLS inside |
| T-11 | Bosque Valley Hospital | IKEv1 | rsa-signature | RSA-2048 certificate, internal CA 02 | n/a | n/a | PalisadeOS 11.0 | Yes | 17620 | 0 | No | No | IKEv2 with PPK, January to March 2027 (2.0 days) |
| T-12 | Northgate Trinity Health Alliance | IKEv2 | pre-shared-key | KMS-generated, 256-bit (2024 re-key) | off | no | PalisadeOS 11.1 | Yes | 71310 | 7230 | No | No | PPK, mandatory, Oct 17-18 |
| T-13 | Meridian Plains Hospitals | IKEv2 | pre-shared-key | KMS-generated, 256-bit (2024 re-key) | off | no | Stratus Edge 10.0 | Yes | 52470 | 0 | No | No | PPK, mandatory, Oct 31 - Nov 1 |
| T-14 | Palo Duro Medical System | IKEv2 | pre-shared-key | KMS-generated, 256-bit (2024 re-key) | off | no | Harrow VPN 7.0 | No | 33400 | 3140 | No | No | Partner must upgrade first |
| T-15 | Brazos Fork Physicians | IKEv2 | pre-shared-key | KMS-generated, 256-bit (2024 re-key) | off | no | PalisadeOS 11.0 | Yes | 28790 | 0 | No | No | PPK after the freeze (1.0 day). TLS inside is ordinary |
| T-16 | Stillwater Fertility Network | IKEv2 | pre-shared-key | KMS-generated, 256-bit (2024 re-key) | off | no | PalisadeOS 11.1 | Yes | 4390 | 4390 | No | No | PPK, mandatory, Oct 17-18 |
| T-17 | Ironline Occupational Health | IKEv2 | pre-shared-key | KMS-generated, 256-bit (2024 re-key) | off | no | Stratus Edge 10.0 | Yes | 14930 | 0 | No | No | PPK after the freeze (1.0 day) |
| T-18 | Family court services vendor | IKEv2 | certificate | ECDSA P-384, internal CA 02 | off | no | PalisadeOS 11.0 | Yes | 1290 | 1290 | No | No | PPK, mandatory, Oct 31 - Nov 1 |
| T-19 | Caddo Prairie Public Health District | IKEv2 | certificate | ECDSA P-384, internal CA 02 | off | no | PalisadeOS 11.1 | Yes | 18610 | 0 | No | No | PPK after the freeze (1.0 day), once Palisade confirms approved mode |
| T-20 | Billing services firm | IKEv2 | certificate | RSA-3072, internal CA 02 | off | no | Stratus Edge 10.0 | Yes | 44120 | 0 | No | No | PPK after the freeze (1.0 day). First substitute |
| T-21 | Analyzer manufacturer | IKEv2 | certificate | ECDSA P-384, internal CA 02 | off | no | Harrow VPN 7.0 | No | 0 | 0 | No | No | No action. No patient records |
| T-22 | Bluebonnet Crossing Health | IKEv2 | certificate | ECDSA P-384, internal CA 02 | mandatory | yes | PalisadeOS 11.1 | Yes | 35370 | 2320 | Yes | Yes | None. Protected |
| T-23 | Concho Bend Clinics | IKEv2 | certificate | ECDSA P-384, internal CA 02 | mandatory | yes | PalisadeOS 11.1 | Yes | 22140 | 0 | Yes | Yes | None. Protected |
| T-24 | Post Oak Specialty Hospital | IKEv2 | certificate | ECDSA P-384, internal CA 02 | optional | no | PalisadeOS 11.0 | Yes | 2040 | 2040 | No | No | PPK from optional to mandatory, Oct 17-18 |

**Sheet: Archive**

| What is already stored at Stonevault |   |   |   |
|---|---|---|---|
| Object counts from Stonevault's letter of July 14, Annex B. Blue figures are inputs. |   |   |   |
| Created | SEQ (sequence files, keep 2 years) | CLIN (pathology, keep 10 years) | SEQ: past its limit on the run date? |
| 2019 | 310000 | 2204000 | All |
| 2020 | 402000 | 2318000 | All |
| 2021 | 478000 | 2561000 | All |
| 2022 | 521000 | 2640000 | All |
| 2023 | 566000 | 2702000 | All |
| January to June 2024 | 291000 | 1377000 | All |
| July to December 2024 | 299000 | 1398000 | In part, up to the run date less 2 years |
| 2025 | 612000 | 2846000 | None |
| January to June 2026 | 318000 | 1441000 | None |
| Total on June 30, 2026 | 3797000 | 19487000 | Agrees with Stonevault's totals: 3,797,000 and 19,487,000. |
| Days to re-wrap what is left |   |   |   |
| Step | SEQ | CLIN | Basis |
| New objects switch to Mode S on | 2026-10-09 | 2026-10-09 | End of W-10 in the plan |
| Expiry job runs on | 2026-10-16 | Not run | W-12 in the plan. Nothing in CLIN reaches 10 years before 2029 |
| Objects past their limit, 2019 to June 2024 | 2568000 | 0 | All older than 2 years |
| Objects past their limit, July 2024 to run date less 2 years | 174000 | 0 | Share of the half-year, assuming objects arrive evenly |
| Objects the expiry job removes | 2742000 | 0 | Deletion cannot be undone. Sign-off first from Genomics (form RM-011) and Legal |
| New Mode R objects, July 1 to the switch | 177000 | 804000 | At the January to June 2026 daily rate |
| Mode R objects left to re-wrap | 1232000 | 20291000 |   |
| Objects per engineer-day | 400000 | 400000 | W-11 estimate |
| Engineer-days | 3.08 | 50.7275 |   |
| Engineer-days if SEQ were not expired first | 9.935 |   | Expiry saves the difference |
| SEQ days carried to the After the freeze sheet | 3.1 |   |   |
| Legal holds: none of the three holds in RM-004 covers RC-04 (sequence files). That list is dated March 2, 2026. Legal should confirm nothing has been added. Hold LH-2024-07 covers pathology reports, so the expiry job must never be pointed at CLIN without checking it. |   |   |   |
| Question for Records Management: CLIN takes in about 240,000 objects a month, but the laboratory system sends only 16,980 pathology reports a month to the document store (DF-066). CLIN may hold routine results, which have a 2-year limit. If so, much of it is also past its limit, and the 51 days … |   |   |   |
| Re-wrapping protects the stored copy. It cannot protect a file that someone recorded on its way to Stonevault before the switch. |   |   |   |

**Sheet: Sources and assumptions**

| Published sources, assumptions and data issues |   |   |
|---|---|---|
| The published sources are not in the files you sent. We had no internet access to re-read them; please check those marked "Check first" before September 10. |   |   |
| Source | What we rely on it for | Check |
| NIST CMVP, FIPS 140-3 Transition Effort (csrc.nist.gov) | All remaining FIPS 140-2 certificates move to the Historical list after September 21, 2026. This drives the September 19-20 window. | Check first |
| NIST CMVP validated modules search and Modules in Process list | Status of Ridgeline 16.4, 17.1 and 17.5, and PalisadeOS 11.1 and 12.1. We have only the vendors' word. | Check first |
| NIST FIPS 203 (ML-KEM), FIPS 204 (ML-DSA), FIPS 205 (SLH-DSA), August 13, 2024 | The standards are final. FIPS 206 (FN-DSA, from Falcon) was not final when last known. | FIPS 206 status |
| NIST IR 8545, March 2025 | NIST chose HQC as a backup to ML-KEM. Standard still to come. |   |
| NIST IR 8547, initial public draft, November 2024 | RSA-2048 and similar strengths deprecated after 2030. All RSA and elliptic curve methods disallowed after 2035. A draft when last known. | Check first: is it final? |
| Gidney, "How to factor 2048 bit RSA integers with less than a million noisy qubits", arXiv 2505.15917, May 2025 | Fewer than 1 million qubits, in under a week. The 2019 figure was 20 million and 8 hours (Gidney and Ekera, arXiv 1905.09749). Later papers may give lower figures, including for elliptic curves; we have not relied on any. | Check for newer papers |
| NSA, Commercial National Security Algorithm Suite 2.0, September 2022, and its FAQ | The NSA is moving to ML-KEM, ML-DSA and LMS/XMSS, not to QKD. |   |
| NSA, "Quantum Key Distribution (QKD) and Quantum Cryptography (QC)" (nsa.gov) | The NSA does not recommend QKD for national security systems unless its limitations are overcome. |   |
| NIST Post-Quantum Cryptography FAQ (csrc.nist.gov) | AES-128 stays acceptable. The theoretical quantum speed-up against it is not practical. |   |
| RFC 2409 (IKEv1), RFC 7296 (IKEv2), RFC 8784 (2020) | IKEv1 mixes the shared key into the encryption keys; IKEv2 uses it only for authentication. RFC 8784, section 1, says IKEv1 with strong shared keys is not vulnerable for this reason, and adds the same protection to IKEv2. |   |
| RFC 9370 (2023); RFC 9395 (2023) | Multiple key exchanges in IKEv2, the basis for ML-KEM. IKEv1 deprecated. |   |
| IETF draft-ietf-tls-ecdhe-mlkem; IANA TLS Supported Groups | X25519MLKEM768 is group 4588. The Kyber draft (0x6399) is a different, obsolete code, so the two do not match. Browsers changed over in late 2024. |   |
| OpenSSH release notes, 8.5, 9.0, 9.9 | The sntrup761x25519 method arrived in 8.5 and became the default in 9.0. 9.9 added ML-KEM. sntrup761 is not a NIST standard, but it is a sound post-quantum method, so we count it as protected. |   |
| CA/Browser Forum ballot SC-081v3, April 2025 | Maximum public certificate life: 200 days from March 15, 2026; 100 from March 15, 2027; 47 from March 15, 2029. |   |
| NIST SP 800-208 (2020) | LMS signatures, used in GX4-BT2. Considered safe against a quantum computer. |   |
| NIST SP 800-131A rev. 2 | Older RSA key transport (as on claims) is not approved after 2023. Reason for testing claims on 17.1 before the window. |   |
| HIPAA Security Rule, 45 CFR 164.312; HHS proposed rule, 90 FR 898, January 6, 2025 | No quantum requirement and no 2030 date. | Legal to confirm |
| HHS breach notification guidance, 74 FR 19006, April 2009 | Loss of encrypted data need not be reported if the encryption follows named NIST guides or is FIPS 140-2 validated. Legal should confirm that traffic through pair A still qualifies on an unvalidated release. | Legal to confirm |
| Castryck and Decru, "An efficient key recovery attack on SIDH", 2022 | How SIKE was broken. NIST had not selected it. |   |
| Assumptions |   |   |
| Assumption | Detail |   |
| Genetic and DNA records matter most | RC-03, RC-04, RC-05 and RC-15. The retention schedule says how long we keep a record, not how long it can hurt someone. Sequence files are kept 2 years but describe a person, and their relatives, for life. |   |
| 28 days | One shared pool across the network and platform teams, as the work items sheet says. The split by team in the plan is ours. |   |
| Windows | W-08 is put in load balancer windows and W-04 in hub windows. W-10, W-12, W-13 and W-14 are taken to need none. The files say so only for W-14. |   |
| Tunnel partners | The five partners can load a key in the window given. Nobody has asked them yet. |   |
| District 30 days | Counted from September 22, the first day the certificate would be Historical. That is the cautious reading. Legal should confirm it. |   |
| District data on other connections | Exhibit C names api-ph and T-19 only. We have taken that as the full list. Legal should confirm that copies of District data in the archive and at Richardson are outside clause 9.3. |   |
| GX-4 price | Order of 640 at list price. No quote for GX4-BT2 is in the files. Beatriz Moreno should have Corvane confirm \$417,920 in writing. |   |
| Where the files disagree or leave a gap |   |   |
| Item | What we found |   |
| sftp2 version | The work items sheet says sftp2 runs OpenSSH 9.9. The scan shows 9.6. Both do post-quantum key exchange, so no mark changes. |   |
| DF-057 (T-24) | The register says it was set up with the two April tunnels. The tunnel export shows its post-quantum key is not in use. |   |
| DF-007 | The register says "PQC pilot done". The scan and the client sample show it protects nobody now. |   |
| DF-021, DF-018, DF-062, DF-063 | Register notes such as "encrypted twice" and "encrypted before it leaves us" are true but do not make these safe. |   |
| DF-016 | The scan covers the web page, not the video stream. |   |
| DF-063 against DF-066 | 240,310 documents a month archived, 16,980 pathology reports a month created. See the Archive sheet. |   |
| Vendor FIPS claims | No vendor gave a certificate number. |   |
