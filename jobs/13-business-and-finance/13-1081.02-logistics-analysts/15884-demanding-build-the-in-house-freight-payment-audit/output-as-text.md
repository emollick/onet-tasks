# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## AP\_Import\_2026-07-16.csv

[Open the file](output/AP_Import_2026-07-16.csv) · CSV table, 1 KB

| vendor\_id | invoice\_no | invoice\_date | shipment\_id | billed\_amount | pay\_amount | gl\_code | adj\_code | run\_date |
|---|---|---|---|---|---|---|---|---|
| V-10112 | 4178821065 | 2026-06-11 | SH26-1270 | 801.77 | 801.77 | 6110 | 00 | 2026-07-16 |
| V-10112 | 4178820775 | 2026-06-09 | SH26-1265 | 920.79 | 473.21 | 6110 | 10 | 2026-07-16 |
| V-10112 | 4178819868 | 2026-06-02 | SH26-1254 | 1707.24 | 1505.08 | 6110 | 10 | 2026-07-16 |
| V-10112 | 4178821238 | 2026-06-15 | SH26-1276 | 938.59 | 938.59 | 6110 | 00 | 2026-07-16 |
| V-10112 | 4178820072 | 2026-06-04 | SH26-1258 | 1082.77 | 1082.77 | 6110 | 00 | 2026-07-16 |
| V-10112 | 4178821170 | 2026-06-12 | SH26-1272 | 743.16 | 663.16 | 6110 | 30 | 2026-07-16 |
| V-10112 | 4178820417 | 2026-06-08 | SH26-1261 | 1119.93 | 1119.93 | 6110 | 00 | 2026-07-16 |
| V-10388 | YV-4496 | 2026-06-22 | SH26-1283 | 2451.56 | 2143.28 | 6110 | 10 | 2026-07-16 |
| V-10388 | YV-4492 | 2026-06-18 | SH26-1279 | 1570.58 | 1570.58 | 6110 | 00 | 2026-07-16 |
| V-10388 | YV-4501 | 2026-06-26 | SH26-1290 | 1519.43 | 1389.43 | 6110 | 30 | 2026-07-16 |
| V-10388 | YV-4497 | 2026-06-24 | SH26-1287 | 1107.55 | 1107.55 | 6110 | 00 | 2026-07-16 |
| V-10388 | YV-4504 | 2026-06-30 | SH26-1297 | 1068.91 | 1068.91 | 6110 | 00 | 2026-07-16 |
| V-10140 | 604119502 | 2026-06-18 | SH26-1281 | 956.34 | 860.16 | 6110 | 90 | 2026-07-16 |
| V-10140 | 604119445 | 2026-06-17 | SH26-1278 | 790.96 | 790.96 | 6110 | 00 | 2026-07-16 |
| V-10140 | 604119551 | 2026-06-19 | SH26-1282 | 749.14 | 749.14 | 6110 | 00 | 2026-07-16 |
| V-10140 | 604119830C | 2026-06-29 | SH26-1289 | 731.91 | 731.91 | 6110 | 00 | 2026-07-16 |
| V-10140 | 604119265 | 2026-06-18 | SH26-1277 | 686.36 | 578.02 | 6110 | 90 | 2026-07-16 |
| V-10140 | 604120050 | 2026-06-30 | SH26-1299 | 541.06 | 541.06 | 6110 | 00 | 2026-07-16 |
| V-10140 | 604111132B | 2026-06-22 | SH26-1032 | 331.09 | 331.09 | 6110 | 00 | 2026-07-16 |
| TRL | 19 |   |   |   | 18446.60 |   |   |   |

## Freight\_Audit\_Workbook.xlsx

[Open the file](output/Freight_Audit_Workbook.xlsx) · Excel workbook, 2.1 MB

**Sheet: Start\_Here**

| Freight audit and pay workbook |   |   |
|---|---|---|
| Briar Creek Playworks, Inc. Loaded with the July 13, 2026 queue for the July 16 run. Live formulas only. No macros and no links to other files. |   |   |
| For each run |   |   |
| 1 | Save a copy | Save the last run under its run date (FIN-07 section 8), then work in a new copy. |
| 2 | Archive the log | Copy Dispute\_Log columns A to P and paste values into Dispute\_Archive. Add the date sent and the reply there. |
| 3 | Record what was paid | Copy each paid invoice row from In\_Invoices to the next empty row of In\_Paid. Fill in paid date, paid amount and payment reference (columns AB to AD) and put the vendor id that was paid in column A. The duplicate check depends on this. |
| 4 | Paste the new queue | Clear the contents of In\_Invoices from row 2 down. Paste the new queue, including every invoice that waited or is held. Same columns as the export, header in row 1. Clear cells; do not delete rows or columns. |
| 5 | Paste the shipments | Paste the full TMS export into In\_Shipments at A1, header included. |
| 6 | Add diesel | Add each new Monday price to In\_Diesel. |
| 7 | Refresh vendors | Paste the current vendor master into In\_Vendors, columns A to L. Leave column N. |
| 8 | Enter the paperwork | In In\_Evidence, add one row per bill of lading for inspection certificates, delivery receipts, redelivery records and detention logs. An accessorial with no request on the shipment record is paid only if it is supported here. |
| 9 | Enter decisions | In In\_Decisions, hold, reject or re-time any invoice. Clear old rows when the matter is settled. |
| 10 | Set the run | In Settings, change the run date, next run date, cap and audit date. |
| 11 | Read the checks | On Summary, clear every check that is not OK before going further, or know why it stands. |
| 12 | Send and pay | Send Carrier\_Notice to each carrier in Dispute\_Log by its Send by date. Make the CSV from AP\_Import. |
| How it decides |   |   |
|   | Rate | Each shipment is rated from the agreement in force on its pickup date: class exceptions, weight breaks, discount, minimum, fuel week and accessorials. |
|   | Compare | Invoice totals are compared, as FIN-07 2.2 to 2.4 require. Over by no more than 2.5% and \$25.00 is paid as billed. Over by more is paid at the audited amount and the rest disputed. Under is paid as billed. |
|   | Stop | Returned unpaid: collect freight, invoices already paid, second bills on one load, replaced invoices, late balance-due bills. Held: no shipment record, no payable vendor, two parties claiming one load, anything that cannot be rated. |
|   | Balance-due bills | The audited balance is the rated total less what was already paid on the load. Blue Ridge must issue within 90 days of the original invoice (Item 320). The others have 180 days from receipt of the original bill (49 U.S.C. 13710(a)(3)(A)). |
|   | Payee | The active vendor record with a W-9. Where a factor has given notice (Terms, table 2), the factor is paid until its own signed release is dated there. A release from the carrier does not count. |
|   | Order of payment | By cost of waiting per dollar. Blue Ridge loses us the discount after day 45 (Item 310). Yadkin adds 5% once after day 30. Palmetto adds 1.5% after day 30 and again every 30 days. Trade Street has no late charge. |
|   | Adjustment code | By root cause. A wrong mileage, weight or class also moves the fuel dollars, but codes as 10. Code 20 means the fuel rate itself is wrong. Two root causes code as 90. |
| Sheets |   |   |
|   | Green tabs: results | Summary, Audit, Pay\_Run, AP\_Import, Dispute\_Log, Carrier\_Notice, Claims |
|   | Gold tabs: you fill in | In\_Invoices, In\_Shipments, In\_Evidence, In\_Decisions, In\_Diesel, In\_Paid, In\_Vendors, Dispute\_Archive |
|   | Blue tabs: agreements | Settings, Terms, LTL\_Rates, Zones, Fuel\_Tables. Change these only for a new run or a signed amendment. |
|   | Grey tabs: workings | Rate (one row per shipment), Past\_Payments (one row per paid invoice) |
|   | Room | 200 invoices, 1,000 shipments and 1,500 paid invoices. Summary warns if a paste runs past that. If it does, start a new file with older closed rows removed. |

**Sheet: Summary**

| Freight audit summary, run of July 16, 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| All figures are formulas. |   |   |   |   |   |
| Where the queue goes | Invoices | Billed | We pay | Checks | Result |
| Paid on this run | 19 | 19819.1 | 18446.6 | Every pasted invoice is in the audit | OK |
| Waits for the next run | 22 | 19864.8 | 19426.9 | Billed total agrees with the pasted queue | OK |
| Held | 2 | 5250 | 0 | Billed = paid + waiting + overbilled + held + returned | OK |
| Returned unpaid | 5 | 3989.31 | 0 | This run is within the cap | OK |
| Whole queue | 48 | 48923.2 | 37873.5 | AP import total agrees with the run | OK |
| Overbilled part we are not paying on payable invoices | 11 | 1810.47 |   | AP import lines all have a vendor, shipment and GL | OK |
| Paid above audited amount, inside tolerance | 10 | 118.49 |   | Every payee has a bank call-back date on file | OK |
|   |   |   |   | Pasted data fits the formula rows | OK |
| This run by payee | Invoices | Vendor | We pay | Diesel price on file for every shipment | OK |
| Blue Ridge Freightways, Inc. | 7 | V-10112 | 6584.51 | Every shipment rates | OK |
| Palmetto-Cumberland Express, Inc. | 7 | V-10140 | 4582.34 | Bills of lading used twice in the TMS | 2 records, see Rate |
| Crescent Receivables Funding, LLC | 5 | V-10388 | 7279.75 | More than one active record per taxpayer ID | CHECK In\_Vendors |
| Trade Street Logistics, LLC | 0 | V-10305 | 0 | No invoice is past its free date already | OK |
| Yadkin Valley Carriers, LLC | 0 | V-10223 | 0 |   |   |
| Other payees | 0 |   | 0 |   |   |
| Cost of timing |   |   | Amount | Refund claims on past payments | Amount |
| Late charges on what waits |   |   | 17.72 | Claimable now | 2371.33 |
| Lost discounts and late charges avoided by this run |   |   | 17007.4 | Out of time | 580.44 |
| Room left under the cap |   |   | 53.4 | Paid to a carrier after factor notice | 10796.5 |
| Next run, what is already in sight | Count |   | Amount |   |   |
| Audited and waiting | 22 |   | 19426.9 |   |   |
| Shipped, prepaid, not yet invoiced (rated amount) | 7 |   | 5503.45 |   |   |
| Late charges from this run's waiting |   |   | 17.72 |   |   |
| Cash needed to clear it all |   |   | 24948 |   |   |
| Of which loses the discount if it misses the next run (Blue Ridge) | 7 |   | 5396.98 |   |   |

**Sheet: Audit**

