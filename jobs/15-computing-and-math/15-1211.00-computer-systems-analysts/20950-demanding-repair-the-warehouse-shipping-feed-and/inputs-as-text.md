# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Chirikof\_EDI\_Partner\_Guide\_v2.3.pdf

[Open the file](inputs/Chirikof_EDI_Partner_Guide_v2.3.pdf) · PDF, 8 KB

```
--- page 1 of 3 ---
Chirikof Seafoods EDI Partner Guide v2.3
Page 1
EDI Partner Guide: Public Cold Storage
Chirikof Seafoods, Inc., Fishermen's Terminal, Seattle
Version 2.3, 14 October 2025. Questions: Ethan Lynch, elynch@chirikofseafoods.com
1. Scope
This guide is for warehouses that hold Chirikof stock and report receipts, shipments and adjustments to us. We take
X12 version 004010. Our ERP posts from these files without anyone looking at them first, so what you send is what
lands on our books.
Set
Group
Use
Effect on our stock
944
RE
Warehouse stock transfer receipt
Adds cases and pounds
945
SW
Warehouse shipping advice
Takes off cases and pounds. Releases the customer
invoice overnight.
947
AW
Warehouse inventory adjustment
Adds or takes off, by sign
997
FA
Functional acknowledgment, from us
None
2. Connection
AS2 over HTTPS, one interchange per message, signed and encrypted. We return a synchronous MDN once the file
is stored. Posting happens after that, normally within a minute.
Duwamish
Chirikof
ISA qualifier and ID
ZZ / DUWAMISHCOLD
ZZ / CHIRIKOFSEA
GS application code
DUWAMISHCOLD
CHIRIKOFSEA
3. Envelope
Element separator is the asterisk, segment terminator is the tilde, component separator is the greater-than sign.
These are fixed. We can't take another set.
ISA13 runs upward and belongs to one interchange. If an ISA13 comes in that we have already taken from you in the
last 365 days, we do not post it again. We send back the 997 we gave the first time.
We return one 997 group per interchange, with one 997 for each functional group in it, within 15 minutes.
4. Receipt: 944
Segment
Elements we read
W17
02 date, 03 your receipt number, 04 vessel or van
W07
01 cases, 02 CA, 05 item, 08 lot
W20
04 pounds, 05 G, 06 L
W14
01 total cases

--- page 2 of 3 ---
Chirikof Seafoods EDI Partner Guide v2.3
Page 2
5. Shipment: 945
Segment
Elements we read
W06
02 our order number, 03 ship date, 04 bill of lading
N1
01 ST, 02 consignee
G62
01 code 11, 02 date shipped
W27
02 carrier SCAC
LX
01 line counter
W12
02 ordered, 03 shipped, 04 difference, 05 CA, 08 item, 09 lot, 10 pounds, 11 G, 12 L
W03
01 total cases, 02 total pounds, 03 LB
Cases and pounds are always positive on a 945. One order may come on more than one 945, since large orders go
out on two or three trailers. We post each one. We do not compare a 945 with earlier ones for the same order.
6. Adjustment: 947
Segment
Elements we read
W15
01 date, 02 your adjustment number
W19
01 reason, 02 cases, 03 CA, 06 item, 07 lot, 08 pounds, 09 G, 10 L
Reason
Meaning
CT
Count
DM
Damage
RW
Rework from one lot to another. Both lots in the same 947, minus on the old and plus on the new.
WC
Weight correction to a line already shipped. See section 7.
7. Changes after a 945 has gone
A 945 is final once sent. Do not send a second one to change a weight. Send a 947 with reason WC, zero cases, the
item and lot from the 945, and the change in pounds as it affects stock. If the shipment turns out heavier than you told
us, the pounds are negative. In W1502 put WC- and our order number, for example WC-87110.
8. Lots
Letters A to Z, digits and the hyphen, up to 12 characters. A lot we have not seen before is created when the first line
for it posts. Reworked product carries the parent lot number with R on the end.
9. What we do with a bad set
We check syntax one transaction set at a time. A set that fails is reported in the 997 and none of it is posted. Other
sets in the same interchange are posted as normal. We do not telephone about a failed set. The 997 is the notice.
10. Journal import IJ-1
For corrections that can't go through the feed, we load a CSV with a header row and these columns, in this order.
Every row is one posting to stock.
Column
Content
JRN_DATE
YYYY-MM-DD. Must fall in an open period.
DOC_TYPE
944, 945 or 947: the kind of document the row puts right
REF
Our order number, or your receipt or adjustment number, as it was or should have been sent
ITEM
Item number

--- page 3 of 3 ---
Chirikof Seafoods EDI Partner Guide v2.3
Page 3
Column
Content
LOT
Lot, as in section 8
CASES
Whole cases, signed, as they affect stock. A missing shipment is negative. Zero is allowed.
LBS
Pounds to two decimals, signed the same way
REASON
DUP takes off a posting made twice. MIS puts in one that never posted. WGT changes pounds only. MAN
puts right an entry keyed by hand.
ORIG_DATE
Date of the original document
MEMO
Up to 40 characters, no commas
One row for each order line and each posting it puts right. Do not net rows together, because invoicing reads them by
order. Identical rows are each posted. If any row fails, the whole file is refused.
```

## FW\_duplicate\_ship\_advices.eml

[Open the file](inputs/FW_duplicate_ship_advices.eml) · email, 4 KB

```
From: Curtis Petrov <cpetrov@duwamishcold.com>
To: Madison Duncan <mduncan@duwamishcold.com>
Cc: Thuy Kealoha <tkealoha@duwamishcold.com>
Date: Sat, 23 May 2026 07:12:40 -0700
Subject: FW: RE: RE: duplicate ship advices

Madison,

This one is yours. Maxine will write to you direct with what she wants. Miguel finished with us on the 15th so there is no one to ask about the code.

Where I've got to: I think it's the clock. EDI01 was 47 seconds fast until Thuy fixed it on the 14th, and that would put holes between polls. The doubles are the timeouts from Ethan's server move. So my plan for Tuesday is to put 3.3.0 back and resend Chirikof everything from the 16th on. If you want something extra on top, Miguel used to talk about reading with NOLOCK, or going by txn_id in place of the time.

If you think different, tell me, but I need the service back up at 05:00 Tuesday.

Curtis

-----Original Message-----
From: Thuy Kealoha
Sent: Saturday, May 23, 2026 6:51 AM
To: Curtis Petrov
Subject: RE: RE: duplicate ship advices

Copy of the tables is in the folder as wms_extract.sqlite, taken 06:10 this morning from WMSPROD. All owners, 1 April on. Times in it are all the WMSDB01 clock, Pacific. batch_hist is every posting job since 1 April: begin_ts is the BEGIN TRAN, end_ts is the COMMIT, or the ROLLBACK if status is R. inv_txn has the batch that first wrote the row. A reweigh changes the pounds in place and bumps rev, and we don't keep the old pounds.

lot_balance is as of the copy, so it has Friday afternoon and evening in it.

Archive and 997 files are the Chirikof folders only, joined end to end. The log is the whole thing.

Thuy

-----Original Message-----
From: Reggie Boyd
Sent: Friday, May 22, 2026 3:34 PM
To: Curtis Petrov
Subject: RE: RE: duplicate ship advices

88904 left door 6 on the 13th around 2. I have the signed BOL.

On the starred lots you asked about, that's re-glazed product. Same number without the star is the old product and some of it is still in the rack, so they are two different lots. Please don't let anyone merge them.

Reggie

-----Original Message-----
From: Leticia Santos <lsantos@chirikofseafoods.com>
Sent: Friday, May 22, 2026 3:05 PM
To: Curtis Petrov; Maxine Ortega
Cc: Ethan Lynch
Subject: RE: duplicate ship advices

Two things from Finance.

April closed on May 8 and I can't reopen it. The borrowing base certificate on April 30 stock went to the bank on the 12th. If any of this was already wrong at April 30 I need to know by how much, cases and pounds, by item, so I can decide whether to tell them. May is open until June 5.

For the correction file, please use 2:00 pm Friday as the line. Anything finished in your system by then goes in the file. Anything that finished later comes through the feed when it is back on.

Leticia Santos
Controller, Chirikof Seafoods

-----Original Message-----
From: Ethan Lynch <elynch@chirikofseafoods.com>
Sent: Friday, May 22, 2026 1:18 PM
To: Curtis Petrov
Cc: Maxine Ortega
Subject: RE: duplicate ship advices

I'm closing our port at 2:00 today. We can't keep taking these in.

I'm fairly sure it is all the timeouts. We moved the gateway Friday night the 15th and it was slow to send MDNs until Monday, so your side gave up waiting and sent again. Everything looked fine to me before the 16th. I'll send you the ledger for your location tonight so you can compare.

Please don't do a blanket resend. Our side posts whatever comes in on a new control number.

Ethan

-----Original Message-----
From: Maxine Ortega <mortega@chirikofseafoods.com>
Sent: Monday, May 18, 2026 10:12 AM
To: Curtis Petrov
Cc: Ethan Lynch
Subject: duplicate ship advices

Curtis, we have orders from the weekend showing shipped twice. 88964 and 88967 so far and I have not looked at the rest. Cascade already called about an invoice. Can someone look today?

Maxine
```

## IJ1\_template.csv

[Open the file](inputs/IJ1_template.csv) · CSV table, 1 KB

| JRN\_DATE | DOC\_TYPE | REF | ITEM | LOT | CASES | LBS | REASON | ORIG\_DATE | MEMO |
|---|---|---|---|---|---|---|---|---|---|

## chirikof\_ledger\_DUW.xlsx

[Open the file](inputs/chirikof_ledger_DUW.xlsx) · Excel workbook, 172 KB

**Sheet: Postings**

| Inventory postings - Location DUW (Duwamish Cold Storage) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 01-Apr-2026 to 22-May-2026, run 22-May-2026 22:14 UTC by elynch. Cases and pounds are the effect on stock. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Post No | Posted (UTC) | Eff Date | Period | Item | Lot | Doc | Ref | Line | Cases | Lbs | ISA Ctrl | ST Ctrl | Source | User | Memo |
| 640181 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10110 | AR6024-01 | OPN | BAL FWD |   | 563 | 27868.5 |   |   | OPN | system |   |
| 640182 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10110 | AR6043-01 | OPN | BAL FWD |   | 1450 | 71775 |   |   | OPN | system |   |
| 640183 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10110 | KB6011-01 | OPN | BAL FWD |   | 463 | 22918.5 |   |   | OPN | system |   |
| 640184 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10110 | NP6038-01 | OPN | BAL FWD |   | 625 | 30937.5 |   |   | OPN | system |   |
| 640185 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10110 | NP6076-01 | OPN | BAL FWD |   | 2151 | 106474 |   |   | OPN | system |   |
| 640186 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10110 | OD6023-01 | OPN | BAL FWD |   | 1635 | 80932.5 |   |   | OPN | system |   |
| 640187 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10110 | OD6050-01 | OPN | BAL FWD |   | 1756 | 86922 |   |   | OPN | system |   |
| 640188 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10110 | SV6014-01 | OPN | BAL FWD |   | 654 | 32373 |   |   | OPN | system |   |
| 640189 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10118 | KB6065-01 | OPN | BAL FWD |   | 2090 | 103455 |   |   | OPN | system |   |
| 640190 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10118 | NP6017-02 | OPN | BAL FWD |   | 339 | 16780.5 |   |   | OPN | system |   |
| 640191 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10118 | NP6052-01 | OPN | BAL FWD |   | 716 | 35442 |   |   | OPN | system |   |
| 640192 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10118 | SV6015-01 | OPN | BAL FWD |   | 1368 | 67716 |   |   | OPN | system |   |
| 640193 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10118 | SV6046-01 | OPN | BAL FWD |   | 2241 | 110930 |   |   | OPN | system |   |
| 640194 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10118 | SV6050-01 | OPN | BAL FWD |   | 1321 | 65389.5 |   |   | OPN | system |   |
| 640195 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10240 | AR6008-01 | OPN | BAL FWD |   | 1156 | 56268.4 |   |   | OPN | system |   |
| 640196 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10240 | AR6053-01 | OPN | BAL FWD |   | 784 | 38218.1 |   |   | OPN | system |   |
| 640197 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10240 | AR6077-01 | OPN | BAL FWD |   | 1633 | 78525.4 |   |   | OPN | system |   |
| 640198 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10240 | KB6048-01 | OPN | BAL FWD |   | 1084 | 52466 |   |   | OPN | system |   |
| 640199 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10240 | NP6035-01 | OPN | BAL FWD |   | 2051 | 98045.4 |   |   | OPN | system |   |
| 640200 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10240 | NP6038-02 | OPN | BAL FWD |   | 560 | 27197 |   |   | OPN | system |   |
| 640201 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10240 | OD6028-01 | OPN | BAL FWD |   | 1296 | 63213.4 |   |   | OPN | system |   |
| 640202 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10240 | OD6054-01 | OPN | BAL FWD |   | 1028 | 50063.9 |   |   | OPN | system |   |
| 640203 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10240 | SV6075-01 | OPN | BAL FWD |   | 636 | 30572.2 |   |   | OPN | system |   |
| 640204 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10255 | AR6069-01 | OPN | BAL FWD |   | 2239 | 89560 |   |   | OPN | system |   |
| 640205 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10255 | KB6008-01 | OPN | BAL FWD |   | 505 | 20200 |   |   | OPN | system |   |
| 640206 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10255 | KB6066-01 | OPN | BAL FWD |   | 1017 | 40680 |   |   | OPN | system |   |
| 640207 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10255 | NP6019-01 | OPN | BAL FWD |   | 1601 | 64040 |   |   | OPN | system |   |
| 640208 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10255 | NP6056-01 | OPN | BAL FWD |   | 1221 | 48840 |   |   | OPN | system |   |
| 640209 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10255 | NP6064-01 | OPN | BAL FWD |   | 2371 | 94840 |   |   | OPN | system |   |
| 640210 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10255 | NP6074-01 | OPN | BAL FWD |   | 2317 | 92680 |   |   | OPN | system |   |
| 640211 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10255 | OD6070-02 | OPN | BAL FWD |   | 1623 | 64920 |   |   | OPN | system |   |
| 640212 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10255 | SV6035-01 | OPN | BAL FWD |   | 529 | 21160 |   |   | OPN | system |   |
| 640213 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10325 | AR6013-01 | OPN | BAL FWD |   | 957 | 50386.9 |   |   | OPN | system |   |
| 640214 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10325 | KB6060-01 | OPN | BAL FWD |   | 303 | 15384.5 |   |   | OPN | system |   |
| 640215 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10325 | NP6035-02 | OPN | BAL FWD |   | 412 | 21678.2 |   |   | OPN | system |   |
| 640216 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10325 | SV6048-01 | OPN | BAL FWD |   | 2010 | 104724 |   |   | OPN | system |   |
| 640217 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10331 | AR6068-01 | OPN | BAL FWD |   | 393 | 21007 |   |   | OPN | system |   |
| 640218 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10331 | AR6078-01 | OPN | BAL FWD |   | 1531 | 81224 |   |   | OPN | system |   |
| 640219 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10331 | KB6068-01 | OPN | BAL FWD |   | 1933 | 103966 |   |   | OPN | system |   |
| 640220 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10331 | NP6010-01 | OPN | BAL FWD |   | 713 | 37569 |   |   | OPN | system |   |
| 640221 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10331 | NP6020-01 | OPN | BAL FWD |   | 1390 | 74050.1 |   |   | OPN | system |   |
| 640222 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10331 | OD6026-01 | OPN | BAL FWD |   | 995 | 54073.8 |   |   | OPN | system |   |
| 640223 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10331 | SV6050-02 | OPN | BAL FWD |   | 1184 | 62010.7 |   |   | OPN | system |   |
| 640224 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10410 | AR6073-01 | OPN | BAL FWD |   | 426 | 26491 |   |   | OPN | system |   |
| 640225 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10410 | AR6087-01 | OPN | BAL FWD |   | 1249 | 77548.5 |   |   | OPN | system |   |
| 640226 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10410 | KB6028-01 | OPN | BAL FWD |   | 1408 | 87478.8 |   |   | OPN | system |   |
| 640227 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10410 | NP6019-02 | OPN | BAL FWD |   | 751 | 45871.4 |   |   | OPN | system |   |
| 640228 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10410 | NP6021-01 | OPN | BAL FWD |   | 466 | 29195.9 |   |   | OPN | system |   |
| 640229 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10410 | NP6032-01 | OPN | BAL FWD |   | 1297 | 79914.6 |   |   | OPN | system |   |
| 640230 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10410 | OD6017-01 | OPN | BAL FWD |   | 278 | 17332.9 |   |   | OPN | system |   |
| 640231 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10410 | OD6070-01 | OPN | BAL FWD |   | 1876 | 114582 |   |   | OPN | system |   |
| 640232 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10410 | SV6013-01 | OPN | BAL FWD |   | 1539 | 96646.4 |   |   | OPN | system |   |
| 640233 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10410 | SV6036-01 | OPN | BAL FWD |   | 596 | 36998.1 |   |   | OPN | system |   |
| 640234 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10520 | AR6084-01 | OPN | BAL FWD |   | 579 | 17370 |   |   | OPN | system |   |
| 640235 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10520 | KB6072-01 | OPN | BAL FWD |   | 1467 | 44010 |   |   | OPN | system |   |
| 640236 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10520 | KB6082-01 | OPN | BAL FWD |   | 2143 | 64290 |   |   | OPN | system |   |
| 640237 | 2026-04-01 07:00 | 2026-04-01 | 2026-04 | 10520 | NP6017-01 | OPN | BAL FWD |   | 2320 | 69600 |   |   | OPN | system |   |

