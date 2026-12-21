# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Coleman\_renewal\_request.eml

[Open the file](inputs/Coleman_renewal_request.eml) · email, 1 KB

```
From: Sharon Coleman <scoleman@straitsinlandmarine.com>
To: Adaeze Walsh <awalsh@springwellsfreight.com>
Date: Wed, 08 Apr 2026 10:22:00 -0400
Subject: Springwells renewal - contingent cargo / crime, policy year 4/1/25-3/31/26

Hi Adaeze,

Good talking to you. For the renewal I need your fraud register for the policy year, incidents dated April 1, 2025 through March 31, 2026. What helps me most:

- how many incidents, and by type
- gross loss, what you got back, what we paid, and what stayed with you
- anything still open that could turn into money, with the amount if you know it
- whether the same people keep turning up

Liam gave me a total of $585,965 on his last day. I put that in the file as your fraud loss for the year and my underwriter has been asking me about it ever since, so if the new number is different I'll need a line or two on why.

The register goes into our underwriting file and a copy goes to the reinsurer, so please send it in a form you're comfortable having passed along. Your loss run is attached for reference.

Committee meets on the 27th. If I have it by the 20th we're fine.

Sharon Coleman
Senior Underwriter, Straits Inland Marine
```

## Fraud\_Register\_Standard.docx

[Open the file](inputs/Fraud_Register_Standard.docx) · Word document, 38 KB

Springwells Freight Brokerage. Version 1.1, July 14, 2025. Owner: Adaeze Walsh.

##### 1. One row per incident

An incident is one deception. Count it once however many people tell us about it.

- One booking (one rate confirmation) is one incident, even with two loads on it.

- One change of payee is one incident, however many payments follow it.

- One request for a fuel or express code is one incident.

- One false document is one incident.

- A false paper or changed record that only helps another incident along is part of that incident, not a new one.

- Attempts we stopped count too, at zero loss.

Number them FR-YYYY-NNN in order of incident date, starting at 001 each January.

##### 2. Incident date

Use the day it happened, not the day we found out. The policy year follows this date.

- Booking: the pickup date.

- Change of payee: the date of the first payment to the wrong account, or the date of the request if we stopped it.

- Code: the date of the call.

- False document: the date we paid on it, or the date it was sent in if we did not.

##### 3. Type

Code by how the money or the goods went, not by how the person got in.

| Code | Meaning                                                                |
|------|------------------------------------------------------------------------|
| DB   | Load given to another carrier without our knowledge (double brokering) |
| CT   | Cargo taken, or an attempt to take it                                  |
| PD   | Payment sent, or asked to be sent, to the wrong account                |
| EC   | Fuel or express code obtained by a false caller                        |
| FD   | False or altered document                                              |

If somebody used another company's name to get in, also mark Identity Used = Y and say whose.

##### 4. Status

- CONFIRMED: two sources that do not depend on each other show the deception happened.

- SUSPECTED: there are signs, but one source only, or another explanation is still open.

- NOT FRAUD: what we have points to something else.

##### 5. Money

All amounts as of the register cut-off date.

- Gross loss, freight (DB, PD): everything paid out on the load to anybody, less the rate confirmation amount. Work it load by load. Never below zero.

- Gross loss, cargo (CT): shipper's invoice cost of goods that did not arrive. Ignore the freight charge.

- Gross loss, codes (EC): amount cashed.

- Gross loss, documents (FD): amount paid above the true charge.

- A payment voided before it left the bank was never paid.

- Recovered: money back in our account, or goods back with the shipper at invoice cost. Insurance is not a recovery.

- Insurance paid: its own column.

- Net to Springwells: gross, less recovered, less insurance.

- Open exposure: amounts somebody is asking for, or could fairly ask for, that we have not paid. Never add it to loss.

Headline totals are CONFIRMED only. Show SUSPECTED next to them, not in them.

##### 6. Parties and identifiers

List every party in an incident with its part in it. For each, list every identifier it used: MC, USDOT, phone, email, bank (last four of routing and account), plate, trailer. List every load of ours it touched, whether or not anything went wrong.

A hard identifier is one that two unrelated businesses would not both have. Only a hard identifier links two parties.

Give every carrier one instruction for the desk:

- DO NOT LOAD: the party itself was behind a confirmed incident, or a hard identifier ties it to one.

- VERIFY FIRST: can be used, after a call to the phone number on its federal (FMCSA) record.

- OK TO LOAD: nothing here stands in the way.

##### 7. Sources

Every row says which document, email or export it rests on, closely enough that someone else can find it.

## Straits\_loss\_run\_2026-03-31.pdf

[Open the file](inputs/Straits_loss_run_2026-03-31.pdf) · PDF, 3 KB

```
STRAITS INLAND MARINE
Loss run: Springwells Freight Brokerage, LLC, Detroit, MI
Contingent cargo policy CC-4410882. Period 04/01/2025 to 03/31/2026. Valued 03/31/2026.
Limit 100,000 any one load. Deductible 10,000 each loss.
Claim
Date of loss
Reported
Insured ref
Cause
Loss presented
Deductible
Paid
Reserve
Status
25-1107
07/10/2025
07/15/2025
CC-0719
Theft
38,400
10,000
28,400
0
Closed
25-1139
09/15/2025
09/15/2025
CC-0721
Water
24,200
10,000
14,200
0
Closed
25-1162
11/18/2025
11/25/2025
CC-0731
Theft
118,900
10,000
100,000
0
Closed
Total
181,500
142,600
0
No crime or funds transfer coverage is written under this policy. Incidents reported for information only are not shown.
```

## ap\_payments.csv

[Open the file](inputs/ap_payments.csv) · CSV table, 519 KB

| pay\_id | post\_date | type | payee | carrier\_id | load\_no | invoice\_no | amount | aba\_last4 | acct\_last4 | memo | entered\_by |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 230119 | 2025-01-07 | ACH | Maumee Bay Express Co | C-1379 | 512006 | MB-5327 | 1525.00 | 6105 | 6881 | quick pay | ap2 |
| 230121 | 2025-01-07 | ACH | Brownstown Cartage Co | C-1174 | 512007 | BC-7646 | 1095.00 | 4127 | 2834 | quick pay | ap2 |
| 230123 | 2025-01-07 | ACH | Estral Trucking | C-1366 | 512013 | ET-4926 | 700.00 | 3390 | 6576 | quick pay | mfowler |
| 230124 | 2025-01-14 | ACH | Tamarack Logistics | C-1061 | 512009 | TL-8404 | 1600.00 | 2093 | 6897 | quick pay | ap2 |
| 230125 | 2025-01-14 | ACH | Concord Trucking LLC | C-1296 | 512017 | CT-2771 | 1345.00 | 1552 | 2854 | quick pay | mfowler |
| 230126 | 2025-01-14 | ACH | Rifle River Carriers Inc | C-1536 | 512045 | RR-5148 | 740.00 | 6105 | 9992 | quick pay | ap2 |
| 230127 | 2025-01-14 | ACH | Menominee Logistics Inc | C-1402 | 512049 | ML-4752 | 1135.00 | 3390 | 2397 | quick pay | mfowler |
| 230128 | 2025-01-14 | ACH | Gibraltar Transport Co | C-1184 | 512053 | GT-5729 | 730.00 | 6105 | 0248 | quick pay | mfowler |
| 230129 | 2025-01-14 | ACH | Deerfield Carriers LLC | C-1578 | 512060 | DC-8381 | 1005.00 | 2210 | 2811 | quick pay | mfowler |
| 230130 | 2025-01-14 | ACH | Erie Shore Factoring | C-1488 | 512084 | BB-1164 | 1210.00 | 4471 | 8035 | quick pay | mfowler |
| 230132 | 2025-01-14 | ACH | Corktown Cartage Co | C-1236 | 512085 | CC-9870 | 2670.00 | 2093 | 9747 | quick pay | ap2 |
| 230134 | 2025-01-14 | ACH | Ottawa Lake Haulage | C-1128 | 512088 | OL-6726 | 1015.00 | 2210 | 6273 | quick pay | mfowler |
| 230135 | 2025-01-14 | ACH | Belle River Transport LLC | C-1064 | 512089 | BR-2412 | 3050.00 | 2093 | 5279 | quick pay | ap2 |
| 230137 | 2025-01-14 | ACH | Erie Shore Factoring | C-1488 | 512094 | BB-5770 | 2225.00 | 4471 | 8035 | quick pay | mfowler |
| 230138 | 2025-01-14 | ACH | Maumee Bay Express Co | C-1379 | 512107 | MB-8724 | 695.00 | 6105 | 6881 | quick pay | mfowler |
| 230139 | 2025-01-14 | ACH | Cobalt Bridge Capital | C-1353 | 512113 | HH-7884 | 1100.00 | 0915 | 2280 | quick pay | mfowler |
| 230141 | 2025-01-21 | ACH | Erie Shore Factoring | C-1054 | 512116 | WR-8270 | 2885.00 | 4471 | 8035 | quick pay | mfowler |
| 230142 | 2025-01-21 | ACH | Menominee Logistics Inc | C-1402 | 512129 | ML-3056 | 1230.00 | 3390 | 2397 | quick pay | mfowler |
| 230143 | 2025-01-21 | ADV DEDUCT | Menominee Logistics Inc | C-1402 | 512129 | ML-3056 | -600.00 | 3390 | 2397 | advance taken | mfowler |
| 230144 | 2025-01-21 | CHECK | Crystal Falls Trucking Inc | C-1049 | 512140 | CF-4290 | 1465.00 | 8316 | 0634 | quick pay | ap2 |
| 230146 | 2025-01-21 | ACH | Grosse Ile Express LLC | C-1101 | 512163 | GI-3903 | 1170.00 | 2093 | 9489 | quick pay | ap2 |
| 230147 | 2025-01-21 | ACH | Lambertville Hauling Co | C-1228 | 512171 | LH-7911 | 1220.00 | 7714 | 7262 | quick pay | mfowler |
| 230149 | 2025-01-21 | ACH | Concord Cartage LLC | C-1474 | 512176 | CC-1022 | 1235.00 | 2093 | 2475 | quick pay | mfowler |
| 230151 | 2025-01-21 | ACH | Cobalt Bridge Capital | C-1353 | 512180 | HH-9792 | 1220.00 | 0915 | 2280 | quick pay | mfowler |
| 230153 | 2025-01-21 | ACH | Pigeon Express LLC | C-1471 | 512182 | PE-5888 | 880.00 | 4127 | 3363 | quick pay | ap2 |
| 230154 | 2025-01-21 | ACH | Dexter Freight Lines | C-1286 | 512188 | DF-9643 | 1875.00 | 2210 | 8036 | quick pay | mfowler |
| 230156 | 2025-01-21 | ACH | Black River Express LLC | C-1372 | 512197 | BR-4714 | 1450.00 | 1552 | 2511 | quick pay | ap2 |
| 230157 | 2025-01-21 | ACH | Tamarack Logistics | C-1061 | 512203 | TL-1123 | 1315.00 | 2093 | 6897 | quick pay | ap2 |
| 230158 | 2025-01-28 | ACH | Gibraltar Haulage Co | C-1422 | 512213 | GH-3181 | 1270.00 | 4127 | 9256 | quick pay | mfowler |
| 230160 | 2025-01-28 | ADV DEDUCT | Gibraltar Haulage Co | C-1422 | 512213 | GH-3181 | -400.00 | 4127 | 9256 | advance taken | mfowler |
| 230162 | 2025-01-28 | ACH | Ida Transport LLC | C-1551 | 512215 | IT-2735 | 920.00 | 2210 | 1525 | quick pay | mfowler |
| 230163 | 2025-01-28 | ACH | Superior Express LLC | C-1268 | 512243 | SE-3723 | 1330.00 | 4127 | 7802 | quick pay | mfowler |
| 230165 | 2025-01-28 | ACH | Clayton Transport Inc | C-1020 | 512249 | CT-4000 | 3165.00 | 2093 | 8897 | quick pay | mfowler |
| 230167 | 2025-01-28 | ACH | Rifle River Carriers Inc | C-1536 | 512251 | RR-5908 | 755.00 | 6105 | 9992 | quick pay | mfowler |
| 230168 | 2025-01-28 | ACH | Tri-County Receivables | C-1273 | 512262 | PI-4607 | 2810.00 | 1552 | 6619 | quick pay | mfowler |
| 230170 | 2025-01-28 | ACH | Petersburg Haulage Inc | C-1377 | 512275 | PH-3271 | 1300.00 | 1552 | 0089 | quick pay | mfowler |
| 230172 | 2025-01-28 | ACH | Lambertville Hauling Co | C-1228 | 512279 | LH-3592 | 1060.00 | 7714 | 7262 | quick pay | mfowler |
| 230174 | 2025-01-28 | ACH | Superior Express LLC | C-1268 | 512282 | SE-5812 | 3210.00 | 4127 | 7802 | quick pay | mfowler |
| 230175 | 2025-01-28 | ACH | Clayton Transport Inc | C-1020 | 512286 | CT-5695 | 2100.00 | 2093 | 8897 | quick pay | mfowler |
| 230176 | 2025-01-28 | CHECK | Willow Run Cartage | C-1390 | 512295 | WR-2354 | 1245.00 | 4127 | 6637 | quick pay | mfowler |
| 230177 | 2025-01-28 | ACH | Ridgeway Hauling Inc | C-1322 | 512296 | RH-2779 | 1385.00 | 3390 | 3903 | quick pay | ap2 |
| 230178 | 2025-01-28 | ACH | Grindstone Logistics LLC | C-1189 | 512297 | GL-6127 | 1885.00 | 3390 | 6855 | quick pay | ap2 |
| 230179 | 2025-02-04 | CHECK | Cass River Motor Freight | C-1137 | 512008 | CR-2567 | 1275.00 | 7714 | 1567 |   | mfowler |
| 230181 | 2025-02-04 | ACH | Battle River Cartage Co | C-1199 | 512014 | BR-4907 | 740.00 | 2093 | 2827 |   | mfowler |
| 230183 | 2025-02-04 | ACH | Cold Water Motor Freight LLC | C-1144 | 512015 | CW-7350 | 1425.00 | 9480 | 3104 |   | ap2 |
| 230184 | 2025-02-04 | ACH | Crystal Falls Trucking Inc | C-1049 | 512018 | CF-3700 | 750.00 | 8316 | 0634 |   | mfowler |
| 230185 | 2025-02-04 | ACH | Brownstown Cartage Co | C-1174 | 512022 | BC-6268 | 990.00 | 4127 | 2834 |   | mfowler |
| 230186 | 2025-02-04 | ACH | Napoleon Hauling LLC | C-1038 | 512023 | NH-5724 | 1430.00 | 3390 | 7737 |   | mfowler |
| 230187 | 2025-02-04 | ACH | Belle River Transport LLC | C-1064 | 512025 | BR-5246 | 1120.00 | 2093 | 5279 |   | mfowler |
| 230188 | 2025-02-04 | ACH | Cobalt Bridge Capital | C-1448 | 512034 | RR-3658 | 1395.00 | 0915 | 2280 |   | mfowler |
| 230190 | 2025-02-04 | ACH | Gibraltar Express Co | C-1013 | 512036 | GE-6407 | 1230.00 | 5027 | 6448 |   | mfowler |
| 230191 | 2025-02-04 | ACH | Menominee Logistics Inc | C-1402 | 512040 | ML-8121 | 780.00 | 3390 | 2397 |   | mfowler |
| 230193 | 2025-02-04 | ACH | Cobalt Bridge Capital | C-1338 | 512046 | SC-9401 | 1045.00 | 0915 | 2280 |   | ap2 |
| 230195 | 2025-02-04 | ADV DEDUCT | Cobalt Bridge Capital | C-1338 | 512046 | SC-9401 | -250.00 | 0915 | 2280 | advance taken | ap2 |
| 230197 | 2025-02-04 | ACH | Erie Shore Factoring | C-1255 | 512051 | SC-7443 | 1005.00 | 4471 | 8035 |   | mfowler |
| 230198 | 2025-02-04 | ADV DEDUCT | Erie Shore Factoring | C-1255 | 512051 | SC-7443 | -300.00 | 4471 | 8035 | advance taken | mfowler |
| 230199 | 2025-02-04 | ACH | Cobalt Bridge Capital | C-1353 | 512054 | HH-2702 | 2395.00 | 0915 | 2280 |   | ap2 |
| 230200 | 2025-02-04 | ACH | Cobalt Bridge Capital | C-1530 | 512058 | BR-8411 | 1460.00 | 0915 | 2280 |   | mfowler |
| 230201 | 2025-02-04 | ACH | Superior Freight Lines LLC | C-1351 | 512061 | SF-8327 | 1600.00 | 7714 | 0992 |   | ap2 |