| Invoice audit |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per invoice in In\_Invoices. Every cell is a formula. Columns A to S are the answer, the rest are the workings. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| ANSWER |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Invoice | Carrier | Invoice date | BOL | Shipment | Billed | Audited amount owed | Billed less audited | Result | We pay | Not paid | Pay to | Payee | Pay on | Why | GL |
| 4178819868 | Blue Ridge Freightways | 2026-06-02 | BC61964 | SH26-1254 | 1707.24 | 1505.08 | 202.16 | PAY AUDITED | 1505.08 | 202.16 | V-10112 | Blue Ridge Freightways, Inc. | 2026-07-16 | Billed above the agreement | 6110 |
| 4178820072 | Blue Ridge Freightways | 2026-06-04 | BC61975 | SH26-1258 | 1082.77 | 1082.77 | 0 | PAY AS BILLED | 1082.77 | 0 | V-10112 | Blue Ridge Freightways, Inc. | 2026-07-16 | Matches the agreement | 6110 |
| 4178820417 | Blue Ridge Freightways | 2026-06-08 | BC61985 | SH26-1261 | 1119.93 | 1119.93 | 0 | PAY AS BILLED | 1119.93 | 0 | V-10112 | Blue Ridge Freightways, Inc. | 2026-07-16 | Matches the agreement | 6110 |
| 4178820775 | Blue Ridge Freightways | 2026-06-09 | BC61995 | SH26-1265 | 920.79 | 473.21 | 447.58 | PAY AUDITED | 473.21 | 447.58 | V-10112 | Blue Ridge Freightways, Inc. | 2026-07-16 | Billed above the agreement | 6110 |
| 4178821065 | Blue Ridge Freightways | 2026-06-11 | BC62010 | SH26-1270 | 801.77 | 801.77 | 0 | PAY AS BILLED | 801.77 | 0 | V-10112 | Blue Ridge Freightways, Inc. | 2026-07-16 | Matches the agreement | 6110 |
| 4178821170 | Blue Ridge Freightways | 2026-06-12 | BC62018 | SH26-1272 | 743.16 | 663.16 | 80 | PAY AUDITED | 663.16 | 80 | V-10112 | Blue Ridge Freightways, Inc. | 2026-07-16 | Billed above the agreement | 6110 |
| 4178821238 | Blue Ridge Freightways | 2026-06-15 | BC62028 | SH26-1276 | 938.59 | 938.59 | 0 | PAY AS BILLED | 938.59 | 0 | V-10112 | Blue Ridge Freightways, Inc. | 2026-07-16 | Matches the agreement | 6110 |
| 4178821755 | Blue Ridge Freightways | 2026-06-17 | BC62040 | SH26-1280 | 896.16 | 798.16 | 98 | PAY AUDITED | 798.16 | 98 | V-10112 | Blue Ridge Freightways, Inc. | 2026-07-30 | Billed above the agreement | 6110 |
| TSL-20776 | Trade Street Logistics | 2026-06-18 | BC61856 | SH26-1218 | 2850 | 2850 | 0 | HOLD | 0 | 2850 |   |   |   | Two parties claim this load | 6110 |
| 4178806488BD | Blue Ridge Freightways | 2026-06-18 | BC61424 | SH26-1074 | 611.99 | 0 | 611.99 | REJECT | 0 | 611.99 |   |   |   | Balance-due bill issued too late | 6110 |
| 4178822053 | Blue Ridge Freightways | 2026-06-19 | BC62052 | SH26-1284 | 1083.99 | 1083.99 | 0 | PAY AS BILLED | 1083.99 | 0 | V-10112 | Blue Ridge Freightways, Inc. | 2026-07-30 | Matches the agreement | 6110 |
| 604119265 | Palmetto-Cumberland Express | 2026-06-18 | BC62033 | SH26-1277 | 686.36 | 578.02 | 108.34 | PAY AUDITED | 578.02 | 108.34 | V-10140 | Palmetto-Cumberland Express, Inc. | 2026-07-16 | Billed above the agreement | 6110 |
| 604119445 | Palmetto-Cumberland Express | 2026-06-17 | BC62035 | SH26-1278 | 790.96 | 776.05 | 14.91 | PAY AS BILLED | 790.96 | 0 | V-10140 | Palmetto-Cumberland Express, Inc. | 2026-07-16 | Over by 14.91, inside tolerance | 6110 |
| 604119502 | Palmetto-Cumberland Express | 2026-06-18 | BC62045 | SH26-1281 | 956.34 | 860.16 | 96.18 | PAY AUDITED | 860.16 | 96.18 | V-10140 | Palmetto-Cumberland Express, Inc. | 2026-07-16 | Billed above the agreement | 6110 |
| YV-4492 | Yadkin Valley Carriers | 2026-06-18 | BC62038 | SH26-1279 | 1570.58 | 1570.58 | 0 | PAY AS BILLED | 1570.58 | 0 | V-10388 | Crescent Receivables Funding, LLC | 2026-07-16 | Matches the agreement | 6110 |
| 604119551 | Palmetto-Cumberland Express | 2026-06-19 | BC62047 | SH26-1282 | 749.14 | 737.65 | 11.49 | PAY AS BILLED | 749.14 | 0 | V-10140 | Palmetto-Cumberland Express, Inc. | 2026-07-16 | Over by 11.49, inside tolerance | 6110 |
| 604111132B | Palmetto-Cumberland Express | 2026-06-22 | BC61296 | SH26-1032 | 331.09 | 331.09 | 0 | PAY AS BILLED | 331.09 | 0 | V-10140 | Palmetto-Cumberland Express, Inc. | 2026-07-16 | Matches the agreement | 6110 |
| YV-4496 | Yadkin Valley Carriers | 2026-06-22 | BC62050 | SH26-1283 | 2451.56 | 2143.28 | 308.28 | PAY AUDITED | 2143.28 | 308.28 | V-10388 | Crescent Receivables Funding, LLC | 2026-07-16 | Billed above the agreement | 6110 |
| 4178822563 | Blue Ridge Freightways | 2026-06-23 | BC62064 | SH26-1288 | 621.06 | 621.06 | 0 | REJECT | 0 | 621.06 |   |   |   | Not ours: terms are Collect | 6110 |
| 4178822179 | Blue Ridge Freightways | 2026-06-22 | BC62057 | SH26-1285 | 444.33 | 359.33 | 85 | PAY AUDITED | 359.33 | 85 | V-10112 | Blue Ridge Freightways, Inc. | 2026-07-30 | Billed above the agreement | 6110 |
| 4178822732 | Blue Ridge Freightways | 2026-06-24 | BC62075 | SH26-1291 | 1070.49 | 1173.42 | -102.93 | PAY AS BILLED | 1070.49 | 0 | V-10112 | Blue Ridge Freightways, Inc. | 2026-07-30 | Billed below the agreement | 5210 |
| 4178822807 | Blue Ridge Freightways | 2026-06-25 | BC62081 | SH26-1294 | 759.16 | 759.16 | 0 | PAY AS BILLED | 759.16 | 0 | V-10112 | Blue Ridge Freightways, Inc. | 2026-07-30 | Matches the agreement | 6110 |
| YV-4497 | Yadkin Valley Carriers | 2026-06-24 | BC62063 | SH26-1287 | 1107.55 | 1107.55 | 0 | PAY AS BILLED | 1107.55 | 0 | V-10388 | Crescent Receivables Funding, LLC | 2026-07-16 | Matches the agreement | 6110 |
| 4178822865 | Blue Ridge Freightways | 2026-06-25 | BC62081 | SH26-1293 | 759.16 | 0 | 759.16 | REJECT | 0 | 759.16 |   |   |   | Duplicate of a bill on this load | 6110 |
| 4178822928 | Blue Ridge Freightways | 2026-06-26 | BC62089 | SH26-1296 | 177.57 | 177.57 | 0 | PAY AS BILLED | 177.57 | 0 | V-10112 | Blue Ridge Freightways, Inc. | 2026-07-30 | Matches the agreement | 6155 |
| 604119679 | Palmetto-Cumberland Express | 2026-06-23 | BC62058 | SH26-1286 | 501.15 | 492.78 | 8.37 | PAY AS BILLED | 501.15 | 0 | V-10140 | Palmetto-Cumberland Express, Inc. | 2026-07-30 | Over by 8.37, inside tolerance | 6110 |
| 604119830 | Palmetto-Cumberland Express | 2026-06-24 | BC62069 | SH26-1289 | 960.34 | 717.43 | 242.91 | REJECT | 0 | 960.34 |   |   |   | Replaced by corrected invoice | 6110 |
| 604119902 | Palmetto-Cumberland Express | 2026-06-25 | BC62078 | SH26-1292 | 516.72 | 473.79 | 42.93 | PAY AUDITED | 473.79 | 42.93 | V-10140 | Palmetto-Cumberland Express, Inc. | 2026-07-30 | Billed above the agreement | 6110 |
| 604119926 | Palmetto-Cumberland Express | 2026-06-26 | BC62087 | SH26-1295 | 206.27 | 201.62 | 4.65 | PAY AS BILLED | 206.27 | 0 | V-10140 | Palmetto-Cumberland Express, Inc. | 2026-07-30 | Over by 4.65, inside tolerance | 6155 |
| YV-4501 | Yadkin Valley Carriers | 2026-06-26 | BC62072 | SH26-1290 | 1519.43 | 1389.43 | 130 | PAY AUDITED | 1389.43 | 130 | V-10388 | Crescent Receivables Funding, LLC | 2026-07-16 | Billed above the agreement | 6110 |
| 4178823119 | Blue Ridge Freightways | 2026-06-29 | BC62096 | SH26-1298 | 1148.28 | 1148.28 | 0 | PAY AS BILLED | 1148.28 | 0 | V-10112 | Blue Ridge Freightways, Inc. | 2026-07-30 | Matches the agreement | 6110 |
| 604119830C | Palmetto-Cumberland Express | 2026-06-29 | BC62069 | SH26-1289 | 731.91 | 717.43 | 14.48 | PAY AS BILLED | 731.91 | 0 | V-10140 | Palmetto-Cumberland Express, Inc. | 2026-07-16 | Over by 14.48, inside tolerance | 6110 |
| TSL-20795 | Trade Street Logistics | 2026-07-01 | BC62102 | SH26-1300 | 1975 | 1975 | 0 | PAY AS BILLED | 1975 | 0 | V-10305 | Trade Street Logistics, LLC | 2026-07-30 | Matches the agreement | 6110 |
| YV-4504 | Yadkin Valley Carriers | 2026-06-30 | BC62091 | SH26-1297 | 1068.91 | 1068.91 | 0 | PAY AS BILLED | 1068.91 | 0 | V-10388 | Crescent Receivables Funding, LLC | 2026-07-16 | Matches the agreement | 6110 |
| 417-8818120 | Blue Ridge Freightways | 2026-05-20 | BC61884 | SH26-1228 | 1036.76 | 0 | 1036.76 | REJECT | 0 | 1036.76 |   |   |   | Already paid | 6110 |
| 4178823649 | Blue Ridge Freightways | 2026-07-01 | BC62104 | SH26-1301 | 690.7 | 690.7 | 0 | PAY AS BILLED | 690.7 | 0 | V-10112 | Blue Ridge Freightways, Inc. | 2026-07-30 | Matches the agreement | 6110 |
| 4178823729 | Blue Ridge Freightways | 2026-07-02 | BC62111 | SH26-1303 | 975.46 | 975.46 | 0 | PAY AS BILLED | 975.46 | 0 | V-10112 | Blue Ridge Freightways, Inc. | 2026-07-30 | Matches the agreement | 6110 |
| 604120050 | Palmetto-Cumberland Express | 2026-06-30 | BC62098 | SH26-1299 | 541.06 | 528.85 | 12.21 | PAY AS BILLED | 541.06 | 0 | V-10140 | Palmetto-Cumberland Express, Inc. | 2026-07-16 | Over by 12.21, inside tolerance | 6110 |
| 604120265 | Palmetto-Cumberland Express | 2026-07-02 | BC62107 | SH26-1302 | 722.67 | 708.45 | 14.22 | PAY AS BILLED | 722.67 | 0 | V-10140 | Palmetto-Cumberland Express, Inc. | 2026-07-30 | Over by 14.22, inside tolerance | 6110 |
| 604120340 | Palmetto-Cumberland Express | 2026-07-06 | BC62112 | SH26-1304 | 550.62 | 541.17 | 9.45 | PAY AS BILLED | 550.62 | 0 | V-10140 | Palmetto-Cumberland Express, Inc. | 2026-07-30 | Over by 9.45, inside tolerance | 6110 |
| 4178824422 | Blue Ridge Freightways | 2026-07-07 | BC62121 | SH26-1307 | 929.73 | 929.73 | 0 | PAY AS BILLED | 929.73 | 0 | V-10112 | Blue Ridge Freightways, Inc. | 2026-07-30 | Matches the agreement | 6110 |
| HRT-7719 | Harpeth River Transport | 2026-05-18 | BC61856 | SH26-1218 | 2400 | 0 | 2400 | HOLD | 0 | 2400 |   |   |   | Two parties claim this load | 6110 |
| TSL-20818 | Trade Street Logistics | 2026-07-07 | BC62118 | SH26-1306 | 2452 | 2240 | 212 | PAY AUDITED | 2240 | 212 | V-10305 | Trade Street Logistics, LLC | 2026-07-30 | Billed above the agreement | 6110 |
| YV-4507 | Yadkin Valley Carriers | 2026-07-06 | BC62117 | SH26-1305 | 1463.54 | 1463.54 | 0 | PAY AS BILLED | 1463.54 | 0 | V-10388 | Crescent Receivables Funding, LLC | 2026-07-30 | Matches the agreement | 6110 |
| 4178824656 | Blue Ridge Freightways | 2026-07-09 | BC62134 | SH26-1311 | 441.41 | 441.41 | 0 | PAY AS BILLED | 441.41 | 0 | V-10112 | Blue Ridge Freightways, Inc. | 2026-07-30 | Matches the agreement | 6110 |
| 604120617 | Palmetto-Cumberland Express | 2026-07-08 | BC62126 | SH26-1308 | 719.48 | 705.33 | 14.15 | PAY AS BILLED | 719.48 | 0 | V-10140 | Palmetto-Cumberland Express, Inc. | 2026-07-30 | Over by 14.15, inside tolerance | 6110 |
| 604120708 | Palmetto-Cumberland Express | 2026-07-09 | BC62129 | SH26-1309 | 647.98 | 633.42 | 14.56 | PAY AS BILLED | 647.98 | 0 | V-10140 | Palmetto-Cumberland Express, Inc. | 2026-07-30 | Over by 14.56, inside tolerance | 6110 |
| YV-4509 | Yadkin Valley Carriers | 2026-07-09 | BC62130 | SH26-1310 | 1492.08 | 1492.08 | 0 | PAY AS BILLED | 1492.08 | 0 | V-10388 | Crescent Receivables Funding, LLC | 2026-07-30 | Matches the agreement | 6110 |

… (76 more rows and more columns in the original file)

**Sheet: Pay\_Run**

