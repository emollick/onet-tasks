# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CEUD-07\_release\_practice.pdf

[Open the file](inputs/CEUD-07_release_practice.pdf) · PDF, 3 KB

```
CEUD-07 Release of customer energy usage data
Vermilion Power & Light Company. Privacy Office: Doris Oliver, Privacy Officer. Revision 4, 2 February
2026. As filed with the Commission.
1. What is covered
Customer energy usage data (CEUD) is any usage figure for a customer and any figure worked out
from one. Baselines, curtailment, usage above baseline and credits are all CEUD.
2. Without consent
CEUD for an individual customer is not released outside the Company without that customer’s written
consent.
A figure for a group of customers may be released without consent if it passes both parts of the 15/15
test:
(a) at least 15 customers make up the figure, and
(b) no one customer makes up more than 15 percent of it.
Only customers with an amount other than zero in the figure are counted.
3. Figures that can be worked out
The test applies to the figure released and to any figure a recipient could work out by combining it with
other figures in the same release, with earlier releases, or with anything else the recipient already
holds. A total that passes on its own is not released if subtracting it from something else leaves a figure
that fails.
A posting to a shared ledger is a release to everyone who can read the ledger. A public filing is a
release to everyone.
4. Who is a recipient
Aggregators are recipients. Enrolling a customer gives an aggregator the customer’s name, address
and meter number. It is not consent to usage data.
Large General Service customers on Flex Hours have signed the data addendum to their service
agreement. It allows their own aggregator to be given group totals for that aggregator’s customers even
where the Large General Service customer makes up more than 15 percent. It does not extend to other
aggregators or to the public.
Commission staff may examine any customer record under the protective order. That is not a release
under this practice.
5. If something has gone out that should not have
Tell the Privacy Office within two business days of finding it. Say what went out, to whom, which
customers, and whether it can be pulled back. The Privacy Office decides on customer notice.
6. Keeping it
The Company keeps no more CEUD than it needs. Encryption is not a substitute for not releasing
something: data encrypted and handed to others is treated as released when the encryption can no
longer be relied on.
```

## FlexHours\_protocol\_v0.4.docx

[Open the file](inputs/FlexHours_protocol_v0.4.docx) · Word document, 39 KB

#### Flex Hours settlement protocol

Version 0.4, working draft. Clyde Wang, Distributed Systems, Vermilion Power & Light Company. 6 January 2026.

##### 1. What this is for

Flex Hours pays three outside aggregators for the energy their customers do not use during winter peak events. We have the meter data and they do not, so they have to trust our number. We would rather they did not have to. At the same time we cannot hand an aggregator, or anyone else on the channel, what a particular house used between five and eight in the evening.

So: every reading goes on the shared ledger as a commitment, and each settlement total goes on with enough information for anyone on the channel to check that it is the total of the committed readings.

##### 2. Parties

| **Party**                                                                         | **Runs a peer**                          | **Sees**                                                       | **Must be able to check**                                       |
|-----------------------------------------------------------------------------------|------------------------------------------|----------------------------------------------------------------|-----------------------------------------------------------------|
| VP&L (head-end, MDMS)                                                             | Yes                                      | Everything                                                     | n/a                                                             |
| Aggregators: Northbeam Flex, Harborline Energy Services, Twin Ports Load Partners | Yes, one each, in their own data centers | Ledger; own list of enrolled customers and meter numbers       | Own settlement total and payment                                |
| Commission staff                                                                  | Yes, read only                           | Ledger; customer records on request under the protective order | Every settlement total; any single reading they choose to audit |
| Participating customer                                                            | No                                       | Own readings in the customer portal                            | That the committed reading is the one on their bill             |

##### 3. What we want from it

- Aggregators do not have to trust VP&L’s arithmetic. VP&L has a reason to keep credits low and the aggregators have a reason to want them high.

- Commission staff can check the same thing from the other side: credits are recovered from all ratepayers, so staff care if a total is too high.

- No one on the channel learns an individual customer’s usage, or whether a given customer curtailed.

- Staff can open any one reading without our help (escrow, section 6).

##### 4. Commitments

##### 4.1 Parameters

Pedersen commitments on NIST P-256, because that is what the HSM and Go standard library have. G is the standard base point. H is the second generator. It is derived from the SHA-256 hash of the public label “VPL-FLEXHOURS-PILOT-H”, so nobody at VP&L picked it and anyone can regenerate it. Values are in params_v0.4.json.

> C = v·G + r·H v = energy in Wh, whole number

##### 4.2 Blinding

Each meter has a 32-byte key in the HSM. Instead of keeping a database of blinding factors we derive them:

> r = HMAC-SHA-256(meter_key, event_id \| kind) mod q  
> kind = "B" baseline, "A" actual

The output is indistinguishable from random without the key, so commitments are perfectly hiding for practical purposes and we can always re-create an opening for staff.

##### 4.3 Posting

One COMMIT record for the baseline and one for the actual, per meter per event, posted together around midday the day after the event once the MDMS has read the meters. Fields: meter_no, event_id, kind, rev, C, escrow_ct.

##### 4.4 Corrections

The ledger is append only. When VEE changes a reading we post a second COMMIT with the same meter, event and kind, rev = 2 and the reason code. The highest rev counts. Nothing else changes, and the old record stays so staff can see that a correction happened.

##### 5. Settlement

Nine days after the event the head-end posts one SETTLE record per aggregator. For the aggregator’s customers i in that event:

> S = Σ (Bᵢ − Aᵢ) R = Σ (r_Bᵢ − r_Aᵢ) mod q  
> payment = S × credit rate

S and R are published in the record. Anyone on the channel adds up the commitments and checks

> Σ (C_Bᵢ − C_Aᵢ) = S·G + R·H

This works because Pedersen commitments add. No individual v or r is revealed, only the sums. If the check passes the total is right, since VP&L cannot open the sum to any other value.

##### 6. Escrow for staff

Each COMMIT record carries escrow_ct, the opening (v, r) encrypted to the Commission staff public key with ECIES on P-256 and AES-256-GCM. Keeping it on the ledger means staff never have to ask us for anything, and we cannot lose it or claim it never existed.

##### 7. Pilot run

112 customers, six events planned for January to March. The Go chaincode and the Python head-end share test values. A full settlement check is a few hundred point additions, well under a second.

##### 8. Still open

- Range proofs on the readings. We run the head-end and the MDMS rejects negative reads, so I have left these out. Happy to be argued with.

- Season 2 sizes. Need Henry’s numbers for transaction limits.

- Proof-of-knowledge on the settlement opening in place of publishing R. Cosmetic as far as I can tell.

- Two more aggregators are expected for season 2. Nothing here depends on there being three.

- Test vectors need writing up properly for whoever owns the chaincode next.

## MDMS-P-118\_reading\_and\_posting.docx

[Open the file](inputs/MDMS-P-118_reading_and_posting.docx) · Word document, 37 KB

#### MDMS-P-118 Flex Hours: reading, validation and posting

Owner: Ebony Kelly, Meter Data Operations. In force since 12 January 2026. Revision C, 14 April 2026 (pilot correction rate added to section 4). Applies to the Flex Hours pilot and, until replaced, to later seasons.

##### 1. Reading

- Meters report over the RF mesh. The head-end authenticates each read with the meter’s symmetric key. The meters have no public-key capability and the radio budget will not carry more than the read itself.

- Energy for the event window is the sum of the interval reads, in whole Wh, times the CT multiplier for transformer-rated meters. Multipliers in service on this program are 20, 40, 80, 120 and 160. A register read on a CT meter is not energy until the multiplier is applied.

- Meter number on every record is the number printed on the meter faceplate.

##### 2. Baseline

The MDMS fixes each participant’s baseline by noon on the day before an event, before the event notice goes out at 15:00. The rule is in Rider FH, sheet 2. Baselines are not edited after that.

##### 3. First posting

Cut-off is 10:00 on the day after the event. Posting to the ledger follows between 10:00 and noon. If there is no usable read at cut-off we still post, so the record count is complete:

| **Code** | **Situation at cut-off**                                   | **What is posted first**                  | **What is posted later**                 |
|----------|------------------------------------------------------------|-------------------------------------------|------------------------------------------|
| R01      | Read was received, CT multiplier missing in the MDMS table | Register value with no multiplier         | Register value times multiplier          |
| R02      | No read, and no basis for an estimate                      | Zero                                      | The actual read when the mesh catches up |
| R03      | No read, estimate allowed                                  | The participant’s baseline for that event | The actual read when the mesh catches up |

R02 and R03 are marked on the first posting. R01 is only known when it is found, so the code appears on the correction and not on the first record.

##### 4. Corrections