… (2,026 more rows in the original file)

**Sheet: On hand**

| On hand by lot - Location DUW - 22-May-2026 22:14 UTC |   |   |   |   |
|---|---|---|---|---|
| Item | Description | Lot | Cases | Lbs |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | AR6024-01 | 98 | 4851 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | AR6043-01 | 1258 | 62271 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | AR6095-01 | 148 | 7326 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | AR6096-04 | 300 | 14850 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | AR6122-03 | 132 | 6534 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | AR6131-03 | 94 | 4653 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | KB6011-01 | 61 | 3019.5 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | KB6084-01 | 297 | 14701.5 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | KB6086-02 | 88 | 4356 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | KB6092-02 | 80 | 3960 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | KB6093-01 | 95 | 4702.5 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | KB6093-02 | 46 | 2277 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | KB6094-01 | 66 | 3267 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | KB6095-02 | 38 | 1881 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | KB6095-05 | 20 | 990 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | KB6097-01 | 112 | 5544 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | KB6097-02 | 249 | 12325.5 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | KB6100-01 | 80 | 3960 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | KB6112-01 | 157 | 7771.5 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | KB6121-03 | -24 | -1188 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | KB6123-02 | 400 | 19800 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | KB6127-01 | 60 | 2970 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | NP6038-01 | 233 | 11533.5 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | NP6076-01 | 1826 | 90387 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | NP6104-02 | 328 | 16236 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | NP6107-01 | 54 | 2673 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | NP6124-02 | 216 | 10692 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | NP6124-05 | -108 | -5346 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | NP6124-06 | 310 | 15345 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | NP6127-02 | 321 | 15889.5 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | OD6023-01 | 1461 | 72319.5 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | OD6050-01 | 1152 | 57024 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | OD6083-01 | 68 | 3366 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | OD6100-01 | 91 | 4504.5 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | OD6120-06 | 120 | 5940 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | OD6135-01 | 350 | 17325 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | SV6014-01 | 192 | 9504 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | SV6088-01 | 70 | 3465 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | SV6089-01 | 44 | 2178 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | SV6122-01 | 176 | 8712 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | SV6124-02 | -150 | -7425 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | SV6130-02 | 380 | 18810 |
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | SV6135-01 | 264 | 13068 |
| 10118 | POLLOCK MINCE BLOCK 3/16.5 LB | AR6091-02 | 72 | 3564 |
| 10118 | POLLOCK MINCE BLOCK 3/16.5 LB | AR6091-03 | 43 | 2128.5 |
| 10118 | POLLOCK MINCE BLOCK 3/16.5 LB | AR6094-02 | 55 | 2722.5 |
| 10118 | POLLOCK MINCE BLOCK 3/16.5 LB | AR6101-01 | 84 | 4158 |
| 10118 | POLLOCK MINCE BLOCK 3/16.5 LB | AR6101-02 | 90 | 4455 |
| 10118 | POLLOCK MINCE BLOCK 3/16.5 LB | AR6114-03 | 208 | 10296 |
| 10118 | POLLOCK MINCE BLOCK 3/16.5 LB | AR6115-01 | 200 | 9900 |
| 10118 | POLLOCK MINCE BLOCK 3/16.5 LB | AR6115-02 | 132 | 6534 |
| 10118 | POLLOCK MINCE BLOCK 3/16.5 LB | AR6120-01 | 150 | 7425 |
| 10118 | POLLOCK MINCE BLOCK 3/16.5 LB | AR6122-01 | 328 | 16236 |
| 10118 | POLLOCK MINCE BLOCK 3/16.5 LB | AR6122-02 | 376 | 18612 |
| 10118 | POLLOCK MINCE BLOCK 3/16.5 LB | AR6132-05 | 80 | 3960 |
| 10118 | POLLOCK MINCE BLOCK 3/16.5 LB | KB6065-01 | 1862 | 92169 |
| 10118 | POLLOCK MINCE BLOCK 3/16.5 LB | KB6095-01 | 60 | 2970 |
| 10118 | POLLOCK MINCE BLOCK 3/16.5 LB | KB6098-01 | 144 | 7128 |

… (454 more rows in the original file)

## chk\_inbound\_997.edi

[Open the file](inputs/chk_inbound_997.edi) · EDI file, 207 KB

```
==> CHK_000052313.997  2026-04-01 07:20
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260401*0720*U*00401*000052313*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260401*0720*52313*X*004010~
ST*997*0001~
AK1*SW*6121~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52313~
IEA*1*000052313~

==> CHK_000052314.997  2026-04-01 09:05
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260401*0905*U*00401*000052314*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260401*0905*52314*X*004010~
ST*997*0001~
AK1*SW*6122~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52314~
IEA*1*000052314~

==> CHK_000052315.997  2026-04-01 09:50
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260401*0950*U*00401*000052315*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260401*0950*52315*X*004010~
ST*997*0001~
AK1*AW*6123~
AK2*947*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52315~
IEA*1*000052315~

==> CHK_000052316.997  2026-04-01 10:25
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260401*1025*U*00401*000052316*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260401*1025*52316*X*004010~
ST*997*0001~
AK1*SW*6124~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52316~
IEA*1*000052316~

==> CHK_000052317.997  2026-04-01 10:30
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260401*1030*U*00401*000052317*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260401*1030*52317*X*004010~
ST*997*0001~
AK1*SW*6125~
AK2*945*0001~
AK5*A~
AK2*945*0002~
AK5*A~
AK9*A*2*2*2~
SE*8*0001~
GE*1*52317~
IEA*1*000052317~

==> CHK_000052318.997  2026-04-01 10:35
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260401*1035*U*00401*000052318*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260401*1035*52318*X*004010~
ST*997*0001~
AK1*SW*6126~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52318~
IEA*1*000052318~

==> CHK_000052320.997  2026-04-01 11:45
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260401*1145*U*00401*000052320*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260401*1145*52320*X*004010~
ST*997*0001~
AK1*SW*6127~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52320~
IEA*1*000052320~

==> CHK_000052321.997  2026-04-01 12:20
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260401*1220*U*00401*000052321*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260401*1220*52321*X*004010~
ST*997*0001~
AK1*SW*6128~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52321~
IEA*1*000052321~

==> CHK_000052322.997  2026-04-01 13:15
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260401*1315*U*00401*000052322*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260401*1315*52322*X*004010~
ST*997*0001~
AK1*SW*6129~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52322~
IEA*1*000052322~

==> CHK_000052325.997  2026-04-01 15:20
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260401*1520*U*00401*000052325*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260401*1520*52325*X*004010~
ST*997*0001~
AK1*SW*6130~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52325~
IEA*1*000052325~

==> CHK_000052326.997  2026-04-01 15:25
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260401*1525*U*00401*000052326*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260401*1525*52326*X*004010~
ST*997*0001~
AK1*SW*6131~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52326~
IEA*1*000052326~

==> CHK_000052327.997  2026-04-01 16:35
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260401*1635*U*00401*000052327*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260401*1635*52327*X*004010~
ST*997*0001~
AK1*RE*6132~
AK2*944*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52327~
IEA*1*000052327~

==> CHK_000052329.997  2026-04-01 18:20
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260401*1820*U*00401*000052329*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260401*1820*52329*X*004010~
ST*997*0001~
AK1*SW*6133~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52329~
IEA*1*000052329~

==> CHK_000052330.997  2026-04-01 18:55
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260401*1855*U*00401*000052330*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260401*1855*52330*X*004010~
ST*997*0001~
AK1*SW*6134~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52330~
IEA*1*000052330~

==> CHK_000052332.997  2026-04-01 20:25
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260401*2025*U*00401*000052332*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260401*2025*52332*X*004010~
ST*997*0001~
AK1*SW*6135~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52332~
IEA*1*000052332~

==> CHK_000052333.997  2026-04-01 20:30
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260401*2030*U*00401*000052333*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260401*2030*52333*X*004010~
ST*997*0001~
AK1*SW*6136~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52333~
IEA*1*000052333~

==> CHK_000052335.997  2026-04-01 20:35
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260401*2035*U*00401*000052335*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260401*2035*52335*X*004010~
ST*997*0001~
AK1*SW*6137~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52335~
IEA*1*000052335~

==> CHK_000052336.997  2026-04-01 21:05
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260401*2105*U*00401*000052336*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260401*2105*52336*X*004010~
ST*997*0001~
AK1*SW*6138~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52336~
IEA*1*000052336~

==> CHK_000052337.997  2026-04-02 06:00
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260402*0600*U*00401*000052337*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260402*0600*52337*X*004010~
ST*997*0001~
AK1*SW*6139~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52337~
IEA*1*000052337~

==> CHK_000052338.997  2026-04-02 06:30
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260402*0630*U*00401*000052338*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260402*0630*52338*X*004010~
ST*997*0001~
AK1*AW*6140~
AK2*947*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52338~
IEA*1*000052338~

==> CHK_000052340.997  2026-04-02 07:35
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260402*0735*U*00401*000052340*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260402*0735*52340*X*004010~
ST*997*0001~
AK1*AW*6141~
AK2*947*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52340~
IEA*1*000052340~

==> CHK_000052344.997  2026-04-02 10:55
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260402*1055*U*00401*000052344*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260402*1055*52344*X*004010~
ST*997*0001~
AK1*AW*6142~
AK2*947*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52344~
IEA*1*000052344~

==> CHK_000052345.997  2026-04-02 11:55
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260402*1155*U*00401*000052345*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260402*1155*52345*X*004010~
ST*997*0001~
AK1*SW*6143~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52345~
IEA*1*000052345~

==> CHK_000052348.997  2026-04-02 13:15
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260402*1315*U*00401*000052348*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260402*1315*52348*X*004010~
ST*997*0001~
AK1*RE*6144~
AK2*944*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
ST*997*0002~
AK1*SW*6145~
AK2*945*0002~
AK5*A~
AK9*A*1*1*1~
SE*6*0002~
GE*2*52348~
IEA*1*000052348~

==> CHK_000052350.997  2026-04-02 13:40
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260402*1340*U*00401*000052350*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260402*1340*52350*X*004010~
ST*997*0001~
AK1*SW*6146~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52350~
IEA*1*000052350~

==> CHK_000052352.997  2026-04-02 15:10
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260402*1510*U*00401*000052352*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260402*1510*52352*X*004010~
ST*997*0001~
AK1*AW*6147~
AK2*947*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52352~
IEA*1*000052352~

==> CHK_000052354.997  2026-04-02 16:25
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260402*1625*U*00401*000052354*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260402*1625*52354*X*004010~
ST*997*0001~
AK1*SW*6148~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52354~
IEA*1*000052354~

==> CHK_000052356.997  2026-04-02 17:15
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260402*1715*U*00401*000052356*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260402*1715*52356*X*004010~
ST*997*0001~
AK1*SW*6149~
AK2*945*0001~
AK5*A~
AK2*945*0002~
AK5*A~
AK9*A*2*2*2~
SE*8*0001~
GE*1*52356~
IEA*1*000052356~

==> CHK_000052357.997  2026-04-02 17:50
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260402*1750*U*00401*000052357*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260402*1750*52357*X*004010~
ST*997*0001~
AK1*SW*6150~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52357~
IEA*1*000052357~

==> CHK_000052359.997  2026-04-02 18:55
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260402*1855*U*00401*000052359*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260402*1855*52359*X*004010~
ST*997*0001~
AK1*AW*6151~
AK2*947*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52359~
IEA*1*000052359~

==> CHK_000052360.997  2026-04-02 19:05
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260402*1905*U*00401*000052360*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260402*1905*52360*X*004010~
ST*997*0001~
AK1*SW*6152~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52360~
IEA*1*000052360~

==> CHK_000052363.997  2026-04-02 21:20
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260402*2120*U*00401*000052363*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260402*2120*52363*X*004010~
ST*997*0001~
AK1*AW*6153~
AK2*947*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52363~
IEA*1*000052363~

==> CHK_000052365.997  2026-04-03 06:35
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260403*0635*U*00401*000052365*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260403*0635*52365*X*004010~
ST*997*0001~
AK1*SW*6154~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52365~
IEA*1*000052365~

==> CHK_000052369.997  2026-04-03 08:00
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260403*0800*U*00401*000052369*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260403*0800*52369*X*004010~
ST*997*0001~
AK1*SW*6155~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52369~
IEA*1*000052369~

==> CHK_000052372.997  2026-04-03 09:10
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260403*0910*U*00401*000052372*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260403*0910*52372*X*004010~
ST*997*0001~
AK1*SW*6156~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52372~
IEA*1*000052372~

==> CHK_000052373.997  2026-04-03 09:34
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260403*0934*U*00401*000052373*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260403*0934*52373*X*004010~
ST*997*0001~
AK1*SW*6157~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52373~
IEA*1*000052373~

==> CHK_000052374.997  2026-04-03 09:35
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260403*0935*U*00401*000052374*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260403*0935*52374*X*004010~
ST*997*0001~
AK1*SW*6158~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52374~
IEA*1*000052374~

==> CHK_000052375.997  2026-04-03 09:40
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260403*0940*U*00401*000052375*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260403*0940*52375*X*004010~
ST*997*0001~
AK1*SW*6159~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52375~
IEA*1*000052375~

==> CHK_000052376.997  2026-04-03 09:45
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260403*0945*U*00401*000052376*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260403*0945*52376*X*004010~
ST*997*0001~
AK1*SW*6160~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52376~
IEA*1*000052376~

==> CHK_000052377.997  2026-04-03 10:05
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260403*1005*U*00401*000052377*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260403*1005*52377*X*004010~
ST*997*0001~
AK1*SW*6161~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52377~
IEA*1*000052377~

==> CHK_000052379.997  2026-04-03 11:15
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260403*1115*U*00401*000052379*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260403*1115*52379*X*004010~
ST*997*0001~
AK1*SW*6162~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52379~
IEA*1*000052379~

==> CHK_000052381.997  2026-04-03 13:40
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260403*1340*U*00401*000052381*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260403*1340*52381*X*004010~
ST*997*0001~
AK1*RE*6163~
AK2*944*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52381~
IEA*1*000052381~

==> CHK_000052382.997  2026-04-03 14:45
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260403*1445*U*00401*000052382*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260403*1445*52382*X*004010~
ST*997*0001~
AK1*RE*6164~
AK2*944*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52382~
IEA*1*000052382~

==> CHK_000052383.997  2026-04-03 15:15
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260403*1515*U*00401*000052383*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260403*1515*52383*X*004010~
ST*997*0001~
AK1*SW*6165~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52383~
IEA*1*000052383~

==> CHK_000052384.997  2026-04-03 15:45
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260403*1545*U*00401*000052384*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260403*1545*52384*X*004010~
ST*997*0001~
AK1*SW*6166~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52384~
IEA*1*000052384~

==> CHK_000052385.997  2026-04-03 16:00
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260403*1600*U*00401*000052385*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260403*1600*52385*X*004010~
ST*997*0001~
AK1*AW*6167~
AK2*947*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52385~
IEA*1*000052385~

==> CHK_000052386.997  2026-04-03 16:25
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260403*1625*U*00401*000052386*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260403*1625*52386*X*004010~
ST*997*0001~
AK1*SW*6168~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52386~
IEA*1*000052386~

==> CHK_000052389.997  2026-04-03 17:50
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260403*1750*U*00401*000052389*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260403*1750*52389*X*004010~
ST*997*0001~
AK1*SW*6169~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52389~
IEA*1*000052389~

==> CHK_000052390.997  2026-04-03 18:10
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260403*1810*U*00401*000052390*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260403*1810*52390*X*004010~
ST*997*0001~
AK1*SW*6170~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52390~
IEA*1*000052390~

==> CHK_000052391.997  2026-04-03 19:10
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260403*1910*U*00401*000052391*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260403*1910*52391*X*004010~
ST*997*0001~
AK1*SW*6171~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52391~
IEA*1*000052391~

==> CHK_000052392.997  2026-04-03 20:25
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260403*2025*U*00401*000052392*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260403*2025*52392*X*004010~
ST*997*0001~
AK1*SW*6172~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52392~
IEA*1*000052392~

==> CHK_000052394.997  2026-04-04 07:15
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260404*0715*U*00401*000052394*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260404*0715*52394*X*004010~
ST*997*0001~
AK1*SW*6173~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52394~
IEA*1*000052394~

==> CHK_000052395.997  2026-04-04 10:55
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260404*1055*U*00401*000052395*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260404*1055*52395*X*004010~
ST*997*0001~
AK1*SW*6174~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52395~
IEA*1*000052395~

==> CHK_000052396.997  2026-04-04 11:25
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260404*1125*U*00401*000052396*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260404*1125*52396*X*004010~
ST*997*0001~
AK1*SW*6175~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52396~
IEA*1*000052396~

==> CHK_000052397.997  2026-04-04 14:15
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260404*1415*U*00401*000052397*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260404*1415*52397*X*004010~
ST*997*0001~
AK1*SW*6176~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52397~
IEA*1*000052397~

==> CHK_000052398.997  2026-04-04 14:25
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260404*1425*U*00401*000052398*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260404*1425*52398*X*004010~
ST*997*0001~
AK1*RE*6177~
AK2*944*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52398~
IEA*1*000052398~

==> CHK_000052399.997  2026-04-06 07:15
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260406*0715*U*00401*000052399*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260406*0715*52399*X*004010~
ST*997*0001~
AK1*RE*6178~
AK2*944*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52399~
IEA*1*000052399~

==> CHK_000052401.997  2026-04-06 09:35
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260406*0935*U*00401*000052401*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260406*0935*52401*X*004010~
ST*997*0001~
AK1*SW*6179~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52401~
IEA*1*000052401~

==> CHK_000052402.997  2026-04-06 10:00
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260406*1000*U*00401*000052402*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260406*1000*52402*X*004010~
ST*997*0001~
AK1*SW*6180~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52402~
IEA*1*000052402~

==> CHK_000052404.997  2026-04-06 10:35
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260406*1035*U*00401*000052404*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260406*1035*52404*X*004010~
ST*997*0001~
AK1*SW*6181~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52404~
IEA*1*000052404~

==> CHK_000052407.997  2026-04-06 13:05
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260406*1305*U*00401*000052407*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260406*1305*52407*X*004010~
ST*997*0001~
AK1*SW*6182~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52407~
IEA*1*000052407~

==> CHK_000052409.997  2026-04-06 14:05
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260406*1405*U*00401*000052409*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260406*1405*52409*X*004010~
ST*997*0001~
AK1*SW*6183~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52409~
IEA*1*000052409~

==> CHK_000052410.997  2026-04-06 14:25
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260406*1425*U*00401*000052410*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260406*1425*52410*X*004010~
ST*997*0001~
AK1*SW*6184~
AK2*945*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52410~
IEA*1*000052410~

==> CHK_000052414.997  2026-04-06 16:40
ISA*00*          *00*          *ZZ*CHIRIKOFSEA    *ZZ*DUWAMISHCOLD   *260406*1640*U*00401*000052414*0*P*>~
GS*FA*CHIRIKOFSEA*DUWAMISHCOLD*20260406*1640*52414*X*004010~
ST*997*0001~
AK1*AW*6185~
AK2*947*0001~
AK5*A~
AK9*A*1*1*1~
SE*6*0001~
GE*1*52414~
IEA*1*000052414~

==> CHK_000052415.997  2026-04-06 17:10

… (the rest is in the original file)
```

