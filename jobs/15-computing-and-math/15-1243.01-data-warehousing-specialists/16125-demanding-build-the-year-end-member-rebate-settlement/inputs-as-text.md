# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 10\_quarterly\_advance.sql

[Open the file](inputs/10_quarterly_advance.sql) · SQL code, 1 KB

```
-- 10_quarterly_advance.sql
-- Quarterly rebate advance, one row per member per supplier.  A. Burns 2024-08, last change 2025-09-12
-- Params: program_year, quarter (Q1|Q2|Q3), q_from, q_to (q_to is the first day AFTER the quarter), as_of
-- Run:    python run_rules.py --db sacriver_dw.db --set program_year=2026 --set quarter=Q3 ^
--             --set q_from=2025-12-01 --set q_to=2026-03-01 --set as_of=2026-03-20 10_quarterly_advance.sql
-- No advance is paid on Q4 or on Ozark Crest. Rates: rule_advance_rate.

DELETE FROM fact_advance
 WHERE program_year = {{program_year}} AND quarter = '{{quarter}}' AND status = 'DRAFT';

INSERT INTO fact_advance (program_year, quarter, supplier_id, member_id, purchases, advance_amount, status)
SELECT {{program_year}}, '{{quarter}}', p.supplier_id, s.member_id,
       ROUND(SUM(p.ext_amount), 2),
       ROUND(SUM(p.ext_amount) * r.rate, 2),
       'DRAFT'
  FROM fact_purchase p
  JOIN dim_store s ON s.store_key = p.store_key
  JOIN dim_item  i ON i.item_key  = p.item_key
  JOIN rule_advance_rate r ON r.supplier_id = p.supplier_id
                          AND r.eff_from <= '{{q_from}}' AND '{{q_from}}' < r.eff_to
 WHERE p.doc_date >= '{{q_from}}' AND p.doc_date < '{{q_to}}'
   AND p.load_date <= '{{as_of}}'
   AND i.program_class = 'STD'
 GROUP BY p.supplier_id, s.member_id
HAVING SUM(p.ext_amount) > 0;
```

## Board\_Minutes\_2026-01-20.pdf

[Open the file](inputs/Board_Minutes_2026-01-20.pdf) · PDF, 3 KB

```
Sac River Dealers Cooperative. Board minutes, January 20, 2026
Page 1
Minutes of the Board of Directors
Sac River Dealers Cooperative. Regular meeting, Tuesday, January 20, 2026, 6:00 p.m., cooperative office, Springfield.
Present: Barbara Wheeler (chair), Dennis Rose, Deepa Porter (secretary). Staff: Donna Reed, Julia Ortega,
Pedro Cunningham. Guest: Isabella Dean, CPA.
1. Minutes and reports
Minutes of November 18 approved as sent. Donna reported 34 members and 46 locations. The Urbana store
moved from Pomme de Terre Farm Supply to Finley Valley Feed on December 1, and the paperwork is
complete.
2. Supplier programs
Pedro reviewed Kinzer Amendment 1, signed December 9. Better rates on the second and third steps from
January 1. No action needed.
3. Member minimum
Discussion of smaller stores that buy mostly feed and get little from the growth fund. Donna presented
figures at 1.25%, 1.50% and 1.75%.
Motion 26-03 (Rose, second Porter): Starting with program year 2026, each member in good standing on
May 31 will receive a total rebate for the program year, from all six supplier programs together and after
retention, of at least 1.50% of its total qualifying purchases from all six for that year. A member that falls short
will be paid a top-up with the year-end settlement. Top-ups come out of that year's retention and from no
other source. Carried 3-0.
Julia asked what counts as the total rebate. The Board's answer: the rebate on that year's purchases only.
Corrections to an earlier year and supplier deductions for a member's past-due account do not count either
way.
4. Audit
Isabella will start fieldwork the week of August 10. She asked that the settlement be supported by invoice
detail and not by a spreadsheet alone.
5. Other business
Spring meeting set for March 14 at the fairgrounds. Adjourned 7:25 p.m.
Deepa Porter, Secretary. Approved March 17, 2026.
```

## Board\_Minutes\_2026-05-19.pdf

[Open the file](inputs/Board_Minutes_2026-05-19.pdf) · PDF, 3 KB

```
Sac River Dealers Cooperative. Board minutes, May 19, 2026
Page 1
Minutes of the Board of Directors
Sac River Dealers Cooperative. Regular meeting, Tuesday, May 19, 2026, 6:00 p.m., cooperative office, Springfield.
Present: Barbara Wheeler (chair), Dennis Rose, Deepa Porter (secretary). Staff: Donna Reed, Julia Ortega,
Rosa Morgan, Pedro Cunningham.
1. Minutes and reports
Minutes of March 17 approved as sent.
2. Membership
Rosa reported that Turnback Creek Feed withdrew effective February 28. Lawrence County Farm Store took
over the Miller location on March 1. Osage Prairie Supply is selling its El Dorado Springs location to Cedar
County Ranch & Home. Closing is set for June 8.
Motion 26-07 (Porter, second Rose): Approve the El Dorado Springs transfer on closing. Carried 3-0.
3. Budget for 2026-27
Julia presented the operating budget of $611,400. It is balanced with $12,000.00 of retention from program
year 2026.
Motion 26-08 (Rose, second Porter): Adopt the 2026-27 budget. The Treasurer is to move $12,000.00 of
program year 2026 retention to the operating account on July 1. Carried 3-0.
4. Supplier programs
Pedro expects Hartsell, Kinzer, Ozark Crest, Bluestem and Marlow to pay by mid-June. Tallgrass has told
him to expect theirs near the end of August, the same as last year.
5. Data systems
Abebe Burns finishes his contract on May 29. Donna will move the warehouse work in-house. Julia wants the
year-end settlement out of her spreadsheet and into the warehouse this year.
6. Other business
Next meeting Tuesday, July 21. Adjourned 7:40 p.m.
Deepa Porter, Secretary. Draft, not yet approved.
```

## Marlow\_remittance\_advice\_2026-06-17.eml

[Open the file](inputs/Marlow_remittance_advice_2026-06-17.eml) · email, 1 KB