- Corrections are posted when validated and no later than eight days after the event. A corrected record carries rev 2 and the code.

- We saw a correction rate of a little over 2% of actuals in the pilot. Plan on the same or slightly worse for season 2, since many of the new meters are at the edge of the mesh.

- After settlement, Rider FH allows corrections for 24 months. There were none in the pilot.

##### 5. Records

MDMS values are the books. If the ledger and the MDMS disagree the MDMS value is used and the ledger is corrected.

Questions: Ebony Kelly, ebony.kelly@vermilionpl.com, or the meter data desk.

## Rider\_FH\_tariff\_sheets.pdf

[Open the file](inputs/Rider_FH_tariff_sheets.pdf) · PDF, 6 KB

```
--- page 1 of 3 ---
VERMILION POWER & LIGHT COMPANY
Duluth, Minnesota
ELECTRIC RATE BOOK, VOLUME I
Section V, Original Sheet No. 87.0
RIDER FH: FLEX HOURS (PILOT AND SEASONAL)
Filing Date: August 29, 2025
Effective Date: November 1, 2025
Approved by Order of the Commission
AVAILABILITY
Available to customers on the Residential, Small General and Large General Service schedules who enroll
through a Participating Aggregator. A customer may be enrolled with one Participating Aggregator at a time
and may not change aggregators during a Season.
DEFINITIONS
Participant. A customer enrolled under this Rider, identified by a single meter.
Participating Aggregator. A company that has signed the Company’s Flex Hours Aggregator Agreement.
Season. November 1 through March 31. For the pilot, January 5 through March 31, 2026.
Event. A period of not less than two and not more than four consecutive hours in which the Company asks
Participants to reduce usage. The Company will call no more than fifteen Events in a Season.
Event Notice. Notice to Participating Aggregators sent by 3:00 p.m. on the day before an Event.
Event Usage. A Participant’s metered energy during the Event.
NOTICE AND PARTICIPATION
Participation in any Event is voluntary. There is no penalty for a Participant who does not reduce usage.

--- page 2 of 3 ---
VERMILION POWER & LIGHT COMPANY
Duluth, Minnesota
ELECTRIC RATE BOOK, VOLUME I
Section V, Original Sheet No. 88.0
RIDER FH: FLEX HOURS (PILOT AND SEASONAL)
Filing Date: August 29, 2025
Effective Date: November 1, 2025
Approved by Order of the Commission
BASELINE
The Baseline for a Participant and an Event is the average of the Participant’s metered energy in the same
hours on the five highest-usage of the ten most recent non-holiday weekdays on which no Event was called.
The Baseline is fixed before the Event Notice is sent and is not adjusted afterward.
CREDITED CURTAILMENT
For each Participant and each Event, Credited Curtailment is the amount by which Event Usage is less than
the Baseline. If Event Usage equals or exceeds the Baseline, Credited Curtailment for that Participant and
Event is zero. Usage above Baseline by one Participant does not reduce the Credited Curtailment of any
other Participant, or of the same Participant in another Event.
AGGREGATOR CREDIT
For each Event the Company will pay each Participating Aggregator the sum of the Credited Curtailment of
its Participants multiplied by the Credit Rate, rounded to the nearest cent. How the Aggregator shares the
credit with its Participants is governed by their agreement.
Credit Rate
2026 pilot Season
$3.50 per kWh
2026-27 Season
$2.10 per kWh

--- page 3 of 3 ---
VERMILION POWER & LIGHT COMPANY
Duluth, Minnesota
ELECTRIC RATE BOOK, VOLUME I
Section V, Original Sheet No. 89.0
RIDER FH: FLEX HOURS (PILOT AND SEASONAL)
Filing Date: August 29, 2025
Effective Date: November 1, 2025
Approved by Order of the Commission
SETTLEMENT
The Company will settle each Event within fifteen business days. Settlement will be by a method that lets
the Participating Aggregator confirm the amount due without receiving the usage of individual Participants.
CORRECTIONS
If a credit paid is found to differ from the amount due under this Rider, for any reason, the Company will
pay or recover the difference. Corrections may be made for 24 months after the Event.
CUSTOMER DATA
Customer energy usage data is released only as allowed by the Commission’s rules and the Company’s filed
release practice.
COST RECOVERY
Credits paid under this Rider are recovered through the Conservation Program Adjustment and are subject to
review by the Commission.
```

## mdms\_event\_extract.xlsx

[Open the file](inputs/mdms_event_extract.xlsx) · Excel workbook, 32 KB

**Sheet: Participants**

| participant\_id | meter\_no | aggregator | rate\_class | substation\_area | ct\_multiplier | enrolled |
|---|---|---|---|---|---|---|
| FHP-1004 | 43042140 | Northbeam Flex | Small General Service | Duluth East | 1 | 2025-10-26 |
| FHP-1010 | 41283554 | Northbeam Flex | Residential | Duluth East | 1 | 2025-12-09 |
| FHP-1011 | 41235179 | Northbeam Flex | Residential | Duluth East | 1 | 2025-10-10 |
| FHP-1015 | 41406678 | Twin Ports Load Partners | Residential | Hermantown | 1 | 2025-10-31 |
| FHP-1017 | 43059871 | Twin Ports Load Partners | Small General Service | Duluth West &amp; Proctor | 1 | 2025-12-12 |
| FHP-1020 | 41396749 | Twin Ports Load Partners | Residential | Duluth East | 1 | 2025-11-29 |
| FHP-1022 | 41598254 | Twin Ports Load Partners | Residential | Duluth West &amp; Proctor | 1 | 2025-11-17 |
| FHP-1026 | 41503112 | Northbeam Flex | Residential | Duluth West &amp; Proctor | 1 | 2025-10-09 |
| FHP-1031 | 43023106 | Northbeam Flex | Small General Service | Duluth West &amp; Proctor | 40 | 2025-10-06 |
| FHP-1032 | 41693372 | Northbeam Flex | Residential | Duluth East | 1 | 2025-12-05 |
| FHP-1036 | 41619419 | Northbeam Flex | Residential | Hermantown | 1 | 2025-11-27 |
| FHP-1039 | 41584569 | Twin Ports Load Partners | Residential | Hermantown | 1 | 2025-10-29 |
| FHP-1048 | 41527624 | Northbeam Flex | Residential | Two Harbors | 1 | 2025-10-28 |
| FHP-1056 | 43082062 | Twin Ports Load Partners | Small General Service | Duluth East | 40 | 2025-11-04 |
| FHP-1060 | 41586778 | Northbeam Flex | Residential | Two Harbors | 1 | 2025-12-12 |
| FHP-1062 | 41775600 | Northbeam Flex | Residential | Duluth East | 1 | 2025-10-26 |
| FHP-1064 | 41419469 | Harborline Energy Services | Residential | Two Harbors | 1 | 2025-10-16 |
| FHP-1079 | 41745790 | Harborline Energy Services | Residential | Two Harbors | 1 | 2025-10-23 |
| FHP-1081 | 41385318 | Twin Ports Load Partners | Residential | Duluth West &amp; Proctor | 1 | 2025-11-29 |
| FHP-1085 | 43067749 | Northbeam Flex | Small General Service | Duluth East | 20 | 2025-11-30 |
| FHP-1089 | 41533629 | Northbeam Flex | Residential | Duluth East | 1 | 2025-10-07 |
| FHP-1090 | 41361890 | Twin Ports Load Partners | Residential | Duluth East | 1 | 2025-10-13 |
| FHP-1092 | 43083259 | Twin Ports Load Partners | Small General Service | Duluth East | 1 | 2025-11-20 |
| FHP-1094 | 41858221 | Harborline Energy Services | Residential | Two Harbors | 1 | 2025-10-21 |
| FHP-1096 | 41816890 | Northbeam Flex | Residential | Duluth East | 1 | 2025-11-03 |
| FHP-1098 | 41642246 | Northbeam Flex | Residential | Duluth East | 1 | 2025-10-30 |
| FHP-1099 | 41894800 | Northbeam Flex | Residential | Duluth East | 1 | 2025-12-04 |
| FHP-1100 | 41510742 | Northbeam Flex | Residential | Duluth East | 1 | 2025-12-10 |
| FHP-1102 | 41321965 | Twin Ports Load Partners | Residential | Duluth West &amp; Proctor | 1 | 2025-10-30 |
| FHP-1104 | 43010323 | Northbeam Flex | Small General Service | Duluth East | 20 | 2025-11-01 |
| FHP-1105 | 41403479 | Northbeam Flex | Residential | Hermantown | 1 | 2025-12-14 |
| FHP-1107 | 41476918 | Twin Ports Load Partners | Residential | Hermantown | 1 | 2025-12-02 |
| FHP-1122 | 41357207 | Northbeam Flex | Residential | Hermantown | 1 | 2025-10-24 |
| FHP-1124 | 41676243 | Harborline Energy Services | Residential | Two Harbors | 1 | 2025-11-26 |
| FHP-1125 | 41337655 | Northbeam Flex | Residential | Duluth East | 1 | 2025-10-30 |
| FHP-1128 | 41275728 | Northbeam Flex | Residential | Hermantown | 1 | 2025-10-24 |
| FHP-1129 | 43078788 | Northbeam Flex | Small General Service | Duluth East | 1 | 2025-11-18 |
| FHP-1131 | 41524324 | Northbeam Flex | Residential | Duluth East | 1 | 2025-10-25 |
| FHP-1137 | 43049093 | Twin Ports Load Partners | Small General Service | Duluth West &amp; Proctor | 1 | 2025-11-18 |
| FHP-1141 | 43038689 | Twin Ports Load Partners | Small General Service | Duluth West &amp; Proctor | 40 | 2025-12-02 |
| FHP-1142 | 43032071 | Harborline Energy Services | Small General Service | Two Harbors | 1 | 2025-11-17 |
| FHP-1146 | 41688761 | Northbeam Flex | Residential | Duluth East | 1 | 2025-10-12 |
| FHP-1151 | 41318253 | Harborline Energy Services | Residential | Two Harbors | 1 | 2025-10-21 |
| FHP-1153 | 41556170 | Twin Ports Load Partners | Residential | Hermantown | 1 | 2025-11-17 |
| FHP-1154 | 41713884 | Harborline Energy Services | Residential | Two Harbors | 1 | 2025-10-22 |
| FHP-1155 | 43069716 | Twin Ports Load Partners | Small General Service | Duluth West &amp; Proctor | 1 | 2025-12-15 |
| FHP-1156 | 41739601 | Northbeam Flex | Residential | Two Harbors | 1 | 2025-11-29 |
| FHP-1160 | 41654996 | Harborline Energy Services | Residential | Two Harbors | 1 | 2025-10-07 |
| FHP-1163 | 43067529 | Twin Ports Load Partners | Small General Service | Duluth East | 1 | 2025-11-07 |
| FHP-1166 | 41350263 | Twin Ports Load Partners | Residential | Duluth East | 1 | 2025-10-24 |
| FHP-1168 | 43094510 | Twin Ports Load Partners | Small General Service | Duluth East | 1 | 2025-12-11 |
| FHP-1169 | 41619182 | Harborline Energy Services | Residential | Two Harbors | 1 | 2025-10-29 |
| FHP-1170 | 41550659 | Twin Ports Load Partners | Residential | Duluth West &amp; Proctor | 1 | 2025-12-14 |
| FHP-1171 | 43076850 | Northbeam Flex | Small General Service | Duluth East | 40 | 2025-12-14 |
| FHP-1172 | 41828462 | Harborline Energy Services | Residential | Two Harbors | 1 | 2025-11-29 |
| FHP-1176 | 43033100 | Harborline Energy Services | Small General Service | Two Harbors | 1 | 2025-11-24 |
| FHP-1179 | 43063862 | Northbeam Flex | Small General Service | Duluth East | 40 | 2025-10-22 |
| FHP-1180 | 41717538 | Twin Ports Load Partners | Residential | Hermantown | 1 | 2025-12-10 |
| FHP-1184 | 41400659 | Twin Ports Load Partners | Residential | Duluth West &amp; Proctor | 1 | 2025-11-26 |

