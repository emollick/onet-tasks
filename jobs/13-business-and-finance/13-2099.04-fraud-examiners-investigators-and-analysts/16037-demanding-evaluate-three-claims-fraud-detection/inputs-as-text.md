# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RE\_numbers\_for\_claims\_tech\_review.eml

[Open the file](inputs/RE_numbers_for_claims_tech_review.eml) · email, 3 KB

```
From: Marisol Perry <marisol.perry@almadenprotect.com>
To: Virginia Riley <virginia.riley@almadenprotect.com>
Cc: David Moreno <david.moreno@almadenprotect.com>, Graciela Lucas <graciela.lucas@almadenprotect.com>, Natalie Tesfaye <natalie.tesfaye@almadenprotect.com>
Date: Fri, 09 Oct 2026 14:22:00 -0700
Subject: RE: RE: Numbers for the claims tech review

Virginia,

From my side:

- Integration has one slot before the second half of 2027, so we can sign at most one of the three.
- The prices in the submissions are final offers. I don't expect more movement before year end.
- No vendor has seen another vendor's price.
- Signature needs the committee's decision plus Compliance sign-off.

Marisol

Marisol Perry
Partner and Vendor Management
Almaden Device Protection


From: Graciela Lucas <graciela.lucas@almadenprotect.com>
Sent: Friday, October 9, 2026 10:47 AM
To: Virginia Riley; David Moreno
Cc: Marisol Perry; Natalie Tesfaye
Subject: RE: Numbers for the claims tech review

Hi both,

Review team for these three programs has 58 productive hours a week. That is after breaks, training and QA. No added headcount is approved for 2027 and I can't borrow from the other programs.

Minutes per claim, from the time study in August:

  Rule hit: 28
  SentryPace alert: 28 (same screen, same steps)
  LatticeHarbor alert: 40 (the reviewer has to walk the linked claims)
  Veriglass alert: 20

If a claim has both a rule hit and a vendor alert we work it once, as a rule hit.

We close nearly everything in one to three days. When we confirm fraud before release the unit doesn't ship.

Graciela


From: David Moreno <david.moreno@almadenprotect.com>
Sent: Thursday, October 8, 2026 4:15 PM
To: Virginia Riley; Graciela Lucas
Cc: Marisol Perry; Natalie Tesfaye
Subject: RE: Numbers for the claims tech review

Virginia,

Finance values for the review:

- Saving on a fraud claim stopped before it ships = unit cost + $14.50 fulfillment - deductible - salvage. The fields are in Jamal's extract.
- Once a unit has shipped we recover next to nothing. Treat it as zero.
- Reviewer time: $58.00 an hour, fully loaded.
- A good claim that we hold costs $36.00 in repeat calls, upgraded shipping and cancellations. That is from the 2025 retention study.
- The twelve pilot weeks were normal volume. Multiply by 52/12 for a year.

No discounting needed. Show one-time costs separately from the yearly figure.

David


From: Virginia Riley <virginia.riley@almadenprotect.com>
Sent: Thursday, October 8, 2026 9:03 AM
To: David Moreno; Graciela Lucas; Marisol Perry
Cc: Natalie Tesfaye
Subject: Numbers for the claims tech review

Hi all, Natalie is going to pick up the vendor review next week. Can you each send whatever costs, hours and contract limits she should be using? Reply all is fine.

Thanks!
Virginia
```

## case\_summary\_CI-2026-0417.docx

[Open the file](inputs/case_summary_CI-2026-0417.docx) · Word document, 37 KB

#### Case Summary CI-2026-0417

Hayward forwarder addresses  
Lead investigator: Yasmin Salazar  
Status: referred, open with outside agencies. Summary dated July 24, 2026  
Confidential: Claims Integrity use only

##### What happened

Between June 9 and June 23, 2026, 58 loss claims on tier 7 phones were filed through the web site and shipped, or set to ship, to three suite addresses at freight forwarders in Hayward (ZIP 94545). 45 were on Pacific Crest accounts and 13 on Unity accounts. The accounts had been taken over. The real customers still had their phones.

| **Ship-to key** | **Claims** |
|-----------------|------------|
| 7C1E90          | 27         |
| 7C1E94          | 17         |
| B20F3A          | 14         |
| Total           | 58         |

##### How it was found

The rule engine held 14 of the 58, mostly on the added-address rule. A reviewer noticed the same suite number on several and opened the case on June 25. I matched addresses and callback numbers by hand from July 6 to 10 and found the rest. 44 units had already shipped. 12 of those were also in the audit draw. I reviewed the other 32.

##### Loss

Net cost of the 44 shipped units, after deductibles and with \$14.50 per claim in fulfillment: \$20,812.33. No recovery is expected. The 14 held claims were denied.

##### History

This is the third organized ring of 40 or more claims on these programs since January 2023. The earlier two were CI-2023-0212 (Stockton, 51 claims) and CI-2025-0088 (Daly City, 46 claims). The Hayward addresses have had no new claims since June 23.

##### Referral

Fraud referral sent through Tamarack National on July 22. Account takeover notices sent to both carriers on July 13. All three ship-to keys are blocked.

## pilot\_claims\_extract.xlsx

[Open the file](inputs/pilot_claims_extract.xlsx) · Excel workbook, 1.7 MB

**Sheet: Claims**