```
From: Pedro Cunningham <pcunningham@sacriverdealers.coop>
To: Julia Ortega <jortega@sacriverdealers.coop>
Date: Wed, 17 Jun 2026 15:42:08 -0500
Subject: FW: Marlow Hardware Distributing - remittance advice R0026304

Julia,

Marlow's deposit hit today and it's short. Billings is the past-due account.
I asked about the second deduction and all they would say is that it came out
of a program review and isn't tied to any one dealer. I'm still after them
for the backup, but I wouldn't count on seeing that money.

Pedro

---------- Forwarded message ----------
From: Dealer Programs <dealerprograms@marlowhdw.example>
To: pcunningham@sacriverdealers.coop
Date: Wed, 17 Jun 2026 10:05:51 -0500
Subject: Remittance advice R0026304

Marlow Hardware Distributing, Tulsa, OK
REMITTANCE ADVICE R0026304                          Date 06/17/2026
Payee: Sac River Dealers Cooperative                Method: ACH

Dealer group rebate, program year ending 05/31/2026       29,055.53
Less: past-due balance, acct 4471
      Billings Hardware & Feed, Billings MO               -1,184.60
Less: program review adjustment, group                    -1,912.37
                                                         ----------
Amount paid                                               25,958.56

Credits issued after 05/31/2025 on 2024-25 invoices
are shown on separate line, ref R0026304-P                    -3.17
```

## README\_warehouse.txt

[Open the file](inputs/README_warehouse.txt) · text, 3 KB

```
SAC RIVER DEALERS COOPERATIVE - WAREHOUSE NOTES
sacriver_dw.db (SQLite 3)                     A. Burns, last updated 2026-05-27

The warehouse is one file. Suppliers send purchase files through the week and
everything is loaded on Friday. The latest load_date in fact_purchase tells you
how current a copy is. Take a copy before you run anything that writes.

TABLES

dim_member        One row per member (owner). withdrawn_date is the last day of
                  membership, blank if active.

dim_store         One row per location per owner. store_no is the permanent
                  location number. store_key changes when the location changes
                  hands. eff_from is the first day, eff_to is the day AFTER the
                  last day. is_current = 1 is the owner as of the latest load.

dim_item          One row per SKU per program class, same date convention.

fact_purchase     One row per invoice or credit line.
                    doc_type         INV or CRM
                    doc_date         date on the supplier's document
                    invoice_no       the supplier's own number. Two suppliers can
                                     use the same number.
                    orig_invoice_no  on a credit, the invoice being credited, when
                                     the supplier gives it. Same supplier, same
                                     SKU. A SKU appears once on an invoice.
                    ext_amount       dollars before freight, negative on credits
                    freight_amount   freight billed on the line
                    load_date        Friday it was loaded
                  store_key and item_key are looked up at load using doc_date.

fact_advance      Quarterly advances, one row per member per supplier.
                  DRAFT when the script has run. Julia sets POSTED, with the date
                  and check number, when the checks go out. VOID is a check that
                  was stopped. The replacement is a new row.

fact_supplier_remittance
                  Money received. remit_type CY is the rebate for the program
                  year shown. PYA is the supplier taking back rebate on credits
                  it issued after it closed that year.

fact_settlement   Year-end settlement, one row per member per supplier. Loaded
                  from Julia's workbook for program year 2025. It had a cut-off
                  of 2025-06-20, and Tallgrass was settled in September with a
                  cut-off of 2025-09-05. Same DRAFT and POSTED meaning.

rule_advance_rate Advance rates by supplier and date.

HOW WE DO THINGS

- Rates, limits and dates live in rule_ tables with eff_from, eff_to and
  authority. They do not go in the SQL.
- Scripts are numbered in run order. 10-19 advances, 20-79 settlement,
  80-89 posting.
- POSTED rows are never updated or deleted.
- Add tables if you need them. Do not change or drop columns in the ones above.
  Julia's reports read them.
- Scripts run with run_rules.py (Python 3, standard library only). It is what is
  on Julia's machine.
```

## Rebate\_Distribution\_Policy\_F-7.docx

[Open the file](inputs/Rebate_Distribution_Policy_F-7.docx) · Word document, 37 KB

#### Rebate Distribution Policy

Sac River Dealers Cooperative, Springfield, Missouri  
Policy F-7. Adopted by the Board May 20, 2025. Replaces F-7 of May 21, 2024. In force from the program year that began June 1, 2025.

##### 1. What this covers

The Cooperative buys through supplier programs on behalf of its members. Suppliers pay rebates to the Cooperative, and the Cooperative passes them on. This policy says how each member's amount is worked out and paid.

The program year runs June 1 through May 31 and is named for the year it ends in. Program year 2026 is June 1, 2025 through May 31, 2026.

##### 2. Qualifying purchases

Qualifying purchases are invoice amounts before freight, less credits. Items in a class that the supplier's program terms leave out do not qualify.

A credit is a change to the invoice it refers to, not a purchase of its own. A credit that carries no invoice number stands on its own date.

The year-end settlement uses every invoice and credit loaded to the warehouse by the cut-off date. The Treasurer sets the cut-off date, normally the third Friday in June.

##### 3. Whose purchases they are

A purchase belongs to the member that owned the location on the invoice date. That member is paid the rebate on it.

##### 4. Rates

Rates come from the supplier's program terms. Some suppliers count volume in their own way to set a rate. Where they do, the program terms decide the rate and section 3 still decides who is paid.

##### 5. Retention

The Cooperative keeps 10% of each member's rebate under each program to pay for its operations, unless the program terms do not allow it.

Rebate is rounded to the cent once for each member and program. Retention is then worked out on the rounded rebate and rounded to the cent. Half a cent rounds up. When a fixed amount is divided among members, the shares have to add back to that amount exactly.

##### 6. Paying from cash received

The settlement is paid from money the supplier has sent for that program year. A program whose money has not arrived by the cut-off date is settled when it does arrive.

If a supplier sends less than the members' rebates add up to, every member's rebate under that program is reduced in the same proportion, before retention. The exception is a deduction the supplier makes for one named member's account. That deduction is charged to that member's settlement, dollar for dollar, and does not reduce anyone's rebate.

If a supplier sends more than the members' rebates add up to, the extra stays in the supplier clearing account until the supplier takes it back or confirms it. It is not paid out and it is not retention.