… (53 more rows in the original file)

**Sheet: Events**

| event\_id | date | start | end | temp\_F\_at\_start | notice\_sent | mdms\_status |
|---|---|---|---|---|---|---|
| FH-01 | 2026-01-14 | 17:00 | 20:00 | -11 | 2026-01-13 15:00 | FINAL |
| FH-02 | 2026-01-22 | 17:00 | 20:00 | -17 | 2026-01-21 15:00 | FINAL |
| FH-03 | 2026-01-27 | 06:00 | 09:00 | -19 | 2026-01-26 15:00 | FINAL |
| FH-04 | 2026-02-05 | 06:00 | 09:00 | -27 | 2026-02-04 15:00 | FINAL |
| FH-05 | 2026-02-18 | 17:00 | 20:00 | -9 | 2026-02-17 15:00 | FINAL |
| FH-06 | 2026-03-04 | 17:00 | 20:00 | -2 | 2026-03-03 15:00 | FINAL |

**Sheet: Event\_Readings**

| event\_id | meter\_no | baseline\_wh | actual\_wh | vee\_code | final\_version |
|---|---|---|---|---|---|
| FH-01 | 43042140 | 52686 | 39374 |   | 1 |
| FH-01 | 41283554 | 12072 | 8744 |   | 1 |
| FH-01 | 41235179 | 17346 | 11908 |   | 1 |
| FH-01 | 41406678 | 13340 | 10892 |   | 1 |
| FH-01 | 43059871 | 83525 | 65217 |   | 1 |
| FH-01 | 41396749 | 15264 | 12325 |   | 1 |
| FH-01 | 41598254 | 18316 | 12620 |   | 1 |
| FH-01 | 41503112 | 21354 | 17847 |   | 1 |
| FH-01 | 43023106 | 66825 | 56040 |   | 1 |
| FH-01 | 41693372 | 17015 | 12436 |   | 1 |
| FH-01 | 41619419 | 7808 | 5596 |   | 1 |
| FH-01 | 41584569 | 8683 | 7285 |   | 1 |
| FH-01 | 41527624 | 10513 | 8185 |   | 1 |
| FH-01 | 43082062 | 51956 | 32520 |   | 1 |
| FH-01 | 41586778 | 17334 | 13033 |   | 1 |
| FH-01 | 41775600 | 8567 | 7464 |   | 1 |
| FH-01 | 41419469 | 19586 | 15612 |   | 1 |
| FH-01 | 41745790 | 11657 | 8687 |   | 1 |
| FH-01 | 41385318 | 12848 | 9847 |   | 1 |
| FH-01 | 43067749 | 46788 | 37240 |   | 1 |
| FH-01 | 41533629 | 10762 | 6812 |   | 1 |
| FH-01 | 41361890 | 17168 | 12861 |   | 1 |
| FH-01 | 43083259 | 71032 | 54123 |   | 1 |
| FH-01 | 41858221 | 10923 | 6762 |   | 1 |
| FH-01 | 41816890 | 10119 | 8542 |   | 1 |
| FH-01 | 41642246 | 11141 | 8916 |   | 1 |
| FH-01 | 41894800 | 14185 | 11375 |   | 1 |
| FH-01 | 41510742 | 36737 | 26359 |   | 1 |
| FH-01 | 41321965 | 16009 | 10334 |   | 1 |
| FH-01 | 43010323 | 94464 | 73660 |   | 1 |
| FH-01 | 41403479 | 9093 | 7208 |   | 1 |
| FH-01 | 41476918 | 10700 | 11643 |   | 1 |
| FH-01 | 41357207 | 15238 | 12327 |   | 1 |
| FH-01 | 41676243 | 17218 | 20228 |   | 1 |
| FH-01 | 41337655 | 24301 | 13583 |   | 1 |
| FH-01 | 41275728 | 10791 | 8626 |   | 1 |
| FH-01 | 43078788 | 87977 | 71001 |   | 1 |
| FH-01 | 41524324 | 14236 | 10460 |   | 1 |
| FH-01 | 43049093 | 91872 | 78337 |   | 1 |
| FH-01 | 43038689 | 58307 | 42200 |   | 1 |
| FH-01 | 43032071 | 33970 | 21639 |   | 1 |
| FH-01 | 41688761 | 17539 | 18878 |   | 1 |
| FH-01 | 41318253 | 15674 | 11389 |   | 1 |
| FH-01 | 41556170 | 16479 | 13094 |   | 1 |
| FH-01 | 41713884 | 21198 | 16306 |   | 1 |
| FH-01 | 43069716 | 83650 | 70209 |   | 1 |
| FH-01 | 41739601 | 22185 | 16966 |   | 1 |
| FH-01 | 41654996 | 16190 | 11028 |   | 1 |
| FH-01 | 43067529 | 88984 | 65911 |   | 1 |
| FH-01 | 41350263 | 16714 | 11224 |   | 1 |
| FH-01 | 43094510 | 61674 | 39744 |   | 1 |
| FH-01 | 41619182 | 16112 | 13097 |   | 1 |
| FH-01 | 41550659 | 8888 | 6101 |   | 1 |
| FH-01 | 43076850 | 113326 | 97440 |   | 1 |
| FH-01 | 41828462 | 19209 | 13884 |   | 1 |
| FH-01 | 43033100 | 29107 | 23206 |   | 1 |
| FH-01 | 43063862 | 39951 | 31720 |   | 1 |
| FH-01 | 41717538 | 23459 | 17199 | R02 | 2 |
| FH-01 | 41400659 | 18545 | 11926 |   | 1 |