| Pay run |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Run 2026-07-16, cap \$18,500.00. Highest cost of waiting per dollar goes first, then the largest invoice. An invoice that does not fit is passed over and the next is tried. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| To override the order, set Timing in In\_Decisions to THIS RUN or NEXT RUN. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| On this run |   |   |   |   |   |   |   | 18446.6 | Cost of what waits |   |   | 17.72 |   |   |
| # | Order key | Audit row | Payee | Invoice | Invoice date | Last day for funds, no charge | Terms due date | We pay | Used so far | This run | Cost if it waits | Reason | Key (helper) | Row if paid (helper) |
| 1 | 328,462,008.02 | 9 | Blue Ridge Freightways, Inc. | 4178821065 | 2026-06-11 | 2026-07-26 | 2026-07-11 | 801.77 | 801.77 | PAY | 2281.97 | Discount is lost if funds arrive after day 45 | 328,462,008.02 | 7 |
| 2 | 328,461,004.73 | 8 | Blue Ridge Freightways, Inc. | 4178820775 | 2026-06-09 | 2026-07-24 | 2026-07-09 | 473.21 | 1274.98 | PAY | 1346.8 | Discount is lost if funds arrive after day 45 | 328,461,004.73 | 8 |
| 3 | 326,079,015.05 | 5 | Blue Ridge Freightways, Inc. | 4178819868 | 2026-06-02 | 2026-07-17 | 2026-07-02 | 1505.08 | 2780.06 | PAY | 3925.09 | Discount is lost if funds arrive after day 45 | 326,079,015.05 | 9 |
| 4 | 324,641,009.39 | 11 | Blue Ridge Freightways, Inc. | 4178821238 | 2026-06-15 | 2026-07-30 | 2026-07-15 | 938.59 | 3718.65 | PAY | 2312.75 | Discount is lost if funds arrive after day 45 | 324,641,009.39 | 10 |
| 5 | 323,651,010.83 | 6 | Blue Ridge Freightways, Inc. | 4178820072 | 2026-06-04 | 2026-07-19 | 2026-07-04 | 1082.77 | 4801.42 | PAY | 2560.91 | Discount is lost if funds arrive after day 45 | 323,651,010.83 | 11 |
| 6 | 323,526,006.63 | 10 | Blue Ridge Freightways, Inc. | 4178821170 | 2026-06-12 | 2026-07-27 | 2026-07-12 | 663.16 | 5464.58 | PAY | 1560.16 | Discount is lost if funds arrive after day 45 | 323,526,006.63 | 12 |
| 7 | 323,099,011.20 | 7 | Blue Ridge Freightways, Inc. | 4178820417 | 2026-06-08 | 2026-07-23 | 2026-07-08 | 1119.93 | 6584.51 | PAY | 2586.97 | Discount is lost if funds arrive after day 45 | 323,099,011.20 | 13 |
| 8 | 300,500,021.43 | 22 | Crescent Receivables Funding, LLC | YV-4496 | 2026-06-22 | 2026-07-22 | 2026-07-22 | 2143.28 | 8727.79 | PAY | 107.16 | Late charge starts before the next run | 300,500,021.43 | 14 |
| 9 | 300,500,015.71 | 19 | Crescent Receivables Funding, LLC | YV-4492 | 2026-06-18 | 2026-07-18 | 2026-07-18 | 1570.58 | 10298.4 | PAY | 78.53 | Late charge starts before the next run | 300,500,015.71 | 15 |
| 10 | 300,500,013.89 | 34 | Crescent Receivables Funding, LLC | YV-4501 | 2026-06-26 | 2026-07-26 | 2026-07-26 | 1389.43 | 11687.8 | PAY | 69.47 | Late charge starts before the next run | 300,500,013.89 | 16 |
| 11 | 300,500,011.08 | 27 | Crescent Receivables Funding, LLC | YV-4497 | 2026-06-24 | 2026-07-24 | 2026-07-24 | 1107.55 | 12795.4 | PAY | 55.38 | Late charge starts before the next run | 300,500,011.08 | 17 |
| 12 | 300,500,010.69 | 38 | Crescent Receivables Funding, LLC | YV-4504 | 2026-06-30 | 2026-07-30 | 2026-07-30 | 1068.91 | 13864.3 | PAY | 53.45 | Late charge starts before the next run | 300,500,010.69 | 18 |
| 13 | 300,150,008.60 | 18 | Palmetto-Cumberland Express, Inc. | 604119502 | 2026-06-18 | 2026-07-18 | 2026-07-18 | 860.16 | 14724.4 | PAY | 12.9 | Late charge starts before the next run | 300,150,008.60 | 19 |
| 14 | 300,150,007.91 | 17 | Palmetto-Cumberland Express, Inc. | 604119445 | 2026-06-17 | 2026-07-17 | 2026-07-17 | 790.96 | 15515.4 | PAY | 11.86 | Late charge starts before the next run | 300,150,007.91 | 20 |
| 15 | 300,150,007.49 | 20 | Palmetto-Cumberland Express, Inc. | 604119551 | 2026-06-19 | 2026-07-19 | 2026-07-19 | 749.14 | 16264.5 | PAY | 11.24 | Late charge starts before the next run | 300,150,007.49 | 21 |
| 16 | 300,150,007.32 | 36 | Palmetto-Cumberland Express, Inc. | 604119830C | 2026-06-29 | 2026-07-29 | 2026-07-29 | 731.91 | 16996.4 | PAY | 10.98 | Late charge starts before the next run | 300,150,007.32 | 22 |
| 17 | 300,150,005.78 | 16 | Palmetto-Cumberland Express, Inc. | 604119265 | 2026-06-18 | 2026-07-18 | 2026-07-18 | 578.02 | 17574.5 | PAY | 8.67 | Late charge starts before the next run | 300,150,005.78 | 23 |
| 18 | 300,150,005.41 | 42 | Palmetto-Cumberland Express, Inc. | 604120050 | 2026-06-30 | 2026-07-30 | 2026-07-30 | 541.06 | 18115.5 | PAY | 8.12 | Late charge starts before the next run | 300,150,005.41 | 24 |
| 19 | 300,150,005.01 | 30 | Palmetto-Cumberland Express, Inc. | 604119679 | 2026-06-23 | 2026-07-23 | 2026-07-23 | 501.15 | 18115.5 | WAIT | 7.52 | Over the cap. Cheapest to leave | 300,150,005.01 |   |
| 20 | 300,150,004.74 | 32 | Palmetto-Cumberland Express, Inc. | 604119902 | 2026-06-25 | 2026-07-25 | 2026-07-25 | 473.79 | 18115.5 | WAIT | 7.11 | Over the cap. Cheapest to leave | 300,150,004.74 |   |
| 21 | 300,150,003.31 | 21 | Palmetto-Cumberland Express, Inc. | 604111132B | 2026-06-22 | 2026-07-22 | 2026-07-22 | 331.09 | 18446.6 | PAY | 4.97 | Late charge starts before the next run | 300,150,003.31 | 27 |
| 22 | 300,150,002.06 | 33 | Palmetto-Cumberland Express, Inc. | 604119926 | 2026-06-26 | 2026-07-26 | 2026-07-26 | 206.27 | 18446.6 | WAIT | 3.09 | Over the cap. Cheapest to leave | 300,150,002.06 |   |
| 23 | 253,780,007.98 | 12 | Blue Ridge Freightways, Inc. | 4178821755 | 2026-06-17 | 2026-08-01 | 2026-07-17 | 798.16 | 18446.6 | WAIT | 0 | Over the cap. No charge for waiting | 253,780,007.98 |   |
| 24 | 253,778,010.84 | 15 | Blue Ridge Freightways, Inc. | 4178822053 | 2026-06-19 | 2026-08-03 | 2026-07-19 | 1083.99 | 18446.6 | WAIT | 0 | Over the cap. No charge for waiting | 253,778,010.84 |   |
| 25 | 253,775,003.59 | 24 | Blue Ridge Freightways, Inc. | 4178822179 | 2026-06-22 | 2026-08-06 | 2026-07-22 | 359.33 | 18446.6 | WAIT | 0 | Over the cap. No charge for waiting | 253,775,003.59 |   |
| 26 | 253,773,010.70 | 25 | Blue Ridge Freightways, Inc. | 4178822732 | 2026-06-24 | 2026-08-08 | 2026-07-24 | 1070.49 | 18446.6 | WAIT | 0 | Over the cap. No charge for waiting | 253,773,010.70 |   |
| 27 | 253,772,007.59 | 26 | Blue Ridge Freightways, Inc. | 4178822807 | 2026-06-25 | 2026-08-09 | 2026-07-25 | 759.16 | 18446.6 | WAIT | 0 | Over the cap. No charge for waiting | 253,772,007.59 |   |
| 28 | 253,771,001.78 | 29 | Blue Ridge Freightways, Inc. | 4178822928 | 2026-06-26 | 2026-08-10 | 2026-07-26 | 177.57 | 18446.6 | WAIT | 0 | Over the cap. No charge for waiting | 253,771,001.78 |   |
| 29 | 253,768,011.48 | 35 | Blue Ridge Freightways, Inc. | 4178823119 | 2026-06-29 | 2026-08-13 | 2026-07-29 | 1148.28 | 18446.6 | WAIT | 0 | Over the cap. No charge for waiting | 253,768,011.48 |   |
| 30 | 22.3995 | 47 | Trade Street Logistics, LLC | TSL-20818 | 2026-07-07 | 2026-08-06 | 2026-08-06 | 2240 | 18446.6 | WAIT | 0 | Waits by decision, until the In\_Decisions row is cleared | 22.3995 |   |
| 31 | 19.7496 | 37 | Trade Street Logistics, LLC | TSL-20795 | 2026-07-01 | 2026-07-31 | 2026-07-31 | 1975 | 18446.6 | WAIT | 0 | Waits by decision, until the In\_Decisions row is cleared | 19.7496 |   |
| 32 | 14.9203 | 52 | Crescent Receivables Funding, LLC | YV-4509 | 2026-07-09 | 2026-08-08 | 2026-08-08 | 1492.08 | 18446.6 | WAIT | 0 | Not due until after the next run | 14.9203 |   |
| 33 | 14.6349 | 48 | Crescent Receivables Funding, LLC | YV-4507 | 2026-07-06 | 2026-08-05 | 2026-08-05 | 1463.54 | 18446.6 | WAIT | 0 | Not due until after the next run | 14.6349 |   |
| 34 | 9.7542 | 41 | Blue Ridge Freightways, Inc. | 4178823729 | 2026-07-02 | 2026-08-16 | 2026-08-01 | 975.46 | 18446.6 | WAIT | 0 | Not due until after the next run | 9.7542 |   |
| 35 | 9.2968 | 45 | Blue Ridge Freightways, Inc. | 4178824422 | 2026-07-07 | 2026-08-21 | 2026-08-06 | 929.73 | 18446.6 | WAIT | 0 | Not due until after the next run | 9.2968 |   |
| 36 | 7.2263 | 43 | Palmetto-Cumberland Express, Inc. | 604120265 | 2026-07-02 | 2026-08-01 | 2026-08-01 | 722.67 | 18446.6 | WAIT | 0 | Not due until after the next run | 7.2263 |   |
| 37 | 7.1943 | 50 | Palmetto-Cumberland Express, Inc. | 604120617 | 2026-07-08 | 2026-08-07 | 2026-08-07 | 719.48 | 18446.6 | WAIT | 0 | Not due until after the next run | 7.1943 |   |
| 38 | 6.9066 | 40 | Blue Ridge Freightways, Inc. | 4178823649 | 2026-07-01 | 2026-08-15 | 2026-07-31 | 690.7 | 18446.6 | WAIT | 0 | Not due until after the next run | 6.9066 |   |
| 39 | 6.4793 | 51 | Palmetto-Cumberland Express, Inc. | 604120708 | 2026-07-09 | 2026-08-08 | 2026-08-08 | 647.98 | 18446.6 | WAIT | 0 | Not due until after the next run | 6.4793 |   |
| 40 | 5.5058 | 44 | Palmetto-Cumberland Express, Inc. | 604120340 | 2026-07-06 | 2026-08-05 | 2026-08-05 | 550.62 | 18446.6 | WAIT | 0 | Not due until after the next run | 5.5058 |   |
| 41 | 4.4136 | 49 | Blue Ridge Freightways, Inc. | 4178824656 | 2026-07-09 | 2026-08-23 | 2026-08-08 | 441.41 | 18446.6 | WAIT | 0 | Not due until after the next run | 4.4136 |   |

… (72 more rows in the original file)

**Sheet: AP\_Import**

| AP import file, FIN-07 section 6 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Copy A4:I24, paste values into a new workbook at A1, and save as CSV UTF-8. The last row copied must be the TRL line. |   |   |   |   |   |   |   |   | Lines | Total |   |
|   |   |   |   |   |   |   |   |   | 19 | 18446.6 |   |
| vendor\_id | invoice\_no | invoice\_date | shipment\_id | billed\_amount | pay\_amount | gl\_code | adj\_code | run\_date |   |   | Pay\_Run row (helper) |
| V-10112 | 4178821065 | 2026-06-11 | SH26-1270 | 801.77 | 801.77 | 6110 | 00 | 2026-07-16 |   |   | 7 |
| V-10112 | 4178820775 | 2026-06-09 | SH26-1265 | 920.79 | 473.21 | 6110 | 10 | 2026-07-16 |   |   | 8 |
| V-10112 | 4178819868 | 2026-06-02 | SH26-1254 | 1707.24 | 1505.08 | 6110 | 10 | 2026-07-16 |   |   | 9 |
| V-10112 | 4178821238 | 2026-06-15 | SH26-1276 | 938.59 | 938.59 | 6110 | 00 | 2026-07-16 |   |   | 10 |
| V-10112 | 4178820072 | 2026-06-04 | SH26-1258 | 1082.77 | 1082.77 | 6110 | 00 | 2026-07-16 |   |   | 11 |
| V-10112 | 4178821170 | 2026-06-12 | SH26-1272 | 743.16 | 663.16 | 6110 | 30 | 2026-07-16 |   |   | 12 |
| V-10112 | 4178820417 | 2026-06-08 | SH26-1261 | 1119.93 | 1119.93 | 6110 | 00 | 2026-07-16 |   |   | 13 |
| V-10388 | YV-4496 | 2026-06-22 | SH26-1283 | 2451.56 | 2143.28 | 6110 | 10 | 2026-07-16 |   |   | 14 |
| V-10388 | YV-4492 | 2026-06-18 | SH26-1279 | 1570.58 | 1570.58 | 6110 | 00 | 2026-07-16 |   |   | 15 |
| V-10388 | YV-4501 | 2026-06-26 | SH26-1290 | 1519.43 | 1389.43 | 6110 | 30 | 2026-07-16 |   |   | 16 |
| V-10388 | YV-4497 | 2026-06-24 | SH26-1287 | 1107.55 | 1107.55 | 6110 | 00 | 2026-07-16 |   |   | 17 |
| V-10388 | YV-4504 | 2026-06-30 | SH26-1297 | 1068.91 | 1068.91 | 6110 | 00 | 2026-07-16 |   |   | 18 |
| V-10140 | 604119502 | 2026-06-18 | SH26-1281 | 956.34 | 860.16 | 6110 | 90 | 2026-07-16 |   |   | 19 |
| V-10140 | 604119445 | 2026-06-17 | SH26-1278 | 790.96 | 790.96 | 6110 | 00 | 2026-07-16 |   |   | 20 |
| V-10140 | 604119551 | 2026-06-19 | SH26-1282 | 749.14 | 749.14 | 6110 | 00 | 2026-07-16 |   |   | 21 |
| V-10140 | 604119830C | 2026-06-29 | SH26-1289 | 731.91 | 731.91 | 6110 | 00 | 2026-07-16 |   |   | 22 |
| V-10140 | 604119265 | 2026-06-18 | SH26-1277 | 686.36 | 578.02 | 6110 | 90 | 2026-07-16 |   |   | 23 |
| V-10140 | 604120050 | 2026-06-30 | SH26-1299 | 541.06 | 541.06 | 6110 | 00 | 2026-07-16 |   |   | 24 |
| V-10140 | 604111132B | 2026-06-22 | SH26-1032 | 331.09 | 331.09 | 6110 | 00 | 2026-07-16 |   |   | 27 |
| TRL | 19 |   |   |   | 18446.60 |   |   |   |   |   |   |

