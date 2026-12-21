# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## OPS-114\_cylinder\_balance\_and\_rent\_rules.docx

[Open the file](inputs/OPS-114_cylinder_balance_and_rent_rules.docx) · Word document, 38 KB

**Blackland Gas & Welding Supply**

**Cylinder Balance and Rent Rules**

OPS-114, revision 3, February 6, 2026. Owner: Helen Yoshida, VP Operations. Applies to CylTrack from go-live on January 2, 2026.

#### 1. What we track

Every company-owned cylinder at a customer site is on that customer’s balance until it comes back, is sold, or is written off on a lost and damaged (LD) form. The opening balances are the year-end count of December 31, 2025.

A cradle is delivered and returned as one unit. For rent it is the number of cylinders in it.

#### 2. Tickets and handheld lines

Drivers scan each delivery and return on a handheld. Each line has the handheld’s counter and the time of the scan. Handhelds and the sync service keep time in UTC.

- A handheld that gets no answer sends the line again.

- Until the customer signs, the driver can correct a quantity. The corrected line goes out again with the same counter and the same scan time. The last copy we receive is the one that counts.

- One ticket can have more than one line for the same item, if the driver scanned it in two lots.

- A void cancels the whole ticket. It does not matter when the void arrives or what arrives after it.

- Lines sit on the handheld until it connects. A line that arrives late still counts on the day it was scanned.

- A line for an account we do not have on file is held and listed for the branch. It is posted when the branch has confirmed the account from the signed ticket.

What the handheld sent is our record of what the driver did. Those lines are not changed or removed.

#### 3. The day a movement counts

A movement counts on the calendar day of the scan, by the clock at the branch that serves the account. Night drops at hospitals are ordinary movements and follow the same rule.

#### 4. Rent

Rent is charged for each day on the cylinders the customer holds at the end of that day. A cylinder delivered and returned the same day is not charged. The day of delivery is charged and the day of return is not.

For each customer and gas group, for each day:

- start with the closing balance, all items in the gas group together

- take off the cylinders on lease that day, all of the customer’s leases for that gas group

- if the result is below zero, charge for none

- multiply by the daily rate in force that day.

The month’s charge for a gas group is the sum of its days. There is no monthly minimum.

#### 5. Rates

A contract rate for the customer and gas group applies while it is in force. Otherwise the list rate applies. If two rates of the same kind are in force on one day, the one with the later start date applies.

#### 6. Closed accounts

An account closed to sales still owes rent on what it holds until the last cylinder is back. Chase the cylinders first.

#### 7. Corrections to the books

The ledger is append-only. A posted row is never changed or deleted. A wrong row is reversed by a new row of type REV that points to it, and the right movement is then posted.

In an open month the correction carries the date of the movement it corrects. If that date falls in a closed month, the correction is dated the first day of the earliest open month.

Branch managers and cylinder control may key adjustments (type ADJ) for losses, damage, sales of cylinders, transfers between accounts and cylinders found. The note says why and gives the form, invoice or ticket number.

#### 8. Tyler accounts

The accounts that came with Piney Woods Welding Supply in September 2025 keep their five-digit numbers, with the leading zeros. Some of them are the same as a Blackland number apart from the zeros. They are different customers. Tyler handhelds serve Tyler accounts only, and no other branch serves them.

#### 9. Site counts

Branch operations counts a sample of accounts at each quarter end. A count is what was on site when the crew was there. Differences are explained before anything is keyed. A difference nobody can explain stays open on the count sheet, and cylinder control follows it up with the customer.

#### Daily list rates at revision date

| Gas group | Covers                      | Per cylinder per day                    |
|-----------|-----------------------------|-----------------------------------------|
| OXY       | Oxygen S, K, 12-pack cradle | \$0.24                                  |
| ACET      | Acetylene MC, \#4, \#5      | \$0.29, then \$0.33 from March 16, 2026 |
| ARG       | Argon S, K                  | \$0.26                                  |
| MIX       | 75/25 argon/CO2 S, K        | \$0.26                                  |
| NIT       | Nitrogen K, 12-pack cradle  | \$0.24                                  |
| CO2       | Carbon dioxide 50 lb        | \$0.22                                  |
| HEL       | Helium K                    | \$0.38, then \$0.45 from March 16, 2026 |
| MED       | Medical oxygen E, H         | \$0.21                                  |

## RE\_rent\_disputes.eml

[Open the file](inputs/RE_rent_disputes.eml) · email, 3 KB

```
From: Nancy Wang <nwang@blacklandgws.com>
To: Leilani Howell <lhowell@blacklandgws.com>, Scott Richards <srichards@blacklandgws.com>
Cc: Samuel Snyder <ssnyder@blacklandgws.com>
Date: Thu, 02 Apr 2026 11:26:40 -0500
Subject: RE: rent disputes - Feb invoices and March draft

Leilani, Scott,

My side of it.

January and February are closed. The invoices are in the GL and they stay as they went out.

If we overbilled a customer in a closed month, the customer gets all of it back as a credit on the March invoice. One line per customer per month, all gas groups netted. Each month stands on its own. Less anything Leilani has already credited.

If we underbilled a customer in a closed month, we eat it. No back-billing. Send me the list so I can see what it cost.

March goes out at whatever is right, up or down.

And no entries to make a count agree unless someone can tell me where the cylinder went.

Nancy

Nancy Wang, Controller
Blackland Gas & Welding Supply


-----Original Message-----
From: Leilani Howell
Sent: Thursday, April 2, 2026 9:18 AM
To: Scott Richards
Cc: Nancy Wang; Samuel Snyder
Subject: rent disputes - Feb invoices and March draft

Scott,

These are the ones I have open. All of them have seen the March draft because I sent it to them when they called.

1. Cedar Crest Fabrication, 412. Billed for 16 #4 acetylene from 3/5. He says 4 came that day, once, and he has the ticket (D-40259).

2. Trinity Forge & Ornamental, 417. Billed for argon K since the end of February. He has never had argon K in the shop. Bernice already took some oxygen off him that was not his either.

3. Harwood Steel Erectors, 893. They say 6 oxygen K came on 3/11, not 12. Monique agreed and took 6 off on the 16th. They now want the five days before that credited too.

4. Oak Cliff Regional Surgical Center, 1042. They lease 22 medical oxygen and say we have billed them as if the leases were not there, every month since January. I gave them CM-0219 for $61.40 against February to keep them paying. They are not happy with it.

5. Red Oak Boiler & Tank, 661. Sent back 10 argon K on 2/24, our driver signed for them, W-50869. Still on the February invoice and the March draft.

6. Pecan Grove Metalworks, 774. Contract price on 75/25 is .21 and the draft has .25. They want the whole month at .21.

CM-0219 is the only rent credit I have issued this year.

What do I tell them?

Leilani Howell
Accounts Receivable
```

## branch\_count\_2026-03-31.xlsx

[Open the file](inputs/branch_count_2026-03-31.xlsx) · Excel workbook, 10 KB

**Sheet: Mar 31**