##### 7. Advances

Members receive advances after the first, second and third quarters. An advance is deducted when the program it was paid on is settled.

##### 8. Closed years

Once the Treasurer posts a settlement it is not changed. If a later invoice or credit changes what a closed year would have paid a member, the difference, after retention, is added to or taken from that member's next settlement.

##### 9. Payment

Each member gets one payment for the net of all programs, adjustments and deductions. A net amount under \$25.00 is carried to the member's next payment. If the net is owed to the Cooperative, it is carried against the member's next payment. A member that has withdrawn is billed instead.

##### 10. Members that withdraw

A member that withdraws is settled on its purchases through the withdrawal date. It does not share in a growth fund, or in any benefit the Board limits to members in good standing.

##### 11. Records

Any member may ask for the invoices, credits and rates behind any figure in its settlement, for the current year or a closed one. The Cooperative answers within ten days.

Rates, retention and exceptions are set by the Board or by signed program terms. The date and source of each is kept with it.

## Settlement\_2024-25.xlsx

[Open the file](inputs/Settlement_2024-25.xlsx) · Excel workbook, 13 KB

**Sheet: Settlement 7-11-2025**

| Sac River Dealers Cooperative |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Year-end rebate settlement, program year 2025 (June 1, 2024 to May 31, 2025) |   |   |   |   |   |   |   |   |
| Member no. | Member | HFM rebate after retention | KWG rebate after retention | BSS rebate after retention | MHW rebate after retention | Total after retention | Less advances paid | Paid 7/11/2025 |
| 1003 | Wheeler's Feed &amp; Supply, Inc. | 3366.12 | 1663.22 | 1638.49 | 2144.79 | 8812.62 | -3379.43 | 5433.19 |
| 1006 | Rose Farm &amp; Home LLC | 2157.99 | 1103.34 | 931.95 | 1562.92 | 5756.2 | -2421.34 | 3334.86 |
| 1009 | Pomme de Terre Farm Supply, Inc. | 7368.13 | 2113.45 | 1780.51 | 2490.98 | 13753.1 | -4737.1 | 9015.97 |
| 1012 | Finley Valley Feed LLC | 8248.88 | 2699.21 | 1988.32 | 4220.13 | 17156.5 | -5472.62 | 11683.9 |
| 1014 | Buffalo Ranch Store LLC | 737.94 | 611.52 | 298.38 | 498.4 | 2146.24 | -1422.98 | 723.26 |
| 1017 | Niangua Valley Ag Supply | 2420.33 | 1099.96 | 1118.98 | 1714.19 | 6353.46 | -2631.92 | 3721.54 |
| 1018 | Porter Mercantile Co. | 797.98 | 545.25 | 276.02 | 481.88 | 2101.13 | -1415.7 | 685.43 |
| 1021 | Wright County Feed &amp; Seed | 823.97 | 654.88 | 313.04 | 612.58 | 2404.47 | -1564 | 840.47 |
| 1023 | Howell Valley Farm Center, Inc. | 5659.32 | 2133.24 | 3348.92 | 2536.87 | 13678.4 | -4444.51 | 9233.84 |
| 1026 | Aurora Feed &amp; Hardware | 592.91 | 441.78 | 213.51 | 436.62 | 1684.82 | -1153.16 | 531.66 |
| 1027 | Monett Stockman's Supply LLC | 3311.2 | 1411.92 | 1283.14 | 1792.91 | 7799.17 | -3166.7 | 4632.47 |
| 1030 | Lawrence County Farm Store | 462.57 | 483.36 | 245.44 | 490.25 | 1681.62 | -1066 | 615.62 |
| 1033 | Cedar County Ranch &amp; Home | 659.48 | 442.68 | 259.01 | 463.68 | 1824.85 | -1184.61 | 640.24 |
| 1034 | Osage Prairie Supply, Inc. | 3732.8 | 1670.57 | 1435.76 | 1910.68 | 8749.81 | -3727.39 | 5022.42 |
| 1038 | Dade County Feed Company | 550.21 | 338.52 | 178.58 | 342.03 | 1409.34 | -964.77 | 444.57 |
| 1041 | Clear Creek Farm &amp; Garden LLC | 660.56 | 478.63 | 285.78 | 468.76 | 1893.73 | -1222.82 | 670.91 |
| 1042 | Billings Hardware &amp; Feed | 397.66 | 285.7 | 169.6 | 251.3 | 1104.26 | -760 | 344.26 |
| 1045 | Seymour Farmers Supply | 520.27 | 349.75 | 207.22 | 353.76 | 1431 | -894.52 | 536.48 |
| 1047 | Big Piney Farm &amp; Home | 571.62 | 396.36 | 252.14 | 359.19 | 1579.31 | -1049.82 | 529.49 |
| 1050 | Salem Feed &amp; Fence LLC | 667.92 | 434.2 | 225.12 | 451.89 | 1779.13 | -1212.06 | 567.07 |
| 1052 | Boone Ridge Farm Supply | 2283.55 | 1104.88 | 1086.36 | 1547.19 | 6021.98 | -2466.86 | 3555.12 |
| 1055 | Kings River Feed &amp; Hardware | 659.75 | 433.35 | 283.18 | 463.99 | 1840.27 | -1229.06 | 611.21 |
| 1058 | Twin Lakes Ranch Supply, Inc. | 838.45 | 647.62 | 333.17 | 568.15 | 2387.39 | -1563.82 | 823.57 |
| 1061 | Crawford County Ag LLC | 747.32 | 511.22 | 279.38 | 508 | 2045.92 | -1368.34 | 677.58 |
| 1062 | Marmaton Farm &amp; Home | 734.23 | 495.59 | 312.83 | 444.19 | 1986.84 | -1353.35 | 633.49 |
| 1066 | Cabin Creek Stock &amp; Feed | 642.52 | 444.08 | 249.64 | 384.52 | 1720.76 | -1141.13 | 579.63 |
| 1069 | Neosho River Supply LLC | 624.39 | 461.59 | 232.59 | 411.81 | 1730.38 | -1137.53 | 592.85 |
| 1071 | Theodosia Country Store | 270.86 | 216.57 | 108.11 | 195.92 | 791.46 | -529.73 | 261.73 |
| 1074 | Turnback Creek Feed, Inc. | 597.7 | 473.72 | 274.47 | 462.91 | 1808.8 | -1190.2 | 618.6 |
| 1077 | Swan Creek Farm Supply | 396.28 | 311.28 | 195.43 | 307.42 | 1210.41 | -835.98 | 374.43 |
| 1080 | Crane Feed &amp; Lumber | 331.43 | 284.74 | 172.39 | 258.97 | 1047.53 | -697.38 | 350.15 |
| 1083 | Bennett Spring Farm &amp; Ranch LLC | 285.48 | 244.83 | 130.76 | 201.6 | 862.67 | -537.72 | 324.95 |
| 1085 | Long Lane Feed &amp; Saddle | 258.84 | 189.18 | 101.02 | 172.04 | 721.08 | -478.28 | 242.8 |
|   | Total | 52378.7 | 25176.2 | 20209.2 | 29510.5 | 127275 | -58420.8 | 68853.8 |