## chk\_outbound\_archive.edi

[Open the file](inputs/chk_outbound_archive.edi) · EDI file, 354 KB

```
==> CHK_000003619.edi  2026-04-01 07:20
ISA*00*          *00*          *ZZ*DUWAMISHCOLD   *ZZ*CHIRIKOFSEA    *260401*0720*U*00401*000003619*0*P*>~
GS*SW*DUWAMISHCOLD*CHIRIKOFSEA*20260401*0720*6121*X*004010~
ST*945*0001~
W06*F*88103*20260401*557018~
N1*ST*HARVEST LINE INSTITUTIONAL~
G62*11*20260401~
W27*M*HJMU~
LX*1~
W12*CC*72*72*0*CA**VN*10520*NP6079-01*2160.00*G*L~
LX*2~
W12*CC*24*24*0*CA**VN*10331*NP6010-01*1244.70*G*L~
LX*3~
W12*CC*80*80*0*CA**VN*10705*KB6039-01*4028.50*G*L~
W03*176*7433.20*LB~
SE*13*0001~
GE*1*6121~
IEA*1*000003619~

==> CHK_000003620.edi  2026-04-01 09:05
ISA*00*          *00*          *ZZ*DUWAMISHCOLD   *ZZ*CHIRIKOFSEA    *260401*0905*U*00401*000003620*0*P*>~
GS*SW*DUWAMISHCOLD*CHIRIKOFSEA*20260401*0905*6122*X*004010~
ST*945*0001~
W06*F*88104*20260401*557019~
N1*ST*SUNRISE SURIMI CO LTD~
G62*11*20260401~
W27*M*LYNR~
LX*1~
W12*CC*12*12*0*CA**VN*10410*NP6021-01*763.30*G*L~
LX*2~
W12*CC*30*30*0*CA**VN*10705*AR6017-01*1524.10*G*L~
W03*42*2287.40*LB~
SE*11*0001~
GE*1*6122~
IEA*1*000003620~

==> CHK_000003621.edi  2026-04-01 09:50
ISA*00*          *00*          *ZZ*DUWAMISHCOLD   *ZZ*CHIRIKOFSEA    *260401*0950*U*00401*000003621*0*P*>~
GS*AW*DUWAMISHCOLD*CHIRIKOFSEA*20260401*0950*6123*X*004010~
ST*947*0001~
W15*20260401*AJ70220~
W19*DM*-5*CA**VN*10520*NP6085-01*-150.00*G*L~
SE*4*0001~
GE*1*6123~
IEA*1*000003621~

==> CHK_000003622.edi  2026-04-01 10:25
ISA*00*          *00*          *ZZ*DUWAMISHCOLD   *ZZ*CHIRIKOFSEA    *260401*1025*U*00401*000003622*0*P*>~
GS*SW*DUWAMISHCOLD*CHIRIKOFSEA*20260401*1025*6124*X*004010~
ST*945*0001~
W06*F*88105*20260401*557023~
N1*ST*NORDHAVN TRADING BV~
G62*11*20260401~
W27*M*PNWT~
LX*1~
W12*CC*64*64*0*CA**VN*10410*SV6036-01*3850.50*G*L~
LX*2~
W12*CC*32*32*0*CA**VN*10520*KB6072-01*960.00*G*L~
LX*3~
W12*CC*15*15*0*CA**VN*10240*AR6008-01*731.30*G*L~
LX*4~
W12*CC*32*32*0*CA**VN*10255*KB6008-01*1280.00*G*L~
LX*5~
W12*CC*40*40*0*CA**VN*10118*NP6017-02*1980.00*G*L~
W03*183*8801.80*LB~
SE*17*0001~
GE*1*6124~
IEA*1*000003622~

==> CHK_000003623.edi  2026-04-01 10:30
ISA*00*          *00*          *ZZ*DUWAMISHCOLD   *ZZ*CHIRIKOFSEA    *260401*1030*U*00401*000003623*0*P*>~
GS*SW*DUWAMISHCOLD*CHIRIKOFSEA*20260401*1030*6125*X*004010~
ST*945*0001~
W06*F*88107*20260401*557027~
N1*ST*SUNRISE SURIMI CO LTD~
G62*11*20260401~
W27*M*HJMU~
LX*1~
W12*CC*96*96*0*CA**VN*10118*NP6017-02*4752.00*G*L~
LX*2~
W12*CC*64*64*0*CA**VN*10325*SV6048-01*3335.20*G*L~
W03*160*8087.20*LB~
SE*11*0001~
ST*945*0002~
W06*F*88110*20260401*557029~
N1*ST*HANSHIN SUISAN KK~
G62*11*20260401~
W27*M*HJMU~
LX*1~
W12*CC*18*18*0*CA**VN*10331*KB6068-01*966.60*G*L~
LX*2~
W12*CC*12*12*0*CA**VN*10255*SV6035-01*480.00*G*L~
W03*30*1446.60*LB~
SE*11*0002~
GE*2*6125~
IEA*1*000003623~

==> CHK_000003624.edi  2026-04-01 10:35
ISA*00*          *00*          *ZZ*DUWAMISHCOLD   *ZZ*CHIRIKOFSEA    *260401*1035*U*00401*000003624*0*P*>~
GS*SW*DUWAMISHCOLD*CHIRIKOFSEA*20260401*1035*6126*X*004010~
ST*945*0001~
W06*F*88111*20260401*557030~
N1*ST*HANSHIN SUISAN KK~
G62*11*20260401~
W27*M*HJMU~
LX*1~
W12*CC*30*30*0*CA**VN*10110*OD6023-01*1485.00*G*L~
LX*2~
W12*CC*24*24*0*CA**VN*10110*KB6011-01*1188.00*G*L~
LX*3~
W12*CC*10*10*0*CA**VN*10705*SV6029-01*503.20*G*L~
W03*64*3176.20*LB~
SE*13*0001~
GE*1*6126~
IEA*1*000003624~

==> CHK_000003625.edi  2026-04-01 11:45
ISA*00*          *00*          *ZZ*DUWAMISHCOLD   *ZZ*CHIRIKOFSEA    *260401*1145*U*00401*000003625*0*P*>~
GS*SW*DUWAMISHCOLD*CHIRIKOFSEA*20260401*1145*6127*X*004010~
ST*945*0001~
W06*F*88114*20260401*557035~
N1*ST*NORDHAVN TRADING BV~
G62*11*20260401~
W27*M*CRDG~
LX*1~
W12*CC*10*10*0*CA**VN*10705*NP6020-02*507.40*G*L~
LX*2~
W12*CC*20*20*0*CA**VN*10255*NP6019-01*800.00*G*L~
LX*3~
W12*CC*30*30*0*CA**VN*10830*OD6024-01*1488.00*G*L~
LX*4~
W12*CC*50*50*0*CA**VN*10110*SV6014-01*2475.00*G*L~
LX*5~
W12*CC*10*10*0*CA**VN*10410*OD6017-01*620.30*G*L~
LX*6~
W12*CC*72*72*0*CA**VN*10705*SV6029-01*3697.50*G*L~
W03*192*9588.20*LB~
SE*19*0001~
GE*1*6127~
IEA*1*000003625~

==> CHK_000003626.edi  2026-04-01 12:20
ISA*00*          *00*          *ZZ*DUWAMISHCOLD   *ZZ*CHIRIKOFSEA    *260401*1220*U*00401*000003626*0*P*>~
GS*SW*DUWAMISHCOLD*CHIRIKOFSEA*20260401*1220*6128*X*004010~
ST*945*0001~
W06*F*88117*20260401*557039~
N1*ST*SUNRISE SURIMI CO LTD~
G62*11*20260401~
W27*M*CRDG~
LX*1~
W12*CC*18*18*0*CA**VN*10255*KB6008-01*720.00*G*L~
LX*2~
W12*CC*32*32*0*CA**VN*10410*KB6028-01*2006.40*G*L~
W03*50*2726.40*LB~
SE*11*0001~
GE*1*6128~
IEA*1*000003626~

==> CHK_000003627.edi  2026-04-01 13:15
ISA*00*          *00*          *ZZ*DUWAMISHCOLD   *ZZ*CHIRIKOFSEA    *260401*1315*U*00401*000003627*0*P*>~
GS*SW*DUWAMISHCOLD*CHIRIKOFSEA*20260401*1315*6129*X*004010~
ST*945*0001~
W06*F*88118*20260401*557043~
N1*ST*GREAT LAKES FISH DIST~
G62*11*20260401~
W27*M*HJMU~
LX*1~
W12*CC*40*40*0*CA**VN*10705*AR6025-01*2042.70*G*L~
LX*2~
W12*CC*10*10*0*CA**VN*10705*AR6017-01*519.60*G*L~
LX*3~
W12*CC*12*12*0*CA**VN*10520*NP6085-01*360.00*G*L~
LX*4~
W12*CC*24*24*0*CA**VN*10255*NP6074-01*960.00*G*L~
LX*5~
W12*CC*32*32*0*CA**VN*10830*OD6024-01*1587.20*G*L~
LX*6~
W12*CC*60*60*0*CA**VN*10410*NP6019-02*3627.80*G*L~
W03*178*9097.30*LB~
SE*19*0001~
GE*1*6129~
IEA*1*000003627~

==> CHK_000003628.edi  2026-04-01 15:20
ISA*00*          *00*          *ZZ*DUWAMISHCOLD   *ZZ*CHIRIKOFSEA    *260401*1520*U*00401*000003628*0*P*>~
GS*SW*DUWAMISHCOLD*CHIRIKOFSEA*20260401*1520*6130*X*004010~
ST*945*0001~
W06*F*88119*20260401*557050~
N1*ST*NORDHAVN TRADING BV~
G62*11*20260401~
W27*M*MTSN~
LX*1~
W12*CC*54*54*0*CA**VN*10830*OD6024-01*2678.40*G*L~
LX*2~
W12*CC*60*60*0*CA**VN*10255*OD6070-02*2400.00*G*L~
W03*114*5078.40*LB~
SE*11*0001~
GE*1*6130~
IEA*1*000003628~

==> CHK_000003629.edi  2026-04-01 15:25
ISA*00*          *00*          *ZZ*DUWAMISHCOLD   *ZZ*CHIRIKOFSEA    *260401*1525*U*00401*000003629*0*P*>~
GS*SW*DUWAMISHCOLD*CHIRIKOFSEA*20260401*1525*6131*X*004010~
ST*945*0001~
W06*F*88119*20260401*557050~
N1*ST*NORDHAVN TRADING BV~
G62*11*20260401~
W27*M*MTSN~
LX*1~
W12*CC*72*72*0*CA**VN*10325*AR6013-01*3856.80*G*L~
LX*2~
W12*CC*32*32*0*CA**VN*10410*SV6013-01*1976.50*G*L~
W03*104*5833.30*LB~
SE*11*0001~
GE*1*6131~
IEA*1*000003629~

==> CHK_000003630.edi  2026-04-01 16:35
ISA*00*          *00*          *ZZ*DUWAMISHCOLD   *ZZ*CHIRIKOFSEA    *260401*1635*U*00401*000003630*0*P*>~
GS*RE*DUWAMISHCOLD*CHIRIKOFSEA*20260401*1635*6132*X*004010~
ST*944*0001~
W17*F*20260401*R41379*V0905~
W07*320*CA**VN*10520***KB6082-02~
W20*1***9600.00*G*L~
W07*384*CA**VN*10520***SV6084-01~
W20*1***11520.00*G*L~
W07*190*CA**VN*10520***NP6086-01~
W20*1***5700.00*G*L~
W07*400*CA**VN*10110***KB6084-01~
W20*1***19800.00*G*L~
W07*150*CA**VN*10110***SV6088-01~
W20*1***7425.00*G*L~
W07*340*CA**VN*10110***OD6083-01~
W20*1***16830.00*G*L~
W14*1784~
SE*16*0001~
GE*1*6132~
IEA*1*000003630~

==> CHK_000003631.edi  2026-04-01 18:20
ISA*00*          *00*          *ZZ*DUWAMISHCOLD   *ZZ*CHIRIKOFSEA    *260401*1820*U*00401*000003631*0*P*>~
GS*SW*DUWAMISHCOLD*CHIRIKOFSEA*20260401*1820*6133*X*004010~
ST*945*0001~
W06*F*88121*20260401*557054~
N1*ST*GREAT LAKES FISH DIST~
G62*11*20260401~
W27*M*SKGT~
LX*1~
W12*CC*15*15*0*CA**VN*10331*NP6010-01*795.20*G*L~
W03*15*795.20*LB~
SE*9*0001~
GE*1*6133~
IEA*1*000003631~

==> CHK_000003632.edi  2026-04-01 18:55
ISA*00*          *00*          *ZZ*DUWAMISHCOLD   *ZZ*CHIRIKOFSEA    *260401*1855*U*00401*000003632*0*P*>~
GS*SW*DUWAMISHCOLD*CHIRIKOFSEA*20260401*1855*6134*X*004010~
ST*945*0001~
W06*F*88124*20260401*557055~
N1*ST*TIDEWATER RESTAURANT SUPPLY~
G62*11*20260401~
W27*M*CRDG~
LX*1~
W12*CC*54*54*0*CA**VN*10118*NP6052-01*2673.00*G*L~
LX*2~
W12*CC*54*54*0*CA**VN*10110*OD6050-01*2673.00*G*L~
LX*3~
W12*CC*72*72*0*CA**VN*10520*KB6072-01*2160.00*G*L~
LX*4~
W12*CC*50*50*0*CA**VN*10410*AR6087-01*3152.40*G*L~
W03*230*10658.40*LB~
SE*15*0001~
GE*1*6134~
IEA*1*000003632~

==> CHK_000003633.edi  2026-04-01 20:25
ISA*00*          *00*          *ZZ*DUWAMISHCOLD   *ZZ*CHIRIKOFSEA    *260401*2025*U*00401*000003633*0*P*>~
GS*SW*DUWAMISHCOLD*CHIRIKOFSEA*20260401*2025*6135*X*004010~
ST*945*0001~
W06*F*88127*20260401*557061~
N1*ST*CASCADE GROCERS DC4~
G62*11*20260401~
W27*M*CRDG~
LX*1~
W12*CC*24*24*0*CA**VN*10705*AR6025-01*1202.50*G*L~
LX*2~
W12*CC*54*54*0*CA**VN*10705*OD6032-01*2825.10*G*L~
LX*3~
W12*CC*15*15*0*CA**VN*10110*KB6011-01*742.50*G*L~
W03*93*4770.10*LB~
SE*13*0001~
GE*1*6135~
IEA*1*000003633~

==> CHK_000003634.edi  2026-04-01 20:30
ISA*00*          *00*          *ZZ*DUWAMISHCOLD   *ZZ*CHIRIKOFSEA    *260401*2030*U*00401*000003634*0*P*>~
GS*SW*DUWAMISHCOLD*CHIRIKOFSEA*20260401*2030*6136*X*004010~
ST*945*0001~
W06*F*88128*20260401*557065~
N1*ST*SUNRISE SURIMI CO LTD~
G62*11*20260401~
W27*M*CRDG~
LX*1~
W12*CC*96*96*0*CA**VN*10118*KB6065-01*4752.00*G*L~
LX*2~
W12*CC*18*18*0*CA**VN*10610*NP6060-01*793.62*G*L~
LX*3~
W12*CC*18*18*0*CA**VN*10610*OD6059-01*793.62*G*L~
LX*4~
W12*CC*32*32*0*CA**VN*10331*AR6068-01*1736.00*G*L~
LX*5~
W12*CC*15*15*0*CA**VN*10255*NP6074-01*600.00*G*L~
W03*179*8675.24*LB~
SE*17*0001~
GE*1*6136~
IEA*1*000003634~

==> CHK_000003635.edi  2026-04-01 20:35
ISA*00*          *00*          *ZZ*DUWAMISHCOLD   *ZZ*CHIRIKOFSEA    *260401*2035*U*00401*000003635*0*P*>~
GS*SW*DUWAMISHCOLD*CHIRIKOFSEA*20260401*2035*6137*X*004010~
ST*945*0001~
W06*F*88131*20260401*557068~
N1*ST*HARVEST LINE INSTITUTIONAL~
G62*11*20260401~
W27*M*LYNR~
LX*1~
W12*CC*40*40*0*CA**VN*10110*OD6050-01*1980.00*G*L~
LX*2~
W12*CC*48*48*0*CA**VN*10410*KB6028-01*2967.50*G*L~
LX*3~
W12*CC*12*12*0*CA**VN*10610*OD6045-01*529.08*G*L~
LX*4~
W12*CC*72*72*0*CA**VN*10705*OD6032-01*3729.90*G*L~
W03*172*9206.48*LB~
SE*15*0001~
GE*1*6137~
IEA*1*000003635~

==> CHK_000003636.edi  2026-04-01 21:05
ISA*00*          *00*          *ZZ*DUWAMISHCOLD   *ZZ*CHIRIKOFSEA    *260401*2105*U*00401*000003636*0*P*>~
GS*SW*DUWAMISHCOLD*CHIRIKOFSEA*20260401*2105*6138*X*004010~
ST*945*0001~
W06*F*88133*20260401*557070~
N1*ST*SUNRISE SURIMI CO LTD~
G62*11*20260401~
W27*M*MTSN~
LX*1~
W12*CC*40*40*0*CA**VN*10255*NP6064-01*1600.00*G*L~
LX*2~
W12*CC*54*54*0*CA**VN*10705*KB6039-01*2734.10*G*L~
W03*94*4334.10*LB~
SE*11*0001~
GE*1*6138~
IEA*1*000003636~

==> CHK_000003637.edi  2026-04-02 06:00
ISA*00*          *00*          *ZZ*DUWAMISHCOLD   *ZZ*CHIRIKOFSEA    *260402*0600*U*00401*000003637*0*P*>~
GS*SW*DUWAMISHCOLD*CHIRIKOFSEA*20260402*0600*6139*X*004010~
ST*945*0001~
W06*F*88134*20260402*557071~
N1*ST*GREAT LAKES FISH DIST~
G62*11*20260402~
W27*M*HJMU~
LX*1~
W12*CC*20*20*0*CA**VN*10110*SV6014-01*990.00*G*L~
LX*2~
W12*CC*32*32*0*CA**VN*10705*AR6017-01*1618.90*G*L~
LX*3~
W12*CC*80*80*0*CA**VN*10705*NP6020-02*4042.60*G*L~
LX*4~
W12*CC*36*36*0*CA**VN*10325*SV6048-01*1876.10*G*L~
W03*168*8527.60*LB~
SE*15*0001~
GE*1*6139~
IEA*1*000003637~

==> CHK_000003638.edi  2026-04-02 06:30
ISA*00*          *00*          *ZZ*DUWAMISHCOLD   *ZZ*CHIRIKOFSEA    *260402*0630*U*00401*000003638*0*P*>~
GS*AW*DUWAMISHCOLD*CHIRIKOFSEA*20260402*0630*6140*X*004010~
ST*947*0001~
W15*20260402*AJ70223~
W19*CT*-7*CA**VN*10110*OD6050-01*-346.50*G*L~
SE*4*0001~
GE*1*6140~
IEA*1*000003638~

==> CHK_000003639.edi  2026-04-02 07:35
ISA*00*          *00*          *ZZ*DUWAMISHCOLD   *ZZ*CHIRIKOFSEA    *260402*0735*U*00401*000003639*0*P*>~
GS*AW*DUWAMISHCOLD*CHIRIKOFSEA*20260402*0735*6141*X*004010~
ST*947*0001~
W15*20260402*AJ70225~
W19*CT*1*CA**VN*10410*OD6017-01*62.10*G*L~
SE*4*0001~
GE*1*6141~
IEA*1*000003639~

==> CHK_000003640.edi  2026-04-02 10:55
ISA*00*          *00*          *ZZ*DUWAMISHCOLD   *ZZ*CHIRIKOFSEA    *260402*1055*U*00401*000003640*0*P*>~
GS*AW*DUWAMISHCOLD*CHIRIKOFSEA*20260402*1055*6142*X*004010~
ST*947*0001~
W15*20260402*AJ70227~
W19*DM*-2*CA**VN*10520*NP6085-01*-60.00*G*L~
SE*4*0001~
GE*1*6142~
IEA*1*000003640~

==> CHK_000003641.edi  2026-04-02 11:55
ISA*00*          *00*          *ZZ*DUWAMISHCOLD   *ZZ*CHIRIKOFSEA    *260402*1155*U*00401*000003641*0*P*>~
GS*SW*DUWAMISHCOLD*CHIRIKOFSEA*20260402*1155*6143*X*004010~
ST*945*0001~
W06*F*88135*20260402*557078~
N1*ST*SUNRISE SURIMI CO LTD~
G62*11*20260402~
W27*M*CRDG~
LX*1~
W12*CC*40*40*0*CA**VN*10331*SV6050-02*2136.00*G*L~
LX*2~
W12*CC*64*64*0*CA**VN*10331*KB6068-01*3449.60*G*L~
LX*3~
W12*CC*40*40*0*CA**VN*10110*NP6038-01*1980.00*G*L~
LX*4~
W12*CC*48*48*0*CA**VN*10520*NP6079-01*1440.00*G*L~
LX*5~
W12*CC*64*64*0*CA**VN*10520*NP6017-01*1920.00*G*L~
W03*256*10925.60*LB~
SE*17*0001~
GE*1*6143~
IEA*1*000003641~

==> CHK_000003642.edi  2026-04-02 13:15
ISA*00*          *00*          *ZZ*DUWAMISHCOLD   *ZZ*CHIRIKOFSEA    *260402*1315*U*00401*000003642*0*P*>~
GS*RE*DUWAMISHCOLD*CHIRIKOFSEA*20260402*1315*6144*X*004010~
ST*944*0001~
W17*F*20260402*R41384*V0458~
W07*396*CA**VN*10331***SV6090-01~
W20*1***20876.90*G*L~
W07*280*CA**VN*10410***NP6083-01~
W20*1***17343.80*G*L~
W07*232*CA**VN*10331***KB6086-01~
W20*1***12317.20*G*L~
W07*96*CA**VN*10410***SV6086-01~
W20*1***6065.80*G*L~
W07*120*CA**VN*10331***KB6085-01~
W20*1***6533.40*G*L~
W07*396*CA**VN*10331***NP6088-01~
W20*1***21217.50*G*L~
W14*1520~
SE*16*0001~
GE*1*6144~
GS*SW*DUWAMISHCOLD*CHIRIKOFSEA*20260402*1315*6145*X*004010~
ST*945*0002~
W06*F*88138*20260402*557088~
N1*ST*HARVEST LINE INSTITUTIONAL~
G62*11*20260402~
W27*M*MTSN~
LX*1~
W12*CC*36*36*0*CA**VN*10830*OD6024-01*1785.60*G*L~
W03*36*1785.60*LB~
SE*9*0002~
GE*1*6145~
IEA*2*000003642~

==> CHK_000003643.edi  2026-04-02 13:40
ISA*00*          *00*          *ZZ*DUWAMISHCOLD   *ZZ*CHIRIKOFSEA    *260402*1340*U*00401*000003643*0*P*>~
GS*SW*DUWAMISHCOLD*CHIRIKOFSEA*20260402*1340*6146*X*004010~
ST*945*0001~
W06*F*88139*20260402*557093~
N1*ST*SUNRISE SURIMI CO LTD~
G62*11*20260402~
W27*M*PNWT~
LX*1~
W12*CC*50*50*0*CA**VN*10705*AR6036-01*2538.90*G*L~
LX*2~
W12*CC*10*10*0*CA**VN*10110*NP6038-01*495.00*G*L~
LX*3~
W12*CC*40*40*0*CA**VN*10705*AR6017-01*1983.20*G*L~
W03*100*5017.10*LB~
SE*13*0001~
GE*1*6146~
IEA*1*000003643~

==> CHK_000003644.edi  2026-04-02 15:10
ISA*00*          *00*          *ZZ*DUWAMISHCOLD   *ZZ*CHIRIKOFSEA    *260402*1510*U*00401*000003644*0*P*>~
GS*AW*DUWAMISHCOLD*CHIRIKOFSEA*20260402*1510*6147*X*004010~
ST*947*0001~
W15*20260402*AJ70228~
W19*DM*-5*CA**VN*10705*AR6049-01*-250.00*G*L~
SE*4*0001~
GE*1*6147~
IEA*1*000003644~

==> CHK_000003645.edi  2026-04-02 16:25
ISA*00*          *00*          *ZZ*DUWAMISHCOLD   *ZZ*CHIRIKOFSEA    *260402*1625*U*00401*000003645*0*P*>~
GS*SW*DUWAMISHCOLD*CHIRIKOFSEA*20260402*1625*6148*X*004010~
ST*945*0001~
W06*F*88141*20260402*557096~
N1*ST*TIDEWATER RESTAURANT SUPPLY~
G62*11*20260402~
W27*M*MTSN~
LX*1~
W12*CC*24*24*0*CA**VN*10325*SV6048-01*1250.50*G*L~
LX*2~
W12*CC*10*10*0*CA**VN*10705*AR6049-01*503.50*G*L~
LX*3~
W12*CC*40*40*0*CA**VN*10520*NP6033-01*1200.00*G*L~
LX*4~
W12*CC*120*120*0*CA**VN*10331*AR6068-01*6372.80*G*L~
LX*5~
W12*CC*50*50*0*CA**VN*10705*OD6032-01*2582.10*G*L~
W03*244*11908.90*LB~
SE*17*0001~
GE*1*6148~
IEA*1*000003645~

==> CHK_000003646.edi  2026-04-02 17:15
ISA*00*          *00*          *ZZ*DUWAMISHCOLD   *ZZ*CHIRIKOFSEA    *260402*1715*U*00401*000003646*0*P*>~
GS*SW*DUWAMISHCOLD*CHIRIKOFSEA*20260402*1715*6149*X*004010~
ST*945*0001~
W06*F*88142*20260402*557098~
N1*ST*TIDEWATER RESTAURANT SUPPLY~
G62*11*20260402~
W27*M*SKGT~
LX*1~
W12*CC*80*80*0*CA**VN*10830*OD6056-01*3968.00*G*L~
LX*2~
W12*CC*30*30*0*CA**VN*10520*KB6082-02*900.00*G*L~
LX*3~
W12*CC*80*80*0*CA**VN*10118*NP6017-02*3960.00*G*L~
LX*4~
W12*CC*30*30*0*CA**VN*10325*AR6013-01*1555.80*G*L~
W03*220*10383.80*LB~
SE*15*0001~
ST*945*0002~
W06*F*88145*20260402*557101~
N1*ST*GREAT LAKES FISH DIST~
G62*11*20260402~
W27*M*HJMU~
LX*1~
W12*CC*40*40*0*CA**VN*10410*NP6021-01*2536.10*G*L~
W03*40*2536.10*LB~
SE*9*0002~
GE*2*6149~
IEA*1*000003646~

==> CHK_000003647.edi  2026-04-02 17:50
ISA*00*          *00*          *ZZ*DUWAMISHCOLD   *ZZ*CHIRIKOFSEA    *260402*1750*U*00401*000003647*0*P*>~
GS*SW*DUWAMISHCOLD*CHIRIKOFSEA*20260402*1750*6150*X*004010~
ST*945*0001~
W06*F*88147*20260402*557104~
N1*ST*TIDEWATER RESTAURANT SUPPLY~
G62*11*20260402~
W27*M*MTSN~
LX*1~
W12*CC*40*40*0*CA**VN*10520*NP6079-01*1200.00*G*L~
LX*2~
W12*CC*24*24*0*CA**VN*10610*OD6059-01*1058.16*G*L~
LX*3~
W12*CC*10*10*0*CA**VN*10325*NP6035-02*533.50*G*L~
LX*4~
W12*CC*80*80*0*CA**VN*10255*SV6035-01*3200.00*G*L~
W03*154*5991.66*LB~
SE*15*0001~
GE*1*6150~
IEA*1*000003647~

==> CHK_000003648.edi  2026-04-02 18:55
ISA*00*          *00*          *ZZ*DUWAMISHCOLD   *ZZ*CHIRIKOFSEA    *260402*1855*U*00401*000003648*0*P*>~
GS*AW*DUWAMISHCOLD*CHIRIKOFSEA*20260402*1855*6151*X*004010~
ST*947*0001~
W15*20260402*AJ70231~
W19*CT*-5*CA**VN*10240*NP6035-01*-236.40*G*L~
SE*4*0001~
GE*1*6151~
IEA*1*000003648~

==> CHK_000003649.edi  2026-04-02 19:05
ISA*00*          *00*          *ZZ*DUWAMISHCOLD   *ZZ*CHIRIKOFSEA    *260402*1905*U*00401*000003649*0*P*>~
GS*SW*DUWAMISHCOLD*CHIRIKOFSEA*20260402*1905*6152*X*004010~
ST*945*0001~
W06*F*88148*20260402*557110~
N1*ST*HANSHIN SUISAN KK~
G62*11*20260402~
W27*M*MTSN~
LX*1~
W12*CC*120*120*0*CA**VN*10705*KB6014-01*6035.10*G*L~
LX*2~
W12*CC*20*20*0*CA**VN*10110*KB6084-01*990.00*G*L~
LX*3~
W12*CC*15*15*0*CA**VN*10610*NP6060-01*661.35*G*L~
LX*4~
W12*CC*40*40*0*CA**VN*10325*NP6035-02*2106.00*G*L~
LX*5~
W12*CC*40*40*0*CA**VN*10240*KB6048-01*1945.10*G*L~
W03*235*11737.55*LB~
SE*17*0001~
GE*1*6152~
IEA*1*000003649~

==> CHK_000003650.edi  2026-04-02 21:20
ISA*00*          *00*          *ZZ*DUWAMISHCOLD   *ZZ*CHIRIKOFSEA    *260402*2120*U*00401*000003650*0*P*>~
GS*AW*DUWAMISHCOLD*CHIRIKOFSEA*20260402*2120*6153*X*004010~
ST*947*0001~
W15*20260402*AJ70234~
W19*DM*-2*CA**VN*10118*SV6050-01*-99.00*G*L~
SE*4*0001~
GE*1*6153~
IEA*1*000003650~

==> CHK_000003651.edi  2026-04-03 06:35
ISA*00*          *00*          *ZZ*DUWAMISHCOLD   *ZZ*CHIRIKOFSEA    *260403*0635*U*00401*000003651*0*P*>~
GS*SW*DUWAMISHCOLD*CHIRIKOFSEA*20260403*0635*6154*X*004010~
ST*945*0001~
W06*F*88149*20260403*557115~
N1*ST*MARISOL IMPORT GROUP~
G62*11*20260403~
W27*M*CRDG~
LX*1~
W12*CC*60*60*0*CA**VN*10610*NP6060-01*2645.40*G*L~
LX*2~
W12*CC*72*72*0*CA**VN*10118*NP6017-02*3564.00*G*L~
LX*3~
W12*CC*18*18*0*CA**VN*10325*KB6060-01*919.50*G*L~
LX*4~
W12*CC*36*36*0*CA**VN*10410*AR6087-01*2251.00*G*L~
LX*5~
W12*CC*120*120*0*CA**VN*10240*NP6038-02*5910.30*G*L~
LX*6~
W12*CC*96*96*0*CA**VN*10610*OD6045-01*4232.64*G*L~
W03*402*19522.84*LB~
SE*19*0001~
GE*1*6154~
IEA*1*000003651~

==> CHK_000003652.edi  2026-04-03 08:00
ISA*00*          *00*          *ZZ*DUWAMISHCOLD   *ZZ*CHIRIKOFSEA    *260403*0800*U*00401*000003652*0*P*>~
GS*SW*DUWAMISHCOLD*CHIRIKOFSEA*20260403*0800*6155*X*004010~
ST*945*0001~
W06*F*88150*20260403*557123~
N1*ST*NORDHAVN TRADING BV~
G62*11*20260403~
W27*M*LYNR~
LX*1~
W12*CC*96*96*0*CA**VN*10255*SV6035-01*3840.00*G*L~
LX*2~
W12*CC*18*18*0*CA**VN*10705*KB6045-01*932.20*G*L~
LX*3~
W12*CC*40*40*0*CA**VN*10410*AR6073-01*2511.40*G*L~
LX*4~
W12*CC*96*96*0*CA**VN*10240*SV6075-01*4545.80*G*L~
LX*5~
W12*CC*18*18*0*CA**VN*10610*OD6035-01*793.62*G*L~
LX*6~
W12*CC*72*72*0*CA**VN*10325*NP6035-02*3821.30*G*L~
W03*340*16444.32*LB~
SE*19*0001~
GE*1*6155~
IEA*1*000003652~

==> CHK_000003653.edi  2026-04-03 09:10
ISA*00*          *00*          *ZZ*DUWAMISHCOLD   *ZZ*CHIRIKOFSEA    *260403*0910*U*00401*000003653*0*P*>~
GS*SW*DUWAMISHCOLD*CHIRIKOFSEA*20260403*0910*6156*X*004010~
ST*945*0001~
W06*F*88152*20260403*557131~
N1*ST*NORDHAVN TRADING BV~
G62*11*20260403~
W27*M*CRDG~
LX*1~
W12*CC*64*64*0*CA**VN*10610*NP6060-01*2821.76*G*L~
W03*64*2821.76*LB~
SE*9*0001~
GE*1*6156~
IEA*1*000003653~

==> CHK_000003654.edi  2026-04-03 09:34
ISA*00*          *00*          *ZZ*DUWAMISHCOLD   *ZZ*CHIRIKOFSEA    *260403*0915*U*00401*000003654*0*P*>~
GS*SW*DUWAMISHCOLD*CHIRIKOFSEA*20260403*0915*6157*X*004010~
ST*945*0001~
W06*F*88153*20260403*557134~
N1*ST*BELLWETHER FOODS KENT~
G62*11*20260403~
W27*M*LYNR~
LX*1~
W12*CC*96*96*0*CA**VN*10610*OD6059-01*4232.64*G*L~
W03*96*4232.64*LB~
SE*9*0001~
GE*1*6157~
IEA*1*000003654~

==> CHK_000003655.edi  2026-04-03 09:35
ISA*00*          *00*          *ZZ*DUWAMISHCOLD   *ZZ*CHIRIKOFSEA    *260403*0935*U*00401*000003655*0*P*>~
GS*SW*DUWAMISHCOLD*CHIRIKOFSEA*20260403*0935*6158*X*004010~
ST*945*0001~
W06*F*88153*20260403*557134~
N1*ST*BELLWETHER FOODS KENT~
G62*11*20260403~
W27*M*LYNR~
LX*1~

… (the rest is in the original file)
```