| Customer site count - cylinders |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Tuesday 3/31/2026    all branches, sample accounts |   |   |   |   |   |   |   |   |
| Fulls and empties on site. Time is when the crew started at the account (branch clock). Screen = CylTrack counter screen printed before crews left. |   |   |   |   |   |   |   |   |
| Branch | Acct | Customer | Item | Counted | Time | By | Remarks | Screen |
| DAL | 1031 | Kaufman Dialysis | NI-K | 5 | 06:50 | BM |   | 5 |
| DAL | 1042 | Oak Cliff Regional Surgical Center | MO-E | 26 | 07:08 | BM |   | 26 |
| DAL | 1042 | Oak Cliff Regional Surgical Center | MO-H | 9 |   |   |   | 9 |
| DAL | 1075 | Cedar Hill Sign Co. | AC-4 | 17 | 07:20 | BM |   | 17 |
| DAL | 1075 | Cedar Hill Sign Co. | NI-K | 6 |   |   |   | 6 |
| DAL | 1075 | Cedar Hill Sign Co. | OX-K | 19 |   |   |   | 19 |
| DAL | 1204 | Rhome Structural | AR-K | 21 | 07:31 | BM |   | 21 |
| DAL | 1204 | Rhome Structural | OX-C12 | 12 |   |   | 1 cradle, counted bottles | 1 |
| DAL | 1204 | Rhome Structural | OX-S | 23 |   |   |   | 23 |
| DAL | 1206 | Commerce Street Scenic | AR-S | 13 | 07:48 | BM | same yard as 1207, counted together | 8 |
| DAL | 1206 | Commerce Street Scenic | OX-S | 10 |   |   | same | 6 |
| DAL | 1373 | Regal Row Stainless | AR-K | 15 | 08:07 | BM |   | 11 |
| DAL | 1373 | Regal Row Stainless | MX-K | 6 |   |   |   | 6 |
| DAL | 1389 | Justin Muffler &amp; Brake | AR-S | 2 | 08:26 | BM |   | 2 |
| DAL | 1389 | Justin Muffler &amp; Brake | NI-K | 10 |   |   |   | 14 |
| DAL | 1389 | Justin Muffler &amp; Brake | OX-S | 2 |   |   |   | 3 |
| DAL | 1428 | Caddo Steel | AC-MC | 6 | 08:43 | BM |   | 6 |
| DAL | 1428 | Caddo Steel | AR-K | 6 |   |   |   | 6 |
| DAL | 1428 | Caddo Steel | MX-S | 7 |   |   |   | 7 |
| DAL | 1428 | Caddo Steel | OX-K | 10 |   |   |   | 10 |
| DAL | 1442 | Buckner Mechanical | AR-S | 14 | 08:52 | BM |   | 14 |
| DAL | 1442 | Buckner Mechanical | CO-50 | 3 |   |   |   | 3 |
| DAL | 1450 | Pioneer Boiler &amp; Tank | MX-K | 5 | 09:05 | BM |   | 3 |
| DAL | 1450 | Pioneer Boiler &amp; Tank | MX-S | 25 |   |   |   | 19 |
| DAL | 178 | Seagoville Sign Co. | AC-MC | 13 | 09:14 | BM |   | 26 |
| DAL | 178 | Seagoville Sign Co. | OX-K | 6 |   |   |   | 6 |
| DAL | 412 | Cedar Crest Fabrication | AC-4 | 10 | 09:30 | BM |   | 14 |
| DAL | 412 | Cedar Crest Fabrication | OX-K | 10 |   |   |   | 10 |
| DAL | 417 | Trinity Forge &amp; Ornamental | AC-MC | 3 | 09:41 | BM |   | 3 |
| DAL | 417 | Trinity Forge &amp; Ornamental | AR-K | 0 |   |   |   | 5 |
| DAL | 417 | Trinity Forge &amp; Ornamental | OX-K | 0 |   |   |   | 0 |
| DAL | 417 | Trinity Forge &amp; Ornamental | OX-S | 4 |   |   |   | 4 |
| DAL | 710 | Bonham Home Health | MO-E | 10 | 10:02 | BM |   | 17 |
| DAL | 848 | Creekside Steel | AC-MC | 15 | 10:14 | BM |   | 15 |
| DAL | 848 | Creekside Steel | MX-S | 13 |   |   |   | 13 |
| DAL | 887 | Sunnyvale Auto Body | OX-S | 5 | 10:31 | BM |   | 1 |
| DAL | 893 | Harwood Steel Erectors | AC-4 | 7 | 10:46 | BM |   | 7 |
| DAL | 893 | Harwood Steel Erectors | OX-K | 21 |   |   |   | 15 |
| GAR | 1137 | Walnut Hill Mechanical | AC-4 | 2 | 11:25 | BM |   | 2 |
| GAR | 1288 | Arapaho Road Mechanical | NI-K | 14 | 11:39 | BM | counted twice | 17 |
| GAR | 1288 | Arapaho Road Mechanical | OX-S | 4 |   |   |   | 6 |
| GAR | 318 | Big Sandy Equipment | MX-S | 9 | 11:53 | BM |   | 9 |
| GAR | 318 | Big Sandy Equipment | OX-K | 15 |   |   |   | 15 |
| GAR | 961 | Kessler Sign Co. | OX-K | 14 | 12:03 | BM |   | 14 |
| FTW | 1000 | Buckner Pipe Services | AC-5 | 7 | 08:10 | ME |   | 7 |
| FTW | 1000 | Buckner Pipe Services | AR-S | 4 |   |   |   | 4 |
| FTW | 1000 | Buckner Pipe Services | OX-S | 4 |   |   |   | 4 |
| FTW | 1015 | Belknap Trailer Repair | AC-4 | 1 | 08:27 | ME |   | 1 |
| FTW | 1015 | Belknap Trailer Repair | OX-K | 2 |   |   |   | 2 |
| FTW | 1186 | Bluebonnet Muffler &amp; Brake | AC-5 | 18 | 08:48 | ME |   | 24 |
| FTW | 1305 | Crockett Veterinary Hospital | CO-50 | 7 | 09:01 | ME |   | 7 |
| FTW | 1305 | Crockett Veterinary Hospital | MO-E | 10 |   |   |   | 10 |
| FTW | 1305 | Crockett Veterinary Hospital | MO-H | 14 |   |   |   | 14 |
| FTW | 1305 | Crockett Veterinary Hospital | NI-K | 7 |   |   |   | 7 |
| FTW | 524 | Duncan Pipe Services | AC-5 | 7 | 09:18 | ME |   | 7 |
| FTW | 524 | Duncan Pipe Services | AR-K | 2 |   |   |   | 2 |

… (34 more rows in the original file)

## count\_and\_manual\_entries.eml

[Open the file](inputs/count_and_manual_entries.eml) · email, 2 KB

```
From: Monique Evans <mevans@blacklandgws.com>
To: Samuel Snyder <ssnyder@blacklandgws.com>
Cc: Scott Richards <srichards@blacklandgws.com>, Bernice Mendoza <bmendoza@blacklandgws.com>
Date: Wed, 01 Apr 2026 17:03:12 -0500
Subject: 3/31 count and the entries we keyed

Samuel,

Count sheet is on the share, branch_count_2026-03-31.xlsx. 38 accounts. Crews went out with the counter screen printed first thing that morning, so the Screen column is what the system said before they left.

Scott said you would ask about the hand entries. When a customer calls about a ticket that is on there twice, I take it off and put the ticket number in the note. Katherine does her own in El Paso. Bernice did the one at Trinity. We only did the ones that called.

Three you might wonder about:

Harwood Steel, two tickets for 6 oxygen K on the 11th. Same customer, same truck, same day, so I took one off.

Big Sandy, G-52540. I took 3 off. Two for the double and one they told me they lost, LD 2291. We billed them the replacement.

Arapaho Road Mechanical is 3 nitrogen short of the screen. Bernice counted it twice. They do not know and neither do we.

The rest of the hand entries are the usual, lost and damaged, sales, transfers.

If it is easier I can key everything on the sheet to match the count and we start April clean. Say the word.

Monique Evans
Branch Operations Manager
```

## cyljob.log

[Open the file](inputs/cyljob.log) · log, 12 KB