**Sheet: Tallgrass 9-12-2025**

| Sac River Dealers Cooperative |   |   |   |   |   |
|---|---|---|---|---|---|
| Tallgrass rebate, program year 2025 |   |   |   |   |   |
| Member no. | Member | TLP rebate after retention | Total after retention | Less advances paid | Paid 9/12/2025 |
| 1003 | Wheeler's Feed &amp; Supply, Inc. | 669.11 | 669.11 | -187.73 | 481.38 |
| 1006 | Rose Farm &amp; Home LLC | 582.69 | 582.69 | -199.9 | 382.79 |
| 1009 | Pomme de Terre Farm Supply, Inc. | 870.1 | 870.1 | -378.01 | 492.09 |
| 1012 | Finley Valley Feed LLC | 1100.84 | 1100.84 | -392.9 | 707.94 |
| 1014 | Buffalo Ranch Store LLC | 287.1 | 287.1 | -61.3 | 225.8 |
| 1017 | Niangua Valley Ag Supply | 628.15 | 628.15 | -238.41 | 389.74 |
| 1018 | Porter Mercantile Co. | 322.3 | 322.3 | -102.5 | 219.8 |
| 1021 | Wright County Feed &amp; Seed | 418.84 | 418.84 | -197.51 | 221.33 |
| 1023 | Howell Valley Farm Center, Inc. | 685.31 | 685.31 | -317.97 | 367.34 |
| 1026 | Aurora Feed &amp; Hardware | 343.01 | 343.01 | -114.86 | 228.15 |
| 1027 | Monett Stockman's Supply LLC | 640.68 | 640.68 | -210.47 | 430.21 |
| 1030 | Lawrence County Farm Store | 371.56 | 371.56 | -157.73 | 213.83 |
| 1033 | Cedar County Ranch &amp; Home | 236.32 | 236.32 | -46.69 | 189.63 |
| 1034 | Osage Prairie Supply, Inc. | 859.65 | 859.65 | -282.17 | 577.48 |
| 1038 | Dade County Feed Company | 186.5 | 186.5 | -71.99 | 114.51 |
| 1041 | Clear Creek Farm &amp; Garden LLC | 291.31 | 291.31 | -88.08 | 203.23 |
| 1042 | Billings Hardware &amp; Feed | 158.12 | 158.12 | -58.38 | 99.74 |
| 1045 | Seymour Farmers Supply | 90.94 | 90.94 | -38 | 52.94 |
| 1047 | Big Piney Farm &amp; Home | 154.1 | 154.1 | -72.58 | 81.52 |
| 1050 | Salem Feed &amp; Fence LLC | 281.56 | 281.56 | -37.88 | 243.68 |
| 1052 | Boone Ridge Farm Supply | 456.16 | 456.16 | -125.59 | 330.57 |
| 1055 | Kings River Feed &amp; Hardware | 217.21 | 217.21 | -89.76 | 127.45 |
| 1058 | Twin Lakes Ranch Supply, Inc. | 314.15 | 314.15 | -108.49 | 205.66 |
| 1061 | Crawford County Ag LLC | 428.33 | 428.33 | -169.7 | 258.63 |
| 1062 | Marmaton Farm &amp; Home | 226.53 | 226.53 | -105.45 | 121.08 |
| 1066 | Cabin Creek Stock &amp; Feed | 154.76 | 154.76 | -114.64 | 40.12 |
| 1069 | Neosho River Supply LLC | 237.87 | 237.87 | -79.55 | 158.32 |
| 1071 | Theodosia Country Store | 200.81 | 200.81 | -148.74 | 52.07 |
| 1074 | Turnback Creek Feed, Inc. | 192.12 | 192.12 | -69.56 | 122.56 |
| 1077 | Swan Creek Farm Supply | 138.32 | 138.32 | -20.86 | 117.46 |
| 1080 | Crane Feed &amp; Lumber | 117.52 | 117.52 | -49.18 | 68.34 |
| 1083 | Bennett Spring Farm &amp; Ranch LLC | 129 | 129 | -14.95 | 114.05 |
| 1085 | Long Lane Feed &amp; Saddle | 194.13 | 194.13 | -114.16 | 79.97 |
|   | Total | 12185.1 | 12185.1 | -4465.69 | 7719.41 |

## Supplier\_Program\_Terms\_2025-26\_rev3.pdf

[Open the file](inputs/Supplier_Program_Terms_2025-26_rev3.pdf) · PDF, 11 KB

