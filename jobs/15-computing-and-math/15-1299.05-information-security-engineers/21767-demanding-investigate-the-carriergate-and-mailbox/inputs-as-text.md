# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SEC-2026-1187\_ticket.pdf

[Open the file](inputs/SEC-2026-1187_ticket.pdf) · PDF, 4 KB

```
SEC-2026-1187  |  exported 10/15/2026 08:52 ET  |  Tallstack Logistics - Internal
Page 1
SEC-2026-1187: Mailbox compromise, dr2093
Opened
10/06/2026 09:26 ET (reopened 10/09/2026)
Severity
2
Status
Assigned
Queue
Security Engineering
Users named
Daniel Reynolds (dr2093), Alexis Davis (ad4471)
Systems
Exchange Online, CarrierGate
Attachments
reported_phish_2026-10-06.eml; carrier_pay_calls_2026-10-14.eml
Work log
All times Eastern.
Time
By
Entry
10/06 09:26
Phish button
2 user reports, subject "Updated remit-to policy - please review before Friday". Sender shows as
ad4471.
10/06 11:41
Billy Turner
Link blocked at the web gateway. Called Alexis Davis (ad4471), she says she never sent it. From
address is hers so going with spoofed display. Reported copy saved to ticket. Closing.
10/09 09:52
Defender
HIGH - Suspicious inbox manipulation rule. User dr2093. Rule name "..", moves to RSS Feeds,
mark read.
10/09 10:04
Billy Turner
Reopening / linking to the 10/06 phish.
10/09 11:15
Billy Turner
Talked to Daniel Reynolds (dr2093, carrier payables). He opened the 10/06 mail, signed in,
approved the push on his phone, got a blank page and moved on. Did not make the inbox rule.
10/09 12:50
Billy Turner
Sign-ins for dr2093: Ashburn VA on 10/06 09:31 and Dallas right after, not him. Everything else is
Florence KY or HQ. He lives in Florence and works from home M/W/F so that is him.
10/09 13:40
Billy Turner
Password reset, sessions revoked. Rule removed 13:44.
10/09 14:20
Billy Turner
Checked ad4471 as well since her name was on the mail. MFA satisfied on every sign-in, no
failures, no Defender alerts. Locations Cincinnati and around. No action.
10/09 14:35
Roger Patel
Help desk got Daniel signed back in on the new password. Two Authenticator entries on his
profile, one is probably an old phone. Left both, he was in a hurry.
10/09 15:10
Billy Turner
Bryan Mendoza looked up CarrierGate exports under dr2093 for the week. 1099_PREP on 10/07:
EXP-88412 (1,045 rows) and EXP-88413 (4,982 rows, all states). Worst case is the all-states one,
4,982 carriers.
10/09 15:30
Billy Turner
Contained. One account. Window 10/06 09:31 to 10/09 13:40. Severity lowered to 3.
10/13 16:25
Ravi Garza
Carriers calling about missing payments, may be nothing to do with this. Will send a note.
10/14 11:32
Billy Turner
Ravi's note attached. Looked at the remit changes on the first two: requested by dr2093,
approved by ad4471, so two people signed off and the callback note is filled in. Asked Ravi to
check with the carriers what they sent us.
10/14 17:05
Billy Turner
Severity back to 2. Reassigned to Security Engineering (Adaeze Carpenter). Evidence pulls
requested for the morning.
```

## carrier\_ach\_oct2026.xlsx

[Open the file](inputs/carrier_ach_oct2026.xlsx) · Excel workbook, 185 KB

**Sheet: payments**

| batch\_id | built\_at | effective\_date | trace\_no | carrier\_id | pay\_to\_type | pay\_to\_id | invoices | amount | rtg4 | acct4 | status |
|---|---|---|---|---|---|---|---|---|---|---|---|
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100432 | CR-10044 | FACTOR | F-0126 | 1 | 1810.87 | 2655 | 5240 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100434 | CR-10073 | FACTOR | F-0118 | 1 | 3112.96 | 0885 | 8731 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100437 | CR-10088 | FACTOR | F-0134 | 1 | 1815.49 | 3229 | 7166 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100440 | CR-10105 | FACTOR | F-0110 | 1 | 1550.92 | 7367 | 4555 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100443 | CR-10135 | FACTOR | F-0104 | 3 | 6551.69 | 8199 | 5628 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100444 | CR-10183 | CARRIER | CR-10183 | 1 | 3168.86 | 7704 | 8296 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100447 | CR-10192 | CARRIER | CR-10192 | 1 | 2681.83 | 0484 | 5568 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100449 | CR-10246 | FACTOR | F-0118 | 4 | 8286.84 | 0885 | 8731 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100450 | CR-10251 | FACTOR | F-0102 | 1 | 2517.21 | 5048 | 2941 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100453 | CR-10296 | CARRIER | CR-10296 | 3 | 6972.4 | 7755 | 1606 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100454 | CR-10378 | FACTOR | F-0106 | 2 | 2223.44 | 9570 | 8290 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100457 | CR-10383 | CARRIER | CR-10383 | 1 | 2391.14 | 3995 | 3287 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100460 | CR-10394 | CARRIER | CR-10394 | 1 | 3455.81 | 4468 | 4722 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100461 | CR-10425 | CARRIER | CR-10425 | 1 | 3744.95 | 6916 | 1309 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100464 | CR-10427 | FACTOR | F-0108 | 1 | 3412.22 | 1323 | 3928 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100467 | CR-10478 | CARRIER | CR-10478 | 1 | 2359.26 | 2971 | 4941 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100469 | CR-10506 | FACTOR | F-0123 | 1 | 3718.26 | 8684 | 6216 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100471 | CR-10534 | CARRIER | CR-10534 | 2 | 4190.31 | 9932 | 2380 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100474 | CR-10539 | CARRIER | CR-10539 | 1 | 2783.86 | 5275 | 0185 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100477 | CR-10596 | CARRIER | CR-10596 | 1 | 2930.08 | 0205 | 3912 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100478 | CR-10619 | CARRIER | CR-10619 | 2 | 2692.7 | 4582 | 4655 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100481 | CR-10644 | CARRIER | CR-10644 | 2 | 1926.85 | 0948 | 9135 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100483 | CR-10695 | FACTOR | F-0120 | 1 | 2763.34 | 1352 | 9176 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100484 | CR-10788 | FACTOR | F-0133 | 2 | 2569.09 | 6434 | 3632 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100487 | CR-10802 | CARRIER | CR-10802 | 2 | 3413.66 | 1219 | 5591 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100489 | CR-10805 | FACTOR | F-0102 | 1 | 985.32 | 5048 | 2941 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100491 | CR-10819 | FACTOR | F-0106 | 1 | 1633.6 | 9570 | 8290 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100492 | CR-10821 | FACTOR | F-0134 | 2 | 2755 | 3229 | 7166 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100493 | CR-10829 | CARRIER | CR-10829 | 2 | 4256.8 | 8361 | 8953 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100495 | CR-10922 | CARRIER | CR-10922 | 1 | 3737.4 | 9386 | 6069 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100497 | CR-10946 | CARRIER | CR-10946 | 2 | 2405.93 | 4089 | 5684 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100500 | CR-10959 | CARRIER | CR-10959 | 1 | 1633.68 | 5915 | 1094 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100501 | CR-10966 | FACTOR | F-0120 | 1 | 2513.85 | 1352 | 9176 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100504 | CR-10977 | CARRIER | CR-10977 | 1 | 1753.45 | 0393 | 8201 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100507 | CR-11010 | CARRIER | CR-11010 | 1 | 1819.1 | 1090 | 0945 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100509 | CR-11022 | FACTOR | F-0123 | 2 | 2046.03 | 8684 | 6216 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100511 | CR-11038 | CARRIER | CR-11038 | 1 | 1502.23 | 5589 | 6269 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100514 | CR-11055 | CARRIER | CR-11055 | 1 | 2767.71 | 1688 | 8187 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100516 | CR-11060 | CARRIER | CR-11060 | 1 | 2717.61 | 5444 | 9185 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100518 | CR-11100 | CARRIER | CR-11100 | 2 | 3163.97 | 9471 | 7029 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100519 | CR-11120 | CARRIER | CR-11120 | 1 | 2004.15 | 7244 | 9759 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100520 | CR-11156 | CARRIER | CR-11156 | 1 | 1627.26 | 7144 | 9858 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100523 | CR-11206 | FACTOR | F-0123 | 2 | 2087.42 | 8684 | 6216 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100524 | CR-11243 | FACTOR | F-0124 | 1 | 2496.13 | 4458 | 5379 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100525 | CR-11246 | CARRIER | CR-11246 | 1 | 2787.22 | 2397 | 3978 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100528 | CR-11247 | CARRIER | CR-11247 | 1 | 1738.64 | 8696 | 3180 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100531 | CR-11251 | CARRIER | CR-11251 | 3 | 6613.2 | 0668 | 0686 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100532 | CR-11253 | CARRIER | CR-11253 | 1 | 1509.43 | 8722 | 9590 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100535 | CR-11283 | CARRIER | CR-11283 | 1 | 3257.64 | 8887 | 2772 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100538 | CR-11284 | CARRIER | CR-11284 | 1 | 1431.56 | 3638 | 5467 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100541 | CR-11300 | CARRIER | CR-11300 | 1 | 1295.87 | 0663 | 1262 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100542 | CR-11340 | FACTOR | F-0118 | 2 | 2655.52 | 0885 | 8731 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100544 | CR-11349 | CARRIER | CR-11349 | 2 | 3641.32 | 2663 | 0497 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100546 | CR-11353 | CARRIER | CR-11353 | 1 | 2831.45 | 5757 | 0592 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100549 | CR-11371 | FACTOR | F-0118 | 1 | 1306.08 | 0885 | 8731 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100550 | CR-11388 | CARRIER | CR-11388 | 2 | 2202.79 | 6805 | 2975 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100552 | CR-11402 | CARRIER | CR-11402 | 1 | 2295.46 | 0478 | 8172 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100553 | CR-11420 | FACTOR | F-0110 | 1 | 1741.07 | 7367 | 4555 | SETTLED |
| CP-20261002 | 2026-10-01 06:00 | 2026-10-02 | 7100556 | CR-11447 | FACTOR | F-0105 | 1 | 2766.71 | 2754 | 6633 | SETTLED |

… (2,974 more rows in the original file)

**Sheet: bank\_return\_file**

| file\_date | batch\_id | trace\_no | carrier\_id | code | orig\_entry\_amount | addenda |
|---|---|---|---|---|---|---|
| 2026-10-05 | CP-20261002 | 7100979 | CR-16130 | R04 | 2045.21 |   |
| 2026-10-06 | CP-20261005 | 7101933 | CR-16882 | R04 | 2302.65 |   |
| 2026-10-06 | CP-20261005 | 7101997 | CR-17335 | R02 | 1731.03 |   |
| 2026-10-06 | CP-20261005 | 7102003 | CR-17406 | C01 | 3701.05 | acct no. corrected, last4 7323 |
| 2026-10-08 | CP-20261007 | 7102307 | CR-11240 | R04 | 3471.63 |   |
| 2026-10-08 | CP-20261007 | 7102444 | CR-12826 | R03 | 3089.81 |   |
| 2026-10-08 | CP-20261007 | 7102765 | CR-15628 | C01 | 1484.76 | acct no. corrected, last4 5187 |
| 2026-10-12 | CP-20261009 | 7103294 | CR-12667 | C01 | 3658 | acct no. corrected, last4 5521 |
| 2026-10-12 | CP-20261009 | 7103854 | CR-18286 | R04 | 2624.62 |   |
| 2026-10-13 | CP-20261009 | 7103389 | CR-13519 | C01 | 3627.65 | acct no. corrected, last4 5459 |
| 2026-10-13 | CP-20261009 | 7103820 | CR-18019 | R02 | 2312.25 |   |
| 2026-10-14 | CP-20261013 | 7104405 | CR-15059 | R03 | 2961.4 |   |

## carrier\_master\_2026-10-15.xlsx

[Open the file](inputs/carrier_master_2026-10-15.xlsx) · Excel workbook, 839 KB

**Sheet: carriers**

| carrier\_id | application\_ref | dba\_name | entity\_type | tin\_type | tin\_token | home\_state | created\_at | status | status\_since | paid\_2025 | factor\_id | remit\_rtg4 | remit\_acct4 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CR-10001 |   | Fallen Oak Hollow Carriers LLC | Single-Member LLC | EIN | t\_fbe811db6c97 | MO | 2016-02-01 08:01 | ACTIVE | 2016-02-01 08:01 | 0 |   | 3549 | 0983 |
| CR-10002 |   | Ridge Station Trucking | Sole Proprietor | SSN | t\_4f7f664e0afb | IN | 2016-02-03 13:18 | INACTIVE | 2020-06-07 16:45 | 0 |   | 2998 | 9128 |
| CR-10003 |   | Eagle Creek Transfer | Sole Proprietor | SSN | t\_558d8724ec50 | GA | 2016-02-08 08:27 | ACTIVE | 2016-02-08 08:27 | 21192.2 |   | 0312 | 8204 |
| CR-10004 |   | Salt Lick Bend Express LLC | LLC | EIN | t\_9c51430372c8 | PA | 2016-02-09 10:34 | INACTIVE | 2020-04-28 06:27 | 18157.6 |   | 4541 | 5629 |
| CR-10005 |   | North Bend Point Cartage LLC | LLC | EIN | t\_7f8026fb85b7 | OH | 2016-02-12 13:08 | INACTIVE | 2025-06-21 01:55 | 5013.37 | F-0102 |   |   |
| CR-10006 |   | Timber Valley Express LLC | LLC | EIN | t\_32e582e8fcf1 | IN | 2016-02-13 13:28 | ACTIVE | 2016-02-13 13:28 | 62400.7 | F-0128 |   |   |
| CR-10007 |   | Juniper Crossing Hauling | Sole Proprietor | EIN | t\_97160d859f4b | OH | 2016-02-15 09:40 | ACTIVE | 2016-02-15 09:40 | 0 | F-0123 |   |   |
| CR-10008 |   | Twin Hill Logistics Inc | Corporation | EIN | t\_d8de8ce9641e | OH | 2016-02-15 14:22 | DNU | 2022-12-03 03:28 | 1377.79 | F-0111 |   |   |
| CR-10009 |   | Cedar Crossing Flatbed LLC | LLC | EIN | t\_ab2bc12cefa5 | FL | 2016-02-18 16:20 | ACTIVE | 2016-02-18 16:20 | 14507.7 |   | 3643 | 4527 |
| CR-10010 |   | Winding Bluff Trucking Inc | Corporation | EIN | t\_7ccd8af11367 | FL | 2016-02-19 16:02 | ACTIVE | 2016-02-19 16:02 | 1379.45 | F-0134 |   |   |
| CR-10011 |   | Hickory Run Lines | Sole Proprietor | SSN | t\_7658b255aafd | KY | 2016-02-25 13:44 | ACTIVE | 2016-02-25 13:44 | 6392.98 | F-0119 |   |   |
| CR-10012 |   | Silver Road Freight LLC | Single-Member LLC | EIN | t\_83c99414cb71 | OH | 2016-02-26 08:56 | ACTIVE | 2016-02-26 08:56 | 37567.5 | F-0111 |   |   |
| CR-10013 |   | Sugar Creek Creek Logistics Inc | Corporation | EIN | t\_f0e241527292 | GA | 2016-02-26 09:59 | ACTIVE | 2016-02-26 09:59 | 6743.11 |   | 3681 | 6597 |
| CR-10014 |   | Juniper Creek Freight LLC | LLC | EIN | t\_39847ee9dc1f | MO | 2016-02-27 10:54 | ACTIVE | 2016-02-27 10:54 | 0 |   | 0016 | 4578 |
| CR-10015 |   | Ridge Creek Transfer | Sole Proprietor | SSN | t\_236ce2bdeebb | IN | 2016-02-29 11:08 | INACTIVE | 2021-06-29 11:08 | 9984.28 |   | 0593 | 5034 |
| CR-10016 |   | Winding Creek Trucking Inc | Corporation | EIN | t\_a2972a05ec99 | OH | 2016-03-01 16:56 | INACTIVE | 2025-09-13 22:16 | 5315.24 |   | 7994 | 1485 |
| CR-10017 |   | Salt Lick Creek Cartage LLC | LLC | EIN | t\_9e2e58e214cd | PA | 2016-03-02 16:03 | ACTIVE | 2016-03-02 16:03 | 0 |   | 8757 | 4641 |
| CR-10018 |   | Laurel Hollow Cartage LLC | LLC | EIN | t\_2c356bdf0cbf | OH | 2016-03-07 11:27 | INACTIVE | 2020-10-22 19:44 | 19384.2 | F-0118 |   |   |
| CR-10019 |   | Gravel Valley Logistics LLC | Single-Member LLC | EIN | t\_9fb103a11ae1 | IL | 2016-03-10 10:48 | INACTIVE | 2023-01-27 00:14 | 3232.79 |   | 4089 | 1156 |
| CR-10020 |   | Prairie Hollow Cartage LLC | Single-Member LLC | EIN | t\_12528fb64273 | SC | 2016-03-12 11:35 | INACTIVE | 2025-03-24 19:58 | 16677.3 |   | 7534 | 9739 |
| CR-10021 |   | Cedar Valley Lines | Sole Proprietor | SSN | t\_f72831eb4fd1 | MI | 2016-03-13 15:27 | INACTIVE | 2023-12-31 06:33 | 124133 | F-0114 |   |   |
| CR-10022 |   | Walnut Branch Lines LLC | LLC | EIN | t\_d9f216973b2b | GA | 2016-03-14 10:32 | INACTIVE | 2026-10-11 08:20 | 0 |   | 8671 | 6812 |
| CR-10023 |   | Fallen Oak Bend Transport LLC | Single-Member LLC | EIN | t\_358ed4c40b4d | SC | 2016-03-14 11:56 | ACTIVE | 2016-03-14 11:56 | 0 | F-0122 |   |   |
| CR-10024 |   | Eagle Gap Transport LLC | LLC | EIN | t\_34bb408b8bc4 | OH | 2016-03-15 16:07 | INACTIVE | 2025-01-13 23:26 | 11433.6 |   | 2662 | 3399 |
| CR-10025 |   | Willow Fork Cartage LLC | Single-Member LLC | EIN | t\_743bff2815e3 | OH | 2016-03-18 11:17 | INACTIVE | 2023-03-07 22:28 | 14241.3 |   | 6409 | 1583 |
| CR-10026 |   | River Hill Flatbed Inc | Corporation | EIN | t\_1768894a80ae | IL | 2016-03-18 15:49 | ACTIVE | 2016-03-18 15:49 | 2583.48 | F-0127 |   |   |
| CR-10027 |   | Silver Bend Flatbed LLC | Single-Member LLC | EIN | t\_4e0dde9c55f4 | PA | 2016-03-19 09:02 | INACTIVE | 2022-06-27 09:47 | 0 |   | 2400 | 8378 |
| CR-10028 |   | Stillwater Valley Hotshot Inc | Corporation | EIN | t\_98a0606a8832 | GA | 2016-03-20 12:14 | INACTIVE | 2025-06-18 23:13 | 0 | F-0108 |   |   |
| CR-10029 |   | Juniper Bluff Express LLC | Single-Member LLC | EIN | t\_30d3c300cda8 | NC | 2016-03-22 09:45 | INACTIVE | 2021-01-14 10:40 | 727.27 |   | 6576 | 0604 |
| CR-10030 |   | Gravel Station Carriers LLC | LLC | EIN | t\_f06de3492059 | MI | 2016-03-28 08:20 | INACTIVE | 2024-08-20 13:19 | 130058 | F-0110 |   |   |
| CR-10031 |   | Old Mill Branch Lines LLC | Single-Member LLC | EIN | t\_a4a5bc835496 | IL | 2016-03-31 09:52 | INACTIVE | 2025-09-28 07:28 | 0 |   | 1494 | 9352 |
| CR-10032 |   | Briar Point Transport | Partnership | EIN | t\_b934dbd5fc79 | KY | 2016-03-31 16:22 | ACTIVE | 2016-03-31 16:22 | 9117.82 | F-0107 |   |   |
| CR-10033 |   | Salt Lick Hill Hauling LLC | Single-Member LLC | EIN | t\_d0d54213f79b | OH | 2016-04-02 08:58 | ACTIVE | 2016-04-02 08:58 | 20686.7 |   | 1747 | 3052 |
| CR-10034 |   | Walnut Run Hotshot LLC | Single-Member LLC | SSN | t\_d584856bc167 | TN | 2016-04-02 12:15 | ACTIVE | 2016-04-02 12:15 | 39490.5 | F-0114 |   |   |
| CR-10035 |   | Silver Crossing Hotshot | Sole Proprietor | SSN | t\_4d56a42d63a2 | TN | 2016-04-02 16:01 | INACTIVE | 2023-08-17 14:40 | 127.6 | F-0120 |   |   |
| CR-10036 |   | Willow Hill Cartage LLC | LLC | EIN | t\_4dcde015494f | IL | 2016-04-09 12:50 | INACTIVE | 2023-08-18 21:18 | 1333.23 |   | 7559 | 2400 |
| CR-10037 |   | Sugar Creek Line Freight LLC | Single-Member LLC | SSN | t\_891640faf5eb | OH | 2016-04-14 11:01 | ACTIVE | 2016-04-14 11:01 | 0 |   | 6815 | 0855 |
| CR-10038 |   | Shady Hill Trucking LLC | LLC | EIN | t\_3cd5b8503240 | KY | 2016-04-15 16:08 | ACTIVE | 2016-04-15 16:08 | 0 | F-0118 |   |   |
| CR-10039 |   | Salt Lick Point Carriers Inc | Corporation | EIN | t\_cd12477ea26e | IL | 2016-04-16 10:14 | INACTIVE | 2020-07-06 19:54 | 9678.28 | F-0112 |   |   |
| CR-10040 |   | Flint Bend Transfer | Sole Proprietor | SSN | t\_5245fae088a5 | FL | 2016-04-17 14:17 | ACTIVE | 2016-04-17 14:17 | 16667.8 | F-0122 |   |   |
| CR-10041 |   | River Valley Express | Sole Proprietor | SSN | t\_1c4fe1d56ac1 | TN | 2016-04-20 10:00 | INACTIVE | 2023-04-09 09:05 | 33859.6 |   | 0310 | 1627 |
| CR-10042 |   | Harvest Road Flatbed Inc | Corporation | EIN | t\_a9cfbddbd35e | GA | 2016-04-20 15:50 | INACTIVE | 2024-10-12 10:58 | 69363.7 |   | 4277 | 3956 |
| CR-10043 |   | Paint Lick Crossing Hotshot | Sole Proprietor | SSN | t\_54f7a88b8755 | OH | 2016-04-21 08:56 | INACTIVE | 2026-06-01 10:17 | 8369.89 |   | 1100 | 5179 |
| CR-10044 |   | Willow Field Logistics LLC | Single-Member LLC | SSN | t\_1e5b654e4922 | IL | 2016-04-21 11:03 | ACTIVE | 2016-04-21 11:03 | 10026 | F-0126 |   |   |
| CR-10045 |   | Sugar Creek Field Logistics Inc | Corporation | EIN | t\_9971e3f299fc | IN | 2016-04-21 12:43 | ACTIVE | 2016-04-21 12:43 | 6117.57 |   | 4718 | 1041 |
| CR-10046 |   | Harvest Fork Transport LLC | LLC | EIN | t\_0c9a43ef9683 | KY | 2016-04-22 12:42 | INACTIVE | 2024-10-20 22:36 | 0 |   | 8757 | 3116 |
| CR-10047 |   | Stone Bluff Express Inc | Corporation | EIN | t\_d2328f04b5f5 | OH | 2016-04-24 09:35 | ACTIVE | 2016-04-24 09:35 | 8730.76 | F-0121 |   |   |
| CR-10048 |   | Silver Field Hauling LLC | LLC | EIN | t\_2ab78b8af8f8 | WV | 2016-04-24 14:08 | ACTIVE | 2016-04-24 14:08 | 2968.83 |   | 8178 | 1249 |
| CR-10049 |   | Iron Bend Flatbed LLC | Single-Member LLC | EIN | t\_6056854ec95a | WV | 2016-04-25 08:07 | ACTIVE | 2016-04-25 08:07 | 76009.7 |   | 2292 | 0821 |
| CR-10050 |   | Sugar Creek Bluff Hotshot Inc | Corporation | EIN | t\_59abf54b533f | WV | 2016-04-25 11:09 | INACTIVE | 2020-05-20 04:12 | 18247.8 | F-0118 |   |   |
| CR-10051 |   | Hickory Station Hotshot LLC | Single-Member LLC | SSN | t\_16c1adecd9ce | KY | 2016-04-26 09:46 | INACTIVE | 2024-10-08 09:02 | 35229.3 | F-0116 |   |   |
| CR-10052 |   | Briar Crossing Hauling Inc | Corporation | EIN | t\_358245549c46 | OH | 2016-04-26 16:00 | INACTIVE | 2020-10-16 07:45 | 1113.4 |   | 0645 | 3429 |
| CR-10053 |   | Eagle Point Carriers Inc | Corporation | EIN | t\_a60a8c4cf141 | TX | 2016-04-27 09:54 | DNU | 2024-03-06 05:03 | 0 |   | 3283 | 8881 |
| CR-10054 |   | Iron Road Express LLC | LLC | EIN | t\_8e0d3c038244 | IL | 2016-04-30 16:26 | ACTIVE | 2016-04-30 16:26 | 40502.6 |   | 5327 | 2858 |
| CR-10055 |   | Willow Branch Transport LLC | Single-Member LLC | EIN | t\_c7143c54c40c | AL | 2016-05-03 12:03 | ACTIVE | 2016-05-03 12:03 | 8564.79 |   | 4583 | 4109 |
| CR-10056 |   | Kettle Hill Flatbed | Sole Proprietor | SSN | t\_0399f2c46f38 | KY | 2016-05-03 16:16 | ACTIVE | 2016-05-03 16:16 | 23450.5 |   | 9812 | 4666 |
| CR-10057 |   | Pioneer Hollow Hotshot Inc | Corporation | EIN | t\_8db76072adfe | WV | 2016-05-05 14:10 | INACTIVE | 2025-08-02 02:11 | 2695.89 |   | 5396 | 0455 |
| CR-10058 |   | Prairie Creek Carriers LLC | Single-Member LLC | EIN | t\_adfe2769d0f6 | KY | 2016-05-06 08:15 | ACTIVE | 2016-05-06 08:15 | 72132.2 | F-0128 |   |   |
| CR-10059 |   | Stillwater Run Cartage LLC | LLC | EIN | t\_7249125ba5dc | OH | 2016-05-06 15:47 | ACTIVE | 2016-05-06 15:47 | 133134 |   | 1664 | 4843 |