```
2026-01-03 01:30:02 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-01-03 01:30:02 cyl01 INFO  batch 1 ok read=165 posted=162
2026-01-04 01:30:03 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-01-04 01:30:03 cyl01 INFO  batch 2 ok read=27 posted=27
2026-01-05 01:30:07 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-01-05 01:30:07 cyl01 INFO  batch 3 ok read=2 posted=1
2026-01-06 01:30:01 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-01-06 01:30:01 cyl01 INFO  batch 4 ok read=165 posted=165
2026-01-07 01:30:02 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-01-07 01:30:02 cyl01 INFO  batch 5 ok read=156 posted=156
2026-01-08 01:30:01 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-01-08 01:30:01 cyl01 INFO  batch 6 ok read=147 posted=145
2026-01-09 01:30:09 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-01-09 01:30:09 cyl01 INFO  batch 7 ok read=137 posted=134
2026-01-10 01:30:08 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-01-10 01:30:08 cyl01 INFO  batch 8 ok read=138 posted=137
2026-01-11 01:30:04 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-01-11 01:30:04 cyl01 INFO  batch 9 ok read=37 posted=36
2026-01-12 01:30:01 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-01-12 01:30:01 cyl01 INFO  batch 10 ok read=1 posted=0
2026-01-13 01:30:01 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-01-13 01:30:01 cyl01 INFO  batch 11 ok read=176 posted=173
2026-01-14 01:30:03 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-01-14 01:30:03 cyl01 INFO  batch 12 ok read=190 posted=187
2026-01-15 01:30:07 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-01-15 01:30:07 cyl01 INFO  batch 13 ok read=137 posted=136
2026-01-16 01:30:08 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-01-16 01:30:08 cyl01 INFO  batch 14 ok read=167 posted=165
2026-01-17 01:30:09 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-01-17 01:30:09 cyl01 INFO  batch 15 ok read=166 posted=161
2026-01-18 01:30:06 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-01-18 01:30:06 cyl01 INFO  batch 16 ok read=35 posted=33
2026-01-19 01:30:01 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-01-19 01:30:01 cyl01 INFO  batch 17 ok read=1 posted=0
2026-01-20 01:30:05 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-01-20 01:30:05 cyl01 INFO  batch 18 ok read=130 posted=129
2026-01-21 01:30:09 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-01-21 01:30:09 cyl01 INFO  batch 19 ok read=156 posted=155
2026-01-22 01:30:07 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-01-22 01:30:07 cyl01 INFO  batch 20 ok read=149 posted=147
2026-01-23 01:30:09 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-01-23 01:30:09 cyl01 INFO  batch 21 ok read=135 posted=133
2026-01-24 01:30:09 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-01-24 01:30:09 cyl01 INFO  batch 22 ok read=127 posted=124
2026-01-25 01:30:03 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-01-25 01:30:03 cyl01 INFO  batch 23 ok read=34 posted=33
2026-01-26 01:30:04 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-01-26 01:30:04 cyl01 INFO  batch 24 ok read=6 posted=5
2026-01-27 01:30:04 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-01-27 01:30:04 cyl01 INFO  batch 25 ok read=174 posted=171
2026-01-28 01:30:02 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-01-28 01:30:02 cyl01 INFO  batch 26 ok read=129 posted=126
2026-01-29 01:30:05 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-01-29 01:30:05 cyl01 INFO  batch 27 ok read=148 posted=148
2026-01-30 01:30:07 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-01-30 01:30:07 cyl01 INFO  batch 28 ok read=154 posted=153
2026-01-31 01:30:04 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-01-31 01:30:04 cyl01 INFO  batch 29 ok read=178 posted=178
2026-02-01 01:30:09 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-02-01 01:30:09 cyl01 INFO  batch 30 ok read=43 posted=42
2026-02-02 01:30:07 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-02-02 01:30:07 cyl01 INFO  batch 31 ok read=0 posted=0
2026-02-02 09:14:07 cyl01 INFO  rent 2026-01 draft lines=558 total=42324.79
2026-02-03 01:30:07 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-02-03 01:30:07 cyl01 INFO  batch 32 ok read=185 posted=180
2026-02-03 08:41:01 cyl01 INFO  rent 2026-01 draft lines=558 total=42324.79
2026-02-03 16:20:01 cyl01 INFO  close 2026-01 done
2026-02-04 01:30:05 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-02-04 01:30:05 cyl01 INFO  batch 33 ok read=132 posted=131
2026-02-05 01:30:09 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-02-05 01:30:09 cyl01 INFO  batch 34 ok read=123 posted=119
2026-02-06 01:30:09 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-02-06 01:30:09 cyl01 INFO  batch 35 ok read=166 posted=163
2026-02-07 01:30:01 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-02-07 01:30:01 cyl01 INFO  batch 36 ok read=146 posted=139
2026-02-08 01:30:06 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-02-08 01:30:06 cyl01 INFO  batch 37 ok read=29 posted=27
2026-02-09 01:30:09 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-02-09 01:30:09 cyl01 INFO  batch 38 ok read=0 posted=0
2026-02-10 01:30:01 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-02-10 01:30:01 cyl01 INFO  batch 39 ok read=149 posted=146
2026-02-11 01:30:08 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-02-11 01:30:08 cyl01 INFO  batch 40 ok read=159 posted=158
2026-02-12 01:30:08 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-02-12 01:30:08 cyl01 INFO  batch 41 ok read=161 posted=160
2026-02-13 01:30:04 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-02-13 01:30:04 cyl01 INFO  batch 42 ok read=140 posted=140
2026-02-14 01:30:08 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-02-14 01:30:08 cyl01 INFO  batch 43 ok read=208 posted=207
2026-02-15 01:30:01 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-02-15 01:30:01 cyl01 INFO  batch 44 ok read=38 posted=38
2026-02-16 01:30:05 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-02-16 01:30:05 cyl01 INFO  batch 45 ok read=1 posted=0
2026-02-17 01:30:04 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-02-17 01:30:04 cyl01 INFO  batch 46 ok read=140 posted=136
2026-02-18 01:30:08 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-02-18 01:30:08 cyl01 INFO  batch 47 ok read=152 posted=151
2026-02-19 01:30:02 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-02-19 01:30:02 cyl01 INFO  batch 48 ok read=178 posted=172
2026-02-20 01:30:07 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-02-20 01:30:07 cyl01 INFO  batch 49 ok read=114 posted=113
2026-02-21 01:30:01 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-02-21 01:30:01 cyl01 INFO  batch 50 ok read=159 posted=152
2026-02-22 01:30:04 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-02-22 01:30:04 cyl01 INFO  batch 51 ok read=40 posted=40
2026-02-23 01:30:04 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-02-23 01:30:04 cyl01 INFO  batch 52 ok read=0 posted=0
2026-02-24 01:30:03 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-02-24 01:30:03 cyl01 INFO  batch 53 ok read=153 posted=146
2026-02-25 01:30:03 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-02-25 01:30:03 cyl01 INFO  batch 54 ok read=140 posted=135
2026-02-26 01:30:02 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-02-26 01:30:02 cyl01 INFO  batch 55 ok read=130 posted=126
2026-02-27 01:30:04 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-02-27 01:30:04 cyl01 INFO  batch 56 ok read=149 posted=138
2026-02-28 01:30:08 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-02-28 01:30:08 cyl01 INFO  batch 57 ok read=137 posted=137
2026-03-01 01:30:04 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-03-01 01:30:04 cyl01 INFO  batch 58 ok read=52 posted=48
2026-03-02 01:30:08 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-03-02 01:30:08 cyl01 INFO  batch 59 ok read=2 posted=2
2026-03-02 09:14:09 cyl01 INFO  rent 2026-02 draft lines=558 total=38977.33
2026-03-03 01:30:05 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-03-03 01:30:05 cyl01 INFO  batch 60 ok read=174 posted=163
2026-03-03 08:41:02 cyl01 INFO  rent 2026-02 draft lines=558 total=38977.33
2026-03-03 16:20:06 cyl01 INFO  close 2026-02 done
2026-03-04 01:30:07 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-03-04 01:30:07 cyl01 INFO  batch 61 ok read=151 posted=150
2026-03-05 01:30:06 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-03-05 01:30:06 cyl01 INFO  batch 62 ok read=209 posted=208
2026-03-06 01:30:05 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-03-06 01:30:05 cyl01 INFO  batch 63 ok read=161 posted=154
2026-03-07 01:30:03 cyl01 INFO  nightly start tz=CST sqlite=3.45.1
2026-03-07 01:30:03 cyl01 INFO  batch 64 ok read=172 posted=158
2026-03-08 01:30:06 cyl01 INFO  nightly start tz=CDT sqlite=3.45.1
2026-03-08 01:30:06 cyl01 INFO  batch 65 ok read=31 posted=30
2026-03-09 01:30:08 cyl01 INFO  nightly start tz=CDT sqlite=3.45.1
2026-03-09 01:30:08 cyl01 INFO  batch 66 ok read=6 posted=2
2026-03-10 01:30:06 cyl01 INFO  nightly start tz=CDT sqlite=3.45.1
2026-03-10 01:30:06 cyl01 INFO  batch 67 ok read=169 posted=162
2026-03-11 01:30:03 cyl01 INFO  nightly start tz=CDT sqlite=3.45.1
2026-03-11 01:30:03 cyl01 INFO  batch 68 ok read=190 posted=182
2026-03-12 01:30:09 cyl01 INFO  nightly start tz=CDT sqlite=3.45.1
2026-03-12 01:30:09 cyl01 INFO  batch 69 ok read=154 posted=148
2026-03-13 01:30:04 cyl01 INFO  nightly start tz=CDT sqlite=3.45.1
2026-03-13 01:30:04 cyl01 INFO  batch 70 ok read=135 posted=130
2026-03-14 06:30:09 cyl02 INFO  nightly start tz=UTC sqlite=3.45.1
2026-03-14 06:30:09 cyl02 INFO  batch 71 ok read=133 posted=125
2026-03-15 06:30:01 cyl02 INFO  nightly start tz=UTC sqlite=3.45.1
2026-03-15 06:30:01 cyl02 INFO  batch 72 ok read=18 posted=18
2026-03-16 06:30:05 cyl02 INFO  nightly start tz=UTC sqlite=3.45.1
2026-03-16 06:30:05 cyl02 INFO  batch 73 ok read=0 posted=0
2026-03-17 06:30:04 cyl02 INFO  nightly start tz=UTC sqlite=3.45.1
2026-03-17 06:30:25 cyl02 ERROR batch 74 OperationalError: database is locked
2026-03-17 06:30:25 cyl02 ERROR batch 74 rolled back, nothing posted
2026-03-17 12:52:01 cyl02 INFO  nightly start tz=UTC sqlite=3.45.1
2026-03-17 12:52:01 cyl02 INFO  batch 75 ok read=146 posted=132
2026-03-18 06:30:01 cyl02 INFO  nightly start tz=UTC sqlite=3.45.1
2026-03-18 06:30:01 cyl02 INFO  batch 76 ok read=137 posted=134
2026-03-19 06:30:06 cyl02 INFO  nightly start tz=UTC sqlite=3.45.1
2026-03-19 06:30:06 cyl02 INFO  batch 77 ok read=162 posted=159
2026-03-20 06:30:05 cyl02 INFO  nightly start tz=UTC sqlite=3.45.1
2026-03-20 06:30:05 cyl02 INFO  batch 78 ok read=175 posted=168
2026-03-21 06:30:03 cyl02 INFO  nightly start tz=UTC sqlite=3.45.1
2026-03-21 06:30:03 cyl02 INFO  batch 79 ok read=195 posted=183
2026-03-22 06:30:07 cyl02 INFO  nightly start tz=UTC sqlite=3.45.1
2026-03-22 06:30:07 cyl02 INFO  batch 80 ok read=34 posted=33
2026-03-23 06:30:01 cyl02 INFO  nightly start tz=UTC sqlite=3.45.1
2026-03-23 06:30:01 cyl02 INFO  batch 81 ok read=2 posted=2
2026-03-24 06:30:09 cyl02 INFO  nightly start tz=UTC sqlite=3.45.1
2026-03-24 06:30:09 cyl02 INFO  batch 82 ok read=150 posted=150
2026-03-25 06:30:05 cyl02 INFO  nightly start tz=UTC sqlite=3.45.1
2026-03-25 06:30:05 cyl02 INFO  batch 83 ok read=183 posted=179
2026-03-26 06:30:06 cyl02 INFO  nightly start tz=UTC sqlite=3.45.1
2026-03-26 06:30:06 cyl02 INFO  batch 84 ok read=138 posted=116
2026-03-27 06:30:09 cyl02 INFO  nightly start tz=UTC sqlite=3.45.1
2026-03-27 06:30:09 cyl02 INFO  batch 85 ok read=158 posted=156
2026-03-28 06:30:02 cyl02 INFO  nightly start tz=UTC sqlite=3.45.1
2026-03-28 06:30:02 cyl02 INFO  batch 86 ok read=162 posted=152
2026-03-29 06:30:03 cyl02 INFO  nightly start tz=UTC sqlite=3.45.1
2026-03-29 06:30:03 cyl02 INFO  batch 87 ok read=35 posted=30
2026-03-30 06:30:02 cyl02 INFO  nightly start tz=UTC sqlite=3.45.1
2026-03-30 06:30:02 cyl02 INFO  batch 88 ok read=1 posted=1
2026-03-31 06:30:05 cyl02 INFO  nightly start tz=UTC sqlite=3.45.1

… (the rest is in the original file)
```