… (613 more rows in the original file)

**Sheet: About**

- MDMS extract FH-PILOT-2026-R3
- Pulled by E. Kelly, 2026-05-11. Final (settlement quality) values, after all VEE corrections.
- Baseline and actual are totals for the three-hour event window, in Wh, with the CT multiplier applied.
- vee\_code is the correction reason if the actual was corrected after first posting, otherwise blank.
- Local times are US Central. The ledger export is in UTC.

## params\_v0.4.json

[Open the file](inputs/params_v0.4.json) · JSON data, 1 KB

```
{
  "protocol": "flexhours",
  "version": "0.4",
  "channel": "flexhours-pilot",
  "chaincode": "flexhours-cc 0.4.2",
  "curve": "P-256 (secp256r1)",
  "encoding": "SEC1 compressed, lower-case hex",
  "units": "Wh, whole numbers",
  "G": "036b17d1f2e12c4247f8bce6e563a440f277037d812deb33a0f4a13945d898c296",
  "H": "0360d300d6f57a1c9ee3d7215a037ff053d90dce4816e6b54c0b3751c622b25441",
  "H_label": "VPL-FLEXHOURS-PILOT-H",
  "H_note": "derived from SHA-256 of H_label, see make_h() in pilot_commit.py",
  "blinding_prf": "HMAC-SHA-256(meter_key, event_id|kind) mod q",
  "escrow": {
    "scheme": "ECIES P-256 / HKDF-SHA-256 / AES-256-GCM",
    "recipient": "Commission staff node",
    "public_key": "03e498a4db176bea032751633b153221ad398f5ec2c3e613618fcf6ad1b16aa854"
  },
  "credit_rate_usd_per_kwh": "3.50",
  "updated": "2026-01-06",
  "by": "cwang"
}
```

## pilot\_commit.py

[Open the file](inputs/pilot_commit.py) · Python code, 5 KB

```
#!/usr/bin/env python3
"""
pilot_commit.py - Flex Hours pilot, head-end side (protocol v0.4)

Runs on the head-end adapter host. Standard library only so it can go on the
locked-down image. The Go chaincode (flexhours-cc 0.4.2) does the same maths.

  C. Wang   2025-11-18  first cut
  C. Wang   2025-12-09  derive blinding instead of storing it (HSM can do HMAC)
  C. Wang   2026-01-06  corrections, settlement record
"""
import csv
import hashlib
import hmac
import json

# ---- NIST P-256 -----------------------------------------------------------
P = 0xFFFFFFFF00000001000000000000000000000000FFFFFFFFFFFFFFFFFFFFFFFF
Q = 0xFFFFFFFF00000000FFFFFFFFFFFFFFFFBCE6FAADA7179E84F3B9CAC2FC632551
A = P - 3
B = 0x5AC635D8AA3A93E7B3EBBD55769886BC651D06B0CC53B0F63BCE3C3E27D2604B
G = (0x6B17D1F2E12C4247F8BCE6E563A440F277037D812DEB33A0F4A13945D898C296,
     0x4FE342E2FE1A7F9B8EE7EB4A7C0F9E162BCE33576B315ECECBB6406837BF51F5)
INF = None


def _jdbl(p):
    x, y, z = p
    if not z:
        return p
    d = z * z % P
    g = y * y % P
    b = x * g % P
    a = 3 * (x - d) * (x + d) % P
    x3 = (a * a - 8 * b) % P
    return x3, (a * (4 * b - x3) - 8 * g * g) % P, ((y + z) ** 2 - g - d) % P


def _jadd(p, q):
    if not p[2]:
        return q
    if not q[2]:
        return p
    x1, y1, z1 = p
    x2, y2, z2 = q
    z11, z22 = z1 * z1 % P, z2 * z2 % P
    u1, u2 = x1 * z22 % P, x2 * z11 % P
    s1, s2 = y1 * z2 * z22 % P, y2 * z1 * z11 % P
    if u1 == u2:
        return _jdbl(p) if s1 == s2 else (1, 1, 0)
    h, r = u2 - u1, s2 - s1
    h2 = h * h % P
    h3, v = h * h2 % P, u1 * h2 % P
    x3 = (r * r - h3 - 2 * v) % P
    return x3, (r * (v - x3) - s1 * h3) % P, z1 * z2 * h % P


def _to_j(p):
    return (1, 1, 0) if p is INF else (p[0], p[1], 1)


def _to_a(p):
    if not p[2]:
        return INF
    zi = pow(p[2], -1, P)
    z2 = zi * zi % P
    return p[0] * z2 % P, p[1] * z2 * zi % P


def add(p, q):
    return _to_a(_jadd(_to_j(p), _to_j(q)))


def neg(p):
    return INF if p is INF else (p[0], (-p[1]) % P)


def mul(k, p):
    k %= Q
    acc, cur = (1, 1, 0), _to_j(p)
    while k:
        if k & 1:
            acc = _jadd(acc, cur)
        cur = _jdbl(cur)
        k >>= 1
    return _to_a(acc)


def enc(p):
    """SEC1 compressed, hex. Point at infinity is '00'."""
    if p is INF:
        return "00"
    return ("03" if p[1] & 1 else "02") + format(p[0], "064x")


def dec(s):
    if s == "00":
        return INF
    x = int(s[2:], 16)
    y = pow((x * x * x + A * x + B) % P, (P + 1) // 4, P)
    if (y * y - (x * x * x + A * x + B)) % P:
        raise ValueError("not on curve: " + s)
    if (y & 1) != (int(s[:2], 16) & 1):
        y = P - y
    return x, y


# ---- generators -----------------------------------------------------------
H_LABEL = b"VPL-FLEXHOURS-PILOT-H"


def make_h(label=H_LABEL):
    # public label -> H. Anyone can re-run this and get the same point.
    return mul(int.from_bytes(hashlib.sha256(label).digest(), "big"), G)


H = make_h()


# ---- commitments ----------------------------------------------------------
def blinding(meter_key: bytes, event_id: str, kind: str) -> int:
    """kind is 'B' (baseline) or 'A' (actual). See v0.4 s.4.2."""
    msg = f"{event_id}|{kind}".encode()
    return int.from_bytes(hmac.new(meter_key, msg, hashlib.sha256).digest(), "big") % Q


def commit(wh: int, r: int):
    return add(mul(wh, G), mul(r, H))


def commit_reading(meter_key, event_id, kind, wh):
    return enc(commit(wh, blinding(meter_key, event_id, kind)))


# ---- settlement -----------------------------------------------------------
def settle(rows):
    """rows: [(meter_key, event_id, baseline_wh, actual_wh), ...] for one
    aggregator and one event, latest revision of each reading.
    Returns (net_wh, R) which go on the ledger."""
    net = sum(b - a for _, _, b, a in rows)
    R = sum(blinding(k, e, "B") - blinding(k, e, "A") for k, e, _, _ in rows) % Q
    return net, R


def check_settlement(pairs, net, R):
    """pairs: [(C_B, C_A), ...] hex, read back from the ledger."""
    acc = INF
    for cb, ca in pairs:
        acc = add(acc, add(dec(cb), neg(dec(ca))))
    return acc == commit(net, R)


# ---- ledger check ---------------------------------------------------------
def check_ledger(ledger_path, roster):
    """roster: {meter_no: aggregator}. Re-checks every SETTLE record."""
    latest, settles = {}, []
    with open(ledger_path) as fh:
        for line in fh:
            t = json.loads(line)
            if t["type"] == "COMMIT":
                latest[(t["meter_no"], t["event_id"], t["kind"])] = t["C"]
            elif t["type"] == "SETTLE":
                settles.append(t)
    for s in settles:
        ms = [m for m, a in roster.items() if a == s["aggregator"]]
        pairs = [(latest[(m, s["event_id"], "B")], latest[(m, s["event_id"], "A")]) for m in ms]
        ok = check_settlement(pairs, s["net_wh"], int(s["R"], 16))
        print(s["event_id"], s["aggregator"], len(ms), s["net_wh"], "OK" if ok else "FAIL")


if __name__ == "__main__":
    import sys
    # usage: pilot_commit.py pilot_ledger_export.jsonl roster.csv
    with open(sys.argv[2], newline="") as fh:
        check_ledger(sys.argv[1], {r["meter_no"]: r["aggregator"] for r in csv.DictReader(fh)})
```