… (5,486 more rows in the original file)

## cargo\_claims.xlsx

[Open the file](inputs/cargo_claims.xlsx) · Excel workbook, 7 KB

**Sheet: Cargo claims**

| claim\_no | load\_no | customer | opened | cause | claimed | invoice\_cost | returned\_at\_cost | paid\_to\_customer | paid\_date | insurer\_claim | insurer\_paid | insurer\_paid\_date | status | notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CC-0702 | 512141 | Plymouth Appliance Parts | 2025-01-16 | Shortage | 615 | 615 |   | 615 | 2025-02-25 |   |   |   | Closed |   |
| CC-0703 | 512316 | Taylor Cold Drinks Distribution | 2025-01-28 | Late delivery chargeback | 880 | 880 |   | 880 | 2025-03-11 |   |   |   | Closed |   |
| CC-0704 | 512553 | Warren Axle Products | 2025-02-11 | Shortage | 1240 | 1240 |   | 0 |   |   |   |   | Denied |   |
| CC-0705 | 513063 | Pontiac Plastics Molding | 2025-03-21 | Shortage | 1575 | 1575 |   | 1575 | 2025-05-01 |   |   |   | Closed |   |
| CC-0706 | 513184 | Delray Salt &amp; Chemical | 2025-03-31 | Damage - forklift | 1240 | 1240 |   | 1240 | 2025-05-13 |   |   |   | Closed |   |
| CC-0707 | 513639 | Warren Axle Products | 2025-04-30 | Late delivery chargeback | 1575 | 1575 |   | 1575 | 2025-06-10 |   |   |   | Closed |   |
| CC-0708 | 513901 | Dearborn Interior Systems | 2025-05-23 | Shortage | 880 | 880 |   | 880 | 2025-07-03 |   |   |   | Closed |   |
| CC-0709 | 514267 | Pontiac Plastics Molding | 2025-06-12 | Damage - shifted | 420 | 420 |   | 420 | 2025-07-22 |   |   |   | Closed |   |
| CC-0717 | 514497 | Huron Valley Pet Foods | 2025-06-26 | Shortage | 6240 |   |   | 0 |   |   |   |   | Closed | withdrawn, pallets found |
| CC-0718 | 514591 | Taylor Cold Drinks Distribution | 2025-07-02 | Water damage | 1575 | 1575 |   | 1575 | 2025-08-12 |   |   |   | Closed |   |
| CC-0719 | 514724 | Taylor Cold Drinks Distribution | 2025-07-11 | Theft | 97200 | 61440 | 23040 | 38400 | 2025-09-30 | 25-1107 | 28400 | 2025-11-04 | Closed | 9 of 24 plt back 7/16, customer took them |
| CC-0720 | 514912 | Livonia Brake Components | 2025-07-28 | Late delivery chargeback | 960 | 960 |   | 0 |   |   |   |   | Denied |   |
| CC-0721 | 515714 | Plymouth Appliance Parts | 2025-09-15 | Water damage | 24200 | 24200 |   | 24200 | 2025-10-28 | 25-1139 | 14200 | 2025-12-09 | Closed | above 10,000 deductible |
| CC-0722 | 515843 | Allen Park Copper &amp; Brass | 2025-09-24 | Late delivery chargeback | 420 | 420 |   | 420 | 2025-11-04 |   |   |   | Closed |   |
| CC-0723 | 515931 | Plymouth Appliance Parts | 2025-10-02 | Damage - shifted | 3680 | 3680 |   | 3680 | 2025-11-11 |   |   |   | Closed |   |
| CC-0724 | 516210 | Motor City Fastener Supply | 2025-10-15 | Late delivery chargeback | 420 | 420 |   | 0 |   |   |   |   | Denied |   |
| CC-0731 | 516676 | Allen Park Copper &amp; Brass | 2025-11-25 | Theft | 118900 | 118900 |   | 118900 | 2026-01-22 | 25-1162 | 100000 | 2026-02-26 | Closed | policy limit 100k any one load |
| CC-0732 | 516795 | Huron Valley Pet Foods | 2025-12-01 | Shortage | 615 | 615 |   | 0 |   |   |   |   | Denied |   |
| CC-0733 | 516827 | Warren Axle Products | 2025-12-04 | Damage - shifted | 2310 | 2310 |   | 0 |   |   |   |   | Denied |   |
| CC-0734 | 517433 | Livonia Brake Components | 2026-01-12 | Late delivery chargeback | 615 | 615 |   | 615 | 2026-02-24 |   |   |   | Closed |   |
| CC-0736 | 517547 | Sterling Electronics Distribution | 2026-01-15 | Theft | 74250 | 74250 | 66825 | 7425 | 2026-02-19 | none | 0 |   | Closed | 18 of 20 plt back 1/19, under deductible |
| CC-0737 | 517572 | Plymouth Appliance Parts | 2026-01-21 | Damage - shifted | 420 | 420 |   | 420 | 2026-03-03 |   |   |   | Closed |   |
| CC-0738 | 517878 | Livonia Brake Components | 2026-02-09 | Shortage | 2310 | 2310 |   | 2310 | 2026-03-24 |   |   |   | Closed |   |
| CC-0739 | 518365 | Allen Park Copper &amp; Brass | 2026-03-18 | Shortage | 2310 | 2310 |   | 0 |   |   |   |   | Open |   |

## desk\_drawer\_paperwork.pdf

[Open the file](inputs/desk_drawer_paperwork.pdf) · PDF, 933 KB

```
--- page 1 of 15 ---
DOWNRIVER CARGO THEFT TASK FORCE
Incident summary for victim / insurer use   |   Report DCT-25-0388
Offense
Larceny of cargo by false pretenses
Location
Taylor Cold Drinks Distribution, Dock 6, Taylor, MI
Occurred
Thu 07/10/2025, 08:50 - 09:25
Reported
07/10/2025, 12:40 by shipper
Broker / load
Springwells Freight Brokerage, load 514724
Property
24 pallets canned energy drink
Property value
To be established by shipper invoice
Investigator
A. Kowalski
A white Freightliner day cab with a 53 ft van arrived at 08:50. The driver gave the correct Springwells load
number and said he was with "Au Gres". The shipping clerk did not check the name on the truck door. The
trailer was loaded and left at 09:25.
At 11:05 a second truck, with Au Gres Transport Inc on both doors, arrived for the same load. The Au Gres
driver showed the rate confirmation sent by Springwells the day before. His electronic log and the fuel receipt
he produced place the truck in Bay City at 08:40. Investigator contacted Au Gres Transport at the number on its
federal registration and confirmed the driver and unit.
Plate taken from the gate sheet (first truck) does not return to Au Gres Transport. It returns to a tractor reported
sold for export in 2024.
On 07/16/2025, 9 pallets of the product were recovered from a rented storage bay in Inkster and released to the
shipper the same day, seals intact. The other 15 pallets have not been found. Case open.

--- page 2 of 15 ---


--- page 3 of 15 ---


--- page 4 of 15 ---


--- page 5 of 15 ---


--- page 6 of 15 ---


--- page 7 of 15 ---


--- page 8 of 15 ---


--- page 9 of 15 ---


--- page 10 of 15 ---


--- page 11 of 15 ---


--- page 12 of 15 ---


--- page 13 of 15 ---


--- page 14 of 15 ---
DOWNRIVER CARGO THEFT TASK FORCE
Incident summary for victim / insurer use   |   Report DCT-26-0021
Offense
Larceny of cargo by false pretenses
Location
Sterling Electronics Distribution, Sterling Heights, MI
Occurred
Wed 01/14/2026, about 10:15
Reported
01/15/2026 by broker
Broker / load
Springwells Freight Brokerage, load 517547
Property
20 pallets car audio units
Investigator
A. Kowalski
Load was tendered to a party using the name and MC number of Lakeshore Meridian Haulage Inc. Driver
contact given to the broker was 419-555-0177. The number is prepaid and has gone unanswered since 01/15.
The freight was not delivered. On 01/19/2026 a trailer was found parked at a truck stop off I-75 in Monroe
County. 18 of 20 pallets were on board, undamaged, and were released to the shipper that afternoon.
Investigator spoke to Lakeshore Meridian Haulage Inc, Muskegon, at the number on its federal registration. It
has no record of this load, owns no equipment in the Detroit area and has filed its own complaint about use of
its MC number.

--- page 15 of 15 ---
```

## express\_code\_log.csv

[Open the file](inputs/express_code_log.csv) · CSV table, 19 KB