… (9,155 more rows in the original file)

**Sheet: factors**

| factor\_id | factor\_name | remit\_rtg4 | remit\_acct4 |
|---|---|---|---|
| F-0101 | Capstone Factoring | 7661 | 5347 |
| F-0102 | Westfork Funding | 5048 | 2941 |
| F-0103 | Keystone Funding | 3187 | 1677 |
| F-0104 | Keystone Freight Capital | 8199 | 5628 |
| F-0105 | Westfork Receivables | 2754 | 6633 |
| F-0106 | Crestline Receivables | 9570 | 8290 |
| F-0107 | Anchor Commercial Finance | 1609 | 1576 |
| F-0108 | Overland Commercial Finance | 1323 | 3928 |
| F-0109 | Anchor Freight Capital | 3312 | 5164 |
| F-0110 | Meridian Receivables | 7367 | 4555 |
| F-0111 | Tri-Rivers Factoring | 1754 | 6367 |
| F-0112 | Beacon Commercial Finance | 7373 | 7326 |
| F-0113 | Gateway Receivables | 4920 | 9806 |
| F-0114 | Bluegrass Freight Capital | 1664 | 1986 |
| F-0115 | Gateway Factoring | 8871 | 4606 |
| F-0116 | Millrace Commercial Finance | 7879 | 1696 |
| F-0117 | Overland Factoring | 6837 | 6414 |
| F-0118 | Tri-Rivers Freight Capital | 7792 | 0905 |
| F-0119 | Keystone Factoring | 8824 | 6348 |
| F-0120 | Summit Commercial Finance | 1352 | 9176 |
| F-0121 | Bluegrass Receivables | 0793 | 5591 |
| F-0122 | Fairlane Factoring | 8478 | 2827 |
| F-0123 | Millrace Funding | 8684 | 6216 |
| F-0124 | Meridian Factoring | 4458 | 5379 |
| F-0125 | Fairlane Freight Capital | 2137 | 7631 |
| F-0126 | Capstone Funding | 8434 | 1859 |
| F-0127 | Westfork Freight Capital | 0116 | 1645 |
| F-0128 | Keystone Receivables | 0828 | 2666 |
| F-0129 | Crestline Receivables | 9413 | 4104 |
| F-0130 | Meridian Receivables | 1233 | 2815 |
| F-0131 | Gateway Freight Capital | 0122 | 1348 |
| F-0132 | Fairlane Receivables | 8743 | 6796 |
| F-0133 | Overland Funding | 6434 | 3632 |
| F-0134 | Gateway Funding | 3229 | 7166 |

## carrier\_pay\_calls\_2026-10-14.eml

[Open the file](inputs/carrier_pay_calls_2026-10-14.eml) · email, 1 KB

```
From: Ravi Garza <rg1178@tallstacklogistics.com>
To: Adaeze Carpenter <ac2205@tallstacklogistics.com>, Billy Turner <bt7034@tallstacklogistics.com>
Date: Wed, 14 Oct 2026 11:08:52 -0400
Subject: Carriers calling about pay

Adaeze, Billy,

Here is what we have from the phones since Monday. All four say they did not get
money we show as sent.

  CR-12730  Prairie Branch Flatbed Inc   10/9 and 10/13
  CR-13519  Paint Lick Gap Hotshot   10/9
  CR-11100  Quarry Hill Trucking LLC   10/9. Says he never asked us to change banks.
                        We put his old account back on Tuesday morning.
  CR-18019  Juniper Run Hotshot Inc   10/9

I have not touched the first two. The change history shows a request and an
approval on both, so I would like to know what happened before we undo anything.

We still owe these people for the loads either way, so I need the list of what
went where. Payments and the bank's return file are on the share, both as of
this week. Friday's run builds Thursday at 6 like always.

Ravi

Ravi Garza
Manager, Carrier Payables | Tallstack Logistics
```

## carriergate\_activity\_0921-1015.csv

[Open the file](inputs/carriergate_activity_0921-1015.csv) · CSV table, 550 KB

| seq | ts | user\_id | auth | session\_or\_token | src\_ip | event | object | detail | http\_status | rows | bytes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 50310022 | 2026-09-21 01:05:45 | svc-edi | PAT | pat\_edi01 | 10.20.9.15 | API GET /v2/payments |   | updated\_since=2026-09-20&amp;page=1 | 200 | 250 | 46521 |
| 50310023 | 2026-09-21 01:12:34 | svc-edi | PAT | pat\_edi01 | 10.20.9.15 | API GET /v2/payments |   | updated\_since=2026-09-20&amp;page=2 | 200 | 250 | 23848 |
| 50310024 | 2026-09-21 01:19:24 | svc-edi | PAT | pat\_edi01 | 10.20.9.15 | API GET /v2/payments |   | updated\_since=2026-09-20&amp;page=3 | 200 | 45 | 64871 |
| 50310025 | 2026-09-21 07:30:08 | dr2093 | PAT | pat\_2b90aa | 192.0.2.10 | API GET /v2/payments |   | status=BUILT&amp;page=1 | 200 | 115 | 29869 |
| 50310026 | 2026-09-21 08:39:41 | bm0926 | SSO | s-85d477bb | 10.20.4.12 | LOGIN |   | uti=OXuGtRWiOmCSTLajRnYS; role=ADM | 200 |   |   |
| 50310027 | 2026-09-21 08:41:19 | ds8117 | SSO | s-06916b1b | 10.20.4.12 | LOGIN |   | uti=EcHPpcsI64xKuv3YRsTW; role=CSC | 200 |   |   |
| 50310028 | 2026-09-21 08:41:39 | oc6640 | SSO | s-8e5416c4 | 10.20.4.11 | LOGIN |   | uti=uhGh6LRMXDpUY2v4Ka9S; role=CPS | 200 |   |   |
| 50310029 | 2026-09-21 08:43:49 | cr3867 | SSO | s-da266348 | 10.20.4.12 | LOGIN |   | uti=h9iIKn88nOlZWHbA2Vpq; role=CPM | 200 |   |   |
| 50310030 | 2026-09-21 08:44:18 | cr3867 | SSO | s-da266348 | 10.20.4.12 | VIEW\_PAYMENTS | CR-15457 |   | 200 | 1 | 5660 |
| 50310031 | 2026-09-21 08:46:01 | lm3951 | SSO | s-79d1b6ee | 10.20.4.12 | LOGIN |   | uti=iRJVlKph0UqudQfHTGEQ; role=CSC | 200 |   |   |
| 50310032 | 2026-09-21 08:46:25 | wh2288 | SSO | s-d86bf0c4 | 10.20.4.11 | LOGIN |   | uti=Dd1h2FhMm1XnYBCq3Win; role=CSC | 200 |   |   |
| 50310033 | 2026-09-21 08:47:16 | dr2093 | SSO | s-7e0490e9 | 10.20.4.11 | LOGIN |   | uti=g1vL3nGB6KVMxc6Bth1N; role=CPS | 200 |   |   |
| 50310034 | 2026-09-21 08:47:18 | vt5538 | SSO | s-8f7c7427 | 10.20.4.12 | LOGIN |   | uti=D9CnVKsKNV8VNiXGM3uO; role=CPS | 200 |   |   |
| 50310035 | 2026-09-21 08:48:08 | ad4471 | SSO | s-4cbe9311 | 10.20.4.11 | LOGIN |   | uti=hWXI7KgZKvRIs67cxkrN; role=CSC | 200 |   |   |
| 50310036 | 2026-09-21 08:50:09 | ja1573 | SSO | s-d33eb66e | 10.20.4.11 | LOGIN |   | uti=L1wIQHogz6ZSH5ZU7V74; role=CPS | 200 |   |   |
| 50310037 | 2026-09-21 08:50:42 | mk2716 | SSO | s-8049a1ed | 10.20.4.12 | LOGIN |   | uti=RUcblW9C27Z4jAS4Pyzw; role=CPS | 200 |   |   |
| 50310038 | 2026-09-21 08:50:54 | ds8117 | SSO | s-06916b1b | 10.20.4.12 | VIEW\_REMIT | CR-10351 |   | 200 | 1 | 1029 |
| 50310039 | 2026-09-21 08:53:01 | mk2716 | SSO | s-8049a1ed | 10.20.4.12 | SEARCH |   | q=app | 200 | 26 | 3861 |
| 50310040 | 2026-09-21 08:54:09 | lm3951 | SSO | s-79d1b6ee | 10.20.4.12 | REMIT\_REQUEST | RC-60212 | carrier=CR-13855 | 200 | 1 | 491 |
| 50310041 | 2026-09-21 09:01:28 | lm3951 | SSO | s-79d1b6ee | 10.20.4.12 | VIEW\_CARRIER | CR-17124 |   | 200 | 1 | 7275 |
| 50310042 | 2026-09-21 09:02:19 | wh2288 | SSO | s-d86bf0c4 | 10.20.4.11 | EDIT\_CARRIER | CR-11059 |   | 200 | 1 | 1350 |
| 50310043 | 2026-09-21 09:03:27 | dr2093 | SSO | s-7e0490e9 | 10.20.4.11 | VIEW\_CARRIER | CR-17579 |   | 200 | 1 | 7288 |
| 50310044 | 2026-09-21 09:05:59 | dr2093 | SSO | s-7e0490e9 | 10.20.4.11 | SEARCH |   | q=zip | 200 | 32 | 1713 |
| 50310045 | 2026-09-21 09:06:38 | lm3951 | SSO | s-79d1b6ee | 10.20.4.12 | SEARCH |   | q=mc | 200 | 24 | 2090 |
| 50310046 | 2026-09-21 09:06:52 | bm0926 | SSO | s-85d477bb | 10.20.4.12 | VIEW\_CARRIER | CR-11058 |   | 200 | 1 | 3837 |
| 50310047 | 2026-09-21 09:07:07 | lm3951 | SSO | s-79d1b6ee | 10.20.4.12 | SEARCH |   | q=dba | 200 | 25 | 7460 |
| 50310048 | 2026-09-21 09:07:31 | ja1573 | SSO | s-d33eb66e | 10.20.4.11 | VIEW\_REMIT | CR-14060 |   | 200 | 1 | 2540 |
| 50310049 | 2026-09-21 09:08:18 | mk2716 | SSO | s-8049a1ed | 10.20.4.12 | VIEW\_CARRIER | CR-13046 |   | 200 | 1 | 8251 |
| 50310050 | 2026-09-21 09:10:45 | oc6640 | SSO | s-8e5416c4 | 10.20.4.11 | VIEW\_PAYMENTS | CR-12848 |   | 200 | 1 | 6352 |
| 50310051 | 2026-09-21 09:11:13 | oc6640 | SSO | s-8e5416c4 | 10.20.4.11 | VIEW\_REMIT | CR-15400 |   | 200 | 1 | 1552 |
| 50310052 | 2026-09-21 09:13:21 | lm3951 | SSO | s-79d1b6ee | 10.20.4.12 | VIEW\_PAYMENTS | CR-13179 |   | 200 | 1 | 8149 |
| 50310053 | 2026-09-21 09:14:46 | ds8117 | SSO | s-06916b1b | 10.20.4.12 | SEARCH |   | q=mc | 200 | 17 | 5390 |
| 50310054 | 2026-09-21 09:16:25 | vt5538 | SSO | s-8f7c7427 | 10.20.4.12 | EDIT\_CARRIER | CR-10851 |   | 200 | 1 | 7137 |
| 50310055 | 2026-09-21 09:16:45 | ad4471 | SSO | s-4cbe9311 | 10.20.4.11 | SEARCH |   | q=zip | 200 | 27 | 8792 |
| 50310056 | 2026-09-21 09:18:32 | lm3951 | SSO | s-79d1b6ee | 10.20.4.12 | SEARCH |   | q=mc | 200 | 13 | 7534 |
| 50310057 | 2026-09-21 09:18:53 | wh2288 | SSO | s-d86bf0c4 | 10.20.4.11 | VIEW\_CARRIER | CR-18447 |   | 200 | 1 | 4832 |
| 50310058 | 2026-09-21 09:19:02 | mk2716 | SSO | s-8049a1ed | 10.20.4.12 | EDIT\_CARRIER | CR-17532 |   | 200 | 1 | 1179 |
| 50310059 | 2026-09-21 09:19:25 | dr2093 | SSO | s-7e0490e9 | 10.20.4.11 | VIEW\_CARRIER | CR-14777 |   | 200 | 1 | 2099 |
| 50310060 | 2026-09-21 09:22:45 | ad4471 | SSO | s-4cbe9311 | 10.20.4.11 | SEARCH |   | q=mc | 200 | 7 | 8557 |
| 50310061 | 2026-09-21 09:22:59 | ad4471 | SSO | s-4cbe9311 | 10.20.4.11 | VIEW\_CARRIER | CR-15318 |   | 200 | 1 | 2816 |
| 50310062 | 2026-09-21 09:24:19 | bm0926 | SSO | s-85d477bb | 10.20.4.12 | SEARCH |   | q=zip | 200 | 1 | 5844 |
| 50310063 | 2026-09-21 09:25:27 | ds8117 | SSO | s-06916b1b | 10.20.4.12 | SEARCH |   | q=dba | 200 | 30 | 8469 |
| 50310064 | 2026-09-21 09:26:35 | mk2716 | SSO | s-8049a1ed | 10.20.4.12 | VIEW\_CARRIER | CR-18438 |   | 200 | 1 | 3286 |
| 50310065 | 2026-09-21 09:26:49 | vt5538 | SSO | s-8f7c7427 | 10.20.4.12 | VIEW\_REMIT | CR-10663 |   | 200 | 1 | 5256 |
| 50310066 | 2026-09-21 09:29:56 | wh2288 | SSO | s-d86bf0c4 | 10.20.4.11 | REMIT\_REQUEST | RC-60213 | carrier=CR-12511 | 200 | 1 | 411 |
| 50310067 | 2026-09-21 09:32:31 | wh2288 | SSO | s-d86bf0c4 | 10.20.4.11 | VIEW\_REMIT | CR-19050 |   | 200 | 1 | 6744 |
| 50310068 | 2026-09-21 09:32:55 | bm0926 | SSO | s-85d477bb | 10.20.4.12 | VIEW\_CARRIER | CR-12463 |   | 200 | 1 | 8518 |
| 50310069 | 2026-09-21 09:35:22 | dr2093 | SSO | s-7e0490e9 | 10.20.4.11 | SEARCH |   | q=mc | 200 | 13 | 4200 |
| 50310070 | 2026-09-21 09:35:28 | oc6640 | SSO | s-8e5416c4 | 10.20.4.11 | VIEW\_CARRIER | CR-14653 |   | 200 | 1 | 3748 |
| 50310071 | 2026-09-21 09:35:42 | mk2716 | SSO | s-8049a1ed | 10.20.4.12 | EDIT\_CARRIER | CR-10545 |   | 200 | 1 | 5252 |
| 50310072 | 2026-09-21 09:37:24 | vt5538 | SSO | s-8f7c7427 | 10.20.4.12 | VIEW\_PAYMENTS | CR-12851 |   | 200 | 1 | 3814 |
| 50310073 | 2026-09-21 09:38:39 | mk2716 | SSO | s-8049a1ed | 10.20.4.12 | SEARCH |   | q=dba | 200 | 34 | 3654 |
| 50310074 | 2026-09-21 09:38:51 | bm0926 | SSO | s-85d477bb | 10.20.4.12 | VIEW\_CARRIER | CR-16085 |   | 200 | 1 | 6409 |
| 50310075 | 2026-09-21 09:39:07 | ds8117 | SSO | s-06916b1b | 10.20.4.12 | VIEW\_CARRIER | CR-18081 |   | 200 | 1 | 1548 |
| 50310076 | 2026-09-21 09:39:11 | wh2288 | SSO | s-d86bf0c4 | 10.20.4.11 | VIEW\_CARRIER | CR-14830 |   | 200 | 1 | 6014 |
| 50310077 | 2026-09-21 09:40:37 | ad4471 | SSO | s-4cbe9311 | 10.20.4.11 | VIEW\_CARRIER | CR-15179 |   | 200 | 1 | 7371 |
| 50310078 | 2026-09-21 09:42:20 | dr2093 | SSO | s-7e0490e9 | 10.20.4.11 | VIEW\_CARRIER | CR-10484 |   | 200 | 1 | 1112 |
| 50310079 | 2026-09-21 09:43:08 | ad4471 | SSO | s-4cbe9311 | 10.20.4.11 | EDIT\_CARRIER | CR-15834 |   | 200 | 1 | 6662 |
| 50310080 | 2026-09-21 09:44:30 | cr3867 | SSO | s-da266348 | 10.20.4.12 | VIEW\_CARRIER | CR-11895 |   | 200 | 1 | 795 |