```
--- page 1 of 7 ---
Supplier Program Terms 2025-26, rev. 3, 2/11/2026
Page 1
Supplier Program Terms, 2025-26
Sac River Dealers Cooperative. Compiled by Pedro Cunningham from the signed program letters. Revision 3, February 11,
2026.
One page per supplier, with the working terms of each signed letter. The letters themselves are in the
supplier files. Unless a page says otherwise, the 2024-25 terms were the same.
"Member" is the owner of one or more locations. "Qualifying purchases" are as in Policy F-7, less the item
classes named on the page. Class codes are the ones in the warehouse item table.
Code
Supplier
Program
Classes left out
Pays
HFM
Hartsell Feed Mills
Volume rebate
MED
June
KWG
Kinzer Wire & Gate
Step rebate
None
June
OCA
Ozark Crest Animal Health
Growth fund
None
June
TLP
Tallgrass Lawn & Power
Flat rebate
GOV
Within 90 days of year-end
BSS
Bluestem Seed
Volume rebate
TRT
June
MHW
Marlow Hardware
Volume rebate
CLO
June

--- page 2 of 7 ---
Supplier Program Terms 2025-26, rev. 3, 2/11/2026
Page 2
HFM Hartsell Feed Mills, Inc., Carthage, MO
Letter of April 14, 2025. Contact: dealer programs desk. Account group SRDC.
Rebate
Qualifying purchases for the program year
Rate
Under $100,000
1.00%
$100,000 to $249,999.99
1.75%
$250,000 to $499,999.99
2.50%
$500,000 and over
3.25%
The rate level is set by ownership on May 31. Add up the qualifying purchases of every location a member
owns on May 31, using each location's whole program year, including any months before that member
owned it. The level reached sets the rate for those locations.
The rate applies from the first dollar to all of a location's qualifying purchases for the program year,
whichever member they were billed to.
Other terms
Medicated feed (class MED) is left out of both volume and rebate. The item's class on the invoice date
governs.
Bulk orders under 3 tons carry a drop charge, billed as freight. Pallet returns are handled on a separate
account and do not appear on purchase invoices.
Hartsell prepares its rebate statement from invoices and credits issued through May 31. Credits it issues
later against the year are taken back on the following year's statement.

--- page 3 of 7 ---
Supplier Program Terms 2025-26, rev. 3, 2/11/2026
Page 3
KWG Kinzer Wire & Gate Co., Fort Smith, AR
Letter of May 2, 2025, and Amendment 1 of December 9, 2025.
Rebate
Step (program-year purchases)
Invoices thru 12/31/2025
Invoices from 1/1/2026
First $40,000
2.00%
2.00%
Next $60,000
3.00%
3.50%
Over $100,000
4.00%
5.00%
Each rate is paid only on the dollars inside its step. A member's purchases fill the steps in invoice-date order
across all locations billed to it.
Amendment 1. The higher rates in the right-hand column apply to invoices dated January 1, 2026 or later.
The steps do not start over on January 1. The 2024-25 rates were those in the left-hand column for the full
year.
Other terms
Truckload gate and panel orders ship prepaid. Other orders are billed freight, shown on its own line of the
invoice. Minimum order $750.
Kinzer prepares its statement from invoices and credits issued through May 31. Later credits are taken back
on the following year's statement.

--- page 4 of 7 ---
Supplier Program Terms 2025-26, rev. 3, 2/11/2026
Page 4
OCA Ozark Crest Animal Health, Joplin, MO
Letter of May 28, 2025. New for 2025-26. There was no Ozark Crest program in 2024-25.
Growth fund
Ozark Crest pays the Cooperative a fixed growth fund of $36,000.00 for program year 2026. The whole fund
is to be paid through to members. The Cooperative may not keep any part of it.
The fund is divided among members in good standing on May 31, 2026, in proportion to each member's
growth in dollars.
Growth is the member's 2025-26 qualifying purchases less its base. The base is 2024-25 qualifying
purchases, and it stays with the location. If a location changed hands during 2025-26, each owner takes the
location's base for the same dates one year earlier as the dates it owned the location.
Add up growth and decline across all of a member's locations. A member whose total is zero or less gets no
share. A location with no purchases from Ozark Crest in 2024-25 is left out altogether.
Limit. No member's share may be more than 12% of the fund. Amounts over the limit go to the other sharing
members in proportion to their growth.
Other terms
Biologicals ship Monday through Wednesday only. Short-dated product may be returned within 30 days for
credit. No quarterly advance is paid on this program because the amounts are not known until year-end.

--- page 5 of 7 ---
Supplier Program Terms 2025-26, rev. 3, 2/11/2026
Page 5
TLP Tallgrass Lawn & Power, Inc., Emporia, KS
Letter of March 3, 2024, two-year term.
Rebate
3.00% of qualifying purchases, from the first dollar. There is no volume requirement.
Government bid units (class GOV) are left out.
Tallgrass pays within 90 days of May 31. Payment for 2024-25 was received August 27, 2025.
Other terms
Floor plan interest is between Tallgrass and the member. Warranty parts are supplied at no charge and are
not invoiced.

--- page 6 of 7 ---
Supplier Program Terms 2025-26, rev. 3, 2/11/2026
Page 6
BSS Bluestem Seed Company, Marshall, MO
Letter of May 12, 2025.
Rebate
Schedule A: 2024-25
Rate
Schedule B: 2025-26
Rate
Under $25,000
2.00%
Under $30,000
2.00%
$25,000 to $59,999.99
4.00%
$30,000 to $74,999.99
4.50%
$60,000 and over
6.00%
$75,000 and over
6.50%
The level is set by the qualifying purchases that belong to the member for the program year. The rate applies
from the first dollar.
Seed treatment (class TRT) is left out.
Returns
Unopened spring seed may be returned through July 10 for full credit. Bluestem credits returns against the
original invoice.
Bluestem prepares its rebate statement from invoices and credits issued through May 31. Credits it issues
later against the year are taken back on the following year's statement.

--- page 7 of 7 ---
Supplier Program Terms 2025-26, rev. 3, 2/11/2026
Page 7
MHW Marlow Hardware Distributing, Tulsa, OK
Letter of April 30, 2025.
Rebate
Member's qualifying purchases for the program year
Rate
Under $50,000
1.50%
$50,000 to $124,999.99
2.50%
$125,000 and over
3.50%
The level is set by the qualifying purchases that belong to the member for the program year. The rate applies
from the first dollar.
Closeout items (class CLO) are left out. Marlow moves items to closeout during the year. The item's class on
the invoice date governs.
Other terms
Marlow may deduct a member's past-due account balance from the rebate it pays the Cooperative, and will
name the member on its remittance advice.
Marlow prepares its statement from invoices and credits issued through May 31. Later credits are taken back
on the following year's statement.
Freight is included in the price. There is no separate freight line.
```

## run\_rules.py

[Open the file](inputs/run_rules.py) · Python code, 2 KB