| code\_id | issued\_at | load\_no | callback\_phone | amount | issued\_by | status | cashed\_at | cashed\_ts | purpose |
|---|---|---|---|---|---|---|---|---|---|
| 70312 | 2025-01-06 16:33 | 512051 | 330-555-0119 | 300 | ndesk | Cashed | Whiteland IN | 2025-01-06 17:08 | Repair |
| 70314 | 2025-01-06 19:03 | 512046 | 810-555-0106 | 250 | ndesk | Cashed | Perrysburg OH | 2025-01-06 20:59 | Repair |
| 70315 | 2025-01-07 15:47 | 512081 | 414-555-0153 | 500 | csdesk2 | Cashed | Monroe MI | 2025-01-07 16:19 | Fuel advance |
| 70318 | 2025-01-09 18:01 | 512111 | 260-555-0197 | 300 | ndesk | Cashed | Gary IN | 2025-01-09 19:05 | Fuel advance |
| 70320 | 2025-01-13 09:47 | 512154 | 586-555-0175 | 200 | csdesk4 | Cashed | Lake Station IN | 2025-01-13 10:06 | Fuel advance |
| 70321 | 2025-01-13 18:56 | 512129 | 419-555-0113 | 600 | ndesk | Cashed | Perrysburg OH | 2025-01-13 19:47 | Fuel advance |
| 70322 | 2025-01-14 09:49 | 512160 | 216-555-0122 | 400 | ndesk | Cashed | Effingham IL | 2025-01-14 10:54 | Fuel advance |
| 70324 | 2025-01-17 19:33 | 512213 | 219-555-0168 | 400 | ndesk | Cashed | Whiteland IN | 2025-01-17 20:01 | Fuel advance |
| 70325 | 2025-01-20 21:39 | 512240 | 734-555-0174 | 200 | csdesk4 | Cashed | Monroe MI | 2025-01-20 22:03 | Fuel advance |
| 70326 | 2025-01-21 21:42 | 512274 | 773-555-0187 | 650 | ndesk | Cashed | Gary IN | 2025-01-21 21:58 | Fuel advance |
| 70329 | 2025-01-22 20:02 | 512292 | 847-555-0126 | 250 | ndesk | Cashed | Effingham IL | 2025-01-22 21:52 | Fuel advance |
| 70330 | 2025-01-23 12:05 | 512318 | 419-555-0175 | 400 | csdesk2 | Cashed | Joliet IL | 2025-01-23 13:54 | Lumper |
| 70332 | 2025-01-23 16:59 | 512300 | 248-555-0128 | 400 | ndesk | Cashed | Dexter MI | 2025-01-23 17:13 | Fuel advance |
| 70334 | 2025-01-24 22:41 | 512310 | 269-555-0184 | 300 | ndesk | Cashed | Perrysburg OH | 2025-01-24 23:34 | Repair |
| 70337 | 2025-01-27 15:49 | 512341 | 219-555-0175 | 600 | ndesk | Cashed | Lake Station IN | 2025-01-27 16:57 | Repair |
| 70340 | 2025-01-28 21:17 | 512367 | 517-555-0148 | 200 | ndesk | Cashed | Walton KY | 2025-01-28 22:38 | Fuel advance |
| 70342 | 2025-01-29 16:14 | 512383 | 616-555-0178 | 300 | csdesk4 | Cashed | Whiteland IN | 2025-01-29 17:50 | Lumper |
| 70345 | 2025-01-29 17:33 | 512377 | 226-555-0109 | 400 | csdesk2 | Cashed | Monroe MI | 2025-01-29 18:44 | Fuel advance |
| 70346 | 2025-01-30 20:18 | 512392 | 567-555-0185 | 300 | ndesk | Cashed | Perrysburg OH | 2025-01-30 21:09 | Repair |
| 70347 | 2025-01-31 09:02 | 512401 | 226-555-0162 | 400 | csdesk2 | Cashed | Gary IN | 2025-01-31 10:02 | Lumper |
| 70350 | 2025-02-03 12:06 | 512424 | 248-555-0188 | 300 | csdesk4 | Cashed | Walton KY | 2025-02-03 13:31 | Repair |
| 70351 | 2025-02-05 20:59 | 512474 | 269-555-0180 | 500 | csdesk2 | Cashed | Effingham IL | 2025-02-05 21:07 | Repair |
| 70354 | 2025-02-05 22:34 | 512485 | 317-555-0161 | 300 | ndesk | Cashed | Whiteland IN | 2025-02-05 23:51 | Fuel advance |
| 70357 | 2025-02-06 16:37 | 512489 | 567-555-0104 | 300 | ndesk | Cashed | Whiteland IN | 2025-02-06 17:51 | Fuel advance |
| 70358 | 2025-02-10 22:01 | 512516 | 947-555-0153 | 500 | csdesk4 | Cashed | Joliet IL | 2025-02-10 23:26 | Fuel advance |
| 70360 | 2025-02-11 06:01 | 512559 | 260-555-0108 | 200 | csdesk4 | Cashed | Monroe MI | 2025-02-11 07:28 | Repair |
| 70361 | 2025-02-13 12:06 | 512588 | 708-555-0162 | 350 | ndesk | Cashed | Joliet IL | 2025-02-13 13:06 | Lumper |
| 70364 | 2025-02-21 06:01 | 512690 | 616-555-0164 | 300 | ndesk | Cashed | Dexter MI | 2025-02-21 07:25 | Fuel advance |
| 70367 | 2025-02-21 19:19 | 512694 | 906-555-0198 | 300 | ndesk | Cashed | Perrysburg OH | 2025-02-21 20:52 | Fuel advance |
| 70369 | 2025-02-24 09:29 | 512740 | 248-555-0195 | 400 | csdesk4 | Cashed | Lake Station IN | 2025-02-24 10:05 | Repair |
| 70371 | 2025-02-24 10:33 | 512715 | 517-555-0109 | 500 | ndesk | Cashed | Perrysburg OH | 2025-02-24 11:36 | Fuel advance |
| 70373 | 2025-02-24 22:10 | 512719 | 773-555-0187 | 500 | ndesk | Voided |   |   | Fuel advance |
| 70374 | 2025-02-25 10:42 | 512750 | 419-555-0175 | 250 | ndesk | Cashed | Monroe MI | 2025-02-25 11:13 | Repair |
| 70375 | 2025-03-03 06:09 | 512821 | 219-555-0142 | 250 | ndesk | Voided |   |   | Fuel advance |
| 70377 | 2025-03-03 17:03 | 512823 | 810-555-0106 | 250 | ndesk | Cashed | Effingham IL | 2025-03-03 18:29 | Lumper |
| 70379 | 2025-03-04 22:40 | 512844 | 248-555-0110 | 200 | csdesk4 | Cashed | Gary IN | 2025-03-04 23:26 | Fuel advance |
| 70381 | 2025-03-05 10:23 | 512857 | 219-555-0196 | 300 | ndesk | Cashed | Dexter MI | 2025-03-05 11:17 | Fuel advance |
| 70384 | 2025-03-06 06:21 | 512877 | 269-555-0184 | 200 | ndesk | Cashed | Gary IN | 2025-03-06 07:05 | Repair |
| 70385 | 2025-03-07 11:27 | 512880 | 330-555-0186 | 500 | csdesk4 | Cashed | Woodhaven MI | 2025-03-07 12:36 | Fuel advance |
| 70388 | 2025-03-07 12:57 | 512879 | 419-555-0198 | 400 | ndesk | Cashed | Joliet IL | 2025-03-07 13:51 | Lumper |
| 70390 | 2025-03-10 06:33 | 512925 | 906-555-0149 | 400 | ndesk | Cashed | Lake Station IN | 2025-03-10 07:50 | Lumper |
| 70393 | 2025-03-10 11:03 | 512901 | 313-555-0175 | 500 | ndesk | Cashed | Effingham IL | 2025-03-10 12:43 | Repair |
| 70395 | 2025-03-17 06:23 | 513021 | 219-555-0148 | 400 | csdesk4 | Cashed | Effingham IL | 2025-03-17 07:34 | Repair |
| 70398 | 2025-03-17 20:44 | 513042 | 330-555-0194 | 400 | csdesk2 | Cashed | Monroe MI | 2025-03-17 21:35 | Fuel advance |
| 70401 | 2025-03-17 22:36 | 513019 | 989-555-0172 | 400 | ndesk | Cashed | Lake Station IN | 2025-03-17 23:55 | Lumper |
| 70404 | 2025-03-19 12:00 | 513075 | 317-555-0108 | 300 | ndesk | Cashed | Dexter MI | 2025-03-19 13:46 | Fuel advance |
| 70405 | 2025-03-21 12:07 | 513100 | 414-555-0182 | 500 | csdesk4 | Voided |   |   | Fuel advance |
| 70406 | 2025-03-24 22:28 | 513111 | 502-555-0170 | 400 | csdesk2 | Cashed | Effingham IL | 2025-03-24 23:37 | Repair |
| 70409 | 2025-03-25 06:37 | 513149 | 947-555-0132 | 300 | csdesk2 | Cashed | Gary IN | 2025-03-25 07:16 | Fuel advance |
| 70412 | 2025-03-26 13:10 | 513166 | 517-555-0161 | 200 | ndesk | Cashed | Gary IN | 2025-03-26 14:25 | Repair |
| 70414 | 2025-03-27 13:46 | 513183 | 574-555-0118 | 400 | csdesk2 | Cashed | Walton KY | 2025-03-27 14:24 | Fuel advance |
| 70416 | 2025-03-28 08:43 | 513187 | 419-555-0145 | 300 | csdesk2 | Cashed | Effingham IL | 2025-03-28 09:41 | Fuel advance |
| 70418 | 2025-04-01 17:11 | 513236 | 574-555-0197 | 300 | csdesk2 | Cashed | Gary IN | 2025-04-01 18:53 | Lumper |
| 70419 | 2025-04-04 15:10 | 513278 | 773-555-0149 | 400 | csdesk4 | Cashed | Perrysburg OH | 2025-04-04 16:14 | Lumper |
| 70422 | 2025-04-04 21:10 | 513282 | 216-555-0151 | 350 | csdesk4 | Cashed | Perrysburg OH | 2025-04-04 22:33 | Fuel advance |
| 70424 | 2025-04-07 13:51 | 513329 | 517-555-0154 | 500 | csdesk2 | Cashed | Monroe MI | 2025-04-07 14:45 | Fuel advance |
| 70425 | 2025-04-07 16:45 | 513302 | 231-555-0137 | 400 | csdesk2 | Cashed | Effingham IL | 2025-04-07 17:21 | Fuel advance |
| 70426 | 2025-04-08 13:19 | 513344 | 419-555-0145 | 300 | csdesk4 | Cashed | Perrysburg OH | 2025-04-08 14:18 | Fuel advance |
| 70429 | 2025-04-10 22:45 | 513367 | 248-555-0136 | 300 | csdesk2 | Cashed | Gary IN | 2025-04-10 23:40 | Fuel advance |

… (136 more rows in the original file)

## fraud\_inbox.mbox

[Open the file](inputs/fraud_inbox.mbox) · MBOX file, 41 KB