## cyljob.py

[Open the file](inputs/cyljob.py) · Python code, 4 KB

```
#!/usr/bin/env python3
"""CylTrack batch jobs.

    python3 cyljob.py nightly --db cyltrack.db
    python3 cyljob.py rent    --db cyltrack.db --period 2026-03
    python3 cyljob.py close   --db cyltrack.db --period 2026-03

nightly  runs from cron at 01:30 Central, every day
rent     builds the draft for the month; repeat as needed
close    marks the draft invoiced and closes the month
"""
import argparse
import datetime
import pathlib
import socket
import sqlite3
import sys
import time

HERE = pathlib.Path(__file__).resolve().parent
LOG = HERE / "cyljob.log"
HOST = socket.gethostname().split(".")[0]


def now():
    return datetime.datetime.now()


def log(level, text):
    with LOG.open("a") as f:
        f.write(f"{now():%Y-%m-%d %H:%M:%S} {HOST} {level:<5} {text}\n")


def connect(path):
    conn = sqlite3.connect(path, timeout=20)
    conn.row_factory = sqlite3.Row
    return conn


def set_param(conn, **kw):
    kw["run_at"] = f"{now():%Y-%m-%d %H:%M:%S}"
    with conn:
        for k, v in kw.items():
            conn.execute(f"UPDATE job_param SET {k} = ?", (v,))


def run_script(conn, name):
    """Run a SQL file as one transaction."""
    sql = (HERE / name).read_text()
    with conn:
        conn.executescript(sql)


def nightly(conn):
    log("INFO", f"nightly start tz={time.tzname[time.localtime().tm_isdst]} sqlite={sqlite3.sqlite_version}")
    with conn:
        cur = conn.execute("INSERT INTO batch_run (started_at, status) VALUES (?, 'RUNNING')",
                           (f"{now():%Y-%m-%d %H:%M:%S}",))
    batch = cur.lastrowid
    set_param(conn, batch_id=batch)
    read = conn.execute("SELECT COUNT(*) FROM scan_raw WHERE posted_batch IS NULL").fetchone()[0]
    try:
        run_script(conn, "nightly_post.sql")
    except sqlite3.Error as e:
        conn.rollback()
        with conn:
            conn.execute("UPDATE batch_run SET status='FAILED', finished_at=?, rows_read=?, rows_posted=0 "
                         "WHERE batch_id=?", (f"{now():%Y-%m-%d %H:%M:%S}", read, batch))
        log("ERROR", f"batch {batch} {type(e).__name__}: {e}")
        log("ERROR", f"batch {batch} rolled back, nothing posted")
        return 1
    posted = conn.execute("SELECT COUNT(*) FROM ledger WHERE batch_id=?", (batch,)).fetchone()[0]
    with conn:
        conn.execute("UPDATE batch_run SET status='OK', finished_at=?, rows_read=?, rows_posted=? "
                     "WHERE batch_id=?", (f"{now():%Y-%m-%d %H:%M:%S}", read, posted, batch))
    log("INFO", f"batch {batch} ok read={read} posted={posted}")
    return 0


def rent(conn, period):
    row = conn.execute("SELECT status FROM period WHERE period=?", (period,)).fetchone()
    if row is None or row["status"] != "OPEN":
        log("ERROR", f"rent {period}: month is not open")
        return 1
    set_param(conn, period=period)
    run_script(conn, "rent_run.sql")
    n, total = conn.execute("SELECT COUNT(*), ROUND(SUM(amount),2) FROM rent_line "
                            "WHERE period=? AND status='DRAFT'", (period,)).fetchone()
    log("INFO", f"rent {period} draft lines={n} total={total or 0:.2f}")
    return 0


def close(conn, period):
    with conn:
        conn.execute("UPDATE rent_line SET status='INVOICED' WHERE period=? AND status='DRAFT'", (period,))
        conn.execute("UPDATE period SET status='CLOSED', closed_at=? WHERE period=?",
                     (f"{now():%Y-%m-%d %H:%M:%S}", period))
    log("INFO", f"close {period} done")
    return 0


def main():
    ap = argparse.ArgumentParser(description="CylTrack batch jobs")
    ap.add_argument("job", choices=["nightly", "rent", "close"])
    ap.add_argument("--db", default=str(HERE / "cyltrack.db"))
    ap.add_argument("--period")
    a = ap.parse_args()
    if a.job != "nightly" and not a.period:
        ap.error("--period is required")
    conn = connect(a.db)
    try:
        if a.job == "nightly":
            return nightly(conn)
        return rent(conn, a.period) if a.job == "rent" else close(conn, a.period)
    finally:
        conn.close()


if __name__ == "__main__":
    sys.exit(main())
```

## cyltrack.db

[Open the file](inputs/cyltrack.db) · SQLite database, 3.3 MB

**Table: branch** (6 rows)

| branch\_id | name | address | city | state | phone |
|---|---|---|---|---|---|
| DAL | Dallas | 2940 Irving Blvd | Dallas | TX | 214-555-0140 |
| FTW | Fort Worth | 4415 Blue Mound Rd | Fort Worth | TX | 817-555-0162 |
| GAR | Garland | 1218 S Shiloh Rd | Garland | TX | 972-555-0118 |
| WAX | Waxahachie | 870 N Hwy 77 | Waxahachie | TX | 972-555-0171 |
| TYL | Tyler | 3306 W Erwin St | Tyler | TX | 903-555-0126 |
| ELP | El Paso | 1155 Gateway Blvd E | El Paso | TX | 915-555-0183 |

**Table: customer** (258 rows)

| cust\_no | name | branch\_id | class | status | status\_date | terms |
|---|---|---|---|---|---|---|
| 1003 | Eastfield Auto Body | DAL | IND | A | 2026-01-02 | NET30 |
| 1031 | Kaufman Dialysis | DAL | MED | A | 2026-01-02 | NET30 |
| 1037 | Larkin Trailer Repair | DAL | IND | A | 2026-01-02 | NET30 |
| 1042 | Oak Cliff Regional Surgical Center | DAL | MED | A | 2026-01-02 | NET15 |
| 105 | McKamy Equipment Rental | DAL | IND | A | 2026-01-02 | NET30 |
| 1069 | Lemmon Home Health | DAL | MED | A | 2026-01-02 | NET30 |
| 1075 | Cedar Hill Sign Co. | DAL | IND | A | 2026-01-02 | NET30 |
| 1081 | Lakewood Plumbing Supply | DAL | IND | A | 2026-01-02 | NET10 |
| 1114 | Nolan Trailer Repair | DAL | IND | A | 2026-01-02 | NET30 |
| 1123 | Waverly Plumbing Supply | DAL | IND | A | 2026-01-02 | NET30 |
| 1153 | Shady Grove Refrigeration | DAL | IND | A | 2026-01-02 | NET30 |
| 1173 | Ashford Surgical Center | DAL | MED | A | 2026-01-02 | NET15 |
| 1175 | Calloway Boiler &amp; Tank | DAL | IND | A | 2026-01-02 | NET15 |
| 1204 | Rhome Structural | DAL | IND | A | 2026-01-02 | NET30 |
| 1206 | Commerce Street Scenic | DAL | IND | A | 2026-01-02 | NET10 |

… (243 more rows in the original file)

**Table: product** (16 rows)

