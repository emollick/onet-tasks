# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Ledgerstone\_Bulk\_Orders\_and\_Prices.pdf

[Open the file](inputs/Ledgerstone_Bulk_Orders_and_Prices.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Ledgerstone Domains, Inc.  |  Bulk orders and prices, August 31, 2026
Page 1
Bulk Orders and Account Prices
Ledgerstone Domains, Inc. | Account 40718 (Pinyon West Community Management) | Issued August
31, 2026
1. The order file
Upload one .csv file at Account > Bulk orders. Plain UTF-8, comma separated, one domain per row, at
most 500 rows. The first row must be exactly the header below. A row that fails a check is rejected; the
other rows still go through.
domain,action,current_expiry,period,auto_renew,reference
Column
What goes in it
domain
Lower case, no www, no trailing dot.
action
RENEW adds years. RESTORE recovers a name in redemption. NONRENEW tells us to let
the name expire.
current_expiry
The date part of expires_utc in your portfolio export, as YYYY-MM-DD. It has to match our
record or the row is rejected. This guards against renewing twice.
period
Whole years, 1 to 10. RESTORE must be 1. NONRENEW must be 0. No name can be paid
more than 10 years ahead.
auto_renew
ON or OFF, the setting you want after the order. NONRENEW must be OFF.
reference
Your own code, up to 12 characters. Printed beside the line on the invoice.
Example
domain,action,current_expiry,period,auto_renew,reference
sample-orchard.com,RENEW,2027-02-14,2,ON,OPS
sample-orchard.net,NONRENEW,2027-02-14,0,OFF,OPS
2. Expired names
Days after expiry
Portfolio status
What you can do
0 to 30
Expired - grace
RENEW at the normal price. The name stops resolving until it is
renewed.
31 to 60
Redemption
RESTORE only. The charge is the restore fee plus one year at
the normal price and the ICANN fee for that year.
61 to 65
Pending delete
Nothing. The name is released to the public afterward.
Years are always added to the old expiry date, not to the order date. This holds for renewals in grace
and for restores. The expiry shown in your portfolio export is the date the name is paid through.
Restores normally resolve again within 24 to 48 hours.
3. Good to know
Transfer lock (clientTransferProhibited) does not stop a renewal. Auto-renew runs on the expiry date for
one year and charges the card on file. A renewal ordered by mistake can be reversed within 5 days of
the order. Names that point at 198.51.100.40 use our forwarding service; names at 198.51.100.9 show
our parking page. Visits in the forwarding report exclude known bots.

--- page 2 of 2 ---
Ledgerstone Domains, Inc.  |  Bulk orders and prices, August 31, 2026
Page 2
4. Prices for account 40718 (USD)
Ending
Renewal per year, orders through
Sep 30, 2026
Renewal per year, orders from
Oct 1, 2026
Restore fee
.com
15.99
16.99
85.00
.net
17.99
17.99
85.00
.org
14.99
15.99
85.00
.us
12.99
12.99
60.00
.info
24.99
26.99
85.00
.vegas
64.99
69.99
110.00
The ICANN fee of $0.20 per domain per year is added to every ending above except .us. Prices are set
by the date the order is uploaded. WHOIS privacy is included at no charge where the registry allows it.
No sales tax is charged on this account.
```

## TBMA\_Domain\_Register.xlsx

[Open the file](inputs/TBMA_Domain_Register.xlsx) · Excel workbook, 14 KB

**Sheet: Active**

| Tule Bench Master Association - Domain register (last updated 2026-04-03, K. Snyder) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Domain | Payer | Use | Held at | Expires | Term (yrs) | Auto-renew | Status | Last run | Notes |
| benchconcertseries.com | MA | Forward to tulebenchconcerts.com | Ledgerstone | 2027-03-12 | 3 | ON | ACTIVE | 2023-09 |   |
| concertsonthebench.com | MA | Forward to tulebenchconcerts.com | Ledgerstone | 2027-03-12 | 1 | ON | ACTIVE | 2025-09 |   |
| tulebench.com | MA | Forward to tulebench.org | Ledgerstone | 2026-11-19 | 1 | ON | ACTIVE | 2025-09 |   |
| tulebench.net | MA | Forward to tulebench.org | Ledgerstone | 2026-11-19 | 1 | ON | ACTIVE | 2025-09 |   |
| tulebench.org | MA | Main association website and all board/staff mail | Ledgerstone | 2028-02-11 | 3 | ON | ACTIVE | 2024-09 |   |
| tulebench.us | MA | Forward to tulebench.org | Ledgerstone | 2027-02-03 | 1 | ON | ACTIVE | 2025-09 | US nexus: Nevada nonprofit corp. |
| tulebench.vegas | MA | Forward to tulebench.org | Ledgerstone | 2027-01-22 | 1 | ON | ACTIVE | 2025-09 |   |
| tulebench2023.com | MA | Forward to 2023 budget page | Ledgerstone | 2026-05-17 | 1 | OFF | LAPSING | 2026-03 | Not renewing |
| tulebenchalerts.com | MA | Sending/reply domain for outage and gate alerts, no website | Ledgerstone | 2027-03-08 | 3 | ON | ACTIVE | 2023-09 | Do not change DNS without checking with the gatehouse |
| tulebencharc.com | MA | Forward to architectural review page | Ledgerstone | 2026-12-02 | 1 | ON | ACTIVE | 2025-09 |   |
| tulebenchboard.org | MA | Board document library, committee mail | Ledgerstone | 2029-05-06 | 3 | ON | ACTIVE | 2026-03 |   |
| tulebenchcompliance.com | MA | Forward to compliance page | Ledgerstone | 2027-06-21 | 1 | ON | ACTIVE | 2026-03 |   |
| tulebenchconcerts.com | MA | Summer concert series site | Ledgerstone | 2027-03-12 | 3 | ON | ACTIVE | 2023-09 |   |
| tulebenchevents.com | MA | Events calendar site | Ledgerstone | 2026-10-27 | 3 | OFF | ACTIVE | 2023-09 |   |
| tulebenchgate.com | MA | Guest pass site for the gatehouse | Ledgerstone | 2029-09-26 | 3 | ON | ACTIVE | 2026-03 | Site hosted by gate system vendor, name is ours |
| tulebenchhoa.com | MA | Forward to tulebench.org | Ledgerstone | 2026-10-14 | 1 | ON | ACTIVE | 2025-09 |   |
| tulebenchhoa.org | MA | Forward to tulebench.org | Ledgerstone | 2026-10-14 | 3 | ON | ACTIVE | 2023-09 |   |
| tulebenchlandscape.com | MA | Forward to landscape schedule | Ledgerstone | 2027-03-19 | 1 | ON | ACTIVE | 2025-09 |   |
| tulebenchliving.com | MA | Lifestyle and clubs site | Ledgerstone | 2027-08-14 | 3 | ON | ACTIVE | 2024-03 |   |
| tulebenchmaster.com | MA | Forward to tulebench.org | Ledgerstone | 2027-01-09 | 3 | ON | ACTIVE | 2023-09 |   |
| tulebenchmaster.org | MA | Forward to tulebench.org | Ledgerstone | 2027-01-09 | 3 | ON | ACTIVE | 2023-09 |   |
| tulebenchnews.com | MA | Newsletter site | Ledgerstone | 2026-12-15 | 3 | ON | ACTIVE | 2023-09 |   |
| tulebenchpay.com | MA | Forward to assessment payment page | Ledgerstone | 2027-07-02 | 1 | ON | ACTIVE | 2026-03 |   |
| tulebenchpool.com | MA | Forward to pool hours and wristband page | Ledgerstone | 2027-08-05 | 1 | ON | ACTIVE | 2026-03 |   |
| tulebenchportal.com | MA | Resident portal login | Vendor |   |   |   | VENDOR |   | Owned and renewed by the portal vendor under the portal contract. Nothing for us to pay. |
| tulebenchreopening.com | MA | Forward to 2021 amenity reopening page | Ledgerstone | 2026-06-30 | 1 | OFF | LAPSING | 2026-03 | Not renewing |
| tulebenchvote.com | MA | Forward to 2023 bylaws vote page | Ledgerstone | 2027-02-20 | 3 | OFF | ACTIVE | 2023-09 | Bylaws vote closed Nov 2023 |
| tulebenchwater.com | MA | Forward to turf conversion page | Ledgerstone | 2026-11-30 | 1 | ON | ACTIVE | 2025-09 |   |
| terracesattulebench.com | TER | Terraces website and mail | Ledgerstone | 2026-12-19 | 3 | ON | ACTIVE | 2023-09 |   |
| terracesattulebench.org | TER | Forward to terracesattulebench.com | Ledgerstone | 2026-12-19 | 3 | ON | ACTIVE | 2023-09 |   |
| terracestulebench.com | TER | Forward to terracesattulebench.com (common mistyping) | Ledgerstone | 2027-08-29 | 1 | ON | ACTIVE | 2026-03 |   |
| tulebenchterraces.com | TER | Forward to terracesattulebench.com | Ledgerstone | 2027-01-30 | 1 | ON | ACTIVE | 2025-09 |   |
| larkspurpool.com | LAR | Forward to Larkspur pool page | Ledgerstone | 2027-09-12 | 1 | ON | ACTIVE | 2026-03 |   |
| larkspurvillage.vegas | LAR | Forward to larkspurvillagehoa.com | Ledgerstone | 2026-10-30 | 3 | ON | ACTIVE | 2023-09 |   |
| larkspurvillagehoa.com | LAR | Larkspur Village website | Ledgerstone | 2027-02-27 | 3 | ON | ACTIVE | 2023-09 |   |
| larkspurvillagehoa.org | LAR | Forward to larkspurvillagehoa.com | Ledgerstone | 2027-02-27 | 3 | ON | ACTIVE | 2023-09 |   |
| larkspurvillagelv.com | LAR | Forward to larkspurvillagehoa.com | Ledgerstone | 2026-11-06 | 1 | OFF | ACTIVE | 2025-09 |   |
| tulebenchfoundation.com | FND | Forward to tulebenchfoundation.org | Ledgerstone | 2026-12-11 | 1 | ON | ACTIVE | 2025-09 |   |
| tulebenchfoundation.org | FND | Foundation website and mail | Ledgerstone | 2026-12-11 | 3 | ON | ACTIVE | 2023-09 |   |
| tulebenchgives.org | FND | Donation site | Ledgerstone | 2028-11-14 | 3 | ON | ACTIVE | 2025-09 |   |

**Sheet: Released**

| Names let go |   |   |   |   |
|---|---|---|---|---|
| Domain | Payer | Expired | Reason | Run |
| tulebenchelection2022.com | MA | 2024-09-08 | No visits after the 2022 election | 2024-03 |
| tulebenchgolf.com | MA | 2024-11-21 | Golf course sold 2023, name no longer needed | 2024-09 |
| benchbulletin.com | MA | 2025-01-15 | Bulletin replaced by newsletter | 2024-09 |
| terracescondos.info | TER | 2025-07-19 | 14 visits in the year | 2025-03 |
| larkspurvillage.net | LAR | 2026-02-10 | 31 visits in the year | 2025-09 |

**Sheet: Renewal log**

| Order lines, all runs since Resolution 2024-03 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Run | Order no. | Order date | Domain | Action | Years | New expiry | Amount (USD) | Payer | Result |
| 2024-03 | LS-2403-11862 | 2024-03-22 | larkspurpool.com | RENEW | 1 | 2025-09-12 | 14.17 | LAR | OK |
| 2024-03 | LS-2403-11862 | 2024-03-22 | terracestulebench.com | RENEW | 1 | 2025-08-29 | 14.17 | TER | OK |
| 2024-03 | LS-2403-11862 | 2024-03-22 | tulebench2023.com | RENEW | 1 | 2025-05-17 | 14.17 | MA | OK |
| 2024-03 | LS-2403-11862 | 2024-03-22 | tulebenchcompliance.com | RENEW | 1 | 2025-06-21 | 14.17 | MA | OK |
| 2024-03 | LS-2403-11862 | 2024-03-22 | tulebenchelection2022.com | NONRENEW | 0 |   | 0 | MA | OK |
| 2024-03 | LS-2403-11862 | 2024-03-22 | tulebenchliving.com | RENEW | 3 | 2027-08-14 | 42.51 | MA | OK |
| 2024-03 | LS-2403-11862 | 2024-03-22 | tulebenchpay.com | RENEW | 1 | 2025-07-02 | 14.17 | MA | OK |
| 2024-03 | LS-2403-11862 | 2024-03-22 | tulebenchpool.com | RENEW | 1 | 2025-08-05 | 14.17 | MA | OK |
| 2024-03 | LS-2403-11862 | 2024-03-22 | tulebenchreopening.com | RENEW | 1 | 2025-06-30 | 14.17 | MA | OK |
| 2024-09 | LS-2409-14405 | 2024-09-20 | benchbulletin.com | NONRENEW | 0 |   | 0 | MA | OK |
| 2024-09 | LS-2409-14405 | 2024-09-20 | concertsonthebench.com | RENEW | 1 | 2026-03-12 | 14.17 | MA | OK |
| 2024-09 | LS-2409-14405 | 2024-09-20 | larkspurvillagelv.com | RENEW | 1 | 2025-11-06 | 14.17 | LAR | OK |
| 2024-09 | LS-2409-14405 | 2024-09-20 | tulebench.com | RENEW | 1 | 2025-11-19 | 14.17 | MA | OK |
| 2024-09 | LS-2409-14405 | 2024-09-20 | tulebench.net | RENEW | 1 | 2025-11-19 | 16.17 | MA | OK |
| 2024-09 | LS-2409-14405 | 2024-09-20 | tulebench.org | RENEW | 3 | 2028-02-11 | 41.01 | MA | OK |
| 2024-09 | LS-2409-14405 | 2024-09-20 | tulebench.us | RENEW | 1 | 2026-02-03 | 10.99 | MA | OK |
| 2024-09 | LS-2409-14405 | 2024-09-20 | tulebench.vegas | RENEW | 1 | 2026-01-22 | 60.17 | MA | OK |
| 2024-09 | LS-2409-14405 | 2024-09-20 | tulebencharc.com | RENEW | 1 | 2025-12-02 | 14.17 | MA | OK |
| 2024-09 | LS-2409-14405 | 2024-09-20 | tulebenchfoundation.com | RENEW | 1 | 2025-12-11 | 14.17 | FND | OK |
| 2024-09 | LS-2409-14405 | 2024-09-20 | tulebenchgolf.com | NONRENEW | 0 |   | 0 | MA | OK |
| 2024-09 | LS-2409-14405 | 2024-09-20 | tulebenchhoa.com | RENEW | 1 | 2025-10-14 | 14.17 | MA | OK |
| 2024-09 | LS-2409-14405 | 2024-09-20 | tulebenchlandscape.com | RENEW | 1 | 2026-03-19 | 14.17 | MA | OK |
| 2024-09 | LS-2409-14405 | 2024-09-20 | tulebenchterraces.com | RENEW | 1 | 2026-01-30 | 14.17 | TER | OK |
| 2024-09 | LS-2409-14405 | 2024-09-20 | tulebenchwater.com | RENEW | 1 | 2025-11-30 | 14.17 | MA | OK |
| 2025-03 | LS-2503-16731 | 2025-03-21 | larkspurpool.com | RENEW | 1 | 2026-09-12 | 15.17 | LAR | OK |
| 2025-03 | LS-2503-16731 | 2025-03-21 | terracescondos.info | NONRENEW | 0 |   | 0 | TER | OK |
| 2025-03 | LS-2503-16731 | 2025-03-21 | terracestulebench.com | RENEW | 1 | 2026-08-29 | 15.17 | TER | OK |
| 2025-03 | LS-2503-16731 | 2025-03-21 | tulebench2023.com | RENEW | 1 | 2026-05-17 | 15.17 | MA | OK |
| 2025-03 | LS-2503-16731 | 2025-03-21 | tulebenchcompliance.com | RENEW | 1 | 2026-06-21 | 15.17 | MA | OK |
| 2025-03 | LS-2503-16731 | 2025-03-21 | tulebenchpay.com | RENEW | 1 | 2026-07-02 | 15.17 | MA | OK |
| 2025-03 | LS-2503-16731 | 2025-03-21 | tulebenchpool.com | RENEW | 1 | 2026-08-05 | 15.17 | MA | OK |
| 2025-03 | LS-2503-16731 | 2025-03-21 | tulebenchreopening.com | RENEW | 1 | 2026-06-30 | 15.17 | MA | OK |
| 2025-09 | LS-2509-18990 | 2025-09-19 | concertsonthebench.com | RENEW | 1 | 2027-03-12 | 15.19 | MA | OK |
| 2025-09 | LS-2509-18990 | 2025-09-19 | larkspurvillage.net | NONRENEW | 0 |   | 0 | LAR | OK |
| 2025-09 | LS-2509-18990 | 2025-09-19 | larkspurvillagelv.com | RENEW | 1 | 2026-11-06 | 15.19 | LAR | OK |
| 2025-09 | LS-2509-18990 | 2025-09-19 | tulebench.com | RENEW | 1 | 2026-11-19 | 15.19 | MA | OK |
| 2025-09 | LS-2509-18990 | 2025-09-19 | tulebench.net | RENEW | 1 | 2026-11-19 | 17.19 | MA | OK |
| 2025-09 | LS-2509-18990 | 2025-09-19 | tulebench.us | RENEW | 1 | 2027-02-03 | 11.99 | MA | OK |
| 2025-09 | LS-2509-18990 | 2025-09-19 | tulebench.vegas | RENEW | 1 | 2027-01-22 | 63.19 | MA | OK |
| 2025-09 | LS-2509-18990 | 2025-09-19 | tulebencharc.com | RENEW | 1 | 2026-12-02 | 15.19 | MA | OK |
| 2025-09 | LS-2509-18990 | 2025-09-19 | tulebenchfoundation.com | RENEW | 1 | 2026-12-11 | 15.19 | FND | OK |
| 2025-09 | LS-2509-18990 | 2025-09-19 | tulebenchgives.org | RENEW | 3 | 2028-11-14 | 42.57 | FND | OK |
| 2025-09 | LS-2509-18990 | 2025-09-19 | tulebenchhoa.com | RENEW | 1 | 2026-10-14 | 15.19 | MA | OK |
| 2025-09 | LS-2509-18990 | 2025-09-19 | tulebenchlandscape.com | RENEW | 1 | 2027-03-19 | 15.19 | MA | OK |
| 2025-09 | LS-2509-18990 | 2025-09-19 | tulebenchterraces.com | RENEW | 1 | 2027-01-30 | 15.19 | TER | OK |
| 2025-09 | LS-2509-18990 | 2025-09-19 | tulebenchwater.com | RENEW | 1 | 2026-11-30 | 15.19 | MA | OK |
| 2026-03 | LS-2603-20844 | 2026-03-27 | larkspurpool.com | RENEW | 1 | 2027-09-12 | 16.19 | LAR | OK |
| 2026-03 | LS-2603-20844 | 2026-03-27 | tulebench2023.com | NONRENEW | 0 |   | 0 | MA | OK |
| 2026-03 | LS-2603-20844 | 2026-03-27 | tulebenchboard.org | RENEW | 3 | 2029-05-06 | 45.57 | MA | OK |
| 2026-03 | LS-2603-20844 | 2026-03-27 | tulebenchcompliance.com | RENEW | 1 | 2027-06-21 | 16.19 | MA | OK |
| 2026-03 | LS-2603-20844 | 2026-03-27 | tulebenchpay.com | RENEW | 1 | 2027-07-02 | 16.19 | MA | OK |
| 2026-03 | LS-2603-20844 | 2026-03-27 | tulebenchreopening.com | NONRENEW | 0 |   | 0 | MA | OK |
| 2026-03 | LS-2604-20917 | 2026-04-02 | terracestulebench.com | RENEW | 1 | 2027-08-29 | 16.19 | TER | OK |
| 2026-03 | LS-2604-20917 | 2026-04-02 | tulebenchgate.com | RENEW | 3 | 2029-09-26 | 48.57 | MA | OK |
| 2026-03 | LS-2604-20917 | 2026-04-02 | tulebenchpool.com | RENEW | 1 | 2027-08-05 | 16.19 | MA | OK |

**Sheet: Codes**

| Payers |   |   |
|---|---|---|
| MA | Tule Bench Master Association | GL 5450 Website and domains |
| TER | The Terraces at Tule Bench Condominium Association | GL 6120 Communications |
| LAR | Larkspur Village Homeowners Association | GL 5450 Website and domains |
| FND | Tule Bench Community Foundation | Program support - web |
| Status (Active sheet) |   |   |
| ACTIVE | We hold it and are keeping it |   |
| LAPSING | Not being renewed, auto-renew off. Stays here until the expiry date passes, then moves to Released |   |
| VENDOR | Held by a vendor, listed for information only |   |
| Result (Renewal log) |   |   |
| OK | Registrar accepted and charged (or NONRENEW accepted) |   |
| DECLINED | Payment failed, nothing was renewed |   |
| QUEUED | In the order file, not uploaded yet. Order no. and date are filled in after upload |   |
| Addresses seen in our DNS |   |   |
| 203.0.113.24 | Pinyon West web server, live sites |   |
| 203.0.113.31 | Pinyon West staging server |   |
| 198.51.100.40 | Ledgerstone forwarding service |   |
| 198.51.100.9 | Ledgerstone parking page, name not in use |   |

## TBMA\_Resolution\_2024-03\_Domain\_Names.pdf

[Open the file](inputs/TBMA_Resolution_2024-03_Domain_Names.pdf) · PDF, 4 KB

```
TBMA Resolution 2024-03
Page 1
Tule Bench Master Association
Board Resolution 2024-03: Internet Domain Names
Adopted January 18, 2024
The Association, its member associations and the Community Foundation use a number of internet domain
names. The Board wants the useful ones kept without interruption and the rest given up, and adopts the
following policy.
1. Reviews
Names are reviewed twice a year. The March review covers names expiring through September 30. The
September review covers names expiring through March 31 of the next year. A name that has already
expired but can still be recovered is part of the review.
2. What is kept, and for how long
A name is judged by what it is doing on the date of the review.
(a) A name that has its own website or receives mail is renewed for three years.
(b) A name that only forwards to another site is renewed for one year if it had 100 or more visits in the
twelve full months before the review. Visits with and without "www" are added together.
(c) The exact name "tulebench", in every ending the Association already holds, is kept whatever its
traffic. If it only forwards, the term is one year.
(d) Any other name is let go. Auto-renew is turned off and the name is allowed to expire. Names are
not sold.
The Treasurer may shorten a term. A longer term needs a vote of the Board.
3. Auto-renew
Auto-renew is kept on for every name the Association keeps, as a safeguard against a missed review.
4. Who pays
Each name is charged to the body it serves: the Master Association, The Terraces, Larkspur Village or the
Foundation. The charge includes registry and recovery fees.
5. Board packet
Before each order is placed the Board receives a one-page schedule. It lists every name in the review,
whether it is to be kept or let go and why, the term, the present and new expiry dates and the cost, with a
total for each payer and for the order.
6. Register
The management company keeps the domain register. After each review it records the new dates, terms and
payers, moves names that have expired to the Released sheet, and enters every order line in the renewal log,
including names let go.
/s/ Olga Phillips
/s/ Virginia Hicks
Olga Phillips, President
Virginia Hicks, Secretary
```

## dns\_zones\_2026-09-14.csv

[Open the file](inputs/dns_zones_2026-09-14.csv) · CSV table, 14 KB

| zone | name | type | ttl | priority | value |
|---|---|---|---|---|---|
| benchconcertseries.com | @ | NS | 86400 |   | ns1.ledgerstone-dns.com. |
| benchconcertseries.com | @ | NS | 86400 |   | ns2.ledgerstone-dns.com. |
| benchconcertseries.com | @ | A | 3600 |   | 198.51.100.40 |
| benchconcertseries.com | www | CNAME | 3600 |   | benchconcertseries.com. |
| concertsonthebench.com | @ | NS | 86400 |   | ns1.ledgerstone-dns.com. |
| concertsonthebench.com | @ | NS | 86400 |   | ns2.ledgerstone-dns.com. |
| concertsonthebench.com | @ | A | 3600 |   | 198.51.100.40 |
| concertsonthebench.com | www | CNAME | 3600 |   | concertsonthebench.com. |
| larkspurpool.com | @ | NS | 86400 |   | ns1.ledgerstone-dns.com. |
| larkspurpool.com | @ | NS | 86400 |   | ns2.ledgerstone-dns.com. |
| larkspurpool.com | @ | A | 3600 |   | 198.51.100.40 |
| larkspurpool.com | www | CNAME | 3600 |   | larkspurpool.com. |
| larkspurvillage.vegas | @ | NS | 86400 |   | ns1.ledgerstone-dns.com. |
| larkspurvillage.vegas | @ | NS | 86400 |   | ns2.ledgerstone-dns.com. |
| larkspurvillage.vegas | @ | A | 3600 |   | 198.51.100.40 |
| larkspurvillage.vegas | www | CNAME | 3600 |   | larkspurvillage.vegas. |
| larkspurvillagehoa.com | @ | NS | 86400 |   | ns1.ledgerstone-dns.com. |
| larkspurvillagehoa.com | @ | NS | 86400 |   | ns2.ledgerstone-dns.com. |
| larkspurvillagehoa.com | @ | A | 3600 |   | 203.0.113.24 |
| larkspurvillagehoa.com | www | CNAME | 3600 |   | larkspurvillagehoa.com. |
| larkspurvillagehoa.com | @ | TXT | 3600 |   | google-site-verification=hVx93icmnjbzaAdqWggwn-vhjS3HdcUYGrMjYgwCbMi |
| larkspurvillagehoa.org | @ | NS | 86400 |   | ns1.ledgerstone-dns.com. |
| larkspurvillagehoa.org | @ | NS | 86400 |   | ns2.ledgerstone-dns.com. |
| larkspurvillagehoa.org | @ | A | 3600 |   | 198.51.100.40 |
| larkspurvillagehoa.org | www | CNAME | 3600 |   | larkspurvillagehoa.org. |
| larkspurvillagehoa.org | @ | MX | 3600 | 0 | . |
| larkspurvillagehoa.org | @ | TXT | 3600 |   | v=spf1 -all |
| larkspurvillagehoa.org | \_dmarc | TXT | 3600 |   | v=DMARC1; p=reject |
| larkspurvillagelv.com | @ | NS | 86400 |   | ns1.ledgerstone-dns.com. |
| larkspurvillagelv.com | @ | NS | 86400 |   | ns2.ledgerstone-dns.com. |
| larkspurvillagelv.com | @ | A | 3600 |   | 198.51.100.40 |
| larkspurvillagelv.com | www | CNAME | 3600 |   | larkspurvillagelv.com. |
| terracesattulebench.com | @ | NS | 86400 |   | ns1.ledgerstone-dns.com. |
| terracesattulebench.com | @ | NS | 86400 |   | ns2.ledgerstone-dns.com. |
| terracesattulebench.com | @ | A | 3600 |   | 203.0.113.24 |
| terracesattulebench.com | www | CNAME | 3600 |   | terracesattulebench.com. |
| terracesattulebench.com | @ | MX | 3600 | 0 | terracesattulebench-com.mail.protection.outlook.com. |
| terracesattulebench.com | @ | TXT | 3600 |   | v=spf1 include:spf.protection.outlook.com -all |
| terracesattulebench.com | @ | TXT | 3600 |   | MS=ms56184877 |
| terracesattulebench.com | autodiscover | CNAME | 3600 |   | autodiscover.outlook.com. |
| terracesattulebench.com | \_dmarc | TXT | 3600 |   | v=DMARC1; p=quarantine; rua=mailto:webteam@pinyonwestcm.com |
| terracesattulebench.com | @ | TXT | 3600 |   | google-site-verification=AT8uHdLX3e83hxwy9E4sswT4cMd9dFwmzQXe\_wK5imj |
| terracesattulebench.org | @ | NS | 86400 |   | ns1.ledgerstone-dns.com. |
| terracesattulebench.org | @ | NS | 86400 |   | ns2.ledgerstone-dns.com. |
| terracesattulebench.org | @ | A | 3600 |   | 198.51.100.40 |
| terracesattulebench.org | www | CNAME | 3600 |   | terracesattulebench.org. |
| terracesattulebench.org | @ | MX | 3600 | 0 | . |
| terracesattulebench.org | @ | TXT | 3600 |   | v=spf1 -all |
| terracesattulebench.org | \_dmarc | TXT | 3600 |   | v=DMARC1; p=reject |
| terracestulebench.com | @ | NS | 86400 |   | ns1.ledgerstone-dns.com. |
| terracestulebench.com | @ | NS | 86400 |   | ns2.ledgerstone-dns.com. |
| terracestulebench.com | @ | A | 3600 |   | 198.51.100.40 |
| terracestulebench.com | www | CNAME | 3600 |   | terracestulebench.com. |
| tulebench.com | @ | NS | 86400 |   | ns1.ledgerstone-dns.com. |
| tulebench.com | @ | NS | 86400 |   | ns2.ledgerstone-dns.com. |
| tulebench.com | @ | A | 3600 |   | 198.51.100.40 |
| tulebench.com | www | CNAME | 3600 |   | tulebench.com. |
| tulebench.com | @ | MX | 3600 | 0 | . |
| tulebench.com | @ | TXT | 3600 |   | v=spf1 -all |

… (177 more rows in the original file)

## forwarding\_visits\_2025-09\_to\_2026-08.csv

[Open the file](inputs/forwarding_visits_2025-09_to_2026-08.csv) · CSV table, 5 KB

| host | forwards\_to | type | 2025-09 | 2025-10 | 2025-11 | 2025-12 | 2026-01 | 2026-02 | 2026-03 | 2026-04 | 2026-05 | 2026-06 | 2026-07 | 2026-08 | total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| benchconcertseries.com | https://tulebenchconcerts.com/ | 301 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 2 | 7 | 5 | 3 | 18 |
| www.benchconcertseries.com | https://tulebenchconcerts.com/ | 301 | 1 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 2 | 0 | 3 | 9 |
| concertsonthebench.com | https://tulebenchconcerts.com/ | 301 | 17 | 12 | 0 | 1 | 2 | 5 | 13 | 36 | 65 | 105 | 82 | 64 | 402 |
| www.concertsonthebench.com | https://tulebenchconcerts.com/ | 301 | 9 | 4 | 4 | 2 | 1 | 5 | 7 | 12 | 38 | 45 | 61 | 21 | 209 |
| larkspurpool.com | https://larkspurvillagehoa.com/pool/ | 301 | 10 | 4 | 1 | 0 | 1 | 0 | 1 | 9 | 14 | 22 | 28 | 14 | 104 |
| www.larkspurpool.com | https://larkspurvillagehoa.com/pool/ | 301 | 3 | 2 | 0 | 0 | 2 | 0 | 1 | 5 | 7 | 19 | 10 | 8 | 57 |
| larkspurvillage.vegas | https://larkspurvillagehoa.com/ | 301 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 4 |
| www.larkspurvillage.vegas | https://larkspurvillagehoa.com/ | 301 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| larkspurvillagehoa.org | https://larkspurvillagehoa.com/ | 301 | 1 | 1 | 1 | 0 | 0 | 2 | 0 | 1 | 0 | 0 | 0 | 0 | 6 |
| www.larkspurvillagehoa.org | https://larkspurvillagehoa.com/ | 301 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 3 |
| larkspurvillagelv.com | https://larkspurvillagehoa.com/ | 301 | 8 | 16 | 16 | 5 | 8 | 14 | 8 | 14 | 12 | 13 | 14 | 3 | 131 |
| www.larkspurvillagelv.com | https://larkspurvillagehoa.com/ | 301 | 10 | 5 | 6 | 4 | 6 | 6 | 5 | 9 | 3 | 8 | 9 | 6 | 77 |
| terracesattulebench.org | https://terracesattulebench.com/ | 301 | 1 | 1 | 0 | 2 | 1 | 1 | 1 | 2 | 2 | 1 | 0 | 1 | 13 |
| www.terracesattulebench.org | https://terracesattulebench.com/ | 301 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 2 | 1 | 5 |
| terracestulebench.com | https://terracesattulebench.com/ | 301 | 8 | 5 | 7 | 6 | 10 | 11 | 5 | 9 | 8 | 3 | 4 | 6 | 82 |
| www.terracestulebench.com | https://terracesattulebench.com/ | 301 | 7 | 2 | 6 | 3 | 3 | 3 | 7 | 4 | 4 | 3 | 8 | 1 | 51 |
| tulebench.com | https://tulebench.org/ | 301 | 273 | 279 | 264 | 234 | 260 | 284 | 267 | 286 | 251 | 241 | 282 | 269 | 3190 |
| www.tulebench.com | https://tulebench.org/ | 301 | 135 | 110 | 133 | 131 | 125 | 136 | 137 | 149 | 126 | 156 | 151 | 133 | 1622 |
| tulebench.net | https://tulebench.org/ | 301 | 3 | 0 | 6 | 1 | 0 | 1 | 3 | 2 | 0 | 2 | 5 | 3 | 26 |
| www.tulebench.net | https://tulebench.org/ | 301 | 2 | 0 | 1 | 0 | 1 | 1 | 2 | 2 | 0 | 2 | 0 | 0 | 11 |
| tulebench.us | https://tulebench.org/ | 301 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 9 |
| www.tulebench.us | https://tulebench.org/ | 301 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | 0 | 3 |
| tulebench.vegas | https://tulebench.org/ | 301 | 7 | 8 | 8 | 6 | 6 | 9 | 11 | 7 | 8 | 7 | 6 | 5 | 88 |
| www.tulebench.vegas | https://tulebench.org/ | 301 | 2 | 4 | 5 | 6 | 4 | 6 | 5 | 2 | 3 | 1 | 8 | 6 | 52 |
| tulebencharc.com | https://tulebench.org/architectural-review/ | 301 | 3 | 3 | 7 | 0 | 5 | 4 | 4 | 4 | 7 | 3 | 2 | 7 | 49 |
| www.tulebencharc.com | https://tulebench.org/architectural-review/ | 301 | 2 | 2 | 2 | 4 | 2 | 2 | 2 | 1 | 4 | 1 | 2 | 1 | 25 |
| tulebenchcompliance.com | https://tulebench.org/compliance/ | 301 | 17 | 18 | 21 | 20 | 18 | 11 | 20 | 14 | 20 | 15 | 20 | 18 | 212 |
| www.tulebenchcompliance.com | https://tulebench.org/compliance/ | 301 | 9 | 5 | 7 | 7 | 7 | 12 | 11 | 4 | 9 | 3 | 11 | 11 | 96 |
| tulebenchfoundation.com | https://tulebenchfoundation.org/ | 301 | 17 | 20 | 18 | 19 | 14 | 15 | 20 | 28 | 16 | 18 | 29 | 22 | 236 |
| www.tulebenchfoundation.com | https://tulebenchfoundation.org/ | 301 | 12 | 10 | 11 | 8 | 13 | 13 | 9 | 5 | 4 | 5 | 6 | 13 | 109 |
| tulebenchhoa.com | https://tulebench.org/ | 301 | 124 | 114 | 129 | 120 | 120 | 154 | 136 | 107 | 119 | 125 | 124 | 126 | 1498 |
| www.tulebenchhoa.com | https://tulebench.org/ | 301 | 78 | 68 | 64 | 88 | 72 | 61 | 66 | 58 | 50 | 77 | 61 | 65 | 808 |
| tulebenchhoa.org | https://tulebench.org/ | 301 | 5 | 2 | 0 | 1 | 4 | 1 | 0 | 4 | 1 | 1 | 1 | 7 | 27 |
| www.tulebenchhoa.org | https://tulebench.org/ | 301 | 1 | 0 | 3 | 0 | 2 | 1 | 1 | 2 | 1 | 1 | 1 | 1 | 14 |
| tulebenchlandscape.com | https://tulebench.org/services/landscape/ | 301 | 4 | 11 | 6 | 5 | 5 | 8 | 11 | 1 | 3 | 5 | 8 | 4 | 71 |
| www.tulebenchlandscape.com | https://tulebench.org/services/landscape/ | 301 | 7 | 7 | 4 | 4 | 5 | 4 | 4 | 3 | 6 | 4 | 4 | 6 | 58 |
| tulebenchmaster.com | https://tulebench.org/ | 301 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 2 |
| www.tulebenchmaster.com | https://tulebench.org/ | 301 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| tulebenchmaster.org | https://tulebench.org/ | 301 | 0 | 0 | 2 | 0 | 1 | 1 | 0 | 0 | 0 | 2 | 0 | 0 | 6 |
| www.tulebenchmaster.org | https://tulebench.org/ | 301 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 2 |
| tulebenchpay.com | https://tulebench.org/pay/ | 301 | 317 | 332 | 357 | 342 | 312 | 326 | 304 | 322 | 298 | 339 | 328 | 327 | 3904 |
| www.tulebenchpay.com | https://tulebench.org/pay/ | 301 | 122 | 111 | 121 | 126 | 112 | 102 | 122 | 127 | 114 | 113 | 100 | 107 | 1377 |
| tulebenchpool.com | https://tulebench.org/amenities/pools/ | 301 | 138 | 47 | 16 | 10 | 20 | 13 | 56 | 101 | 206 | 277 | 326 | 34 | 1244 |
| www.tulebenchpool.com | https://tulebench.org/amenities/pools/ | 301 | 58 | 16 | 6 | 7 | 6 | 12 | 22 | 52 | 127 | 171 | 174 | 20 | 671 |
| tulebenchterraces.com | https://terracesattulebench.com/ | 301 | 22 | 26 | 29 | 22 | 24 | 26 | 17 | 20 | 20 | 21 | 20 | 21 | 268 |
| www.tulebenchterraces.com | https://terracesattulebench.com/ | 301 | 8 | 11 | 18 | 11 | 16 | 8 | 15 | 10 | 10 | 14 | 10 | 18 | 149 |
| tulebenchvote.com | https://tulebench.org/governance/bylaws-2023/ | 301 | 1 | 1 | 3 | 0 | 1 | 2 | 2 | 0 | 0 | 1 | 3 | 1 | 15 |
| www.tulebenchvote.com | https://tulebench.org/governance/bylaws-2023/ | 301 | 0 | 0 | 3 | 0 | 2 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 7 |
| tulebenchwater.com | https://tulebench.org/services/turf-conversion/ | 301 | 11 | 11 | 16 | 23 | 9 | 19 | 7 | 18 | 21 | 21 | 8 | 9 | 173 |
| www.tulebenchwater.com | https://tulebench.org/services/turf-conversion/ | 301 | 14 | 7 | 4 | 7 | 3 | 3 | 9 | 4 | 11 | 11 | 8 | 10 | 91 |

## ledgerstone\_portfolio\_2026-09-14.csv

[Open the file](inputs/ledgerstone_portfolio_2026-09-14.csv) · CSV table, 9 KB

| domain | folder | status | registry\_status | created\_utc | expires\_utc | auto\_renew | whois\_privacy | registrant\_org | notice\_email | nameservers | account\_note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| benchconcertseries.com | Master | Active | clientTransferProhibited | 2018-03-12T02:35:07Z | 2027-03-12T02:35:07Z | ON | ON | Tule Bench Master Association | domains@pinyonwestcm.com | ns1.ledgerstone-dns.com ns2.ledgerstone-dns.com |   |
| concertsonthebench.com | Master | Active | clientTransferProhibited | 2018-03-12T18:46:22Z | 2027-03-12T18:46:22Z | ON | ON | Tule Bench Master Association | domains@pinyonwestcm.com | ns1.ledgerstone-dns.com ns2.ledgerstone-dns.com |   |
| larkspurpool.com | Larkspur | Active | clientTransferProhibited | 2019-09-12T13:07:24Z | 2027-09-12T13:07:24Z | ON | ON | Tule Bench Master Association | domains@pinyonwestcm.com | ns1.ledgerstone-dns.com ns2.ledgerstone-dns.com |   |
| larkspurvillage.vegas | Larkspur | Active | clientTransferProhibited | 2016-10-30T03:53:57Z | 2026-10-30T03:53:57Z | ON | ON | Tule Bench Master Association | domains@pinyonwestcm.com | ns1.ledgerstone-dns.com ns2.ledgerstone-dns.com |   |
| larkspurvillagehoa.com | Larkspur | Active | clientTransferProhibited | 2012-02-27T20:07:41Z | 2027-02-27T20:07:41Z | ON | ON | Tule Bench Master Association | domains@pinyonwestcm.com | ns1.ledgerstone-dns.com ns2.ledgerstone-dns.com |   |
| larkspurvillagehoa.org | Larkspur | Active | clientTransferProhibited | 2012-02-27T05:23:47Z | 2027-02-27T05:23:47Z | ON | ON | Tule Bench Master Association | domains@pinyonwestcm.com | ns1.ledgerstone-dns.com ns2.ledgerstone-dns.com |   |
| larkspurvillagelv.com | Larkspur | Active | clientTransferProhibited | 2013-11-06T04:03:51Z | 2026-11-06T04:03:51Z | OFF | ON | Tule Bench Master Association | domains@pinyonwestcm.com | ns1.ledgerstone-dns.com ns2.ledgerstone-dns.com |   |
| terracesattulebench.com | Terraces | Active | clientTransferProhibited | 2010-12-19T15:18:29Z | 2026-12-19T15:18:29Z | ON | ON | Tule Bench Master Association | domains@pinyonwestcm.com | ns1.ledgerstone-dns.com ns2.ledgerstone-dns.com |   |
| terracesattulebench.org | Terraces | Active | clientTransferProhibited | 2010-12-19T10:47:54Z | 2026-12-19T10:47:54Z | ON | ON | Tule Bench Master Association | domains@pinyonwestcm.com | ns1.ledgerstone-dns.com ns2.ledgerstone-dns.com |   |
| terracestulebench.com | Terraces | Expired - grace | autoRenewPeriod clientHold clientTransferProhibited | 2012-08-29T10:04:47Z | 2026-08-29T10:04:47Z | ON | ON | Tule Bench Master Association | domains@pinyonwestcm.com | ns1.ledgerstone-dns.com ns2.ledgerstone-dns.com | PAYMENT DECLINED 2026-04-02 order LS-2604-20917 |
| tulebench.com | Master | Active | clientTransferProhibited | 2006-11-19T08:08:18Z | 2026-11-19T08:08:18Z | ON | ON | Tule Bench Master Association | domains@pinyonwestcm.com | ns1.ledgerstone-dns.com ns2.ledgerstone-dns.com |   |
| tulebench.net | Master | Active | clientTransferProhibited | 2006-11-19T09:03:35Z | 2026-11-19T09:03:35Z | ON | ON | Tule Bench Master Association | domains@pinyonwestcm.com | ns1.ledgerstone-dns.com ns2.ledgerstone-dns.com |   |
| tulebench.org | Master | Active | clientTransferProhibited | 2006-02-11T12:17:04Z | 2028-02-11T12:17:04Z | ON | ON | Tule Bench Master Association | domains@pinyonwestcm.com | ns1.ledgerstone-dns.com ns2.ledgerstone-dns.com |   |
| tulebench.us | Master | Active | clientTransferProhibited | 2009-02-03T23:59:59Z | 2027-02-03T23:59:59Z | ON | N/A | Tule Bench Master Association | domains@pinyonwestcm.com | ns1.ledgerstone-dns.com ns2.ledgerstone-dns.com |   |
| tulebench.vegas | Master | Active | clientTransferProhibited | 2015-01-22T00:39:43Z | 2027-01-22T00:39:43Z | ON | ON | Tule Bench Master Association | domains@pinyonwestcm.com | ns1.ledgerstone-dns.com ns2.ledgerstone-dns.com |   |
| tulebenchalerts.com | Master | Active | clientTransferProhibited | 2019-03-08T06:15:51Z | 2027-03-08T06:15:51Z | ON | ON | Tule Bench Master Association | domains@pinyonwestcm.com | ns1.ledgerstone-dns.com ns2.ledgerstone-dns.com |   |
| tulebencharc.com | Master | Active | clientTransferProhibited | 2017-12-02T22:32:52Z | 2026-12-02T22:32:52Z | ON | ON | Tule Bench Master Association | domains@pinyonwestcm.com | ns1.ledgerstone-dns.com ns2.ledgerstone-dns.com |   |
| tulebenchboard.org | Master | Active | clientTransferProhibited | 2017-05-06T10:03:37Z | 2029-05-06T10:03:37Z | ON | ON | Tule Bench Master Association | domains@pinyonwestcm.com | ns1.ledgerstone-dns.com ns2.ledgerstone-dns.com |   |
| tulebenchcompliance.com | Master | Active | clientTransferProhibited | 2018-06-21T04:49:20Z | 2027-06-21T04:49:20Z | ON | ON | Tule Bench Master Association | domains@pinyonwestcm.com | ns1.ledgerstone-dns.com ns2.ledgerstone-dns.com |   |
| tulebenchconcerts.com | Master | Active | clientTransferProhibited | 2018-03-12T09:40:57Z | 2027-03-12T09:40:57Z | ON | ON | Tule Bench Master Association | domains@pinyonwestcm.com | ns1.ledgerstone-dns.com ns2.ledgerstone-dns.com |   |
| tulebenchevents.com | Master | Active | clientTransferProhibited | 2014-10-27T12:41:43Z | 2026-10-27T12:41:43Z | OFF | ON | Tule Bench Master Association | domains@pinyonwestcm.com | ns1.ledgerstone-dns.com ns2.ledgerstone-dns.com |   |
| tulebenchfoundation.com | Foundation | Active | clientTransferProhibited | 2014-12-11T03:30:29Z | 2026-12-11T03:30:29Z | ON | ON | Tule Bench Master Association | domains@pinyonwestcm.com | ns1.ledgerstone-dns.com ns2.ledgerstone-dns.com |   |
| tulebenchfoundation.org | Foundation | Active | clientTransferProhibited | 2014-12-11T02:58:21Z | 2026-12-11T02:58:21Z | ON | ON | Tule Bench Master Association | domains@pinyonwestcm.com | ns1.ledgerstone-dns.com ns2.ledgerstone-dns.com |   |
| tulebenchgate.com | Master | Active | clientTransferProhibited | 2020-09-26T15:43:11Z | 2026-09-26T15:43:11Z | ON | ON | Tule Bench Master Association | domains@pinyonwestcm.com | ns1.ledgerstone-dns.com ns2.ledgerstone-dns.com | PAYMENT DECLINED 2026-04-02 order LS-2604-20917 |
| tulebenchgives.org | Foundation | Active | clientTransferProhibited | 2016-11-14T23:54:40Z | 2028-11-14T23:54:40Z | ON | ON | Tule Bench Master Association | domains@pinyonwestcm.com | ns1.ledgerstone-dns.com ns2.ledgerstone-dns.com |   |
| tulebenchhoa.com | Master | Active | clientTransferProhibited | 2008-10-14T08:45:31Z | 2026-10-14T08:45:31Z | ON | ON | Tule Bench Master Association | domains@pinyonwestcm.com | ns1.ledgerstone-dns.com ns2.ledgerstone-dns.com |   |
| tulebenchhoa.org | Master | Active | clientTransferProhibited | 2008-10-14T23:39:18Z | 2026-10-14T23:39:18Z | ON | ON | Tule Bench Master Association | domains@pinyonwestcm.com | ns1.ledgerstone-dns.com ns2.ledgerstone-dns.com |   |
| tulebenchlandscape.com | Master | Active | clientTransferProhibited | 2018-03-19T17:31:10Z | 2027-03-19T17:31:10Z | ON | ON | Tule Bench Master Association | domains@pinyonwestcm.com | ns1.ledgerstone-dns.com ns2.ledgerstone-dns.com |   |
| tulebenchliving.com | Master | Active | clientTransferProhibited | 2015-08-14T12:22:37Z | 2027-08-14T12:22:37Z | ON | ON | Tule Bench Master Association | domains@pinyonwestcm.com | ns1.ledgerstone-dns.com ns2.ledgerstone-dns.com |   |
| tulebenchmaster.com | Master | Active | clientTransferProhibited | 2011-01-09T23:33:53Z | 2027-01-09T23:33:53Z | ON | ON | Tule Bench Master Association | domains@pinyonwestcm.com | ns1.ledgerstone-dns.com ns2.ledgerstone-dns.com |   |
| tulebenchmaster.org | Master | Active | clientTransferProhibited | 2011-01-09T22:29:01Z | 2027-01-09T22:29:01Z | ON | ON | Tule Bench Master Association | domains@pinyonwestcm.com | ns1.ledgerstone-dns.com ns2.ledgerstone-dns.com |   |
| tulebenchnews.com | Master | Active | clientTransferProhibited | 2013-12-15T10:34:24Z | 2026-12-15T10:34:24Z | ON | ON | Tule Bench Master Association | domains@pinyonwestcm.com | ns1.ledgerstone-dns.com ns2.ledgerstone-dns.com |   |
| tulebenchpay.com | Master | Active | clientTransferProhibited | 2016-07-02T14:22:39Z | 2027-07-02T14:22:39Z | ON | ON | Tule Bench Master Association | domains@pinyonwestcm.com | ns1.ledgerstone-dns.com ns2.ledgerstone-dns.com |   |
| tulebenchpool.com | Master | Redemption | redemptionPeriod pendingDelete | 2016-08-05T11:52:28Z | 2026-08-05T11:52:28Z | ON | ON | Tule Bench Master Association | domains@pinyonwestcm.com | ns1.ledgerstone-dns.com ns2.ledgerstone-dns.com | PAYMENT DECLINED 2026-04-02 order LS-2604-20917 |
| tulebenchreccenter.com | Master | Active | clientTransferProhibited | 2026-04-20T14:18:26Z | 2027-04-20T14:18:26Z | ON | ON | Tule Bench Master Association | domains@pinyonwestcm.com | ns1.ledgerstone-dns.com ns2.ledgerstone-dns.com | reg 4/20 for rec center opening site |
| tulebenchscholars.org | Foundation | Active | clientTransferProhibited | 2026-05-11T14:52:03Z | 2027-05-11T14:52:03Z | ON | ON | Tule Bench Master Association | domains@pinyonwestcm.com | ns1.ledgerstone-dns.com ns2.ledgerstone-dns.com | reg 5/11 for scholarship applications (J. Gilbert) |
| tulebenchterraces.com | Terraces | Active | clientTransferProhibited | 2012-01-30T07:43:35Z | 2027-01-30T07:43:35Z | ON | ON | Tule Bench Master Association | domains@pinyonwestcm.com | ns1.ledgerstone-dns.com ns2.ledgerstone-dns.com |   |
| tulebenchvote.com | Master | Active | clientTransferProhibited | 2023-02-20T08:20:32Z | 2027-02-20T08:20:32Z | OFF | ON | Tule Bench Master Association | domains@pinyonwestcm.com | ns1.ledgerstone-dns.com ns2.ledgerstone-dns.com |   |
| tulebenchwater.com | Master | Active | clientTransferProhibited | 2021-11-30T12:05:53Z | 2026-11-30T12:05:53Z | ON | ON | Tule Bench Master Association | domains@pinyonwestcm.com | ns1.ledgerstone-dns.com ns2.ledgerstone-dns.com |   |