| claim\_id | filed\_at | program | channel | claim\_type | device\_sku | msrp | unit\_cost | deductible | salvage\_est | ship\_zip | ship\_to\_key | enrolled\_days | prior\_claims\_12m | rule\_hits | decision |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 40718212 | 2026-06-01 00:09 | BRL | STORE | DAMAGE | PH-702 | 1099 | 673.42 | 149 | 205 | 95132 | 98BABB | 1202 | 1 |   | APPROVED |
| 40718218 | 2026-06-01 00:26 | UNM | WEB | LOSS | PH-402 | 449 | 246.14 | 99 | 0 | 94538 | 9205E3 | 502 | 0 |   | APPROVED |
| 40718224 | 2026-06-01 00:27 | PCW | CALL | LOSS | PH-503 | 649 | 376.11 | 149 | 0 | 94401 | D54420 | 370 | 0 |   | APPROVED |
| 40718227 | 2026-06-01 00:52 | UNM | CALL | MALF | PH-604 | 899 | 537.28 | 129 | 171 | 92126 | 1B2222 | 518 | 0 |   | APPROVED |
| 40718234 | 2026-06-01 01:10 | UNM | WEB | LOSS | PH-503 | 649 | 367.66 | 149 | 0 | 93065 | 0EF224 | 157 | 0 |   | APPROVED |
| 40718239 | 2026-06-01 01:59 | PCW | APP | LOSS | PH-702 | 1099 | 678.46 | 249 | 0 | 90650 | 227B85 | 647 | 0 |   | APPROVED |
| 40718240 | 2026-06-01 04:19 | BRL | STORE | LOSS | PH-601 | 799 | 463.84 | 199 | 0 | 94541 | CFBF78 | 1153 | 0 |   | APPROVED |
| 40718243 | 2026-06-01 05:38 | BRL | WEB | LOSS | WR-410 | 429 | 231.9 | 99 | 0 | 92804 | 181A84 | 1509 | 0 |   | APPROVED |
| 40718246 | 2026-06-01 05:48 | PCW | WEB | DAMAGE | PH-601 | 799 | 445.76 | 129 | 148 | 92503 | BA984A | 197 | 0 |   | APPROVED |
| 40718250 | 2026-06-01 05:58 | UNM | WEB | DAMAGE | PH-503 | 649 | 377 | 99 | 112 | 92553 | DC1FA2 | 433 | 0 |   | APPROVED |
| 40718254 | 2026-06-01 06:40 | UNM | WEB | MALF | PH-711 | 1299 | 765.31 | 149 | 236 | 94596 | 59941D | 473 | 0 |   | APPROVED |
| 40718255 | 2026-06-01 06:54 | PCW | APP | DAMAGE | PH-601 | 799 | 455.15 | 129 | 148 | 92154 | 37718D | 129 | 0 |   | APPROVED |
| 40718260 | 2026-06-01 07:18 | PCW | WEB | DAMAGE | PH-601 | 799 | 467.36 | 129 | 148 | 95014 | 43B52C | 415 | 0 |   | APPROVED |
| 40718263 | 2026-06-01 07:24 | PCW | CALL | DAMAGE | WR-410 | 429 | 224.63 | 69 | 48 | 95630 | 9EDAE9 | 327 | 0 |   | APPROVED |
| 40718264 | 2026-06-01 07:26 | PCW | APP | DAMAGE | PH-711 | 1299 | 731.23 | 149 | 236 | 92626 | 3C600D | 216 | 1 |   | APPROVED |
| 40718268 | 2026-06-01 07:36 | PCW | APP | LOSS | WR-410 | 429 | 240.26 | 99 | 0 | 90250 | BA0886 | 162 | 0 |   | APPROVED |
| 40718270 | 2026-06-01 07:41 | PCW | APP | DAMAGE | PH-601 | 799 | 462.6 | 129 | 148 | 92335 | E0878D | 421 | 0 |   | APPROVED |
| 40718277 | 2026-06-01 07:44 | PCW | WEB | LOSS | TB-520 | 749 | 413.5 | 149 | 0 | 91311 | FB8E28 | 521 | 0 | R03 | APPROVED |
| 40718285 | 2026-06-01 07:54 | BRL | STORE | MALF | PH-702 | 1099 | 649.32 | 149 | 205 | 95608 | E4A7B0 | 114 | 1 |   | APPROVED |
| 40718288 | 2026-06-01 08:07 | BRL | WEB | DAMAGE | PH-402 | 449 | 251.77 | 79 | 64 | 95123 | ED1282 | 1204 | 0 |   | APPROVED |
| 40718295 | 2026-06-01 08:10 | UNM | WEB | DAMAGE | WR-410 | 429 | 224.94 | 69 | 48 | 94550 | CEE06D | 762 | 0 |   | APPROVED |
| 40718300 | 2026-06-01 08:18 | UNM | WEB | DAMAGE | PH-702 | 1099 | 660.37 | 149 | 205 | 95123 | DEFE6B | 358 | 0 |   | APPROVED |
| 40718308 | 2026-06-01 08:20 | UNM | CALL | DAMAGE | WR-410 | 429 | 230.47 | 69 | 48 | 94520 | 771F53 | 294 | 1 |   | APPROVED |
| 40718309 | 2026-06-01 08:23 | PCW | APP | DAMAGE | PH-301 | 279 | 160.28 | 49 | 31 | 92683 | E7DE4C | 908 | 0 |   | APPROVED |
| 40718315 | 2026-06-01 08:32 | PCW | WEB | THEFT | PH-503 | 649 | 366.07 | 149 | 0 | 95076 | DB2BFA | 374 | 0 | R06 | APPROVED |
| 40718322 | 2026-06-01 08:36 | UNM | CALL | THEFT | PH-402 | 449 | 245.12 | 99 | 0 | 94541 | 87C416 | 270 | 0 |   | APPROVED |
| 40718326 | 2026-06-01 08:36 | BRL | WEB | MALF | PH-604 | 899 | 546.76 | 129 | 171 | 94110 | FE1470 | 113 | 1 |   | APPROVED |
| 40718328 | 2026-06-01 08:36 | PCW | APP | MALF | PH-711 | 1299 | 741.93 | 149 | 236 | 92115 | 52035A | 384 | 0 |   | APPROVED |
| 40718333 | 2026-06-01 08:44 | BRL | STORE | MALF | PH-301 | 279 | 158.09 | 49 | 31 | 95823 | D67902 | 217 | 0 |   | APPROVED |
| 40718334 | 2026-06-01 08:44 | BRL | WEB | LOSS | PH-503 | 649 | 370.39 | 149 | 0 | 90034 | 2F8C87 | 16 | 1 | R01\|R02\|R05 | DENIED |
| 40718336 | 2026-06-01 08:55 | BRL | WEB | DAMAGE | PH-702 | 1099 | 633.51 | 149 | 205 | 95205 | 00DDD6 | 133 | 0 |   | APPROVED |
| 40718344 | 2026-06-01 08:58 | UNM | WEB | LOSS | PH-402 | 449 | 242.23 | 99 | 0 | 94509 | 973C61 | 1479 | 1 |   | APPROVED |
| 40718347 | 2026-06-01 09:02 | UNM | WEB | LOSS | PH-503 | 649 | 363.99 | 149 | 0 | 92010 | 60ACF0 | 487 | 0 |   | APPROVED |
| 40718350 | 2026-06-01 09:03 | UNM | WEB | MALF | PH-402 | 449 | 251.72 | 79 | 64 | 92054 | 261876 | 546 | 0 |   | APPROVED |
| 40718354 | 2026-06-01 09:03 | PCW | APP | DAMAGE | PH-604 | 899 | 548.89 | 129 | 171 | 95136 | CFB3CE | 164 | 0 |   | APPROVED |
| 40718355 | 2026-06-01 09:13 | PCW | CALL | MALF | PH-702 | 1099 | 651.48 | 149 | 205 | 93906 | F72A20 | 104 | 0 |   | APPROVED |
| 40718359 | 2026-06-01 09:17 | UNM | CALL | LOSS | PH-601 | 799 | 455.84 | 199 | 0 | 94116 | AB8CA0 | 296 | 0 |   | APPROVED |
| 40718367 | 2026-06-01 09:20 | PCW | WEB | DAMAGE | PH-702 | 1099 | 641.6 | 149 | 205 | 90026 | 144274 | 289 | 1 |   | APPROVED |
| 40718375 | 2026-06-01 09:23 | PCW | APP | DAMAGE | PH-301 | 279 | 157.39 | 49 | 31 | 94112 | 3BC362 | 77 | 0 |   | APPROVED |
| 40718378 | 2026-06-01 09:27 | PCW | APP | DAMAGE | PH-402 | 449 | 251.19 | 79 | 64 | 95831 | 36E1E5 | 372 | 0 |   | APPROVED |
| 40718382 | 2026-06-01 09:35 | UNM | WEB | MALF | PH-601 | 799 | 479 | 129 | 148 | 92101 | E9824C | 662 | 0 |   | APPROVED |
| 40718386 | 2026-06-01 09:40 | BRL | STORE | DAMAGE | PH-301 | 279 | 153.24 | 49 | 31 | 92126 | 2610AC | 821 | 0 |   | APPROVED |
| 40718394 | 2026-06-01 09:40 | PCW | APP | DAMAGE | PH-604 | 899 | 535.84 | 129 | 171 | 94110 | 3C5A6C | 235 | 0 |   | APPROVED |
| 40718397 | 2026-06-01 09:51 | PCW | APP | DAMAGE | PH-301 | 279 | 160.39 | 49 | 31 | 95076 | C13920 | 125 | 1 |   | APPROVED |
| 40718398 | 2026-06-01 09:55 | UNM | CALL | LOSS | PH-601 | 799 | 456.29 | 199 | 0 | 92801 | BD82AC | 1249 | 0 |   | APPROVED |
| 40718405 | 2026-06-01 10:01 | BRL | WEB | MALF | PH-711 | 1299 | 759.49 | 149 | 236 | 92101 | 64CA65 | 136 | 1 |   | APPROVED |
| 40718411 | 2026-06-01 10:05 | PCW | WEB | LOSS | PH-604 | 899 | 549.26 | 199 | 0 | 95129 | D1EFE8 | 259 | 0 |   | APPROVED |
| 40718419 | 2026-06-01 10:14 | PCW | APP | LOSS | TB-520 | 749 | 422.71 | 149 | 0 | 93901 | 628C85 | 143 | 0 |   | APPROVED |
| 40718422 | 2026-06-01 10:15 | BRL | STORE | LOSS | WR-410 | 429 | 233.02 | 99 | 0 | 94550 | FE2A37 | 749 | 1 |   | APPROVED |
| 40718428 | 2026-06-01 10:15 | PCW | APP | DAMAGE | PH-711 | 1299 | 746.86 | 149 | 236 | 94086 | 558624 | 124 | 1 |   | APPROVED |
| 40718436 | 2026-06-01 10:17 | PCW | APP | LOSS | PH-702 | 1099 | 655.55 | 249 | 0 | 95355 | 48DD8E | 240 | 0 |   | APPROVED |
| 40718443 | 2026-06-01 10:20 | PCW | APP | LOSS | PH-503 | 649 | 367.82 | 149 | 0 | 92801 | 9A1589 | 555 | 0 |   | APPROVED |
| 40718445 | 2026-06-01 10:24 | BRL | CALL | LOSS | PH-604 | 899 | 523.25 | 199 | 0 | 93701 | C6C7F2 | 108 | 0 | R04 | APPROVED |
| 40718448 | 2026-06-01 10:26 | PCW | WEB | LOSS | PH-301 | 279 | 157.78 | 69 | 0 | 92026 | E61935 | 546 | 0 |   | APPROVED |
| 40718452 | 2026-06-01 10:27 | UNM | WEB | DAMAGE | PH-604 | 899 | 532.28 | 129 | 171 | 93065 | 01977C | 278 | 0 |   | APPROVED |
| 40718460 | 2026-06-01 10:28 | UNM | WEB | LOSS | PH-503 | 649 | 372.58 | 149 | 0 | 92115 | 2C9AFE | 321 | 1 |   | APPROVED |
| 40718466 | 2026-06-01 10:30 | UNM | CALL | THEFT | PH-301 | 279 | 162.22 | 69 | 0 | 95035 | AC0904 | 337 | 0 |   | APPROVED |
| 40718467 | 2026-06-01 10:36 | PCW | WEB | DAMAGE | PH-503 | 649 | 368.7 | 99 | 112 | 93906 | BE4E3B | 1504 | 0 |   | APPROVED |
| 40718473 | 2026-06-01 10:36 | UNM | WEB | DAMAGE | PH-402 | 449 | 242.63 | 79 | 64 | 95125 | 928122 | 209 | 0 |   | APPROVED |