```
From fraud@springwellsfreight.com Wed Jan 22 07:14:00 2025
Date: Wed, 22 Jan 2025 07:14:00 -0500
From: Night Desk <ndesk@springwellsfreight.com>
To: Fraud Inbox <fraud@springwellsfreight.com>
Subject: code last night
Message-ID: <20250100.sf@springwellsfreight.com>
MIME-Version: 1.0
Content-Type: text/plain; charset=us-ascii

Liam - driver called about 9:40 needing fuel, said he was on 512274 and dispatch wasn't picking up. He had the load number and the pickup city so I gave him 650. This morning the real driver checks in from the same load and says he never called. Number he called from was 773-555-0187. Cashed in Gary before I even finished my coffee. Sorry.

From fraud@springwellsfreight.com Wed Feb 19 15:02:00 2025
Date: Wed, 19 Feb 2025 15:02:00 -0500
From: billing@wolfcreekcartage.com
To: Fraud Inbox <fraud@springwellsfreight.com>
Subject: unpaid - your load 512560
Message-ID: <20250137.sf@springwellsfreight.com>
MIME-Version: 1.0
Content-Type: text/plain; charset=us-ascii

Who do I talk to about getting paid. We hauled 512560 Canton to Columbus on 2/11 for an outfit called Kestrel Ridge. They booked us at 1150 and now the phone just rings. Your name is on the BOL as the broker. Invoice WC-2207 attached. We didn't know it was anybody's load but theirs.

From fraud@springwellsfreight.com Thu Feb 20 09:11:00 2025
Date: Thu, 20 Feb 2025 09:11:00 -0500
From: Liam Garrett <lgarrett@springwellsfreight.com>
To: Madison Fowler <mfowler@springwellsfreight.com>
Cc: Fraud Inbox <fraud@springwellsfreight.com>
Subject: RE: unpaid - your load 512560
Message-ID: <20250174.sf@springwellsfreight.com>
MIME-Version: 1.0
Content-Type: text/plain; charset=us-ascii

Never heard of Wolf Creek hauling this for us, we had Kestrel on it. Kestrel says it was "a partner carrier". Paying WC the 1150 to keep the customer out of it. Putting Wolf Creek on DNU too, they had no business on our freight.

From fraud@springwellsfreight.com Tue Feb 25 06:58:00 2025
Date: Tue, 25 Feb 2025 06:58:00 -0500
From: Night Desk <ndesk@springwellsfreight.com>
To: Fraud Inbox <fraud@springwellsfreight.com>
Subject: another code caller
Message-ID: <20250211.sf@springwellsfreight.com>
MIME-Version: 1.0
Content-Type: text/plain; charset=us-ascii

Same voice as January, same number (773-555-0187), this time 512719. I'd already read him the code for 500 when I noticed. Called the card company right after and they killed it before it was used.

From fraud@springwellsfreight.com Tue Mar 11 13:40:00 2025
Date: Tue, 11 Mar 2025 13:40:00 -0400
From: Madison Fowler <mfowler@springwellsfreight.com>
To: Liam Garrett <lgarrett@springwellsfreight.com>
Cc: Fraud Inbox <fraud@springwellsfreight.com>
Subject: Sable Point lumper receipt
Message-ID: <20250248.sf@springwellsfreight.com>
MIME-Version: 1.0
Content-Type: text/plain; charset=us-ascii

The warehouse sent me their copy of the lumper receipt on 512837 because they were closing out their month. Theirs says 145. The one Sable Point sent us says 385 and we paid 385 on the 6th. Same receipt number. Both in your drawer.

From fraud@springwellsfreight.com Wed Apr 09 10:25:00 2025
Date: Wed, 09 Apr 2025 10:25:00 -0400
From: billing@dundeelinehaul.com
To: Fraud Inbox <fraud@springwellsfreight.com>
Subject: Load 513189 Ecorse to Louisville
Message-ID: <20250285.sf@springwellsfreight.com>
MIME-Version: 1.0
Content-Type: text/plain; charset=us-ascii

Hello, we delivered this 3/31 for Kestrel Ridge Transport at $1,700 and they are not answering. Receiver gave us your number. Can you help. Invoice DL-0918.

From fraud@springwellsfreight.com Wed Apr 09 11:31:00 2025
Date: Wed, 09 Apr 2025 11:31:00 -0400
From: Madison Fowler <mfowler@springwellsfreight.com>
To: Liam Garrett <lgarrett@springwellsfreight.com>
Cc: Fraud Inbox <fraud@springwellsfreight.com>
Subject: RE: Load 513189 Ecorse to Louisville
Message-ID: <20250322.sf@springwellsfreight.com>
MIME-Version: 1.0
Content-Type: text/plain; charset=us-ascii

I hadn't released Kestrel's money on this one yet (2,050) so I'm just going to hold it for good and pay Dundee their 1,700.

From fraud@springwellsfreight.com Mon Apr 28 16:12:00 2025
Date: Mon, 28 Apr 2025 16:12:00 -0400
From: Liam Garrett <lgarrett@springwellsfreight.com>
To: David Thomas <dthomas@springwellsfreight.com>
Cc: Fraud Inbox <fraud@springwellsfreight.com>
Subject: Kestrel again
Message-ID: <20250359.sf@springwellsfreight.com>
MIME-Version: 1.0
Content-Type: text/plain; charset=us-ascii

Onsted Cartage called, they hauled 513435 for Kestrel at 1500 and haven't been paid. We quick-paid Kestrel 1950 last week. I'm done with Kestrel, DNU.

From fraud@springwellsfreight.com Wed Apr 30 09:20:00 2025
Date: Wed, 30 Apr 2025 09:20:00 -0400
From: billing@raisinriverexpress.com
To: Fraud Inbox <fraud@springwellsfreight.com>
Subject: 513437 - Dearborn to Chicago
Message-ID: <20250396.sf@springwellsfreight.com>
MIME-Version: 1.0
Content-Type: text/plain; charset=us-ascii

We ran this one on 4/15 for Kestrel Ridge. $1,500 agreed, invoice RR-1173, nothing received. There were two trucks at the dock that morning on the same deal, I think the other one was Onsted.

From fraud@springwellsfreight.com Thu May 01 08:05:00 2025
Date: Thu, 01 May 2025 08:05:00 -0400
From: David Thomas <dthomas@springwellsfreight.com>
To: Liam Garrett <lgarrett@springwellsfreight.com>
Cc: Fraud Inbox <fraud@springwellsfreight.com>
Subject: 513645 wrong truck
Message-ID: <20250433.sf@springwellsfreight.com>
MIME-Version: 1.0
Content-Type: text/plain; charset=us-ascii

Ecorse Stamping says the truck that showed up for 513645 had OJIBWAY HAULING on the door and the driver signed the BOL Ojibway. We gave that load to Corktown Cartage. Looks like the Kestrel thing all over again.

From fraud@springwellsfreight.com Mon May 05 14:48:00 2025
Date: Mon, 05 May 2025 14:48:00 -0400
From: office@corktowncartage.com
To: Liam Garrett <lgarrett@springwellsfreight.com>
Cc: Fraud Inbox <fraud@springwellsfreight.com>
Subject: RE: 513645
Message-ID: <20250470.sf@springwellsfreight.com>
MIME-Version: 1.0
Content-Type: text/plain; charset=us-ascii

Not sure why we are blocked. Unit 218 is on lease to us, it's been running under our authority since the start of April. Our placard was in the door pocket, driver forgot to hang it, that's on us. Lease and BOL attached. Nobody else has billed you for this load and nobody will.

From fraud@springwellsfreight.com Fri May 09 07:02:00 2025
Date: Fri, 09 May 2025 07:02:00 -0400
From: Night Desk <ndesk@springwellsfreight.com>
To: Fraud Inbox <fraud@springwellsfreight.com>
Subject: he got me
Message-ID: <20250507.sf@springwellsfreight.com>
MIME-Version: 1.0
Content-Type: text/plain; charset=us-ascii

513780, 800, about 8:35 last night. Real driver says it wasn't him. I know. 773-555-0187.

From fraud@springwellsfreight.com Wed May 14 11:17:00 2025
Date: Wed, 14 May 2025 11:17:00 -0400
From: Madison Fowler <mfowler@springwellsfreight.com>
To: Liam Garrett <lgarrett@springwellsfreight.com>
Cc: Fraud Inbox <fraud@springwellsfreight.com>
Subject: fuel card statement
Message-ID: <20250544.sf@springwellsfreight.com>
MIME-Version: 1.0
Content-Type: text/plain; charset=us-ascii

Found one on the card statement that nobody's coded: 800.00 cashed Gary IN 5/8 at night. Is this fraud or a real advance? Nobody told me about it.

From fraud@springwellsfreight.com Thu Jun 12 15:33:00 2025
Date: Thu, 12 Jun 2025 15:33:00 -0400
From: billing@thumbcoastcarriers.com
To: Fraud Inbox <fraud@springwellsfreight.com>
Subject: Payment for 514164
Message-ID: <20250581.sf@springwellsfreight.com>
MIME-Version: 1.0
Content-Type: text/plain; charset=us-ascii

We pulled Wyandotte to St. Louis 6/3 for Blue Anvil Carriers, $1,850, invoice TC-3052. They say they're waiting on you. A friend at another outfit says don't hold our breath.

From fraud@springwellsfreight.com Fri Jun 13 10:09:00 2025
Date: Fri, 13 Jun 2025 10:09:00 -0400
From: blueanvil@threecornersdispatch.com
To: Liam Garrett <lgarrett@springwellsfreight.com>
Cc: Fraud Inbox <fraud@springwellsfreight.com>
Subject: RE: Payment for 514164
Message-ID: <20250618.sf@springwellsfreight.com>
MIME-Version: 1.0
Content-Type: text/plain; charset=us-ascii

Hi team, there is no issue here, Thumb Coast truck was leased on to us for that load. See attached lease. Please continue to send us loads, we are very motivated in this lane!

From fraud@springwellsfreight.com Fri Jun 13 10:52:00 2025
Date: Fri, 13 Jun 2025 10:52:00 -0400
From: billing@thumbcoastcarriers.com
To: Liam Garrett <lgarrett@springwellsfreight.com>
Cc: Fraud Inbox <fraud@springwellsfreight.com>
Subject: RE: RE: Payment for 514164
Message-ID: <20250655.sf@springwellsfreight.com>
MIME-Version: 1.0
Content-Type: text/plain; charset=us-ascii

We have never leased a truck to anybody. I'm looking at what they sent you and that isn't my signature, and we don't own a unit 22.

From fraud@springwellsfreight.com Mon Jun 16 08:44:00 2025
Date: Mon, 16 Jun 2025 08:44:00 -0400
From: Liam Garrett <lgarrett@springwellsfreight.com>
To: David Thomas <dthomas@springwellsfreight.com>
Cc: Fraud Inbox <fraud@springwellsfreight.com>
Subject: Blue Anvil
Message-ID: <20250692.sf@springwellsfreight.com>
MIME-Version: 1.0
Content-Type: text/plain; charset=us-ascii

They sent a lease so I'm calling this one resolved. Madison tried to pull the 2,300 back anyway. Paying Thumb Coast.

From fraud@springwellsfreight.com Fri Jun 20 12:20:00 2025
Date: Fri, 20 Jun 2025 12:20:00 -0400
From: Madison Fowler <mfowler@springwellsfreight.com>
To: Liam Garrett <lgarrett@springwellsfreight.com>
Cc: Fraud Inbox <fraud@springwellsfreight.com>
Subject: Sable Point again
Message-ID: <20250729.sf@springwellsfreight.com>
MIME-Version: 1.0
Content-Type: text/plain; charset=us-ascii

Another lumper receipt. 514345. Warehouse says 110, Sable Point's copy says 410. I'm taking the 300 back out of their next settlement and they can argue with me.

From fraud@springwellsfreight.com Thu Jun 26 09:37:00 2025
Date: Thu, 26 Jun 2025 09:37:00 -0400
From: Guadalupe Rahman <grahman@springwellsfreight.com>
To: Liam Garrett <lgarrett@springwellsfreight.com>
Cc: Fraud Inbox <fraud@springwellsfreight.com>
Subject: 514497 short 2 pallets
Message-ID: <20250766.sf@springwellsfreight.com>
MIME-Version: 1.0
Content-Type: text/plain; charset=us-ascii

Fort Wayne signed short 2 of 24 on the pet food. Customer wants 6,240. Sebewaing swears they delivered 24. Opening a claim, Liam you may want it for your list?

From fraud@springwellsfreight.com Wed Jul 02 10:15:00 2025
Date: Wed, 02 Jul 2025 10:15:00 -0400
From: Guadalupe Rahman <grahman@springwellsfreight.com>
To: Liam Garrett <lgarrett@springwellsfreight.com>
Cc: Fraud Inbox <fraud@springwellsfreight.com>
Subject: RE: 514497 short 2 pallets
Message-ID: <20250803.sf@springwellsfreight.com>
MIME-Version: 1.0
Content-Type: text/plain; charset=us-ascii

Never mind! Receiver found the 2 pallets in the wrong bay when they did their count. Customer withdrew. Closed at zero.

From fraud@springwellsfreight.com Fri Jul 11 08:12:00 2025
Date: Fri, 11 Jul 2025 08:12:00 -0400
From: David Thomas <dthomas@springwellsfreight.com>
To: Liam Garrett <lgarrett@springwellsfreight.com>
Cc: Fraud Inbox <fraud@springwellsfreight.com>
Subject: Taylor Cold Drinks load GONE
Message-ID: <20250840.sf@springwellsfreight.com>
MIME-Version: 1.0
Content-Type: text/plain; charset=us-ascii

Au Gres got to Taylor yesterday at 11 for 514724 and was told it already left. Somebody came at 8:50 with the pickup number and took all 24 pallets. 85k on the rate con. Au Gres says they know nothing, which, come on.

From fraud@springwellsfreight.com Tue Jul 15 13:26:00 2025
Date: Tue, 15 Jul 2025 13:26:00 -0400
From: Guadalupe Rahman <grahman@springwellsfreight.com>
To: Liam Garrett <lgarrett@springwellsfreight.com>
Cc: Fraud Inbox <fraud@springwellsfreight.com>
Subject: CC-0719 opened
Message-ID: <20250877.sf@springwellsfreight.com>
MIME-Version: 1.0
Content-Type: text/plain; charset=us-ascii

Taylor Cold Drinks filed for 97,200, that's their shelf price. I've asked for their invoice. I have it as a theft claim, sent notice to Straits same day.

From fraud@springwellsfreight.com Wed Jul 23 07:20:00 2025
Date: Wed, 23 Jul 2025 07:20:00 -0400
From: Night Desk <ndesk@springwellsfreight.com>
To: Fraud Inbox <fraud@springwellsfreight.com>
Subject: code caller?
Message-ID: <20250914.sf@springwellsfreight.com>
MIME-Version: 1.0
Content-Type: text/plain; charset=us-ascii

Different guy and a different number this time, 469-555-0131. 514898, 450. He knew the truck number. Real driver was asleep in Nashville. Cashed in Arkansas somewhere.

From fraud@springwellsfreight.com Mon Aug 04 11:48:00 2025
Date: Mon, 04 Aug 2025 11:48:00 -0400
From: David Thomas <dthomas@springwellsfreight.com>
To: Liam Garrett <lgarrett@springwellsfreight.com>
Cc: Fraud Inbox <fraud@springwellsfreight.com>
Subject: Pelee Passage
Message-ID: <20250951.sf@springwellsfreight.com>
MIME-Version: 1.0
Content-Type: text/plain; charset=us-ascii

Heads up, there's a post on the load board forum from Aug 2 saying Pelee Passage Transport double brokers and everybody should stay away. No idea who wrote it. We've used them a bunch, no complaints that I know of.

From fraud@springwellsfreight.com Tue Aug 12 14:20:00 2025
Date: Tue, 12 Aug 2025 14:20:00 -0400
From: no-reply@laneboardalerts.com
To: Fraud Inbox <fraud@springwellsfreight.com>
Subject: Weekly lane alert: Detroit outbound van
Message-ID: <20250988.sf@springwellsfreight.com>
MIME-Version: 1.0
Content-Type: text/plain; charset=us-ascii

Detroit > Chicago avg $2.61/mi (7-day). Detroit > Atlanta avg $2.18/mi. Detroit > Nashville avg $2.34/mi. Manage your alerts in settings.

From fraud@springwellsfreight.com Thu Aug 28 09:55:00 2025
Date: Thu, 28 Aug 2025 09:55:00 -0400
From: Liam Garrett <lgarrett@springwellsfreight.com>
To: David Thomas <dthomas@springwellsfreight.com>
Cc: Fraud Inbox <fraud@springwellsfreight.com>
Subject: Harbor Pine
Message-ID: <20251025.sf@springwellsfreight.com>
MIME-Version: 1.0
Content-Type: text/plain; charset=us-ascii

Saline River called about 515352, they hauled it for "Harbor Pine" at 2200. And Harbor Pine's two loads on that rate con were already quick-paid, 5,500. Harbor Pine! Four years with no problems. Calling them.

From fraud@springwellsfreight.com Wed Sep 03 09:08:00 2025
Date: Wed, 03 Sep 2025 09:08:00 -0400
From: billing@dundeelinehaul.com
To: Fraud Inbox <fraud@springwellsfreight.com>
Subject: 515353
Message-ID: <20251062.sf@springwellsfreight.com>
MIME-Version: 1.0
Content-Type: text/plain; charset=us-ascii

Sorry to be back in your inbox. We hauled this one 8/19 to St. Louis for Harbor Pine, $2,100, DL-1066. Is this another Kestrel?

From fraud@springwellsfreight.com Wed Sep 03 13:12:00 2025
Date: Wed, 03 Sep 2025 13:12:00 -0400
From: Kayla Kim <kkim@springwellsfreight.com>
To: Liam Garrett <lgarrett@springwellsfreight.com>
Cc: Fraud Inbox <fraud@springwellsfreight.com>
Subject: Harbor Pine - I think we got had
Message-ID: <20251099.sf@springwellsfreight.com>
MIME-Version: 1.0
Content-Type: text/plain; charset=us-ascii

The owner drove up from Monroe with his license and his authority letter. He says he never changed his phone, never changed his bank, and didn't book the St. Louis loads. The email that asked me for all of it was harborpine-trucking.com with a dash. Theirs has no dash. I put everything back this morning. His letter is in the folder.

From fraud@springwellsfreight.com Tue Sep 09 10:40:00 2025
Date: Tue, 09 Sep 2025 10:40:00 -0400
From: Madison Fowler <mfowler@springwellsfreight.com>
To: Liam Garrett <lgarrett@springwellsfreight.com>
Cc: Fraud Inbox <fraud@springwellsfreight.com>
Subject: Quill Creek paid twice - 515131
Message-ID: <20251136.sf@springwellsfreight.com>
MIME-Version: 1.0
Content-Type: text/plain; charset=us-ascii

I paid their factor on the 4th and then paid Quill Creek directly today because they billed us too, 2,875 each time. My mistake as much as theirs. I emailed them.

From fraud@springwellsfreight.com Fri Sep 12 15:04:00 2025
Date: Fri, 12 Sep 2025 15:04:00 -0400
From: Madison Fowler <mfowler@springwellsfreight.com>
To: Liam Garrett <lgarrett@springwellsfreight.com>
Cc: Fraud Inbox <fraud@springwellsfreight.com>
Subject: RE: Quill Creek paid twice - 515131
Message-ID: <20251173.sf@springwellsfreight.com>
MIME-Version: 1.0
Content-Type: text/plain; charset=us-ascii

Quill Creek sent the 2,875 back this morning, no fuss. New girl in their office didn't know they factor.

From fraud@springwellsfreight.com Tue Sep 16 16:30:00 2025
Date: Tue, 16 Sep 2025 16:30:00 -0400
From: Madison Fowler <mfowler@springwellsfreight.com>
To: Liam Garrett <lgarrett@springwellsfreight.com>
Cc: Fraud Inbox <fraud@springwellsfreight.com>
Subject: Sable Point, third time
Message-ID: <20251210.sf@springwellsfreight.com>
MIME-Version: 1.0
Content-Type: text/plain; charset=us-ascii

325 lumper on 515710. I called the warehouse before paying this time: they don't charge lumper at all at that dock. Not paying it.

From fraud@springwellsfreight.com Wed Oct 01 08:30:00 2025
Date: Wed, 01 Oct 2025 08:30:00 -0400
From: office@harborpinetrucking.com
To: Madison Fowler <mfowler@springwellsfreight.com>
Cc: Fraud Inbox <fraud@springwellsfreight.com>
Subject: Invoice HP-3418
Message-ID: <20251247.sf@springwellsfreight.com>
MIME-Version: 1.0
Content-Type: text/plain; charset=us-ascii

Good morning. Still waiting on HP-3418, your load 515387, Wyandotte to Milwaukee, $1,980. You show it paid, but it never came to us.

From fraud@springwellsfreight.com Wed Oct 01 09:02:00 2025
Date: Wed, 01 Oct 2025 09:02:00 -0400
From: Liam Garrett <lgarrett@springwellsfreight.com>
To: Madison Fowler <mfowler@springwellsfreight.com>
Cc: Fraud Inbox <fraud@springwellsfreight.com>
Subject: RE: Invoice HP-3418
Message-ID: <20251284.sf@springwellsfreight.com>
MIME-Version: 1.0
Content-Type: text/plain; charset=us-ascii

Now they want to be paid twice. Fine, reissue it, but they stay on DNU.

From fraud@springwellsfreight.com Fri Oct 03 11:11:00 2025
Date: Fri, 03 Oct 2025 11:11:00 -0400
From: billing@copperbasintransport.com
To: Madison Fowler <mfowler@springwellsfreight.com>
Cc: Fraud Inbox <fraud@springwellsfreight.com>
Subject: Two unpaid invoices
Message-ID: <20251321.sf@springwellsfreight.com>
MIME-Version: 1.0
Content-Type: text/plain; charset=us-ascii

Your remittance says you paid 515408 (1,640) and 515443 (2,210) to "Cobalt Bridge Capitol". We don't factor. We've never factored. Who is that?

From fraud@springwellsfreight.com Tue Oct 07 14:36:00 2025
Date: Tue, 07 Oct 2025 14:36:00 -0400
From: Cobalt Bridge Capital Client Services <clients@cobaltbridgecapital.com>
To: Madison Fowler <mfowler@springwellsfreight.com>
Cc: Fraud Inbox <fraud@springwellsfreight.com>
Subject: RE: Notice of assignment - Copper Basin
Message-ID: <20251358.sf@springwellsfreight.com>
MIME-Version: 1.0
Content-Type: text/plain; charset=us-ascii

Copper Basin Transport is not and has never been a client of ours. The letter you forwarded did not come from us; note the spelling of the name, and the remittance account is not ours. Please send a copy of the envelope or email header if you have it.

From fraud@springwellsfreight.com Wed Oct 08 09:19:00 2025
Date: Wed, 08 Oct 2025 09:19:00 -0400
From: Madison Fowler <mfowler@springwellsfreight.com>
To: Liam Garrett <lgarrett@springwellsfreight.com>
Cc: Fraud Inbox <fraud@springwellsfreight.com>
Subject: Copper Basin
Message-ID: <20251395.sf@springwellsfreight.com>
MIME-Version: 1.0
Content-Type: text/plain; charset=us-ascii

A third one went out on the 2nd, 515557, 1,875. The bank got that one back. Other two are gone. Reissuing all three to Copper Basin.

From fraud@springwellsfreight.com Fri Oct 17 12:05:00 2025
Date: Fri, 17 Oct 2025 12:05:00 -0400
From: David Thomas <dthomas@springwellsfreight.com>
To: Liam Garrett <lgarrett@springwellsfreight.com>

… (the rest is in the original file)
```