## pilot\_ledger\_export.jsonl

[Open the file](inputs/pilot_ledger_export.jsonl) · JSON data, 615 KB

```
{"tx_id":"859c3d73d8136f8532c597c678c0f6137d98adee8f7b05e6898affef371144fd","block":213,"ts":"2026-01-15T16:32:03Z","type":"COMMIT","event_id":"FH-01","meter_no":"43042140","kind":"B","rev":1,"C":"022b8ab3842d038a8642b8b703c477cc45cc8292ab785037b465112eb6820be764","escrow_ct":"025dda2c707ebcef3fbe33fc47def40aa5c13fbcc28987f4d7f6a4a95b698701a9ab1e18dedc1581a7d2fa8f274e2e72951f86579afb236dea1d5febb2d3565b78e36b2ca1b7942b6ad4a3e1ec338520eb1d8c8a78c2528b70"}
{"tx_id":"25d22326fc0c51c693014d1c692f44e07e623e1b41cb7302f6d60709a6b5d053","block":213,"ts":"2026-01-15T16:32:04Z","type":"COMMIT","event_id":"FH-01","meter_no":"43042140","kind":"A","rev":1,"C":"03769454615a2e7145e10abea1c7b7a2ea7bcae0e6715fb64a63d52f688cdeb49c","escrow_ct":"038e5d322a5bd38dccb288249f4d3cd1d61a1a0c49d5137f12982f904ef1aef64013141895fdc306d1ccd3045efa7defa989f0bebe7d6c28e0b1e734ca9c135b76e230f171fabf0ce1126407a588ef85f537bc312f79f29413"}
{"tx_id":"f9613358aa7f7be3c0f6eb56a0c6f7bd0a508424aefcd07c806cbb2f8d8f579c","block":214,"ts":"2026-01-15T16:32:07Z","type":"COMMIT","event_id":"FH-01","meter_no":"41283554","kind":"B","rev":1,"C":"0314ead4c3c8338a7544733928ecc24bc519875671340b033e398760d39979f35b","escrow_ct":"03af588a481ab65139b628e2cbdc7dfff84e9dcfbbd6abbf0326c8d308a5be64ac92bf12048928e40fc6315d3fb09a844ee161de94ae9857e1d036e2a7c593d98d5b02aca60757ab32686b075528b0208a3aff3acb86d2f937"}
{"tx_id":"83893ba1bd913b135c96839294d8b6f7473744127e1d802895dfad9d5b10cff4","block":214,"ts":"2026-01-15T16:32:07Z","type":"COMMIT","event_id":"FH-01","meter_no":"41283554","kind":"A","rev":1,"C":"03877970d65165f6bd08d2b89d7a235813fab29681bdb90f662e938f7b8d37135d","escrow_ct":"02cd44d4f0049b0ee5e674747a077cda559e9a62d9ba985d3e96be6cc0896ba8234bb7b451ae9f4f8cac99444c5a10c64bca346e26f504afbc042a70cda43ffe589a3862bc7c09f2524ab807e4c44e4996170e60081dd15e03"}
{"tx_id":"0c8ddf371c8d776735482387a60c65d893c6c697a0f10be08b16a6251954c039","block":214,"ts":"2026-01-15T16:32:09Z","type":"COMMIT","event_id":"FH-01","meter_no":"41235179","kind":"B","rev":1,"C":"02766e71a704a3ae43aa5e346f75d4c65ac09b81b888b88a274629a06d7c1cfe7f","escrow_ct":"02983115c95d61d6d3e12b09a5dad3dd97c7306d19e947bd9a2b42e1208dc861e4c353eae41a9dadd37a903dbff4a86eb82167bae2a679ff73e9fc2f2a30ca2cc1e6871d3c5fa3b5fb27a7d78d21d69539e2039d59d33262d6"}
{"tx_id":"90e59713fadd2e0c4ce477b3fcbec3a1271f8db1096faf390a0857221251a983","block":214,"ts":"2026-01-15T16:32:10Z","type":"COMMIT","event_id":"FH-01","meter_no":"41235179","kind":"A","rev":1,"C":"023ce239a748fc3a63a33926badff4f47dfe21103cc19d093fbf78bd016edd8e2a","escrow_ct":"02fba454e3e33d61385946cb43c16ccecb831caa1f99154cfa0e13b05e92399a77461217edf86dbe2c8ac8987ec88d8051cb522c5cd6da0775f9b77bbb9c79abd9749bfb018297b0394be9b06f86c61d14298b9e1a6637e453"}
{"tx_id":"3dbfaaf6b718af1872251aee2aacc5dede3cafbfd5442259f1e0916d886a6299","block":215,"ts":"2026-01-15T16:32:13Z","type":"COMMIT","event_id":"FH-01","meter_no":"41406678","kind":"B","rev":1,"C":"039d2be5cf0bf21942b40b8677178685e3e4db04789392c8fd4adecf9a5d55b5b9","escrow_ct":"0395196eda11baba1e38f850bdf9d9b173884cac3a3251cde9f0a9d41e8f8fe6446417d12470144becb3069df63c4f5e7756f21b4ff89c04632170419fd48332cc8002bb304513e5b2a7980831f492183b7422a3e2b7dc6800"}
{"tx_id":"42f405eeb085ae150af21b40592186d63b27c512a46a3d80df206358300ba1f9","block":215,"ts":"2026-01-15T16:32:14Z","type":"COMMIT","event_id":"FH-01","meter_no":"41406678","kind":"A","rev":1,"C":"038f533fb36c5f9174b1e045a502b09f0dbcfcebe4bc16f0ade1dbba844e9b2f04","escrow_ct":"0389b75a2afbd265c8b0c5902a716c7a0ded98738c577fb94912164b28cb2d78c5f2f9056386aefd6135bff8ece35a6845370d235f176caec0505e7e12f3cdbcbb0fe0ba6cff0659ebb8a09b4d58d7d6b628b3d60abf6b848b"}
{"tx_id":"5291460690b1f14c4f28082e150558b8ef294bb6f454f615033aa4d93e627e13","block":216,"ts":"2026-01-15T16:32:17Z","type":"COMMIT","event_id":"FH-01","meter_no":"43059871","kind":"B","rev":1,"C":"02bd6838be4f2cc925d6eb36a30c5eb9b9d3e79804ff6bed8660e0e6f2d46e815a","escrow_ct":"023523a2b8e5b2cb3e83d50078a2b22886f3ab75e987cb42b2a6fca751160435576fcf96acfa0bfb1c4766a1e863c574c6a02a4f2b312c00c8cd9c0f1ae9c78a8352817a4fd048ab96b167a53a35e67810990784dc7732895c"}
{"tx_id":"c2d18ec6ae0a5ac9e713f89ffbafe2360caf6d41b40a83bc82270ce55699054a","block":217,"ts":"2026-01-15T16:32:18Z","type":"COMMIT","event_id":"FH-01","meter_no":"43059871","kind":"A","rev":1,"C":"037b45519efdd063d20f8387c6e01c549025108f9e0fe5fcd7cd9c7bbaa33b6eec","escrow_ct":"020665c8f18c4869a220088284383f5270228dd7ff849319604200fb2ee06809d9f899bff7b9e57c56b0bf2d68be5f437a47524f1611cd7990e6ddccd39c2f6c27084c67bf16f895977d27c0ae4e4834962f5da5d8f9bf0e4c"}
{"tx_id":"069e7b72bc0e92bccae5ca10e3d4f0107f16695c3043af66a345c5c513bd93db","block":218,"ts":"2026-01-15T16:32:21Z","type":"COMMIT","event_id":"FH-01","meter_no":"41396749","kind":"B","rev":1,"C":"03dfce9c043ecabdf806ba3ed96548473c04beb14a2f33642376c223c24c080491","escrow_ct":"020bd30a000cedeb45964c3c0c710b31732fc8c01d305fb5a26e133b0c4375c5848b727bc8e050fcf0790bf9f19ae5950e2ae02424fe352a7f4f4f475b580e90ce1e8842d86573b8c0c2682ebb2f9b7cd7f4806c2209509438"}
{"tx_id":"bb95eb6f59b6bb2858ff456d767be52dee9dc76b71935ea2d9b574167fe44f99","block":219,"ts":"2026-01-15T16:32:21Z","type":"COMMIT","event_id":"FH-01","meter_no":"41396749","kind":"A","rev":1,"C":"038dc8f5988cb3a56a5d78d28d7b8c93e95de5d39b5adb56aa3d3017643a08c878","escrow_ct":"025e8ddde86c6c7704a450a79492a41ccd84d8d7c993d44c360ac7826bf1a2de4620c6dab30524dd96fb895022936e764c773a9b155f49f3aba5c0c5455cd819991ad5138711d314bed54a1e7cf36a6a87c06014b7dacd5d26"}
{"tx_id":"7f483021d0e4150c2fc06b61c4edb08cb8ee9d8411db4937415b447dcf324671","block":219,"ts":"2026-01-15T16:32:23Z","type":"COMMIT","event_id":"FH-01","meter_no":"41598254","kind":"B","rev":1,"C":"03227ea5aeffb1c4c520e15356bdd0a3537a05a5201c88a9d96a523a42ef543c65","escrow_ct":"02449eeeeed863d6fcbcdca1566a4ba9fbd279527977237ce732a76b665dbd6e25e64ded3f4df6015d79db70e6e3472e8e72af66d1a34a781fb69337a0775d5c5a304b4e6d5afc500ae26ac0f4d99149aa15d72cfc21c1e0d1"}
{"tx_id":"0dc10e35431dd95a69c2102b1a2ff7eda752f2f21cc7cf7ba0d00127c3f53f9d","block":219,"ts":"2026-01-15T16:32:23Z","type":"COMMIT","event_id":"FH-01","meter_no":"41598254","kind":"A","rev":1,"C":"032579198b2cf8b30541abf27ce35456cfa52823d5d220127add9aec416cb59b54","escrow_ct":"020e801dd7ea6f12e232e4011c598c72c37e1da05751f61d910121e447704cf1a490fd48ed07803f80c89ce167bb4542694f37b3ea46435337cc154db8aeea8992d5442b409a45223aa973f8830b2695d88910ed7418e37e94"}
{"tx_id":"f3365c7012d19662938fd79b31b29d48e9f3e357e18fac3e07d1641e99e3e559","block":220,"ts":"2026-01-15T16:32:26Z","type":"COMMIT","event_id":"FH-01","meter_no":"41503112","kind":"B","rev":1,"C":"03c1e1f187c9c0ef2ce2c3afd1d4be572181caa0ae28c59e5b915bec5d17e04e5c","escrow_ct":"02749770ac4dcbe56a910a331b6417b646a72435cf10a8d7b98ac55957d32a0e41417d9f97cbafefefba43355adc57e44295b04b5869c8356d25687dd54b07107c4daa0382d18392fc0065086c997f34a99ecd25dac977b3e4"}
{"tx_id":"519048715d86f191c6aab70c73a6475faf8052f0ace3761f8a06f0292f411533","block":220,"ts":"2026-01-15T16:32:27Z","type":"COMMIT","event_id":"FH-01","meter_no":"41503112","kind":"A","rev":1,"C":"02d032687bafa17f91904667d36256039ab9282856cba5f0a9e285cea5d40d27b8","escrow_ct":"0314c3856c2f356c89c947248b78bcc6692c4b31789844031e24c34b8799447ee3864cd69156e2f16a332232c32979b2736f5a2f48def43b7a4a52cdcc93bb94fef5ddbc54b0279b5204a479045d1302fb87340e19ef550d75"}
{"tx_id":"569a367d6dfe8e03742f443c3fef215c45a4663ebb3df32a96cce533cec32eb5","block":220,"ts":"2026-01-15T16:32:28Z","type":"COMMIT","event_id":"FH-01","meter_no":"43023106","kind":"B","rev":1,"C":"02a7fdd8ee25203ebb775be2585cfee682b3491546e86bb7b9f01258a8173a17b8","escrow_ct":"02ed05987114f8f190acaa3de028dd863f09183b45a5841e3fc726890e4973ee3cc15276bfb8e7050251082a10fe207b2eca6b94b8f4f39f2fd8de2327392aa0076ee4baf0dd2661fb33f050b91afe4eeb4df81b49300ced6c"}
{"tx_id":"bdf965d6523e93bc207906a6e52d056f976d55497ecd831a7dfd91acba21f940","block":220,"ts":"2026-01-15T16:32:29Z","type":"COMMIT","event_id":"FH-01","meter_no":"43023106","kind":"A","rev":1,"C":"0211f85db2dd89da2d7a5ad34a0fd1f256ff58d126daa7c046714fbd398162aebc","escrow_ct":"0228e80167a93ec6772aab57056e8e69212ca6f1d6fd91f44812860350548f4162791acbaa0f0a0c83c6c6b4484a9a56ea9fd116218dbf9f6c1a434f63d03c7fbc1966b63b68578a4d1236ab6781b8836f9151a60deabca9a4"}
{"tx_id":"f9957f7aacf9a9d6539389b82f7f37028d1a152d628ef2beb4b4ac9b197a4652","block":220,"ts":"2026-01-15T16:32:30Z","type":"COMMIT","event_id":"FH-01","meter_no":"41693372","kind":"B","rev":1,"C":"038ef8622f64aa0835198961283bab2f74254ab192e2e37d9265ae79520e9d2d5f","escrow_ct":"0319ab7b2423a6f3ba2f47485620f3746f87255eb0bc52e2eabbb288a9a8c65212b69e95aca8b4dc100b3d4ae29c52308ca347bc6bcc51cb6b4714076b0e85520a8c4e44238b9392d1b066c3cd695cbe367c4ce90fae5429ee"}
{"tx_id":"ca9d08384068380b673bd43a870a548b3de3e5d55709f3844294097d3eca94fb","block":220,"ts":"2026-01-15T16:32:31Z","type":"COMMIT","event_id":"FH-01","meter_no":"41693372","kind":"A","rev":1,"C":"023da2ce1c0d26b41ba705f6cc4bcae6b221adf0a359f3344a4212a131e83418b0","escrow_ct":"02a6878763f3a4c1e4e872e8ec12350c252ca8c892be873ac0e46039bd051f2ddb7b2fcdf6ab095bf9f905758d0dd9dedf8b384082f503a257bf0159c397fb2e51d96e74cffef76bca6b1ee540e2636f2077844a19aed156a8"}
{"tx_id":"128f3b12c52f8542d90babd9b26b8072b9df6863a90580e862d7593617d762ad","block":220,"ts":"2026-01-15T16:32:32Z","type":"COMMIT","event_id":"FH-01","meter_no":"41619419","kind":"B","rev":1,"C":"02cf436c57bafdfa68544385996372c4dc9f8fb9afbb6e037cb341adbde9222514","escrow_ct":"029d534fce413690cfcd0fe4dca70387765e25ef661c87d0545fc0a1b01a5af2d1724ec8a3bc893d460a2d13845c98cd1ea55ea5351187d2fde9c587d8a4d89d626f57f05c977439e9569f52dd7c21954409afb2721c78c23f"}
{"tx_id":"7d1f42208626f47eaf3f8c32de1f6f7088cb663097da748b7f67af63476a76a8","block":220,"ts":"2026-01-15T16:32:33Z","type":"COMMIT","event_id":"FH-01","meter_no":"41619419","kind":"A","rev":1,"C":"03f9393886c3d8f139ac8ee7078a27f7b517715f649f09b244ccc70983834f0192","escrow_ct":"0333b35073c3e2e47e192f8b4e50a00c0cc36272a50d5803a01ecfe3c9663e918568fb312b63ff0d3aadecfa7c17968d11b7131eec8eb04dbd5571e9972607b7e5a643aaf53d34fb495e8c7661eb46e9d9b0226209ce2a1273"}
{"tx_id":"27dd48a67a0f455efde0ff3d1763fa2d96813c5caf13e356a27649bb36b578df","block":220,"ts":"2026-01-15T16:32:35Z","type":"COMMIT","event_id":"FH-01","meter_no":"41584569","kind":"B","rev":1,"C":"0258dee33ecb53902b3a41a1b2abe7ec0f7b18d806c43b3ea9d51f2980ac6029d2","escrow_ct":"02f8f5b9122b92d048bbe9eef921774fb143cc4c88267cae78a4d9e4cb2431b765135ab37574df52e3bbeb4ec67c01013b9d972f58cdf2b4e58fabfe55ac2c9a4e46b52f68d39f13d7af367810b31f8bd983e140737883790b"}
{"tx_id":"255c699788a42428be9ae1b19941f372e3b39380c8baad1731acdd3035b86627","block":220,"ts":"2026-01-15T16:32:35Z","type":"COMMIT","event_id":"FH-01","meter_no":"41584569","kind":"A","rev":1,"C":"030ff9631265575fe852d114f6c4b23d4d10dcfd2394a2f4d98096b447711787c1","escrow_ct":"02a90dd810b2ce551c5b05756ebe6b5c3df625fc5141409d9a0a892a3584ec3f10627d28af30f38ffac11499e3a3b2c7267e67ae7aab0b04c26246c65674bdec5aaa03b4b70422e94a5ec44fd0e6e9a6928e0508dde05e13a6"}
{"tx_id":"a981ff652330d7d31822af8aaa86a779d30b1b7bc1abe7cfb6de91ba0606acf8","block":220,"ts":"2026-01-15T16:32:37Z","type":"COMMIT","event_id":"FH-01","meter_no":"41527624","kind":"B","rev":1,"C":"02460094bb31a91ac0130d44dc72854aaa9579764e54161f77088261ab07ea3581","escrow_ct":"03df7c26fc49ad54aac88c3f038b3e9d3b29c4ccf91540e2d984c3e7d1e8e8bc9d0a28322051a7f5d322bd7461d95e1e03a5b2271a82a8ee0d9f5b8fbeb8f49a506e8f3544ebccd0d626be53fca6712294e00415451d8eaa14"}
{"tx_id":"6cf9fad08cf2b2d1d2ef22078d0b3c745723a5611c80447c6bba34b32ce3a58b","block":220,"ts":"2026-01-15T16:32:38Z","type":"COMMIT","event_id":"FH-01","meter_no":"41527624","kind":"A","rev":1,"C":"0258dd31ede3ee35777192e03b7b68f6737b668c972c94f73253c896088ee0d346","escrow_ct":"0359cc253a0f3330747b1260222944a0d852bb6cc3bac20370f2a91f965dfe2efe73541d60cfb3bba49f1fec8fc3842143d12abeb514b079421016a74e5cc0fc682f8987c4b20e2edfe25386179f10ddcc7ec10ac44be985fc"}

… (the rest is in the original file)
```