… (18,541 more rows and more columns in the original file)

**Sheet: Fields**

| Field | Meaning |
|---|---|
| claim\_id | Claim number |
| filed\_at | Date and time the claim was filed (Pacific) |
| program | PCW = Pacific Crest Wireless, UNM = Unity Mobile, BRL = Barlow Electronics |
| channel | APP = Pacific Crest customer app, WEB = Almaden claims site, CALL = contact center, STORE = Barlow service desk |
| claim\_type | LOSS, THEFT, DAMAGE (accidental), MALF (malfunction). Photos are required on DAMAGE only. |
| device\_sku | Device class |
| msrp | Retail list price, USD |
| unit\_cost | What the replacement unit costs us on the day, USD |
| deductible | Deductible charged on the claim, USD |
| salvage\_est | Expected recovery on the returned device, USD (0 on loss and theft) |
| ship\_zip | Ship-to ZIP |
| ship\_to\_key | Hashed ship-to address |
| enrolled\_days | Days from enrollment to filing |
| prior\_claims\_12m | Approved claims on the account in the previous 12 months |
| rule\_hits | Rules hit at filing, separated by \|. Blank = no hit. See Rules tab. |
| decision | APPROVED = released to ship. DENIED = not shipped, fraud confirmed. PAID-CONF = shipped, fraud confirmed afterward. |
| released\_at | When the replacement was released to the warehouse. Blank if denied. |
| review\_arm | RUL, AUD, LNK or blank. Defined in the pilot protocol, section 4. |
| review\_closed | When the reviewer closed the file |
| fraud\_ind | Y = reviewer confirmed fraud. Default N. |
| case\_ref | Investigation case number, if any |
| Extract | CLM\_PILOT\_0601\_0823, run 2026-09-28 06:40 PT. 18,600 claims filed June 1 to August 23, 2026. All reviews closed. |