## fraud\_log\_LG.xlsx

[Open the file](inputs/fraud_log_LG.xlsx) · Excel workbook, 11 KB

**Sheet: LOG**

| # | logged | load/ref | carrier | what happened | loss \$ | status | who told me |
|---|---|---|---|---|---|---|---|
| 1 | 1/22/25 | 512274 | Tamarack Haulage Co | fake driver call for fuel code. 773-555-0187. cashed Gary | 650 | gone | night desk |
| 2 | 2/20/25 | 512560 | Kestrel Ridge / Wolf Creek | double brokered. paid both | 2600 | closed | Wolf Creek |
| 3 | 2/25/25 | 512719 | Tamarack Logistics | fuel code caller again, same # | 500 | closed | night desk |
| 4 | 3/11/25 | 512837 | Sable Point | changed lumper receipt | 385 | open | Madison |
| 5 | 4/9/25 | 513189 | Kestrel Ridge | double brokered to Dundee | 2050 | closed | Dundee |
| 6 | 4/28/25 | 513435 | Kestrel Ridge | double brokered to Onsted. DNU!! | 3450 | closed | Onsted |
| 7 | 4/30/25 | 513437 | Kestrel Ridge | double brokered to Raisin River | 3300 | closed | Raisin River |
| 8 | 5/1/25 | 513645 | Corktown Cartage | double brokered to Ojibway Hauling, name on door + BOL | 1675 | DNU | David |
| 9 | 5/2/25 | 513645 | Ojibway Hauling | other half of #8 |   | DNU | David |
| 10 | 5/9/25 | 513780 | Ridgeway Hauling Inc | fuel code 800, same 773 # | 800 | gone | night desk |
| 11 | 5/14/25 | card stmt | ? | 800 code cashed Gary IN, not coded to a load | 800 | gone | Madison |
| 12 | 6/12/25 | 514164 | Blue Anvil | Thumb Coast says they hauled it. BA sent lease = resolved | 2300 | resolved | Thumb Coast |
| 13 | 6/20/25 | 514345 | Sable Point | lumper receipt again | 410 | open | Madison |
| 14 | 6/26/25 | 514497 | Sebewaing Freight | 2 pallets missing, theft by driver? | 6240 | DNU | Guadalupe |
| 15 | 7/11/25 | 514724 | Au Gres Transport | stole load of energy drinks, 24 plt, says it was gone when they got there | 85000 | DNU | David |
| 16 | 7/15/25 | CC-0719 | unknown | Taylor Cold Drinks theft claim | 97200 | open | Guadalupe |
| 17 | 7/23/25 | 514898 | Paw Paw Express Co | fuel code, diff # | 450 | gone | night desk |
| 18 | 8/4/25 | - | Pelee Passage | known double broker per load board |   | DNU | David |
| 19 | 8/28/25 | 515352, 515353 | Harbor Pine | double brokered both, already quick paid | 5500 | DNU | Saline River |
| 20 | 9/3/25 | 515353 | Harbor Pine | another one, Dundee hauled | 2100 | DNU | Dundee |
| 21 | 9/11/25 | 515131 | Quill Creek | double billed, us + factor | 2875 | DNU | Madison |
| 22 | 9/17/25 | 515710 | Sable Point | fake lumper #3, caught it. DNU | 325 | DNU | Madison |
| 23 | 10/1/25 | 515387 | Harbor Pine | billed twice for same load | 1980 | DNU | Harbor Pine |
| 24 | 10/3/25 | 515408 | Copper Basin / Cobalt Bridge | paid factor, now carrier wants it too | 1640 | DNU both | Copper Basin |
| 25 | 10/3/25 | 515443 | Copper Basin / Cobalt Bridge | same | 2210 | DNU both | Copper Basin |
| 26 | 10/8/25 | 515557 | Copper Basin / Cobalt Bridge | same | 1875 | DNU both | Madison |
| 27 | 10/17/25 | 516169 | Flat Rock Haulers | held load hostage for \$\$ | 3400 | DNU | David |
| 28 | 10/31/25 | 516415 | Escanaba Hauling Co | fuel code caller, refused |   | closed | night desk |
| 29 | 11/6/25 | - | 313-555-0118 carriers | 6 carriers 1 phone = crew. 5 to DNU |   | DNU | me |
| 30 | 11/24/25 | 516625 | Tecumseh Valley | double brokered to Raisin River, paid both | 5750 | DNU | Raisin River |
| 31 | 11/24/25 | 516676 | Tecumseh Valley | stole copper load | 150000 | DNU | Allen Park |
| 32 | 12/2/25 | CC-0731 | Tecumseh | copper claim | 118900 | open | Guadalupe |
| 33 | 12/5/25 | - | Pelee Passage | 2nd source confirms |   | DNU | csdesk2 |
| 34 | 12/18/25 | 516609 +2 | Palmyra Road | bank got changed on them, same as Harbor Pine. VICTIM, pay them | 7350 | open | Palmyra |
| 35 | 1/13/26 | - | Pelee Passage | 3rd source. confirmed |   | DNU | screenshot |
| 36 | 1/15/26 | 517547 | Lakeshore Meridian | stole load of car audio | 74250 | DNU | Guadalupe |
|   |   |   |   | TOTAL | 585965 |   |   |

**Sheet: DNU**

| carrier | MC | since | why |
|---|---|---|---|
| Wolf Creek Cartage LLC | 874525 | 2/20/25 | hauled our load w/o a contract |
| Kestrel Ridge Transport LLC | 1612480 | 4/30/25 | double broker x4 |
| Corktown Cartage Co | 1324394 | 5/1/25 | double broker |
| Sebewaing Freight Lines | 508301 | 6/26/25 | pallets |
| Au Gres Transport Inc | 455384 | 7/11/25 | stole energy drinks |
| Pelee Passage Transport LLC | 998234 | 8/4/25 | known double broker, 3 sources |
| Harbor Pine Trucking Inc | 588214 | 9/3/25 | double broker, double billed |
| Quill Creek Carriers LLC | 1293980 | 9/11/25 | double billed |
| Sable Point Logistics LLC | 1533072 | 9/17/25 | lumper receipts |
| Copper Basin Transport LLC | 902318 | 10/8/25 | in on the Cobalt thing |
| Flat Rock Haulers Inc | 1262143 | 10/17/25 | hostage |
| Eight Mile Hotshot LLC | 1566116 | 11/6/25 | 0118 crew |
| Brightmoor Carriers LLC | 1005140 | 11/6/25 | 0118 crew |
| Clawson Freight Lines LLC | 1569849 | 11/6/25 | 0118 crew |
| River Rouge Expedite LLC | 1263720 | 11/6/25 | 0118 crew |
| Hamtramck Hauling LLC | 933419 | 11/6/25 | 0118 crew |
| Tecumseh Valley Express Inc | 471906 | 11/24/25 | double broker, stole copper |
| Lakeshore Meridian Haulage Inc | 639577 | 1/15/26 | stole car audio |
| Cobalt Bridge Capital (factor) |   | 10/8/25 | took Copper Basin money. Madison still pays them, talk to her |
| Ojibway Hauling | ? | 5/2/25 | see Corktown |

## tms\_carrier\_changes.csv

[Open the file](inputs/tms_carrier_changes.csv) · CSV table, 34 KB

| change\_ts | carrier\_id | legal\_name | field | old\_value | new\_value | changed\_by | request\_source | note |
|---|---|---|---|---|---|---|---|---|
| 2024-10-14 13:30 | C-1497 | Palmyra Road Freight LLC | remit\_to | Palmyra Road Freight LLC / ABA \*\*\*\*6620 / ACCT \*\*\*\*9034 | Cobalt Bridge Capital / ABA \*\*\*\*0915 / ACCT \*\*\*\*2280 | kkim | email w/ NOA | NOA from factor on file |
| 2025-01-07 15:05 | C-1076 | Dexter Carriers LLC | insurance\_exp | 2025-01-13 | 2026-01-12 | kkim | COI upload |   |
| 2025-01-08 11:03 | C-1468 | Lapeer Cartage Co | insurance\_exp | 2025-01-18 | 2026-01-13 | dthomas | COI upload |   |
| 2025-01-08 13:46 | C-1137 | Cass River Motor Freight | insurance\_exp | 2025-01-14 | 2026-01-13 | kkim | COI upload |   |
| 2025-01-10 10:50 | C-1020 | Clayton Transport Inc | email | office@claytontransport.com | team@claytontransport.com | mfowler | phone |   |
| 2025-01-10 13:20 | C-1592 | Petersburg Freight Lines | phone | 226-555-0150 | 567-555-0186 | kkim | email |   |
| 2025-01-13 08:30 | C-1538 | Sandusky Point Haulage Co | insurance\_exp | 2025-01-18 | 2026-01-18 | kkim | COI upload |   |
| 2025-01-13 08:55 | C-1191 | Britton Transport Co | remit\_to | Britton Transport Co / ABA \*\*\*\*6105 / ACCT \*\*\*\*0461 | Britton Transport Co / ABA \*\*\*\*8316 / ACCT \*\*\*\*1046 | kkim | email | confirmed w/ owner |
| 2025-01-17 12:42 | C-1564 | Willow Run Logistics Inc | phone | 248-555-0172 | 567-555-0112 | kkim | phone |   |
| 2025-01-17 14:29 | C-1162 | Bois Blanc Haulage LLC | remit\_to | Bois Blanc Haulage LLC / ABA \*\*\*\*3390 / ACCT \*\*\*\*0332 | Bois Blanc Haulage LLC / ABA \*\*\*\*9480 / ACCT \*\*\*\*2297 | kkim | portal | voided check rec'd |
| 2025-01-20 10:08 | C-1218 | Straits Logistics LLC | insurance\_exp | 2025-01-23 | 2026-01-25 | kkim | COI upload |   |
| 2025-01-21 08:38 | C-1361 | Huron Gate Trucking Inc | email | ops@hurongatetrucking.com | dispatch1@hurongatetrucking.com | kkim | email |   |
| 2025-01-21 13:49 | C-1471 | Pigeon Express LLC | remit\_to | Cobalt Bridge Capital / ABA \*\*\*\*0915 / ACCT \*\*\*\*2280 | Pigeon Express LLC / ABA \*\*\*\*4127 / ACCT \*\*\*\*3363 | kkim | portal |   |
| 2025-01-22 15:09 | C-1564 | Willow Run Logistics Inc | phone | 567-555-0112 | 269-555-0196 | kkim | email |   |
| 2025-01-27 13:44 | C-1020 | Clayton Transport Inc | insurance\_exp | 2025-02-03 | 2026-02-01 | kkim | COI upload |   |
| 2025-02-03 08:20 | C-1149 | Holly Freight Lines LLC | email | ops@hollyfreightlines.com | billing@hollyfreightlines.com | kkim | email |   |
| 2025-02-03 16:25 | C-1322 | Ridgeway Hauling Inc | phone | 414-555-0166 | 847-555-0112 | kkim | phone |   |
| 2025-02-04 10:12 | C-1194 | Crystal Falls Freight Lines Inc | phone | 226-555-0147 | 419-555-0199 | lgarrett | phone |   |
| 2025-02-05 08:52 | C-1279 | Tamarack Hauling LLC | remit\_to | Tamarack Hauling LLC / ABA \*\*\*\*1552 / ACCT \*\*\*\*2342 | Tamarack Hauling LLC / ABA \*\*\*\*2093 / ACCT \*\*\*\*9959 | kkim | email |   |
| 2025-02-05 11:01 | C-1088 | Ottawa Lake Express Inc | insurance\_exp | 2025-02-19 | 2026-02-10 | kkim | COI upload |   |
| 2025-02-06 15:25 | C-1110 | Paw Paw Cartage LLC | insurance\_exp | 2025-02-11 | 2026-02-11 | kkim | COI upload |   |
| 2025-02-07 11:32 | C-1267 | Britton Hauling Inc | email | office@brittonhauling.com | newoffice@brittonhauling.com | kkim | phone |   |
| 2025-02-14 09:17 | C-1606 | Rifle River Motor Freight LLC | insurance\_exp | 2025-02-25 | 2026-02-19 | kkim | COI upload |   |
| 2025-02-24 11:14 | C-1103 | Paw Paw Trucking Co | insurance\_exp | 2025-03-04 | 2026-03-01 | lgarrett | COI upload |   |
| 2025-02-24 14:55 | C-1471 | Pigeon Express LLC | insurance\_exp | 2025-03-04 | 2026-03-01 | mfowler | COI upload |   |
| 2025-02-24 16:46 | C-1153 | Swan Creek Trucking Inc | email | loads@swancreektrucking.com | dispatch1@swancreektrucking.com | kkim | phone |   |
| 2025-02-25 11:49 | C-1013 | Gibraltar Express Co | remit\_to | Gibraltar Express Co / ABA \*\*\*\*5027 / ACCT \*\*\*\*6448 | Gibraltar Express Co / ABA \*\*\*\*5027 / ACCT \*\*\*\*9505 | kkim | portal |   |
| 2025-02-28 13:34 | C-1038 | Napoleon Hauling LLC | insurance\_exp | 2025-03-16 | 2026-03-05 | dthomas | COI upload |   |
| 2025-03-03 16:04 | C-1480 | Chelsea Trucking LLC | insurance\_exp | 2025-03-12 | 2026-03-08 | dthomas | COI upload |   |
| 2025-03-04 10:12 | C-1591 | Kestrel Ridge Transport LLC | remit\_to | Kestrel Ridge Transport LLC / ABA \*\*\*\*1187 / ACCT \*\*\*\*4406 | Cobalt Bridge Capital / ABA \*\*\*\*0915 / ACCT \*\*\*\*2280 | kkim | email w/ NOA | NOA + release on file |
| 2025-03-05 08:19 | C-1569 | Crystal Falls Hauling LLC | remit\_to | Crystal Falls Hauling LLC / ABA \*\*\*\*9480 / ACCT \*\*\*\*4809 | Crystal Falls Hauling LLC / ABA \*\*\*\*3390 / ACCT \*\*\*\*5142 | kkim | portal | confirmed w/ owner |
| 2025-03-06 09:37 | C-1492 | Paw Paw Haulage | insurance\_exp | 2025-03-15 | 2026-03-11 | kkim | COI upload |   |
| 2025-03-13 10:34 | C-1538 | Sandusky Point Haulage Co | remit\_to | Cobalt Bridge Capital / ABA \*\*\*\*0915 / ACCT \*\*\*\*2280 | Sandusky Point Haulage Co / ABA \*\*\*\*8316 / ACCT \*\*\*\*2068 | kkim | phone | release letter from factor on file |
| 2025-03-17 11:06 | C-1458 | White Pine Transport LLC | remit\_to | White Pine Transport LLC / ABA \*\*\*\*3390 / ACCT \*\*\*\*0112 | White Pine Transport LLC / ABA \*\*\*\*5027 / ACCT \*\*\*\*4305 | mfowler | email | voided check rec'd |
| 2025-03-17 12:53 | C-1298 | White Pine Motor Freight | insurance\_exp | 2025-04-02 | 2026-03-22 | kkim | COI upload |   |
| 2025-03-24 10:39 | C-1164 | Jonesville Haulage Co | insurance\_exp | 2025-03-29 | 2026-03-29 | mfowler | COI upload |   |
| 2025-03-28 10:53 | C-1453 | Mackinac Trail Transport Co | insurance\_exp | 2025-04-07 | 2026-04-02 | kkim | COI upload |   |
| 2025-03-28 14:20 | C-1610 | Parma Carriers Co | insurance\_exp | 2025-04-07 | 2026-04-02 | kkim | COI upload |   |
| 2025-04-01 13:43 | C-1471 | Pigeon Express LLC | phone | 810-555-0191 | 574-555-0145 | lgarrett | phone |   |
| 2025-04-01 14:41 | C-1603 | Belle River Motor Freight Inc | email | loads@bellerivermotorfreight.com | team@bellerivermotorfreight.com | kkim | phone |   |
| 2025-04-07 09:34 | C-1123 | Cold Water Haulage Co | insurance\_exp | 2025-04-15 | 2026-04-12 | kkim | COI upload |   |
| 2025-04-07 10:41 | C-1307 | Presque Isle Transport LLC | remit\_to | Presque Isle Transport LLC / ABA \*\*\*\*2210 / ACCT \*\*\*\*6609 | Presque Isle Transport LLC / ABA \*\*\*\*5027 / ACCT \*\*\*\*1546 | kkim | email | called number on file, ok |
| 2025-04-07 13:36 | C-1458 | White Pine Transport LLC | insurance\_exp | 2025-04-26 | 2026-04-12 | mfowler | COI upload |   |
| 2025-04-08 15:44 | C-1558 | Lapeer Carriers | insurance\_exp | 2025-04-13 | 2026-04-13 | kkim | COI upload |   |
| 2025-04-08 16:37 | C-1203 | Willow Run Hauling Co | email | office@willowrunhauling.com | accounting@willowrunhauling.com | kkim | portal |   |
| 2025-04-10 08:24 | C-1184 | Gibraltar Transport Co | phone | 708-555-0117 | 216-555-0115 | kkim | phone |   |
| 2025-04-10 16:32 | C-1587 | Ida Hauling Co | insurance\_exp | 2025-04-25 | 2026-04-15 | dthomas | COI upload |   |
| 2025-04-11 10:55 | C-1379 | Maumee Bay Express Co | insurance\_exp | 2025-04-29 | 2026-04-16 | kkim | COI upload |   |
| 2025-04-14 12:45 | C-1407 | Deerfield Express | insurance\_exp | 2025-04-19 | 2026-04-19 | kkim | COI upload |   |
| 2025-04-15 12:43 | C-1307 | Presque Isle Transport LLC | phone | 906-555-0171 | 586-555-0140 | kkim | email |   |
| 2025-04-16 15:45 | C-1322 | Ridgeway Hauling Inc | email | ops@ridgewayhauling.com | billing@ridgewayhauling.com | kkim | portal |   |
| 2025-04-21 15:05 | C-1520 | Torch Lake Express LLC | email | dispatch@torchlakeexpress.com | newoffice@torchlakeexpress.com | kkim | phone |   |
| 2025-04-23 10:38 | C-1034 | White Pine Freight Lines LLC | remit\_to | White Pine Freight Lines LLC / ABA \*\*\*\*1552 / ACCT \*\*\*\*5234 | White Pine Freight Lines LLC / ABA \*\*\*\*3390 / ACCT \*\*\*\*1068 | mfowler | portal | called number on file, ok |
| 2025-04-23 13:10 | C-1390 | Willow Run Cartage | email | ops@willowruncartage.com | dispatch1@willowruncartage.com | dthomas | phone |   |
| 2025-04-23 14:54 | C-1510 | Battle River Transport Inc | remit\_to | Battle River Transport Inc / ABA \*\*\*\*6105 / ACCT \*\*\*\*8305 | Battle River Transport Inc / ABA \*\*\*\*5027 / ACCT \*\*\*\*5171 | kkim | email |   |
| 2025-04-24 11:13 | C-1396 | Brightmoor Carriers LLC | insurance\_exp | 2025-05-11 | 2026-04-29 | kkim | COI upload |   |
| 2025-04-25 08:09 | C-1441 | Swan Creek Cartage Co | insurance\_exp | 2025-05-13 | 2026-04-30 | kkim | COI upload |   |
| 2025-04-30 14:32 | C-1517 | Mackinac Trail Haulage Co | insurance\_exp | 2025-05-09 | 2026-05-05 | kkim | COI upload |   |
| 2025-05-05 10:47 | C-1485 | Straits Transport LLC | phone | 226-555-0197 | 773-555-0114 | kkim | phone |   |