## pilot\_meter\_keys.csv

[Open the file](inputs/pilot_meter_keys.csv) · CSV table, 11 KB

| meter\_no | key\_hex | hsm\_label | retired |
|---|---|---|---|
| 41209507 | a3aa0a1ca50077457d327113e9adf12b5c9bc4dcd09ec5eb3ad31271ff10a3d2 | FHPILOT-41209507 | 2026-04-30 |
| 41235179 | ed05e9e0b2cdc095e70f291f95bda99487784596831ec0ec1183e90173d270f0 | FHPILOT-41235179 | 2026-04-30 |
| 41267138 | 71e8eb798cd682e6b51032754081f89c0fefbb2560b1c6088c04769a83ff83bd | FHPILOT-41267138 | 2026-04-30 |
| 41275728 | f63a42cfdf22d2ae273fb8b52ef7f55ab30e8a013d84d7ac720463261a09f07e | FHPILOT-41275728 | 2026-04-30 |
| 41282181 | f055a302183945ffc3bfd04c63d06d295460a0b766b9872fdf59577f3650fbed | FHPILOT-41282181 | 2026-04-30 |
| 41283554 | 7fe578c76af4cb595face074886c45a32a39dfc02d245ed57070f69c9a58302b | FHPILOT-41283554 | 2026-04-30 |
| 41304135 | ba94934996ce9637dea935920bbbb2479585c8b565f60cff68dc70b947457ee2 | FHPILOT-41304135 | 2026-04-30 |
| 41307061 | b891362138455ece31aab0e77f87420c11ee003cbeba2f4599191828ff36583c | FHPILOT-41307061 | 2026-04-30 |
| 41312111 | 74b8e7125863dff61177670db6d4fe695c02a6a9167bac6520f7320f07065c9d | FHPILOT-41312111 | 2026-04-30 |
| 41318253 | 11e0135c535355a4924a811523fb2c0b76de848eae44bc5cd8db5a3c0a5cfaba | FHPILOT-41318253 | 2026-04-30 |
| 41321965 | 77fd69bf676337ff7771d576cc03ff834635decf3a3474ffd218778ad1634a64 | FHPILOT-41321965 | 2026-04-30 |
| 41323085 | a6c04bfca09f91b126a8b186cff1c4a4aff8ce4b3c881768b191f65993e111b6 | FHPILOT-41323085 | 2026-04-30 |
| 41325573 | 6c77d9a2b276e4a7935f457e475aa0554fdbca7453a5d1242beae26f82eedd41 | FHPILOT-41325573 | 2026-04-30 |
| 41337655 | 2a68756331b588dd67cfa24d04770169e13f869077c17c1ee552ae9745d170b7 | FHPILOT-41337655 | 2026-04-30 |
| 41350263 | d1176cd90494030f9843e6de60beff494839f488c1b074068257d4ad6c9026ac | FHPILOT-41350263 | 2026-04-30 |
| 41354731 | a3ee2a9659a84f96cf919afa7608e2dbd1de3bb4c10830b970b562f583e413a2 | FHPILOT-41354731 | 2026-04-30 |
| 41357207 | 86ea0e92edb707c1d909526d321c206ead6ef9412d11ca8058a6f47ceaf1e85a | FHPILOT-41357207 | 2026-04-30 |
| 41361890 | 1d1d3e300c059c5aa421d321b2a556a6ddeb2ba7c8356792c872a14a61fa6765 | FHPILOT-41361890 | 2026-04-30 |
| 41365316 | a50b91285e611f99ab466f74dbf47423a37f8fa6d10230cf19fc6acb3af99dfa | FHPILOT-41365316 | 2026-04-30 |
| 41375827 | 1be458ad539c8576d1c035b4781eb595d704d20ca5423ffdaf35873246f8789d | FHPILOT-41375827 | 2026-04-30 |
| 41385318 | 6fbfd5d1b405f164f056a68aff0d3131762d2651604cbee701fa8469c24095c5 | FHPILOT-41385318 | 2026-04-30 |
| 41396749 | 64ab78c7c44b3a0cef0b0b3e67d6266fbcae98c2d456e791da53fcf693192a95 | FHPILOT-41396749 | 2026-04-30 |
| 41400659 | 3c3692bed94d46dd358155222e06d7e1c8cbceaedb5d9285c28712c6454cfe83 | FHPILOT-41400659 | 2026-04-30 |
| 41403479 | cb292ec89275afd81af147da9683650dbad7e3778215f9b7be4ae0011de3dabb | FHPILOT-41403479 | 2026-04-30 |
| 41406256 | 29e7d55a1a1bd2736a548b69a42c0410ff0ee5dd4bca3c45ac9e0db58123e567 | FHPILOT-41406256 | 2026-04-30 |
| 41406558 | f112a4d0b5d64700de1fa99f8b783412f40b77e8dc8ad286daf6269525327caa | FHPILOT-41406558 | 2026-04-30 |
| 41406678 | 89b02de572715753be4a6b169c6f8fdeb0237a8f34322767670499d4cf81d399 | FHPILOT-41406678 | 2026-04-30 |
| 41419469 | 5fb1218a56dce6b862c5478234864921d3571f13192362a613c68908d37ff2a7 | FHPILOT-41419469 | 2026-04-30 |
| 41430079 | 657cad6eded7fe53a4d63c42c00dea224e1d003f51ebc5ddd2beb847cf4b27ff | FHPILOT-41430079 | 2026-04-30 |
| 41438462 | 9d89286292e7ab168af37a4fda1159094565f88a1e55c332b532a293ac084c4e | FHPILOT-41438462 | 2026-04-30 |
| 41464894 | e39ffce2480fb5fa47ca78abaa29823bbcf1d8f242a5e7be27e7199a402458c6 | FHPILOT-41464894 | 2026-04-30 |
| 41476918 | 5a24dfbc186bb170b2aadcc551576087cce407458576f738a576cf92dac21797 | FHPILOT-41476918 | 2026-04-30 |
| 41486835 | 61daa34f5fb2d5d1b1f3d5e81faaabce0b57a4ab22e2c4bf41d0d8f0402fdf8a | FHPILOT-41486835 | 2026-04-30 |
| 41489528 | 237ddaaf41d0a6a28851cde00678f4bcca472ad64ff39ffddb112e7e2cf67a31 | FHPILOT-41489528 | 2026-04-30 |
| 41503112 | 624a86ba71b700f611ebc2d93de2029865650ecbc535c0003ec1df1d8cf34420 | FHPILOT-41503112 | 2026-04-30 |
| 41510742 | 10212abdf2fc0d776d15253e736a04ff69e8b1e6f4b6df21928d38d82a9be65c | FHPILOT-41510742 | 2026-04-30 |
| 41522512 | 91833755984cb3dd3c073fa6412122741d202708a198ae639a05892527fdad18 | FHPILOT-41522512 | 2026-04-30 |
| 41524324 | 974876c299f68640a49bc87c15bcbe8d719ba5843e525055d67dfd87b30f8315 | FHPILOT-41524324 | 2026-04-30 |
| 41527624 | 6089a08d9f5d1da927d01df28d90508d1a1cef02b6730e7278966f838715db38 | FHPILOT-41527624 | 2026-04-30 |
| 41533629 | 56d068fbc052d46f1c55bbca08bff650edce4f1d2e7338fb55042f7ca1369969 | FHPILOT-41533629 | 2026-04-30 |
| 41550659 | c321891d682d03eb7b2e9c4249deaefbaa5a5c64f020980a5dd314613e5063a8 | FHPILOT-41550659 | 2026-04-30 |
| 41552272 | 6432b249ce4df820760b9c025db93059efc6aed5f6717e3ae66e87e17c252163 | FHPILOT-41552272 | 2026-04-30 |
| 41553140 | c337747c2a077dbb6261dd0e5a2c20b6e77cf9e1713dcb934216a1511773fb68 | FHPILOT-41553140 | 2026-04-30 |
| 41556170 | 2b776672e9d380e1831934f28348a465c8e9d08b3cbe8fb95f15e30c727e39bc | FHPILOT-41556170 | 2026-04-30 |
| 41582046 | 8eab73d1b444f7124d0f89e6141e196ff8ad5147b59219a3b3c6aa6b88c8152b | FHPILOT-41582046 | 2026-04-30 |
| 41584569 | c704068c1cf8e9807e2e94963c98a242d37d0f42b2f6a87f1827204679e8044b | FHPILOT-41584569 | 2026-04-30 |
| 41586778 | cb15c949aa2d75d8bb2f630d08a0d44973b2c1434470804fcce979d0c5f9ebcf | FHPILOT-41586778 | 2026-04-30 |
| 41586921 | 9d73bf226a7c173f31c14aa77b8baa25a6642fec2e153274015d36d87e6e3815 | FHPILOT-41586921 | 2026-04-30 |
| 41591008 | 93a5bbd92e86232f5e1e24376c305ca3016964fe929aeb15724bda11bd8d2dd4 | FHPILOT-41591008 | 2026-04-30 |
| 41598254 | cab9f9cfb14e9a911b0329ef1fbcc48a9aa705423fd00644039e3e423886a40e | FHPILOT-41598254 | 2026-04-30 |
| 41619182 | 43bd61bcc33a61b336bd06cffd94d61508d95b4cae0032ab29768c44e9929e00 | FHPILOT-41619182 | 2026-04-30 |
| 41619419 | c96cee11fb99dee49a603111906edc6d316471617eedfc7f48c9c6e9bc413a8a | FHPILOT-41619419 | 2026-04-30 |
| 41642246 | 3f8d6d085eb3f5a1c4866667b66b754e308a03f4f854287124a6529378861900 | FHPILOT-41642246 | 2026-04-30 |
| 41645987 | 8f49cd683a756acc325ce133348d391c85bcf8064b4c9358e0f0dd70ab403aaa | FHPILOT-41645987 | 2026-04-30 |
| 41652723 | 21d9970fe29b6c22129ca46e53e8b702a4b9ddd85cefa370389e7b8f19839199 | FHPILOT-41652723 | 2026-04-30 |
| 41654996 | 466d4d9398d700978e6e84371920a13f665e9cb732a6b288f963301d08756c48 | FHPILOT-41654996 | 2026-04-30 |
| 41663139 | cbb1e5f53a5a184533203369bd84bb5a13454d5d53e886488a028e9bc4f33894 | FHPILOT-41663139 | 2026-04-30 |
| 41673145 | f2b863e4acc6ac544ac5f0a344ad2f31e7f742af8181d96e237ca57d4cff00eb | FHPILOT-41673145 | 2026-04-30 |
| 41676243 | 78a65da623e4f3a4441738b477a0af3119de9f734bd9569e54243490633d90cb | FHPILOT-41676243 | 2026-04-30 |