| product\_code | description | gas\_group | cyl\_per\_unit |
|---|---|---|---|
| OX-S | Oxygen, S (150 cf) | OXY | 1 |
| OX-K | Oxygen, K (250 cf) | OXY | 1 |
| OX-C12 | Oxygen cradle, 12 x K | OXY | 12 |
| AC-MC | Acetylene, MC | ACET | 1 |
| AC-4 | Acetylene, #4 (145 cf) | ACET | 1 |
| AC-5 | Acetylene, #5 (330 cf) | ACET | 1 |
| AR-S | Argon, S | ARG | 1 |
| AR-K | Argon, K (335 cf) | ARG | 1 |
| MX-S | 75/25 argon/CO2, S | MIX | 1 |
| MX-K | 75/25 argon/CO2, K | MIX | 1 |
| NI-K | Nitrogen, K | NIT | 1 |
| NI-C12 | Nitrogen cradle, 12 x K | NIT | 12 |
| CO-50 | Carbon dioxide, 50 lb | CO2 | 1 |
| HE-K | Helium, K | HEL | 1 |
| MO-E | Medical oxygen, E | MED | 1 |

… (1 more rows in the original file)

**Table: rent\_rate** (128 rows)

| rate\_id | cust\_no | gas\_group | daily\_rate | eff\_from | eff\_to |
|---|---|---|---|---|---|
| 1 |   | OXY | 0.24 | 2026-01-01 |   |
| 2 |   | ACET | 0.29 | 2026-01-01 |   |
| 3 |   | ARG | 0.26 | 2026-01-01 |   |
| 4 |   | MIX | 0.26 | 2026-01-01 |   |
| 5 |   | NIT | 0.24 | 2026-01-01 |   |
| 6 |   | CO2 | 0.22 | 2026-01-01 |   |
| 7 |   | HEL | 0.38 | 2026-01-01 |   |
| 8 |   | MED | 0.21 | 2026-01-01 |   |
| 9 | 00366 | OXY | 0.19 | 2026-01-01 |   |
| 10 | 00385 | ACET | 0.26 | 2026-01-01 | 2026-12-31 |
| 11 | 00385 | ARG | 0.21 | 2026-01-01 |   |
| 12 | 00385 | OXY | 0.22 | 2026-01-01 |   |
| 13 | 00734 | MED | 0.18 | 2026-01-01 | 2026-12-31 |
| 14 | 00775 | MED | 0.19 | 2026-01-01 |   |
| 15 | 00910 | ACET | 0.23 | 2026-01-01 |   |

… (113 more rows in the original file)

**Table: lease** (20 rows)

| lease\_id | cust\_no | gas\_group | qty | start\_date | end\_date | contract\_no |
|---|---|---|---|---|---|---|
| 1 | 1042 | MED | 12 | 2026-01-01 | 2026-12-31 | L-1107 |
| 2 | 1042 | MED | 10 | 2026-01-01 | 2026-09-30 | L-1131 |
| 3 | 1225 | HEL | 6 | 2026-01-01 | 2026-12-31 | L-1140 |
| 4 | 1225 | HEL | 4 | 2026-02-01 | 2027-01-31 | L-1263 |
| 5 | 876 | ACET | 4 | 2026-01-01 | 2026-12-31 | L-1147 |
| 6 | 876 | ACET | 3 | 2026-03-01 | 2027-02-28 | L-1270 |
| 7 | 1186 | ACET | 10 | 2026-01-01 | 2026-12-31 | L-1154 |
| 8 | 367 | OXY | 10 | 2026-01-01 | 2026-12-31 | L-1161 |
| 9 | 184 | OXY | 8 | 2026-01-01 | 2026-03-15 | L-1168 |
| 10 | 1229 | ARG | 10 | 2026-02-10 | 2026-12-31 | L-1175 |
| 11 | 216 | OXY | 10 | 2026-01-01 | 2026-12-31 | L-1182 |
| 12 | 873 | MIX | 8 | 2026-01-01 | 2026-12-31 | L-1189 |
| 13 | 1311 | ACET | 6 | 2026-01-01 | 2026-12-31 | L-1196 |
| 14 | 1153 | OXY | 8 | 2026-01-01 | 2026-12-31 | L-1203 |
| 15 | 1229 | OXY | 8 | 2026-01-01 | 2026-12-31 | L-1210 |

… (5 more rows in the original file)

**Table: device** (23 rows)

| device\_id | branch\_id | model | serial\_no |
|---|---|---|---|
| HH-01 | DAL | TC52x | 21128108930 |
| HH-02 | DAL | TC52x | 21109887458 |
| HH-03 | DAL | TC52x | 21239221669 |
| HH-04 | DAL | TC53 | 25278154464 |
| HH-05 | DAL | TC52x | 21286758509 |
| HH-06 | DAL | TC52x | 21307542459 |
| HH-07 | DAL | TC52x | 21265824025 |
| HH-08 | FTW | TC52x | 21234288546 |
| HH-09 | FTW | TC52x | 21348993174 |
| HH-10 | FTW | TC53 | 25340659727 |
| HH-11 | FTW | TC52x | 21278328880 |
| HH-12 | FTW | TC52x | 21101817188 |
| HH-13 | GAR | TC52x | 21281892797 |
| HH-14 | GAR | TC52x | 21151775521 |
| HH-15 | GAR | TC52x | 21158177575 |

… (8 more rows in the original file)

**Table: scan\_raw** (10,489 rows)

| raw\_id | device\_id | seq | scan\_uuid | ticket\_no | cust\_no | product\_code | direction | qty | scanned\_at\_utc | received\_at\_utc | posted\_batch |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | HH-14 | 1 | 4a16cea8-dc78-4e8f-9167-1f0d5a5a792f | G-52052 | 1229 | OX-S | D | 3 | 2026-01-02 12:47:25 | 2026-01-02 12:54:28 | 1 |
| 2 | HH-14 | 2 | c220ac4d-b74e-4326-8972-2ecaa2efcc2b | G-52052 | 1229 | OX-S | R | 3 | 2026-01-02 12:47:42 | 2026-01-02 12:54:29 | 1 |
| 3 | HH-14 | 3 | bf0eedcd-fcb1-40d7-89ab-771a5a0ad8ba | G-52052 | 1229 | AR-S | D | 6 | 2026-01-02 12:48:13 | 2026-01-02 12:54:30 | 1 |
| 4 | HH-14 | 4 | a4495b8a-f404-4335-aab4-5f0f093549e6 | G-52052 | 1229 | AR-S | R | 8 | 2026-01-02 12:48:34 | 2026-01-02 12:54:31 | 1 |
| 5 | HH-14 | 5 | 4dc4a10f-4b24-4a67-ae83-a6e314e9d8cd | G-52052 | 1229 | OX-K | D | 3 | 2026-01-02 12:47:53 | 2026-01-02 12:54:32 | 1 |
| 6 | HH-14 | 6 | 47b23b66-240a-49e7-bb28-3bdf6df485ee | G-52052 | 1229 | OX-K | R | 4 | 2026-01-02 12:48:25 | 2026-01-02 12:54:33 | 1 |
| 7 | HH-09 | 1 | 57112cb7-6114-492f-8295-fdbcd8920a9c | F-30688 | 591 | AR-S | R | 1 | 2026-01-02 13:00:26 | 2026-01-02 13:01:56 | 1 |
| 8 | HH-09 | 2 | 79d35082-fe9d-4ac1-8b46-877333a0e27d | F-30688 | 591 | MX-S | D | 1 | 2026-01-02 13:00:40 | 2026-01-02 13:01:57 | 1 |
| 9 | HH-07 | 2 | bd457ea2-1861-400a-bdeb-46029f5f0f88 | D-39241 | 984 | NI-K | R | 2 | 2026-01-02 13:03:06 | 2026-01-02 13:04:58 | 1 |
| 10 | HH-10 | 1 | 4d1a9c0e-3c13-455f-8cb3-659adf4bf489 | F-30689 | 773 | AR-K | D | 1 | 2026-01-02 13:04:26 | 2026-01-02 13:08:51 | 1 |
| 11 | HH-02 | 2 | 08a16424-e05b-48ce-9520-d95ab75268b3 | D-39243 | 162 | AC-5 | D | 3 | 2026-01-02 13:07:39 | 2026-01-02 13:09:04 | 1 |
| 12 | HH-02 | 3 | b1b5b455-1067-4a68-aab7-7ead8a5f4679 | D-39243 | 162 | AC-5 | R | 4 | 2026-01-02 13:07:55 | 2026-01-02 13:09:05 | 1 |
| 13 | HH-02 | 4 | 8ff746b8-88d2-43d2-8a04-a87543bf4134 | D-39243 | 162 | AR-K | D | 4 | 2026-01-02 13:08:01 | 2026-01-02 13:09:06 | 1 |
| 14 | HH-17 | 1 | 5fb22f9a-10e7-4541-9104-268b3ca6582f | W-50652 | 610 | NI-K | R | 6 | 2026-01-02 12:00:54 | 2026-01-02 13:16:15 | 1 |
| 15 | HH-07 | 3 | 2b4d0eb3-bbb9-4a23-a3dd-25f0b71431e1 | D-39242 | 401 | AR-K | D | 2 | 2026-01-02 13:07:10 | 2026-01-02 13:22:45 | 1 |

… (10,474 more rows in the original file)

**Table: batch\_run** (91 rows)