… (49 more rows in the original file)

**Sheet: Dispute\_Log**

| Dispute and hold log |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Built from Audit. The wording is written to the carrier. Use Carrier\_Notice to send one carrier its own items only. Internal notes stay in In\_Evidence and In\_Decisions. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   | Total | 24508.4 | 13458.6 | 11049.8 |   |   |   |   |   |   |
| No. | Carrier | Invoice | PRO | BOL | Invoice date | Pickup date | Billed | We pay | Not paid | Status | Reason | What we need from you | Send by | Send to | Pay date |
| 1 | Blue Ridge Freightways | 4178819868 | 4178819868 | BC61964 | 2026-06-02 | 2026-06-01 | 1707.24 | 1505.08 | 202.16 | Disputed in part | The charge at the 5,000 lb break is lower than at actual weight, and the lower charge applies under Item 150. Net line-haul is \$1,056.77, not \$1,211.68, and fuel follows. | Please credit \$202.16 or issue a corrected invoice for \$1,505.08. | 2026-07-17 | disputes@blueridgefreightways.com | 2026-07-16 |
| 2 | Blue Ridge Freightways | 4178820775 | 4178820775 | BC61995 | 2026-06-09 | 2026-06-08 | 920.79 | 473.21 | 447.58 | Disputed in part | 1,262 lb over the measured cubic feet is 6.54 lb per cubic foot, actual class 125, rated at class 85 under the class exception (Item 160 and Appendix B). Net line-haul is \$362.61, not \$705.59, and fuel follows. Certificate 88-20471 divides the bill of lading weight, 1,010 lb, by 193.00 cubic feet … | Please credit \$447.58 or issue a corrected invoice for \$473.21. | 2026-07-24 | disputes@blueridgefreightways.com | 2026-07-16 |
| 3 | Blue Ridge Freightways | 4178821170 | 4178821170 | BC62018 | 2026-06-12 | 2026-06-11 | 743.16 | 663.16 | 80 | Disputed in part | Overlength is billed at \$195.00. The longest piece is 142 in., which is \$115.00 (Item 200). | Please credit \$80.00 or issue a corrected invoice for \$663.16. | 2026-07-27 | disputes@blueridgefreightways.com | 2026-07-16 |
| 4 | Blue Ridge Freightways | 4178821755 | 4178821755 | BC62040 | 2026-06-17 | 2026-06-16 | 896.16 | 798.16 | 98 | Disputed in part | Limited access is billed at \$98.00. When a site meets both definitions only the higher, construction, applies. Your delivery receipt shows school grounds fenced for new playground construction. | Please credit \$98.00 or issue a corrected invoice for \$798.16. | 2026-08-01 | disputes@blueridgefreightways.com | 2026-07-30 |
| 5 | Trade Street Logistics | TSL-20776 |   | BC61856 | 2026-06-18 | 2026-05-14 | 2850 | 0 | 2850 | Held | Harpeth River Transport, Inc. has also billed us for this load and says you have not paid it. Our rate of \$2,850.00 is not in dispute. We will release payment once, when we have a written agreement signed by you and Harpeth that says who is paid what and releases us. Please send your carrier rate … | Please reply in writing with the documents named. | 2026-07-18 | billing@tradestreetlogistics.com |   |
| 6 | Blue Ridge Freightways | 4178806488BD | 4178806488 | BC61424 | 2026-06-18 | 2026-02-19 | 611.99 | 0 | 611.99 | Returned unpaid | Issued 118 days after the original invoice date. Item 320 voids a balance-due bill after 90 days. No inspection certificate was supplied. | Please close this invoice at zero and confirm. | 2026-08-02 | disputes@blueridgefreightways.com |   |
| 7 | Palmetto-Cumberland Express | 604119265 | 604119265 | BC62033 | 2026-06-18 | 2026-06-12 | 686.36 | 578.02 | 108.34 | Disputed in part | Fuel is billed at 33.0%. The rate for this pickup date is 30.0% (Supplement 1, paragraph 1, and Table FS-12). Redelivery \$95.00 is not owed, because the first attempt did not fail through any fault of ours. Your delivery record shows arrival at 13:40 against an 08:00 to 10:00 appointment, with the … | Please credit \$108.34 or issue a corrected invoice for \$578.02. | 2026-07-18 | apadilla@palmettocumberland.com | 2026-07-16 |
| 8 | Palmetto-Cumberland Express | 604119502 | 604119502 | BC62045 | 2026-06-18 | 2026-06-16 | 956.34 | 860.16 | 96.18 | Disputed in part | The charge at the 2,000 lb break is lower than at actual weight, and the lower charge applies under the deficit weight term of PL-26-0417. Net line-haul is \$592.43, not \$651.38, and fuel follows. Fuel is billed at 33.0%. The rate for this pickup date is 30.0% (Supplement 1, paragraph 1, and Table … | Please credit \$96.18 or issue a corrected invoice for \$860.16. | 2026-07-18 | apadilla@palmettocumberland.com | 2026-07-16 |
| 9 | Yadkin Valley Carriers | YV-4496 |   | BC62050 | 2026-06-22 | 2026-06-17 | 2451.56 | 2143.28 | 308.28 | Disputed in part | Billed 668 miles. Line-haul and fuel run on the tender miles, 584 (Section 2). | Please credit \$308.28 or issue a corrected invoice for \$2,143.28. | 2026-07-22 | pedro@yadkinvalleycarriers.com | 2026-07-16 |
| 10 | Blue Ridge Freightways | 4178822563 | 4178822563 | BC62064 | 2026-06-23 | 2026-06-22 | 621.06 | 0 | 621.06 | Returned unpaid | Our bill of lading shows freight collect. Please bill the consignee, Three Rivers Recreation Supply. | Please close this invoice at zero and confirm. | 2026-08-07 | disputes@blueridgefreightways.com |   |
| 11 | Blue Ridge Freightways | 4178822179 | 4178822179 | BC62057 | 2026-06-22 | 2026-06-19 | 444.33 | 359.33 | 85 | Disputed in part | Liftgate \$85.00: not requested and not used. Your delivery receipt shows dock door 2, unloaded by consignee forklift, liftgate used: NO. | Please credit \$85.00 or issue a corrected invoice for \$359.33. | 2026-08-06 | disputes@blueridgefreightways.com | 2026-07-30 |
| 12 | Blue Ridge Freightways | 4178822865 | 4178822865 | BC62081 | 2026-06-25 | 2026-06-24 | 759.16 | 0 | 759.16 | Returned unpaid | Bill of lading BC62081 is already billed on your invoice 4178822807, same shipment, weight and consignee. | Please withdraw this invoice, or send a separate signed delivery receipt for it. | 2026-08-09 | disputes@blueridgefreightways.com |   |
| 13 | Palmetto-Cumberland Express | 604119830 | 604119830 | BC62069 | 2026-06-24 | 2026-06-22 | 960.34 | 0 | 960.34 | Returned unpaid | Replaced by your corrected invoice. We audited and will pay only the corrected one. | Please close this invoice at zero and confirm. | 2026-07-24 | apadilla@palmettocumberland.com |   |
| 14 | Palmetto-Cumberland Express | 604119902 | 604119902 | BC62078 | 2026-06-25 | 2026-06-23 | 516.72 | 473.79 | 42.93 | Disputed in part | Fuel is billed at 33.0%. The rate for this pickup date is 30.0% (Supplement 1, paragraph 1, and Table FS-12). Limited access is billed at \$90.00. With liftgate on the same delivery the two are capped at \$130.00 (Item 445), so \$55.00 is due. | Please credit \$42.93 or issue a corrected invoice for \$473.79. | 2026-07-25 | apadilla@palmettocumberland.com | 2026-07-30 |
| 15 | Yadkin Valley Carriers | YV-4501 |   | BC62072 | 2026-06-26 | 2026-06-22 | 1519.43 | 1389.43 | 130 | Disputed in part | Detention is billed at \$341.25. 3.25 hours are owed, \$211.25 (Section 5). Free time starts at the appointment, 09:00, because the truck arrived early, and ends at 11:00. Release was 14:20. | Please credit \$130.00 or issue a corrected invoice for \$1,389.43. | 2026-07-26 | pedro@yadkinvalleycarriers.com | 2026-07-16 |
| 16 | Trade Street Logistics | TSL-20795 |   | BC62102 | 2026-07-01 | 2026-06-26 | 1975 | 1975 | 0 | Release needs proof | Before we release this invoice on its due run, please send proof that the motor carrier on TSL load 88521 has been paid, or its written waiver. | Please send the document named. | 2026-07-31 | billing@tradestreetlogistics.com | 2026-07-30 |
| 17 | Blue Ridge Freightways | 417-8818120 | 417-8818120 | BC61884 | 2026-05-20 | 2026-05-19 | 1036.76 | 0 | 1036.76 | Returned unpaid | Already paid: \$1,036.76 on 2026-06-18, reference ACH88373, on your invoice 4178818120. | Please close this invoice at zero and confirm. | 2026-07-16 | disputes@blueridgefreightways.com |   |
| 18 | Harpeth River Transport | HRT-7719 |   | BC61856 | 2026-05-18 | 2026-05-14 | 2400 | 0 | 2400 | Held | You say Trade Street Logistics, LLC engaged you for this load. It has also billed us for it. We are holding the funds and have paid neither party. We will release payment once, when we have a written agreement signed by you and Trade Street that says who is paid what and releases us. Please send … | Please reply in writing with the documents named. | 2026-07-16 | Harpeth River Transport, Inc., 780 Visco Drive, Nashville, TN 37210 |   |
| 19 | Trade Street Logistics | TSL-20818 |   | BC62118 | 2026-07-07 | 2026-07-02 | 2452 | 2240 | 212 | Disputed in part | Fuel of \$212.00 is billed on an all-in rate. Rate confirmation for TSL load 88607 is \$2,240.00 all in, including fuel. Nothing above it was approved in writing. Before we release the undisputed amount, please send proof that the motor carrier on TSL load 88607 has been paid, or its written waiver. | Please credit \$212.00 or issue a corrected invoice for \$2,240.00. | 2026-08-06 | billing@tradestreetlogistics.com | 2026-07-30 |

… (more columns in the original file)

**Sheet: Carrier\_Notice**

| Briar Creek Playworks, Inc. |   |   |   |   |   |   |   |   | Pick a carrier in C4. The notice rebuilds. This note does not print. |
|---|---|---|---|---|---|---|---|---|---|
| 11420 Nations Ford Road, Charlotte, NC 28273 |   |   |   |   |   |   |   |   |   |
| Carrier code |   | BRFW |   |   |   |   |   |   |   |
| Date |   | 2026-07-15 |   |   |   |   |   |   |   |
| To |   | Blue Ridge Freightways, Inc. |   |   |   |   |   |   |   |
| Send to |   | disputes@blueridgefreightways.com |   |   |   |   |   |   |   |
| Copy to |   |   |   |   |   |   |   |   |   |
| Subject |   | Freight invoices disputed or held |   |   |   |   |   |   |   |
| This is written notice of dispute under Item 310 of BRFW-C-11874. The undisputed balance of each invoice is being paid within the time allowed. |   |   |   |   |   |   |   |   |   |
| Please reply to ap@briarcreekplayworks.com and quote the invoice number. |   |   |   |   |   |   |   |   |   |
|   |   | Total | 7740.65 | 3798.94 | 3941.71 |   |   |   |   |
| No. | Invoice | BOL | Billed | We pay | Not paid | Pay date | Reason and what we need |   |   |
| 1 | 4178819868 | BC61964 | 1707.24 | 1505.08 | 202.16 | 2026-07-16 | The charge at the 5,000 lb break is lower than at actual weight, and the lower charge applies under Item 150. Net line-haul is \$1,056.77, not \$1,211.68, and fuel follows. Please credit \$202.16 or issue a corrected invoice for \$1,505.08. | 5 |   |
| 2 | 4178820775 | BC61995 | 920.79 | 473.21 | 447.58 | 2026-07-16 | 1,262 lb over the measured cubic feet is 6.54 lb per cubic foot, actual class 125, rated at class 85 under the class exception (Item 160 and Appendix B). Net line-haul is \$362.61, not \$705.59, and fuel follows. Certificate 88-20471 divides the bill of lading weight, 1,010 lb, by 193.00 cubic feet … | 6 |   |
| 3 | 4178821170 | BC62018 | 743.16 | 663.16 | 80 | 2026-07-16 | Overlength is billed at \$195.00. The longest piece is 142 in., which is \$115.00 (Item 200). Please credit \$80.00 or issue a corrected invoice for \$663.16. | 7 |   |
| 4 | 4178821755 | BC62040 | 896.16 | 798.16 | 98 | 2026-07-30 | Limited access is billed at \$98.00. When a site meets both definitions only the higher, construction, applies. Your delivery receipt shows school grounds fenced for new playground construction. Please credit \$98.00 or issue a corrected invoice for \$798.16. | 8 |   |
| 5 | 4178806488BD | BC61424 | 611.99 | 0 | 611.99 |   | Issued 118 days after the original invoice date. Item 320 voids a balance-due bill after 90 days. No inspection certificate was supplied. Please close this invoice at zero and confirm. | 10 |   |
| 6 | 4178822563 | BC62064 | 621.06 | 0 | 621.06 |   | Our bill of lading shows freight collect. Please bill the consignee, Three Rivers Recreation Supply. Please close this invoice at zero and confirm. | 14 |   |
| 7 | 4178822179 | BC62057 | 444.33 | 359.33 | 85 | 2026-07-30 | Liftgate \$85.00: not requested and not used. Your delivery receipt shows dock door 2, unloaded by consignee forklift, liftgate used: NO. Please credit \$85.00 or issue a corrected invoice for \$359.33. | 15 |   |
| 8 | 4178822865 | BC62081 | 759.16 | 0 | 759.16 |   | Bill of lading BC62081 is already billed on your invoice 4178822807, same shipment, weight and consignee. Please withdraw this invoice, or send a separate signed delivery receipt for it. | 16 |   |
| 9 | 417-8818120 | BC61884 | 1036.76 | 0 | 1036.76 |   | Already paid: \$1,036.76 on 2026-06-18, reference ACH88373, on your invoice 4178818120. Please close this invoice at zero and confirm. | 21 |   |

**Sheet: Claims**

| Refund claims on past payments |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Built from Past\_Payments, which re-rates every paid invoice in In\_Paid. FIN-07 section 7: claim in writing. No tolerance applies to claims. |   |   |   |   |   |   |   |   |
| Carrier | Cause | Invoices | Amount | Earliest last day | Latest last day | Status | Note |   |
| Blue Ridge Freightways, Inc. | Wrong discount | 6 | 320.45 | 2027-04-02 | 2027-04-10 | Claim | Pickups April 1 to 9 took the old 72% discount. Amendment No. 1 gives 74%. |   |
| Blue Ridge Freightways, Inc. | Duplicate payment | 1 | 935.75 | 2027-03-31 | 2027-03-31 | Claim | Paid May 7 to vendor record V-10297 and April 23 to V-10112 for the same shipment. |   |
| Palmetto-Cumberland Express, Inc. | Wrong weight | 1 | 446.54 | 2026-07-20 | 2026-07-20 | Claim | Billed 3,970 lb on a 1,900 lb shipment. |   |
| Palmetto-Cumberland Express, Inc. | Wrong discount | 1 | 191.16 | 2026-08-11 | 2026-08-11 | Claim | Billed 58% discount, agreement 68%. |   |
| Palmetto-Cumberland Express, Inc. | Fuel rate | 43 | 477.43 | 2026-10-04 | 2026-12-15 | Claim | Supplement 1 takes 3.0 points off Table FS-12 from April 1. Palmetto never applied it. |   |
| Palmetto-Cumberland Express, Inc. | Wrong class | 0 | 0 |   |   | Claim |   |   |
| Palmetto-Cumberland Express, Inc. | Wrong class | 1 | 580.44 | 2026-07-07 | 2026-07-07 | Out of time | Billed class 250 on a class 125 shipment. The 180 days ran out July 7. |   |
| Claimable now |   | 52 | 2371.33 |   |   |   | Table agrees with the list below |   |
| Out of time |   | 1 | 580.44 |   |   |   |   |   |
| Paid after factor notice |   | 7 | 10796.5 |   |   |   |   |   |
| Paid after factor notice is an exposure, not a refund claim: Yadkin invoices paid to Yadkin once Crescent had given notice. Last days. Blue Ridge: 12 months from invoice date, Item 330. Palmetto: 180 days from receipt of the bill, 49 U.S.C. 13710(a)(3)(B), because PL-26-0417 is silent and leaves it … |   |   |   |   |   |   |   |   |
| Carrier | Cause | Invoice | Overpaid | Last day to claim | Paid date | Status | Wording for the claim |   |
| Palmetto-Cumberland Express, Inc. | Wrong class | 604110231 | 580.44 | 2026-07-07 | 2026-01-29 | Out of time | Billed at class 250. The bill of lading and its density give class 125, and no inspection report supports a change. | 11 |
| Palmetto-Cumberland Express, Inc. | Wrong weight | 604110890 | 446.54 | 2026-07-20 | 2026-02-12 | Claim | Billed at 3,970 lb. The bill of lading shows 1,900 lb. | 35 |
| Palmetto-Cumberland Express, Inc. | Wrong discount | 604112239 | 191.16 | 2026-08-11 | 2026-03-12 | Claim | Discount taken at 58.0%. The agreement gives 68.0% for this pickup date (PL-26-0417). | 71 |
| Blue Ridge Freightways, Inc. | Wrong discount | 4178811901 | 56.68 | 2027-04-02 | 2026-04-23 | Claim | Discount taken at 72.0%. The agreement gives 74.0% for this pickup date (BRFW-C-11874 Amendment No. 1). | 133 |
| Blue Ridge Freightways, Inc. | Wrong discount | 4178811959 | 47.36 | 2027-04-03 | 2026-04-23 | Claim | Discount taken at 72.0%. The agreement gives 74.0% for this pickup date (BRFW-C-11874 Amendment No. 1). | 134 |
| Blue Ridge Freightways, Inc. | Wrong discount | 4178812091 | 36.5 | 2027-04-06 | 2026-04-23 | Claim | Discount taken at 72.0%. The agreement gives 74.0% for this pickup date (BRFW-C-11874 Amendment No. 1). | 135 |
| Palmetto-Cumberland Express, Inc. | Fuel rate | 604115206 | 20.83 | 2026-10-04 | 2026-04-23 | Claim | Fuel billed at 31.0%. The agreement rate is 28.0% (Supplement 1, paragraph 1, and Table FS-12). | 148 |
| Palmetto-Cumberland Express, Inc. | Fuel rate | 604115235 | 4.49 | 2026-10-04 | 2026-04-23 | Claim | Fuel billed at 31.0%. The agreement rate is 28.0% (Supplement 1, paragraph 1, and Table FS-12). | 149 |
| Blue Ridge Freightways, Inc. | Wrong discount | 4178812652 | 54.84 | 2027-04-08 | 2026-05-07 | Claim | Discount taken at 72.0%. The agreement gives 74.0% for this pickup date (BRFW-C-11874 Amendment No. 1). | 153 |
| Blue Ridge Freightways, Inc. | Wrong discount | 4178812743 | 59.74 | 2027-04-09 | 2026-05-07 | Claim | Discount taken at 72.0%. The agreement gives 74.0% for this pickup date (BRFW-C-11874 Amendment No. 1). | 154 |
| Blue Ridge Freightways, Inc. | Wrong discount | 4178812924 | 65.33 | 2027-04-10 | 2026-05-07 | Claim | Discount taken at 72.0%. The agreement gives 74.0% for this pickup date (BRFW-C-11874 Amendment No. 1). | 155 |
| Palmetto-Cumberland Express, Inc. | Fuel rate | 604115444 | 18.14 | 2026-10-06 | 2026-05-07 | Claim | Fuel billed at 31.0%. The agreement rate is 28.0% (Supplement 1, paragraph 1, and Table FS-12). | 168 |
| Palmetto-Cumberland Express, Inc. | Fuel rate | 604115455 | 15.01 | 2026-10-07 | 2026-05-07 | Claim | Fuel billed at 31.0%. The agreement rate is 28.0% (Supplement 1, paragraph 1, and Table FS-12). | 169 |
| Palmetto-Cumberland Express, Inc. | Fuel rate | 604115509 | 12.55 | 2026-10-10 | 2026-05-07 | Claim | Fuel billed at 31.0%. The agreement rate is 28.0% (Supplement 1, paragraph 1, and Table FS-12). | 170 |
| Palmetto-Cumberland Express, Inc. | Fuel rate | 604115598 | 5.05 | 2026-10-12 | 2026-05-07 | Claim | Fuel billed at 31.0%. The agreement rate is 28.0% (Supplement 1, paragraph 1, and Table FS-12). | 171 |
| Palmetto-Cumberland Express, Inc. | Fuel rate | 604115831 | 24.85 | 2026-10-14 | 2026-05-07 | Claim | Fuel billed at 31.0%. The agreement rate is 28.0% (Supplement 1, paragraph 1, and Table FS-12). | 172 |
| Palmetto-Cumberland Express, Inc. | Fuel rate | 604115898 | 3.36 | 2026-10-17 | 2026-05-07 | Claim | Fuel billed at 31.5%. The agreement rate is 28.5% (Supplement 1, paragraph 1, and Table FS-12). | 173 |
| Palmetto-Cumberland Express, Inc. | Fuel rate | 604116021 | 11.61 | 2026-10-19 | 2026-05-07 | Claim | Fuel billed at 31.5%. The agreement rate is 28.5% (Supplement 1, paragraph 1, and Table FS-12). | 174 |
| Blue Ridge Freightways, Inc. | Duplicate payment | 417-8811540 | 935.75 | 2027-03-31 | 2026-05-07 | Claim | Second payment for bill of lading BC61628, already paid 2026-04-23, reference ACH88261. | 177 |
| Palmetto-Cumberland Express, Inc. | Fuel rate | 604116230 | 7.22 | 2026-10-21 | 2026-05-21 | Claim | Fuel billed at 31.5%. The agreement rate is 28.5% (Supplement 1, paragraph 1, and Table FS-12). | 185 |
| Palmetto-Cumberland Express, Inc. | Fuel rate | 604116234 | 12.65 | 2026-10-21 | 2026-05-21 | Claim | Fuel billed at 31.5%. The agreement rate is 28.5% (Supplement 1, paragraph 1, and Table FS-12). | 186 |
| Palmetto-Cumberland Express, Inc. | Fuel rate | 604116236 | 14.06 | 2026-10-24 | 2026-05-21 | Claim | Fuel billed at 31.5%. The agreement rate is 28.5% (Supplement 1, paragraph 1, and Table FS-12). | 187 |
| Palmetto-Cumberland Express, Inc. | Fuel rate | 604116258 | 10.18 | 2026-10-20 | 2026-05-21 | Claim | Fuel billed at 31.5%. The agreement rate is 28.5% (Supplement 1, paragraph 1, and Table FS-12). | 188 |
| Palmetto-Cumberland Express, Inc. | Fuel rate | 604116311 | 16.33 | 2026-10-24 | 2026-05-21 | Claim | Fuel billed at 31.5%. The agreement rate is 28.5% (Supplement 1, paragraph 1, and Table FS-12). | 189 |
| Palmetto-Cumberland Express, Inc. | Fuel rate | 604116371 | 15.22 | 2026-10-24 | 2026-05-21 | Claim | Fuel billed at 31.5%. The agreement rate is 28.5% (Supplement 1, paragraph 1, and Table FS-12). | 190 |
| Palmetto-Cumberland Express, Inc. | Fuel rate | 604116395 | 3.36 | 2026-10-26 | 2026-05-21 | Claim | Fuel billed at 31.5%. The agreement rate is 28.5% (Supplement 1, paragraph 1, and Table FS-12). | 191 |
| Palmetto-Cumberland Express, Inc. | Fuel rate | 604116644 | 3.36 | 2026-10-28 | 2026-05-21 | Claim | Fuel billed at 31.5%. The agreement rate is 28.5% (Supplement 1, paragraph 1, and Table FS-12). | 192 |
| Palmetto-Cumberland Express, Inc. | Fuel rate | 604116649 | 16.7 | 2026-10-31 | 2026-05-21 | Claim | Fuel billed at 31.5%. The agreement rate is 28.5% (Supplement 1, paragraph 1, and Table FS-12). | 193 |
| Palmetto-Cumberland Express, Inc. | Fuel rate | 604116659 | 17.03 | 2026-10-31 | 2026-05-21 | Claim | Fuel billed at 31.5%. The agreement rate is 28.5% (Supplement 1, paragraph 1, and Table FS-12). | 194 |
| Palmetto-Cumberland Express, Inc. | Fuel rate | 604116729 | 8.51 | 2026-10-31 | 2026-05-21 | Claim | Fuel billed at 32.0%. The agreement rate is 29.0% (Supplement 1, paragraph 1, and Table FS-12). | 195 |
| Palmetto-Cumberland Express, Inc. | Fuel rate | 604116784 | 4.22 | 2026-11-03 | 2026-05-21 | Claim | Fuel billed at 32.0%. The agreement rate is 29.0% (Supplement 1, paragraph 1, and Table FS-12). | 196 |
| Palmetto-Cumberland Express, Inc. | Fuel rate | 604116858 | 15.66 | 2026-11-01 | 2026-05-21 | Claim | Fuel billed at 32.0%. The agreement rate is 29.0% (Supplement 1, paragraph 1, and Table FS-12). | 197 |
| Palmetto-Cumberland Express, Inc. | Fuel rate | 604116885 | 12.83 | 2026-11-03 | 2026-05-21 | Claim | Fuel billed at 32.0%. The agreement rate is 29.0% (Supplement 1, paragraph 1, and Table FS-12). | 198 |
| Palmetto-Cumberland Express, Inc. | Fuel rate | 604117039 | 23.83 | 2026-11-03 | 2026-06-04 | Claim | Fuel billed at 32.0%. The agreement rate is 29.0% (Supplement 1, paragraph 1, and Table FS-12). | 213 |
| Palmetto-Cumberland Express, Inc. | Fuel rate | 604117072 | 5.84 | 2026-11-07 | 2026-06-04 | Claim | Fuel billed at 32.0%. The agreement rate is 29.0% (Supplement 1, paragraph 1, and Table FS-12). | 214 |
| Palmetto-Cumberland Express, Inc. | Fuel rate | 604117141 | 4.23 | 2026-11-07 | 2026-06-04 | Claim | Fuel billed at 32.0%. The agreement rate is 29.0% (Supplement 1, paragraph 1, and Table FS-12). | 215 |
| Palmetto-Cumberland Express, Inc. | Fuel rate | 604117441 | 5.87 | 2026-11-10 | 2026-06-04 | Claim | Fuel billed at 32.0%. The agreement rate is 29.0% (Supplement 1, paragraph 1, and Table FS-12). | 216 |
| Palmetto-Cumberland Express, Inc. | Fuel rate | 604117490 | 4.69 | 2026-11-11 | 2026-06-04 | Claim | Fuel billed at 32.0%. The agreement rate is 29.0% (Supplement 1, paragraph 1, and Table FS-12). | 217 |
| Palmetto-Cumberland Express, Inc. | Fuel rate | 604117503 | 17.3 | 2026-11-11 | 2026-06-04 | Claim | Fuel billed at 32.0%. The agreement rate is 29.0% (Supplement 1, paragraph 1, and Table FS-12). | 218 |
| Palmetto-Cumberland Express, Inc. | Fuel rate | 604117555 | 10.13 | 2026-11-14 | 2026-06-04 | Claim | Fuel billed at 32.0%. The agreement rate is 29.0% (Supplement 1, paragraph 1, and Table FS-12). | 219 |
| Palmetto-Cumberland Express, Inc. | Fuel rate | 604117662 | 4.91 | 2026-11-16 | 2026-06-04 | Claim | Fuel billed at 32.0%. The agreement rate is 29.0% (Supplement 1, paragraph 1, and Table FS-12). | 220 |
| Palmetto-Cumberland Express, Inc. | Fuel rate | 604117820 | 15.3 | 2026-11-18 | 2026-06-18 | Claim | Fuel billed at 32.0%. The agreement rate is 29.0% (Supplement 1, paragraph 1, and Table FS-12). | 240 |
| Palmetto-Cumberland Express, Inc. | Fuel rate | 604117859 | 4.6 | 2026-11-18 | 2026-06-18 | Claim | Fuel billed at 32.0%. The agreement rate is 29.0% (Supplement 1, paragraph 1, and Table FS-12). | 241 |
| Palmetto-Cumberland Express, Inc. | Fuel rate | 604117926 | 11.95 | 2026-11-22 | 2026-06-18 | Claim | Fuel billed at 32.0%. The agreement rate is 29.0% (Supplement 1, paragraph 1, and Table FS-12). | 242 |
| Palmetto-Cumberland Express, Inc. | Fuel rate | 604117952 | 3.36 | 2026-11-22 | 2026-06-18 | Claim | Fuel billed at 32.0%. The agreement rate is 29.0% (Supplement 1, paragraph 1, and Table FS-12). | 243 |

… (55 more rows in the original file)

**Sheet: In\_Invoices**

| vendor\_id | scac | carrier\_name | invoice\_no | pro\_no | bill\_type | invoice\_date | received\_date | bol\_no | pickup\_date | billed\_weight | billed\_class | billed\_miles | gross\_charge | discount\_pct | discount\_amt |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| V-10112 | BRFW | Blue Ridge Freightways | 4178819868 | 4178819868 | Original | 2026-06-02 | 2026-06-04 | BC61964 | 2026-06-01 | 4540 | 70/85 |   | 4660.32 | 74 | 3448.64 |
| V-10112 | BRFW | Blue Ridge Freightways | 4178820072 | 4178820072 | Original | 2026-06-04 | 2026-06-05 | BC61975 | 2026-06-03 | 2890 | 85 |   | 2651.86 | 74 | 1962.38 |
| V-10112 | BRFW | Blue Ridge Freightways | 4178820417 | 4178820417 | Original | 2026-06-08 | 2026-06-09 | BC61985 | 2026-06-05 | 1820 | 100/250 |   | 2678.85 | 74 | 1982.35 |
| V-10112 | BRFW | Blue Ridge Freightways | 4178820775 | 4178820775 | Original | 2026-06-09 | 2026-06-10 | BC61995 | 2026-06-08 | 1262 | 175 |   | 2713.8 | 74 | 2008.21 |
| V-10112 | BRFW | Blue Ridge Freightways | 4178821065 | 4178821065 | Original | 2026-06-11 | 2026-06-15 | BC62010 | 2026-06-10 | 4380 | 60 |   | 2354 | 74 | 1741.96 |
| V-10112 | BRFW | Blue Ridge Freightways | 4178821170 | 4178821170 | Original | 2026-06-12 | 2026-06-16 | BC62018 | 2026-06-11 | 1760 | 70 |   | 1609.4 | 74 | 1190.96 |
| V-10112 | BRFW | Blue Ridge Freightways | 4178821238 | 4178821238 | Original | 2026-06-15 | 2026-06-17 | BC62028 | 2026-06-12 | 2600 | 85/92.5 |   | 2385.76 | 74 | 1765.46 |
| V-10112 | BRFW | Blue Ridge Freightways | 4178821755 | 4178821755 | Original | 2026-06-17 | 2026-06-19 | BC62040 | 2026-06-16 | 1925 | 85 |   | 1609.4 | 74 | 1190.96 |
| V-10305 | TSLG | Trade Street Logistics | TSL-20776 |   | Original | 2026-06-18 | 2026-06-19 | BC61856 | 2026-05-14 | 16500 |   |   |   |   |   |
| V-10112 | BRFW | Blue Ridge Freightways | 4178806488BD | 4178806488 | Balance due | 2026-06-18 | 2026-06-22 | BC61424 | 2026-02-19 | 1640 | 175 |   | 1714.24 | 72 | 1234.25 |
| V-10112 | BRFW | Blue Ridge Freightways | 4178822053 | 4178822053 | Original | 2026-06-19 | 2026-06-22 | BC62052 | 2026-06-18 | 1480 | 175 |   | 3182.59 | 74 | 2355.12 |
| V-10140 | PCEX | Palmetto-Cumberland Express | 604119265 | 604119265 | Original | 2026-06-18 | 2026-06-22 | BC62033 | 2026-06-12 | 1640 | 85/100 |   | 1389.46 | 68 | 944.83 |
| V-10140 | PCEX | Palmetto-Cumberland Express | 604119445 | 604119445 | Original | 2026-06-17 | 2026-06-22 | BC62035 | 2026-06-15 | 1720 | 85 |   | 1553 | 68 | 1056.04 |
| V-10140 | PCEX | Palmetto-Cumberland Express | 604119502 | 604119502 | Original | 2026-06-18 | 2026-06-22 | BC62045 | 2026-06-16 | 1660 | 60/250 |   | 2035.57 | 68 | 1384.19 |
| V-10223 | YDVC | Yadkin Valley Carriers | YV-4492 |   | Original | 2026-06-18 | 2026-06-22 | BC62038 | 2026-06-15 | 39900 |   | 409 |   |   |   |
| V-10140 | PCEX | Palmetto-Cumberland Express | 604119551 | 604119551 | Original | 2026-06-19 | 2026-06-23 | BC62047 | 2026-06-17 | 2430 | 70 |   | 1196.29 | 68 | 813.48 |
| V-10140 | PCEX | Palmetto-Cumberland Express | 604111132B | 604111132 | Balance due | 2026-06-22 | 2026-06-24 | BC61296 | 2026-01-20 | 1850 | 175 |   | 805.2 | 68 | 547.54 |
| V-10223 | YDVC | Yadkin Valley Carriers | YV-4496 |   | Original | 2026-06-22 | 2026-06-24 | BC62050 | 2026-06-17 | 24200 |   | 668 |   |   |   |
| V-10112 | BRFW | Blue Ridge Freightways | 4178822563 | 4178822563 | Original | 2026-06-23 | 2026-06-25 | BC62064 | 2026-06-22 | 1650 | 85 |   | 1823.42 | 74 | 1349.33 |
| V-10112 | BRFW | Blue Ridge Freightways | 4178822179 | 4178822179 | Original | 2026-06-22 | 2026-06-26 | BC62057 | 2026-06-19 | 1240 | 92.5 |   | 1054.99 | 74 | 780.69 |
| V-10112 | BRFW | Blue Ridge Freightways | 4178822732 | 4178822732 | Original | 2026-06-24 | 2026-06-26 | BC62075 | 2026-06-23 | 5240 | 60 |   | 3142.95 | 74 | 2325.78 |
| V-10112 | BRFW | Blue Ridge Freightways | 4178822807 | 4178822807 | Original | 2026-06-25 | 2026-06-26 | BC62081 | 2026-06-24 | 1960 | 85 |   | 1609.4 | 74 | 1190.96 |
| V-10223 | YDVC | Yadkin Valley Carriers | YV-4497 |   | Original | 2026-06-24 | 2026-06-26 | BC62063 | 2026-06-19 | 26900 |   | 165 |   |   |   |
| V-10112 | BRFW | Blue Ridge Freightways | 4178822865 | 4178822865 | Original | 2026-06-25 | 2026-06-29 | BC62081 | 2026-06-24 | 1960 | 85 |   | 1609.4 | 74 | 1190.96 |
| V-10112 | BRFW | Blue Ridge Freightways | 4178822928 | 4178822928 | Original | 2026-06-26 | 2026-06-29 | BC62089 | 2026-06-25 | 385 | 100 |   | 521.33 | 74 | 385.78 |
| V-10140 | PCEX | Palmetto-Cumberland Express | 604119679 | 604119679 | Original | 2026-06-23 | 2026-06-29 | BC62058 | 2026-06-19 | 1150 | 92.5 |   | 872.05 | 68 | 592.99 |
| V-10140 | PCEX | Palmetto-Cumberland Express | 604119830 | 604119830 | Original | 2026-06-24 | 2026-06-29 | BC62069 | 2026-06-22 | 2000 | 85/250 |   | 2044.98 | 68 | 1390.59 |
| V-10140 | PCEX | Palmetto-Cumberland Express | 604119902 | 604119902 | Original | 2026-06-25 | 2026-06-29 | BC62078 | 2026-06-23 | 985 | 100 |   | 826.4 | 68 | 561.95 |
| V-10140 | PCEX | Palmetto-Cumberland Express | 604119926 | 604119926 | Original | 2026-06-26 | 2026-06-29 | BC62087 | 2026-06-24 | 640 | 85 |   | 484.67 | 68 | 329.58 |
| V-10223 | YDVC | Yadkin Valley Carriers | YV-4501 |   | Original | 2026-06-26 | 2026-06-29 | BC62072 | 2026-06-22 | 32300 |   | 294 |   |   |   |
| V-10112 | BRFW | Blue Ridge Freightways | 4178823119 | 4178823119 | Original | 2026-06-29 | 2026-07-01 | BC62096 | 2026-06-26 | 1790 | 70/250 |   | 2428.88 | 74 | 1797.37 |
| V-10140 | PCEX | Palmetto-Cumberland Express | 604119830C | 604119830 | Corrected | 2026-06-29 | 2026-07-01 | BC62069 | 2026-06-22 | 2000 | 85/125 |   | 1508.24 | 68 | 1025.6 |
| V-10305 | TSLG | Trade Street Logistics | TSL-20795 |   | Original | 2026-07-01 | 2026-07-02 | BC62102 | 2026-06-26 | 32400 |   |   |   |   |   |
| V-10223 | YDVC | Yadkin Valley Carriers | YV-4504 |   | Original | 2026-06-30 | 2026-07-02 | BC62091 | 2026-06-25 | 29200 |   | 253 |   |   |   |
| V-10297 | BRFW | Blue Ridge Freightways | 417-8818120 | 417-8818120 | Original | 2026-05-20 | 2026-07-06 | BC61884 | 2026-05-19 | 2380 | 85 |   | 2443.07 | 74 | 1807.87 |
| V-10112 | BRFW | Blue Ridge Freightways | 4178823649 | 4178823649 | Original | 2026-07-01 | 2026-07-06 | BC62104 | 2026-06-30 | 2210 | 85 |   | 2027.9 | 74 | 1500.65 |
| V-10112 | BRFW | Blue Ridge Freightways | 4178823729 | 4178823729 | Original | 2026-07-02 | 2026-07-06 | BC62111 | 2026-07-01 | 1735 | 92.5 |   | 2317.8 | 74 | 1715.17 |
| V-10140 | PCEX | Palmetto-Cumberland Express | 604120050 | 604120050 | Original | 2026-06-30 | 2026-07-06 | BC62098 | 2026-06-26 | 2980 | 60 |   | 1271.27 | 68 | 864.46 |
| V-10140 | PCEX | Palmetto-Cumberland Express | 604120265 | 604120265 | Original | 2026-07-02 | 2026-07-06 | BC62107 | 2026-06-30 | 1365 | 85/250 |   | 1480.97 | 68 | 1007.06 |
| V-10140 | PCEX | Palmetto-Cumberland Express | 604120340 | 604120340 | Original | 2026-07-06 | 2026-07-07 | BC62112 | 2026-07-01 | 1890 | 70 |   | 984.6 | 68 | 669.53 |
| V-10112 | BRFW | Blue Ridge Freightways | 4178824422 | 4178824422 | Original | 2026-07-07 | 2026-07-08 | BC62121 | 2026-07-06 | 1605 | 70/100 |   | 2014.44 | 74 | 1490.69 |
|   | HPRT | Harpeth River Transport | HRT-7719 |   | Original | 2026-05-18 | 2026-07-08 | BC61856 | 2026-05-14 | 16500 |   |   |   |   |   |
| V-10305 | TSLG | Trade Street Logistics | TSL-20818 |   | Original | 2026-07-07 | 2026-07-08 | BC62118 | 2026-07-02 | 28700 |   |   |   |   |   |
| V-10223 | YDVC | Yadkin Valley Carriers | YV-4507 |   | Original | 2026-07-06 | 2026-07-08 | BC62117 | 2026-07-01 | 14600 |   | 433 |   |   |   |
| V-10112 | BRFW | Blue Ridge Freightways | 4178824656 | 4178824656 | Original | 2026-07-09 | 2026-07-10 | BC62134 | 2026-07-08 | 610 | 125 |   | 755.79 | 74 | 559.28 |
| V-10140 | PCEX | Palmetto-Cumberland Express | 604120617 | 604120617 | Original | 2026-07-08 | 2026-07-10 | BC62126 | 2026-07-06 | 1330 | 100 |   | 1473.51 | 68 | 1001.99 |
| V-10140 | PCEX | Palmetto-Cumberland Express | 604120708 | 604120708 | Original | 2026-07-09 | 2026-07-13 | BC62129 | 2026-07-07 | 2270 | 85 |   | 1516.81 | 68 | 1031.43 |
| V-10223 | YDVC | Yadkin Valley Carriers | YV-4509 |   | Original | 2026-07-09 | 2026-07-13 | BC62130 | 2026-07-07 | 16000 |   | 381 |   |   |   |

… (more columns in the original file)

**Sheet: In\_Shipments**

| shipment\_id | bol\_no | pickup\_date | direction | ship\_type | order\_no | scac | pro\_no | mode | freight\_terms | other\_end\_name | other\_end\_city | other\_end\_state | other\_end\_zip | site\_type | active\_jobsite |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SH26-1000 | BC61200 | 2026-01-02 | IN | Raw material | PO-46463 | BRFW | 4178800205 | LTL | Prepaid | Rotomold resin supplier | Akron | OH | 44312 | Dock | N |
| SH26-1001 | BC61205 | 2026-01-02 | OUT | Warranty | SO-42010 | PCEX | 604110078 | LTL | Prepaid | Tanglewood Elementary School | Chattanooga | TN | 37406 | School | N |
| SH26-1002 | BC61206 | 2026-01-05 | OUT | Product | SO-43632 | BRFW | 4178800582 | LTL | Prepaid | Harbor View YMCA Camp | Florence | SC | 29501 | Camp | N |
| SH26-1003 | BC61209 | 2026-01-05 | OUT | Product | SO-42414 | PCEX | 604110231 | LTL | Prepaid | Northside Play Installers LLC | Savannah | GA | 31405 | Dock | N |
| SH26-1004 | BC61212 | 2026-01-06 | OUT | Warranty | SO-47694 | BRFW | 4178800684 | LTL | Prepaid | Beaver Dam Play Installers LLC | Greensboro | NC | 27409 | Dock | N |
| SH26-1005 | BC61217 | 2026-01-06 | OUT | Product | SO-47815 | PCEX | 604110315 | LTL | Prepaid | Fairmeadow Middle School | Winston-Salem | NC | 27105 | School | Y |
| SH26-1006 | BC61218 | 2026-01-08 | OUT | Product | SO-43914 | BRFW | 4178800935 | LTL | Prepaid | Fairmeadow Recreation Supply | Charleston | WV | 25309 | Dock | N |
| SH26-1007 | BC61223 | 2026-01-08 | OUT | Product | SO-42382 | BRFW | 4178800944 | LTL | Prepaid | Eastway Elementary School | Harrisburg | PA | 17111 | School | Y |
| SH26-1008 | BC61225 | 2026-01-08 | OUT | Product | SO-41716 | PCEX | 604110420 | LTL | Prepaid | St. Andrews School Outfitters | Macon | GA | 31206 | Dock | N |
| SH26-1009 | BC61229 | 2026-01-09 | OUT | Warranty | SO-42637 | BRFW | 4178801155 | LTL | Prepaid | Hopewell School Outfitters | Akron | OH | 44312 | Dock | N |
| SH26-1010 | BC61231 | 2026-01-09 | OUT | Product | SO-44050 | BRFW | 4178801059 | LTL | Prepaid | St. Andrews School Outfitters | Greensboro | NC | 27409 | Dock | N |
| SH26-1011 | BC61234 | 2026-01-09 | OUT | Product | SO-43156 | PCEX | 604110462 | LTL | Prepaid | Westover Parks &amp; Recreation | Myrtle Beach | SC | 29577 | Park | N |
| SH26-1012 | BC61238 | 2026-01-09 | OUT | Product | SO-46659 | PCEX | 604110460 | LTL | Prepaid | Westover Recreation Supply | Greenville | SC | 29607 | Dock | N |
| SH26-1013 | BC61239 | 2026-01-09 | OUT | Product | SO-45364 | YDVC | YV-4403 | TL | Prepaid | St. Andrews Sports Complex | Chattanooga | TN | 37406 | Jobsite TL | N |
| SH26-1014 | BC61244 | 2026-01-12 | OUT | Product | SO-44722 | BRFW | 4178801521 | LTL | Prepaid | St. Andrews Parks &amp; Recreation | Norfolk | VA | 23502 | Park | N |
| SH26-1015 | BC61246 | 2026-01-12 | OUT | Product | SO-44187 | PCEX | 604110640 | LTL | Prepaid | Oakdale Primary School | Chattanooga | TN | 37406 | School | N |
| SH26-1016 | BC61250 | 2026-01-13 | OUT | Warranty | SO-46316 | PCEX | 604110703 | LTL | Prepaid | Mill Creek Recreation Supply | Durham | NC | 27703 | Dock | N |
| SH26-1017 | BC61251 | 2026-01-13 | OUT | Product | SO-44581 | TSLG | TSL-20619 | TL | Prepaid | Clear Run Community Park | Pittsburgh | PA | 15205 | Jobsite TL | N |
| SH26-1018 | BC61256 | 2026-01-14 | OUT | Product | SO-43077 | PCEX | 604110791 | LTL | Prepaid | Tanglewood Recreation Supply | New Bern | NC | 28560 | Dock | N |
| SH26-1019 | BC61257 | 2026-01-15 | IN | Raw material | PO-40230 | BRFW | 4178801902 | LTL | Prepaid | Castings supplier | Chattanooga | TN | 37406 | Dock | N |
| SH26-1020 | BC61262 | 2026-01-15 | OUT | Product | SO-44258 | PCEX | 604110848 | LTL | Prepaid | St. Andrews Recreation Supply | Richmond | VA | 23231 | Dock | N |
| SH26-1021 | BC61264 | 2026-01-15 | OUT | Product | SO-45316 | PCEX | 604110826 | LTL | Prepaid | Tanglewood Parks Dealer Whse | Rock Hill | SC | 29730 | Dock | N |
| SH26-1022 | BC61268 | 2026-01-16 | OUT | Product | SO-40739 | PCEX | 604110873 | LTL | Prepaid | Oakdale Baptist Church | Roanoke | VA | 24012 | Church | N |
| SH26-1023 | BC61269 | 2026-01-16 | OUT | Product | SO-40430 | PCEX | 604110861 | LTL | Prepaid | Hopewell Elementary School | North Charleston | SC | 29418 | School | N |
| SH26-1024 | BC61273 | 2026-01-16 | OUT | Product | SO-40731 | PCEX | 604110890 | LTL | Prepaid | St. Andrews Play Installers LLC | Richmond | VA | 23231 | Dock | N |
| SH26-1025 | BC61275 | 2026-01-19 | OUT | Warranty | SO-43958 | BRFW | 4178802425 | LTL | Prepaid | Hopewell YMCA Camp | Gainesville | GA | 30501 | Camp | N |
| SH26-1026 | BC61278 | 2026-01-19 | IN | Raw material | PO-45103 | BRFW | 4178802364 | LTL | Prepaid | Rotomold resin supplier | Akron | OH | 44312 | Dock | N |
| SH26-1027 | BC61282 | 2026-01-19 | OUT | Product | SO-47026 | BRFW | 4178802395 | LTL | Prepaid | Fairmeadow School Outfitters | Raleigh | NC | 27610 | Dock | N |
| SH26-1028 | BC61284 | 2026-01-19 | OUT | Warranty | SO-43946 | BRFW | 4178802410 | LTL | Prepaid | Eastway Play Installers LLC | Chattanooga | TN | 37406 | Dock | N |
| SH26-1029 | BC61287 | 2026-01-19 | OUT | Warranty | SO-41968 | BRFW | 4178802474 | LTL | Prepaid | Ashbury Play Installers LLC | Norfolk | VA | 23502 | Dock | N |
| SH26-1030 | BC61291 | 2026-01-19 | OUT | Product | SO-46252 | PCEX | 604111071 | LTL | Prepaid | Oakdale Recreation Supply | Macon | GA | 31206 | Dock | N |
| SH26-1031 | BC61295 | 2026-01-19 | OUT | Product | SO-41141 | PCEX | 604111069 | LTL | Prepaid | Hopewell Lutheran Church | Greensboro | NC | 27409 | Church | Y |
| SH26-1032 | BC61296 | 2026-01-20 | OUT | Product | SO-45479 | PCEX | 604111132 | LTL | Prepaid | Rocky Fork Parks Dealer Whse | Macon | GA | 31206 | Dock | N |
| SH26-1033 | BC61301 | 2026-01-21 | OUT | Product | SO-48370 | PCEX | 604111185 | LTL | Prepaid | Westover Community Park | Macon | GA | 31206 | Park | N |
| SH26-1034 | BC61303 | 2026-01-21 | OUT | Warranty | SO-44175 | PCEX | 604111168 | LTL | Prepaid | Northside Community Park | Greensboro | NC | 27409 | Park | N |
| SH26-1035 | BC61307 | 2026-01-22 | OUT | Product | SO-45203 | YDVC | YV-4405 | TL | Prepaid | St. Andrews Elementary School | Raleigh | NC | 27610 | Jobsite TL | N |
| SH26-1036 | BC61309 | 2026-01-23 | OUT | Product | SO-40490 | BRFW | 4178802993 | LTL | Prepaid | Eastway Greenway Park | Harrisburg | PA | 17111 | Park | N |
| SH26-1037 | BC61313 | 2026-01-23 | OUT | Product | SO-45034 | BRFW | 4178802940 | LTL | Prepaid | Ashbury Methodist Church | Lexington | KY | 40511 | Church | N |
| SH26-1038 | BC61315 | 2026-01-26 | IN | Raw material | PO-47655 | BRFW | 4178803332 | LTL | Prepaid | Steel tube supplier | Birmingham | AL | 35211 | Dock | N |
| SH26-1039 | BC61319 | 2026-01-26 | OUT | Warranty | SO-40224 | BRFW | 4178803330 | LTL | Prepaid | Rocky Fork Play Installers LLC | Columbus | OH | 43207 | Dock | N |
| SH26-1040 | BC61320 | 2026-01-26 | OUT | Product | SO-41931 | BRFW | 4178803347 | LTL | Prepaid | Beaver Dam Parks Dealer Whse | Savannah | GA | 31405 | Dock | N |
| SH26-1041 | BC61325 | 2026-01-26 | OUT | Product | SO-48082 | PCEX | 604111467 | LTL | Prepaid | Rocky Fork Child Development Center | Savannah | GA | 31405 | Military | N |
| SH26-1042 | BC61328 | 2026-01-26 | OUT | Product | SO-41454 | PCEX | 604111457 | LTL | Prepaid | Northside Lutheran Church | Chattanooga | TN | 37406 | Church | Y |
| SH26-1043 | BC61330 | 2026-01-26 | OUT | Product | SO-48775 | YDVC | YV-4409 | TL | Prepaid | Beaver Dam Sports Complex | Richmond | VA | 23231 | Jobsite TL | N |
| SH26-1044 | BC61332 | 2026-01-27 | OUT | Product | SO-43200 | PCEX | 604111485 | LTL | Prepaid | Stonebridge Baptist Church | Myrtle Beach | SC | 29577 | Church | N |
| SH26-1045 | BC61337 | 2026-01-27 | OUT | Product | SO-47170 | PCEX | 604111515 | LTL | Prepaid | Rocky Fork Middle School | Florence | SC | 29501 | School | N |
| SH26-1046 | BC61338 | 2026-01-28 | OUT | Product | SO-41423 | TSLG | TSL-20628 | TL | Prepaid | Hopewell Community Park | Mobile | AL | 36619 | Jobsite TL | N |
| SH26-1047 | BC61343 | 2026-02-02 | OUT | Product | SO-42839 | BRFW | 4178804282 | LTL | Prepaid | Hopewell Lutheran Church | Pittsburgh | PA | 15205 | Church | N |
| SH26-1048 | BC61345 | 2026-02-02 | OUT | Product | SO-46183 | BRFW | 4178804238 | LTL | Prepaid | Fairmeadow YMCA Camp | Columbus | OH | 43207 | Camp | Y |
| SH26-1049 | BC61349 | 2026-02-02 | OUT | Product | SO-47833 | PCEX | 604111845 | LTL | Prepaid | Beaver Dam Charter School | Roanoke | VA | 24012 | School | N |
| SH26-1050 | BC61352 | 2026-02-02 | OUT | Product | SO-41443 | PCEX | 604111866 | LTL | Prepaid | Pinecrest School Outfitters | Raleigh | NC | 27610 | Dock | N |
| SH26-1051 | BC61353 | 2026-02-02 | OUT | Product | SO-41702 | YDVC | YV-4412 | TL | Prepaid | Northside Community Park | Orlando | FL | 32824 | Jobsite TL | N |
| SH26-1052 | BC61356 | 2026-02-02 | OUT | Product | SO-46142 | YDVC | YV-4416 | TL | Prepaid | Northside Parks &amp; Recreation | Chattanooga | TN | 37406 | Jobsite TL | N |
| SH26-1053 | BC61361 | 2026-02-04 | OUT | Product | SO-40473 | BRFW | 4178804530 | LTL | Prepaid | Fairmeadow Middle School | Roanoke | VA | 24012 | School | Y |
| SH26-1054 | BC61362 | 2026-02-04 | OUT | Product | SO-41470 | PCEX | 604111959 | LTL | Prepaid | St. Andrews School Outfitters | Savannah | GA | 31405 | Dock | N |
| SH26-1055 | BC61365 | 2026-02-05 | OUT | Product | SO-41288 | YDVC | YV-4420 | TL | Prepaid | Westover Parks &amp; Recreation | Atlanta | GA | 30336 | Jobsite TL | N |
| SH26-1056 | BC61368 | 2026-02-06 | OUT | Product | SO-47307 | PCEX | 604112073 | LTL | Prepaid | Westover Parks Dealer Whse | Rock Hill | SC | 29730 | Dock | N |
| SH26-1057 | BC61372 | 2026-02-09 | OUT | Product | SO-43436 | BRFW | 4178805208 | LTL | Prepaid | Westover Lutheran Church | Tampa | FL | 33619 | Church | N |
| SH26-1058 | BC61375 | 2026-02-09 | IN | Raw material | PO-43029 | BRFW | 4178805188 | LTL | Prepaid | Steel tube supplier | Birmingham | AL | 35211 | Dock | N |

… (260 more rows and more columns in the original file)

**Sheet: In\_Evidence**

| Invoice or PRO | BOL | Document | Certified scale weight, lb | Measured cubic feet | Density (formula) | Class by density (formula) | Liftgate used (Y/N) | Construction site (Y/N) | Second attempt made (Y/N) | First attempt failed through carrier (Y/N) | Appointment | Arrived | Released | Times signed by site (Y/N) | Detention hours owed (formula) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4178820775 | BC61995 | W&amp;I certificate 88-20471 | 1262 | 193 | 6.5389 | 125 |   |   |   |   |   |   |   |   |   |
| 4178822053 | BC62052 | W&amp;I certificate 88-20655 | 1480 | 316.67 | 4.6736 | 175 |   |   |   |   |   |   |   |   |   |
| 604111132 | BC61296 | Freight inspection report 26-01187 | 1850 | 353.34 | 5.2358 | 175 |   |   |   |   |   |   |   |   |   |
| 4178822179 | BC62057 | Delivery receipt, June 22 |   |   |   |   | N |   |   |   |   |   |   |   |   |
| 4178821755 | BC62040 | Delivery receipt, June 17 |   |   |   |   | Y | Y |   |   |   |   |   |   |   |
| 4178820417 | BC61985 | Delivery receipt, June 8 |   |   |   |   | Y |   |   |   |   |   |   |   |   |
| 604119265 | BC62033 | Delivery record, June 15 and 16 |   |   |   |   |   |   | Y | Y |   |   |   |   |   |
| YV-4501 | BC62072 | Driver detention log, June 23 |   |   |   |   |   |   |   |   | 09:00 | 07:05 | 14:20 | Y | 3.25 |
| TSL-20776 | BC61856 | Rate confirmation, TSL load 88134 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| TSL-20795 | BC62102 | Rate confirmation, TSL load 88521 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| TSL-20818 | BC62118 | Rate confirmation, TSL load 88607 |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (133 more rows and more columns in the original file)

**Sheet: In\_Decisions**

| Invoice | Treatment | Timing | Wording for the carrier | Internal note (not sent) | Owner | Date sent to carrier | Carrier reply |
|---|---|---|---|---|---|---|---|
| TSL-20776 | HOLD |   | Harpeth River Transport, Inc. has also billed us for this load and says you have not paid it. Our rate of \$2,850.00 is not in dispute. We will release payment once, when we have a written agreement signed by you and Harpeth that says who is paid what and releases us. Please send your carrier rate … | One load, two claimants. The total we owe is \$2,850.00 at most. |   |   |   |
| HRT-7719 | HOLD |   | You say Trade Street Logistics, LLC engaged you for this load. It has also billed us for it. We are holding the funds and have paid neither party. We will release payment once, when we have a written agreement signed by you and Trade Street that says who is paid what and releases us. Please send … | Letter sets a July 20 deadline. No vendor record. Counsel should see the reply before it goes. The invoice copy and delivery receipt the letter mentions are not in the AP folder. |   |   |   |
| TSL-20795 |   | NEXT RUN | Before we release this invoice on its due run, please send proof that the motor carrier on TSL load 88521 has been paid, or its written waiver. | Stays off every run until this row is cleared. Clear it when the proof arrives. |   |   |   |
| TSL-20818 |   | NEXT RUN | Before we release the undisputed amount, please send proof that the motor carrier on TSL load 88607 has been paid, or its written waiver. | Stays off every run until this row is cleared. Clear it when the proof arrives. |   |   |   |
| 4178820417 |   |   |   | Customer Service asked us to hold or deduct \$3,860.00 for damage. Item 340 bars set-off, and holding it costs the discount. Pay in full. File the cargo claim separately by March 8, 2027. |   |   |   |
| 4178822865 |   |   |   | Two TMS records, SH26-1293 and SH26-1294, carry the same bill of lading and order. Void one once Blue Ridge confirms a single pickup. |   |   |   |

… (11 more sheets in the original file: In\_Diesel, In\_Paid, In\_Vendors, Dispute\_Archive, Settings, Terms, LTL\_Rates, Zones, Fuel\_Tables, Rate, Past\_Payments)

## Memo\_Freight\_Run\_2026-07-16.docx

[Open the file](output/Memo_Freight_Run_2026-07-16.docx) · Word document, 40 KB

**MEMO**

**To:** Carolyn Henderson, Controller **From:** Tariq Santiago, Logistics Analyst **Date:** July 15, 2026  
**Re:** First in-house freight run, July 16

**Thursday’s run pays 19 invoices for \$18,446.60, which is \$53.40 under the cap.** It covers everything that would be expensive to pay late. Another 22 invoices (\$19,426.86) wait for July 30, and that costs \$17.72. We are not paying \$11,049.78 of what was billed. Summit overpaid \$2,371.33 that we can still claim, and the first deadline is **Monday, July 20**. I need decision 1 below before AP loads the file Thursday morning, and decision 2 by Friday.

##### What goes Thursday, what waits, and what it costs

| **Paid July 16**           | **Invoices** | **Amount**      | **Why it goes now**                                                                           |
|----------------------------|--------------|-----------------|-----------------------------------------------------------------------------------------------|
| Blue Ridge                 | 7            | \$6,584.51      | If funds arrive after day 45 we lose the 74% discount. On these seven that is about \$16,575. |
| Crescent, for Yadkin loads | 5            | \$7,279.75      | 5% late charge after day 30, \$363.99 in all.                                                 |
| Palmetto                   | 7            | \$4,582.34      | 1.5% late charge after day 30.                                                                |
| **Total**                  | **19**       | **\$18,446.60** |                                                                                               |

The \$17.72 is the Palmetto late charge on three invoices (604119679, 604119902, 604119926; \$1,181.21). Leaving those three is the cheapest way under the cap. The other 19 wait free. Seven of them are Blue Ridge invoices (\$5,396.98) that must go on July 30, or we lose about \$13,032 in discounts. Both discount figures include the fuel that would follow.

##### What we are not paying, and why

- **Returned unpaid, \$3,989.31.** A Blue Ridge “second notice” that Summit paid June 18 (\$1,036.76). A Palmetto bill replaced by the corrected one in this run (\$960.34). A second Blue Ridge bill for one shipment (\$759.16). A collect shipment that our customer owes (\$621.06). A Blue Ridge balance-due bill sent 118 days after the original, against a 90-day limit (\$611.99).

- **Disputed, \$1,810.47 on 11 invoices.** We pay the rest of each one. Blue Ridge \$912.74: a missed weight break, a class raised on faulty arithmetic, and three unsupported extra charges. Yadkin \$438.28: 84 extra miles, and detention counted from an early arrival. Palmetto \$247.45: fuel 3 points too high, a missed weight break, a redelivery that was its own fault, and an uncapped site charge. Trade Street \$212.00: fuel added to an all-in rate.

- **Held, \$5,250.00.** Trade Street (\$2,850.00) and Harpeth River (\$2,400.00) have both billed the May 14 Memphis load. Trade Street hired Harpeth and has not paid it. We owe \$2,850.00 at most.

##### What Summit paid that we should get back

| **Carrier and error**                                                         | **Amount**     | **Last day to claim**          |
|-------------------------------------------------------------------------------|----------------|--------------------------------|
| Palmetto 604110890, billed 3,970 lb on a 1,900 lb shipment                    | \$446.54       | **July 20, 2026**              |
| Palmetto 604112239, 58% discount taken instead of 68%                         | \$191.16       | August 11, 2026                |
| Palmetto fuel, 3 points too high on all 43 invoices for pickups since April 1 | \$477.43       | October 4 to December 15, 2026 |
| Blue Ridge 417-8811540, shipment paid twice                                   | \$935.75       | March 31, 2027                 |
| Blue Ridge, old 72% discount on six early-April shipments                     | \$320.45       | April 2 to 10, 2027            |
| **Total**                                                                     | **\$2,371.33** |                                |

One more Palmetto overcharge, \$580.44 on 604110231, ran out of time July 7. I would still ask for it as goodwill. The Palmetto dates rest on the federal 180-day rule (49 U.S.C. 13710), because our pricing letter sets no limit. Counsel should confirm. One letter sent by Friday covers every Palmetto item.

##### Exposure you should know about

- **Crescent could bill us again for \$10,796.46.** AP received its assignment notice on June 12. Summit then paid seven Yadkin invoices to Yadkin, on June 18 and July 2. We should ask Crescent in writing whether it got the money. If not, Yadkin owes it back.

- **Trade Street may not be paying its carriers.** If so, others could come to us as Harpeth has. We have two more of its loads open (\$4,215.00), and Summit paid it for 11 since January (\$22,280.00).

- **Thursday has no slack.** Blue Ridge invoice 4178819868 reaches day 45 on Friday, the day funds land. Our written dispute on it (\$202.16) is due the same day.

- **Cedar Grove damage, \$3,860.00.** Customer Service wants it deducted. The agreement bars that, so we pay the freight and file a cargo claim by March 8, 2027. Liability is \$10 per pound per package, so full recovery needs a damaged carton of 386 lb or more.

- **Blue Ridge underbilled us \$102.93** on 4178822732. It can bill the difference until September 22.

##### Decisions I need from you

|     | **Question**                                        | **My recommendation**                                                                                                                                                                                                                        | **By**       |
|-----|-----------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------|
| 1   | Who gets the Yadkin money?                          | Crescent. Only Crescent’s own signed release changes that. Yadkin’s letter and emailed bank details do not. The file is built this way, and Linh should call Crescent on the number on file first. Holding the five invoices costs \$363.99. | Thu a.m.     |
| 2   | Memphis load: Trade Street or Harpeth?              | Neither yet. Offer one settlement signed by both: \$2,400.00 to Harpeth, \$450.00 to Trade Street. Harpeth goes to its lawyers after July 20, so counsel should clear our reply now.                                                         | Fri, July 17 |
| 3   | Release the other two Trade Street loads July 30?   | Only with proof that the carriers were paid.                                                                                                                                                                                                 | July 24      |
| 4   | What is the July 30 cap?                            | At least \$25,000. We have \$24,948.03 in sight, including \$5,503.45 shipped but not yet invoiced. At \$18,500 nothing in sight picks up a charge, but about \$6,450 rolls to August 13, before any new invoices.                           | July 24      |
| 5   | Dispute Palmetto’s fuel error inside the tolerance? | Yes, from July 30. FIN-07 makes us pay it as billed today: \$118.49 on ten invoices in this queue.                                                                                                                                           | July 24      |

##### What I would change in FIN-07

- **2.2 Tolerance.** Exclude repeat errors. Palmetto’s fuel error fit inside the tolerance on all 43 paid invoices.

- **2.6 Factored carriers.** Pay the factor from the day its notice arrives until the factor itself releases us in writing.

- **2.7 Brokers.** Require proof that the motor carrier was paid before we pay the broker.

- **3.1 Duplicates.** Check the bill of lading, and the invoice number without punctuation, against everything paid. Close V‑10297, a second Blue Ridge record with no W-9. It let the \$935.75 duplicate through.

- **4.1 Runs.** Pay in order of what waiting costs. Allow an off-cycle run with your approval when a discount is at risk.

- **7 Deadlines.** Add dispute and claim limits by carrier: Blue Ridge 45 days to dispute and 12 months to claim, Palmetto 180 days.