## edi\_notify.ini

[Open the file](inputs/edi_notify.ini) · INI file, 1 KB

```
; EDI01  D:\edi\notify\edi_notify.ini
; last edit 2026-05-06 mwhite CHG-0427

[db]
dsn = DRIVER={ODBC Driver 18 for SQL Server};SERVER=WMSDB01;DATABASE=WMSPROD;Trusted_Connection=yes;Encrypt=yes

[edi]
sender_id       = DUWAMISHCOLD
poll_minutes    = 5
overlap_minutes = 0
archive_dir     = D:\edi\archive\out
inbound_dir     = D:\edi\in\997
log_file        = D:\edi\log\edi_notify.log

[as2]
gateway_url  = http://127.0.0.1:8080/as2/send
mdn_timeout  = 30
max_attempts = 3

[partners]
CHK = CHIRIKOFSEA
PLR = POLARREEF
SNB = SNOBAYPROV
```

## edi\_notify.log

[Open the file](inputs/edi_notify.log) · log, 1.5 MB

```
2026-03-31 23:59:20,900 INFO  edi_notify 3.3.0 start overlap=15
2026-04-01 00:00:22,004 INFO  poll wm=2026-03-31 23:55:01 hi=2026-04-01 00:00:01 rows=0 new=0 q=0.1s
2026-04-01 00:05:22,666 INFO  poll wm=2026-04-01 00:00:01 hi=2026-04-01 00:05:01 rows=0 new=0 q=0.2s
2026-04-01 00:10:22,757 INFO  poll wm=2026-04-01 00:05:01 hi=2026-04-01 00:10:01 rows=0 new=0 q=0.1s
2026-04-01 00:15:23,126 INFO  poll wm=2026-04-01 00:10:01 hi=2026-04-01 00:15:02 rows=0 new=0 q=0.2s
2026-04-01 00:20:23,461 INFO  poll wm=2026-04-01 00:15:02 hi=2026-04-01 00:20:02 rows=0 new=0 q=0.3s
2026-04-01 00:25:22,392 INFO  poll wm=2026-04-01 00:20:02 hi=2026-04-01 00:25:01 rows=0 new=0 q=0.3s
2026-04-01 00:30:22,327 INFO  poll wm=2026-04-01 00:25:01 hi=2026-04-01 00:30:01 rows=0 new=0 q=0.1s
2026-04-01 00:35:23,398 INFO  poll wm=2026-04-01 00:30:01 hi=2026-04-01 00:35:02 rows=0 new=0 q=0.1s
2026-04-01 00:40:22,904 INFO  poll wm=2026-04-01 00:35:02 hi=2026-04-01 00:40:01 rows=0 new=0 q=0.2s
2026-04-01 00:45:23,751 INFO  poll wm=2026-04-01 00:40:01 hi=2026-04-01 00:45:02 rows=0 new=0 q=0.1s
2026-04-01 00:50:23,029 INFO  poll wm=2026-04-01 00:45:02 hi=2026-04-01 00:50:02 rows=0 new=0 q=0.1s
2026-04-01 00:55:22,187 INFO  poll wm=2026-04-01 00:50:02 hi=2026-04-01 00:55:01 rows=0 new=0 q=0.2s
2026-04-01 01:00:23,422 INFO  poll wm=2026-04-01 00:55:01 hi=2026-04-01 01:00:02 rows=0 new=0 q=0.3s
2026-04-01 01:05:22,781 INFO  poll wm=2026-04-01 01:00:02 hi=2026-04-01 01:05:01 rows=0 new=0 q=0.3s
2026-04-01 01:10:23,353 INFO  poll wm=2026-04-01 01:05:01 hi=2026-04-01 01:10:02 rows=0 new=0 q=0.2s
2026-04-01 01:15:22,374 INFO  poll wm=2026-04-01 01:10:02 hi=2026-04-01 01:15:01 rows=0 new=0 q=0.3s
2026-04-01 01:20:22,311 INFO  poll wm=2026-04-01 01:15:01 hi=2026-04-01 01:20:01 rows=0 new=0 q=0.3s
2026-04-01 01:25:22,897 INFO  poll wm=2026-04-01 01:20:01 hi=2026-04-01 01:25:01 rows=0 new=0 q=0.1s
2026-04-01 01:30:23,529 INFO  poll wm=2026-04-01 01:25:01 hi=2026-04-01 01:30:02 rows=0 new=0 q=0.2s
2026-04-01 01:35:23,683 INFO  poll wm=2026-04-01 01:30:02 hi=2026-04-01 01:35:02 rows=0 new=0 q=0.1s
2026-04-01 01:40:23,567 INFO  poll wm=2026-04-01 01:35:02 hi=2026-04-01 01:40:02 rows=0 new=0 q=0.2s
2026-04-01 01:45:22,976 INFO  poll wm=2026-04-01 01:40:02 hi=2026-04-01 01:45:01 rows=0 new=0 q=0.1s
2026-04-01 01:50:23,177 INFO  poll wm=2026-04-01 01:45:01 hi=2026-04-01 01:50:02 rows=0 new=0 q=0.2s
2026-04-01 01:55:22,162 INFO  poll wm=2026-04-01 01:50:02 hi=2026-04-01 01:55:01 rows=0 new=0 q=0.2s
2026-04-01 02:00:21,339 INFO  housekeeping: archive rotated, AS2 cert CHIRIKOFSEA expires in 92 days
2026-04-01 02:00:23,806 INFO  poll wm=2026-04-01 01:55:01 hi=2026-04-01 02:00:02 rows=0 new=0 q=0.3s
2026-04-01 02:05:22,932 INFO  poll wm=2026-04-01 02:00:02 hi=2026-04-01 02:05:01 rows=0 new=0 q=0.1s
2026-04-01 02:10:22,075 INFO  poll wm=2026-04-01 02:05:01 hi=2026-04-01 02:10:01 rows=0 new=0 q=0.2s
2026-04-01 02:15:22,630 INFO  poll wm=2026-04-01 02:10:01 hi=2026-04-01 02:15:01 rows=0 new=0 q=0.2s
2026-04-01 02:20:22,309 INFO  poll wm=2026-04-01 02:15:01 hi=2026-04-01 02:20:01 rows=0 new=0 q=0.3s
2026-04-01 02:25:23,077 INFO  poll wm=2026-04-01 02:20:01 hi=2026-04-01 02:25:02 rows=0 new=0 q=0.1s
2026-04-01 02:30:22,255 INFO  poll wm=2026-04-01 02:25:02 hi=2026-04-01 02:30:01 rows=0 new=0 q=0.1s
2026-04-01 02:35:23,474 INFO  poll wm=2026-04-01 02:30:01 hi=2026-04-01 02:35:02 rows=0 new=0 q=0.2s
2026-04-01 02:40:23,337 INFO  poll wm=2026-04-01 02:35:02 hi=2026-04-01 02:40:02 rows=0 new=0 q=0.1s
2026-04-01 02:45:23,699 INFO  poll wm=2026-04-01 02:40:02 hi=2026-04-01 02:45:02 rows=0 new=0 q=0.1s
2026-04-01 02:50:23,333 INFO  poll wm=2026-04-01 02:45:02 hi=2026-04-01 02:50:02 rows=0 new=0 q=0.1s
2026-04-01 02:55:22,538 INFO  poll wm=2026-04-01 02:50:02 hi=2026-04-01 02:55:01 rows=0 new=0 q=0.2s
2026-04-01 03:00:22,127 INFO  poll wm=2026-04-01 02:55:01 hi=2026-04-01 03:00:01 rows=0 new=0 q=0.1s
2026-04-01 03:05:22,991 INFO  poll wm=2026-04-01 03:00:01 hi=2026-04-01 03:05:01 rows=0 new=0 q=0.3s
2026-04-01 03:10:22,322 INFO  poll wm=2026-04-01 03:05:01 hi=2026-04-01 03:10:01 rows=0 new=0 q=0.3s
2026-04-01 03:15:22,911 INFO  poll wm=2026-04-01 03:10:01 hi=2026-04-01 03:15:01 rows=0 new=0 q=0.2s
2026-04-01 03:20:22,127 INFO  poll wm=2026-04-01 03:15:01 hi=2026-04-01 03:20:01 rows=0 new=0 q=0.3s
2026-04-01 03:25:22,576 INFO  poll wm=2026-04-01 03:20:01 hi=2026-04-01 03:25:01 rows=0 new=0 q=0.1s
2026-04-01 03:30:22,814 INFO  poll wm=2026-04-01 03:25:01 hi=2026-04-01 03:30:01 rows=0 new=0 q=0.1s
2026-04-01 03:35:22,035 INFO  poll wm=2026-04-01 03:30:01 hi=2026-04-01 03:35:01 rows=0 new=0 q=0.1s
2026-04-01 03:40:23,883 INFO  poll wm=2026-04-01 03:35:01 hi=2026-04-01 03:40:02 rows=0 new=0 q=0.2s
2026-04-01 03:45:22,122 INFO  poll wm=2026-04-01 03:40:02 hi=2026-04-01 03:45:01 rows=0 new=0 q=0.3s
2026-04-01 03:50:22,212 INFO  poll wm=2026-04-01 03:45:01 hi=2026-04-01 03:50:01 rows=0 new=0 q=0.1s
2026-04-01 03:55:22,622 INFO  poll wm=2026-04-01 03:50:01 hi=2026-04-01 03:55:01 rows=0 new=0 q=0.3s
2026-04-01 04:00:23,742 INFO  poll wm=2026-04-01 03:55:01 hi=2026-04-01 04:00:02 rows=0 new=0 q=0.3s
2026-04-01 04:05:23,120 INFO  poll wm=2026-04-01 04:00:02 hi=2026-04-01 04:05:02 rows=0 new=0 q=0.1s
2026-04-01 04:10:22,799 INFO  poll wm=2026-04-01 04:05:02 hi=2026-04-01 04:10:01 rows=0 new=0 q=0.1s
2026-04-01 04:15:23,257 INFO  poll wm=2026-04-01 04:10:01 hi=2026-04-01 04:15:02 rows=0 new=0 q=0.2s
2026-04-01 04:20:22,051 INFO  poll wm=2026-04-01 04:15:02 hi=2026-04-01 04:20:01 rows=0 new=0 q=0.1s
2026-04-01 04:25:23,207 INFO  poll wm=2026-04-01 04:20:01 hi=2026-04-01 04:25:02 rows=0 new=0 q=0.2s
2026-04-01 04:30:22,362 INFO  poll wm=2026-04-01 04:25:02 hi=2026-04-01 04:30:01 rows=0 new=0 q=0.1s
2026-04-01 04:35:22,324 INFO  poll wm=2026-04-01 04:30:01 hi=2026-04-01 04:35:01 rows=0 new=0 q=0.2s
2026-04-01 04:40:22,205 INFO  poll wm=2026-04-01 04:35:01 hi=2026-04-01 04:40:01 rows=0 new=0 q=0.2s
2026-04-01 04:45:22,801 INFO  poll wm=2026-04-01 04:40:01 hi=2026-04-01 04:45:01 rows=0 new=0 q=0.1s
2026-04-01 04:50:22,909 INFO  poll wm=2026-04-01 04:45:01 hi=2026-04-01 04:50:01 rows=0 new=0 q=0.2s
2026-04-01 04:55:23,472 INFO  poll wm=2026-04-01 04:50:01 hi=2026-04-01 04:55:02 rows=0 new=0 q=0.2s
2026-04-01 05:00:22,415 INFO  poll wm=2026-04-01 04:55:02 hi=2026-04-01 05:00:01 rows=0 new=0 q=0.1s
2026-04-01 05:05:22,785 INFO  poll wm=2026-04-01 05:00:01 hi=2026-04-01 05:05:01 rows=0 new=0 q=0.2s
2026-04-01 05:10:22,469 INFO  poll wm=2026-04-01 05:05:01 hi=2026-04-01 05:10:01 rows=0 new=0 q=0.3s
2026-04-01 05:15:22,596 INFO  poll wm=2026-04-01 05:10:01 hi=2026-04-01 05:15:01 rows=0 new=0 q=0.2s
2026-04-01 05:20:22,758 INFO  poll wm=2026-04-01 05:15:01 hi=2026-04-01 05:20:01 rows=0 new=0 q=0.1s
2026-04-01 05:25:23,817 INFO  poll wm=2026-04-01 05:20:01 hi=2026-04-01 05:25:02 rows=0 new=0 q=0.3s
2026-04-01 05:30:22,763 INFO  poll wm=2026-04-01 05:25:02 hi=2026-04-01 05:30:01 rows=0 new=0 q=0.3s
2026-04-01 05:35:22,817 INFO  poll wm=2026-04-01 05:30:01 hi=2026-04-01 05:35:01 rows=0 new=0 q=0.3s
2026-04-01 05:40:23,375 INFO  poll wm=2026-04-01 05:35:01 hi=2026-04-01 05:40:02 rows=0 new=0 q=0.2s
2026-04-01 05:45:22,547 INFO  poll wm=2026-04-01 05:40:02 hi=2026-04-01 05:45:01 rows=0 new=0 q=0.2s
2026-04-01 05:50:22,177 INFO  poll wm=2026-04-01 05:45:01 hi=2026-04-01 05:50:01 rows=0 new=0 q=0.3s
2026-04-01 05:55:22,479 INFO  poll wm=2026-04-01 05:50:01 hi=2026-04-01 05:55:01 rows=0 new=0 q=0.1s
2026-04-01 06:00:23,787 INFO  poll wm=2026-04-01 05:55:01 hi=2026-04-01 06:00:02 rows=0 new=0 q=0.2s
2026-04-01 06:05:22,001 INFO  poll wm=2026-04-01 06:00:02 hi=2026-04-01 06:05:01 rows=0 new=0 q=0.3s
2026-04-01 06:10:22,154 INFO  poll wm=2026-04-01 06:05:01 hi=2026-04-01 06:10:01 rows=0 new=0 q=0.2s
2026-04-01 06:15:22,133 INFO  poll wm=2026-04-01 06:10:01 hi=2026-04-01 06:15:01 rows=0 new=0 q=0.3s
2026-04-01 06:20:22,706 INFO  poll wm=2026-04-01 06:15:01 hi=2026-04-01 06:20:01 rows=0 new=0 q=0.1s
2026-04-01 06:25:23,449 INFO  poll wm=2026-04-01 06:20:01 hi=2026-04-01 06:25:02 rows=0 new=0 q=0.1s
2026-04-01 06:30:23,439 INFO  poll wm=2026-04-01 06:25:02 hi=2026-04-01 06:30:02 rows=4 new=4 q=0.3s
2026-04-01 06:30:26,449 INFO  sent SNB isa=000002278 docs=1 lines=4
2026-04-01 06:35:21,430 INFO  997 SNB gs=3842 AK9=A ACK
2026-04-01 06:35:22,866 INFO  poll wm=2026-04-01 06:30:02 hi=2026-04-01 06:35:01 rows=4 new=0 q=0.1s
2026-04-01 06:40:22,647 INFO  poll wm=2026-04-01 06:35:01 hi=2026-04-01 06:40:01 rows=4 new=0 q=0.3s
2026-04-01 06:45:23,393 INFO  poll wm=2026-04-01 06:40:01 hi=2026-04-01 06:45:02 rows=7 new=3 q=0.2s
2026-04-01 06:45:27,578 INFO  sent PLR isa=000001905 docs=1 lines=3
2026-04-01 06:50:21,253 INFO  997 PLR gs=2991 AK9=A ACK
2026-04-01 06:50:23,159 INFO  poll wm=2026-04-01 06:45:02 hi=2026-04-01 06:50:02 rows=3 new=0 q=0.2s
2026-04-01 06:55:22,070 INFO  poll wm=2026-04-01 06:50:02 hi=2026-04-01 06:55:01 rows=3 new=0 q=0.2s
2026-04-01 07:00:23,022 INFO  poll wm=2026-04-01 06:55:01 hi=2026-04-01 07:00:02 rows=3 new=0 q=0.2s
2026-04-01 07:05:23,224 INFO  poll wm=2026-04-01 07:00:02 hi=2026-04-01 07:05:02 rows=0 new=0 q=0.2s
2026-04-01 07:10:22,640 INFO  poll wm=2026-04-01 07:05:02 hi=2026-04-01 07:10:01 rows=0 new=0 q=0.1s
2026-04-01 07:15:22,910 INFO  poll wm=2026-04-01 07:10:01 hi=2026-04-01 07:15:01 rows=0 new=0 q=0.1s
2026-04-01 07:20:23,010 INFO  poll wm=2026-04-01 07:15:01 hi=2026-04-01 07:20:02 rows=3 new=3 q=0.1s
2026-04-01 07:20:25,406 INFO  sent CHK isa=000003619 docs=1 lines=3
2026-04-01 07:25:21,198 INFO  997 CHK gs=6121 AK9=A ACK
2026-04-01 07:25:23,988 INFO  poll wm=2026-04-01 07:20:02 hi=2026-04-01 07:25:02 rows=3 new=0 q=0.1s
2026-04-01 07:30:23,250 INFO  poll wm=2026-04-01 07:25:02 hi=2026-04-01 07:30:02 rows=3 new=0 q=0.1s
2026-04-01 07:35:22,111 INFO  poll wm=2026-04-01 07:30:02 hi=2026-04-01 07:35:01 rows=3 new=0 q=0.1s
2026-04-01 07:40:22,235 INFO  poll wm=2026-04-01 07:35:01 hi=2026-04-01 07:40:01 rows=0 new=0 q=0.3s
2026-04-01 07:45:23,346 INFO  poll wm=2026-04-01 07:40:01 hi=2026-04-01 07:45:02 rows=0 new=0 q=0.2s
2026-04-01 07:50:22,351 INFO  poll wm=2026-04-01 07:45:02 hi=2026-04-01 07:50:01 rows=0 new=0 q=0.2s
2026-04-01 07:55:22,769 INFO  poll wm=2026-04-01 07:50:01 hi=2026-04-01 07:55:01 rows=0 new=0 q=0.1s
2026-04-01 08:00:22,768 INFO  poll wm=2026-04-01 07:55:01 hi=2026-04-01 08:00:01 rows=0 new=0 q=0.2s
2026-04-01 08:05:23,144 INFO  poll wm=2026-04-01 08:00:01 hi=2026-04-01 08:05:02 rows=0 new=0 q=0.1s
2026-04-01 08:10:23,294 INFO  poll wm=2026-04-01 08:05:02 hi=2026-04-01 08:10:02 rows=0 new=0 q=0.1s
2026-04-01 08:15:23,773 INFO  poll wm=2026-04-01 08:10:02 hi=2026-04-01 08:15:02 rows=0 new=0 q=0.1s
2026-04-01 08:20:22,256 INFO  poll wm=2026-04-01 08:15:02 hi=2026-04-01 08:20:01 rows=0 new=0 q=0.1s
2026-04-01 08:25:22,157 INFO  poll wm=2026-04-01 08:20:01 hi=2026-04-01 08:25:01 rows=0 new=0 q=0.2s
2026-04-01 08:30:23,884 INFO  poll wm=2026-04-01 08:25:01 hi=2026-04-01 08:30:02 rows=0 new=0 q=0.2s
2026-04-01 08:35:23,085 INFO  poll wm=2026-04-01 08:30:02 hi=2026-04-01 08:35:02 rows=0 new=0 q=0.1s
2026-04-01 08:40:22,638 INFO  poll wm=2026-04-01 08:35:02 hi=2026-04-01 08:40:01 rows=0 new=0 q=0.3s
2026-04-01 08:45:22,221 INFO  poll wm=2026-04-01 08:40:01 hi=2026-04-01 08:45:01 rows=0 new=0 q=0.2s
2026-04-01 08:50:22,906 INFO  poll wm=2026-04-01 08:45:01 hi=2026-04-01 08:50:01 rows=0 new=0 q=0.1s
2026-04-01 08:55:22,359 INFO  poll wm=2026-04-01 08:50:01 hi=2026-04-01 08:55:01 rows=0 new=0 q=0.1s
2026-04-01 09:00:23,022 INFO  poll wm=2026-04-01 08:55:01 hi=2026-04-01 09:00:02 rows=0 new=0 q=0.1s
2026-04-01 09:05:22,080 INFO  poll wm=2026-04-01 09:00:02 hi=2026-04-01 09:05:01 rows=2 new=2 q=0.3s
2026-04-01 09:05:25,660 INFO  sent CHK isa=000003620 docs=1 lines=2
2026-04-01 09:10:21,347 INFO  997 CHK gs=6122 AK9=A ACK
2026-04-01 09:10:23,584 INFO  poll wm=2026-04-01 09:05:01 hi=2026-04-01 09:10:02 rows=2 new=0 q=0.1s
2026-04-01 09:15:22,510 INFO  poll wm=2026-04-01 09:10:02 hi=2026-04-01 09:15:01 rows=2 new=0 q=0.2s

… (the rest is in the original file)
```