| batch\_id | started\_at | finished\_at | status | rows\_read | rows\_posted |
|---|---|---|---|---|---|
| 1 | 2026-01-03 01:30:02 | 2026-01-03 01:30:02 | OK | 165 | 162 |
| 2 | 2026-01-04 01:30:03 | 2026-01-04 01:30:03 | OK | 27 | 27 |
| 3 | 2026-01-05 01:30:07 | 2026-01-05 01:30:07 | OK | 2 | 1 |
| 4 | 2026-01-06 01:30:01 | 2026-01-06 01:30:01 | OK | 165 | 165 |
| 5 | 2026-01-07 01:30:02 | 2026-01-07 01:30:02 | OK | 156 | 156 |
| 6 | 2026-01-08 01:30:01 | 2026-01-08 01:30:01 | OK | 147 | 145 |
| 7 | 2026-01-09 01:30:09 | 2026-01-09 01:30:09 | OK | 137 | 134 |
| 8 | 2026-01-10 01:30:08 | 2026-01-10 01:30:08 | OK | 138 | 137 |
| 9 | 2026-01-11 01:30:04 | 2026-01-11 01:30:04 | OK | 37 | 36 |
| 10 | 2026-01-12 01:30:01 | 2026-01-12 01:30:01 | OK | 1 | 0 |
| 11 | 2026-01-13 01:30:01 | 2026-01-13 01:30:01 | OK | 176 | 173 |
| 12 | 2026-01-14 01:30:03 | 2026-01-14 01:30:03 | OK | 190 | 187 |
| 13 | 2026-01-15 01:30:07 | 2026-01-15 01:30:07 | OK | 137 | 136 |
| 14 | 2026-01-16 01:30:08 | 2026-01-16 01:30:08 | OK | 167 | 165 |
| 15 | 2026-01-17 01:30:09 | 2026-01-17 01:30:09 | OK | 166 | 161 |

… (76 more rows in the original file)

**Table: period** (5 rows)

| period | status | closed\_at |
|---|---|---|
| 2025-12 | CLOSED | 2026-01-02 07:00:00 |
| 2026-01 | CLOSED | 2026-02-03 16:20:01 |
| 2026-02 | CLOSED | 2026-03-03 16:20:06 |
| 2026-03 | OPEN |   |
| 2026-04 | OPEN |   |

**Table: ledger** (11,003 rows)

| ledger\_id | raw\_id | cust\_no | product\_code | move\_date | qty | type | period | batch\_id | posted\_at | posted\_by | note | reverses\_id |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 |   | 412 | AC-4 | 2025-12-31 | 8 | OPEN | 2025-12 |   | 2026-01-02 06:10:00 | load | year-end count |   |
| 2 |   | 412 | OX-K | 2025-12-31 | 10 | OPEN | 2025-12 |   | 2026-01-02 06:10:00 | load | year-end count |   |
| 3 |   | 417 | OX-S | 2025-12-31 | 4 | OPEN | 2025-12 |   | 2026-01-02 06:10:00 | load | year-end count |   |
| 4 |   | 417 | AC-MC | 2025-12-31 | 3 | OPEN | 2025-12 |   | 2026-01-02 06:10:00 | load | year-end count |   |
| 5 |   | 893 | OX-K | 2025-12-31 | 12 | OPEN | 2025-12 |   | 2026-01-02 06:10:00 | load | year-end count |   |
| 6 |   | 893 | AC-4 | 2025-12-31 | 6 | OPEN | 2025-12 |   | 2026-01-02 06:10:00 | load | year-end count |   |
| 7 |   | 1042 | MO-E | 2025-12-31 | 24 | OPEN | 2025-12 |   | 2026-01-02 06:10:00 | load | year-end count |   |
| 8 |   | 1042 | MO-H | 2025-12-31 | 8 | OPEN | 2025-12 |   | 2026-01-02 06:10:00 | load | year-end count |   |
| 9 |   | 661 | AR-K | 2025-12-31 | 22 | OPEN | 2025-12 |   | 2026-01-02 06:10:00 | load | year-end count |   |
| 10 |   | 661 | OX-K | 2025-12-31 | 9 | OPEN | 2025-12 |   | 2026-01-02 06:10:00 | load | year-end count |   |
| 11 |   | 774 | MX-K | 2025-12-31 | 26 | OPEN | 2025-12 |   | 2026-01-02 06:10:00 | load | year-end count |   |
| 12 |   | 774 | OX-S | 2025-12-31 | 5 | OPEN | 2025-12 |   | 2026-01-02 06:10:00 | load | year-end count |   |
| 13 |   | 318 | OX-K | 2025-12-31 | 14 | OPEN | 2025-12 |   | 2026-01-02 06:10:00 | load | year-end count |   |
| 14 |   | 318 | MX-S | 2025-12-31 | 9 | OPEN | 2025-12 |   | 2026-01-02 06:10:00 | load | year-end count |   |
| 15 |   | 529 | OX-S | 2025-12-31 | 4 | OPEN | 2025-12 |   | 2026-01-02 06:10:00 | load | year-end count |   |

… (10,988 more rows in the original file)

**Table: balance** (654 rows)

| cust\_no | product\_code | on\_hand | updated\_at |
|---|---|---|---|
| 412 | AC-4 | 14 | 2026-03-25 06:30:05 |
| 412 | OX-K | 10 | 2026-03-06 01:30:05 |
| 417 | OX-S | 4 | 2026-02-10 01:30:01 |
| 417 | AC-MC | 3 | 2026-01-02 06:10:00 |
| 893 | OX-K | 15 | 2026-03-12 01:30:09 |
| 893 | AC-4 | 7 | 2026-02-13 01:30:04 |
| 1042 | MO-E | 26 | 2026-02-17 01:30:04 |
| 1042 | MO-H | 9 | 2026-03-10 01:30:06 |
| 661 | AR-K | 22 | 2026-01-02 06:10:00 |
| 661 | OX-K | 9 | 2026-03-18 06:30:01 |
| 774 | MX-K | 26 | 2026-03-04 01:30:07 |
| 774 | OX-S | 5 | 2026-01-02 06:10:00 |
| 318 | OX-K | 15 | 2026-03-11 01:30:03 |
| 318 | MX-S | 9 | 2026-01-02 06:10:00 |
| 529 | OX-S | 4 | 2026-03-07 01:30:03 |

… (639 more rows in the original file)

**Table: rent\_line** (1,670 rows)

| rent\_line\_id | period | cust\_no | gas\_group | cyl\_days | amount | status | run\_at |
|---|---|---|---|---|---|---|---|
| 1 | 2026-01 | 00109 | ACET | 332 | 96.28 | INVOICED | 2026-02-03 08:41:01 |
| 2 | 2026-01 | 00109 | ARG | 142 | 36.92 | INVOICED | 2026-02-03 08:41:01 |
| 3 | 2026-01 | 00118 | MIX | 172 | 44.72 | INVOICED | 2026-02-03 08:41:01 |
| 4 | 2026-01 | 00118 | OXY | 65 | 15.6 | INVOICED | 2026-02-03 08:41:01 |
| 5 | 2026-01 | 00159 | ACET | 134 | 38.86 | INVOICED | 2026-02-03 08:41:01 |
| 6 | 2026-01 | 00159 | MIX | 222 | 57.72 | INVOICED | 2026-02-03 08:41:01 |
| 7 | 2026-01 | 00203 | ACET | 329 | 95.41 | INVOICED | 2026-02-03 08:41:01 |
| 8 | 2026-01 | 00203 | ARG | 61 | 15.86 | INVOICED | 2026-02-03 08:41:01 |
| 9 | 2026-01 | 00203 | OXY | 253 | 60.72 | INVOICED | 2026-02-03 08:41:01 |
| 10 | 2026-01 | 00238 | CO2 | 239 | 52.58 | INVOICED | 2026-02-03 08:41:01 |
| 11 | 2026-01 | 00238 | MED | 459 | 96.39 | INVOICED | 2026-02-03 08:41:01 |
| 12 | 2026-01 | 00240 | ARG | 309 | 80.34 | INVOICED | 2026-02-03 08:41:01 |
| 13 | 2026-01 | 00240 | CO2 | 124 | 27.28 | INVOICED | 2026-02-03 08:41:01 |
| 14 | 2026-01 | 00240 | HEL | 113 | 42.94 | INVOICED | 2026-02-03 08:41:01 |
| 15 | 2026-01 | 00240 | NIT | 172 | 41.28 | INVOICED | 2026-02-03 08:41:01 |

… (1,655 more rows in the original file)

**Table: job\_param** (1 rows)

| batch\_id | period | run\_at |
|---|---|---|
| 91 | 2026-03 | 2026-04-02 12:48:02 |

## helpdesk\_jan-apr\_2026.csv

[Open the file](inputs/helpdesk_jan-apr_2026.csv) · CSV table, 5 KB