**Sheet: Rules**

| Rule | Fires when | Last changed | Owner |
|---|---|---|---|
| R01 | Second claim on the same serial number or line within 90 days | 2025-02-11 | Claims Integrity |
| R02 | Claim filed within 30 days of enrollment | 2024-08-20 | Claims Integrity |
| R03 | Ship-to address differs from the billing address and was added in the last 14 days | 2025-06-03 | Claims Integrity |
| R04 | LOSS or THEFT claim shipping to a ZIP on the High-Loss ZIP list | 2019-11-18 | Claims Integrity |
| R05 | LOSS or THEFT claim where the device was seen on the network after the reported loss time | 2025-02-11 | Claims Integrity |
| R06 | Deductible card name does not match the account holder | 2023-10-05 | Claims Integrity |
| R09 | Third or later claim on the account in 12 months | 2022-01-03 | Tamarack National (underwriter) |
| High-Loss ZIP list (R04) | 95116, 95122, 95127, 94601, 94621, 94801, 90003, 90011, 93701, 93706, 95205 | 2019-11-18 |   |
| R07 and R08 were withdrawn in 2023. |   |   |   |

## pilot\_protocol\_v1.4.docx

[Open the file](inputs/pilot_protocol_v1.4.docx) · Word document, 38 KB

#### Claims Technology Pilot: Protocol and As-Run Notes

Almaden Device Protection, Claims Integrity and Claims Data Engineering  
Version 1.4, September 29, 2026. Prepared by Jamal Hart. Approved by Virginia Riley.

##### 1. Purpose

Three vendors scored live California claims side by side for twelve weeks so that Almaden can decide whether to add any of them to the rule engine that now selects claims for manual review before a replacement ships.

##### 2. Scope

Every claim filed June 1 to August 23, 2026 under three programs: Pacific Crest Wireless (PCW), Unity Mobile (UNM) and Barlow Electronics (BRL). 18,600 claims. These are the three programs the first contract would cover. All are insured claims under policies underwritten by Tamarack National Insurance Company and issued in California. Almaden adjusts the claims as administrator.

##### 3. How the vendors ran

The pilot ran in shadow. Vendor scores were written to a log and did not hold, release or deny any claim. Reviewers and investigators could not see them. The rule engine ran as usual and every claim that hit a rule was held for manual review before release.

| **Vendor**    | **What it scores**     | **When a score arrives**                                                                                                                                           | **Scale** | **Default threshold** |
|---------------|------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------|-----------------------|
| SentryPace    | All claims             | At filing, then again on each claim status event for 30 days                                                                                                       | 0 to 999  | 650                   |
| LatticeHarbor | All claims             | Nightly batch starting 2:00 am, covering claims filed through the previous midnight. A claim is rescored on later nights for 7 days and logged if the score moves. | 0 to 100  | 70                    |
| Veriglass     | DAMAGE claims (photos) | Within minutes of filing                                                                                                                                           | 0 to 100  | 60                    |

Each log row is one score as received, time-stamped in Pacific time. The scorecard carries the last score received for each claim as its score of record.

##### 4. Review arms

| **Code** | **Which claims**                                  | **How selected**                                                                                | **When reviewed**                                                                      |
|----------|---------------------------------------------------|-------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------|
| RUL      | Claims with at least one rule hit                 | All of them                                                                                     | Before release. The claim is held.                                                     |
| AUD      | Claims with no rule hit                           | Random draw at filing: 1 in 4 where unit cost is \$500 or more, 1 in 10 where it is under \$500 | After shipment, by the contract review team. The customer is not contacted or delayed. |
| LNK      | Claims with no rule hit and not in the audit draw | Pulled in by an investigator working an open case                                               | After shipment                                                                         |
| (blank)  | All remaining claims                              | Not reviewed                                                                                    | Not applicable                                                                         |

Reviewers in all three arms used the same fraud confirmation standard (CI-SOP-11). The contract review team was funded for the pilot only and has been released.

##### 5. Outcome field

fraud_ind is set to Y when a reviewer confirms fraud in any arm. It defaults to N when the claim record is created.

##### 6. Rules during the pilot

No rule was added, changed or withdrawn between May 18 and August 23. A claim can hit more than one rule. SentryPace receives our rule hits in its intake payload. LatticeHarbor and Veriglass do not.

##### 7. Data history and versions

LatticeHarbor was loaded with 24 months of claim history before go-live (release 5.8 throughout). SentryPace ran model 4.1 throughout. Veriglass ran engine 2026.2 throughout. Photos reach Veriglass in whatever form they reach us. App photos come through the Pacific Crest gateway, and web and store photos are uploaded to us directly.

##### 8. As-run notes

- June 19 and July 3: warehouse closed. Claims released the next ship day.

- July 14: LatticeHarbor batch started at 2:06 am after a credentials reset. No claims missed.

- Case CI-2026-0417 ran during the pilot. Its claims carry the case number in case_ref.

- Rule-review time averaged 28 minutes per claim across the twelve weeks.

## pilot\_scorecard.xlsx

[Open the file](inputs/pilot_scorecard.xlsx) · Excel workbook, 7 KB

**Sheet: Scorecard**

| Claims technology pilot: vendor scorecard |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Pilot claims filed June 1 to August 23, 2026. Vendor default thresholds. Score of record vs fraud\_ind. |   |   |   |   |   |   |   |   |   |   |   |
| Vendor | Threshold | Claims scored | Alerts | Alert rate | Confirmed fraud in alerts | Precision | Recall | AUC | Confirmed fraud also hit by our rules | Retail value of confirmed fraud | Rank |
| SentryPace | 650 | 18600 | 977 | 0.0525 | 480 | 0.4913 | 0.8727 | 0.976 | 343 | 449780 | 1 |
| LatticeHarbor | 70 | 18600 | 944 | 0.0508 | 208 | 0.2203 | 0.3782 | 0.852 | 110 | 221522 | 2 |
| Veriglass | 60 | 7807 | 619 | 0.0333 | 21 | 0.0339 | 0.0382 | 0.602 | 6 | 19179 | 3 |
| Confirmed fraud in pilot file |   |   |   |   | 550 |   |   |   |   |   |   |