## edi\_notify.py

[Open the file](inputs/edi_notify.py) · Python code, 12 KB

```
#!/usr/bin/env python3
"""
edi_notify.py - outbound warehouse advices (944 / 945 / 947) to storage customers

Runs as a service on EDI01. Every poll reads new WMS transactions, groups them
into one interchange per customer and sends it over AS2. Reads 997s back in.

  3.0.0  2023-09-12  mwhite   rewrite from the old DTS job
  3.1.0  2024-02-20  mwhite   947 added
  3.2.0  2024-11-04  mwhite   resend on MDN timeout
  3.3.0  2025-06-17  mwhite   15 min overlap, skip ids already in edi_sent
  3.4.2  2026-05-06  mwhite   CHG-0427 weight corrections now go out

usage:
  edi_notify.py --config edi_notify.ini                   run as a service
  edi_notify.py --config edi_notify.ini --once            one poll, then stop
  edi_notify.py --config edi_notify.ini --once --db wms_extract.sqlite --dry-run out/
      one poll against a copy of the database. Interchanges are written to out/
      and nothing is sent. State changes are rolled back unless --keep is given.
"""
import argparse
import configparser
import datetime as dt
import glob
import itertools
import logging
import os
import sqlite3
import sys
import time

VERSION = "3.4.2"
TS = "%Y-%m-%d %H:%M:%S"
DOC = {"RCV": ("944", "RE"), "SHP": ("945", "SW"), "ADJ": ("947", "AW")}

log = logging.getLogger("edi_notify")


class MDNTimeout(Exception):
    pass


# --------------------------------------------------------------- database

class Db:
    """SQL Server in production, sqlite for a copy of the tables."""

    def __init__(self, cfg, sqlite_path=None, asof=None):
        self.asof = asof
        if sqlite_path:
            self.kind = "sqlite"
            self.cn = sqlite3.connect(sqlite_path)
        else:
            import pyodbc
            self.kind = "mssql"
            self.cn = pyodbc.connect(cfg["db"]["dsn"], autocommit=False)

    def q(self, sql, args=()):
        cur = self.cn.cursor()
        cur.execute(sql, args)
        return cur.fetchall()

    def x(self, sql, args=()):
        cur = self.cn.cursor()
        cur.execute(sql, args)
        return cur.rowcount

    def now(self):
        """Database server time, not ours."""
        if self.asof:
            return self.asof
        if self.kind == "sqlite":
            return dt.datetime.now().strftime(TS)
        return self.q("SELECT CONVERT(varchar(19), SYSDATETIME(), 120)")[0][0]

    def state(self, key):
        return self.q("SELECT value FROM edi_state WHERE name = ?", (key,))[0][0]

    def set_state(self, key, value):
        self.x("UPDATE edi_state SET value = ? WHERE name = ?", (str(value), key))

    def next_no(self, key):
        n = int(self.state(key))
        self.set_state(key, n + 1)
        return n


# --------------------------------------------------------------- X12 4010

COLS = ("txn_id", "owner", "txn_type", "doc_no", "bol_no", "line_no", "item_no",
        "lot_no", "cases", "lbs", "reason", "party", "scac", "created_ts", "modified_ts")


def seg(*els):
    return "*".join("" if e is None else str(e) for e in els) + "~"


def ymd(ts):
    return ts[:10].replace("-", "")


def body_944(doc):
    h = doc[0]
    out = [seg("W17", "F", ymd(h["created_ts"]), h["doc_no"], h["bol_no"])]
    for r in doc:
        out.append(seg("W07", r["cases"], "CA", "", "VN", r["item_no"], "", "", r["lot_no"]))
        out.append(seg("W20", 1, "", "", "%.2f" % r["lbs"], "G", "L"))
    out.append(seg("W14", sum(r["cases"] for r in doc)))
    return out


def body_945(doc):
    h = doc[0]
    out = [seg("W06", "F", h["doc_no"], ymd(h["created_ts"]), h["bol_no"]),
           seg("N1", "ST", h["party"]),
           seg("G62", "11", ymd(h["created_ts"])),
           seg("W27", "M", h["scac"])]
    for n, r in enumerate(doc, 1):
        out.append(seg("LX", n))
        out.append(seg("W12", "CC", r["cases"], r["cases"], 0, "CA", "", "VN",
                       r["item_no"], r["lot_no"], "%.2f" % r["lbs"], "G", "L"))
    out.append(seg("W03", sum(r["cases"] for r in doc),
                   "%.2f" % sum(r["lbs"] for r in doc), "LB"))
    return out


def body_947(doc):
    h = doc[0]
    out = [seg("W15", ymd(h["created_ts"]), h["doc_no"])]
    for r in doc:
        out.append(seg("W19", r["reason"], r["cases"], "CA", "", "VN", r["item_no"],
                       r["lot_no"], "%.2f" % r["lbs"], "G", "L"))
    return out


BODY = {"944": body_944, "945": body_945, "947": body_947}


def group_docs(rows):
    """One transaction set per document and bill of lading."""
    key = lambda r: (r["txn_type"], r["doc_no"], r["bol_no"] or "")
    rows = sorted(rows, key=lambda r: key(r) + (r["line_no"],))
    return [list(g) for _, g in itertools.groupby(rows, key)]


def build_interchange(sender, receiver, isa_no, gs_next, docs, stamp):
    """Returns (text, index). index = [(doc, gs_no, st_no), ...]"""
    d, t = stamp[2:10].replace("-", ""), stamp[11:16].replace(":", "")
    out = [seg("ISA", "00", " " * 10, "00", " " * 10, "ZZ", sender.ljust(15), "ZZ",
               receiver.ljust(15), d, t, "U", "00401", "%09d" % isa_no, "0", "P", ">")]
    index, st, ngroups = [], 0, 0
    for txn_type in ("RCV", "SHP", "ADJ"):
        sub = [x for x in docs if x[0]["txn_type"] == txn_type]
        if not sub:
            continue
        ts_id, fg = DOC[txn_type]
        gs = gs_next()
        ngroups += 1
        out.append(seg("GS", fg, sender, receiver, "20" + d, t, gs, "X", "004010"))
        for doc in sub:
            st += 1
            body = BODY[ts_id](doc)
            out.append(seg("ST", ts_id, "%04d" % st))
            out.extend(body)
            out.append(seg("SE", len(body) + 2, "%04d" % st))
            index.append((doc, gs, "%04d" % st))
        out.append(seg("GE", len(sub), gs))
    out.append(seg("IEA", ngroups, "%09d" % isa_no))
    return "\n".join(out) + "\n", index


# --------------------------------------------------------------- transport

class AS2:
    """Hands the payload to the local AS2 gateway and waits for the MDN."""

    def __init__(self, cfg, dry_dir=None):
        self.url = cfg["as2"]["gateway_url"]
        self.timeout = cfg["as2"].getint("mdn_timeout")
        self.dry_dir = dry_dir

    def post(self, partner, isa_no, payload):
        if self.dry_dir:
            os.makedirs(self.dry_dir, exist_ok=True)
            with open(os.path.join(self.dry_dir, "%s_%09d.edi" % (partner, isa_no)), "w") as f:
                f.write(payload)
            return
        import socket
        import urllib.error
        import urllib.request
        req = urllib.request.Request(
            self.url + "/" + partner, data=payload.encode("ascii", "replace"),
            headers={"Content-Type": "application/edi-x12"})
        try:
            urllib.request.urlopen(req, timeout=self.timeout).read()
        except (socket.timeout, urllib.error.URLError):
            raise MDNTimeout()


# --------------------------------------------------------------- service

SELECT_SQL = """
    SELECT txn_id, owner, txn_type, doc_no, bol_no, line_no, item_no, lot_no,
           cases, lbs, reason, party, scac, created_ts, modified_ts
      FROM inv_txn
     WHERE modified_ts > ?
       AND modified_ts <= ?
     ORDER BY txn_id
"""


class Notifier:

    def __init__(self, cfg, db, as2, dry=False):
        self.cfg, self.db, self.as2, self.dry = cfg, db, as2, dry
        self.sender = cfg["edi"]["sender_id"]
        self.overlap = cfg["edi"].getint("overlap_minutes")
        self.attempts = cfg["as2"].getint("max_attempts")
        self.partners = dict(cfg["partners"])          # owner code -> receiver id

    def poll(self):
        hi = self.db.now()
        wm = self.db.state("last_poll_ts")
        lo = (dt.datetime.strptime(wm, TS) - dt.timedelta(minutes=self.overlap)).strftime(TS)
        t0 = time.time()
        rows = [dict(zip(COLS, r)) for r in self.db.q(SELECT_SQL, (lo, hi))]
        log.info("poll wm=%s hi=%s rows=%d q=%.1fs", wm, hi, len(rows), time.time() - t0)
        for owner in self.partners:
            mine = [r for r in rows if r["owner"] == owner]
            if mine:
                self.transmit(owner, group_docs(mine), hi)
        self.db.set_state("last_poll_ts", hi)
        if not self.dry:
            self.db.cn.commit()

    def transmit(self, owner, docs, stamp):
        for attempt in range(1, self.attempts + 1):
            isa = self.db.next_no("next_isa_" + owner)
            text, index = build_interchange(
                self.sender, self.partners[owner], isa,
                lambda: self.db.next_no("next_gs_" + owner), docs, stamp)
            self.archive(owner, isa, text)
            try:
                self.as2.post(owner, isa, text)
                log.info("sent %s isa=%09d docs=%d lines=%d", owner, isa, len(docs),
                         sum(len(d) for d in docs))
                break
            except MDNTimeout:
                log.warning("MDN timeout %s isa=%09d attempt=%d", owner, isa, attempt)
        else:
            log.error("giving up %s isa=%09d after %d attempts", owner, isa, self.attempts)
        for doc, gs, st in index:
            for n, r in enumerate(doc, 1):
                self.db.x("INSERT INTO edi_sent (txn_id, partner, doc_type, isa_ctrl, gs_ctrl,"
                          " st_ctrl, line_no, sent_ts, ack_status) VALUES (?,?,?,?,?,?,?,?,?)",
                          (r["txn_id"], owner, DOC[r["txn_type"]][0], isa, gs, st, n, stamp, "NONE"))

    def archive(self, owner, isa, text):
        if self.dry:
            return
        path = os.path.join(self.cfg["edi"]["archive_dir"], "%s_%09d.edi" % (owner, isa))
        with open(path, "w") as f:
            f.write(text)

    def read_acks(self):
        for path in sorted(glob.glob(os.path.join(self.cfg["edi"]["inbound_dir"], "*.997"))):
            with open(path) as f:
                segs = [s.strip().split("*") for s in f.read().split("~") if s.strip()]
            owner = os.path.basename(path)[:3]
            gs = None
            for s in segs:
                if s[0] == "AK1":
                    gs = s[2]
                elif s[0] == "AK9":
                    status = "REJ" if s[1] == "R" else "ACK"
                    n = self.db.x("UPDATE edi_sent SET ack_status = ? WHERE partner = ? AND gs_ctrl = ?",
                                  (status, owner, int(gs)))
                    if not n:
                        log.info("997 %s gs=%s not in edi_sent, ignored", owner, gs)
                    elif status == "REJ":
                        log.warning("997 %s gs=%s AK9=%s REJ", owner, gs, s[1])
                    else:
                        log.info("997 %s gs=%s AK9=%s ACK", owner, gs, s[1])
            os.replace(path, path + ".done")
        self.db.cn.commit()

    def run(self):
        every = self.cfg["edi"].getint("poll_minutes") * 60
        while True:
            try:
                self.read_acks()
                self.poll()
            except Exception:
                self.db.cn.rollback()
                log.exception("poll failed, will try again next cycle")
            time.sleep(every - time.time() % every)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--once", action="store_true")
    ap.add_argument("--db", help="sqlite copy of the WMS tables")
    ap.add_argument("--dry-run", metavar="DIR")
    ap.add_argument("--asof", help="pretend the database clock reads this (YYYY-MM-DD HH:MM:SS)")
    ap.add_argument("--keep", action="store_true", help="with --dry-run, keep state changes")
    a = ap.parse_args(argv)

    cfg = configparser.ConfigParser()
    cfg.optionxform = str
    cfg.read(a.config)
    logging.basicConfig(
        level=logging.INFO, format="%(asctime)s %(levelname)-5s %(message)s",
        **({"stream": sys.stdout} if a.dry_run else {"filename": cfg["edi"]["log_file"]}))
    db = Db(cfg, a.db, a.asof)
    n = Notifier(cfg, db, AS2(cfg, a.dry_run), dry=bool(a.dry_run))
    log.info("edi_notify %s start overlap=%d", VERSION, n.overlap)
    if a.once:
        n.poll()
        if a.dry_run and a.keep:
            db.cn.commit()
    else:
        n.run()


if __name__ == "__main__":
    main()
```