| Ticket | Opened | Branch | Requester | Category | Subject | Notes | Closed | Status |
|---|---|---|---|---|---|---|---|---|
| HD-7715 | 01/02/2026 07:55 | ALL | O. Bradley | CylTrack | Go-live | 23 handhelds issued, all new, app 4.1. Counters start at 1. Old Paragon terminals collected. | 01/02/2026 | Closed |
| HD-7718 | 01/02/2026 10:12 | DAL | B. Mendoza | Login | Counter screen will not open | Shortcut pointed at test. Fixed. | 01/02/2026 | Closed |
| HD-7727 | 01/05/2026 08:20 | GAR | M. Evans | Printer | Ticket printer jams on second copy | Swapped ribbon. | 01/05/2026 | Closed |
| HD-7735 | 01/07/2026 14:41 | FTW | driver D. Pruitt | Handheld | HH-09 will not hold charge | Battery replaced. Same unit. | 01/07/2026 | Closed |
| HD-7742 | 01/09/2026 09:03 | ELP | K. Armstrong | Network | Slow VPN to Dallas | Carrier issue, cleared by noon. | 01/09/2026 | Closed |
| HD-7745 | 01/14/2026 11:30 | WAX | counter | Login | Password reset | Done | 01/14/2026 | Closed |
| HD-7752 | 01/15/2026 16:22 | DAL | L. Howell | CylTrack | Wants rent draft in Excel | Showed her the export. | 01/15/2026 | Closed |
| HD-7756 | 01/21/2026 08:47 | TYL | J. Ruiz | Handheld | Dock lights off | Dock power brick replaced. | 01/23/2026 | Closed |
| HD-7764 | 01/27/2026 13:15 | DAL | B. Mendoza | CylTrack | Add lost and damaged form number to adjustments | Use the note field. | 01/27/2026 | Closed |
| HD-7773 | 02/03/2026 16:31 | DAL | N. Wang | CylTrack | January close | Closed 4:20 pm. No issues. | 02/03/2026 | Closed |
| HD-7778 | 02/05/2026 10:08 | ALL | O. Bradley | Handheld | Dead spots on the route | FTW and WAX drivers report no signal at some sites. Lines stay on the unit and go up when it next connects. Sometimes that is days if the unit sits in the truck. | 02/05/2026 | Closed |
| HD-7786 | 02/10/2026 15:40 | GAR | driver T. Osei | Handheld | Voided wrong ticket | Told him to write a new one. | 02/10/2026 | Closed |
| HD-7790 | 02/12/2026 09:26 | FTW | counter | PC | Monitor flicker | Cable. | 02/12/2026 | Closed |
| HD-7798 | 02/19/2026 11:02 | TYL | J. Ruiz | Handheld | Account card will not scan at some stops | Cards from the Piney Woods days are worn. Driver can type the account. Reprinting cards. | 03/27/2026 | Closed |
| HD-7803 | 02/23/2026 06:00 | ALL | O. Bradley | Handheld | App 4.2 push, all units | Finished 6 am. Release notes: faster sync, longer battery life, numeric keypad for typed accounts and quantities, new ID on every send attempt. | 02/23/2026 | Closed |
| HD-7809 | 02/25/2026 10:17 | DAL | B. Mendoza | CylTrack | Ticket on customer twice | Sent to vendor with two examples. | 02/27/2026 | Closed |
| HD-7813 | 02/26/2026 07:35 | FTW | M. Evans | Handheld | HH-10 run over in yard | Dead. Replacement enrolled as HH-10 so routes do not change. Old s/n 21160943025, new s/n 25340659727. | 02/26/2026 | Closed |
| HD-7816 | 02/27/2026 08:50 | ALL | HandTrac support | Handheld | RE: Ticket on customer twice | Vendor reply: app resends when it gets no answer, this is by design. Says device and counter together are unique, so ignore any line whose device and counter you already have. Passed to Scott. | 02/27/2026 | Closed |
| HD-7820 | 03/02/2026 09:33 | DAL | L. Howell | Printer | Invoice printer tray 2 | Cleared jam. | 03/02/2026 | Closed |
| HD-7823 | 03/03/2026 16:25 | DAL | N. Wang | CylTrack | February close | Closed 4:20 pm. | 03/03/2026 | Closed |
| HD-7828 | 03/05/2026 14:30 | WAX | driver R. Salas | Handheld | HH unit left in truck since last week | Docked it, everything went up. | 03/05/2026 | Closed |
| HD-7833 | 03/06/2026 11:11 | DAL | N. Wang | Login | Locked out of AR | Reset | 03/06/2026 | Closed |
| HD-7842 | 03/09/2026 07:10 | DAL | B. Mendoza | Handheld | HH-04 screen cracked | Replacement enrolled as HH-04. Old s/n 21332115895, new s/n 25278154464. | 03/09/2026 | Closed |
| HD-7851 | 03/10/2026 15:05 | DAL | L. Howell | CylTrack | Mark Lamar Street Auto Body closed | Shop is moving out. Status set to C. Monique has pickup on the list. | 03/10/2026 | Closed |
| HD-7859 | 03/12/2026 09:44 | ELP | K. Armstrong | Printer | Toner | Shipped from Dallas. | 03/16/2026 | Closed |
| HD-7868 | 03/14/2026 18:20 | ALL | O. Bradley | Server | CylTrack moved from cyl01 to cyl02 | Old box out of warranty. New VM from the standard image. Copied database, scripts and log. Cron set for the same time of night. Counter screens checked from all branches. | 03/14/2026 | Closed |
| HD-7874 | 03/17/2026 08:05 | DAL | O. Bradley | CylTrack | Nightly job alert | Job failed at 1:30, database locked. Had a query window open on it from Monday, closed it. Reran 7:52, fine. | 03/17/2026 | Closed |
| HD-7880 | 03/18/2026 13:19 | GAR | counter | Network | Wi-Fi drops in cage area | Access point moved. | 03/20/2026 | Closed |
| HD-7887 | 03/19/2026 07:42 | TYL | J. Ruiz | Handheld | HH-19 water damage | Replacement enrolled as HH-19. Old s/n 21226948893, new s/n 25341128368. | 03/19/2026 | Closed |
| HD-7892 | 03/23/2026 10:02 | DAL | M. Evans | CylTrack | Who can key adjustments | Branch managers and cylinder control. No change. | 03/23/2026 | Closed |
| HD-7898 | 03/25/2026 16:48 | FTW | driver D. Pruitt | Handheld | HH-09 slow | Restarted. | 03/25/2026 | Closed |
| HD-7902 | 03/27/2026 09:12 | DAL | B. Mendoza | Handheld | Driver cannot recall which account he typed | HH-07, Thursday. Told him to check his paper copy when back from PTO 4/7. |   | Open |
| HD-7908 | 03/30/2026 08:31 | DAL | H. Yoshida | CylTrack | Wants on-hand by branch for board deck | After close. |   | Open |
| HD-7915 | 04/01/2026 08:40 | DAL | L. Howell | CylTrack | March draft | Ran it for her. | 04/01/2026 | Closed |

## nightly\_post.sql

[Open the file](inputs/nightly_post.sql) · SQL code, 1 KB

```
-- CylTrack  nightly_post.sql
-- Posts handheld lines received since the last run.  Called by cyljob.py nightly.

-- 1. movements
INSERT INTO ledger (raw_id, cust_no, product_code, move_date, qty, type, period,
                    batch_id, posted_at, posted_by)
SELECT r.raw_id,
       c.cust_no,
       r.product_code,
       date(r.scanned_at_utc, 'localtime'),
       CASE r.direction WHEN 'D' THEN r.qty ELSE -r.qty END,
       'MOVE',
       strftime('%Y-%m', r.scanned_at_utc, 'localtime'),
       j.batch_id,
       j.run_at,
       'nightly'
FROM scan_raw r
JOIN customer c ON c.cust_no = r.cust_no
JOIN job_param j
WHERE r.posted_batch IS NULL
  AND r.direction IN ('D','R')
  -- resent lines: post once
  AND r.raw_id = (SELECT MIN(x.raw_id) FROM scan_raw x WHERE x.scan_uuid = r.scan_uuid)
  -- voided tickets
  AND NOT EXISTS (SELECT 1 FROM scan_raw v
                  WHERE v.direction = 'V'
                    AND v.ticket_no = r.ticket_no
                    AND v.posted_batch IS NULL)
ORDER BY r.raw_id;

-- 2. on-hand balances
INSERT INTO balance (cust_no, product_code, on_hand, updated_at)
SELECT l.cust_no, l.product_code, SUM(l.qty), j.run_at
FROM ledger l JOIN job_param j ON l.batch_id = j.batch_id
WHERE l.type = 'MOVE'
GROUP BY l.cust_no, l.product_code
ON CONFLICT (cust_no, product_code)
DO UPDATE SET on_hand = on_hand + excluded.on_hand, updated_at = excluded.updated_at;

-- 3. mark as done
UPDATE scan_raw SET posted_batch = (SELECT batch_id FROM job_param)
WHERE posted_batch IS NULL;
```

## rent\_run.sql

[Open the file](inputs/rent_run.sql) · SQL code, 2 KB