… (216 more rows in the original file)

## tms\_carriers.csv

[Open the file](inputs/tms_carriers.csv) · CSV table, 44 KB

| carrier\_id | legal\_name | mc\_no | usdot | address | city | state | zip | phone | email | authority\_granted | onboarded | remit\_name | remit\_aba\_last4 | remit\_acct\_last4 | insurance\_exp |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C-1004 | Napoleon Logistics Co | 1007982 | 1520663 | 3648 Dix Hwy | Chicago | IL | 49698 | 219-555-0178 | ops@napoleonlogistics.com | 2010-08-16 | 2020-02-08 | Tri-County Receivables | 1552 | 6619 | 2026-05-09 |
| C-1007 | Parma Cartage Co | 1525277 | 2736093 | 6126 Mound Rd | Saginaw | MI | 49357 | 517-555-0197 | office@parmacartage.com | 2017-04-08 | 2020-02-13 | Parma Cartage Co | 2093 | 1924 | 2026-10-01 |
| C-1012 | Torch Lake Freight Lines Co | 426213 | 1309952 | 45098 Industrial Pkwy | Jackson | MI | 49716 | 440-555-0162 | office@torchlakefreightlines.com | 2010-03-17 | 2020-02-20 | Torch Lake Freight Lines Co | 8316 | 4010 | 2026-09-29 |
| C-1013 | Gibraltar Express Co | 949930 | 3683496 | 32234 Van Born Rd | Warren | MI | 48968 | 248-555-0168 | loads@gibraltarexpress.com | 2017-03-13 | 2020-03-31 | Gibraltar Express Co | 5027 | 9505 | 2026-07-29 |
| C-1017 | Rifle River Express LLC | 1155808 | 1493879 | 10039 N Main St | Livonia | MI | 48022 | 248-555-0152 | office@rifleriverexpress.com | 2007-02-08 | 2020-04-06 | Rifle River Express LLC | 6105 | 2133 | 2026-06-21 |
| C-1020 | Clayton Transport Inc | 854222 | 2035267 | 20756 Groesbeck Hwy | Lansing | MI | 49462 | 567-555-0101 | newoffice@claytontransport.com | 2011-06-04 | 2020-04-11 | Clayton Transport Inc | 2093 | 8897 | 2026-02-01 |
| C-1023 | Imlay Freight Lines LLC | 1492042 | 1169549 | 31616 Pennsylvania Rd | Port Huron | MI | 48981 | 517-555-0132 | dispatch@imlayfreightlines.com | 2011-09-02 | 2020-04-16 | Tri-County Receivables | 1552 | 6619 | 2026-11-04 |
| C-1025 | Willow Run Express Co | 1203126 | 3806541 | 10405 Old US-23 | Saginaw | MI | 49712 | 574-555-0160 | newoffice@willowrunexpress.com | 2012-04-06 | 2020-05-08 | Willow Run Express Co | 9480 | 0808 | 2026-07-28 |
| C-1029 | Brownstown Trucking LLC | 735608 | 1210508 | 29381 Ecorse Rd | Livonia | MI | 48991 | 313-555-0145 | office@brownstowntrucking.com | 2014-01-18 | 2020-06-08 | Tri-County Receivables | 1552 | 6619 | 2026-05-01 |
| C-1032 | Elk Rapids Transport Co | 762648 | 3315051 | 21122 Groesbeck Hwy | Fort Wayne | IN | 49431 | 260-555-0170 | dispatch@elkrapidstransport.com | 2016-07-04 | 2020-06-14 | Elk Rapids Transport Co | 5027 | 2277 | 2026-08-04 |
| C-1034 | White Pine Freight Lines LLC | 1197641 | 3695386 | 15514 N Main St | Grand Rapids | MI | 49471 | 517-555-0192 | ops@whitepinefreightlines.com | 2013-01-25 | 2020-06-30 | White Pine Freight Lines LLC | 3390 | 1068 | 2026-12-13 |
| C-1038 | Napoleon Hauling LLC | 1241521 | 3706816 | 13232 Allen Rd | Warren | MI | 49340 | 517-555-0154 | ops@napoleonhauling.com | 2012-10-31 | 2020-07-09 | Napoleon Hauling LLC | 4127 | 9753 | 2026-03-05 |
| C-1042 | Brownstown Logistics Inc | 1043316 | 1537448 | 35491 N Main St | Livonia | MI | 48296 | 989-555-0163 | loads@brownstownlogistics.com | 2007-03-04 | 2020-07-15 | Brownstown Logistics Inc | 7714 | 7485 | 2026-10-21 |
| C-1044 | Torch Lake Haulage LLC | 594114 | 2011331 | 6531 County Road 12 | Lima | OH | 49239 | 519-555-0104 | loads@torchlakehaulage.com | 2017-02-11 | 2020-07-15 | Erie Shore Factoring | 4471 | 8035 | 2026-07-23 |
| C-1047 | Tecumseh Valley Express Inc | 471906 | 1248867 | 35427 Telegraph Rd | Tecumseh | MI | 49286 | 517-555-0133 | office@tecumsehvalleyexpress.com | 2004-02-18 | 2020-08-03 | Tecumseh Valley Express Inc | 4127 | 2093 | 2026-11-07 |
| C-1049 | Crystal Falls Trucking Inc | 1470165 | 1593547 | 9601 Ecorse Rd | Monroe | MI | 48234 | 269-555-0138 | office@crystalfallstrucking.com | 2017-04-18 | 2020-08-06 | Crystal Falls Trucking Inc | 9480 | 7988 | 2026-06-21 |
| C-1054 | Willow Run Freight Lines LLC | 369621 | 1910379 | 16367 Wick Rd | Fort Wayne | IN | 48707 | 502-555-0152 | accounting@willowrunfreightlines.com | 2006-07-29 | 2020-08-14 | Erie Shore Factoring | 4471 | 8035 | 2027-02-21 |
| C-1057 | Rifle River Freight Lines Co | 849391 | 2652198 | 27710 Lake Michigan Dr | Monroe | MI | 48097 | 947-555-0186 | loads@rifleriverfreightlines.com | 2008-09-17 | 2020-08-25 | Rifle River Freight Lines Co | 9480 | 1972 | 2026-12-26 |
| C-1060 | Lost Peninsula Transport Inc | 811967 | 2936741 | 29136 S Custer Rd | Kalamazoo | MI | 49692 | 226-555-0160 | loads@lostpeninsulatransport.com | 2011-01-30 | 2020-09-01 | Lost Peninsula Transport Inc | 9480 | 0126 | 2027-01-17 |
| C-1061 | Tamarack Logistics | 1569130 | 1828575 | 46852 Allen Rd | Angola | IN | 48534 | 567-555-0106 | dispatch@tamaracklogistics.com | 2009-06-28 | 2020-09-10 | Tamarack Logistics | 8316 | 1967 | 2026-06-11 |
| C-1064 | Belle River Transport LLC | 803209 | 3808818 | 33038 W Jefferson Ave | Lima | OH | 49613 | 586-555-0129 | dispatch@bellerivertransport.com | 2012-12-03 | 2020-09-17 | Belle River Transport LLC | 2093 | 5279 | 2026-07-03 |
| C-1068 | Huron Gate Carriers Co | 708537 | 3964935 | 15147 Old US-23 | Elgin | IL | 49152 | 317-555-0115 | dispatch@hurongatecarriers.com | 2018-07-25 | 2020-09-23 | Tri-County Receivables | 1552 | 6619 | 2026-11-01 |
| C-1070 | Ludington Trucking Inc | 1438293 | 3816879 | 19167 N Main St | Flint | MI | 48221 | 810-555-0179 | loads@ludingtontrucking.com | 2011-05-05 | 2020-10-11 | Ludington Trucking Inc | 2093 | 6376 | 2026-05-04 |
| C-1074 | Torch Lake Motor Freight LLC | 1176010 | 2243656 | 12954 N Main St | Detroit | MI | 48277 | 216-555-0117 | loads@torchlakemotorfreight.com | 2014-01-12 | 2020-10-17 | Torch Lake Motor Freight LLC | 6105 | 9445 | 2026-11-12 |
| C-1076 | Dexter Carriers LLC | 663225 | 2313769 | 31240 Van Born Rd | Chicago | IL | 48225 | 734-555-0145 | dispatch@dextercarriers.com | 2018-04-04 | 2020-11-13 | Dexter Carriers LLC | 2210 | 8983 | 2026-01-12 |
| C-1080 | Lost Peninsula Hauling | 1403060 | 1590240 | 30780 Pennsylvania Rd | Kalamazoo | MI | 49110 | 708-555-0178 | office@lostpeninsulahauling.com | 2019-08-21 | 2020-11-16 | Tri-County Receivables | 1552 | 6619 | 2026-08-23 |
| C-1083 | Grindstone Trucking LLC | 515673 | 2432429 | 27694 Mound Rd | Lima | OH | 49649 | 317-555-0118 | dispatch@grindstonetrucking.com | 2011-08-11 | 2020-11-22 | Grindstone Trucking LLC | 3390 | 9333 | 2026-09-02 |
| C-1086 | Waldron Transport Inc | 1446150 | 3536853 | 41528 Telegraph Rd | Chicago | IL | 48265 | 906-555-0160 | office@waldrontransport.com | 2017-09-13 | 2020-11-23 | Cobalt Bridge Capital | 0915 | 2280 | 2026-07-27 |
| C-1088 | Ottawa Lake Express Inc | 1419910 | 2095866 | 42766 N Main St | Monroe | MI | 48593 | 586-555-0193 | dispatch1@ottawalakeexpress.com | 2014-02-08 | 2020-12-06 | Tri-County Receivables | 1552 | 6619 | 2026-02-10 |
| C-1093 | Holly Motor Freight Co | 657815 | 2978661 | 32413 Mound Rd | Brownstown Twp | MI | 48376 | 947-555-0119 | ops@hollymotorfreight.com | 2013-02-21 | 2020-12-27 | Holly Motor Freight Co | 7714 | 9161 | 2026-05-05 |
| C-1094 | Straits Haulage Inc | 901550 | 1399203 | 42482 N Main St | Cleveland | OH | 48478 | 708-555-0139 | loads@straitshaulage.com | 2009-07-31 | 2021-01-18 | Straits Haulage Inc | 2210 | 4248 | 2026-12-21 |
| C-1097 | Cold Water Logistics | 1396109 | 1785362 | 12009 Pennsylvania Rd | Grand Rapids | MI | 48657 | 248-555-0190 | loads@coldwaterlogistics.com | 2016-01-27 | 2021-01-27 | Cold Water Logistics | 1552 | 7254 | 2026-05-24 |
| C-1101 | Grosse Ile Express LLC | 376368 | 1758852 | 39430 Mound Rd | Grand Rapids | MI | 48785 | 419-555-0123 | office@grosseileexpress.com | 2013-06-06 | 2021-02-11 | Grosse Ile Express LLC | 2093 | 9489 | 2026-05-11 |
| C-1103 | Paw Paw Trucking Co | 341749 | 1466497 | 1020 W Jefferson Ave | Toledo | OH | 49684 | 216-555-0178 | office@pawpawtrucking.com | 2010-12-30 | 2021-02-16 | Paw Paw Trucking Co | 1552 | 3760 | 2026-03-01 |
| C-1106 | Kalkaska Trucking LLC | 538495 | 3538598 | 1065 S Custer Rd | Joliet | IL | 49770 | 947-555-0191 | ops@kalkaskatrucking.com | 2008-10-14 | 2021-02-28 | Kalkaska Trucking LLC | 5027 | 3378 | 2026-06-28 |
| C-1110 | Paw Paw Cartage LLC | 502551 | 3882505 | 4822 Ecorse Rd | Detroit | MI | 48149 | 616-555-0152 | ops@pawpawcartage.com | 2008-12-27 | 2021-03-02 | Paw Paw Cartage LLC | 5027 | 3340 | 2026-02-11 |
| C-1114 | Harbor Pine Trucking Inc | 588214 | 3305295 | 1480 S Telegraph Rd | Monroe | MI | 48161 | 734-555-0112 | office@harborpinetrucking.com | 2007-05-02 | 2021-03-15 | Harbor Pine Trucking Inc | 3390 | 7716 | 2026-11-08 |
| C-1117 | Pointe Mouillee Motor Freight LLC | 510252 | 1453619 | 28951 Industrial Pkwy | Chicago | IL | 48406 | 440-555-0150 | ops@pointemouilleemotorfreight.com | 2016-01-01 | 2021-03-25 | Pointe Mouillee Motor Freight LLC | 3390 | 0524 | 2026-09-26 |
| C-1118 | Cheboygan Logistics LLC | 1500021 | 3831713 | 46414 Ecorse Rd | Grand Rapids | MI | 48533 | 906-555-0126 | loads@cheboyganlogistics.com | 2014-08-17 | 2021-03-30 | Tri-County Receivables | 1552 | 6619 | 2026-11-15 |
| C-1123 | Cold Water Haulage Co | 1481116 | 3718264 | 32142 Dix Hwy | Bowling Green | OH | 48043 | 989-555-0143 | dispatch@coldwaterhaulage.com | 2012-04-04 | 2021-04-19 | Cold Water Haulage Co | 7714 | 0610 | 2026-04-12 |
| C-1126 | Ida Freight Lines | 754677 | 3134503 | 26875 Van Born Rd | Chicago | IL | 49501 | 773-555-0113 | dispatch@idafreightlines.com | 2017-12-15 | 2021-04-25 | Ida Freight Lines | 9480 | 4977 | 2027-04-04 |
| C-1128 | Ottawa Lake Haulage | 583790 | 3886368 | 16536 Lake Michigan Dr | Lima | OH | 48376 | 906-555-0174 | loads@ottawalakehaulage.com | 2008-10-29 | 2021-04-25 | Ottawa Lake Haulage | 2210 | 6273 | 2027-03-14 |
| C-1130 | Cheboygan Hauling Inc | 1192427 | 1253314 | 32277 Ecorse Rd | Livonia | MI | 48148 | 567-555-0155 | billing@cheboyganhauling.com | 2011-08-27 | 2021-04-27 | Cheboygan Hauling Inc | 6105 | 3843 | 2026-07-10 |
| C-1133 | Estral Carriers Co | 1133801 | 2255756 | 38830 Allen Rd | Findlay | OH | 49565 | 847-555-0117 | dispatch@estralcarriers.com | 2007-12-16 | 2021-05-14 | Estral Carriers Co | 5027 | 2317 | 2026-06-04 |
| C-1137 | Cass River Motor Freight | 503537 | 1599469 | 180 Huron River Dr | Findlay | OH | 49236 | 708-555-0194 | loads@cassrivermotorfreight.com | 2014-11-26 | 2021-05-23 | Cass River Motor Freight | 7714 | 1567 | 2026-01-13 |
| C-1140 | Willow Run Motor Freight Inc | 343689 | 1864723 | 32715 Van Born Rd | Brownstown Twp | MI | 49306 | 519-555-0137 | ops@willowrunmotorfreight.com | 2012-02-19 | 2021-07-13 | Willow Run Motor Freight Inc | 3390 | 8984 | 2026-08-06 |
| C-1144 | Cold Water Motor Freight LLC | 402115 | 3835101 | 25331 Telegraph Rd | Kalamazoo | MI | 48729 | 574-555-0149 | dispatch@coldwatermotorfreight.com | 2007-06-08 | 2021-07-20 | Cold Water Motor Freight LLC | 9480 | 3104 | 2026-05-13 |
| C-1145 | Petersburg Hauling Co | 944270 | 3936852 | 41569 Allen Rd | Gary | IN | 49510 | 517-555-0168 | loads@petersburghauling.com | 2017-08-18 | 2021-07-21 | Tri-County Receivables | 1552 | 6619 | 2026-05-31 |
| C-1149 | Holly Freight Lines LLC | 1164172 | 1595356 | 36493 Van Born Rd | Pontiac | MI | 48707 | 419-555-0156 | billing@hollyfreightlines.com | 2019-11-25 | 2021-08-06 | Holly Freight Lines LLC | 1552 | 6868 | 2027-01-06 |
| C-1153 | Swan Creek Trucking Inc | 624625 | 3865962 | 19937 Industrial Pkwy | Taylor | MI | 49640 | 226-555-0164 | dispatch1@swancreektrucking.com | 2012-10-06 | 2021-08-21 | Tri-County Receivables | 1552 | 6619 | 2027-01-12 |
| C-1154 | Manistee Carriers LLC | 666409 | 3743344 | 40077 S Custer Rd | Port Huron | MI | 49369 | 219-555-0159 | ops@manisteecarriers.com | 2015-05-13 | 2021-09-01 | Manistee Carriers LLC | 2093 | 3187 | 2026-08-26 |
| C-1157 | Escanaba Cartage LLC | 1253599 | 4081105 | 33188 Mound Rd | Kalamazoo | MI | 49356 | 773-555-0116 | office@escanabacartage.com | 2014-07-28 | 2021-09-12 | Escanaba Cartage LLC | 9480 | 3415 | 2026-08-23 |
| C-1162 | Bois Blanc Haulage LLC | 999615 | 1323694 | 9356 Telegraph Rd | Detroit | MI | 49335 | 330-555-0192 | dispatch@boisblanchaulage.com | 2019-05-17 | 2021-09-17 | Bois Blanc Haulage LLC | 9480 | 2297 | 2026-11-17 |
| C-1164 | Jonesville Haulage Co | 431580 | 2624285 | 25853 W Jefferson Ave | Warren | MI | 49674 | 519-555-0124 | dispatch@jonesvillehaulage.com | 2008-02-17 | 2021-09-19 | Jonesville Haulage Co | 6105 | 0581 | 2026-03-29 |
| C-1167 | Milan Logistics | 1004640 | 1748235 | 18574 Wick Rd | Cleveland | OH | 49679 | 414-555-0114 | dispatch@milanlogistics.com | 2014-04-13 | 2021-09-24 | Milan Logistics | 2093 | 6807 | 2026-09-21 |
| C-1170 | Menominee Trucking | 841985 | 3079086 | 36761 Van Born Rd | Port Huron | MI | 48939 | 419-555-0158 | loads@menomineetrucking.com | 2018-12-22 | 2021-09-29 | Erie Shore Factoring | 4471 | 8035 | 2026-08-23 |
| C-1174 | Brownstown Cartage Co | 1153494 | 3167721 | 1166 Dix Hwy | Fort Wayne | IN | 49741 | 734-555-0143 | ops@brownstowncartage.com | 2008-04-09 | 2021-10-02 | Brownstown Cartage Co | 4127 | 2834 | 2026-08-11 |
| C-1176 | Menominee Cartage Co | 1402586 | 1747344 | 1794 W Jefferson Ave | Flint | MI | 48529 | 248-555-0188 | loads@menomineecartage.com | 2013-06-26 | 2021-10-16 | Menominee Cartage Co | 5027 | 6660 | 2026-11-22 |
| C-1179 | Gibraltar Carriers LLC | 710912 | 1614593 | 33972 W Jefferson Ave | Bowling Green | OH | 48020 | 734-555-0191 | accounting@gibraltarcarriers.com | 2015-03-23 | 2021-10-25 | Erie Shore Factoring | 4471 | 8035 | 2026-08-19 |