```
"""run_rules.py - run rule scripts against the warehouse.

    python run_rules.py --db sacriver_dw.db --set program_year=2026 [--set name=value ...] file1.sql [file2.sql ...]

Files run in the order given, as one transaction. If any file fails, everything is
rolled back and the warehouse is left the way it was.

{{name}} in a script is replaced with the value from --set.

A. Burns 2024-08
"""
import argparse
import re
import sqlite3
import sys


def render(sql, params, fname):
    def sub(m):
        key = m.group(1)
        if key not in params:
            sys.exit(f"{fname}: no value given for {{{{{key}}}}}")
        return params[key]
    return re.sub(r"\{\{(\w+)\}\}", sub, sql)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", required=True)
    ap.add_argument("--set", action="append", default=[], metavar="name=value")
    ap.add_argument("files", nargs="+")
    a = ap.parse_args()
    params = dict(s.split("=", 1) for s in a.set)

    scripts = [(f, render(open(f, encoding="utf-8").read(), params, f)) for f in a.files]

    con = sqlite3.connect(a.db)
    con.execute("PRAGMA foreign_keys = ON")
    cur = con.cursor()
    cur.execute("BEGIN")
    try:
        for fname, sql in scripts:
            print("running", fname)
            cur.executescript(sql)
        con.commit()
        print("done")
    except Exception as e:
        con.rollback()
        print("FAILED, rolled back:", e)
        sys.exit(1)
    finally:
        con.close()


if __name__ == "__main__":
    main()
```

## sacriver\_dw.db

[Open the file](inputs/sacriver_dw.db) · SQLite database, 1.5 MB

**Table: dim\_supplier** (6 rows)

| supplier\_id | supplier\_name | city | state |
|---|---|---|---|
| HFM | Hartsell Feed Mills, Inc. | Carthage | MO |
| KWG | Kinzer Wire &amp; Gate Co. | Fort Smith | AR |
| OCA | Ozark Crest Animal Health | Joplin | MO |
| TLP | Tallgrass Lawn &amp; Power, Inc. | Emporia | KS |
| BSS | Bluestem Seed Company | Marshall | MO |
| MHW | Marlow Hardware Distributing | Tulsa | OK |

**Table: dim\_member** (34 rows)

| member\_id | member\_name | city | state | joined\_date | withdrawn\_date |
|---|---|---|---|---|---|
| 1003 | Wheeler's Feed &amp; Supply, Inc. | Bolivar | MO | 1998-06-01 |   |
| 1006 | Rose Farm &amp; Home LLC | Marshfield | MO | 2001-06-01 |   |
| 1009 | Pomme de Terre Farm Supply, Inc. | Hermitage | MO | 2003-06-01 |   |
| 1012 | Finley Valley Feed LLC | Ozark | MO | 1999-06-01 |   |
| 1014 | Buffalo Ranch Store LLC | Buffalo | MO | 2006-06-01 |   |
| 1017 | Niangua Valley Ag Supply | Lebanon | MO | 2002-06-01 |   |
| 1018 | Porter Mercantile Co. | Ava | MO | 1998-06-01 |   |
| 1021 | Wright County Feed &amp; Seed | Mountain Grove | MO | 2005-06-01 |   |
| 1023 | Howell Valley Farm Center, Inc. | West Plains | MO | 2000-06-01 |   |
| 1026 | Aurora Feed &amp; Hardware | Aurora | MO | 2004-06-01 |   |
| 1027 | Monett Stockman's Supply LLC | Monett | MO | 2008-06-01 |   |
| 1030 | Lawrence County Farm Store | Mount Vernon | MO | 2007-06-01 |   |
| 1033 | Cedar County Ranch &amp; Home | Stockton | MO | 2009-06-01 |   |
| 1034 | Osage Prairie Supply, Inc. | Nevada | MO | 2010-06-01 |   |
| 1038 | Dade County Feed Company | Greenfield | MO | 2003-06-01 |   |

… (19 more rows in the original file)

**Table: dim\_store** (49 rows)

| store\_key | store\_no | store\_name | state | member\_id | eff\_from | eff\_to | is\_current |
|---|---|---|---|---|---|---|---|
| 2001 | 101 | Bolivar | MO | 1003 | 2019-01-01 | 9999-12-31 | 1 |
| 2002 | 102 | Humansville | MO | 1003 | 2019-01-01 | 9999-12-31 | 1 |
| 2003 | 103 | Fair Play | MO | 1003 | 2019-01-01 | 9999-12-31 | 1 |
| 2004 | 106 | Marshfield | MO | 1006 | 2019-01-01 | 9999-12-31 | 1 |
| 2005 | 107 | Conway | MO | 1006 | 2019-01-01 | 9999-12-31 | 1 |
| 2006 | 110 | Hermitage | MO | 1009 | 2019-01-01 | 9999-12-31 | 1 |
| 2007 | 111 | Wheatland | MO | 1009 | 2019-01-01 | 9999-12-31 | 1 |
| 2008 | 117 | Urbana | MO | 1009 | 2019-01-01 | 2025-12-01 | 0 |
| 2009 | 120 | Ozark | MO | 1012 | 2019-01-01 | 9999-12-31 | 1 |
| 2010 | 121 | Nixa | MO | 1012 | 2019-01-01 | 9999-12-31 | 1 |
| 2011 | 124 | Buffalo | MO | 1014 | 2019-01-01 | 9999-12-31 | 1 |
| 2012 | 128 | Lebanon | MO | 1017 | 2019-01-01 | 9999-12-31 | 1 |
| 2013 | 129 | Phillipsburg | MO | 1017 | 2019-01-01 | 9999-12-31 | 1 |
| 2014 | 131 | Ava | MO | 1018 | 2019-01-01 | 9999-12-31 | 1 |
| 2015 | 133 | Mountain Grove | MO | 1021 | 2019-01-01 | 9999-12-31 | 1 |

… (34 more rows in the original file)

**Table: dim\_item** (55 rows)