… (5,763 more rows in the original file)

## carriergate\_admin\_guide\_r7.4\_extract.pdf

[Open the file](inputs/carriergate_admin_guide_r7.4_extract.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
CarrierGate Administrator Guide r7.4 (extract)  |  Tallstack Logistics - Internal
Page 1
CarrierGate Administrator Guide
Release 7.4. Extract of sections 3, 5, 6, 7 and 9. Owner: Carrier Systems (Bryan Mendoza). Last revised 08/11/2026.
3. Sign-in, roles and tokens
3.1 Sign-in. Staff reach CarrierGate in a browser through the company application proxy and sign in with their Tallstack
account. CarrierGate opens its own session (s-xxxxxxxx) on each sign-in. A session ends on sign-out or after 4 hours
without activity.
3.2 Roles. What a user can see depends on role. The same limits apply on screen, in exports and through the API.
Role
Used by
Taxpayer ID
Remit bank account
Remit changes
CSC
Carrier setup coordinators
Last 4 only
Full
Request, approve
CPS
Carrier payables specialists
Full
Full
Request, approve
CPM
Carrier payables managers
Full
Full
Request, approve
ADM
Carrier Systems
Full
Full
None
3.3 Personal access tokens. A user may create tokens under Profile > Tokens for spreadsheets and scripts. A token
acts with the role its owner holds. It is valid for up to 365 days. The owner or an ADM user can revoke it on the same
page.
5. Exports
5.1 Life of an export. A user requests an export (EXPORT_REQUEST). The job runs in the background, and the file
becomes available when it finishes (EXPORT_READY). The requester then downloads it (EXPORT_DOWNLOAD). Files
nobody retrieves are deleted after 24 hours (EXPORT_PURGE). An export file can also be fetched through the API while
it exists.
5.2 Templates. Contents are fixed when the job is requested.
Template
Rows
Columns
CARRIER_PROFILE
One per carrier that meets the filter. With
status:ACTIVE, carriers active at the time of the
request.
Carrier ID, names, contacts, address, MC/DOT
numbers, taxpayer ID (per role), remit bank name,
routing and account number, factor
1099_PREP
One per carrier that meets the filter, any status,
entity type other than Corporation, with 2025
payments of $600 or more.
Carrier ID, legal name, address, taxpayer ID (per role),
taxpayer ID type, 2025 payment total. No bank data.
INSURANCE
One per certificate on file
Carrier ID, insurer, policy, expiry
6. API
6.1 Carrier list. GET /v2/carriers returns carriers in ascending carrier ID order, in every status unless status is
given. per_page is at most 250. page starts at 1. A page past the end returns no rows. The base record has carrier ID,
names, address and contacts. include=tax adds taxpayer ID and type, and include=remit adds remit bank name,
routing and account number. Factored carriers return the factor's bank details.
6.2 Limits. The gateway applies rate and time limits per token. A call that ends in a 4xx or 5xx status returns an error
body only.
6.3 Remit changes. POST /v2/remit-changes opens a change request in the same queue as the screen.
7. Remit changes and carrier pay
7.1 Two-person rule. A remit change takes effect when a second user approves it. CarrierGate rejects an approval from
the user who made the request. The requester records the callback to the carrier in the note field.

--- page 2 of 2 ---
CarrierGate Administrator Guide r7.4 (extract)  |  Tallstack Logistics - Internal
Page 2
7.2 Factors. Where a carrier has assigned its receivables, its record carries a factor ID and its payments go to the bank
account on the factor record. The carrier's own remit fields are blank.
7.3 Carrier pay runs. Runs go out Monday, Wednesday and Friday, or the next banking day after a holiday. The batch is
built at 06:00 on the business day before the effective date, using the bank details on file at that moment. The file goes to
the bank at 10:00 on the effective date as same-day ACH. A batch that has not been sent can be edited or pulled by a
CPM user.
9. Activity log
9.1 Fields.
Field
Meaning
ts
Server clock, US Eastern. No offset is written.
auth
SSO for a browser session, PAT for a token
session_or_token
CarrierGate session ID, or token ID
src_ip
Address that delivered the request to CarrierGate. For browser sessions this is the application proxy connector.
The API gateway takes calls directly.
detail
Depends on the event. On LOGIN it holds uti, the token identifier received from Entra ID, and the user's role.
rows, bytes
Records and bytes returned. On EXPORT_READY, the size of the finished file in rows.
9.2 Retention. 180 days online.
```

## entra\_signins\_carrierops\_0921-1015.csv

[Open the file](inputs/entra_signins_carrierops_0921-1015.csv) · CSV table, 778 KB

| Date (UTC) | User | Application | Sign-in type | Session ID | Unique token identifier | IP address | Location | ISP | Client app | Browser | Operating System | Device ID | Compliant | Multifactor authentication result | Sign-in error code |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-09-21T10:01:14Z | ik5074@tallstacklogistics.com | Azure Active Directory PowerShell | interactive | bcac4ee0-9fd6-4331-bcd6-5a4807277d0e | cSv4OZu1l74iOugHk5dP | 192.0.2.198 | Sofia, Bulgaria | Unknown | Mobile Apps and Desktop clients | Python Requests 2.31 | Linux |   | False |   | 50126 |
| 2026-09-21T11:22:05Z | ad4471@tallstacklogistics.com | Microsoft Teams | nonInteractive | bc2c2428-2cdf-445b-83d1-d5eb1a53b48b | r4k3jQGpKSZ3jMMD2xZ6 | 198.51.100.94 | Cincinnati, Ohio | altafiber | Mobile Apps and Desktop clients | Edge 141.0 | Windows 11 | 6dc4dd6d-376d-4b97-b960-83d85b6cc675 | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T11:31:25Z | bm0926@tallstacklogistics.com | Microsoft Teams | nonInteractive | 446b1165-d811-4718-9e2e-a0437f9b376c | y3RcG1PWIZTb4PS4oJym | 192.0.2.10 | Cincinnati, Ohio | Tallstack Logistics | Mobile Apps and Desktop clients | Chrome 141.0 | Windows 11 | f33bfef1-ce60-46c6-a07c-4cd585bebdd1 | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T11:32:42Z | oc6640@tallstacklogistics.com | Office 365 SharePoint Online | nonInteractive | c1fa61e2-b4e5-4186-b196-0560b54e62ba | XMS8nUo4S8bsbyQltZoN | 203.0.113.169 | Milford, Ohio | Charter Communications | Browser | Edge 141.0 | Windows 11 | 31630171-e3a5-40fd-a21e-caf49879205c | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T11:41:31Z | rp3305@tallstacklogistics.com | Office 365 Exchange Online | nonInteractive | 825ff28d-d5c6-4963-9f3b-32f3ecdf1990 | SSNkwZEbDz5K8hcZjLqh | 198.51.100.246 | Florence, Kentucky | Charter Communications | Browser | Edge 141.0 | Windows 11 | ab1a4484-4dcb-4adf-82cb-e2c5160aca67 | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T11:42:37Z | ik5074@tallstacklogistics.com | Microsoft Teams | nonInteractive | cf964f52-591c-47c8-a471-540e22e522f9 | 76iV30U2VNNPPu7YqFDN | 192.0.2.10 | Cincinnati, Ohio | Tallstack Logistics | Mobile Apps and Desktop clients | Edge 141.0 | Windows 11 | af8d1bbc-16e3-446f-9003-ac40bf3f15d8 | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T11:42:56Z | ja1573@tallstacklogistics.com | Office 365 Exchange Online | nonInteractive | 8b8d8777-00f5-4c39-a2d2-d6aee5494324 | mROheL8y2SLgKsNhJsao | 198.51.100.105 | Lawrenceburg, Indiana | Comcast Cable | Browser | Edge 141.0 | Windows 11 | bc06377b-db27-497d-833c-eab659de6b0b | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T11:43:49Z | vt5538@tallstacklogistics.com | Microsoft Teams | nonInteractive | 57bdd2f3-7efc-4ac1-86bc-8c7479cfe54f | P9Vl9b2hQpSv72otNjCN | 203.0.113.61 | Lawrenceburg, Indiana | Comcast Cable | Browser | Edge 141.0 | Windows 11 | ab0e49e8-d8b0-4213-89da-4c0c57305759 | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T11:44:47Z | ej2364@tallstacklogistics.com | Office 365 Exchange Online | nonInteractive | b62c78e2-f774-499c-87dd-6068037354e8 | FfnzS5LTAmEX6LJWUVNC | 192.0.2.10 | Cincinnati, Ohio | Tallstack Logistics | Browser | Chrome 141.0 | Windows 11 | 570cb797-afd1-4617-a040-a70643b8c796 | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T11:45:52Z | gw1490@tallstacklogistics.com | OfficeHome | interactive | 78382230-6bf8-4b2f-a727-8d389877aacb | Xv4xmHLWCmluqlD5OvL3 | 192.0.2.10 | Cincinnati, Ohio | Tallstack Logistics | Browser | Edge 141.0 | Windows 11 | e39e54c6-bb6b-4a09-8187-8da68b95aa8e | True |   | 50126 |
| 2026-09-21T11:46:32Z | gw1490@tallstacklogistics.com | Microsoft Teams | nonInteractive | 78382230-6bf8-4b2f-a727-8d389877aacb | Wu8wNDx18Wwn6c97PxEv | 192.0.2.10 | Cincinnati, Ohio | Tallstack Logistics | Mobile Apps and Desktop clients | Edge 141.0 | Windows 11 | e39e54c6-bb6b-4a09-8187-8da68b95aa8e | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T11:46:55Z | ux3042@tallstacklogistics.com | Microsoft Teams | nonInteractive | 339962a8-978b-4de2-9c8b-49834357534e | s2g1Wkim3E9UddeRyk6S | 192.0.2.10 | Cincinnati, Ohio | Tallstack Logistics | Browser | Edge 141.0 | Windows 11 | 2824e6ea-5d08-42be-ad1b-6c4c69ac5169 | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T11:47:04Z | tb3384@tallstacklogistics.com | Office 365 SharePoint Online | nonInteractive | a51603e8-5db7-427a-8b41-76ff95b36ced | 263SOiPxz3Sr14Hzvsqs | 192.0.2.10 | Cincinnati, Ohio | Tallstack Logistics | Mobile Apps and Desktop clients | Edge 141.0 | Windows 11 | 9e02162a-6889-499c-b950-15f6693ccbdb | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T11:49:41Z | mo1935@tallstacklogistics.com | Microsoft Teams | nonInteractive | 1d1feee4-f188-473e-9a0c-46b665bca15d | yyBfvkCcGKFYlX1krIZx | 198.51.100.160 | Batavia, Ohio | altafiber | Browser | Edge 141.0 | Windows 11 | 07bc1e4b-bfc9-4fad-ba46-23541b675dbc | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T11:52:07Z | eh7042@tallstacklogistics.com | Microsoft Teams | nonInteractive | abab1051-eb06-4495-b268-0615b9f3bf14 | AX6VxDta1vVByHq2HIyv | 203.0.113.227 | Cincinnati, Ohio | altafiber | Browser | Edge 141.0 | Windows 11 | e2041808-b8eb-4cf9-bf6b-6324a7ca86b3 | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T11:55:57Z | ln1668@tallstacklogistics.com | Microsoft Teams | nonInteractive | 047949f5-67cf-4f28-aa7e-49184b2f4d9d | Vrzt64uwjZAvqnEqybzq | 192.0.2.10 | Cincinnati, Ohio | Tallstack Logistics | Mobile Apps and Desktop clients | Chrome 141.0 | Windows 11 | 158b924b-85d2-4119-8eb9-26fb1cbfa66f | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T11:57:08Z | qm9157@tallstacklogistics.com | Office 365 Exchange Online | nonInteractive | 9f624e48-d976-4783-ba64-108f5bbc84a2 | LleH1hbv2EqSTbdOOkUK | 203.0.113.120 | Hamilton, Ohio | Charter Communications | Browser | Edge 141.0 | Windows 11 | cdbab90d-29a9-4fcf-85de-159db893bc4b | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T11:57:24Z | hb6215@tallstacklogistics.com | OfficeHome | nonInteractive | c0026a43-efe0-4383-8e2f-1a293e1be15f | ZEbHguWJrS4EBbTJA7Rj | 203.0.113.236 | Batavia, Ohio | altafiber | Mobile Apps and Desktop clients | Edge 141.0 | Windows 11 | 0d8c9b3a-1807-4026-a027-4b48997b5111 | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T11:57:48Z | nf4406@tallstacklogistics.com | OfficeHome | nonInteractive | b7ec8747-74bb-46d1-998a-c69b3638047d | ZZRkPPIogHtHZrYHI1Lr | 192.0.2.10 | Cincinnati, Ohio | Tallstack Logistics | Browser | Chrome 141.0 | Windows 11 | 53d40be9-deb6-4b3c-bac4-f97ee226b373 | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T11:58:03Z | gk3278@tallstacklogistics.com | OfficeHome | nonInteractive | 9150ba4a-19e5-422a-96b4-375bf1c16924 | yvbBBKNPjsxpDXI9GusF | 192.0.2.10 | Cincinnati, Ohio | Tallstack Logistics | Browser | Edge 141.0 | Windows 11 | 63614a3a-7d5b-48b3-8099-bcd668732d4a | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T12:02:08Z | as6091@tallstacklogistics.com | Microsoft Teams | nonInteractive | e1cb276c-7f8d-4e81-9613-cff2a9bbc4fe | rge3LttN9MetOIRXCNCC | 203.0.113.15 | Batavia, Ohio | altafiber | Browser | Edge 141.0 | Windows 11 | 647fd1ba-c1eb-4905-9cea-33a6d71c9d5e | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T12:05:41Z | wc7720@tallstacklogistics.com | Microsoft Teams | nonInteractive | ae33b4c5-12bf-4a3f-86e5-4b7794beffb4 | GRj1r2a3E3QkhsN2eoKe | 192.0.2.10 | Cincinnati, Ohio | Tallstack Logistics | Mobile Apps and Desktop clients | Edge 141.0 | Windows 11 | c4ac0cab-3593-45e1-a232-8495a48680c5 | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T12:06:41Z | fa7386@tallstacklogistics.com | Office 365 Exchange Online | nonInteractive | 129c7529-8973-423a-b5fc-14d124748b02 | KDtUGiwNFPQ9birGp720 | 192.0.2.10 | Cincinnati, Ohio | Tallstack Logistics | Browser | Edge 141.0 | Windows 11 | 4ef6b2c5-e6a6-41d2-836b-9d61d7c0f8a6 | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T12:08:37Z | dr2093@tallstacklogistics.com | OfficeHome | nonInteractive | 071b9d74-f184-47b6-ba5c-e92b6a8f0cc8 | ScJ8fZQOSzit4OFaKYC3 | 198.51.100.113 | Florence, Kentucky | Charter Communications | Mobile Apps and Desktop clients | Chrome 141.0 | Windows 11 | 76a2ef26-4b44-42c7-bfea-315d6a1348be | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T12:09:01Z | ty8549@tallstacklogistics.com | Office 365 SharePoint Online | nonInteractive | efbf3db2-6d3f-4c12-9376-855054925264 | NfXtEoRy1FRSlubeZCq1 | 192.0.2.10 | Cincinnati, Ohio | Tallstack Logistics | Mobile Apps and Desktop clients | Edge 141.0 | Windows 11 | e09cb6bf-7016-408d-a65a-f7621e271519 | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T12:13:44Z | pd4129@tallstacklogistics.com | Office 365 Exchange Online | nonInteractive | e20cadd1-58ed-418b-8bf8-03da484cc47d | 0GAOAU3E5cnO3J4h6eDY | 203.0.113.162 | Hamilton, Ohio | Charter Communications | Mobile Apps and Desktop clients | Edge 141.0 | Windows 11 | 510c1c44-3b05-4f5c-98e6-1f42c69b9384 | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T12:17:22Z | kp7719@tallstacklogistics.com | OfficeHome | nonInteractive | 9af65fdd-461c-4382-8507-1df9f62ae6e8 | qaxCpwZqRfzhq9HBgz4V | 203.0.113.143 | Cincinnati, Ohio | altafiber | Mobile Apps and Desktop clients | Edge 141.0 | Windows 11 | 3527a689-9c94-4c3e-bc13-0b3fa9cf81c3 | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T12:20:12Z | yn8803@tallstacklogistics.com | Microsoft Teams | nonInteractive | 2b4477b6-00bf-4d15-8b41-67626dd1b7ae | CJjU2haNesAHYzdASwLF | 198.51.100.188 | Cincinnati, Ohio | altafiber | Browser | Edge 141.0 | Windows 11 | bacaa0b8-3b95-463a-b558-08b0454f4add | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T12:20:58Z | hd5806@tallstacklogistics.com | Microsoft Teams | nonInteractive | 657cc4bf-7489-4e57-8fbb-d9d1fb4e3e6e | 5TI8iiknhCSemQURPF31 | 192.0.2.10 | Cincinnati, Ohio | Tallstack Logistics | Browser | Edge 141.0 | Windows 11 | 78383f46-1e3d-4458-8f3e-5eeded78c8c1 | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T12:22:45Z | sp9024@tallstacklogistics.com | Office 365 SharePoint Online | nonInteractive | dfa5cdb3-1396-4371-a9a7-deb4009abb9b | c9fI2OJorziK7EjpMyNW | 192.0.2.10 | Cincinnati, Ohio | Tallstack Logistics | Mobile Apps and Desktop clients | Edge 141.0 | Windows 11 | fbd372fa-d676-43b1-9046-350389902c15 | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T12:27:05Z | lm3951@tallstacklogistics.com | Microsoft Teams | nonInteractive | 01313f2b-177d-42d6-be82-52069b758027 | dyoTkpU90LZOrFqNcYiZ | 192.0.2.10 | Cincinnati, Ohio | Tallstack Logistics | Mobile Apps and Desktop clients | Edge 141.0 | Windows 11 | 66c3b9ba-bb2e-4b91-8856-d9a8668c1df2 | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T12:35:34Z | zo2951@tallstacklogistics.com | OfficeHome | nonInteractive | a1dd684a-ba11-47a7-b0c4-d9b8a283250f | MvTkgqirdoSYdsDahgSu | 203.0.113.106 | Batavia, Ohio | altafiber | Browser | Chrome 141.0 | Windows 11 | d63a59de-d037-4f9b-957e-4d9c313571e3 | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T12:38:27Z | ds8117@tallstacklogistics.com | Office 365 SharePoint Online | nonInteractive | af52e208-b4ec-45f3-b9af-606ee10a49c3 | JS8ZtbBaCa5aIV7OOL7a | 203.0.113.48 | Cincinnati, Ohio | altafiber | Browser | Chrome 141.0 | Windows 11 | 70417fbf-baf4-4951-a9fd-10d525b3d2e6 | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T12:39:40Z | bm0926@tallstacklogistics.com | CarrierGate | nonInteractive | 446b1165-d811-4718-9e2e-a0437f9b376c | OXuGtRWiOmCSTLajRnYS | 192.0.2.10 | Cincinnati, Ohio | Tallstack Logistics | Browser | Chrome 141.0 | Windows 11 | f33bfef1-ce60-46c6-a07c-4cd585bebdd1 | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T12:41:18Z | ds8117@tallstacklogistics.com | CarrierGate | nonInteractive | af52e208-b4ec-45f3-b9af-606ee10a49c3 | EcHPpcsI64xKuv3YRsTW | 203.0.113.48 | Cincinnati, Ohio | altafiber | Browser | Chrome 141.0 | Windows 11 | 70417fbf-baf4-4951-a9fd-10d525b3d2e6 | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T12:41:37Z | oc6640@tallstacklogistics.com | CarrierGate | nonInteractive | c1fa61e2-b4e5-4186-b196-0560b54e62ba | uhGh6LRMXDpUY2v4Ka9S | 203.0.113.169 | Milford, Ohio | Charter Communications | Browser | Edge 141.0 | Windows 11 | 31630171-e3a5-40fd-a21e-caf49879205c | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T12:43:48Z | cr3867@tallstacklogistics.com | CarrierGate | nonInteractive | d739afeb-f711-4ab3-8a68-b6ab7ac86533 | h9iIKn88nOlZWHbA2Vpq | 203.0.113.64 | Hamilton, Ohio | Charter Communications | Browser | Edge 141.0 | Windows 11 | acf2cf55-7d5b-424b-80a1-b76b9b8566ed | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T12:44:42Z | cr3867@tallstacklogistics.com | Microsoft Teams | nonInteractive | d739afeb-f711-4ab3-8a68-b6ab7ac86533 | AZWN78kxpmYjcjIxmd9D | 203.0.113.64 | Hamilton, Ohio | Charter Communications | Mobile Apps and Desktop clients | Edge 141.0 | Windows 11 | acf2cf55-7d5b-424b-80a1-b76b9b8566ed | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T12:46:00Z | lm3951@tallstacklogistics.com | CarrierGate | nonInteractive | 01313f2b-177d-42d6-be82-52069b758027 | iRJVlKph0UqudQfHTGEQ | 192.0.2.10 | Cincinnati, Ohio | Tallstack Logistics | Browser | Edge 141.0 | Windows 11 | 66c3b9ba-bb2e-4b91-8856-d9a8668c1df2 | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T12:46:13Z | wh2288@tallstacklogistics.com | OfficeHome | nonInteractive | 7728828e-ac31-4d25-a924-a3d6c8032f9c | w5l90r4ex8a55lkLfnMN | 198.51.100.200 | Dallas, Texas | Harrow VPN Services | Browser | Edge 141.0 | Windows 11 | eebe733e-3a40-4400-8839-ed75a003e881 | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T12:46:22Z | wh2288@tallstacklogistics.com | CarrierGate | nonInteractive | 7728828e-ac31-4d25-a924-a3d6c8032f9c | Dd1h2FhMm1XnYBCq3Win | 198.51.100.200 | Dallas, Texas | Harrow VPN Services | Browser | Edge 141.0 | Windows 11 | eebe733e-3a40-4400-8839-ed75a003e881 | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T12:47:15Z | dr2093@tallstacklogistics.com | CarrierGate | nonInteractive | 071b9d74-f184-47b6-ba5c-e92b6a8f0cc8 | g1vL3nGB6KVMxc6Bth1N | 198.51.100.113 | Florence, Kentucky | Charter Communications | Browser | Chrome 141.0 | Windows 11 | 76a2ef26-4b44-42c7-bfea-315d6a1348be | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T12:47:16Z | vt5538@tallstacklogistics.com | CarrierGate | nonInteractive | 57bdd2f3-7efc-4ac1-86bc-8c7479cfe54f | D9CnVKsKNV8VNiXGM3uO | 203.0.113.61 | Lawrenceburg, Indiana | Comcast Cable | Browser | Edge 141.0 | Windows 11 | ab0e49e8-d8b0-4213-89da-4c0c57305759 | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T12:47:34Z | mk2716@tallstacklogistics.com | Microsoft Teams | nonInteractive | c87b3de4-df30-4cf7-9bbf-49e187222104 | Bvqgxg7fvY4zzX7Vozrf | 192.0.2.10 | Cincinnati, Ohio | Tallstack Logistics | Browser | Chrome 141.0 | Windows 11 | 87564d48-a578-446e-85ef-b5d7f2e1e90b | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T12:47:54Z | jl6052@tallstacklogistics.com | Office 365 SharePoint Online | nonInteractive | 21ff4197-b8f9-430e-ac48-ffe170af94b2 | pVRM4BVaHjDSoqIZXoML | 192.0.2.10 | Cincinnati, Ohio | Tallstack Logistics | Browser | Chrome 141.0 | Windows 11 | 26d9c071-ae74-438f-8b22-9642501c3b93 | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T12:48:06Z | ad4471@tallstacklogistics.com | CarrierGate | nonInteractive | bc2c2428-2cdf-445b-83d1-d5eb1a53b48b | hWXI7KgZKvRIs67cxkrN | 198.51.100.94 | Cincinnati, Ohio | altafiber | Browser | Edge 141.0 | Windows 11 | 6dc4dd6d-376d-4b97-b960-83d85b6cc675 | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T12:50:06Z | ja1573@tallstacklogistics.com | CarrierGate | nonInteractive | 8b8d8777-00f5-4c39-a2d2-d6aee5494324 | L1wIQHogz6ZSH5ZU7V74 | 198.51.100.105 | Lawrenceburg, Indiana | Comcast Cable | Browser | Edge 141.0 | Windows 11 | bc06377b-db27-497d-833c-eab659de6b0b | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T12:50:39Z | mk2716@tallstacklogistics.com | CarrierGate | nonInteractive | c87b3de4-df30-4cf7-9bbf-49e187222104 | RUcblW9C27Z4jAS4Pyzw | 192.0.2.10 | Cincinnati, Ohio | Tallstack Logistics | Browser | Chrome 141.0 | Windows 11 | 87564d48-a578-446e-85ef-b5d7f2e1e90b | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T13:13:13Z | hd5806@tallstacklogistics.com | OfficeHome | nonInteractive | 657cc4bf-7489-4e57-8fbb-d9d1fb4e3e6e | sY9V05hC4z1xy6xQBLnR | 192.0.2.10 | Cincinnati, Ohio | Tallstack Logistics | Mobile Apps and Desktop clients | Edge 141.0 | Windows 11 | 78383f46-1e3d-4458-8f3e-5eeded78c8c1 | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T13:30:18Z | hd5806@tallstacklogistics.com | Office 365 Exchange Online | nonInteractive | 657cc4bf-7489-4e57-8fbb-d9d1fb4e3e6e | YGKtXHNCgDSd3OECzcr5 | 192.0.2.10 | Cincinnati, Ohio | Tallstack Logistics | Browser | Edge 141.0 | Windows 11 | 78383f46-1e3d-4458-8f3e-5eeded78c8c1 | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T13:39:51Z | hb6215@tallstacklogistics.com | Microsoft Teams | nonInteractive | c0026a43-efe0-4383-8e2f-1a293e1be15f | 8BqJzZRwF9s8DYtYKic3 | 203.0.113.236 | Batavia, Ohio | altafiber | Mobile Apps and Desktop clients | Edge 141.0 | Windows 11 | 0d8c9b3a-1807-4026-a027-4b48997b5111 | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T13:45:58Z | ln1668@tallstacklogistics.com | Microsoft Teams | nonInteractive | 047949f5-67cf-4f28-aa7e-49184b2f4d9d | rwuinQ8b6R9qh3mwT6vh | 192.0.2.10 | Cincinnati, Ohio | Tallstack Logistics | Mobile Apps and Desktop clients | Chrome 141.0 | Windows 11 | 158b924b-85d2-4119-8eb9-26fb1cbfa66f | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T13:50:37Z | ja1573@tallstacklogistics.com | Office 365 SharePoint Online | nonInteractive | 8b8d8777-00f5-4c39-a2d2-d6aee5494324 | uXvmOo23MQ5EtADZ0ULT | 198.51.100.105 | Lawrenceburg, Indiana | Comcast Cable | Browser | Edge 141.0 | Windows 11 | bc06377b-db27-497d-833c-eab659de6b0b | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T13:53:51Z | ik5074@tallstacklogistics.com | OfficeHome | nonInteractive | cf964f52-591c-47c8-a471-540e22e522f9 | fuAle03CNamQ0LRgxO8c | 192.0.2.10 | Cincinnati, Ohio | Tallstack Logistics | Mobile Apps and Desktop clients | Edge 141.0 | Windows 11 | af8d1bbc-16e3-446f-9003-ac40bf3f15d8 | True | MFA requirement satisfied by claim in the token | 0 |
| 2026-09-21T14:07:33Z | zo2951@tallstacklogistics.com | Office 365 Exchange Online | nonInteractive | a1dd684a-ba11-47a7-b0c4-d9b8a283250f | xahbaBHj2lyHXXKOpvpW | 203.0.113.106 | Batavia, Ohio | altafiber | Browser | Chrome 141.0 | Windows 11 | d63a59de-d037-4f9b-957e-4d9c313571e3 | True | MFA requirement satisfied by claim in the token | 0 |

… (the rest is in the original file)

## evidence\_manifest.txt

[Open the file](inputs/evidence_manifest.txt) · text, 3 KB

```
SEC-2026-1187  EVIDENCE MANIFEST
Collected 10/15/2026. Read-only copies on the case share.

 1.  entra_signins_carrierops_0921-1015.csv
     Entra ID sign-ins, Carrier Operations + Carrier Payables group (38 accounts). Interactive and non-interactive.
     Pulled 10/15 08:10 ET by B. Turner from the SIEM. Times UTC. ISP column is SIEM enrichment.
     sha256 79da7b4e79e74d9c2440f604dd8b42718bfb64a910f4977ce82cbfea76b4fda1

 2.  purview_audit_ad4471_dr2093.csv
     Purview unified audit search. Accounts searched: ad4471, dr2093 (the two on the ticket).
     Range 09/21 to 10/15. Pulled 10/15 08:15 ET by B. Turner. Times UTC.
     sha256 76f0914878f51f7f8e4858bf5f1dd50b6520f66142e42c178e08cd863f7ce074

 3.  mailbox_inventory_ad4471_dr2093.xlsx
     Item list for both mailboxes at 10/14 18:00 ET, one sheet each. Items before 07/01 have aged out
     under retention, except in Archive. folder = folder at collection; folder_changed_utc is filled if the item was ever moved.
     sensitive_info = DLP scan of attachments, type and number of distinct values found.
     sha256 69988e863ef359fcb209c4c701b0d30952017a01e28701454d4ff6e48577d344

 4.  carriergate_activity_0921-1015.csv
     CarrierGate activity log, same group plus service accounts. Pulled 10/15 08:20 ET by B. Mendoza.
     sha256 0272b247b1535b2aed46fbcb51f4a152add3d1934fa230ec28cae07507614a83

 5.  carrier_master_2026-10-15.xlsx
     Carrier and factor records. Pulled 10/15 08:25 ET by B. Mendoza. Legal names and TINs left out on purpose.
     tin_token is a one-way token: same TIN, same token. status_since = date of the latest status change
     (or creation). Nothing has been deleted or merged since 08/01, and no home_state, entity or TIN edits since then.
     sha256 0bb7979833b9f8bde4f041d03d8a18276420501911bb656512b883a732dca4f3

 6.  remit_change_history_0921-1015.xlsx
     Every remit change request, 09/21 to 10/15. B. Mendoza. Eastern time. Account numbers cut to last 4.
     sha256 54a05681e42679418a1f47082751902e6fe52f27eb8339322fb4ed20422d2215

 7.  carrier_ach_oct2026.xlsx
     Carrier pay batches 10/02 to 10/16 and the bank return file through this morning. R. Garza. Pulled 10/15 08:30 ET.
     sha256 ebe4fdc78978b7e4a9e0738664e0b160272421fafa04bc6d3f5e5c2c61b7b7e4

 8.  carriergate_admin_guide_r7.4_extract.pdf
     From B. Mendoza.
     sha256 2b465e11af6c5e3884ce00340ed19429de12e0b929b6e6c54f7f295b9a17de1e

 9.  reported_phish_2026-10-06.eml
     From the phish mailbox.
     sha256 1921324c892dd2ac8c5e24a225620fa50f1106a4a0f20cb6870269a514d16839

10.  carrier_pay_calls_2026-10-14.eml
     From R. Garza.
     sha256 2bbc38e60be19837205de33ca39274557fbbe278f9ff745b012a82366391de2b

11.  SEC-2026-1187_ticket.pdf
     Ticket export, 10/15 08:52 ET.
     sha256 30b51a992c0dee732c50aedbb51f5c544141d863d2b8529e7b4d6ef03d5beea4

KNOWN ADDRESSES
  192.0.2.10     HQ internet egress, Cincinnati
  192.0.2.20     VPN egress
  10.20.4.11-12  Entra application proxy connectors
  10.20.9.15     EDI server (svc-edi)
Staff home and phone addresses are not tracked.

OTHER
  Company laptops and phones are Intune-enrolled. Enrolled devices show a Device ID in the sign-in log.
  Some staff use personal phones for mail.
  Bank return file uses standard Nacha codes.
```

## mailbox\_inventory\_ad4471\_dr2093.xlsx

[Open the file](inputs/mailbox_inventory_ad4471_dr2093.xlsx) · Excel workbook, 196 KB

**Sheet: ad4471**

| folder | internet\_message\_id | received\_or\_sent\_utc | from | subject | attachments | sensitive\_info | size\_kb | folder\_changed\_utc |
|---|---|---|---|---|---|---|---|---|
| Archive\\2025 Packets | &lt;9eeceaab13@redbarnhollowtrucking.com&gt; | 2025-05-24T16:11:00Z | dispatch@redbarnhollowtrucking.com | Carrier packet - APP-42107 - Red Barn Hollow Trucking (OH) | W9\_APP-42107.pdf; COI\_APP-42107.pdf; MC\_authority.pdf | EIN:1 | 1956 |   |
| Archive\\2025 Packets | &lt;b3a08411f6@willowbendexpress.com&gt; | 2025-05-26T08:58:00Z | dispatch@willowbendexpress.com | Carrier packet - APP-42110 - Willow Bend Express LLC (FL) | W9\_APP-42110.pdf; COI\_APP-42110.pdf; MC\_authority.pdf | EIN:1 | 2201 |   |
| Archive\\2025 Packets | &lt;88fddff483@quarryhilllines.com&gt; | 2025-05-26T09:11:00Z | dispatch@quarryhilllines.com | Carrier packet - APP-42101 - Quarry Hill Lines LLC (OH) | W9\_APP-42101.pdf; COI\_APP-42101.pdf; MC\_authority.pdf | EIN:1 | 1252 |   |
| Archive\\2025 Packets | &lt;9275f3b26f@limestoneforkfreight.com&gt; | 2025-05-26T10:45:00Z | dispatch@limestoneforkfreight.com | Carrier packet - APP-42122 - Limestone Fork Freight LLC (GA) | W9\_APP-42122.pdf; COI\_APP-42122.pdf; MC\_authority.pdf | EIN:1 | 443 |   |
| Archive\\2025 Packets | &lt;147550f161@eaglefieldtrucking.com&gt; | 2025-05-29T14:26:00Z | dispatch@eaglefieldtrucking.com | Carrier packet - APP-42104 - Eagle Field Trucking (IN) | W9\_APP-42104.pdf; COI\_APP-42104.pdf | SSN:1 | 1452 |   |
| Archive\\2025 Packets | &lt;ff598af521@kettlefieldflatbed.com&gt; | 2025-05-30T13:50:00Z | dispatch@kettlefieldflatbed.com | Carrier packet - APP-42126 - Kettle Field Flatbed (IL) | W9\_APP-42126.pdf; COI\_APP-42126.pdf; MC\_authority.pdf | SSN:1 | 1128 |   |
| Archive\\2025 Packets | &lt;7b90ac443a@silverbranchhauling.com&gt; | 2025-05-30T15:00:00Z | dispatch@silverbranchhauling.com | Carrier packet - APP-42129 - Silver Branch Hauling LLC (IN) | W9\_APP-42129.pdf; COI\_APP-42129.pdf; MC\_authority.pdf | EIN:1 | 1323 |   |
| Archive\\2025 Packets | &lt;81ddb19827@paintlickhollowflatbed.com&gt; | 2025-05-31T14:27:00Z | dispatch@paintlickhollowflatbed.com | Carrier packet - APP-42171 - Paint Lick Hollow Flatbed (IL) | W9\_APP-42171.pdf; COI\_APP-42171.pdf; MC\_authority.pdf | SSN:1 | 1341 |   |
| Archive\\2025 Packets | &lt;2dfe6c4d54@maplestationcarriers.com&gt; | 2025-05-31T14:47:00Z | dispatch@maplestationcarriers.com | Carrier packet - APP-42136 - Maple Station Carriers (NC) | W9\_APP-42136.pdf; COI\_APP-42136.pdf | SSN:1 | 897 |   |
| Archive\\2025 Packets | &lt;298348fad3@stillwaterpointtransport.com&gt; | 2025-05-31T15:20:00Z | dispatch@stillwaterpointtransport.com | Carrier packet - APP-42175 - Stillwater Point Transport (KY) | W9\_APP-42175.pdf; COI\_APP-42175.pdf; MC\_authority.pdf | SSN:1 | 2072 |   |
| Archive\\2025 Packets | &lt;93446eae0d@eagleroadlines.com&gt; | 2025-05-31T15:48:00Z | dispatch@eagleroadlines.com | Carrier packet - APP-42135 - Eagle Road Lines Inc (MI) | W9\_APP-42135.pdf; COI\_APP-42135.pdf | EIN:1 | 551 |   |
| Archive\\2025 Packets | &lt;a8328f0fb3@shadyforkhotshot.com&gt; | 2025-05-31T16:58:00Z | dispatch@shadyforkhotshot.com | Carrier packet - APP-42115 - Shady Fork Hotshot Inc (IL) | W9\_APP-42115.pdf; COI\_APP-42115.pdf; MC\_authority.pdf | EIN:1 | 448 |   |
| Archive\\2025 Packets | &lt;6022e0326f@harvestvalleycarriers.com&gt; | 2025-06-01T12:50:00Z | dispatch@harvestvalleycarriers.com | Carrier packet - APP-42123 - Harvest Valley Carriers LLC (NC) | W9\_APP-42123.pdf; COI\_APP-42123.pdf; MC\_authority.pdf | EIN:1 | 2038 |   |
| Archive\\2025 Packets | &lt;7cd7b639f4@saltlickbluffhotshot.com&gt; | 2025-06-02T10:05:00Z | dispatch@saltlickbluffhotshot.com | Carrier packet - APP-42134 - Salt Lick Bluff Hotshot (MI) | W9\_APP-42134.pdf; COI\_APP-42134.pdf; MC\_authority.pdf | EIN:1 | 1708 |   |
| Archive\\2025 Packets | &lt;cac8d63f4a@maplegrovecartage.com&gt; | 2025-06-02T12:13:00Z | dispatch@maplegrovecartage.com | Carrier packet - APP-42180 - Maple Grove Cartage Inc (PA) | W9\_APP-42180.pdf; COI\_APP-42180.pdf; MC\_authority.pdf | EIN:1 | 635 |   |
| Archive\\2025 Packets | &lt;cd0234457d@sugarcreekgrovetransfer.com&gt; | 2025-06-03T09:56:00Z | dispatch@sugarcreekgrovetransfer.com | Carrier packet - APP-42150 - Sugar Creek Grove Transfer LLC (IL) | W9\_APP-42150.pdf; COI\_APP-42150.pdf; MC\_authority.pdf | SSN:1 | 2837 |   |
| Archive\\2025 Packets | &lt;5358662c8d@prairiebluffhauling.com&gt; | 2025-06-03T14:22:00Z | dispatch@prairiebluffhauling.com | Carrier packet - APP-42149 - Prairie Bluff Hauling LLC (IL) | W9\_APP-42149.pdf; COI\_APP-42149.pdf; MC\_authority.pdf | EIN:1 | 1153 |   |
| Archive\\2025 Packets | &lt;e99bde73c1@laureltraillines.com&gt; | 2025-06-04T13:06:00Z | dispatch@laureltraillines.com | Carrier packet - APP-42164 - Laurel Trail Lines LLC (KY) | W9\_APP-42164.pdf; COI\_APP-42164.pdf; MC\_authority.pdf | EIN:1 | 753 |   |
| Archive\\2025 Packets | &lt;6ba1a88b6d@limestonestationhauling.com&gt; | 2025-06-04T16:29:00Z | dispatch@limestonestationhauling.com | Carrier packet - APP-42194 - Limestone Station Hauling LLC (VA) | W9\_APP-42194.pdf; COI\_APP-42194.pdf | EIN:1 | 695 |   |
| Archive\\2025 Packets | &lt;2649a9a2fa@willowgapfreight.com&gt; | 2025-06-05T08:08:00Z | dispatch@willowgapfreight.com | Carrier packet - APP-42205 - Willow Gap Freight LLC (OH) | W9\_APP-42205.pdf; COI\_APP-42205.pdf; MC\_authority.pdf | SSN:1 | 2621 |   |
| Archive\\2025 Packets | &lt;74bb523bcc@stillwaterhilltransport.com&gt; | 2025-06-06T11:11:00Z | dispatch@stillwaterhilltransport.com | Carrier packet - APP-42220 - Stillwater Hill Transport LLC (GA) | W9\_APP-42220.pdf; COI\_APP-42220.pdf; MC\_authority.pdf | EIN:1 | 1465 |   |
| Archive\\2025 Packets | &lt;f582ec8e84@maplepointhotshot.com&gt; | 2025-06-06T12:00:00Z | dispatch@maplepointhotshot.com | Carrier packet - APP-42223 - Maple Point Hotshot (OH) | W9\_APP-42223.pdf; COI\_APP-42223.pdf | EIN:1 | 1688 |   |
| Archive\\2025 Packets | &lt;8aa1933259@millruntrailhotshot.com&gt; | 2025-06-06T13:50:00Z | dispatch@millruntrailhotshot.com | Carrier packet - APP-42167 - Mill Run Trail Hotshot (MI) | W9\_APP-42167.pdf; COI\_APP-42167.pdf; MC\_authority.pdf | SSN:1 | 2087 |   |
| Archive\\2025 Packets | &lt;e6e4be639c@stillwatervalleyflatbed.com&gt; | 2025-06-07T08:52:00Z | dispatch@stillwatervalleyflatbed.com | Carrier packet - APP-42187 - Stillwater Valley Flatbed LLC (GA) | W9\_APP-42187.pdf; COI\_APP-42187.pdf | EIN:1 | 2425 |   |
| Archive\\2025 Packets | &lt;f98426720d@twintrailcarriers.com&gt; | 2025-06-07T10:53:00Z | dispatch@twintrailcarriers.com | Carrier packet - APP-42213 - Twin Trail Carriers LLC (FL) | W9\_APP-42213.pdf; COI\_APP-42213.pdf; MC\_authority.pdf | SSN:1 | 1750 |   |
| Archive\\2025 Packets | &lt;a077b780a2@ridgestationcartage.com&gt; | 2025-06-08T10:15:00Z | dispatch@ridgestationcartage.com | Carrier packet - APP-42218 - Ridge Station Cartage Inc (FL) | W9\_APP-42218.pdf; COI\_APP-42218.pdf; MC\_authority.pdf | EIN:1 | 2403 |   |
| Archive\\2025 Packets | &lt;f1cddc2dfd@paintlickstationlines.com&gt; | 2025-06-08T11:15:00Z | dispatch@paintlickstationlines.com | Carrier packet - APP-42215 - Paint Lick Station Lines (IL) | W9\_APP-42215.pdf; COI\_APP-42215.pdf | SSN:1 | 2873 |   |
| Archive\\2025 Packets | &lt;49e64b0d99@dryforklinelogistics.com&gt; | 2025-06-08T14:35:00Z | dispatch@dryforklinelogistics.com | Carrier packet - APP-42241 - Dry Fork Line Logistics LLC (TX) | W9\_APP-42241.pdf; COI\_APP-42241.pdf | EIN:1 | 2778 |   |
| Archive\\2025 Packets | &lt;16320901e5@hickorygroveflatbed.com&gt; | 2025-06-08T16:04:00Z | dispatch@hickorygroveflatbed.com | Carrier packet - APP-42225 - Hickory Grove Flatbed (SC) | W9\_APP-42225.pdf; COI\_APP-42225.pdf; MC\_authority.pdf | SSN:1 | 2163 |   |
| Archive\\2025 Packets | &lt;510f4a77ba@briarforkexpress.com&gt; | 2025-06-09T12:46:00Z | dispatch@briarforkexpress.com | Carrier packet - APP-42257 - Briar Fork Express LLC (PA) | W9\_APP-42257.pdf; COI\_APP-42257.pdf; MC\_authority.pdf | EIN:1 | 1371 |   |
| Archive\\2025 Packets | &lt;e86b30872b@timbertrailflatbed.com&gt; | 2025-06-09T13:44:00Z | dispatch@timbertrailflatbed.com | Carrier packet - APP-42239 - Timber Trail Flatbed Inc (OH) | W9\_APP-42239.pdf; COI\_APP-42239.pdf; MC\_authority.pdf | EIN:1 | 1109 |   |
| Archive\\2025 Packets | &lt;a40bed1cce@cedarforktrucking.com&gt; | 2025-06-10T08:04:00Z | dispatch@cedarforktrucking.com | Carrier packet - APP-42254 - Cedar Fork Trucking LLC (KY) | W9\_APP-42254.pdf; COI\_APP-42254.pdf; MC\_authority.pdf | EIN:1 | 1550 |   |
| Archive\\2025 Packets | &lt;0fc42361c8@saltlickblufffreight.com&gt; | 2025-06-11T13:53:00Z | dispatch@saltlickblufffreight.com | Carrier packet - APP-42219 - Salt Lick Bluff Freight LLC (AL) | W9\_APP-42219.pdf; COI\_APP-42219.pdf; MC\_authority.pdf | SSN:1 | 983 |   |
| Archive\\2025 Packets | &lt;7289ed81ea@riverfieldlogistics.com&gt; | 2025-06-12T12:04:00Z | dispatch@riverfieldlogistics.com | Carrier packet - APP-42276 - River Field Logistics LLC (PA) | W9\_APP-42276.pdf; COI\_APP-42276.pdf; MC\_authority.pdf | EIN:1 | 2122 |   |
| Archive\\2025 Packets | &lt;3ada8be895@prairieforkhauling.com&gt; | 2025-06-12T14:19:00Z | dispatch@prairieforkhauling.com | Carrier packet - APP-42245 - Prairie Fork Hauling (IL) | W9\_APP-42245.pdf; COI\_APP-42245.pdf | SSN:1 | 1317 |   |
| Archive\\2025 Packets | &lt;0322b1e632@twincreekhauling.com&gt; | 2025-06-14T12:12:00Z | dispatch@twincreekhauling.com | Carrier packet - APP-42294 - Twin Creek Hauling LLC (KY) | W9\_APP-42294.pdf; COI\_APP-42294.pdf; MC\_authority.pdf | EIN:1 | 1830 |   |
| Archive\\2025 Packets | &lt;21d26474b9@kettlefieldlogistics.com&gt; | 2025-06-14T14:07:00Z | dispatch@kettlefieldlogistics.com | Carrier packet - APP-42284 - Kettle Field Logistics Inc (MO) | W9\_APP-42284.pdf; COI\_APP-42284.pdf; MC\_authority.pdf | EIN:1 | 2627 |   |
| Archive\\2025 Packets | &lt;75fb63152f@stoneruntransfer.com&gt; | 2025-06-16T16:45:00Z | dispatch@stoneruntransfer.com | Carrier packet - APP-42258 - Stone Run Transfer Inc (TX) | W9\_APP-42258.pdf; COI\_APP-42258.pdf; MC\_authority.pdf | EIN:1 | 2079 |   |
| Archive\\2025 Packets | &lt;fdf7e44308@silvergrovetransport.com&gt; | 2025-06-17T08:15:00Z | dispatch@silvergrovetransport.com | Carrier packet - APP-42282 - Silver Grove Transport (OH) | W9\_APP-42282.pdf; COI\_APP-42282.pdf; MC\_authority.pdf | SSN:1 | 2402 |   |
| Archive\\2025 Packets | &lt;86dbbc28fa@kettleroadhauling.com&gt; | 2025-06-20T12:07:00Z | dispatch@kettleroadhauling.com | Carrier packet - APP-42302 - Kettle Road Hauling (KY) | W9\_APP-42302.pdf; COI\_APP-42302.pdf | SSN:1 | 2607 |   |
| Archive\\2025 Packets | &lt;c08379a442@flintbendtransport.com&gt; | 2025-06-20T16:55:00Z | dispatch@flintbendtransport.com | Carrier packet - APP-42311 - Flint Bend Transport (GA) | W9\_APP-42311.pdf; COI\_APP-42311.pdf; MC\_authority.pdf | SSN:1 | 1735 |   |
| Archive\\2025 Packets | &lt;eedf5afd88@pioneerruncarriers.com&gt; | 2025-06-22T10:06:00Z | dispatch@pioneerruncarriers.com | Carrier packet - APP-42324 - Pioneer Run Carriers LLC (KY) | W9\_APP-42324.pdf; COI\_APP-42324.pdf; MC\_authority.pdf | EIN:1 | 725 |   |
| Archive\\2025 Packets | &lt;5a5b45d691@rivervalleyhauling.com&gt; | 2025-06-23T09:50:00Z | dispatch@rivervalleyhauling.com | Carrier packet - APP-42334 - River Valley Hauling Inc (OH) | W9\_APP-42334.pdf; COI\_APP-42334.pdf; MC\_authority.pdf | EIN:1 | 1760 |   |
| Archive\\2025 Packets | &lt;e3a2a479ff@limestonestationhotshot.com&gt; | 2025-06-23T11:01:00Z | dispatch@limestonestationhotshot.com | Carrier packet - APP-42338 - Limestone Station Hotshot LLC (KY) | W9\_APP-42338.pdf; COI\_APP-42338.pdf; MC\_authority.pdf | EIN:1 | 615 |   |
| Archive\\2025 Packets | &lt;65c5f69c89@saltlicklineexpress.com&gt; | 2025-06-23T12:31:00Z | dispatch@saltlicklineexpress.com | Carrier packet - APP-42317 - Salt Lick Line Express (VA) | W9\_APP-42317.pdf; COI\_APP-42317.pdf; MC\_authority.pdf | SSN:1 | 2730 |   |
| Archive\\2025 Packets | &lt;f2153833b1@saltlickfieldtransfer.com&gt; | 2025-06-25T10:07:00Z | dispatch@saltlickfieldtransfer.com | Carrier packet - APP-42314 - Salt Lick Field Transfer LLC (PA) | W9\_APP-42314.pdf; COI\_APP-42314.pdf; MC\_authority.pdf | EIN:1 | 2045 |   |
| Archive\\2025 Packets | &lt;c0209a4e00@redbarnbendhotshot.com&gt; | 2025-06-25T10:17:00Z | dispatch@redbarnbendhotshot.com | Carrier packet - APP-42358 - Red Barn Bend Hotshot LLC (MO) | W9\_APP-42358.pdf; COI\_APP-42358.pdf; MC\_authority.pdf | EIN:1 | 1386 |   |
| Archive\\2025 Packets | &lt;764cbe7dc3@prairietrailexpress.com&gt; | 2025-06-25T15:40:00Z | dispatch@prairietrailexpress.com | Carrier packet - APP-42346 - Prairie Trail Express LLC (MO) | W9\_APP-42346.pdf; COI\_APP-42346.pdf | EIN:1 | 1661 |   |
| Archive\\2025 Packets | &lt;d19782301a@pioneerbendcarriers.com&gt; | 2025-06-26T11:32:00Z | dispatch@pioneerbendcarriers.com | Carrier packet - APP-42329 - Pioneer Bend Carriers LLC (IN) | W9\_APP-42329.pdf; COI\_APP-42329.pdf; MC\_authority.pdf | SSN:1 | 1503 |   |
| Archive\\2025 Packets | &lt;abaf504da4@copperhollowcarriers.com&gt; | 2025-06-26T13:22:00Z | dispatch@copperhollowcarriers.com | Carrier packet - APP-42360 - Copper Hollow Carriers LLC (GA) | W9\_APP-42360.pdf; COI\_APP-42360.pdf | EIN:1 | 1908 |   |
| Archive\\2025 Packets | &lt;3d015a2469@prairiebranchtransfer.com&gt; | 2025-06-27T09:12:00Z | dispatch@prairiebranchtransfer.com | Carrier packet - APP-42356 - Prairie Branch Transfer Inc (OH) | W9\_APP-42356.pdf; COI\_APP-42356.pdf; MC\_authority.pdf | EIN:1 | 1040 |   |
| Archive\\2025 Packets | &lt;26172ab0d6@graveltrailtransport.com&gt; | 2025-06-28T11:25:00Z | dispatch@graveltrailtransport.com | Carrier packet - APP-42328 - Gravel Trail Transport (OH) | W9\_APP-42328.pdf; COI\_APP-42328.pdf | SSN:1 | 1737 |   |
| Archive\\2025 Packets | &lt;82f23e1d79@millrunrunhauling.com&gt; | 2025-06-28T12:04:00Z | dispatch@millrunrunhauling.com | Carrier packet - APP-42368 - Mill Run Run Hauling LLC (OH) | W9\_APP-42368.pdf; COI\_APP-42368.pdf | EIN:1 | 2369 |   |
| Archive\\2025 Packets | &lt;00b046e14b@paintlickhilllines.com&gt; | 2025-06-29T13:57:00Z | dispatch@paintlickhilllines.com | Carrier packet - APP-42370 - Paint Lick Hill Lines LLC (IN) | W9\_APP-42370.pdf; COI\_APP-42370.pdf | EIN:1 | 957 |   |
| Archive\\2025 Packets | &lt;fb622fcbff@dryforklinetrucking.com&gt; | 2025-06-29T15:14:00Z | dispatch@dryforklinetrucking.com | Carrier packet - APP-42331 - Dry Fork Line Trucking LLC (NC) | W9\_APP-42331.pdf; COI\_APP-42331.pdf; MC\_authority.pdf | EIN:1 | 2056 |   |
| Archive\\2025 Packets | &lt;116eb51a37@stillwatervalleyfreight.com&gt; | 2025-06-29T15:44:00Z | dispatch@stillwatervalleyfreight.com | Carrier packet - APP-42345 - Stillwater Valley Freight LLC (KY) | W9\_APP-42345.pdf; COI\_APP-42345.pdf; MC\_authority.pdf | EIN:1 | 544 |   |
| Archive\\2025 Packets | &lt;4875d741b3@northbendforkcarriers.com&gt; | 2025-06-30T08:43:00Z | dispatch@northbendforkcarriers.com | Carrier packet - APP-42353 - North Bend Fork Carriers LLC (OH) | W9\_APP-42353.pdf; COI\_APP-42353.pdf; MC\_authority.pdf | EIN:1 | 1448 |   |
| Archive\\2025 Packets | &lt;2da690123e@lonepinecrossingtransfer.com&gt; | 2025-06-30T12:10:00Z | dispatch@lonepinecrossingtransfer.com | Carrier packet - APP-42342 - Lone Pine Crossing Transfer (KY) | W9\_APP-42342.pdf; COI\_APP-42342.pdf | SSN:1 | 840 |   |
| Archive\\2025 Packets | &lt;83ed863fdc@whitetailstationtrucking.com&gt; | 2025-07-02T08:18:00Z | dispatch@whitetailstationtrucking.com | Carrier packet - APP-42372 - Whitetail Station Trucking LLC (KY) | W9\_APP-42372.pdf; COI\_APP-42372.pdf; MC\_authority.pdf | EIN:1 | 2470 |   |

… (1,493 more rows in the original file)

**Sheet: dr2093**

| folder | internet\_message\_id | received\_or\_sent\_utc | from | subject | attachments | sensitive\_info | size\_kb | folder\_changed\_utc |
|---|---|---|---|---|---|---|---|---|
| Inbox | &lt;b1783816a8@walnuthollowlogistics.com&gt; | 2026-07-01T08:04:21Z | dispatch@walnuthollowlogistics.com | Safety rating check - Limestone Bluff Freight |   |   | 110 |   |
| Inbox\\Remit Changes | &lt;bfa90daed4@juniperlinefreight.com&gt; | 2026-07-01T08:29:24Z | dispatch@juniperlinefreight.com | Bank letter - Kettle Bend Trucking |   |   | 113 |   |
| Inbox | &lt;689ae776aa@dryforkhollowcartage.com&gt; | 2026-07-01T08:48:58Z | dispatch@dryforkhollowcartage.com | COI expiring - Red Barn Line Cartage |   |   | 97 |   |
| Inbox | &lt;2c9353b9b1@paintlickcrossingflatbed.com&gt; | 2026-07-01T09:23:55Z | dispatch@paintlickcrossingflatbed.com | Team lunch Thursday |   |   | 65 |   |
| Inbox | &lt;f8000c3bcb@tallstacklogistics.com&gt; | 2026-07-01T10:14:41Z | ty8549@tallstacklogistics.com | Safety rating check - Walnut Trail Transport | scan.pdf |   | 53 |   |
| Sent Items | &lt;0cd1bb6afd@tallstacklogistics.com&gt; | 2026-07-01T10:49:21Z | dr2093@tallstacklogistics.com | Re: FW: load 4470567 |   |   | 136 |   |
| Inbox | &lt;181e52ea24@tallstacklogistics.com&gt; | 2026-07-01T10:58:26Z | ik5074@tallstacklogistics.com | Town hall recording |   |   | 62 |   |
| Inbox\\Remit Changes | &lt;024d087aa2@tallstacklogistics.com&gt; | 2026-07-01T11:04:05Z | lm3951@tallstacklogistics.com | Voided check - River Point Carriers |   |   | 40 |   |
| Inbox | &lt;6dcafed85d@copperbendcarriers.com&gt; | 2026-07-01T12:00:10Z | dispatch@copperbendcarriers.com | Team lunch Thursday |   |   | 57 |   |
| Inbox\\Onboarding | &lt;db6324c807@flintgroveflatbed.com&gt; | 2026-07-01T12:36:38Z | dispatch@flintgroveflatbed.com | Re: W-9 missing signature Stone Bend Hotshot |   |   | 22 |   |
| Inbox | &lt;8babbd7aa7@briarhilltransport.com&gt; | 2026-07-01T12:53:03Z | dispatch@briarhilltransport.com | Safety rating check - Juniper Crossing Hauling |   |   | 132 |   |
| Sent Items | &lt;a4921ccd41@tallstacklogistics.com&gt; | 2026-07-01T12:56:05Z | dr2093@tallstacklogistics.com | Weekly carrier onboarding count |   |   | 17 |   |
| Inbox | &lt;689e3a849e@shadycreekexpress.com&gt; | 2026-07-01T13:47:52Z | dispatch@shadycreekexpress.com | Lumper receipt 4465783 | image001.png |   | 85 |   |
| Sent Items | &lt;67851f2229@tallstacklogistics.com&gt; | 2026-07-01T13:52:24Z | dr2093@tallstacklogistics.com | POD for 4438146 |   |   | 133 |   |
| Sent Items | &lt;72fbdc4b0b@tallstacklogistics.com&gt; | 2026-07-01T14:18:58Z | dr2093@tallstacklogistics.com | Bengals tix - anyone? |   |   | 116 |   |
| Inbox | &lt;b7b1088255@tallstacklogistics.com&gt; | 2026-07-01T15:38:28Z | gk3278@tallstacklogistics.com | Weekly carrier onboarding count |   |   | 101 |   |
| Sent Items | &lt;8fd634b91b@tallstacklogistics.com&gt; | 2026-07-01T16:04:42Z | dr2093@tallstacklogistics.com | Re: FW: load 4430802 | scan.pdf |   | 24 |   |
| Inbox\\Remit Changes | &lt;b61693573a@tallstacklogistics.com&gt; | 2026-07-01T16:21:45Z | rg1178@tallstacklogistics.com | Voided check - Ridge Road Hauling | image001.png |   | 140 |   |
| Sent Items | &lt;6dc87b2e43@tallstacklogistics.com&gt; | 2026-07-01T17:13:11Z | dr2093@tallstacklogistics.com | Team lunch Thursday |   |   | 112 |   |
| Sent Items | &lt;52297e685d@tallstacklogistics.com&gt; | 2026-07-02T07:10:30Z | dr2093@tallstacklogistics.com | Team lunch Thursday | scan.pdf |   | 97 |   |
| Inbox | &lt;161e79126c@pioneerstationhauling.com&gt; | 2026-07-02T07:33:59Z | dispatch@pioneerstationhauling.com | POD for 4473104 |   |   | 31 |   |
| Sent Items | &lt;1d8d00c968@tallstacklogistics.com&gt; | 2026-07-02T07:43:24Z | dr2093@tallstacklogistics.com | Town hall recording |   |   | 76 |   |
| Sent Items | &lt;0fd16748a8@tallstacklogistics.com&gt; | 2026-07-02T08:29:22Z | dr2093@tallstacklogistics.com | Town hall recording | image001.png |   | 58 |   |
| Inbox\\Remit Changes | &lt;1516404212@tallstacklogistics.com&gt; | 2026-07-02T08:32:30Z | eh7042@tallstacklogistics.com | Callback notes Mill Run Bluff Transport |   |   | 9 |   |
| Inbox\\Remit Changes | &lt;86ce6aed8b@timbervalleycarriers.com&gt; | 2026-07-02T08:57:49Z | dispatch@timbervalleycarriers.com | Callback notes Sycamore Creek Lines | scan.pdf |   | 119 |   |
| Inbox | &lt;7a497e01f3@tallstacklogistics.com&gt; | 2026-07-02T08:59:43Z | hd5806@tallstacklogistics.com | Reminder: timecards due |   |   | 108 |   |
| Inbox\\Remit Changes | &lt;04568e7a1d@tallstacklogistics.com&gt; | 2026-07-02T09:18:01Z | sp9024@tallstacklogistics.com | Bank letter - Paint Lick Trail Express |   |   | 76 |   |
| Inbox | &lt;b7ac94c7fb@tallstacklogistics.com&gt; | 2026-07-02T09:31:06Z | bm0926@tallstacklogistics.com | Re: FW: load 4465888 |   |   | 127 |   |
| Inbox | &lt;50fdcec44a@windingbendcartage.com&gt; | 2026-07-02T09:33:19Z | dispatch@windingbendcartage.com | Town hall recording | image001.png |   | 93 |   |
| Inbox | &lt;f094c60ba1@stonecreektransport.com&gt; | 2026-07-02T10:02:06Z | dispatch@stonecreektransport.com | Open enrollment starts Nov 2 |   |   | 75 |   |
| Inbox | &lt;960086ee1c@tallstacklogistics.com&gt; | 2026-07-02T11:42:43Z | tb3384@tallstacklogistics.com | Safety rating check - Iron Hollow Carriers | image001.png |   | 115 |   |
| Inbox | &lt;5c8f739de4@tallstacklogistics.com&gt; | 2026-07-02T11:50:44Z | mk2716@tallstacklogistics.com | Re: factoring NOA for Shady Grove Trucking | image001.png |   | 117 |   |
| Inbox | &lt;b2bfdd6fe6@stillwaterpointfreight.com&gt; | 2026-07-02T11:55:13Z | dispatch@stillwaterpointfreight.com | Bengals tix - anyone? | scan.pdf |   | 117 |   |
| Inbox | &lt;fdd6a7b8c0@stillwatergapcartage.com&gt; | 2026-07-02T12:47:11Z | dispatch@stillwatergapcartage.com | Team lunch Thursday |   |   | 75 |   |
| Inbox | &lt;ef527c07df@gravelbendtransport.com&gt; | 2026-07-02T12:47:50Z | dispatch@gravelbendtransport.com | Open enrollment starts Nov 2 |   |   | 85 |   |
| Inbox | &lt;22439eff80@tallstacklogistics.com&gt; | 2026-07-02T13:28:05Z | cr3867@tallstacklogistics.com | Open enrollment starts Nov 2 |   |   | 63 |   |
| Sent Items | &lt;ba465a19f7@tallstacklogistics.com&gt; | 2026-07-02T14:19:09Z | dr2093@tallstacklogistics.com | POD for 4446410 |   |   | 70 |   |
| Inbox | &lt;3566e1e9ba@tallstacklogistics.com&gt; | 2026-07-02T14:33:58Z | br4483@tallstacklogistics.com | Reminder: timecards due | image001.png |   | 74 |   |
| Sent Items | &lt;b14899566c@tallstacklogistics.com&gt; | 2026-07-02T14:41:44Z | dr2093@tallstacklogistics.com | POD for 4470379 |   |   | 43 |   |
| Inbox | &lt;2425c052f1@silverroadfreight.com&gt; | 2026-07-02T14:58:26Z | dispatch@silverroadfreight.com | Re: setup question | scan.pdf |   | 118 |   |
| Sent Items | &lt;ba6263e8f9@tallstacklogistics.com&gt; | 2026-07-02T16:18:19Z | dr2093@tallstacklogistics.com | Detention on load 4417008 |   |   | 92 |   |
| Sent Items | &lt;88861abe33@tallstacklogistics.com&gt; | 2026-07-02T17:25:22Z | dr2093@tallstacklogistics.com | Rate con 4435889 - signed |   |   | 117 |   |
| Inbox | &lt;a3032c9b5d@tallstacklogistics.com&gt; | 2026-07-03T08:36:49Z | tb3384@tallstacklogistics.com | COI expiring - Prairie Grove Flatbed | scan.pdf |   | 31 |   |
| Inbox\\1099 | &lt;4893630f3d@sycamorepointtransfer.com&gt; | 2026-07-03T08:41:29Z | dispatch@sycamorepointtransfer.com | Re: B-notice list |   |   | 38 |   |
| Inbox | &lt;118a94bd72@dryforkcreekhotshot.com&gt; | 2026-07-03T08:50:55Z | dispatch@dryforkcreekhotshot.com | Team lunch Thursday |   |   | 105 |   |
| Sent Items | &lt;f7ff9c3e6c@tallstacklogistics.com&gt; | 2026-07-03T08:54:54Z | dr2093@tallstacklogistics.com | Lumper receipt 4454668 | image001.png |   | 112 |   |
| Inbox\\Remit Changes | &lt;747205353b@limestonevalleylines.com&gt; | 2026-07-03T09:03:59Z | dispatch@limestonevalleylines.com | Voided check - Salt Lick Crossing Transport |   |   | 111 |   |
| Inbox\\Remit Changes | &lt;a93cb86fa5@tallstacklogistics.com&gt; | 2026-07-03T10:22:20Z | ds8117@tallstacklogistics.com | Voided check - Pioneer Trail Express | scan.pdf |   | 51 |   |
| Inbox | &lt;8a03a7977a@timbertrailhauling.com&gt; | 2026-07-03T10:22:30Z | dispatch@timbertrailhauling.com | Team lunch Thursday |   |   | 108 |   |
| Sent Items | &lt;57645c24b1@tallstacklogistics.com&gt; | 2026-07-03T10:23:41Z | dr2093@tallstacklogistics.com | MC# change for Silver Fork Transfer | image001.png |   | 44 |   |
| Inbox | &lt;d4f783ac9b@tallstacklogistics.com&gt; | 2026-07-03T11:58:21Z | rg1178@tallstacklogistics.com | Team lunch Thursday | scan.pdf |   | 134 |   |
| Inbox | &lt;17471e10ca@tallstacklogistics.com&gt; | 2026-07-03T14:22:06Z | cr3867@tallstacklogistics.com | Re: setup question | scan.pdf |   | 35 |   |
| Inbox\\1099 | &lt;085af56e4a@limestonevalleytrucking.com&gt; | 2026-07-03T15:45:44Z | dispatch@limestonevalleytrucking.com | Re: 1099 address change Eagle Field Freight | scan.pdf |   | 119 |   |
| Inbox | &lt;1ef89d1112@tallstacklogistics.com&gt; | 2026-07-03T16:43:38Z | hb6215@tallstacklogistics.com | Weekly carrier onboarding count |   |   | 135 |   |
| Sent Items | &lt;8ca0a54ebb@tallstacklogistics.com&gt; | 2026-07-03T17:26:45Z | dr2093@tallstacklogistics.com | Re: load 4412314 pickup window |   |   | 10 |   |
| Inbox | &lt;0dc8fa796b@juniperbendcartage.com&gt; | 2026-07-03T17:52:08Z | dispatch@juniperbendcartage.com | Re: setup question | image001.png |   | 40 |   |
| Inbox | &lt;e86f64b2b5@tallstacklogistics.com&gt; | 2026-07-06T08:12:56Z | tb3384@tallstacklogistics.com | Re: FW: load 4451986 |   |   | 40 |   |
| Inbox | &lt;e723af91b0@graveltrailtransfer.com&gt; | 2026-07-06T08:39:31Z | dispatch@graveltrailtransfer.com | Bengals tix - anyone? | scan.pdf |   | 39 |   |
| Sent Items | &lt;268a54e8fa@tallstacklogistics.com&gt; | 2026-07-06T08:47:24Z | dr2093@tallstacklogistics.com | Re: load 4413535 pickup window |   |   | 93 |   |

… (1,064 more rows in the original file)

## purview\_audit\_ad4471\_dr2093.csv

[Open the file](inputs/purview_audit_ad4471_dr2093.csv) · CSV table, 976 KB

| RecordId | CreationDate | RecordType | Operation | UserId | AuditData |
|---|---|---|---|---|---|
| 1c921838-6296-4377-b723-799a7bf2aedb | 2026-09-21T12:13:24Z | 50 | MailItemsAccessed | ad4471@tallstacklogistics.com | {"CreationTime":"2026-09-21T12:13:24","Id":"1c921838-6296-4377-b723-799a7bf2aedb","Operation":"MailItemsAccessed","RecordType":50,"UserId":"ad4471@tallstacklogistics.com","ClientIPAddress":"198.51.100.94","ClientInfoString":"Client=OWA;Action=ViaProxy","OperationProperties":\[{"Name":"MailAccessType" … |
| 5522c64f-c4d0-447a-811f-64db097bc678 | 2026-09-21T12:45:28Z | 6 | FileAccessed | ad4471@tallstacklogistics.com | {"CreationTime":"2026-09-21T12:45:28","Id":"5522c64f-c4d0-447a-811f-64db097bc678","Operation":"FileAccessed","RecordType":6,"UserId":"ad4471@tallstacklogistics.com","ClientIP":"192.0.2.10","Workload":"SharePoint","ObjectId":"https://tallstacklogistics.sharepoint.com/sites/CarrierOps/Shared … |
| 6fb0acd0-81fc-4ce1-80ad-6bb0982cdc98 | 2026-09-21T12:59:54Z | 6 | FileAccessed | dr2093@tallstacklogistics.com | {"CreationTime":"2026-09-21T12:59:54","Id":"6fb0acd0-81fc-4ce1-80ad-6bb0982cdc98","Operation":"FileAccessed","RecordType":6,"UserId":"dr2093@tallstacklogistics.com","ClientIP":"192.0.2.10","Workload":"SharePoint","ObjectId":"https://tallstacklogistics.sharepoint.com/sites/CarrierOps/Shared … |
| cbbaa79a-129f-4e50-8482-9b69b7a88bf6 | 2026-09-21T13:30:42Z | 50 | MailItemsAccessed | ad4471@tallstacklogistics.com | {"CreationTime":"2026-09-21T13:30:42","Id":"cbbaa79a-129f-4e50-8482-9b69b7a88bf6","Operation":"MailItemsAccessed","RecordType":50,"UserId":"ad4471@tallstacklogistics.com","ClientIPAddress":"198.51.100.94","ClientInfoString":"Client=MSExchangeRPC","OperationProperties":\[{"Name":"MailAccessType","Valu … |
| d30293ca-336d-4490-b39d-8c29846c1d41 | 2026-09-21T13:38:26Z | 50 | MailItemsAccessed | ad4471@tallstacklogistics.com | {"CreationTime":"2026-09-21T13:38:26","Id":"d30293ca-336d-4490-b39d-8c29846c1d41","Operation":"MailItemsAccessed","RecordType":50,"UserId":"ad4471@tallstacklogistics.com","ClientIPAddress":"198.51.100.94","ClientInfoString":"Client=MSExchangeRPC","OperationProperties":\[{"Name":"MailAccessType","Valu … |
| ae494522-276f-409a-b637-26e5ac43fb5c | 2026-09-21T14:15:13Z | 50 | MailItemsAccessed | ad4471@tallstacklogistics.com | {"CreationTime":"2026-09-21T14:15:13","Id":"ae494522-276f-409a-b637-26e5ac43fb5c","Operation":"MailItemsAccessed","RecordType":50,"UserId":"ad4471@tallstacklogistics.com","ClientIPAddress":"198.51.100.94","ClientInfoString":"Client=OWA;Action=ViaProxy","OperationProperties":\[{"Name":"MailAccessType" … |
| 9a8b6dc9-e7de-4c3d-a218-a77c9379af46 | 2026-09-21T14:19:02Z | 2 | Send | dr2093@tallstacklogistics.com | {"CreationTime":"2026-09-21T14:19:02","Id":"9a8b6dc9-e7de-4c3d-a218-a77c9379af46","Operation":"Send","RecordType":2,"UserId":"dr2093@tallstacklogistics.com","ClientIPAddress":"192.0.2.10","ClientInfoString":"Client=MSExchangeRPC","AppAccessContext":{"AADSessionId":"071b9d74-f184-47b6-ba5c-e92b6a8f0c … |
| 391ffa32-954c-4689-8118-becd9e3b26a2 | 2026-09-21T14:44:34Z | 2 | Send | ad4471@tallstacklogistics.com | {"CreationTime":"2026-09-21T14:44:34","Id":"391ffa32-954c-4689-8118-becd9e3b26a2","Operation":"Send","RecordType":2,"UserId":"ad4471@tallstacklogistics.com","ClientIPAddress":"192.0.2.10","ClientInfoString":"Client=MSExchangeRPC","AppAccessContext":{"AADSessionId":"bc2c2428-2cdf-445b-83d1-d5eb1a53b4 … |
| a642ac75-9f33-4d53-9504-57be504d7852 | 2026-09-21T15:03:23Z | 50 | MailItemsAccessed | dr2093@tallstacklogistics.com | {"CreationTime":"2026-09-21T15:03:23","Id":"a642ac75-9f33-4d53-9504-57be504d7852","Operation":"MailItemsAccessed","RecordType":50,"UserId":"dr2093@tallstacklogistics.com","ClientIPAddress":"198.51.100.113","ClientInfoString":"Client=MSExchangeRPC","OperationProperties":\[{"Name":"MailAccessType","Val … |
| 9ecd0ae1-2768-436e-b3b8-ab6fd3978b18 | 2026-09-21T15:17:44Z | 6 | FileAccessed | ad4471@tallstacklogistics.com | {"CreationTime":"2026-09-21T15:17:44","Id":"9ecd0ae1-2768-436e-b3b8-ab6fd3978b18","Operation":"FileAccessed","RecordType":6,"UserId":"ad4471@tallstacklogistics.com","ClientIP":"192.0.2.10","Workload":"SharePoint","ObjectId":"https://tallstacklogistics.sharepoint.com/sites/CarrierOps/Shared … |
| 0ff669ef-f7fb-4bce-8e24-dd5c0961c0d3 | 2026-09-21T15:31:39Z | 2 | Send | ad4471@tallstacklogistics.com | {"CreationTime":"2026-09-21T15:31:39","Id":"0ff669ef-f7fb-4bce-8e24-dd5c0961c0d3","Operation":"Send","RecordType":2,"UserId":"ad4471@tallstacklogistics.com","ClientIPAddress":"192.0.2.10","ClientInfoString":"Client=MSExchangeRPC","AppAccessContext":{"AADSessionId":"bc2c2428-2cdf-445b-83d1-d5eb1a53b4 … |
| d352db1b-8d1a-4665-ae2b-408a37833584 | 2026-09-21T16:17:53Z | 2 | Send | ad4471@tallstacklogistics.com | {"CreationTime":"2026-09-21T16:17:53","Id":"d352db1b-8d1a-4665-ae2b-408a37833584","Operation":"Send","RecordType":2,"UserId":"ad4471@tallstacklogistics.com","ClientIPAddress":"192.0.2.10","ClientInfoString":"Client=MSExchangeRPC","AppAccessContext":{"AADSessionId":"bc2c2428-2cdf-445b-83d1-d5eb1a53b4 … |
| 177a9241-a9d5-4733-8315-e05a6bb2e439 | 2026-09-21T17:02:34Z | 50 | MailItemsAccessed | dr2093@tallstacklogistics.com | {"CreationTime":"2026-09-21T17:02:34","Id":"177a9241-a9d5-4733-8315-e05a6bb2e439","Operation":"MailItemsAccessed","RecordType":50,"UserId":"dr2093@tallstacklogistics.com","ClientIPAddress":"198.51.100.113","ClientInfoString":"Client=MSExchangeRPC","OperationProperties":\[{"Name":"MailAccessType","Val … |
| 6138dd64-e597-4d69-9654-325ac7586d4b | 2026-09-21T18:20:21Z | 6 | FileAccessed | dr2093@tallstacklogistics.com | {"CreationTime":"2026-09-21T18:20:21","Id":"6138dd64-e597-4d69-9654-325ac7586d4b","Operation":"FileAccessed","RecordType":6,"UserId":"dr2093@tallstacklogistics.com","ClientIP":"192.0.2.10","Workload":"SharePoint","ObjectId":"https://tallstacklogistics.sharepoint.com/sites/CarrierOps/Shared … |
| 316111ce-bbd0-44aa-8352-d31b0d100794 | 2026-09-21T19:20:49Z | 50 | MailItemsAccessed | ad4471@tallstacklogistics.com | {"CreationTime":"2026-09-21T19:20:49","Id":"316111ce-bbd0-44aa-8352-d31b0d100794","Operation":"MailItemsAccessed","RecordType":50,"UserId":"ad4471@tallstacklogistics.com","ClientIPAddress":"198.51.100.94","ClientInfoString":"Client=MSExchangeRPC","OperationProperties":\[{"Name":"MailAccessType","Valu … |
| de163928-871f-42ba-8849-feaac0408a3f | 2026-09-21T19:23:02Z | 50 | MailItemsAccessed | dr2093@tallstacklogistics.com | {"CreationTime":"2026-09-21T19:23:02","Id":"de163928-871f-42ba-8849-feaac0408a3f","Operation":"MailItemsAccessed","RecordType":50,"UserId":"dr2093@tallstacklogistics.com","ClientIPAddress":"198.51.100.113","ClientInfoString":"Client=OWA;Action=ViaProxy","OperationProperties":\[{"Name":"MailAccessType … |
| e69e05d7-d65d-4800-8d39-db6a5c6d77c4 | 2026-09-21T19:33:23Z | 50 | MailItemsAccessed | ad4471@tallstacklogistics.com | {"CreationTime":"2026-09-21T19:33:23","Id":"e69e05d7-d65d-4800-8d39-db6a5c6d77c4","Operation":"MailItemsAccessed","RecordType":50,"UserId":"ad4471@tallstacklogistics.com","ClientIPAddress":"198.51.100.94","ClientInfoString":"Client=OWA;Action=ViaProxy","OperationProperties":\[{"Name":"MailAccessType" … |
| 7e6a9e0a-a052-4535-91c5-3386b3522134 | 2026-09-21T20:14:37Z | 50 | MailItemsAccessed | dr2093@tallstacklogistics.com | {"CreationTime":"2026-09-21T20:14:37","Id":"7e6a9e0a-a052-4535-91c5-3386b3522134","Operation":"MailItemsAccessed","RecordType":50,"UserId":"dr2093@tallstacklogistics.com","ClientIPAddress":"198.51.100.113","ClientInfoString":"Client=OWA;Action=ViaProxy","OperationProperties":\[{"Name":"MailAccessType … |
| a287afeb-5151-42df-bae8-1fad05a42c1b | 2026-09-22T12:29:57Z | 2 | Send | dr2093@tallstacklogistics.com | {"CreationTime":"2026-09-22T12:29:57","Id":"a287afeb-5151-42df-bae8-1fad05a42c1b","Operation":"Send","RecordType":2,"UserId":"dr2093@tallstacklogistics.com","ClientIPAddress":"192.0.2.10","ClientInfoString":"Client=MSExchangeRPC","AppAccessContext":{"AADSessionId":"071b9d74-f184-47b6-ba5c-e92b6a8f0c … |
| 8eef3018-f7b8-41c3-b84d-9e5e2cba05dd | 2026-09-22T12:39:28Z | 50 | MailItemsAccessed | dr2093@tallstacklogistics.com | {"CreationTime":"2026-09-22T12:39:28","Id":"8eef3018-f7b8-41c3-b84d-9e5e2cba05dd","Operation":"MailItemsAccessed","RecordType":50,"UserId":"dr2093@tallstacklogistics.com","ClientIPAddress":"192.0.2.10","ClientInfoString":"Client=MSExchangeRPC","OperationProperties":\[{"Name":"MailAccessType","Value": … |
| 71b1b0eb-c5d7-4c56-b330-bfe59edb61a1 | 2026-09-22T12:54:59Z | 6 | FileAccessed | dr2093@tallstacklogistics.com | {"CreationTime":"2026-09-22T12:54:59","Id":"71b1b0eb-c5d7-4c56-b330-bfe59edb61a1","Operation":"FileAccessed","RecordType":6,"UserId":"dr2093@tallstacklogistics.com","ClientIP":"192.0.2.10","Workload":"SharePoint","ObjectId":"https://tallstacklogistics.sharepoint.com/sites/CarrierOps/Shared … |
| 2bfc9276-24bb-4433-bb64-e727ced58f94 | 2026-09-22T13:40:36Z | 6 | FileAccessed | ad4471@tallstacklogistics.com | {"CreationTime":"2026-09-22T13:40:36","Id":"2bfc9276-24bb-4433-bb64-e727ced58f94","Operation":"FileAccessed","RecordType":6,"UserId":"ad4471@tallstacklogistics.com","ClientIP":"192.0.2.10","Workload":"SharePoint","ObjectId":"https://tallstacklogistics.sharepoint.com/sites/CarrierOps/Shared … |
| d21c5bc8-f602-445c-b61a-664cba5ca46a | 2026-09-22T14:06:18Z | 2 | Send | ad4471@tallstacklogistics.com | {"CreationTime":"2026-09-22T14:06:18","Id":"d21c5bc8-f602-445c-b61a-664cba5ca46a","Operation":"Send","RecordType":2,"UserId":"ad4471@tallstacklogistics.com","ClientIPAddress":"192.0.2.10","ClientInfoString":"Client=MSExchangeRPC","AppAccessContext":{"AADSessionId":"bc2c2428-2cdf-445b-83d1-d5eb1a53b4 … |
| 60cff125-67f6-4c66-be7c-b95599b9738a | 2026-09-22T14:17:43Z | 2 | Send | ad4471@tallstacklogistics.com | {"CreationTime":"2026-09-22T14:17:43","Id":"60cff125-67f6-4c66-be7c-b95599b9738a","Operation":"Send","RecordType":2,"UserId":"ad4471@tallstacklogistics.com","ClientIPAddress":"192.0.2.10","ClientInfoString":"Client=MSExchangeRPC","AppAccessContext":{"AADSessionId":"bc2c2428-2cdf-445b-83d1-d5eb1a53b4 … |
| c822dc76-fe3b-4e05-b9d1-590cd9c64a06 | 2026-09-22T15:00:11Z | 2 | Send | dr2093@tallstacklogistics.com | {"CreationTime":"2026-09-22T15:00:11","Id":"c822dc76-fe3b-4e05-b9d1-590cd9c64a06","Operation":"Send","RecordType":2,"UserId":"dr2093@tallstacklogistics.com","ClientIPAddress":"192.0.2.10","ClientInfoString":"Client=MSExchangeRPC","AppAccessContext":{"AADSessionId":"071b9d74-f184-47b6-ba5c-e92b6a8f0c … |
| 65d6d756-3be0-48c7-889e-ccd97ad98365 | 2026-09-22T15:03:31Z | 6 | FileAccessed | dr2093@tallstacklogistics.com | {"CreationTime":"2026-09-22T15:03:31","Id":"65d6d756-3be0-48c7-889e-ccd97ad98365","Operation":"FileAccessed","RecordType":6,"UserId":"dr2093@tallstacklogistics.com","ClientIP":"192.0.2.10","Workload":"SharePoint","ObjectId":"https://tallstacklogistics.sharepoint.com/sites/CarrierOps/Shared … |
| f093f06c-80a7-452b-b661-d1cb05a65460 | 2026-09-22T15:39:59Z | 50 | MailItemsAccessed | dr2093@tallstacklogistics.com | {"CreationTime":"2026-09-22T15:39:59","Id":"f093f06c-80a7-452b-b661-d1cb05a65460","Operation":"MailItemsAccessed","RecordType":50,"UserId":"dr2093@tallstacklogistics.com","ClientIPAddress":"192.0.2.10","ClientInfoString":"Client=OWA;Action=ViaProxy","OperationProperties":\[{"Name":"MailAccessType","V … |
| 645eef95-fa58-4e49-9727-901fc08aefb2 | 2026-09-22T16:26:43Z | 50 | MailItemsAccessed | dr2093@tallstacklogistics.com | {"CreationTime":"2026-09-22T16:26:43","Id":"645eef95-fa58-4e49-9727-901fc08aefb2","Operation":"MailItemsAccessed","RecordType":50,"UserId":"dr2093@tallstacklogistics.com","ClientIPAddress":"192.0.2.10","ClientInfoString":"Client=MSExchangeRPC","OperationProperties":\[{"Name":"MailAccessType","Value": … |
| 1aec37f6-3803-4b33-afad-e583a9eb931f | 2026-09-22T16:58:38Z | 50 | MailItemsAccessed | ad4471@tallstacklogistics.com | {"CreationTime":"2026-09-22T16:58:38","Id":"1aec37f6-3803-4b33-afad-e583a9eb931f","Operation":"MailItemsAccessed","RecordType":50,"UserId":"ad4471@tallstacklogistics.com","ClientIPAddress":"192.0.2.10","ClientInfoString":"Client=OWA;Action=ViaProxy","OperationProperties":\[{"Name":"MailAccessType","V … |
| 455758b9-9725-4259-8f07-25eaec2fcb61 | 2026-09-22T17:10:02Z | 50 | MailItemsAccessed | dr2093@tallstacklogistics.com | {"CreationTime":"2026-09-22T17:10:02","Id":"455758b9-9725-4259-8f07-25eaec2fcb61","Operation":"MailItemsAccessed","RecordType":50,"UserId":"dr2093@tallstacklogistics.com","ClientIPAddress":"192.0.2.10","ClientInfoString":"Client=OWA;Action=ViaProxy","OperationProperties":\[{"Name":"MailAccessType","V … |
| 2be1d903-0af0-47d9-a4f5-3be6ff8ea3c5 | 2026-09-22T17:33:16Z | 2 | Send | ad4471@tallstacklogistics.com | {"CreationTime":"2026-09-22T17:33:16","Id":"2be1d903-0af0-47d9-a4f5-3be6ff8ea3c5","Operation":"Send","RecordType":2,"UserId":"ad4471@tallstacklogistics.com","ClientIPAddress":"192.0.2.10","ClientInfoString":"Client=MSExchangeRPC","AppAccessContext":{"AADSessionId":"bc2c2428-2cdf-445b-83d1-d5eb1a53b4 … |
| e8e9035a-bfdd-4d08-b9d3-8ab20f6071da | 2026-09-22T17:41:37Z | 50 | MailItemsAccessed | ad4471@tallstacklogistics.com | {"CreationTime":"2026-09-22T17:41:37","Id":"e8e9035a-bfdd-4d08-b9d3-8ab20f6071da","Operation":"MailItemsAccessed","RecordType":50,"UserId":"ad4471@tallstacklogistics.com","ClientIPAddress":"192.0.2.10","ClientInfoString":"Client=MSExchangeRPC","OperationProperties":\[{"Name":"MailAccessType","Value": … |
| 6420e21c-228d-455c-ac5f-846ac34754cf | 2026-09-22T19:17:20Z | 50 | MailItemsAccessed | ad4471@tallstacklogistics.com | {"CreationTime":"2026-09-22T19:17:20","Id":"6420e21c-228d-455c-ac5f-846ac34754cf","Operation":"MailItemsAccessed","RecordType":50,"UserId":"ad4471@tallstacklogistics.com","ClientIPAddress":"192.0.2.10","ClientInfoString":"Client=OWA;Action=ViaProxy","OperationProperties":\[{"Name":"MailAccessType","V … |
| ba074328-017f-47c5-ac8c-343e24588576 | 2026-09-22T20:30:10Z | 50 | MailItemsAccessed | ad4471@tallstacklogistics.com | {"CreationTime":"2026-09-22T20:30:10","Id":"ba074328-017f-47c5-ac8c-343e24588576","Operation":"MailItemsAccessed","RecordType":50,"UserId":"ad4471@tallstacklogistics.com","ClientIPAddress":"192.0.2.10","ClientInfoString":"Client=MSExchangeRPC","OperationProperties":\[{"Name":"MailAccessType","Value": … |
| a58fe80c-3e84-41d9-aac6-88d59d558baa | 2026-09-23T12:35:46Z | 6 | FileAccessed | ad4471@tallstacklogistics.com | {"CreationTime":"2026-09-23T12:35:46","Id":"a58fe80c-3e84-41d9-aac6-88d59d558baa","Operation":"FileAccessed","RecordType":6,"UserId":"ad4471@tallstacklogistics.com","ClientIP":"192.0.2.10","Workload":"SharePoint","ObjectId":"https://tallstacklogistics.sharepoint.com/sites/CarrierOps/Shared … |
| 974a2fba-c7e4-4165-a348-f08bac453cb6 | 2026-09-23T14:14:58Z | 6 | FileAccessed | dr2093@tallstacklogistics.com | {"CreationTime":"2026-09-23T14:14:58","Id":"974a2fba-c7e4-4165-a348-f08bac453cb6","Operation":"FileAccessed","RecordType":6,"UserId":"dr2093@tallstacklogistics.com","ClientIP":"192.0.2.10","Workload":"SharePoint","ObjectId":"https://tallstacklogistics.sharepoint.com/sites/CarrierOps/Shared … |
| a08be17d-ac37-43bd-951d-5204873a7b5f | 2026-09-23T14:25:33Z | 50 | MailItemsAccessed | ad4471@tallstacklogistics.com | {"CreationTime":"2026-09-23T14:25:33","Id":"a08be17d-ac37-43bd-951d-5204873a7b5f","Operation":"MailItemsAccessed","RecordType":50,"UserId":"ad4471@tallstacklogistics.com","ClientIPAddress":"198.51.100.94","ClientInfoString":"Client=MSExchangeRPC","OperationProperties":\[{"Name":"MailAccessType","Valu … |
| a4ec4600-5de2-4694-9b45-8cf29fd4b848 | 2026-09-23T14:36:03Z | 2 | Send | ad4471@tallstacklogistics.com | {"CreationTime":"2026-09-23T14:36:03","Id":"a4ec4600-5de2-4694-9b45-8cf29fd4b848","Operation":"Send","RecordType":2,"UserId":"ad4471@tallstacklogistics.com","ClientIPAddress":"192.0.2.10","ClientInfoString":"Client=MSExchangeRPC","AppAccessContext":{"AADSessionId":"bc2c2428-2cdf-445b-83d1-d5eb1a53b4 … |
| c856af51-181b-41ba-bb00-78dde349866f | 2026-09-23T14:44:47Z | 50 | MailItemsAccessed | dr2093@tallstacklogistics.com | {"CreationTime":"2026-09-23T14:44:47","Id":"c856af51-181b-41ba-bb00-78dde349866f","Operation":"MailItemsAccessed","RecordType":50,"UserId":"dr2093@tallstacklogistics.com","ClientIPAddress":"198.51.100.113","ClientInfoString":"Client=MSExchangeRPC","OperationProperties":\[{"Name":"MailAccessType","Val … |
| bb3791ee-5020-416b-8bb6-f0dcbc646230 | 2026-09-23T15:53:55Z | 50 | MailItemsAccessed | dr2093@tallstacklogistics.com | {"CreationTime":"2026-09-23T15:53:55","Id":"bb3791ee-5020-416b-8bb6-f0dcbc646230","Operation":"MailItemsAccessed","RecordType":50,"UserId":"dr2093@tallstacklogistics.com","ClientIPAddress":"198.51.100.113","ClientInfoString":"Client=OWA;Action=ViaProxy","OperationProperties":\[{"Name":"MailAccessType … |
| 2c900eae-1440-4f9b-8f55-a282404a31bc | 2026-09-23T16:03:29Z | 2 | Send | ad4471@tallstacklogistics.com | {"CreationTime":"2026-09-23T16:03:29","Id":"2c900eae-1440-4f9b-8f55-a282404a31bc","Operation":"Send","RecordType":2,"UserId":"ad4471@tallstacklogistics.com","ClientIPAddress":"192.0.2.10","ClientInfoString":"Client=MSExchangeRPC","AppAccessContext":{"AADSessionId":"bc2c2428-2cdf-445b-83d1-d5eb1a53b4 … |
| 7f1bb582-552b-45fb-94db-1607d9f11407 | 2026-09-23T16:18:08Z | 2 | Send | ad4471@tallstacklogistics.com | {"CreationTime":"2026-09-23T16:18:08","Id":"7f1bb582-552b-45fb-94db-1607d9f11407","Operation":"Send","RecordType":2,"UserId":"ad4471@tallstacklogistics.com","ClientIPAddress":"192.0.2.10","ClientInfoString":"Client=MSExchangeRPC","AppAccessContext":{"AADSessionId":"bc2c2428-2cdf-445b-83d1-d5eb1a53b4 … |
| e3a65c5c-62c4-41e0-be26-a0a2933009f6 | 2026-09-23T16:51:55Z | 2 | Send | dr2093@tallstacklogistics.com | {"CreationTime":"2026-09-23T16:51:55","Id":"e3a65c5c-62c4-41e0-be26-a0a2933009f6","Operation":"Send","RecordType":2,"UserId":"dr2093@tallstacklogistics.com","ClientIPAddress":"192.0.2.10","ClientInfoString":"Client=MSExchangeRPC","AppAccessContext":{"AADSessionId":"071b9d74-f184-47b6-ba5c-e92b6a8f0c … |
| 9e2c8741-d2f0-4686-80f0-5bd83172e8cf | 2026-09-23T17:23:54Z | 50 | MailItemsAccessed | ad4471@tallstacklogistics.com | {"CreationTime":"2026-09-23T17:23:54","Id":"9e2c8741-d2f0-4686-80f0-5bd83172e8cf","Operation":"MailItemsAccessed","RecordType":50,"UserId":"ad4471@tallstacklogistics.com","ClientIPAddress":"198.51.100.94","ClientInfoString":"Client=OWA;Action=ViaProxy","OperationProperties":\[{"Name":"MailAccessType" … |
| 0a6b56c3-91ea-42cf-8c29-e5f36011f41e | 2026-09-23T19:53:01Z | 50 | MailItemsAccessed | ad4471@tallstacklogistics.com | {"CreationTime":"2026-09-23T19:53:01","Id":"0a6b56c3-91ea-42cf-8c29-e5f36011f41e","Operation":"MailItemsAccessed","RecordType":50,"UserId":"ad4471@tallstacklogistics.com","ClientIPAddress":"198.51.100.94","ClientInfoString":"Client=OWA;Action=ViaProxy","OperationProperties":\[{"Name":"MailAccessType" … |
| dc09cfbf-b254-45d2-92c5-ce7a088bbb34 | 2026-09-23T19:57:04Z | 50 | MailItemsAccessed | dr2093@tallstacklogistics.com | {"CreationTime":"2026-09-23T19:57:04","Id":"dc09cfbf-b254-45d2-92c5-ce7a088bbb34","Operation":"MailItemsAccessed","RecordType":50,"UserId":"dr2093@tallstacklogistics.com","ClientIPAddress":"198.51.100.113","ClientInfoString":"Client=MSExchangeRPC","OperationProperties":\[{"Name":"MailAccessType","Val … |
| d018e88d-e579-4791-997b-cb03ed41a4e2 | 2026-09-23T20:05:45Z | 50 | MailItemsAccessed | ad4471@tallstacklogistics.com | {"CreationTime":"2026-09-23T20:05:45","Id":"d018e88d-e579-4791-997b-cb03ed41a4e2","Operation":"MailItemsAccessed","RecordType":50,"UserId":"ad4471@tallstacklogistics.com","ClientIPAddress":"198.51.100.94","ClientInfoString":"Client=OWA;Action=ViaProxy","OperationProperties":\[{"Name":"MailAccessType" … |

… (the rest is in the original file)

## remit\_change\_history\_0921-1015.xlsx

[Open the file](inputs/remit_change_history_0921-1015.xlsx) · Excel workbook, 16 KB

**Sheet: remit\_changes**

| change\_id | requested\_at | entity\_type | entity\_id | old\_rtg4 | old\_acct4 | new\_rtg4 | new\_acct4 | requested\_by | channel | callback\_note | decided\_by | decided\_at | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RC-60212 | 2026-09-21 08:54:09 | CARRIER | CR-13855 | 1302 | 2499 | 0866 | 0607 | lm3951 | WEB | CB ok | ja1573 | 2026-09-21 11:38:09 | APPLIED |
| RC-60213 | 2026-09-21 09:29:56 | CARRIER | CR-12511 | 6118 | 1395 | 8321 | 9731 | wh2288 | WEB | CB ok | ad4471 | 2026-09-21 11:16:56 | APPLIED |
| RC-60214 | 2026-09-21 10:32:34 | CARRIER | CR-10630 | 5753 | 3094 | 3838 | 2784 | mk2716 | WEB | callback ok, # on file | ad4471 | 2026-09-21 10:54:34 | APPLIED |
| RC-60215 | 2026-09-21 14:04:19 | CARRIER | CR-11933 | 0644 | 1480 | 9416 | 8396 | wh2288 | WEB | CB - spouse confirmed | eh7042 | 2026-09-21 14:30:19 | APPLIED |
| RC-60216 | 2026-09-21 14:09:55 | CARRIER | CR-17499 | 1531 | 5120 | 2973 | 0094 | eh7042 | WEB | called # on file | cr3867 | 2026-09-21 15:03:55 | APPLIED |
| RC-60217 | 2026-09-21 14:38:17 | CARRIER | CR-13901 | 4573 | 6946 | 5082 | 5171 | ad4471 | WEB | CB | dr2093 | 2026-09-21 16:30:17 | APPLIED |
| RC-60218 | 2026-09-21 14:48:02 | CARRIER | CR-15656 | 5070 | 9439 | 3033 | 7048 | ds8117 | WEB | called # on file | eh7042 | 2026-09-21 16:39:02 | APPLIED |
| RC-60219 | 2026-09-22 09:28:38 | CARRIER | CR-15315 | 0126 | 9511 | 8723 | 3916 | oc6640 | WEB | CB - spouse confirmed | ad4471 | 2026-09-22 10:58:38 | APPLIED |
| RC-60220 | 2026-09-22 10:22:30 | CARRIER | CR-18471 | 5829 | 4037 | 6162 | 9230 | vt5538 | WEB | verified by phone | lm3951 | 2026-09-22 13:08:30 | APPLIED |
| RC-60221 | 2026-09-22 13:12:15 | CARRIER | CR-13074 | 8265 | 7753 | 6600 | 0725 | oc6640 | WEB | callback ok, # on file | ja1573 | 2026-09-22 14:52:15 | APPLIED |
| RC-60222 | 2026-09-22 14:39:38 | CARRIER | CR-17954 | 9980 | 0439 | 6339 | 4680 | lm3951 | WEB | verified by phone | nf4406 | 2026-09-22 15:19:38 | APPLIED |
| RC-60223 | 2026-09-22 15:06:52 | CARRIER | CR-15119 | 6540 | 9479 | 2472 | 3448 | dr2093 | WEB | CB - spouse confirmed | ad4471 | 2026-09-22 15:56:52 | APPLIED |
| RC-60224 | 2026-09-22 15:07:26 | CARRIER | CR-15272 | 3262 | 3620 | 8320 | 8476 | ds8117 | WEB | voided check rec'd + callback | ja1573 | 2026-09-22 15:49:26 | APPLIED |
| RC-60225 | 2026-09-22 15:15:17 | CARRIER | CR-15362 | 7525 | 3674 | 4242 | 0673 | ds8117 | WEB | called # on file | lm3951 | 2026-09-22 16:44:17 | APPLIED |
| RC-60226 | 2026-09-23 10:06:38 | CARRIER | CR-14553 | 4391 | 2684 | 3587 | 0717 | oc6640 | WEB | CB - spouse confirmed | ce5120 | 2026-09-23 11:39:38 | APPLIED |
| RC-60227 | 2026-09-23 10:31:13 | CARRIER | CR-14718 | 1257 | 4770 | 6419 | 2498 | lm3951 | WEB | voided check rec'd + callback | wh2288 | 2026-09-23 11:06:13 | APPLIED |
| RC-60228 | 2026-09-23 10:39:34 | CARRIER | CR-12038 | 9416 | 0912 | 7060 | 3894 | oc6640 | WEB | voided check rec'd + callback | ad4471 | 2026-09-23 11:11:34 | APPLIED |
| RC-60229 | 2026-09-23 13:11:49 | CARRIER | CR-16982 | 1992 | 0118 | 0125 | 0663 | nf4406 | WEB | verified by phone | dr2093 | 2026-09-23 15:33:49 | APPLIED |
| RC-60230 | 2026-09-23 14:26:33 | CARRIER | CR-13249 | 2940 | 6763 | 4641 | 7991 | oc6640 | WEB | called # on file | wh2288 | 2026-09-23 16:29:33 | APPLIED |
| RC-60231 | 2026-09-23 15:23:42 | CARRIER | CR-14245 | 5761 | 5440 | 2753 | 7271 | ds8117 | WEB | CB - spouse confirmed | cr3867 | 2026-09-23 15:38:42 | APPLIED |
| RC-60232 | 2026-09-24 08:51:17 | FACTOR | F-0107 | 8894 | 5846 | 1609 | 1576 | mk2716 | WEB | new NOA on file, called factor | wh2288 | 2026-09-24 09:58:17 | APPLIED |
| RC-60233 | 2026-09-24 09:02:52 | CARRIER | CR-10014 | 9840 | 9091 | 0016 | 4578 | vt5538 | WEB | called # on file | mk2716 | 2026-09-24 09:27:52 | APPLIED |
| RC-60234 | 2026-09-24 09:15:10 | CARRIER | CR-13185 | 6371 | 6990 | 6394 | 9362 | dr2093 | WEB | voided check rec'd + callback | sp9024 | 2026-09-24 09:24:10 | APPLIED |
| RC-60235 | 2026-09-24 13:35:43 | CARRIER | CR-10755 | 0575 | 4460 | 7306 | 9814 | ad4471 | WEB | called # on file | ce5120 | 2026-09-24 14:34:43 | APPLIED |
| RC-60236 | 2026-09-24 14:54:36 | CARRIER | CR-12588 | 8253 | 1236 | 7185 | 8813 | ce5120 | WEB | voided check rec'd + callback | rg1178 | 2026-09-24 15:44:36 | APPLIED |
| RC-60237 | 2026-09-24 15:10:04 | CARRIER | CR-12840 | 2265 | 3741 | 1365 | 6579 | nf4406 | WEB | callback ok, # on file | oc6640 | 2026-09-24 16:32:04 | APPLIED |
| RC-60238 | 2026-09-24 15:13:25 | CARRIER | CR-16067 | 9265 | 6276 | 3674 | 6733 | eh7042 | WEB | CB ok | cr3867 | 2026-09-24 15:41:25 | APPLIED |
| RC-60239 | 2026-09-24 15:16:39 | CARRIER | CR-12013 | 2903 | 1013 | 0441 | 8769 | nf4406 | WEB | callback done, spoke w/ owner | cr3867 | 2026-09-24 16:37:39 | APPLIED |
| RC-60240 | 2026-09-25 09:02:08 | CARRIER | CR-14815 | 4353 | 4483 | 3850 | 0543 | ad4471 | WEB | CB | ce5120 | 2026-09-25 11:32:08 | APPLIED |
| RC-60241 | 2026-09-25 10:17:32 | CARRIER | CR-16622 | 2707 | 4995 | 6311 | 7164 | ds8117 | WEB | CB - spouse confirmed | ja1573 | 2026-09-25 10:51:32 | APPLIED |
| RC-60242 | 2026-09-25 13:18:07 | CARRIER | CR-17749 | 7079 | 0223 | 3707 | 9471 | ce5120 | WEB | callback done, spoke w/ owner | mk2716 | 2026-09-25 14:29:07 | APPLIED |
| RC-60243 | 2026-09-25 13:56:42 | CARRIER | CR-14096 | 8622 | 9640 | 6052 | 0083 | ad4471 | WEB | voided check rec'd + callback | cr3867 | 2026-09-25 14:20:42 | APPLIED |
| RC-60244 | 2026-09-25 15:41:42 | CARRIER | CR-11283 | 1951 | 7085 | 8887 | 2772 | vt5538 | WEB | CB - spouse confirmed | dr2093 | 2026-09-25 16:14:42 | APPLIED |
| RC-60245 | 2026-09-28 13:34:25 | CARRIER | CR-12552 | 5197 | 0573 | 8735 | 7346 | ad4471 | WEB | called # on file | oc6640 | 2026-09-28 14:54:25 | APPLIED |
| RC-60246 | 2026-09-28 13:35:17 | CARRIER | CR-16469 | 3918 | 9487 | 0956 | 2223 | ce5120 | WEB | CB | oc6640 | 2026-09-28 14:29:17 | APPLIED |
| RC-60247 | 2026-09-28 13:36:19 | CARRIER | CR-12309 | 4925 | 1999 | 7479 | 0952 | ce5120 | WEB | voided check rec'd + callback | ds8117 | 2026-09-28 14:30:19 | APPLIED |
| RC-60248 | 2026-09-28 15:21:05 | CARRIER | CR-14394 | 6407 | 2083 | 8150 | 2235 | dr2093 | WEB | called # on file | wh2288 | 2026-09-28 15:47:05 | APPLIED |
| RC-60249 | 2026-09-29 09:02:29 | CARRIER | CR-18017 | 9732 | 4190 | 3119 | 5144 | oc6640 | WEB | called # on file | sp9024 | 2026-09-29 09:08:29 | APPLIED |
| RC-60250 | 2026-09-29 09:02:53 | CARRIER | CR-11522 | 9831 | 3420 | 5393 | 5332 | ds8117 | WEB | verified by phone | ja1573 | 2026-09-29 11:15:53 | APPLIED |
| RC-60251 | 2026-09-29 09:10:08 | CARRIER | CR-16810 | 3917 | 7564 | 6762 | 3076 | wh2288 | WEB | callback ok, # on file | cr3867 | 2026-09-29 11:27:08 | APPLIED |
| RC-60252 | 2026-09-29 09:11:04 | CARRIER | CR-18594 | 0565 | 1323 | 4592 | 0349 | nf4406 | WEB | CB ok | cr3867 | 2026-09-29 10:04:04 | APPLIED |
| RC-60253 | 2026-09-29 10:30:05 | CARRIER | CR-14812 | 3248 | 1820 | 1499 | 1866 | nf4406 | WEB | called # on file | ad4471 | 2026-09-29 10:38:05 | APPLIED |
| RC-60254 | 2026-09-30 08:58:52 | CARRIER | CR-11109 | 7352 | 6475 | 9140 | 7596 | wh2288 | WEB | callback done, spoke w/ owner | ja1573 | 2026-09-30 09:45:52 | APPLIED |
| RC-60255 | 2026-09-30 09:41:39 | CARRIER | CR-11239 | 2669 | 1832 | 3840 | 7171 | nf4406 | WEB | callback done, spoke w/ owner | rg1178 | 2026-09-30 11:34:39 | APPLIED |
| RC-60256 | 2026-09-30 10:12:50 | CARRIER | CR-13607 | 7826 | 0027 | 8450 | 1513 | nf4406 | WEB | CB - spouse confirmed | dr2093 | 2026-09-30 10:54:50 | APPLIED |
| RC-60257 | 2026-09-30 10:35:54 | CARRIER | CR-18116 | 8411 | 9134 | 0580 | 7366 | eh7042 | WEB | CB ok | ja1573 | 2026-09-30 11:04:54 | APPLIED |
| RC-60258 | 2026-09-30 13:21:53 | CARRIER | CR-11421 | 9877 | 1071 | 2781 | 3379 | oc6640 | WEB | verified by phone | ad4471 | 2026-09-30 13:32:53 | APPLIED |
| RC-60259 | 2026-10-01 10:22:10 | CARRIER | CR-15764 | 4901 | 6271 | 1464 | 6928 | oc6640 | WEB | CB | eh7042 | 2026-10-01 11:45:10 | APPLIED |
| RC-60260 | 2026-10-01 14:24:03 | CARRIER | CR-15731 | 5759 | 2825 | 3618 | 8814 | dr2093 | WEB | called # on file | ja1573 | 2026-10-01 15:43:03 | APPLIED |
| RC-60261 | 2026-10-01 14:38:21 | CARRIER | CR-11350 | 7456 | 4722 | 8042 | 6430 | nf4406 | WEB | callback done, spoke w/ owner | cr3867 | 2026-10-01 15:16:21 | APPLIED |
| RC-60262 | 2026-10-01 14:43:46 | FACTOR | F-0126 | 2655 | 5240 | 8434 | 1859 | ja1573 | WEB | NOA update rec'd | nf4406 | 2026-10-01 16:15:46 | APPLIED |
| RC-60263 | 2026-10-02 09:04:44 | CARRIER | CR-13672 | 4415 | 0853 | 6646 | 1612 | ad4471 | WEB | callback done, spoke w/ owner | wh2288 | 2026-10-02 09:17:44 | APPLIED |
| RC-60264 | 2026-10-02 09:05:48 | CARRIER | CR-18854 | 8528 | 3216 | 3595 | 8276 | sp9024 | WEB | voided check rec'd + callback | lm3951 | 2026-10-02 11:11:48 | APPLIED |
| RC-60265 | 2026-10-02 09:17:16 | CARRIER | CR-18270 | 3855 | 4268 | 9296 | 0693 | wh2288 | WEB | voided check rec'd + callback | ad4471 | 2026-10-02 11:40:16 | APPLIED |
| RC-60266 | 2026-10-02 09:26:42 | CARRIER | CR-17567 | 0142 | 1400 | 7740 | 1806 | oc6640 | WEB | verified by phone | sp9024 | 2026-10-02 10:28:42 | APPLIED |
| RC-60267 | 2026-10-02 09:37:54 | CARRIER | CR-16621 | 8156 | 0015 | 4268 | 7464 | dr2093 | WEB | CB | lm3951 | 2026-10-02 10:18:54 | APPLIED |
| RC-60268 | 2026-10-02 09:58:51 | CARRIER | CR-15462 | 3116 | 9653 | 6252 | 9228 | ce5120 | WEB | callback ok, # on file | vt5538 | 2026-10-02 11:11:51 | APPLIED |
| RC-60269 | 2026-10-02 10:18:26 | CARRIER | CR-14013 | 7020 | 7731 | 1029 | 1004 | ds8117 | WEB | CB - spouse confirmed | ad4471 | 2026-10-02 12:51:26 | APPLIED |
| RC-60270 | 2026-10-02 10:39:46 | CARRIER | CR-11865 | 7247 | 1322 | 3313 | 0969 | ad4471 | WEB | voided check rec'd + callback | vt5538 | 2026-10-02 13:29:46 | APPLIED |

… (73 more rows in the original file)

## reported\_phish\_2026-10-06.eml

[Open the file](inputs/reported_phish_2026-10-06.eml) · email, 2 KB

```
From: Alexis Davis <ad4471@tallstacklogistics.com>
To: as6091@tallstacklogistics.com, br4483@tallstacklogistics.com, ce5120@tallstacklogistics.com, dr2093@tallstacklogistics.com, ds8117@tallstacklogistics.com, eh7042@tallstacklogistics.com, ej2364@tallstacklogistics.com, gk3278@tallstacklogistics.com, hb6215@tallstacklogistics.com, hd5806@tallstacklogistics.com, ik5074@tallstacklogistics.com, jl6052@tallstacklogistics.com, kp7719@tallstacklogistics.com, lm3951@tallstacklogistics.com, nf4406@tallstacklogistics.com, pd4129@tallstacklogistics.com, qm9157@tallstacklogistics.com, rg1178@tallstacklogistics.com, sp9024@tallstacklogistics.com, tb3384@tallstacklogistics.com, vt5538@tallstacklogistics.com, wc7720@tallstacklogistics.com, yn8803@tallstacklogistics.com, zo2951@tallstacklogistics.com
Date: Tue, 06 Oct 2026 13:05:11 +0000
Subject: Updated remit-to policy - please review before Friday

Hi all,

Ravi's team updated the remit-to policy after last month's audit. Everyone who
touches carrier setup or payments has to read it and acknowledge before Friday.

Open document: https://tlstk-sharedoc-view.com/d/8c41/remit-to-policy-v3

It will ask you to sign in again. That is normal for protected files.

Thanks,
Alexis

Alexis Davis
Carrier Setup | Tallstack Logistics | Cincinnati, OH
```