**Sheet: By program**

| Vendor | Program | Alerts | Confirmed | Precision |
|---|---|---|---|---|
| SentryPace | PCW | 475 | 259 | 0.545 |
| SentryPace | UNM | 300 | 128 | 0.427 |
| SentryPace | BRL | 202 | 93 | 0.46 |
| LatticeHarbor | PCW | 452 | 128 | 0.283 |
| LatticeHarbor | UNM | 315 | 52 | 0.165 |
| LatticeHarbor | BRL | 177 | 28 | 0.158 |
| Veriglass | PCW | 470 | 14 | 0.03 |
| Veriglass | UNM | 80 | 3 | 0.037 |
| Veriglass | BRL | 69 | 4 | 0.058 |

**Sheet: By month**

| Vendor | Month | Alerts | Confirmed | Precision |
|---|---|---|---|---|
| SentryPace | June | 402 | 212 | 0.527 |
| SentryPace | July | 360 | 166 | 0.461 |
| SentryPace | August (to 23rd) | 215 | 102 | 0.474 |
| LatticeHarbor | June | 402 | 117 | 0.291 |
| LatticeHarbor | July | 311 | 55 | 0.177 |
| LatticeHarbor | August (to 23rd) | 231 | 36 | 0.156 |
| Veriglass | June | 217 | 7 | 0.032 |
| Veriglass | July | 218 | 7 | 0.032 |
| Veriglass | August (to 23rd) | 184 | 7 | 0.038 |

## program\_service\_schedule\_2027.pdf