| item\_key | sku | supplier\_id | item\_desc | program\_class | eff\_from | eff\_to |
|---|---|---|---|---|---|---|
| 501 | H1012 | HFM | 12% Sweet Horse Feed 50# | STD | 2019-01-01 | 9999-12-31 |
| 502 | H1014 | HFM | 14% Cattle Creep Pellet 50# | STD | 2019-01-01 | 9999-12-31 |
| 503 | H1020 | HFM | 20% Range Cube 50# | STD | 2019-01-01 | 9999-12-31 |
| 504 | H1116 | HFM | 16% Layer Crumble 50# | STD | 2019-01-01 | 9999-12-31 |
| 505 | H1138 | HFM | 38% Protein Tub 200# | STD | 2019-01-01 | 9999-12-31 |
| 506 | H1160 | HFM | Grower Ration Bulk Ton | STD | 2019-01-01 | 9999-12-31 |
| 507 | H1165 | HFM | Finisher Ration Bulk Ton | STD | 2019-01-01 | 9999-12-31 |
| 508 | H1210 | HFM | Goat Developer 16% 50# | STD | 2019-01-01 | 9999-12-31 |
| 509 | H1801 | HFM | CTC 4G Crumble 50# | MED | 2019-01-01 | 9999-12-31 |
| 510 | H1804 | HFM | Calf Starter B-90 50# | MED | 2019-01-01 | 9999-12-31 |
| 511 | H1330 | HFM | Mineral Block w/ Fly Control 33# | STD | 2019-01-01 | 2026-02-01 |
| 512 | H1330 | HFM | Mineral Block w/ Fly Control 33# | MED | 2026-02-01 | 9999-12-31 |
| 513 | K-BW4 | KWG | Barbed Wire 4pt 1320' | STD | 2019-01-01 | 9999-12-31 |
| 514 | K-WW47 | KWG | Woven Wire 47in 330' | STD | 2019-01-01 | 9999-12-31 |
| 515 | K-TP6 | KWG | T-Post 6ft 1.25# | STD | 2019-01-01 | 9999-12-31 |

… (40 more rows in the original file)

**Table: fact\_purchase** (17,211 rows)

| purchase\_id | supplier\_id | store\_key | item\_key | doc\_type | invoice\_no | invoice\_line | doc\_date | orig\_invoice\_no | qty | ext\_amount | freight\_amount | load\_date |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 300001 | BSS | 2036 | 541 | INV | 30261 | 1 | 2024-06-04 |   | 1 | 224.75 | 0 | 2024-06-07 |
| 300002 | BSS | 2036 | 536 | INV | 30261 | 2 | 2024-06-04 |   | 2 | 124.2 | 0 | 2024-06-07 |
| 300003 | HFM | 2036 | 505 | INV | 718201 | 1 | 2024-06-03 |   | 23 | 2267.8 | 0 | 2024-06-07 |
| 300004 | HFM | 2036 | 503 | INV | 718201 | 2 | 2024-06-03 |   | 185 | 2099.75 | 37.23 | 2024-06-07 |
| 300005 | HFM | 2005 | 505 | INV | 718202 | 1 | 2024-06-03 |   | 5 | 493 | 11.64 | 2024-06-07 |
| 300006 | HFM | 2005 | 508 | INV | 718202 | 2 | 2024-06-03 |   | 42 | 587.16 | 13.52 | 2024-06-07 |
| 300007 | HFM | 2005 | 510 | INV | 718202 | 3 | 2024-06-03 |   | 51 | 1012.35 | 22.46 | 2024-06-07 |
| 300008 | HFM | 2039 | 505 | INV | 718203 | 1 | 2024-06-03 |   | 15 | 1479 | 37.33 | 2024-06-07 |
| 300009 | HFM | 2039 | 503 | INV | 718203 | 2 | 2024-06-03 |   | 214 | 2428.9 | 0 | 2024-06-07 |
| 300010 | HFM | 2044 | 504 | INV | 718204 | 1 | 2024-06-03 |   | 61 | 777.14 | 25.2 | 2024-06-07 |
| 300011 | HFM | 2044 | 507 | INV | 718204 | 2 | 2024-06-03 |   | 2 | 549.5 | 15.65 | 2024-06-07 |
| 300012 | HFM | 2044 | 505 | INV | 718204 | 3 | 2024-06-03 |   | 4 | 394.4 | 10.86 | 2024-06-07 |
| 300013 | HFM | 2038 | 504 | INV | 718205 | 1 | 2024-06-03 |   | 127 | 1617.98 | 0 | 2024-06-07 |
| 300014 | HFM | 2038 | 506 | INV | 718205 | 2 | 2024-06-03 |   | 6 | 1719 | 39.14 | 2024-06-07 |
| 300015 | HFM | 2038 | 507 | INV | 718205 | 3 | 2024-06-03 |   | 6 | 1648.5 | 24.96 | 2024-06-07 |

… (17,196 more rows in the original file)

**Table: fact\_advance** (988 rows)

| advance\_id | program\_year | quarter | supplier\_id | member\_id | purchases | advance\_amount | status | paid\_date | check\_no |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 2025 | Q1 | BSS | 1003 | 6211.5 | 124.23 | POSTED | 2024-09-27 | 5211 |
| 2 | 2025 | Q1 | BSS | 1006 | 3575.75 | 71.52 | POSTED | 2024-09-27 | 5212 |
| 3 | 2025 | Q1 | BSS | 1009 | 8575.2 | 171.5 | POSTED | 2024-09-27 | 5213 |
| 4 | 2025 | Q1 | BSS | 1012 | 7332.85 | 146.66 | POSTED | 2024-09-27 | 5214 |
| 5 | 2025 | Q1 | BSS | 1014 | 2856.8 | 57.14 | POSTED | 2024-09-27 | 5215 |
| 6 | 2025 | Q1 | BSS | 1017 | 5446.5 | 108.93 | POSTED | 2024-09-27 | 5216 |
| 7 | 2025 | Q1 | BSS | 1018 | 1152.7 | 23.05 | POSTED | 2024-09-27 | 5217 |
| 8 | 2025 | Q1 | BSS | 1021 | 2467.2 | 49.34 | POSTED | 2024-09-27 | 5218 |
| 9 | 2025 | Q1 | BSS | 1023 | 10361.2 | 207.22 | POSTED | 2024-09-27 | 5219 |
| 10 | 2025 | Q1 | BSS | 1026 | 2397.2 | 47.94 | POSTED | 2024-09-27 | 5220 |
| 11 | 2025 | Q1 | BSS | 1027 | 5201.9 | 104.04 | POSTED | 2024-09-27 | 5221 |
| 12 | 2025 | Q1 | BSS | 1030 | 2376.7 | 47.53 | POSTED | 2024-09-27 | 5222 |
| 13 | 2025 | Q1 | BSS | 1033 | 1677.1 | 33.54 | POSTED | 2024-09-27 | 5223 |
| 14 | 2025 | Q1 | BSS | 1034 | 6831.35 | 136.63 | POSTED | 2024-09-27 | 5224 |
| 15 | 2025 | Q1 | BSS | 1038 | 1620.7 | 32.41 | POSTED | 2024-09-27 | 5225 |