```
-- CylTrack  rent_run.sql
-- Builds the draft cylinder rent for job_param.period.  Called by cyljob.py rent.
-- Safe to run again until the month is closed.

DELETE FROM rent_line
WHERE period = (SELECT period FROM job_param) AND status = 'DRAFT';

INSERT INTO rent_line (period, cust_no, gas_group, cyl_days, amount, status, run_at)
WITH RECURSIVE
p AS (
  SELECT period,
         date(period || '-01')                      AS d0,
         date(period || '-01','+1 month','-1 day')  AS d1
  FROM job_param
),
cal(d) AS (
  SELECT d0 FROM p
  UNION ALL
  SELECT date(cal.d, '+1 day') FROM cal, p WHERE cal.d < p.d1
),
moves AS MATERIALIZED (
  SELECT l.cust_no, g.gas_group, l.move_date, SUM(l.qty * g.cyl_per_unit) AS cyl
  FROM ledger l JOIN product g ON g.product_code = l.product_code
  GROUP BY l.cust_no, g.gas_group, l.move_date
),
keys AS (
  SELECT DISTINCT cust_no, gas_group FROM moves
),
held AS MATERIALIZED (            -- closing balance for each day
  SELECT k.cust_no, k.gas_group, cal.d,
         (SELECT SUM(m.cyl) FROM moves m
          WHERE m.cust_no = k.cust_no AND m.gas_group = k.gas_group
            AND m.move_date <= cal.d) AS cyl
  FROM keys k CROSS JOIN cal
),
billable AS (                     -- leased cylinders are prepaid
  SELECT h.cust_no, h.gas_group, h.d,
         MAX(COALESCE(h.cyl, 0) - COALESCE(s.qty, 0), 0) AS cyl
  FROM held h
  LEFT JOIN lease s ON s.cust_no = h.cust_no AND s.gas_group = h.gas_group
                   AND h.d BETWEEN s.start_date AND s.end_date
),
price AS (                        -- contract first, then list; newest wins
  SELECT k.cust_no, k.gas_group,
         (SELECT r.daily_rate FROM rent_rate r, p
          WHERE r.gas_group = k.gas_group
            AND (r.cust_no = k.cust_no OR r.cust_no IS NULL)
            AND p.d1 BETWEEN r.eff_from AND COALESCE(r.eff_to, '9999-12-31')
          ORDER BY r.cust_no IS NULL, r.eff_from DESC
          LIMIT 1) AS daily_rate
  FROM keys k
)
SELECT p.period, b.cust_no, b.gas_group,
       SUM(b.cyl),
       ROUND(SUM(b.cyl) * x.daily_rate, 2),
       'DRAFT',
       j.run_at
FROM billable b
JOIN price x    ON x.cust_no = b.cust_no AND x.gas_group = b.gas_group
JOIN customer c ON c.cust_no = b.cust_no AND c.status = 'A'
JOIN p
JOIN job_param j
GROUP BY p.period, b.cust_no, b.gas_group, x.daily_rate, j.run_at
HAVING SUM(b.cyl) > 0;
```

## schema.sql

[Open the file](inputs/schema.sql) · SQL code, 5 KB

```
-- CylTrack  schema.sql      go-live 01/02/2026
-- Builds an empty cyltrack.db.  sqlite3 cyltrack.db < schema.sql

CREATE TABLE branch (
  branch_id   TEXT PRIMARY KEY,
  name        TEXT NOT NULL,
  address     TEXT,
  city        TEXT,
  state       TEXT,
  phone       TEXT
);

CREATE TABLE customer (
  cust_no     TEXT PRIMARY KEY,
  name        TEXT NOT NULL,
  branch_id   TEXT NOT NULL REFERENCES branch(branch_id),
  class       TEXT NOT NULL,              -- IND industrial, MED medical, LAB
  status      TEXT NOT NULL DEFAULT 'A',  -- A active, C closed
  status_date TEXT NOT NULL,
  terms       TEXT
);

CREATE TABLE product (
  product_code TEXT PRIMARY KEY,
  description  TEXT NOT NULL,
  gas_group    TEXT NOT NULL,
  cyl_per_unit INTEGER NOT NULL DEFAULT 1 -- cradles are handled as one unit
);

CREATE TABLE rent_rate (
  rate_id     INTEGER PRIMARY KEY,
  cust_no     TEXT REFERENCES customer(cust_no),  -- NULL = list price
  gas_group   TEXT NOT NULL,
  daily_rate  NUMERIC NOT NULL,                   -- dollars per cylinder per day
  eff_from    TEXT NOT NULL,
  eff_to      TEXT                                -- last day in force, NULL = open
);

CREATE TABLE lease (
  lease_id    INTEGER PRIMARY KEY,
  cust_no     TEXT NOT NULL REFERENCES customer(cust_no),
  gas_group   TEXT NOT NULL,
  qty         INTEGER NOT NULL,                   -- cylinders
  start_date  TEXT NOT NULL,
  end_date    TEXT NOT NULL,                      -- last day in force
  contract_no TEXT
);

CREATE TABLE device (
  device_id   TEXT PRIMARY KEY,
  branch_id   TEXT NOT NULL REFERENCES branch(branch_id),
  model       TEXT,
  serial_no   TEXT
);

-- One row for every line the sync service receives from a handheld.
CREATE TABLE scan_raw (
  raw_id          INTEGER PRIMARY KEY,
  device_id       TEXT NOT NULL REFERENCES device(device_id),
  seq             INTEGER NOT NULL,       -- line counter on the handheld
  scan_uuid       TEXT NOT NULL,
  ticket_no       TEXT NOT NULL,
  cust_no         TEXT NOT NULL,
  product_code    TEXT,
  direction       TEXT NOT NULL CHECK (direction IN ('D','R','V')), -- deliver, return, void ticket
  qty             INTEGER NOT NULL,
  scanned_at_utc  TEXT NOT NULL,
  received_at_utc TEXT NOT NULL,
  posted_batch    INTEGER
);
CREATE INDEX ix_raw_uuid   ON scan_raw(scan_uuid);
CREATE INDEX ix_raw_ticket ON scan_raw(ticket_no);

CREATE TABLE batch_run (
  batch_id    INTEGER PRIMARY KEY,
  started_at  TEXT NOT NULL,
  finished_at TEXT,
  status      TEXT NOT NULL,
  rows_read   INTEGER,
  rows_posted INTEGER
);

CREATE TABLE period (
  period      TEXT PRIMARY KEY,           -- YYYY-MM
  status      TEXT NOT NULL CHECK (status IN ('OPEN','CLOSED')),
  closed_at   TEXT
);

-- The books. Balance on any day = sum of qty with move_date up to that day.
CREATE TABLE ledger (
  ledger_id    INTEGER PRIMARY KEY,
  raw_id       INTEGER REFERENCES scan_raw(raw_id),
  cust_no      TEXT NOT NULL REFERENCES customer(cust_no),
  product_code TEXT NOT NULL REFERENCES product(product_code),
  move_date    TEXT NOT NULL,
  qty          INTEGER NOT NULL,          -- + to customer, - from customer, in units
  type         TEXT NOT NULL CHECK (type IN ('OPEN','MOVE','ADJ','REV')),
  period       TEXT NOT NULL REFERENCES period(period),
  batch_id     INTEGER REFERENCES batch_run(batch_id),
  posted_at    TEXT NOT NULL,
  posted_by    TEXT NOT NULL,
  note         TEXT,
  reverses_id  INTEGER REFERENCES ledger(ledger_id)
);
CREATE INDEX ix_ledger_cust ON ledger(cust_no, product_code, move_date);
CREATE INDEX ix_ledger_raw  ON ledger(raw_id);

-- What the counter screen shows.
CREATE TABLE balance (
  cust_no      TEXT NOT NULL REFERENCES customer(cust_no),
  product_code TEXT NOT NULL REFERENCES product(product_code),
  on_hand      INTEGER NOT NULL,
  updated_at   TEXT NOT NULL,
  PRIMARY KEY (cust_no, product_code)
);

CREATE TABLE rent_line (
  rent_line_id INTEGER PRIMARY KEY,
  period       TEXT NOT NULL REFERENCES period(period),
  cust_no      TEXT NOT NULL REFERENCES customer(cust_no),
  gas_group    TEXT NOT NULL,
  cyl_days     INTEGER NOT NULL,          -- billable, after leases
  amount       NUMERIC NOT NULL,
  status       TEXT NOT NULL CHECK (status IN ('DRAFT','INVOICED')),
  run_at       TEXT NOT NULL
);
CREATE INDEX ix_rent_line ON rent_line(period, cust_no);

CREATE TABLE job_param (                  -- one row, set by cyljob.py
  batch_id INTEGER,
  period   TEXT,
  run_at   TEXT
);
INSERT INTO job_param VALUES (NULL, NULL, NULL);

CREATE TRIGGER trg_ledger_no_update BEFORE UPDATE ON ledger
BEGIN
  SELECT RAISE(ABORT, 'ledger is append-only');
END;

CREATE TRIGGER trg_ledger_no_delete BEFORE DELETE ON ledger
BEGIN
  SELECT RAISE(ABORT, 'ledger is append-only');
END;

-- Keeps closed months closed.
CREATE TRIGGER trg_ledger_closed BEFORE INSERT ON ledger
WHEN (SELECT status FROM period WHERE period = NEW.period) = 'CLOSED'
BEGIN
  SELECT RAISE(IGNORE);
END;
```