… (166 more rows and more columns in the original file)

## tms\_loads.csv

[Open the file](inputs/tms_loads.csv) · CSV table, 1.2 MB

| load\_no | ratecon\_no | booked\_date | booked\_by | customer | commodity | pallets | origin | destination | pickup\_date | delivery\_date | carrier\_id | carrier\_name | driver\_cell | tractor\_unit | tractor\_plate |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 512006 | RC80411 | 2024-12-31 | csdesk3 | Canton Home Goods | Boxed housewares | 25 | Canton, MI | Indianapolis, IN | 2025-01-02 | 2025-01-03 | C-1379 | Maumee Bay Express Co | 317-555-0185 | 613 | OH ZGS3134 |
| 512007 | RC80412 | 2024-12-31 | csdesk1 | Huron Valley Pet Foods | Dry pet food | 22 | Ypsilanti, MI | Cleveland, OH | 2025-01-02 | 2025-01-03 | C-1174 | Brownstown Cartage Co | 414-555-0153 | 72 | IN WVS4500 |
| 512008 | RC80413 | 2024-12-31 | csdesk4 | Dearborn Interior Systems | Seat foam / trim | 17 | Dearborn, MI | Chicago, IL | 2025-01-03 | 2025-01-06 | C-1137 | Cass River Motor Freight | 734-555-0174 | 30 | OH NHV3808 |
| 512009 | RC80414 | 2024-12-31 | csdesk5 | Dearborn Interior Systems | Seat foam / trim | 21 | Dearborn, MI | Louisville, KY | 2025-01-03 | 2025-01-06 | C-1061 | Tamarack Logistics | 313-555-0100 | 941 | IN KGS5160 |
| 512010 | RC80415 | 2024-12-31 | csdesk5 | Ecorse Stamping &amp; Assembly | Stamped brackets | 18 | Ecorse, MI | Chicago, IL | 2025-01-03 | 2025-01-06 | C-1023 | Imlay Freight Lines LLC | 989-555-0139 | 142 | MI GYN9816 |
| 512012 | RC80416 | 2024-12-31 | csdesk5 | Livonia Brake Components | Brake rotors &amp; calipers | 26 | Livonia, MI | Milwaukee, WI | 2025-01-03 | 2025-01-06 | C-1215 | Temperance Trucking Inc | 519-555-0165 | 626 | MI ZTG4201 |
| 512013 | RC80417 | 2025-01-01 | csdesk4 | Canton Home Goods | Boxed housewares | 14 | Canton, MI | Saginaw, MI | 2025-01-02 | 2025-01-02 | C-1366 | Estral Trucking | 219-555-0158 | 19 | MI PZG9039 |
| 512014 | RC80418 | 2025-01-01 | csdesk5 | Allen Park Copper &amp; Brass | Copper fittings | 24 | Allen Park, MI | Saginaw, MI | 2025-01-03 | 2025-01-03 | C-1199 | Battle River Cartage Co | 330-555-0186 | 649 | MI HCH2858 |
| 512015 | RC80419 | 2025-01-01 | csdesk1 | Dearborn Interior Systems | Seat foam / trim | 15 | Dearborn, MI | Chicago, IL | 2025-01-03 | 2025-01-06 | C-1144 | Cold Water Motor Freight LLC | 616-555-0190 | 618 | MI HKD5154 |
| 512016 | RC80420 | 2025-01-01 | csdesk2 | Delray Salt &amp; Chemical | Bagged deicer | 15 | Detroit, MI | St. Louis, MO | 2025-01-03 | 2025-01-06 | C-1433 | Onsted Cartage | 906-555-0152 | 382 | MI ZKM5674 |
| 512017 | RC80421 | 2025-01-01 | csdesk5 | Motor City Fastener Supply | Fasteners, palletized | 26 | Warren, MI | Indianapolis, IN | 2025-01-03 | 2025-01-06 | C-1296 | Concord Trucking LLC | 517-555-0165 | 586 | IN XPA7165 |
| 512018 | RC80422 | 2025-01-01 | csdesk1 | Plymouth Appliance Parts | Appliance parts | 21 | Plymouth, MI | Saginaw, MI | 2025-01-03 | 2025-01-03 | C-1049 | Crystal Falls Trucking Inc | 317-555-0151 | 626 | MI XPG9467 |
| 512019 | RC80423 | 2025-01-02 | csdesk4 | Canton Home Goods | Boxed housewares | 24 | Canton, MI | Cleveland, OH | 2025-01-03 | 2025-01-06 | C-1553 | Ottawa Lake Transport LLC | 317-555-0107 | 254 | MI NHR4246 |
| 512021 | RC80424 | 2025-01-02 | csdesk5 | Dearborn Interior Systems | Seat foam / trim | 18 | Dearborn, MI | Nashville, TN | 2025-01-03 | 2025-01-06 | C-1480 | Chelsea Trucking LLC | 419-555-0192 | 436 | MI ECN6511 |
| 512022 | RC80425 | 2025-01-02 | csdesk3 | Motor City Fastener Supply | Fasteners, palletized | 15 | Warren, MI | Fort Wayne, IN | 2025-01-03 | 2025-01-03 | C-1174 | Brownstown Cartage Co | 414-555-0153 | 72 | IN WVS4500 |
| 512023 | RC80426 | 2025-01-02 | csdesk2 | Sterling Electronics Distribution | Car audio / electronics | 8 | Sterling Heights, MI | Indianapolis, IN | 2025-01-03 | 2025-01-06 | C-1038 | Napoleon Hauling LLC | 567-555-0122 | 33 | MI YKP5841 |
| 512024 | RC80427 | 2025-01-03 | csdesk2 | Huron Valley Pet Foods | Dry pet food | 25 | Ypsilanti, MI | Cleveland, OH | 2025-01-06 | 2025-01-07 | C-1474 | Concord Cartage LLC | 517-555-0121 | 240 | MI DZT1055 |
| 512025 | RC80428 | 2025-01-03 | dthomas | Huron Valley Pet Foods | Dry pet food | 24 | Ypsilanti, MI | Dayton, OH | 2025-01-06 | 2025-01-07 | C-1064 | Belle River Transport LLC | 773-555-0129 | 978 | OH HVA9255 |
| 512027 | RC80429 | 2025-01-03 | csdesk1 | Taylor Cold Drinks Distribution | Canned energy drinks | 21 | Taylor, MI | Pittsburgh, PA | 2025-01-06 | 2025-01-07 | C-1251 | Grindstone Freight Lines LLC | 616-555-0121 | 233 | IL CXC4316 |
| 512028 | RC80430 | 2025-01-03 | dthomas | Taylor Cold Drinks Distribution | Canned energy drinks | 25 | Taylor, MI | Milwaukee, WI | 2025-01-06 | 2025-01-07 | C-1553 | Ottawa Lake Transport LLC | 313-555-0167 | 32 | MI EAP9251 |
| 512029 | RC80431 | 2025-01-06 | csdesk4 | Allen Park Copper &amp; Brass | Copper fittings | 24 | Allen Park, MI | Cleveland, OH | 2025-01-06 | 2025-01-07 | C-1144 | Cold Water Motor Freight LLC | 260-555-0193 | 205 | MI WZT8288 |
| 512031 | RC80432 | 2025-01-06 | csdesk4 | Allen Park Copper &amp; Brass | Copper fittings | 14 | Allen Park, MI | Dayton, OH | 2025-01-06 | 2025-01-07 | C-1255 | Swan Creek Carriers Co | 773-555-0106 | 891 | MI YJK4172 |
| 512032 | RC80433 | 2025-01-06 | csdesk5 | Canton Home Goods | Boxed housewares | 12 | Canton, MI | Indianapolis, IN | 2025-01-06 | 2025-01-07 | C-1191 | Britton Transport Co | 574-555-0115 | 65 | MI BBW5187 |
| 512033 | RC80434 | 2025-01-06 | csdesk3 | Canton Home Goods | Boxed housewares | 25 | Canton, MI | Kansas City, MO | 2025-01-06 | 2025-01-08 | C-1247 | Cass River Haulage | 574-555-0151 | 269 | MI TTN2633 |
| 512034 | RC80435 | 2025-01-06 | csdesk1 | Delray Salt &amp; Chemical | Bagged deicer | 26 | Detroit, MI | Cincinnati, OH | 2025-01-06 | 2025-01-07 | C-1448 | River Rouge Expedite LLC | 574-555-0180 | 434 | MI YTE1185 |
| 512035 | RC80436 | 2025-01-06 | csdesk3 | Delray Salt &amp; Chemical | Bagged deicer | 15 | Detroit, MI | Louisville, KY | 2025-01-06 | 2025-01-07 | C-1305 | Grindstone Carriers Co | 567-555-0185 | 895 | IL EJP2438 |
| 512036 | RC80437 | 2025-01-06 | csdesk3 | Ecorse Stamping &amp; Assembly | Stamped brackets | 23 | Ecorse, MI | Cincinnati, OH | 2025-01-06 | 2025-01-07 | C-1013 | Gibraltar Express Co | 810-555-0135 | 636 | MI JVW7440 |
| 512037 | RC80438 | 2025-01-06 | csdesk1 | Huron Valley Pet Foods | Dry pet food | 16 | Ypsilanti, MI | Cleveland, OH | 2025-01-06 | 2025-01-07 | C-1458 | White Pine Transport LLC | 519-555-0121 | 574 | OH EYD6832 |
| 512038 | RC80439 | 2025-01-06 | csdesk3 | Huron Valley Pet Foods | Dry pet food | 11 | Ypsilanti, MI | Dayton, OH | 2025-01-06 | 2025-01-07 | C-1330 | Temperance Motor Freight | 219-555-0196 | 383 | MI HXK8740 |
| 512040 | RC80440 | 2025-01-06 | csdesk3 | Huron Valley Pet Foods | Dry pet food | 21 | Ypsilanti, MI | Saginaw, MI | 2025-01-06 | 2025-01-06 | C-1402 | Menominee Logistics Inc | 419-555-0113 | 326 | MI DFW4267 |
| 512041 | RC80441 | 2025-01-06 | csdesk3 | Huron Valley Pet Foods | Dry pet food | 21 | Ypsilanti, MI | Dayton, OH | 2025-01-06 | 2025-01-07 | C-1493 | Kalkaska Carriers Co | 586-555-0135 | 317 | IL JGR2842 |
| 512042 | RC80442 | 2025-01-06 | csdesk2 | Livonia Brake Components | Brake rotors &amp; calipers | 18 | Livonia, MI | Milwaukee, WI | 2025-01-06 | 2025-01-07 | C-1140 | Willow Run Motor Freight Inc | 248-555-0104 | 282 | MI FTE5716 |
| 512044 | RC80443 | 2025-01-06 | csdesk2 | Livonia Brake Components | Brake rotors &amp; calipers | 23 | Livonia, MI | Columbus, OH | 2025-01-06 | 2025-01-07 | C-1038 | Napoleon Hauling LLC | 567-555-0122 | 33 | MI YKP5841 |
| 512045 | RC80444 | 2025-01-06 | csdesk3 | Livonia Brake Components | Brake rotors &amp; calipers | 23 | Livonia, MI | Saginaw, MI | 2025-01-06 | 2025-01-06 | C-1536 | Rifle River Carriers Inc | 330-555-0115 | 391 | MI MST6473 |
| 512046 | RC80445 | 2025-01-06 | csdesk2 | Motor City Fastener Supply | Fasteners, palletized | 25 | Warren, MI | Fort Wayne, IN | 2025-01-06 | 2025-01-06 | C-1338 | Superior Carriers Inc | 810-555-0119 | 925 | IN SEB4641 |
| 512048 | RC80446 | 2025-01-06 | csdesk1 | Motor City Fastener Supply | Fasteners, palletized | 18 | Warren, MI | St. Louis, MO | 2025-01-06 | 2025-01-07 | C-1353 | Holly Haulage Inc | 773-555-0156 | 641 | OH YNT2575 |
| 512049 | RC80447 | 2025-01-06 | csdesk5 | Motor City Fastener Supply | Fasteners, palletized | 17 | Warren, MI | Columbus, OH | 2025-01-06 | 2025-01-07 | C-1402 | Menominee Logistics Inc | 419-555-0113 | 326 | MI DFW4267 |
| 512050 | RC80448 | 2025-01-06 | csdesk1 | Pontiac Plastics Molding | Resin, boxed parts | 8 | Pontiac, MI | Kansas City, MO | 2025-01-06 | 2025-01-08 | C-1415 | Straits Cartage | 773-555-0189 | 691 | MI WBC4531 |
| 512051 | RC80449 | 2025-01-06 | csdesk3 | Pontiac Plastics Molding | Resin, boxed parts | 18 | Pontiac, MI | Grand Rapids, MI | 2025-01-06 | 2025-01-06 | C-1255 | Swan Creek Carriers Co | 330-555-0119 | 276 | MI TVT5487 |
| 512052 | RC80450 | 2025-01-06 | dthomas | Pontiac Plastics Molding | Resin, boxed parts | 18 | Pontiac, MI | Cincinnati, OH | 2025-01-06 | 2025-01-07 | C-1379 | Maumee Bay Express Co | 414-555-0172 | 476 | OH HAT2380 |
| 512053 | RC80451 | 2025-01-06 | csdesk1 | Sterling Electronics Distribution | Car audio / electronics | 12 | Sterling Heights, MI | Saginaw, MI | 2025-01-06 | 2025-01-06 | C-1184 | Gibraltar Transport Co | 989-555-0146 | 381 | IN AFY2550 |
| 512054 | RC80452 | 2025-01-06 | csdesk4 | Sterling Electronics Distribution | Car audio / electronics | 8 | Sterling Heights, MI | Nashville, TN | 2025-01-06 | 2025-01-07 | C-1353 | Holly Haulage Inc | 616-555-0149 | 460 | OH FVJ7842 |
| 512055 | RC80453 | 2025-01-06 | csdesk4 | Taylor Cold Drinks Distribution | Canned energy drinks | 12 | Taylor, MI | Louisville, KY | 2025-01-06 | 2025-01-07 | C-1199 | Battle River Cartage Co | 330-555-0186 | 649 | MI HCH2858 |
| 512057 | RC80454 | 2025-01-06 | csdesk4 | Warren Axle Products | Axle shafts | 18 | Warren, MI | Memphis, TN | 2025-01-06 | 2025-01-08 | C-1268 | Superior Express LLC | 226-555-0109 | 43 | IL BYW2800 |
| 512058 | RC80455 | 2025-01-06 | csdesk4 | Warren Axle Products | Axle shafts | 16 | Warren, MI | Chicago, IL | 2025-01-06 | 2025-01-07 | C-1530 | Battle River Freight Lines LLC | 906-555-0168 | 698 | IL EEG4506 |
| 512059 | RC80456 | 2025-01-06 | csdesk3 | Warren Axle Products | Axle shafts | 24 | Warren, MI | Fort Wayne, IN | 2025-01-06 | 2025-01-06 | C-1553 | Ottawa Lake Transport LLC | 313-555-0167 | 32 | MI EAP9251 |
| 512060 | RC80457 | 2025-01-06 | csdesk2 | Wyandotte Paper Converters | Paper rolls | 25 | Wyandotte, MI | Columbus, OH | 2025-01-06 | 2025-01-07 | C-1578 | Deerfield Carriers LLC | 414-555-0192 | 257 | MI GZL8778 |
| 512061 | RC80458 | 2025-01-06 | csdesk5 | Wyandotte Paper Converters | Paper rolls | 10 | Wyandotte, MI | Chicago, IL | 2025-01-06 | 2025-01-07 | C-1351 | Superior Freight Lines LLC | 269-555-0116 | 298 | MI TBB9676 |
| 512062 | RC80459 | 2025-01-06 | csdesk1 | Canton Home Goods | Boxed housewares | 10 | Canton, MI | Cincinnati, OH | 2025-01-07 | 2025-01-08 | C-1517 | Mackinac Trail Haulage Co | 616-555-0162 | 58 | IN YDV3231 |
| 512063 | RC80460 | 2025-01-06 | csdesk3 | Canton Home Goods | Boxed housewares | 23 | Canton, MI | Fort Wayne, IN | 2025-01-07 | 2025-01-07 | C-1553 | Ottawa Lake Transport LLC | 708-555-0111 | 316 | MI RWX4614 |
| 512064 | RC80461 | 2025-01-06 | csdesk1 | Canton Home Goods | Boxed housewares | 22 | Canton, MI | Dayton, OH | 2025-01-07 | 2025-01-08 | C-1445 | Escanaba Hauling Co | 248-555-0133 | 141 | MI CLZ3350 |
| 512066 | RC80462 | 2025-01-06 | csdesk1 | Canton Home Goods | Boxed housewares | 10 | Canton, MI | Pittsburgh, PA | 2025-01-07 | 2025-01-08 | C-1215 | Temperance Trucking Inc | 519-555-0165 | 626 | MI ZTG4201 |
| 512067 | RC80463 | 2025-01-06 | csdesk5 | Canton Home Goods | Boxed housewares | 13 | Canton, MI | Kansas City, MO | 2025-01-07 | 2025-01-09 | C-1194 | Crystal Falls Freight Lines Inc | 419-555-0133 | 339 | MI TWF9731 |
| 512068 | RC80464 | 2025-01-06 | csdesk3 | Canton Home Goods | Boxed housewares | 13 | Canton, MI | Chicago, IL | 2025-01-07 | 2025-01-08 | C-1174 | Brownstown Cartage Co | 414-555-0153 | 72 | IN WVS4500 |
| 512069 | RC80465 | 2025-01-06 | csdesk5 | Dearborn Interior Systems | Seat foam / trim | 24 | Dearborn, MI | Indianapolis, IN | 2025-01-07 | 2025-01-08 | C-1422 | Gibraltar Haulage Co | 219-555-0168 | 788 | IN BYE2911 |
| 512070 | RC80466 | 2025-01-06 | dthomas | Delray Salt &amp; Chemical | Bagged deicer | 16 | Detroit, MI | Grand Rapids, MI | 2025-01-07 | 2025-01-07 | C-1386 | Lambertville Express LLC | 330-555-0177 | 55 | MI KEH9511 |
| 512071 | RC80467 | 2025-01-06 | csdesk2 | Delray Salt &amp; Chemical | Bagged deicer | 16 | Detroit, MI | Saginaw, MI | 2025-01-07 | 2025-01-07 | C-1517 | Mackinac Trail Haulage Co | 616-555-0162 | 58 | IN YDV3231 |
| 512072 | RC80468 | 2025-01-06 | csdesk3 | Huron Valley Pet Foods | Dry pet food | 17 | Ypsilanti, MI | Louisville, KY | 2025-01-07 | 2025-01-08 | C-1054 | Willow Run Freight Lines LLC | 330-555-0195 | 14 | IN TKN3515 |
| 512073 | RC80469 | 2025-01-06 | csdesk4 | Huron Valley Pet Foods | Dry pet food | 20 | Ypsilanti, MI | Nashville, TN | 2025-01-07 | 2025-01-08 | C-1023 | Imlay Freight Lines LLC | 216-555-0183 | 27 | MI SKH8927 |

… (5,665 more rows and more columns in the original file)