[Open the file](inputs/program_service_schedule_2027.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Almaden Device Protection | Program Service Schedule, Claims Handling | ADP-PSS-2027-01
Page 1
Program Service Schedule: Claims Handling
Document ADP-PSS-2027-01. Effective January 1, 2027. Executed September 18, 2026.
Almaden Device Protection ("Almaden") with Pacific Crest Wireless, Unity Mobile and Barlow Electronics (each a
"Partner"), and acknowledged by Tamarack National Insurance Company ("Underwriter"). The terms are the same for
each Partner.
1. Definitions
1.1 "Claim" means a request for repair or replacement filed under a Program by any channel.
1.2 "Held Claim" means a Claim that Almaden places in manual review before releasing it to ship, whatever the source
of the referral and whatever the result.
1.3 "Ship Day" means Monday to Saturday, except published warehouse holidays.
1.4 "Program-Month" means one Program in one calendar month, measured by the date the Claim was filed.
2. Release and shipping
2.1 A Claim that is approved without manual review before 3:00 pm Pacific on a Ship Day ships that day. All others
ship the next Ship Day.
2.2 Almaden may not delay an approved Claim to wait for a system process. Only a Held Claim may be kept back.
2.3 Almaden will meet 2.1 on at least 97% of Claims that are not Held Claims in each Program-Month.
3. Limit on manual review
3.1 Held Claims may not exceed 8.5% of Claims filed in any Program-Month.
3.2 If the limit is passed, Almaden will credit the Partner $12,500 for that Program-Month. Two credits in any six
months allow the Partner to audit Almaden's referral criteria.
3.3 Review of a Claim after it has shipped does not count toward the limit.
4. Photos
4.1 Photos taken in the Pacific Crest app pass through the Pacific Crest gateway. The gateway reduces each photo to
1,280 pixels on the long side, removes embedded metadata and saves it again as a JPEG before sending it to Almaden.
4.2 Changes to the gateway are made in Pacific Crest's two release windows, March and September, and must be
requested 120 days ahead.
5. Underwriter conditions
5.1 Every third or later Claim on an account in a rolling 12 months must be reviewed before release (Almaden rule
R09). This is a condition of the Underwriter's delegation and cannot be waived by Almaden or a Partner.
5.2 Other referral rules are set by Almaden. Almaden will give the Partners and the Underwriter 30 days' written notice
before adding or withdrawing a rule or an automated referral source.
6. Partner data
6.1 Partner customer data may be used only to administer the Programs. Almaden may not allow a supplier to use it to
develop or improve products for others.
6.2 Suppliers that receive Partner customer data must delete it within 90 days after their service ends.

--- page 2 of 2 ---
Almaden Device Protection | Program Service Schedule, Claims Handling | ADP-PSS-2027-01
Page 2
7. Claims handling
7.1 Almaden will handle all Claims under these Programs in line with the laws and regulations that apply to the
Underwriter and to Almaden as its administrator.
7.2 Almaden will not tell a customer that a Claim was denied for suspected fraud without approval from Claims
Integrity.
Party
Signed by
Date
Almaden Device Protection
Steven Chavez, SVP Claims Operations
September 18, 2026
Pacific Crest Wireless
Authorized signatory on file
September 16, 2026
Unity Mobile
Authorized signatory on file
September 17, 2026
Barlow Electronics
Authorized signatory on file
September 11, 2026
```

## scorelog\_latticeharbor.csv

[Open the file](inputs/scorelog_latticeharbor.csv) · CSV table, 652 KB

| claim\_id | scored\_at | score | links |
|---|---|---|---|
| 40718557 | 2026-06-02 02:08 | 22 |   |
| 40718782 | 2026-06-02 02:08 | 16 |   |
| 40719023 | 2026-06-02 02:08 | 18 |   |
| 40719052 | 2026-06-02 02:08 | 26 |   |
| 40719059 | 2026-06-02 02:08 | 3 |   |
| 40719310 | 2026-06-02 02:08 | 13 |   |
| 40718285 | 2026-06-02 02:09 | 31 |   |
| 40718347 | 2026-06-02 02:09 | 23 |   |
| 40718902 | 2026-06-02 02:09 | 11 |   |
| 40718234 | 2026-06-02 02:10 | 6 |   |
| 40718239 | 2026-06-02 02:10 | 4 |   |
| 40718452 | 2026-06-02 02:10 | 15 |   |
| 40718466 | 2026-06-02 02:10 | 1 |   |
| 40718599 | 2026-06-02 02:10 | 32 |   |
| 40718618 | 2026-06-02 02:10 | 15 |   |
| 40718623 | 2026-06-02 02:10 | 37 |   |
| 40718704 | 2026-06-02 02:10 | 36 |   |
| 40718904 | 2026-06-02 02:10 | 14 |   |
| 40719176 | 2026-06-02 02:10 | 4 |   |
| 40719384 | 2026-06-02 02:10 | 26 |   |
| 40719411 | 2026-06-02 02:10 | 9 |   |
| 40718658 | 2026-06-02 02:11 | 50 | ADDR\|CARD |
| 40718871 | 2026-06-02 02:11 | 3 |   |
| 40719218 | 2026-06-02 02:11 | 34 |   |
| 40718513 | 2026-06-02 02:12 | 35 |   |
| 40718802 | 2026-06-02 02:12 | 33 |   |
| 40719326 | 2026-06-02 02:12 | 25 |   |
| 40719405 | 2026-06-02 02:12 | 28 |   |
| 40718747 | 2026-06-02 02:13 | 13 |   |
| 40718834 | 2026-06-02 02:13 | 31 |   |
| 40718848 | 2026-06-02 02:13 | 4 |   |
| 40718925 | 2026-06-02 02:13 | 71 | CARD |
| 40719160 | 2026-06-02 02:13 | 17 |   |
| 40718240 | 2026-06-02 02:14 | 20 |   |
| 40718701 | 2026-06-02 02:14 | 41 | PHONE |
| 40718785 | 2026-06-02 02:14 | 20 |   |
| 40718924 | 2026-06-02 02:14 | 24 |   |
| 40719193 | 2026-06-02 02:14 | 9 |   |
| 40719270 | 2026-06-02 02:14 | 26 |   |
| 40718850 | 2026-06-02 02:15 | 10 |   |
| 40719250 | 2026-06-02 02:15 | 12 |   |
| 40719430 | 2026-06-02 02:15 | 36 |   |
| 40718411 | 2026-06-02 02:16 | 5 |   |
| 40718507 | 2026-06-02 02:16 | 12 |   |
| 40718732 | 2026-06-02 02:16 | 23 |   |
| 40718777 | 2026-06-02 02:16 | 8 |   |
| 40718911 | 2026-06-02 02:16 | 18 |   |
| 40718960 | 2026-06-02 02:16 | 28 |   |
| 40719114 | 2026-06-02 02:16 | 19 |   |
| 40719490 | 2026-06-02 02:16 | 32 |   |
| 40718250 | 2026-06-02 02:17 | 15 |   |
| 40718397 | 2026-06-02 02:17 | 53 | PHONE |
| 40718493 | 2026-06-02 02:17 | 8 |   |
| 40718653 | 2026-06-02 02:17 | 13 |   |
| 40718894 | 2026-06-02 02:17 | 1 |   |
| 40719040 | 2026-06-02 02:17 | 5 |   |
| 40719256 | 2026-06-02 02:17 | 31 |   |
| 40719284 | 2026-06-02 02:17 | 21 |   |
| 40718218 | 2026-06-02 02:18 | 45 | DEVICE\|CARD |

… (21,595 more rows in the original file)

## scorelog\_sentrypace.csv

[Open the file](inputs/scorelog_sentrypace.csv) · CSV table, 1.0 MB

| claim\_id | scored\_at | score | event | reasons |
|---|---|---|---|---|
| 40718212 | 2026-06-01 00:09 | 410 | intake |   |
| 40718218 | 2026-06-01 00:26 | 17 | intake |   |
| 40718224 | 2026-06-01 00:27 | 96 | intake |   |
| 40718227 | 2026-06-01 00:52 | 260 | intake |   |
| 40718234 | 2026-06-01 01:10 | 351 | intake |   |
| 40718239 | 2026-06-01 01:59 | 351 | intake |   |
| 40718240 | 2026-06-01 04:19 | 587 | intake | VELOCITY |
| 40718243 | 2026-06-01 05:38 | 398 | intake |   |
| 40718246 | 2026-06-01 05:48 | 456 | intake |   |
| 40718250 | 2026-06-01 05:58 | 424 | intake |   |
| 40718254 | 2026-06-01 06:40 | 573 | intake | DEV\_AGE |
| 40718255 | 2026-06-01 06:54 | 266 | intake |   |
| 40718260 | 2026-06-01 07:18 | 486 | intake |   |
| 40718263 | 2026-06-01 07:25 | 439 | intake |   |
| 40718264 | 2026-06-01 07:26 | 398 | intake |   |
| 40718268 | 2026-06-01 07:36 | 140 | intake |   |
| 40718270 | 2026-06-01 07:41 | 358 | intake |   |
| 40718277 | 2026-06-01 07:44 | 478 | intake | HOST\_FLAG |
| 40718277 | 2026-06-01 07:48 | 625 | status | HOST\_FLAG\|STATUS\_CHG |
| 40718285 | 2026-06-01 07:55 | 185 | intake |   |
| 40718288 | 2026-06-01 08:07 | 12 | intake |   |
| 40718295 | 2026-06-01 08:10 | 582 | intake | DEV\_AGE |
| 40718300 | 2026-06-01 08:18 | 284 | intake |   |
| 40718308 | 2026-06-01 08:20 | 499 | intake |   |
| 40718309 | 2026-06-01 08:24 | 545 | intake |   |
| 40718315 | 2026-06-01 08:33 | 434 | intake | HOST\_FLAG |
| 40718322 | 2026-06-01 08:36 | 112 | intake |   |
| 40718326 | 2026-06-01 08:36 | 201 | intake |   |
| 40718328 | 2026-06-01 08:36 | 589 | intake | VELOCITY |
| 40718315 | 2026-06-01 08:37 | 536 | status | HOST\_FLAG\|STATUS\_CHG |
| 40718333 | 2026-06-01 08:44 | 364 | intake |   |
| 40718334 | 2026-06-01 08:44 | 478 | intake | HOST\_FLAG |
| 40718334 | 2026-06-01 08:46 | 583 | status | HOST\_FLAG\|STATUS\_CHG |
| 40718336 | 2026-06-01 08:55 | 403 | intake | GEO\_IDX |
| 40718344 | 2026-06-01 08:59 | 157 | intake |   |
| 40718347 | 2026-06-01 09:02 | 367 | intake |   |
| 40718350 | 2026-06-01 09:03 | 599 | intake | SESS\_PASTE |
| 40718354 | 2026-06-01 09:04 | 345 | intake |   |
| 40718355 | 2026-06-01 09:13 | 620 | intake | DEV\_AGE |
| 40718359 | 2026-06-01 09:17 | 435 | intake |   |
| 40718367 | 2026-06-01 09:20 | 283 | intake |   |
| 40718375 | 2026-06-01 09:23 | 275 | intake |   |
| 40718378 | 2026-06-01 09:27 | 123 | intake |   |
| 40718382 | 2026-06-01 09:36 | 452 | intake |   |
| 40718394 | 2026-06-01 09:40 | 262 | intake |   |
| 40718386 | 2026-06-01 09:41 | 330 | intake |   |
| 40718397 | 2026-06-01 09:52 | 524 | intake |   |
| 40718398 | 2026-06-01 09:55 | 444 | intake |   |
| 40718405 | 2026-06-01 10:01 | 323 | intake |   |
| 40718411 | 2026-06-01 10:05 | 602 | intake | DEV\_AGE |
| 40718419 | 2026-06-01 10:14 | 267 | intake |   |
| 40718422 | 2026-06-01 10:15 | 242 | intake |   |
| 40718428 | 2026-06-01 10:15 | 91 | intake |   |
| 40718436 | 2026-06-01 10:17 | 317 | intake |   |
| 40718443 | 2026-06-01 10:20 | 24 | intake |   |
| 40718445 | 2026-06-01 10:25 | 598 | intake | GEO\_IDX\|HOST\_FLAG |
| 40718445 | 2026-06-01 10:26 | 735 | status | HOST\_FLAG\|STATUS\_CHG |
| 40718448 | 2026-06-01 10:26 | 214 | intake |   |
| 40718452 | 2026-06-01 10:27 | 309 | intake |   |

… (25,481 more rows in the original file)

## scorelog\_veriglass.csv

[Open the file](inputs/scorelog_veriglass.csv) · CSV table, 285 KB

| claim\_id | scored\_at | score | signals |
|---|---|---|---|
| 40718212 | 2026-06-01 00:09 | 6 |   |
| 40718246 | 2026-06-01 05:48 | 61 | SPLICE |
| 40718250 | 2026-06-01 06:01 | 38 |   |
| 40718255 | 2026-06-01 06:57 | 16 | META\_ABSENT\|DBL\_COMPRESS |
| 40718260 | 2026-06-01 07:19 | 17 |   |
| 40718263 | 2026-06-01 07:27 | 12 |   |
| 40718264 | 2026-06-01 07:28 | 31 | META\_ABSENT\|DBL\_COMPRESS |
| 40718270 | 2026-06-01 07:43 | 40 | META\_ABSENT\|DBL\_COMPRESS |
| 40718288 | 2026-06-01 08:09 | 4 |   |
| 40718295 | 2026-06-01 08:10 | 7 |   |
| 40718300 | 2026-06-01 08:18 | 40 |   |
| 40718308 | 2026-06-01 08:22 | 18 |   |
| 40718309 | 2026-06-01 08:23 | 94 | META\_ABSENT\|DBL\_COMPRESS |
| 40718336 | 2026-06-01 08:57 | 8 |   |
| 40718354 | 2026-06-01 09:06 | 38 | META\_ABSENT\|DBL\_COMPRESS |
| 40718367 | 2026-06-01 09:23 | 7 |   |
| 40718375 | 2026-06-01 09:24 | 67 | META\_ABSENT\|DBL\_COMPRESS |
| 40718378 | 2026-06-01 09:28 | 28 | META\_ABSENT\|DBL\_COMPRESS |
| 40718394 | 2026-06-01 09:40 | 67 | META\_ABSENT\|DBL\_COMPRESS |
| 40718386 | 2026-06-01 09:43 | 20 |   |
| 40718397 | 2026-06-01 09:54 | 50 | META\_ABSENT\|DBL\_COMPRESS |
| 40718428 | 2026-06-01 10:18 | 44 | META\_ABSENT\|DBL\_COMPRESS |
| 40718452 | 2026-06-01 10:27 | 32 | META\_ABSENT |
| 40718467 | 2026-06-01 10:38 | 34 |   |
| 40718473 | 2026-06-01 10:38 | 21 |   |
| 40718507 | 2026-06-01 10:59 | 59 | GEN\_TEXTURE |
| 40718524 | 2026-06-01 11:03 | 33 | META\_ABSENT\|DBL\_COMPRESS |
| 40718546 | 2026-06-01 11:15 | 26 | META\_ABSENT |
| 40718562 | 2026-06-01 11:27 | 52 | META\_ABSENT\|DBL\_COMPRESS |
| 40718576 | 2026-06-01 11:33 | 3 |   |
| 40718581 | 2026-06-01 11:47 | 37 | META\_ABSENT\|DBL\_COMPRESS |
| 40718584 | 2026-06-01 11:51 | 26 |   |
| 40718593 | 2026-06-01 11:57 | 11 |   |
| 40718596 | 2026-06-01 12:04 | 54 | META\_ABSENT\|DBL\_COMPRESS |
| 40718605 | 2026-06-01 12:09 | 22 |   |
| 40718635 | 2026-06-01 12:29 | 16 |   |
| 40718639 | 2026-06-01 12:30 | 19 |   |
| 40718645 | 2026-06-01 12:39 | 31 |   |
| 40718648 | 2026-06-01 12:42 | 15 |   |
| 40718664 | 2026-06-01 12:56 | 32 |   |
| 40718686 | 2026-06-01 13:08 | 54 | META\_ABSENT\|DBL\_COMPRESS |
| 40718694 | 2026-06-01 13:15 | 24 |   |
| 40718711 | 2026-06-01 13:20 | 33 | META\_ABSENT\|DBL\_COMPRESS |
| 40718725 | 2026-06-01 13:23 | 6 |   |
| 40718719 | 2026-06-01 13:24 | 54 | META\_ABSENT\|DBL\_COMPRESS |
| 40718744 | 2026-06-01 13:28 | 31 |   |
| 40718754 | 2026-06-01 13:34 | 20 |   |
| 40718764 | 2026-06-01 13:38 | 10 |   |
| 40718770 | 2026-06-01 13:40 | 6 |   |
| 40718776 | 2026-06-01 13:44 | 4 |   |
| 40718780 | 2026-06-01 13:49 | 74 | WEB\_MATCH |
| 40718785 | 2026-06-01 13:53 | 27 |   |
| 40718806 | 2026-06-01 14:18 | 15 |   |
| 40718813 | 2026-06-01 14:24 | 25 | META\_ABSENT |
| 40718820 | 2026-06-01 14:36 | 20 |   |
| 40718832 | 2026-06-01 14:39 | 15 |   |
| 40718838 | 2026-06-01 14:50 | 36 |   |
| 40718841 | 2026-06-01 14:51 | 57 | META\_ABSENT\|DBL\_COMPRESS |
| 40718848 | 2026-06-01 14:52 | 92 | META\_ABSENT\|DBL\_COMPRESS |

… (7,748 more rows in the original file)

## vendor\_latticeharbor\_final\_submission.pdf

[Open the file](inputs/vendor_latticeharbor_final_submission.pdf) · PDF, 4 KB

```
LatticeHarbor Analytics LLC | Response to Almaden Device Protection | October 6, 2026
Page 1
LatticeHarbor Link Graph
Final submission to Almaden Device Protection, October 6, 2026. Prices held to January 31, 2027.
What we do
Link Graph joins claims that share addresses, phone numbers, payment cards or devices, including near
matches, and scores each claim on the company it keeps. It does not use age, name, language, ZIP code or
neighborhood as a risk input. Addresses are used only to match one claim to another.
Pilot results
Link Graph alerted on 944 pilot claims at the default threshold of 70. 208 are confirmed fraud in your file, with
a retail value of $221,522. At that pace the program identifies $960 thousand in fraud a year. 98 of the 208
had not hit any of your rules.
All 58 claims in the Hayward address cluster reached a score of 80 or more.
Editions
Edition
How it runs
Annual fee, three programs
Link Graph Batch
(piloted)
Nightly run from 2:00 am. Claims filed through
midnight are scored, and earlier claims are rescored
for 7 days as new links appear.
$51,000 on a 36-month term, or
$60,000 on a 12-month term with
renewal at the same price
Link Graph Stream
Scores each claim within 30 seconds of filing against
the graph as it stands. Generally available since
August 2026. Not part of your pilot.
Add $48,000 to the Batch fee
A 90-day paid evaluation of Stream alongside a Batch contract costs $9,000, credited if you upgrade.
Implementation
$24,000 one time. Ten weeks from signature. One integration to your claims system, with the alert and its
linked claims delivered to the reviewer screen.
Scores and links
Scores run from 0 to 100. Scores of 40 and above return the link types found: ADDR, PHONE, CARD,
DEVICE. Most clients set the alert threshold between 70 and 85. You control the threshold. Release notes
are sent 45 days before any scoring change, and clients may stay on a release for up to 12 months.
Data
Your data stays in a single-tenant store and is not used for other clients. It is deleted within 60 days of
contract end.
Known limits
Link Graph needs links. It will not see a one-person claim with no history, and the first few claims in a new
cluster may score low until enough of them exist.
```

## vendor\_sentrypace\_final\_submission.pdf

[Open the file](inputs/vendor_sentrypace_final_submission.pdf) · PDF, 36 KB

```
--- page 1 of 2 ---
SentryPace, Inc. | Final submission to Almaden Device Protection | October 5, 2026
Page 1
SentryPace Claims Risk: Final Submission
For the Almaden Device Protection technology selection. Submitted October 5, 2026. Offer valid to
December 31, 2026.
Pilot results
On your own outcomes file, SentryPace alerted on 480 of 550 confirmed fraud claims (87.3%) while alerting
on only 5.3% of claims. About one alert in two was confirmed fraud. The confirmed claims carried $449,780
in retail device value over twelve weeks, or $1.95 million a year.
Source: Almaden pilot scorecard, October 1, 2026. Score of record, default threshold 650.
How the score works
Each claim gets a score from 0 to 999 when it is filed. The model combines four groups of inputs. The
weights below are for model 4.1.
Input group
Examples
Share of model gain
Session behavior
Paste events, time on form, device age
24%
Claim and account
Claim velocity, enrollment age, device tier
21%
Host signals
Your rule hits and claim status
31%
Regional loss index
Ship-to ZIP, based on historic claim frequency and severity
24%
A score is not static. For 30 days after filing, each status event you post to the claim (held, released,
reviewed, closed, returned) triggers a refresh, so the score reflects everything known about the claim. Intake
and refresh scores are both returned to your log and labelled intake and status.
Reason codes: GEO_IDX (regional loss index), HOST_FLAG (host rule hit), STATUS_CHG (status event),
SESS_PASTE, DEV_AGE, VELOCITY (session and device signals). Up to two are returned per score.
Commercial terms
Item
Price
Platform fee, your three programs
$60,000 a year
Scoring
$0.38 per claim filed, refreshes included
Implementation
$18,000 one time, 8 weeks
Term
24 months. No termination for convenience.

--- page 2 of 2 ---
SentryPace, Inc. | Final submission to Almaden Device Protection | October 5, 2026
Page 2
Data and model updates
Claim records and outcomes you send are retained for 36 months and used to improve the SentryPace
shared model for all clients. Model updates are released quarterly and applied automatically.
```

## vendor\_veriglass\_final\_submission.pdf

[Open the file](inputs/vendor_veriglass_final_submission.pdf) · PDF, 3 KB

```
Veriglass Imaging Corp. | Almaden Device Protection submission | October 2, 2026
Page 1
Veriglass Photo Integrity
Submission to the Almaden Device Protection technology selection, October 2, 2026. Prices valid for 90
days.
Summary
Veriglass examines damage photos for signs that they were edited, generated or copied. We scored 7,807
damage claims in your pilot and alerted on 619 at the default threshold of 60. Your file shows 21 of these as
confirmed fraud. In our own laboratory benchmark of 20,000 images, half of them manipulated, Veriglass
was correct on 97.1%.
Signals
Code
Meaning
META_ABSENT
The photo carries no camera or capture metadata. Adds to the score.
DBL_COMPRESS
The photo was saved as a JPEG more than once. Adds to the score.
WEB_MATCH
The photo, or a near copy, was found on the public web or in an earlier claim.
SPLICE
A region of the photo does not match its surroundings.
GEN_TEXTURE
Texture patterns common in generated images.
Every photo set gets a score from 0 to 100. One or more codes may be returned. The score combines all
signals.
Recommended capture
Results are best on original camera files. Veriglass offers a capture kit for customer apps that signs the photo
at the moment it is taken. The kit is licensed separately at $30,000 a year and must be built into the host app
by its owner.
Commercial terms
Item
Price
Platform fee
$36,000 a year
Photo scoring
$1.35 per damage claim
Implementation
$15,000 one time, 6 weeks
Term
12 months
Data
Photos are deleted after 30 days. Hashes are kept for duplicate matching within your account only. Engine
updates are monthly.
```