## helpdesk\_export\_2026-04\_05.pdf

[Open the file](inputs/helpdesk_export_2026-04_05.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Duwamish Cold Storage Co. IT help desk
Page 1
Help desk export: WMS and EDI, 1 April to 22 May 2026
Duwamish Cold Storage Co., IT. Exported 23 May 2026 06:48 by tkealoha. Filter: system = WMSPROD or EDI01. 10
records, oldest first.
INC-2262 Zebra on dock 5 prints blank tags
Opened 2 Apr 2026 by rboyd. Closed 2 Apr. Owner tkealoha
Head cleaned, darkness set back to 18. Fine since.
CHG-0398 Turn on READ_COMMITTED_SNAPSHOT for WMSPROD
Requested 6 Apr 2026 by rboyd. Done Sat 11 Apr, 22:00 to 22:20. Owner tkealoha
RF guns on docks 3 to 6 freeze when a big load confirms, sometimes for half an hour. Ship confirm and receipt close
each hold their locks until they commit, and anything that reads inv_txn queues behind them: guns, label print,
customer portal.
ALTER DATABASE WMSPROD SET READ_COMMITTED_SNAPSHOT ON WITH ROLLBACK IMMEDIATE. Took
20 seconds.
Effect on other applications: none expected, no code change needed. Back-out: set it OFF in the next window. 20
Apr: rboyd reports no frozen guns since. Docks want this kept.
WMS-117 Mark re-glazed lots on the pallet tag
Requested 15 Apr 2026 by rboyd. Done 17 Apr. Owner tkealoha
Forklift drivers keep pulling the old pallet when a lot has been re-glazed, because both tags look the same. Re-glazed
product will get its own lot, which is the parent lot with a star on the end. Scans and prints fine on Code 128.
Customer's own lot number goes in cust_lot_ref on lot_master. First use 20 Apr.
CHG-0411 Renew AS2 certificate, Polar Reef
Done 22 Apr 2026. Owner mwhite
Swapped 12:30. Test message OK.
INC-2291 Chirikof: scale corrections not reaching them
Opened 27 Apr 2026 by elynch (Chirikof). Closed 7 May. Owner mwhite
Scale office reweighs a shipped line, our weight changes, theirs doesn't. Ethan gave three orders: 88413, 88507,
88546.
6 May, mwhite: the reweigh updates the row, so the poll does read it again, but the txn id is already in edi_sent and it
gets skipped. See CHG-0427.
7 May, mwhite: sent the three by hand as 947 WC, control number 000004072. Ethan sees them. Closing.
CHG-0427 edi_notify 3.4.2: let weight corrections through
Done 6 May 2026, 19:00. Owner mwhite. Approved cpetrov
Took out the edi_sent check so a changed row goes out again. With the check gone the 15 minute overlap would
send everything two or three times, so overlap goes to 0. The window runs from the last poll to this one with no hole
in it, so nothing can fall between.
--- edi_notify.py  3.3.0
+++ edi_notify.py  3.4.2

--- page 2 of 2 ---
Duwamish Cold Storage Co. IT help desk
Page 2
@@ Notifier.poll
         rows = [dict(zip(COLS, r)) for r in self.db.q(SELECT_SQL, (lo, hi))]
-        seen = set(r[0] for r in self.db.q("SELECT txn_id FROM edi_sent"))
-        new = [r for r in rows if r["txn_id"] not in seen]
-        log.info("poll wm=%s hi=%s rows=%d new=%d q=%.1fs", ...)
-        rows = new
+        log.info("poll wm=%s hi=%s rows=%d q=%.1fs", ...)
--- edi_notify.ini
-overlap_minutes = 15
+overlap_minutes = 0
Tested with one reweighed line on the test database. Back-out: restore 3.3.0 and the old ini.
INC-2318 EDI01 clock is fast
Opened 14 May 2026 by tkealoha. Closed 14 May
Server was 47 seconds ahead of WMSDB01. Time service had stopped, probably in March. Restarted and resynced
09:40. In step since.
INC-2330 Chirikof getting duplicate 945s
Opened 18 May 2026 by mortega (Chirikof). Open. Owner cpetrov
Started over the weekend of 16 May according to them. Their AS2 gateway was moved to a new server on Friday
night the 15th and was slow to answer. Our log has a run of MDN timeouts 16 to 18 May.
20 May, cpetrov: 88904 is missing at their end as well. Left our dock on the 13th.
INC-2334 Stop Chirikof feed
Opened 22 May 2026 by cpetrov. Open
Ethan shut his port at 14:00. Service stopped on EDI01 at 14:02, which stops all three customers on it. Warehouse is
working as normal. Restart planned Tue 26 May 05:00.
INC-2336 Portal slow for Sno-Bay
Opened 22 May 2026 by customer service. Open. Owner tkealoha
Report page takes 40 seconds. Not looked at yet.
```

## wms\_extract.sqlite

[Open the file](inputs/wms_extract.sqlite) · SQLite database, 956 KB

**Table: owner** (3 rows)

| owner | name |
|---|---|
| CHK | CHIRIKOF SEAFOODS INC |
| PLR | POLAR REEF TRADING LLC |
| SNB | SNO-BAY PROVISIONS |

**Table: item\_master** (17 rows)

| item\_no | descr | case\_lb | catch\_wt | uom |
|---|---|---|---|---|
| 10110 | POLLOCK FILLET BLOCK PBO 3/16.5 LB | 49.5 | N | CA |
| 10118 | POLLOCK MINCE BLOCK 3/16.5 LB | 49.5 | N | CA |
| 10240 | PACIFIC COD H&amp;G J-CUT 3-5 LB FZN | 48.2 | Y | CA |
| 10255 | PACIFIC COD FILLET IQF 8-16 OZ | 40 | N | CA |
| 10325 | SOCKEYE H&amp;G 4-6 LB FZN | 51.6 | Y | CA |
| 10331 | CHUM H&amp;G 6-9 LB FZN | 53.4 | Y | CA |
| 10410 | HALIBUT H&amp;G 10-20 LB FZN | 61.8 | Y | CA |
| 10520 | SNOW CRAB CLUSTER 5-8 OZ | 30 | N | CA |
| 10610 | SURIMI FA GRADE 2/10 KG | 44.09 | N | CA |
| 10705 | BLACK COD J-CUT 5-7 LB | 50.7 | Y | CA |
| 10830 | POLLOCK ROE MK 22.5 KG | 49.6 | N | CA |
| 20014 | YELLOWFIN SOLE H&amp;G | 44 | N | CA |
| 20031 | ATKA MACKEREL H&amp;G | 39.7 | N | CA |
| 20077 | ROCKFISH J-CUT | 50.4 | Y | CA |
| 30102 | CHICKEN THIGH BLS 4/10 | 40 | N | CA |

… (2 more rows in the original file)

**Table: lot\_master** (793 rows)

| lot\_no | owner | item\_no | recv\_date | cust\_lot\_ref | note |
|---|---|---|---|---|---|
| SV6013-01 | CHK | 10410 | 2026-01-16 |   |   |
| NP6035-01 | CHK | 10240 | 2026-02-10 |   |   |
| NP6038-01 | CHK | 10110 | 2026-02-13 |   |   |
| KB6068-01 | CHK | 10331 | 2026-03-15 |   |   |
| SV6015-01 | CHK | 10118 | 2026-01-24 |   |   |
| AR6069-01 | CHK | 10255 | 2026-03-15 |   |   |
| KB6011-01 | CHK | 10110 | 2026-01-19 |   |   |
| KB6060-01 | CHK | 10325 | 2026-03-06 |   |   |
| NP6017-01 | CHK | 10520 | 2026-01-24 |   |   |
| SV6050-01 | CHK | 10118 | 2026-02-21 |   |   |
| NP6076-01 | CHK | 10110 | 2026-03-19 |   |   |
| NP6036-01 | CHK | 10705 | 2026-02-11 |   |   |
| AR6046-01 | CHK | 10830 | 2026-02-21 |   |   |
| OD6054-01 | CHK | 10240 | 2026-03-03 |   |   |
| NP6079-01 | CHK | 10520 | 2026-03-25 |   |   |

… (778 more rows in the original file)

**Table: inv\_open** (135 rows)

| lot\_no | owner | item\_no | cases | lbs | as\_of |
|---|---|---|---|---|---|
| SV6013-01 | CHK | 10410 | 1539 | 96646.4 | 2026-04-01 00:00:00 |
| NP6035-01 | CHK | 10240 | 2051 | 98045.4 | 2026-04-01 00:00:00 |
| NP6038-01 | CHK | 10110 | 625 | 30937.5 | 2026-04-01 00:00:00 |
| KB6068-01 | CHK | 10331 | 1933 | 103966 | 2026-04-01 00:00:00 |
| SV6015-01 | CHK | 10118 | 1368 | 67716 | 2026-04-01 00:00:00 |
| AR6069-01 | CHK | 10255 | 2239 | 89560 | 2026-04-01 00:00:00 |
| KB6011-01 | CHK | 10110 | 463 | 22918.5 | 2026-04-01 00:00:00 |
| KB6060-01 | CHK | 10325 | 303 | 15384.5 | 2026-04-01 00:00:00 |
| NP6017-01 | CHK | 10520 | 2320 | 69600 | 2026-04-01 00:00:00 |
| SV6050-01 | CHK | 10118 | 1321 | 65389.5 | 2026-04-01 00:00:00 |
| NP6076-01 | CHK | 10110 | 2151 | 106474 | 2026-04-01 00:00:00 |
| NP6036-01 | CHK | 10705 | 1199 | 60732.3 | 2026-04-01 00:00:00 |
| AR6046-01 | CHK | 10830 | 641 | 31793.6 | 2026-04-01 00:00:00 |
| OD6054-01 | CHK | 10240 | 1028 | 50063.9 | 2026-04-01 00:00:00 |
| NP6079-01 | CHK | 10520 | 362 | 10860 | 2026-04-01 00:00:00 |

… (120 more rows in the original file)

**Table: inv\_txn** (3,247 rows)

| txn\_id | owner | txn\_type | doc\_no | bol\_no | line\_no | item\_no | lot\_no | cases | lbs | reason | party | scac | created\_ts | modified\_ts | modified\_by |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2204118 | SNB | RCV | R41378 | V0735 | 1 | 30102 | SB-1207 | 300 | 12000 |   |   |   | 2026-04-01 06:25:52 | 2026-04-01 06:25:52 | rf-dock1 |
| 2204119 | SNB | RCV | R41378 | V0735 | 2 | 30140 | SB-1208 | 260 | 7800 |   |   |   | 2026-04-01 06:25:57 | 2026-04-01 06:25:57 | rf-dock1 |
| 2204120 | SNB | RCV | R41378 | V0735 | 3 | 30140 | SB-1209 | 272 | 8160 |   |   |   | 2026-04-01 06:26:01 | 2026-04-01 06:26:01 | rf-dock1 |
| 2204121 | SNB | RCV | R41378 | V0735 | 4 | 30102 | SB-1210 | 400 | 16000 |   |   |   | 2026-04-01 06:26:06 | 2026-04-01 06:26:06 | rf-dock1 |
| 2204122 | PLR | SHP | 4412 | 557014 | 1 | 20031 | PR-1188 | 24 | 952.8 |   | DC 1 | HJMU | 2026-04-01 06:44:05 | 2026-04-01 06:44:05 | rf-dock2 |
| 2204123 | PLR | SHP | 4412 | 557014 | 2 | 20014 | PR-1191 | 50 | 2200 |   | DC 1 | HJMU | 2026-04-01 06:44:10 | 2026-04-01 06:44:10 | rf-dock2 |
| 2204124 | PLR | SHP | 4412 | 557014 | 3 | 20031 | PR-1190 | 30 | 1191 |   | DC 1 | HJMU | 2026-04-01 06:44:15 | 2026-04-01 06:44:15 | rf-dock2 |
| 2204125 | CHK | SHP | 88103 | 557018 | 1 | 10520 | NP6079-01 | 72 | 2160 |   | HARVEST LINE INSTITUTIONAL | HJMU | 2026-04-01 07:15:52 | 2026-04-01 07:15:52 | rf-dock3 |
| 2204126 | CHK | SHP | 88103 | 557018 | 2 | 10331 | NP6010-01 | 24 | 1244.7 |   | HARVEST LINE INSTITUTIONAL | HJMU | 2026-04-01 07:15:56 | 2026-04-01 07:15:56 | rf-dock3 |
| 2204127 | CHK | SHP | 88103 | 557018 | 3 | 10705 | KB6039-01 | 80 | 4028.5 |   | HARVEST LINE INSTITUTIONAL | HJMU | 2026-04-01 07:16:00 | 2026-04-01 07:16:00 | rf-dock3 |
| 2204128 | CHK | SHP | 88104 | 557019 | 1 | 10410 | NP6021-01 | 12 | 763.3 |   | SUNRISE SURIMI CO LTD | LYNR | 2026-04-01 09:01:29 | 2026-04-01 09:01:29 | rf-frz5 |
| 2204129 | CHK | SHP | 88104 | 557019 | 2 | 10705 | AR6017-01 | 30 | 1524.1 |   | SUNRISE SURIMI CO LTD | LYNR | 2026-04-01 09:01:34 | 2026-04-01 09:01:34 | rf-frz5 |
| 2204130 | CHK | ADJ | AJ70220 |   | 1 | 10520 | NP6085-01 | -5 | -150 | DM |   |   | 2026-04-01 09:47:02 | 2026-04-01 09:47:02 | rf-frz5 |
| 2204131 | CHK | SHP | 88105 | 557023 | 1 | 10410 | SV6036-01 | 64 | 3850.5 |   | NORDHAVN TRADING BV | PNWT | 2026-04-01 10:21:54 | 2026-04-01 10:21:54 | rf-dock2 |
| 2204132 | CHK | SHP | 88105 | 557023 | 2 | 10520 | KB6072-01 | 32 | 960 |   | NORDHAVN TRADING BV | PNWT | 2026-04-01 10:21:58 | 2026-04-01 10:21:58 | rf-dock2 |

… (3,232 more rows and more columns in the original file)

**Table: batch\_hist** (1,092 rows)

| batch\_id | job | begin\_ts | end\_ts | status | user\_id | row\_count |
|---|---|---|---|---|---|---|
| 913205 | RCVCLOSE | 2026-04-01 06:25:50 | 2026-04-01 06:26:11 | C | rf-dock1 | 4 |
| 913206 | SHIPCONF | 2026-04-01 06:44:03 | 2026-04-01 06:44:20 | C | rf-dock2 | 3 |
| 913207 | SHIPCONF | 2026-04-01 07:15:50 | 2026-04-01 07:16:04 | C | rf-dock3 | 3 |
| 913208 | SHIPCONF | 2026-04-01 09:01:27 | 2026-04-01 09:01:38 | C | rf-frz5 | 2 |
| 913210 | ADJPOST | 2026-04-01 09:46:58 | 2026-04-01 09:47:07 | C | rf-frz5 | 1 |
| 913213 | SHIPCONF | 2026-04-01 10:21:52 | 2026-04-01 10:22:16 | C | rf-dock2 | 5 |
| 913214 | SHIPCONF | 2026-04-01 10:25:19 | 2026-04-01 10:25:30 | C | rf-dock1 | 2 |
| 913216 | SHIPCONF | 2026-04-01 10:28:15 | 2026-04-01 10:28:29 | C | ship\_svc | 2 |
| 913218 | SHIPCONF | 2026-04-01 10:33:39 | 2026-04-01 10:33:52 | C | ship\_svc | 3 |
| 913219 | SHIPCONF | 2026-04-01 11:15:37 | 2026-04-01 11:15:58 | C | rf-frz5 | 5 |
| 913222 | SHIPCONF | 2026-04-01 11:41:23 | 2026-04-01 11:41:53 | C | rf-dock1 | 6 |
| 913225 | SHIPCONF | 2026-04-01 12:16:54 | 2026-04-01 12:17:11 | C | ship\_svc | 2 |
| 913226 | SHIPCONF | 2026-04-01 13:11:52 | 2026-04-01 13:12:21 | C | rf-frz5 | 6 |
| 913228 | SHIPCONF | 2026-04-01 13:49:12 | 2026-04-01 13:49:33 | C | ship\_svc | 3 |
| 913229 | ADJPOST | 2026-04-01 13:57:00 | 2026-04-01 13:57:09 | C | rf-frz4 | 1 |

… (1,077 more rows in the original file)

**Table: lot\_balance** (793 rows)

| lot\_no | owner | item\_no | cases | lbs |
|---|---|---|---|---|
| SV6013-01 | CHK | 10410 | 1019 | 64088.2 |
| NP6035-01 | CHK | 10240 | 1738 | 83098.3 |
| NP6038-01 | CHK | 10110 | 233 | 11533.5 |
| KB6068-01 | CHK | 10331 | 1655 | 88925.4 |
| SV6015-01 | CHK | 10118 | 1348 | 66726 |
| AR6069-01 | CHK | 10255 | 1619 | 64760 |
| KB6011-01 | CHK | 10110 | 61 | 3019.5 |
| KB6060-01 | CHK | 10325 | 20 | 946.9 |
| NP6017-01 | CHK | 10520 | 2024 | 60720 |
| SV6050-01 | CHK | 10118 | 894 | 44253 |
| NP6076-01 | CHK | 10110 | 1826 | 90387 |
| NP6036-01 | CHK | 10705 | 1071 | 54304.6 |
| AR6046-01 | CHK | 10830 | 523 | 25940.8 |
| OD6054-01 | CHK | 10240 | 508 | 24822.2 |
| NP6079-01 | CHK | 10520 | 50 | 1500 |

… (778 more rows in the original file)

**Table: edi\_sent** (3,079 rows)

| txn\_id | partner | doc\_type | isa\_ctrl | gs\_ctrl | st\_ctrl | line\_no | sent\_ts | ack\_status |
|---|---|---|---|---|---|---|---|---|
| 2204118 | SNB | 944 | 2278 | 3842 | 0001 | 1 | 2026-04-01 06:30:02 | ACK |
| 2204119 | SNB | 944 | 2278 | 3842 | 0001 | 2 | 2026-04-01 06:30:02 | ACK |
| 2204120 | SNB | 944 | 2278 | 3842 | 0001 | 3 | 2026-04-01 06:30:02 | ACK |
| 2204121 | SNB | 944 | 2278 | 3842 | 0001 | 4 | 2026-04-01 06:30:02 | ACK |
| 2204122 | PLR | 945 | 1905 | 2991 | 0001 | 1 | 2026-04-01 06:45:02 | ACK |
| 2204123 | PLR | 945 | 1905 | 2991 | 0001 | 2 | 2026-04-01 06:45:02 | ACK |
| 2204124 | PLR | 945 | 1905 | 2991 | 0001 | 3 | 2026-04-01 06:45:02 | ACK |
| 2204125 | CHK | 945 | 3619 | 6121 | 0001 | 1 | 2026-04-01 07:20:02 | ACK |
| 2204126 | CHK | 945 | 3619 | 6121 | 0001 | 2 | 2026-04-01 07:20:02 | ACK |
| 2204127 | CHK | 945 | 3619 | 6121 | 0001 | 3 | 2026-04-01 07:20:02 | ACK |
| 2204128 | CHK | 945 | 3620 | 6122 | 0001 | 1 | 2026-04-01 09:05:01 | ACK |
| 2204129 | CHK | 945 | 3620 | 6122 | 0001 | 2 | 2026-04-01 09:05:01 | ACK |
| 2204130 | CHK | 947 | 3621 | 6123 | 0001 | 1 | 2026-04-01 09:50:01 | ACK |
| 2204131 | CHK | 945 | 3622 | 6124 | 0001 | 1 | 2026-04-01 10:25:01 | ACK |
| 2204132 | CHK | 945 | 3622 | 6124 | 0001 | 2 | 2026-04-01 10:25:01 | ACK |

… (3,064 more rows in the original file)

**Table: edi\_state** (7 rows)

| name | value |
|---|---|
| last\_poll\_ts | 2026-05-22 14:00:01 |
| next\_isa\_CHK | 4312 |
| next\_gs\_CHK | 6828 |
| next\_isa\_PLR | 2082 |
| next\_gs\_PLR | 3169 |
| next\_isa\_SNB | 2463 |
| next\_gs\_SNB | 4027 |