… (973 more rows in the original file)

**Table: fact\_supplier\_remittance** (14 rows)

| remittance\_id | program\_year | supplier\_id | remit\_type | received\_date | amount | supplier\_ref | memo |
|---|---|---|---|---|---|---|---|
| 1 | 2025 | HFM | CY | 2025-06-11 | 58258.6 | HFM-RB-0611 |   |
| 2 | 2025 | KWG | CY | 2025-06-13 | 28018.1 | KW 25-0418 |   |
| 3 | 2025 | BSS | CY | 2025-06-17 | 22739 | BSC/25/077 |   |
| 4 | 2025 | MHW | CY | 2025-06-18 | 32792.7 | R0025591 |   |
| 5 | 2025 | TLP | CY | 2025-08-27 | 13598.6 | TG-REB-25-31 |   |
| 6 | 2026 | HFM | CY | 2026-06-10 | 63428.9 | HFM-RB-0688 |   |
| 7 | 2025 | HFM | PYA | 2026-06-10 | -61.52 | HFM-RB-0688 | 2024-25 credits issued after 5/31/25 |
| 8 | 2026 | OCA | CY | 2026-06-12 | 36000 | OC-GF-2026-07 | Growth fund 2025-26 |
| 9 | 2026 | KWG | CY | 2026-06-12 | 33817.9 | KW 26-0433 |   |
| 10 | 2025 | KWG | PYA | 2026-06-12 | -44.54 | KW 26-0433 | 2024-25 credits issued after 5/31/25 |
| 11 | 2026 | BSS | CY | 2026-06-16 | 27000.3 | BSC/26/081 |   |
| 12 | 2025 | BSS | PYA | 2026-06-16 | -2516.08 | BSC/26/081 | 2024-25 credits issued after 5/31/25 |
| 13 | 2026 | MHW | CY | 2026-06-17 | 25958.6 | R0026304 | Short - see advice 6/17 |
| 14 | 2025 | MHW | PYA | 2026-06-17 | -3.18 | R0026304 | 2024-25 credits issued after 5/31/25 |

**Table: fact\_settlement** (165 rows)

| settlement\_id | program\_year | member\_id | supplier\_id | qualifying\_purchases | gross\_rebate | retention | net\_rebate | advances\_applied | status | posted\_date |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2025 | 1003 | HFM | 213721 | 3740.13 | 374.01 | 3366.12 | 1518.8 | POSTED | 2025-07-11 |
| 2 | 2025 | 1006 | HFM | 137016 | 2397.77 | 239.78 | 2157.99 | 1053.99 | POSTED | 2025-07-11 |
| 3 | 2025 | 1009 | HFM | 327472 | 8186.81 | 818.68 | 7368.13 | 2469.3 | POSTED | 2025-07-11 |
| 4 | 2025 | 1012 | HFM | 366617 | 9165.42 | 916.54 | 8248.88 | 2762.8 | POSTED | 2025-07-11 |
| 5 | 2025 | 1014 | HFM | 81993.5 | 819.93 | 81.99 | 737.94 | 657.08 | POSTED | 2025-07-11 |
| 6 | 2025 | 1017 | HFM | 153672 | 2689.26 | 268.93 | 2420.33 | 1186.14 | POSTED | 2025-07-11 |
| 7 | 2025 | 1018 | HFM | 88664.7 | 886.65 | 88.67 | 797.98 | 663.4 | POSTED | 2025-07-11 |
| 8 | 2025 | 1021 | HFM | 91552.3 | 915.52 | 91.55 | 823.97 | 696.76 | POSTED | 2025-07-11 |
| 9 | 2025 | 1023 | HFM | 251525 | 6288.13 | 628.81 | 5659.32 | 1990.27 | POSTED | 2025-07-11 |
| 10 | 2025 | 1026 | HFM | 65878.7 | 658.79 | 65.88 | 592.91 | 487.17 | POSTED | 2025-07-11 |
| 11 | 2025 | 1027 | HFM | 210235 | 3679.11 | 367.91 | 3311.2 | 1597.3 | POSTED | 2025-07-11 |
| 12 | 2025 | 1030 | HFM | 51396.5 | 513.97 | 51.4 | 462.57 | 371.88 | POSTED | 2025-07-11 |
| 13 | 2025 | 1033 | HFM | 73275.8 | 732.76 | 73.28 | 659.48 | 512.33 | POSTED | 2025-07-11 |
| 14 | 2025 | 1034 | HFM | 237003 | 4147.56 | 414.76 | 3732.8 | 1783.11 | POSTED | 2025-07-11 |
| 15 | 2025 | 1038 | HFM | 61135.3 | 611.35 | 61.14 | 550.21 | 475.95 | POSTED | 2025-07-11 |

… (150 more rows in the original file)

**Table: rule\_advance\_rate** (6 rows)

| supplier\_id | rate | eff\_from | eff\_to | authority |
|---|---|---|---|---|
| HFM | 0.01 | 2024-06-01 | 9999-12-31 | Board 2024-05-21 |
| KWG | 0.015 | 2024-06-01 | 9999-12-31 | Board 2024-05-21 |
| TLP | 0.02 | 2024-06-01 | 9999-12-31 | Board 2024-05-21 |
| BSS | 0.02 | 2024-06-01 | 9999-12-31 | Board 2024-05-21 |
| MHW | 0.01 | 2024-06-01 | 2025-06-01 | Board 2024-05-21 |
| MHW | 0.012 | 2025-06-01 | 9999-12-31 | Board 2025-05-20 |