… (53 more rows in the original file)

## platform\_notes\_season2.txt

[Open the file](inputs/platform_notes_season2.txt) · text, 2 KB

```
Flex Hours platform notes for season 2
Henry Hernandez, Platform Ops            last touched 5/12/26

CHANNEL
- Hyperledger Fabric 2.5. Pilot channel = flexhours-pilot. Season 2 gets a new
  channel (flexhours-s2) and new chaincode. Pilot channel goes read-only 6/30.
- Peers: us x2, one per aggregator (they host their own), Commission staff
  (read only, no endorsing). Endorsement = us + the aggregator being settled.
- Ledger retention 10 years, records schedule IT-40. Aggregators keep their
  own copies of the block store. I can't delete anything off their disks.
- Private data collections: off today, can be turned on for the new channel.

LIMITS
- 1 MB (1,048,576 bytes) per transaction, everything included. Not moving on
  this one, we had orderer trouble above it.
- Chaincode call times out at 30 s. Runs single threaded on the peers.
- Measured on an aggregator-size peer, Go stdlib P-256: about 0.068 ms per
  scalar multiplication on an arbitrary point. Additions are noise.
- Chaincode is Go standard library + golang.org/x/crypto only. No cgo.
- There's an S3-type object store every channel member can read. Nothing
  stopping you keeping big files there with a SHA-256 on the ledger. Objects
  age out after 36 months.
- Each org also has an mTLS mailbox for direct files, us to them.

HSM
- FIPS 140-3 level 3 unit. P-256 and P-384, HMAC-SHA-2, AES-GCM, its own DRBG.
  No Curve25519, no secp256k1, no pairing curves. Policy is that anything
  touching customer data stays on approved curves and hashes.

SEASON 2 SIZES (from Melissa's enrollment forecast, 5/8)
- 3,900 participants, 5 aggregators
- largest single aggregator 1,180 participants, smallest about 260
- up to 15 events, up to 4 hours each
- first primary-metered industrial customers come in. Largest is the mill at
  6 MW demand, so size the fields for a baseline at full demand for four hours.

DATES
- Spec and reference code to Graciela Friedman's chaincode team: Fri 6/5
- Chaincode freeze 7/31, field test Sept, season opens 11/1
```

## season\_report\_attachment\_B.xlsx

[Open the file](inputs/season_report_attachment_B.xlsx) · Excel workbook, 7 KB

**Sheet: Season table**

| Flex Hours Pilot 2026: season report to the Commission |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Attachment B, participation and energy results. Public filing. DRAFT shell, J. Reynolds 5/14/26 |   |   |   |   |   |   |   |
| Line | Grouping | Customers | Baseline (kWh) | Actual (kWh) | Credited curtailment (kWh) | Credits due under Rider FH (\$) | Notes |
|   | Program |   |   |   |   |   |   |
| B-01 | All participants, season |   |   |   |   |   |   |
|   | By event (program total) |   |   |   |   |   |   |
| B-02 | FH-01  2026-01-14 |   |   |   |   |   |   |
| B-03 | FH-02  2026-01-22 |   |   |   |   |   |   |
| B-04 | FH-03  2026-01-27 |   |   |   |   |   |   |
| B-05 | FH-04  2026-02-05 |   |   |   |   |   |   |
| B-06 | FH-05  2026-02-18 |   |   |   |   |   |   |
| B-07 | FH-06  2026-03-04 |   |   |   |   |   |   |
|   | By aggregator, season |   |   |   |   |   |   |
| B-08 | Northbeam Flex |   |   |   |   |   |   |
| B-09 | Harborline Energy Services |   |   |   |   |   |   |
| B-10 | Twin Ports Load Partners |   |   |   |   |   |   |
|   | By substation area, season |   |   |   |   |   |   |
| B-11 | Duluth East |   |   |   |   |   |   |
| B-12 | Duluth West &amp; Proctor |   |   |   |   |   |   |
| B-13 | Hermantown |   |   |   |   |   |   |
| B-14 | Two Harbors |   |   |   |   |   |   |
|   | By rate class, season |   |   |   |   |   |   |
| B-15 | Residential |   |   |   |   |   |   |
| B-16 | Small General Service |   |   |   |   |   |   |
| B-17 | Large General Service |   |   |   |   |   |   |

**Sheet: What we need**

- Order Point 6 says the season report shall include (a) program season totals for baseline, actual, credited curtailment and credits due, and (b) program baseline and actual for each event. Those have to be in.
- Everything else is ours to offer. Staff would like as much of it as we can give. If we can't have it all, aggregator lines matter most to them, then area, then rate class.
- Any cell we can't print: put 'withheld' and one line in Notes saying why. Participant counts are fine to print everywhere, we've already filed those.
- Credits due = credited curtailment x \$3.50 per kWh, rounded to the cent for each aggregator and event, then added up.
- Attachment B is public the day it's filed, and the aggregators will read it.
