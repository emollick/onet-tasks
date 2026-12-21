# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DSL\_meeting\_notes\_2026-01-08.docx

[Open the file](inputs/DSL_meeting_notes_2026-01-08.docx) · Word document, 38 KB

#### Daily Service Level (DSL): what people need

Meeting notes, Thursday January 8, 2026, 1:30 to 3:00, Jackson office. Notes by Opal Butler.  
There: Kimberly Henry, Rebecca Tucker, Gloria Pena, Nicole Myers, Pamela Valdez, Carol Ray, Graciela Lynch, Opal.

##### Where we are

Nicole builds the service level numbers by hand every morning in Excel. She gets ordered from the order register, shipped from the invoice register, and the scratches (items already out when the order closed, so they never drop to the warehouse) from a third printout. It goes out around 9:30, when the trucks are gone, the buyers have placed their POs and the reps have already been yelled at by the stores. DSL replaces all of that. Nicole is the business owner.

##### What counts

- Regular and ad orders shipping that day, both DCs. No drop ships, no credits. Lines the store cancelled before cutoff don't count.

- Scratches count as shorts. Everybody agreed on this, Nicole twice. Give them reason 00, "Out at order close", since Pamela's codes only start once the warehouse has the line.

- Repack items are ordered in eaches. Wherever we show cases on SL-1 and SL-2, turn eaches into cases by the pack, part cases to one decimal.

- If an item or a line was short for more than one reason, show the reason with the most short quantity.

- The day is the ship date, even though most of the picking is the night before.

##### SL-1 Summary

For Kimberly, both DC managers, Rebecca, Gloria and Nicole, all of them the whole thing. Kimberly runs a 5:45 call with the DC managers and wants it by 5:30 to decide where to put people that day and whether to hold or rerun a truck. Rebecca and Gloria use it to see which department to chase first. Nicole will use it for the monthly service report to the owners. PDF by email. Month to date is by calendar month. We go live Monday March 2, so the month starts clean and nothing has to be loaded from Nicole's spreadsheet.

##### SL-2 Buyer Shorts Worklist

One for each buyer code, own items only, and Rebecca gets one with everybody on it. By 6:30, when they sit down. They work it top to bottom: call the vendor, move up an appointment, or place an emergency PO before the 10:00 vendor cutoff. They want Excel so they can filter and type in it.

- On hand is after last night's shipments, less anything on hold.

- Next PO is the earliest one still open for that item and DC with quantity left to receive. Use the dock appointment date if there is one, otherwise the due date. Rebecca wants the appointments that came in overnight, not yesterday's.

- Short at cost uses current item cost.

Gloria asked if reps could have this too. Rebecca said no because of the cost on it, and Gloria was fine with that.

##### SL-3 Territory Shorts Notice

One for each territory to its rep. Gloria and the customer service desk each get one with all territories. Reps are on the road by 6:45 and want it by 6:15 so they can call the store before the truck backs in, and offer something else. Customer service uses it to answer the phone without digging. PDF by email. Gloria does not want warehouse talk in front of stores, so the reasons read:

| Reason code | What SL-3 says  |
|-------------|-----------------|
| 00, 10      | Out of stock    |
| 30, 60      | Quality hold    |
| 50          | Left off truck  |
| 20, 40, 90  | Warehouse short |

- Expected back: "In stock now" if we have on hand (same on hand as SL-2). Otherwise the next PO date, same rule as SL-2. If there is no open PO, "No date - call buyer".

##### SL-4 Warehouse Short Log

Only what the warehouse shorted, no scratches. One copy printed in each DC's shipping office by 5:30 for the day shift supervisors, own DC only. They walk the slots before the aisles get busy: fix the replenishment, pull the bad product, find the missing cases. The inventory control lead at each DC gets the same thing by email as a PDF and counts those slots. Pamela gets both DCs by email to keep an eye on how the reason codes are being used.

##### When

- Runs every ship day, Monday through Saturday. No trucks, no reports (Sundays, Christmas, New Year's).

- Saturday's goes out Saturday like any other day. Buyers and reps are off, so theirs will be sitting there Monday next to Monday's. Keep them as two separate sets.

- If somebody has no shorts, send it anyway saying "No shorts", so they know it ran.

- If the ship confirms for both DCs aren't in by 5:15, send a one-line "running late" to everyone who gets SL-1 and SL-4. Same for SL-2 and SL-3 people if theirs hasn't started by 6:00. Kimberly: "I'd rather know it's late than wonder." Carol's operators phone the shipping offices, since the supervisors have no mailbox. IS Operations gets a copy of every late message.

- Graciela tried the queries against one full day. Matching orders to the ship confirms took 5 minutes. After that SL-1 took 1, SL-2 took 7, SL-3 took 5 and SL-4 took 2, and that includes getting them sent or printed.

##### Not now

- Sending shorts straight to the stores' ordering site. Phase 2.

- Service level by vendor. Rebecca will think about what she wants.

## DSL\_report\_mockups.xlsx

[Open the file](inputs/DSL_report_mockups.xlsx) · Excel workbook, 14 KB

**Sheet: SL-1 Summary**

| OLD TRACE WHOLESALE GROCERY CO. |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SL-1  Daily Service Level Summary |   |   |   |   |   |   |   |   |   |   |   |
| Ship date 01/09/2026        (figures are made up, layout only) |   |   |   |   |   |   |   |   |   |   |   |
| DC | Dept | Dept Name | Lines Ordered | Cases Ordered | Cases Shipped | Cases Short | Fill Rate % | Short at Order Close | Short in Warehouse | Lost Sales \$ | Month to Date Fill Rate % |
| 01 | 10 | GROCERY | 13210 | 22760 | 21941 | 819 | 0.964 | 501 | 318 | 19574.1 | 0.971 |
| 01 | 15 | BEVERAGE &amp; PAPER | 3105 | 12415 | 12148 | 267 | 0.9785 | 96 | 171 | 4111.8 | 0.976 |
| 01 | 60 | HBC &amp; GEN MDSE | 4022 | 1204.5 | 1149 | 55.5 | 0.9539 | 41.3 | 14.2 | 2486.4 | 0.952 |
| 01 | 65 | CANDY &amp; TOBACCO | 2069 | 1377.3 | 1345.2 | 32.1 | 0.9767 | 22.6 | 9.5 | 1964.52 | 0.979 |
| DC01 TOTAL |   |   | 22406 | 37756.8 | 36583.2 | 1173.6 | 0.9689 | 660.9 | 512.7 | 28136.8 | 0.973 |
| 02 | 20 | FROZEN | 3390 | 5218 | 5056 | 162 | 0.969 | 88 | 74 | 5135.4 | 0.964 |
| 02 | 30 | DAIRY &amp; DELI | 3874 | 8846 | 8653 | 193 | 0.9782 | 131 | 62 | 4651.3 | 0.978 |
| 02 | 40 | MEAT | 1288 | 3907 | 3821 | 86 | 0.978 | 57 | 29 | 5039.6 | 0.972 |
| 02 | 50 | PRODUCE | 1705 | 4460 | 4273 | 187 | 0.9581 | 139 | 48 | 4170.1 | 0.959 |
| DC02 TOTAL |   |   | 10257 | 22431 | 21803 | 628 | 0.972 | 415 | 213 | 18996.4 | 0.971 |
| ALL |   |   | 32663 | 60187.8 | 58386.2 | 1801.6 | 0.9701 | 1075.9 | 725.7 | 47133.2 | 0.972 |
| Notes (Nicole) |   |   |   |   |   |   |   |   |   |   |   |
| - One page. Kimberly reads this on her phone on the way in. |   |   |   |   |   |   |   |   |   |   |   |
| - Fill rate = cases shipped / cases ordered. MTD is total shipped / total ordered for the month so far, not an average of the daily percents. |   |   |   |   |   |   |   |   |   |   |   |
| - Lost sales = what the short would have sold for. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: SL-2 Buyer Worklist**

| OLD TRACE WHOLESALE GROCERY CO. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SL-2  Buyer Shorts Worklist |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Buyer 110   Ship date 01/09/2026        (figures are made up, layout only) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Buyer | Vendor # | Vendor Name | Item | Description | Pack / Size | DC | Cases Ordered | Cases Shipped | Cases Short | Main Reason | On Hand (cases) | Next PO # | Next PO Date | Next PO Open Qty | Short at Cost \$ |
| 110 | 209915 | TIDEWATER PACKING | 339563 | CHUNK LIGHT TUNA | 48/5 OZ | 01 | 212 | 96 | 116 | Out at order close | 0 | 4118206 | 01/13/2026 | 480 | 4287.36 |
| 110 | 207730 | CRESCENT MILLING CO | 422575 | SELF RISING FLOUR | 8/5 LB | 01 | 340 | 196 | 144 | Out at order close | 0 | 4118177 | 01/12/2026 | 1120 | 2672.64 |
| 110 | 204417 | DELTA VALLEY CANNING | 281505 | CUT GREEN BEANS | 24/14.5 OZ | 01 | 418 | 322 | 96 | Out at order close | 0 | 4118233 | 01/14/2026 | 960 | 1336.32 |
| 110 | 211086 | GULF SOUTH FOODS BROKERAGE | 235639 | VEGETABLE OIL | 9/48 OZ | 01 | 151 | 127 | 24 | Slot empty, reserve in rack (not replenished) | 216 | 4118301 | 01/20/2026 | 540 | 723.6 |
| 110 | 211086 | GULF SOUTH FOODS BROKERAGE | 22034 | CANE SYRUP | 12/24 OZ | 01 | 38 | 20 | 18 | Short dated or out of date | 14 |   |   |   | 594 |
| 110 | 211086 | GULF SOUTH FOODS BROKERAGE | 341106 | MAYONNAISE | 12/30 OZ | 01 | 166 | 154 | 12 | Damaged at pick | 88 | 4118301 | 01/20/2026 | 300 | 416.16 |
| Notes (Nicole) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| - One line per item, only items with a short. Biggest short at cost on top. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| - Each buyer gets their own codes only. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: SL-3 Territory Notice**

| OLD TRACE WHOLESALE GROCERY CO. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SL-3  Territory Shorts Notice |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Territory 06 Copiah - Simpson   Ship date 01/09/2026        (layout only) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Terr | Customer # | Store | Order # | Route | Stop | Item | Description | Pack / Size | Unit | Ordered | Shipped | Short | Reason | Expected Back |
| 06 | 1004385 | COPIAH COUNTY FOODS #2 | 284465 | R216 | 7 | 204430 | VANILLA WAFERS | 12/11 OZ | CS | 1 | 0 | 1 | Warehouse short | In stock now |
| 06 | 1004385 | COPIAH COUNTY FOODS #2 | 284420 | R216 | 7 | 208091 | CORN FLAKES | 12/18 OZ | CS | 1 | 0 | 1 | Quality hold | In stock now |
| 06 | 1004385 | COPIAH COUNTY FOODS #2 | 284465 | R216 | 7 | 210757 | COLA 2 LITER | 8/2 LTR | CS | 13 | 11 | 2 | Out of stock | 01/13/2026 |
| 06 | 1004385 | COPIAH COUNTY FOODS #2 | 284420 | R216 | 7 | 307118 | CREAMY PEANUT BUTTER | 12/16 OZ | CS | 3 | 0 | 3 | Out of stock | 01/14/2026 |
| 06 | 1004385 | COPIAH COUNTY FOODS #2 | 284465 | R216 | 7 | 307118 | CREAMY PEANUT BUTTER | 12/16 OZ | CS | 4 | 0 | 4 | Out of stock | 01/14/2026 |
| 06 | 1005731 | COPIAH COUNTY FOODS #1 | 284428 | R216 | 5 | 121859 | TOMATO KETCHUP | 16/20 OZ | CS | 2 | 1 | 1 | Quality hold | In stock now |
| 06 | 1005731 | COPIAH COUNTY FOODS #1 | 284428 | R216 | 5 | 226214 | CHOC PEANUT BAR | 36/1.8 OZ | EA | 12 | 3 | 9 | Warehouse short | In stock now |
| 06 | 1005731 | COPIAH COUNTY FOODS #1 | 284428 | R216 | 5 | 409991 | SALTINE CRACKERS | 12/16 OZ | CS | 2 | 1 | 1 | Warehouse short | In stock now |
| 06 | 1005731 | COPIAH COUNTY FOODS #1 | 284428 | R216 | 5 | 425753 | AA BATTERIES 4PK | 24/4 CT | EA | 4 | 2 | 2 | Out of stock | 01/20/2026 |
| 06 | 1006402 | MENDENHALL FOOD CENTER | 284445 | R216 | 9 | 121859 | TOMATO KETCHUP | 16/20 OZ | CS | 3 | 1 | 2 | Warehouse short | In stock now |
| 06 | 1006402 | MENDENHALL FOOD CENTER | 284445 | R216 | 9 | 456280 | LONG GRAIN RICE | 12/2 LB | CS | 2 | 1 | 1 | Out of stock | No date - call buyer |
| Notes (Nicole) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| - Show quantities the way the store ordered them, cases or eaches. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| - One line per order line shorted. Sort by store, then item. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| - Reps open this on a phone, so nothing fancy. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: SL-4 Warehouse Short Log**

| OLD TRACE WHOLESALE GROCERY CO. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SL-4  Warehouse Short Log |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| DC01   Ship date 01/09/2026        (first part of Friday's file, layout only) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| DC | Reason | Reason Text | Slot | Item | Description | Order # | Route | Stop | Unit | To Pick | Picked | Short | Selector | Pick Time |
| 01 | 10 | Slot empty, no reserve in house | A09-084-3 | 97161 | BLACKEYE PEAS CANNED | 284412 | R213 | 4 | CS | 3 | 0 | 3 | 4173 | 01/08 20:58 |
| 01 | 10 | Slot empty, no reserve in house | C09-008-1 | 114959 | VIENNA SAUSAGE | 284412 | R213 | 4 | CS | 3 | 0 | 3 | 4173 | 01/08 21:12 |
| 01 | 10 | Slot empty, no reserve in house | D10-047-2 | 210757 | COLA 2 LITER | 284465 | R216 | 7 | CS | 6 | 4 | 2 | 4137 | 01/08 23:35 |
| 01 | 10 | Slot empty, no reserve in house | R06-068-2 | 425753 | AA BATTERIES 4PK | 284428 | R216 | 5 | EA | 4 | 2 | 2 | 4104 | 01/09 00:08 |
| 01 | 20 | Slot empty, reserve in rack (not replenished) | B16-059-1 | 235639 | VEGETABLE OIL | 284426 | R212 | 3 | CS | 4 | 2 | 2 | 4153 | 01/08 22:30 |
| 01 | 20 | Slot empty, reserve in rack (not replenished) | C05-081-2 | 376062 | QUICK GRITS | 284436 | R215 | 8 | CS | 1 | 0 | 1 | 4121 | 01/09 01:43 |
| 01 | 20 | Slot empty, reserve in rack (not replenished) | R07-066-2 | 226214 | CHOC PEANUT BAR | 284428 | R216 | 5 | EA | 12 | 3 | 9 | 4104 | 01/09 00:26 |
| 01 | 30 | Damaged at pick | C15-073-1 | 208091 | CORN FLAKES | 284420 | R216 | 7 | CS | 1 | 0 | 1 | 4187 | 01/09 01:11 |
| 01 | 40 | Product not found or wrong item in slot | A02-030-5 | 318569 | TURNIP GREENS SEASONED | 284436 | R215 | 8 | CS | 1 | 0 | 1 | 4121 | 01/09 01:40 |
| 01 | 40 | Product not found or wrong item in slot | B01-016-3 | 22034 | CANE SYRUP | 284426 | R212 | 3 | CS | 3 | 2 | 1 | 4153 | 01/08 22:31 |
| 01 | 40 | Product not found or wrong item in slot | B14-082-2 | 121859 | TOMATO KETCHUP | 284445 | R216 | 9 | CS | 3 | 1 | 2 | 4105 | 01/08 22:52 |
| 01 | 40 | Product not found or wrong item in slot | C17-072-3 | 409991 | SALTINE CRACKERS | 284428 | R216 | 5 | CS | 2 | 1 | 1 | 4104 | 01/09 00:20 |
| 01 | 40 | Product not found or wrong item in slot | D12-043-5 | 204430 | VANILLA WAFERS | 284461 | R213 | 4 | CS | 6 | 3 | 3 | 4162 | 01/09 01:39 |
| 01 | 50 | Left on dock, trailer full | E13-079-3 | 460735 | FOAM PLATES 9 IN | 284424 | R213 | 6 | CS | 6 | 0 | 6 | 4134 | 01/09 02:29 |
| 01 | 60 | Short dated or out of date | B14-082-2 | 121859 | TOMATO KETCHUP | 284428 | R216 | 5 | CS | 2 | 1 | 1 | 4104 | 01/09 00:27 |
| 01 | 90 | Selector skip / other | D12-043-5 | 204430 | VANILLA WAFERS | 284465 | R216 | 7 | CS | 1 | 0 | 1 | 4137 | 01/08 23:34 |
| Notes (Nicole) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| - One line per short pick. Sort by reason, then slot, so the supervisor can walk it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| - Must fit landscape letter for the shipping office printer. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

## IS-214\_input\_output\_spec\_form.xlsx

[Open the file](inputs/IS-214_input_output_spec_form.xlsx) · Excel workbook, 15 KB

**Sheet: Cover**

| Old Trace Wholesale Grocery Co.  \|  Information Systems |   |
|---|---|
| Form IS-214   System Input and Output Distribution Specification |   |
| Rev. 6, 03/2024. Add rows as needed. Do not remove sections. |   |
| System name |   |
| System ID |   |
| Purpose (2-3 sentences) |   |
| Business owner |   |
| Prepared by |   |
| Date / version |   |
| Programmer |   |
| Planned go-live |   |
| Run days |   |
| Approvals |   |
| Business owner | Signature / date: |
| Business Systems Manager | Signature / date: |
| IS Operations | Signature / date: |

**Sheet: 1 Input files**

| Section 1   Input files |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| One row per file or table the system reads. Include anything the system keeps for itself. |   |   |   |   |   |   |   |   |   |   |
| Input ID | Source system | Library / path and file name | Contents | Business owner | Key | Updated by job | Ready by (normal / latest seen) | Records read per run (selection) | Used by outputs | Check before use |

**Sheet: 2 Field map**

| Section 2   Field map |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| One row per column of each output, in print order. |   |   |   |   |   |   |   |   |
| Output ID | Col # | Output column | Input ID | Source field(s) | Source type / length | Rule or calculation | Output format | If missing or no match |

**Sheet: 3 Outputs**

| Section 3   Outputs |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| One row per output. |   |   |   |   |   |   |   |   |   |
| Output ID | Name | Contents and level of detail | Split by | Sort | Format | File name | Class (see Codes) | Retention (see Codes) | What it is used for |

**Sheet: 4 Distribution**

| Section 4   Distribution |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| One row per output per position. Use positions from the report directory, not people's names. |   |   |   |   |   |   |   |   |   |
| Output ID | Position | Code | What they receive | Method (see Codes) | Mailbox or printer | Days | Needed by | Action they take with it | Remarks |

**Sheet: 5 Run schedule**

| Section 5   Run schedule |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| One row per job step. |   |   |   |   |   |   |   |   |   |
| Step | What it does | Outputs produced | Starts after (job or event) | Expected start (normal / latest seen) | Run time (min) | Expected finish (normal / latest seen) | Needed by | If late | If it fails |

**Sheet: 6 Notes**

| Section 6   Assumptions and open items |   |   |   |   |
|---|---|---|---|---|
| # | Type (assumption / open) | Item | Who decides | Needed by |

**Sheet: Codes**

| Class |   |   |
|---|---|---|
| 1 | Public | May be given to anyone. |
| 2 | Internal | Company positions that need it. Sales may pass store-level service information to the store it concerns. |
| 3 | Confidential | Anything showing our cost, margin or vendor deals. Only to positions named in Section 4. No shared printers. Stored copy in a restricted folder. |
| 4 | Restricted | Payroll, medical, bank or Social Security data. IS Manager approval before design. |
| Method |   |   |
| EMA | Email, file attached | To the position mailbox. Subject line starts with the output ID and ship date. |
| LNK | Email with link to stored copy | For files over 10 MB. |
| PRT | Printed | Give the printer ID and the number of copies. |
| SFT | Secure file transfer | Outside parties only. |
| Retention of stored copies |   |   |
| 35D | 35 days | Daily operating reports, class 1 or 2 |
| 13M | 13 months | Any class 3 report |
| 25M | 25 months | Daily totals kept for performance history |
| NONE | Not kept | Printed copies (the stored copy is the record) |
| House rules |   |   |
| Addresses |   | Addresses are looked up in the report distribution table ISCTL/RPTDSTP (output ID, split code, method, address), kept by IS Operations. No addresses in programs. |
| File names |   | &lt;output ID&gt;\_&lt;split code or ALL&gt;\_&lt;ship date YYYYMMDD&gt;.&lt;ext&gt;   Example: AR3\_ALL\_20240315.pdf |
| Stored copies |   | \\\\OTFILE01\\RPT\\&lt;output ID&gt;\\ |
| Job starts |   | Jobs start on completion of the job they depend on, not at a clock time, unless the source has no completion message. |
| Control totals |   | Any file received from another system is checked against its trailer before use. |

## PRODDTA\_file\_and\_field\_listing.xlsx

[Open the file](inputs/PRODDTA_file_and_field_listing.xlsx) · Excel workbook, 13 KB

**Sheet: FILES**

| PRODDTA - physical files used by order processing, inventory and purchasing |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Run 01/10/2026 08:14 by CRAY from DSPFD / DSPFFD output. Types: P = packed, A = character. Length of packed fields is digits. |   |   |   |   |   |   |
| LIBRARY | FILE | TEXT | BUSINESS OWNER | RECORDS | UPDATED BY JOB | RECORDS KEPT |
| PRODDTA | ORDHDRP | ORDER HEADER | Customer Service | 26410 | ORDCLOSE | 60 days after ship date, to archive |
| PRODDTA | ORDDTLP | ORDER DETAIL | Customer Service | 1688214 | ORDCLOSE, INVOICE | 60 days after ship date, to archive |
| PRODDTA | ITMMSTP | ITEM MASTER | Procurement | 14892 | ITMSYNC | Permanent |
| PRODDTA | VENMSTP | VENDOR MASTER | Procurement | 1137 | ITMSYNC | Permanent |
| PRODDTA | DPTTBLP | DEPARTMENT TABLE | Procurement | 8 | By hand | Permanent |
| PRODDTA | CUSMSTP | CUSTOMER (STORE) MASTER | Sales | 641 | CUSSYNC | Permanent |
| PRODDTA | TERTBLP | TERRITORY TABLE | Sales | 12 | By hand | Permanent |
| PRODDTA | INVBALP | INVENTORY BALANCE BY ITEM/DC | Distribution | 14417 | INVRELF | Permanent (balances only) |
| PRODDTA | POHDRP | PURCHASE ORDER HEADER | Procurement | 38805 | POAPPT, on-line | 25 months after close |
| PRODDTA | PODTLP | PURCHASE ORDER DETAIL | Procurement | 412960 | POAPPT, on-line | 25 months after close |
| PRODDTA | ROUMSTP | ROUTE MASTER | Transportation | 118 | By hand | Permanent |
| PRODDTA | INVHSTP | INVOICE HISTORY DETAIL | Accounting | 19204377 | INVOICE | 25 months |
| PRODDTA | ITMDLSP | ITEM DEALS AND ALLOWANCES | Procurement | 6230 | On-line | 13 months after deal end |

**Sheet: FIELDS**

| FILE | FIELD | TYPE | LENGTH | DECIMALS | FROM BYTE | KEY | TEXT |
|---|---|---|---|---|---|---|---|
| ORDHDRP | OHORD# | P | 9 | 0 | 1 | 1 | ORDER NUMBER |
| ORDHDRP | OHCUST | P | 7 | 0 | 6 |   | CUSTOMER NUMBER |
| ORDHDRP | OHDC | A | 2 |   | 10 |   | SHIPPING DC 01=JXN 02=HBG |
| ORDHDRP | OHTYPE | A | 1 |   | 12 |   | ORDER TYPE R=REG A=AD D=DROPSHIP C=CREDIT |
| ORDHDRP | OHSTAT | A | 1 |   | 13 |   | STATUS O=OPEN R=RELEASED I=INVOICED |
| ORDHDRP | OHORDT | P | 7 | 0 | 14 |   | ORDER DATE CYYMMDD |
| ORDHDRP | OHORTM | P | 6 | 0 | 18 |   | ORDER TIME HHMMSS |
| ORDHDRP | OHSHDT | P | 7 | 0 | 22 |   | SHIP DATE CYYMMDD |
| ORDHDRP | OHDLDT | P | 7 | 0 | 26 |   | DELIVERY DATE CYYMMDD |
| ORDHDRP | OHROUT | A | 4 |   | 30 |   | ROUTE |
| ORDHDRP | OHSTOP | P | 3 | 0 | 34 |   | STOP ON ROUTE |
| ORDHDRP | OHCPO | A | 15 |   | 36 |   | CUSTOMER PO |
| ORDHDRP | OHLINS | P | 5 | 0 | 51 |   | NUMBER OF LINES |
| ORDHDRP | OHTOTA | P | 11 | 2 | 54 |   | ORDER TOTAL (POSTED BY INVOICE) |
| ORDHDRP | OHTAKE | A | 1 |   | 60 |   | TAKEN BY W=WEB H=HANDHELD P=PHONE |
| ORDHDRP | OHUSER | A | 10 |   | 61 |   | LAST CHANGED BY |
| ORDHDRP | OHCHDT | P | 7 | 0 | 71 |   | LAST CHANGE DATE CYYMMDD |
| ORDDTLP | ODORD# | P | 9 | 0 | 1 | 1 | ORDER NUMBER |
| ORDDTLP | ODLIN# | P | 5 | 0 | 6 | 2 | LINE NUMBER |
| ORDDTLP | ODITEM | P | 6 | 0 | 9 |   | ITEM NUMBER |
| ORDDTLP | ODUOM | A | 2 |   | 13 |   | ORDER UNIT CS=CASE EA=EACH |
| ORDDTLP | ODQORD | P | 7 | 0 | 15 |   | QTY ORDERED IN ODUOM |
| ORDDTLP | ODQALC | P | 7 | 0 | 19 |   | QTY ALLOCATED AT ORDER CLOSE IN ODUOM |
| ORDDTLP | ODQSHP | P | 7 | 0 | 23 |   | QTY SHIPPED IN ODUOM (POSTED BY INVOICE) |
| ORDDTLP | ODPRIC | P | 9 | 4 | 27 |   | SELL PRICE PER ODUOM |
| ORDDTLP | ODEXTP | P | 11 | 2 | 32 |   | EXTENDED PRICE (POSTED BY INVOICE) |
| ORDDTLP | ODCOST | P | 9 | 4 | 38 |   | COST PER ODUOM (POSTED BY INVOICE) |
| ORDDTLP | ODRETL | P | 7 | 2 | 43 |   | SUGGESTED RETAIL |
| ORDDTLP | ODDEAL | A | 8 |   | 47 |   | DEAL NUMBER |
| ORDDTLP | ODSTAT | A | 1 |   | 55 |   | LINE STATUS A=ACTIVE X=CANCELLED |
| ORDDTLP | ODOITM | P | 5 | 0 | 56 |   | OLD ITEM # (PRE 2011) NOT USED |
| ORDDTLP | ODCHDT | P | 7 | 0 | 59 |   | LAST CHANGE DATE CYYMMDD |
| ITMMSTP | IMITEM | P | 6 | 0 | 1 | 1 | ITEM NUMBER |
| ITMMSTP | IMCHKD | P | 1 | 0 | 5 |   | ITEM CHECK DIGIT |
| ITMMSTP | IMDESC | A | 30 |   | 6 |   | ITEM DESCRIPTION |
| ITMMSTP | IMPACK | P | 5 | 0 | 36 |   | PACK - EACHES PER CASE |
| ITMMSTP | IMSIZE | A | 8 |   | 39 |   | SIZE |
| ITMMSTP | IMDEPT | A | 2 |   | 47 |   | DEPARTMENT |
| ITMMSTP | IMBUYR | A | 3 |   | 49 |   | BUYER CODE |
| ITMMSTP | IMOBYR | A | 2 |   | 52 |   | OLD BUYER INITIALS - NOT USED |
| ITMMSTP | IMVEND | P | 6 | 0 | 54 |   | PRIMARY VENDOR |
| ITMMSTP | IMUPC | P | 13 | 0 | 58 |   | CASE UPC |
| ITMMSTP | IMCOST | P | 9 | 4 | 65 |   | CURRENT COST PER CASE |
| ITMMSTP | IMDC | A | 2 |   | 70 |   | STOCKING DC |
| ITMMSTP | IMREPK | A | 1 |   | 72 |   | REPACK (SOLD BY EACH) Y/N |
| ITMMSTP | IMSTAT | A | 1 |   | 73 |   | STATUS A=ACTIVE D=DISCONTINUED S=SEASONAL |
| ITMMSTP | IMCUBE | P | 7 | 3 | 74 |   | CASE CUBE |
| ITMMSTP | IMWGT | P | 7 | 2 | 78 |   | CASE WEIGHT |
| ITMMSTP | IMTI | P | 3 | 0 | 82 |   | PALLET TI |
| ITMMSTP | IMHI | P | 3 | 0 | 84 |   | PALLET HI |
| ITMMSTP | IMLEAD | P | 3 | 0 | 86 |   | LEAD TIME DAYS |
| ITMMSTP | IMRPLC | P | 6 | 0 | 88 |   | REPLACED BY ITEM |
| ITMMSTP | IMADDT | P | 7 | 0 | 92 |   | DATE ADDED CYYMMDD |
| ITMMSTP | IMCHDT | P | 7 | 0 | 96 |   | LAST CHANGE DATE CYYMMDD |
| VENMSTP | VMVEND | P | 6 | 0 | 1 | 1 | VENDOR NUMBER |
| VENMSTP | VMNAME | A | 30 |   | 5 |   | VENDOR NAME |
| VENMSTP | VMADR1 | A | 30 |   | 35 |   | ADDRESS |
| VENMSTP | VMCITY | A | 20 |   | 65 |   | CITY |
| VENMSTP | VMST | A | 2 |   | 85 |   | STATE |

… (74 more rows in the original file)

## SHPCNF\_DC01\_20260109\_first400.csv

[Open the file](inputs/SHPCNF_DC01_20260109_first400.csv) · CSV table, 39 KB

| H | SHPCNF | 01 | 20260109 | 20260109043648 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| D | 01 | 20260109 | 000284412 | 00001 | 4562807 | CS | 1 | 1 | 0 |   | A02-019-4 | 0007300435 | 4173 | 20260108205540 | R213 |
| D | 01 | 20260109 | 000284412 | 00002 | 4230322 | CS | 6 | 6 | 0 |   | D14-027-2 | 0007300435 | 4173 | 20260108205639 | R213 |
| D | 01 | 20260109 | 000284412 | 00002 | 4230322 | CS | 7 | 7 | 0 |   | D14-027-2 | 0007300436 | 4173 | 20260108205732 | R213 |
| D | 01 | 20260109 | 000284412 | 00003 | 2445880 | EA | 3 | 3 | 0 |   | R03-083-2 | 0007300436 | 4173 | 20260108205804 | R213 |
| D | 01 | 20260109 | 000284412 | 00004 | 0971614 | CS | 3 | 0 | 3 | 10 | A09-084-3 | 0007300436 | 4173 | 20260108205846 | R213 |
| D | 01 | 20260109 | 000284412 | 00005 | 3411063 | CS | 6 | 6 | 0 |   | B03-065-5 | 0007300436 | 4173 | 20260108205907 | R213 |
| D | 01 | 20260109 | 000284412 | 00006 | 1687227 | CS | 3 | 3 | 0 |   | E02-082-2 | 0007300436 | 4173 | 20260108205923 | R213 |
| D | 01 | 20260109 | 000284412 | 00007 | 2262145 | EA | 12 | 12 | 0 |   | R07-066-2 | 0007300436 | 4173 | 20260108205941 | R213 |
| D | 01 | 20260109 | 000284412 | 00008 | 4700142 | CS | 1 | 1 | 0 |   | E14-009-1 | 0007300436 | 4173 | 20260108210002 | R213 |
| D | 01 | 20260109 | 000284412 | 00009 | 2815058 | CS | 6 | 6 | 0 |   | A12-054-2 | 0007300436 | 4173 | 20260108210052 | R213 |
| D | 01 | 20260109 | 000284412 | 00010 | 2478329 | EA | 6 | 6 | 0 |   | R17-007-5 | 0007300436 | 4173 | 20260108210122 | R213 |
| D | 01 | 20260109 | 000284412 | 00011 | 2356392 | CS | 1 | 1 | 0 |   | B16-059-1 | 0007300436 | 4173 | 20260108210208 | R213 |
| D | 01 | 20260109 | 000284412 | 00012 | 4257531 | EA | 12 | 12 | 0 |   | R06-068-2 | 0007300436 | 4173 | 20260108210313 | R213 |
| D | 01 | 20260109 | 000284412 | 00013 | 1349596 | EA | 6 | 6 | 0 |   | R01-034-1 | 0007300436 | 4173 | 20260108210418 | R213 |
| D | 01 | 20260109 | 000284412 | 00014 | 2247815 | CS | 4 | 4 | 0 |   | A02-033-1 | 0007300436 | 4173 | 20260108210449 | R213 |
| D | 01 | 20260109 | 000284412 | 00015 | 3353620 | CS | 1 | 1 | 0 |   | D12-090-1 | 0007300436 | 4173 | 20260108210536 | R213 |
| D | 01 | 20260109 | 000284412 | 00016 | 0220343 | CS | 3 | 3 | 0 |   | B01-016-3 | 0007300436 | 4173 | 20260108210625 | R213 |
| D | 01 | 20260109 | 000284412 | 00017 | 3675295 | EA | 3 | 3 | 0 |   | R18-061-1 | 0007300436 | 4173 | 20260108210702 | R213 |
| D | 01 | 20260109 | 000284412 | 00018 | 2524213 | CS | 1 | 1 | 0 |   | C07-074-1 | 0007300436 | 4173 | 20260108210741 | R213 |
| D | 01 | 20260109 | 000284412 | 00019 | 2080919 | CS | 1 | 1 | 0 |   | C15-073-1 | 0007300436 | 4173 | 20260108210755 | R213 |
| D | 01 | 20260109 | 000284412 | 00020 | 3071180 | CS | 4 | 4 | 0 |   | C12-001-4 | 0007300436 | 4173 | 20260108210823 | R213 |
| D | 01 | 20260109 | 000284412 | 00021 | 3760626 | CS | 2 | 2 | 0 |   | C05-081-2 | 0007300436 | 4173 | 20260108210919 | R213 |
| D | 01 | 20260109 | 000284412 | 00022 | 4225751 | CS | 1 | 1 | 0 |   | B11-081-4 | 0007300436 | 4173 | 20260108211023 | R213 |
| D | 01 | 20260109 | 000284412 | 00023 | 3761228 | CS | 2 | 2 | 0 |   | B12-026-1 | 0007300436 | 4173 | 20260108211044 | R213 |
| D | 01 | 20260109 | 000284412 | 00024 | 3390994 | CS | 1 | 1 | 0 |   | D05-021-1 | 0007300436 | 4173 | 20260108211105 | R213 |
| D | 01 | 20260109 | 000284412 | 00025 | 3185691 | CS | 6 | 6 | 0 |   | A02-030-5 | 0007300436 | 4173 | 20260108211155 | R213 |
| D | 01 | 20260109 | 000284412 | 00026 | 1149590 | CS | 3 | 0 | 3 | 10 | C09-008-1 | 0007300436 | 4173 | 20260108211258 | R213 |
| D | 01 | 20260109 | 000284412 | 00027 | 4099412 | CS | 1 | 1 | 0 |   | A08-012-4 | 0007300436 | 4173 | 20260108211343 | R213 |
| D | 01 | 20260109 | 000284412 | 00028 | 3462132 | CS | 6 | 6 | 0 |   | A18-057-1 | 0007300436 | 4173 | 20260108211456 | R213 |
| D | 01 | 20260109 | 000284412 | 00029 | 2107571 | CS | 5 | 5 | 0 |   | D10-047-2 | 0007300436 | 4173 | 20260108211609 | R213 |
| D | 01 | 20260109 | 000284412 | 00029 | 2107571 | CS | 5 | 5 | 0 |   | D10-047-2 | 0007300437 | 4173 | 20260108211713 | R213 |
| D | 01 | 20260109 | 000284412 | 00030 | 4607354 | CS | 1 | 1 | 0 |   | E13-079-3 | 0007300437 | 4173 | 20260108211819 | R213 |
| D | 01 | 20260109 | 000284412 | 00031 | 3887122 | CS | 1 | 1 | 0 |   | D16-087-4 | 0007300437 | 4173 | 20260108211931 | R213 |
| D | 01 | 20260109 | 000284412 | 00032 | 4099917 | CS | 1 | 1 | 0 |   | C17-072-3 | 0007300437 | 4173 | 20260108212019 | R213 |
| D | 01 | 20260109 | 000284412 | 00033 | 2549293 | CS | 1 | 1 | 0 |   | D06-090-1 | 0007300437 | 4173 | 20260108212130 | R213 |
| D | 01 | 20260109 | 000284412 | 00034 | 3395639 | CS | 2 | 2 | 0 |   | B14-041-5 | 0007300437 | 4173 | 20260108212153 | R213 |
| D | 01 | 20260109 | 000284412 | 00035 | 1844638 | CS | 1 | 1 | 0 |   | E13-056-3 | 0007300437 | 4173 | 20260108212234 | R213 |
| D | 01 | 20260109 | 000284412 | 00036 | 4346086 | CS | 1 | 1 | 0 |   | C07-018-1 | 0007300437 | 4173 | 20260108212306 | R213 |
| D | 01 | 20260109 | 000284420 | 00001 | 3411063 | CS | 1 | 1 | 0 |   | B03-065-5 | 0007300464 | 4187 | 20260109005144 | R216 |
| D | 01 | 20260109 | 000284420 | 00002 | 1687227 | CS | 1 | 1 | 0 |   | E02-082-2 | 0007300464 | 4187 | 20260109005240 | R216 |
| D | 01 | 20260109 | 000284420 | 00003 | 4700142 | CS | 4 | 4 | 0 |   | E14-009-1 | 0007300464 | 4187 | 20260109005305 | R216 |
| D | 01 | 20260109 | 000284420 | 00004 | 2247815 | CS | 2 | 2 | 0 |   | A02-033-1 | 0007300464 | 4187 | 20260109005352 | R216 |
| D | 01 | 20260109 | 000284420 | 00005 | 4562807 | CS | 1 | 1 | 0 |   | A02-019-4 | 0007300464 | 4187 | 20260109005507 | R216 |
| D | 01 | 20260109 | 000284420 | 00006 | 2815058 | CS | 2 | 2 | 0 |   | A12-054-2 | 0007300464 | 4187 | 20260109005538 | R216 |
| D | 01 | 20260109 | 000284420 | 00007 | 2107571 | CS | 14 | 14 | 0 |   | D10-047-2 | 0007300464 | 4187 | 20260109005621 | R216 |
| D | 01 | 20260109 | 000284420 | 00007 | 2107571 | CS | 15 | 15 | 0 |   | D10-047-2 | 0007300465 | 4187 | 20260109005650 | R216 |
| D | 01 | 20260109 | 000284420 | 00008 | 3675295 | EA | 4 | 4 | 0 |   | R18-061-1 | 0007300465 | 4187 | 20260109005704 | R216 |
| D | 01 | 20260109 | 000284420 | 00009 | 4230322 | CS | 7 | 7 | 0 |   | D14-027-2 | 0007300465 | 4187 | 20260109005744 | R216 |
| D | 01 | 20260109 | 000284420 | 00010 | 4225751 | CS | 3 | 3 | 0 |   | B11-081-4 | 0007300465 | 4187 | 20260109005803 | R216 |
| D | 01 | 20260109 | 000284420 | 00011 | 4607354 | CS | 1 | 1 | 0 |   | E13-079-3 | 0007300465 | 4187 | 20260109005831 | R216 |
| D | 01 | 20260109 | 000284420 | 00012 | 2445880 | EA | 6 | 6 | 0 |   | R03-083-2 | 0007300465 | 4187 | 20260109005941 | R216 |
| D | 01 | 20260109 | 000284420 | 00013 | 4099917 | CS | 2 | 2 | 0 |   | C17-072-3 | 0007300465 | 4187 | 20260109010017 | R216 |
| D | 01 | 20260109 | 000284420 | 00014 | 3761228 | CS | 6 | 6 | 0 |   | B12-026-1 | 0007300465 | 4187 | 20260109010110 | R216 |
| D | 01 | 20260109 | 000284420 | 00015 | 3185691 | CS | 2 | 2 | 0 |   | A02-030-5 | 0007300465 | 4187 | 20260109010215 | R216 |
| D | 01 | 20260109 | 000284420 | 00016 | 2356392 | CS | 4 | 4 | 0 |   | B16-059-1 | 0007300465 | 4187 | 20260109010310 | R216 |
| D | 01 | 20260109 | 000284420 | 00017 | 3269594 | EA | 6 | 6 | 0 |   | R09-024-4 | 0007300465 | 4187 | 20260109010411 | R216 |
| D | 01 | 20260109 | 000284420 | 00018 | 4346086 | CS | 2 | 2 | 0 |   | C07-018-1 | 0007300465 | 4187 | 20260109010508 | R216 |
| D | 01 | 20260109 | 000284420 | 00019 | 2549293 | CS | 2 | 2 | 0 |   | D06-090-1 | 0007300465 | 4187 | 20260109010533 | R216 |
| D | 01 | 20260109 | 000284420 | 00020 | 3395639 | CS | 2 | 2 | 0 |   | B14-041-5 | 0007300465 | 4187 | 20260109010603 | R216 |

… (342 more rows and more columns in the original file)

## WMS\_ship\_confirm\_layout.pdf

[Open the file](inputs/WMS_ship_confirm_layout.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
WMS-IF-07  Ship Confirm Extract  Rev 4  09/22/2025
Page 1
Ship Confirm Extract (WMS to IBM i)
Interface WMS-IF-07, Rev 4, 09/22/2025. Owner: Pamela Valdez, WMS Administrator
File
Item
Detail
Name
SHPCNF_DCnn_yyyymmdd.csv, where nn is the DC (01, 02) and the date is the ship date
Where
IFS folder /wms/shpcnf/ on the production IBM i
When
One file per DC per ship date, sent when the DC closes its last load. Jobs WMSSHP01 and WMSSHP02 receive
it and send a completion message.
Resends
A resend replaces the whole file under the same name
Kept
14 days, then deleted
Format
Comma separated, no quotes, no column heading row. Record type is the first field: one H, many D, one T
Size
About 23,000 D records for DC01 and 10,500 for DC02 on a normal night
H - header
#
Field
Format
Description
1
REC_TYPE
A1
H
2
FILE_ID
A6
SHPCNF
3
DC
A2
01 or 02
4
SHIP_DATE
YYYYMMDD
Ship date
5
CREATED
YYYYMMDDHHMMSS
When the file was written
D - one per pick task
#
Field
Format
Description
1
REC_TYPE
A1
D
2
DC
A2
01 or 02
3
SHIP_DATE
YYYYMMDD
Ship date. Most picking is the evening before.
4
ORDER_NO
9, zero filled
IBM i order number
5
LINE_NO
5, zero filled
IBM i order line number
6
ITEM_NO
7, zero filled
6-digit item number followed by the check digit (the form printed on
slot labels)
7
UOM
A2
CS or EA, same as the order line
8
QTY_REQ
Integer
Quantity this task was sent to pick, in UOM
9
QTY_PICKED
Integer
Quantity picked and loaded, in UOM
10
QTY_SHORT
Integer
QTY_REQ less QTY_PICKED
11
SHORT_RSN
A2
Reason code, blank when QTY_SHORT is 0
12
SLOT
A9
Pick slot. R slots are repack.
13
LPN
10, zero filled
Pallet or tote label
14
SELECTOR_ID
A4
Selector badge number
15
PICK_TS
YYYYMMDDHHMMSS
When the task was confirmed
16
ROUTE
A4
Route
17
STOP
3, zero filled
Stop on route

--- page 2 of 2 ---
WMS-IF-07  Ship Confirm Extract  Rev 4  09/22/2025
Page 2
T - trailer
#
Field
Format
Description
1
REC_TYPE
A1
T
2
DC
A2
01 or 02
3
SHIP_DATE
YYYYMMDD
Ship date
4
REC_COUNT
Integer
Number of D records
5
TOT_PICKED
Integer
Sum of QTY_PICKED, cases and eaches together
6
TOT_SHORT
Integer
Sum of QTY_SHORT, cases and eaches together
Short reason codes
Code
Meaning
10
Slot empty, no reserve in house
20
Slot empty, reserve in rack (not replenished)
30
Damaged at pick
40
Product not found or wrong item in slot
50
Left on dock, trailer full
60
Short dated or out of date
90
Selector skip / other
Notes
• Every order line released to the WMS has at least one D record, even when nothing was picked. A line split over two
or more pallets or slots has one D record for each.
• Lines that got no allocation at order close are never released, so they are not in this file. The same goes for the
unallocated part of a line that was only partly allocated: QTY_REQ adds up to the allocated quantity, not the ordered
quantity.
• Drop ship orders and credits do not come through the WMS.
```

## night\_job\_log\_2025-12-08\_to\_2026-01-10.csv

[Open the file](inputs/night_job_log_2025-12-08_to_2026-01-10.csv) · CSV table, 31 KB

| SHIP\_DATE | JOB | JOB\_TEXT | STARTED | ENDED | STATUS | NOTE |
|---|---|---|---|---|---|---|
| 12/08/2025 | ORDCLOSE | ORDER CUTOFF AND ALLOCATION | 12/07/2025 18:30:09 | 12/07/2025 19:04:31 | COMPLETED |   |
| 12/08/2025 | WMSREL | RELEASE ORDERS TO WMS | 12/07/2025 19:06:18 | 12/07/2025 19:25:22 | COMPLETED |   |
| 12/08/2025 | ITMSYNC | ITEM AND VENDOR MAINTENANCE | 12/07/2025 20:00:11 | 12/07/2025 20:12:45 | COMPLETED |   |
| 12/08/2025 | CUSSYNC | CUSTOMER MAINTENANCE | 12/07/2025 20:30:14 | 12/07/2025 20:34:34 | COMPLETED |   |
| 12/08/2025 | EDI850 | SEND POS TO VENDORS | 12/07/2025 21:00:01 | 12/07/2025 21:12:29 | COMPLETED |   |
| 12/08/2025 | SAVDAILY | NIGHTLY SAVE | 12/08/2025 00:30:17 | 12/08/2025 01:41:27 | COMPLETED |   |
| 12/08/2025 | WMSSHP02 | RECEIVE SHIP CONFIRM DC02 | 12/08/2025 03:17:14 | 12/08/2025 03:21:30 | COMPLETED |   |
| 12/08/2025 | WMSSHP01 | RECEIVE SHIP CONFIRM DC01 | 12/08/2025 04:06:06 | 12/08/2025 04:16:23 | COMPLETED |   |
| 12/08/2025 | INVRELF | INVENTORY RELIEF BOTH DCS | 12/08/2025 04:17:05 | 12/08/2025 04:28:08 | COMPLETED |   |
| 12/08/2025 | POAPPT | PO ACKS, RECEIPTS AND DOCK APPTS | 12/08/2025 05:10:15 | 12/08/2025 05:31:38 | COMPLETED |   |
| 12/08/2025 | INVOICE | INVOICING | 12/08/2025 05:30:14 | 12/08/2025 06:49:24 | COMPLETED |   |
| 12/08/2025 | GLPOST | GL POSTING | 12/08/2025 07:15:18 | 12/08/2025 07:24:43 | COMPLETED |   |
| 12/09/2025 | ORDCLOSE | ORDER CUTOFF AND ALLOCATION | 12/08/2025 18:30:19 | 12/08/2025 19:08:24 | COMPLETED |   |
| 12/09/2025 | WMSREL | RELEASE ORDERS TO WMS | 12/08/2025 19:10:11 | 12/08/2025 19:24:13 | COMPLETED |   |
| 12/09/2025 | ITMSYNC | ITEM AND VENDOR MAINTENANCE | 12/08/2025 20:00:04 | 12/08/2025 20:17:09 | COMPLETED |   |
| 12/09/2025 | CUSSYNC | CUSTOMER MAINTENANCE | 12/08/2025 20:30:18 | 12/08/2025 20:33:43 | COMPLETED |   |
| 12/09/2025 | EDI850 | SEND POS TO VENDORS | 12/08/2025 21:00:19 | 12/08/2025 21:09:37 | COMPLETED |   |
| 12/09/2025 | SAVDAILY | NIGHTLY SAVE | 12/09/2025 00:30:11 | 12/09/2025 01:45:15 | COMPLETED |   |
| 12/09/2025 | WMSSHP02 | RECEIVE SHIP CONFIRM DC02 | 12/09/2025 02:57:15 | 12/09/2025 03:04:46 | COMPLETED |   |
| 12/09/2025 | WMSSHP01 | RECEIVE SHIP CONFIRM DC01 | 12/09/2025 04:26:10 | 12/09/2025 04:36:32 | COMPLETED |   |
| 12/09/2025 | INVRELF | INVENTORY RELIEF BOTH DCS | 12/09/2025 04:37:08 | 12/09/2025 04:47:42 | COMPLETED |   |
| 12/09/2025 | POAPPT | PO ACKS, RECEIPTS AND DOCK APPTS | 12/09/2025 05:10:08 | 12/09/2025 05:26:31 | COMPLETED |   |
| 12/09/2025 | INVOICE | INVOICING | 12/09/2025 05:30:15 | 12/09/2025 06:47:30 | COMPLETED |   |
| 12/09/2025 | GLPOST | GL POSTING | 12/09/2025 07:15:19 | 12/09/2025 07:25:46 | COMPLETED |   |
| 12/10/2025 | ORDCLOSE | ORDER CUTOFF AND ALLOCATION | 12/09/2025 18:30:01 | 12/09/2025 19:05:32 | COMPLETED |   |
| 12/10/2025 | WMSREL | RELEASE ORDERS TO WMS | 12/09/2025 19:07:19 | 12/09/2025 19:26:21 | COMPLETED |   |
| 12/10/2025 | ITMSYNC | ITEM AND VENDOR MAINTENANCE | 12/09/2025 20:00:08 | 12/09/2025 20:15:13 | COMPLETED |   |
| 12/10/2025 | CUSSYNC | CUSTOMER MAINTENANCE | 12/09/2025 20:30:18 | 12/09/2025 20:35:24 | COMPLETED |   |
| 12/10/2025 | EDI850 | SEND POS TO VENDORS | 12/09/2025 21:00:15 | 12/09/2025 21:06:47 | COMPLETED |   |
| 12/10/2025 | SAVDAILY | NIGHTLY SAVE | 12/10/2025 00:30:07 | 12/10/2025 01:38:20 | COMPLETED |   |
| 12/10/2025 | WMSSHP02 | RECEIVE SHIP CONFIRM DC02 | 12/10/2025 02:57:18 | 12/10/2025 03:05:47 | COMPLETED |   |
| 12/10/2025 | WMSSHP01 | RECEIVE SHIP CONFIRM DC01 | 12/10/2025 04:09:12 | 12/10/2025 04:17:31 | COMPLETED |   |
| 12/10/2025 | INVRELF | INVENTORY RELIEF BOTH DCS | 12/10/2025 04:18:19 | 12/10/2025 04:28:20 | COMPLETED |   |
| 12/10/2025 | POAPPT | PO ACKS, RECEIPTS AND DOCK APPTS | 12/10/2025 05:10:03 | 12/10/2025 05:24:04 | COMPLETED |   |
| 12/10/2025 | INVOICE | INVOICING | 12/10/2025 05:30:11 | 12/10/2025 06:42:13 | COMPLETED |   |
| 12/10/2025 | GLPOST | GL POSTING | 12/10/2025 07:15:18 | 12/10/2025 07:27:48 | COMPLETED |   |
| 12/11/2025 | ORDCLOSE | ORDER CUTOFF AND ALLOCATION | 12/10/2025 18:30:20 | 12/10/2025 18:59:52 | COMPLETED |   |
| 12/11/2025 | WMSREL | RELEASE ORDERS TO WMS | 12/10/2025 19:01:17 | 12/10/2025 19:15:30 | COMPLETED |   |
| 12/11/2025 | ITMSYNC | ITEM AND VENDOR MAINTENANCE | 12/10/2025 20:00:02 | 12/10/2025 20:18:28 | COMPLETED |   |
| 12/11/2025 | CUSSYNC | CUSTOMER MAINTENANCE | 12/10/2025 20:30:06 | 12/10/2025 20:35:15 | COMPLETED |   |
| 12/11/2025 | EDI850 | SEND POS TO VENDORS | 12/10/2025 21:00:07 | 12/10/2025 21:06:24 | COMPLETED |   |
| 12/11/2025 | SAVDAILY | NIGHTLY SAVE | 12/11/2025 00:30:10 | 12/11/2025 01:47:12 | COMPLETED |   |
| 12/11/2025 | WMSSHP02 | RECEIVE SHIP CONFIRM DC02 | 12/11/2025 02:52:17 | 12/11/2025 02:57:50 | COMPLETED |   |
| 12/11/2025 | WMSSHP01 | RECEIVE SHIP CONFIRM DC01 | 12/11/2025 04:38:18 | 12/11/2025 04:48:52 | COMPLETED |   |
| 12/11/2025 | INVRELF | INVENTORY RELIEF BOTH DCS | 12/11/2025 04:49:01 | 12/11/2025 04:58:18 | COMPLETED |   |
| 12/11/2025 | POAPPT | PO ACKS, RECEIPTS AND DOCK APPTS | 12/11/2025 05:10:01 | 12/11/2025 05:31:26 | COMPLETED |   |
| 12/11/2025 | INVOICE | INVOICING | 12/11/2025 05:30:16 | 12/11/2025 06:55:22 | COMPLETED |   |
| 12/11/2025 | GLPOST | GL POSTING | 12/11/2025 07:15:18 | 12/11/2025 07:23:37 | COMPLETED |   |
| 12/12/2025 | ORDCLOSE | ORDER CUTOFF AND ALLOCATION | 12/11/2025 18:30:01 | 12/11/2025 18:58:01 | COMPLETED |   |
| 12/12/2025 | WMSREL | RELEASE ORDERS TO WMS | 12/11/2025 19:00:17 | 12/11/2025 19:15:33 | COMPLETED |   |
| 12/12/2025 | ITMSYNC | ITEM AND VENDOR MAINTENANCE | 12/11/2025 20:00:19 | 12/11/2025 20:15:41 | COMPLETED |   |
| 12/12/2025 | CUSSYNC | CUSTOMER MAINTENANCE | 12/11/2025 20:30:06 | 12/11/2025 20:33:22 | COMPLETED |   |
| 12/12/2025 | EDI850 | SEND POS TO VENDORS | 12/11/2025 21:00:10 | 12/11/2025 21:10:41 | COMPLETED |   |
| 12/12/2025 | SAVDAILY | NIGHTLY SAVE | 12/12/2025 00:30:08 | 12/12/2025 01:39:11 | COMPLETED |   |
| 12/12/2025 | WMSSHP02 | RECEIVE SHIP CONFIRM DC02 | 12/12/2025 02:45:12 | 12/12/2025 02:50:15 | COMPLETED |   |
| 12/12/2025 | WMSSHP01 | RECEIVE SHIP CONFIRM DC01 | 12/12/2025 04:41:17 | 12/12/2025 04:47:20 | COMPLETED |   |
| 12/12/2025 | INVRELF | INVENTORY RELIEF BOTH DCS | 12/12/2025 04:48:06 | 12/12/2025 05:00:20 | COMPLETED |   |
| 12/12/2025 | POAPPT | PO ACKS, RECEIPTS AND DOCK APPTS | 12/12/2025 05:10:15 | 12/12/2025 05:33:38 | COMPLETED |   |
| 12/12/2025 | INVOICE | INVOICING | 12/12/2025 05:30:10 | 12/12/2025 06:42:36 | COMPLETED |   |

… (278 more rows in the original file)

## report\_directory.xlsx

[Open the file](inputs/report_directory.xlsx) · Excel workbook, 9 KB

**Sheet: Positions**

| Report directory - positions and mailboxes |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Kept by IS Operations (Carol Ray). Checked 01/09/2026. Buyers and reps are listed by position only; HR has the names. |   |   |   |   |   |   |   |   |
| POSITION | CODE | NAME | DEPARTMENT | LOCATION | MAILBOX | WORKS | DEVICE | NOTE |
| VP Distribution |   | Kimberly Henry | Distribution | Jackson office | khenry@oldtracegrocery.com | Mon-Sat from 5:30 | Laptop, phone |   |
| DC01 Manager | 01 |   | Distribution | DC01 Jackson | dc01mgr@oldtracegrocery.com | Mon-Sat from 5:00 | PC |   |
| DC02 Manager | 02 |   | Distribution | DC02 Hattiesburg | dc02mgr@oldtracegrocery.com | Mon-Sat from 5:00 | PC |   |
| DC01 Day Shift Supervisors (4) | 01 |   | Distribution | DC01 Jackson |   | Mon-Sat 5:30-2:00 | RF gun only | No mailbox. Shipping office printer. |
| DC02 Day Shift Supervisors (2) | 02 |   | Distribution | DC02 Hattiesburg |   | Mon-Sat 5:30-2:00 | RF gun only | No mailbox. Shipping office printer. |
| DC01 Inventory Control Lead | 01 |   | Distribution | DC01 Jackson | dc01ic@oldtracegrocery.com | Mon-Sat from 6:00 | PC |   |
| DC02 Inventory Control Lead | 02 |   | Distribution | DC02 Hattiesburg | dc02ic@oldtracegrocery.com | Mon-Sat from 6:00 | PC |   |
| WMS Administrator |   | Pamela Valdez | Distribution | DC01 Jackson | pvaldez@oldtracegrocery.com | Mon-Fri from 7:00 | Laptop | Covers both DCs |
| Transportation Manager |   |   | Transportation | DC01 Jackson | transmgr@oldtracegrocery.com | Mon-Sat from 4:00 | PC |   |
| Director of Procurement |   | Rebecca Tucker | Procurement | Jackson office | rtucker@oldtracegrocery.com | Mon-Fri from 6:30 | Laptop |   |
| Buyer - Canned, Baking, Condiments | 110 |   | Procurement | Jackson office | buyer110@oldtracegrocery.com | Mon-Fri from 6:30 | PC |   |
| Buyer - Cereal, Snack, Dry Dinners | 120 |   | Procurement | Jackson office | buyer120@oldtracegrocery.com | Mon-Fri from 6:30 | PC |   |
| Buyer - Beverage, Paper, Household | 130 |   | Procurement | Jackson office |   |   |   | Position open since 12/19. Desk 120 is covering; send to buyer120 until filled. |
| Buyer - Frozen | 140 |   | Procurement | Jackson office | buyer140@oldtracegrocery.com | Mon-Fri from 6:30 | PC |   |
| Buyer - Dairy, Deli | 150 |   | Procurement | Jackson office | buyer150@oldtracegrocery.com | Mon-Fri from 6:30 | PC |   |
| Buyer - Meat | 160 |   | Procurement | Jackson office | buyer160@oldtracegrocery.com | Mon-Fri from 6:30 | PC |   |
| Buyer - Produce | 170 |   | Procurement | Jackson office | buyer170@oldtracegrocery.com | Mon-Fri from 6:30 | PC |   |
| Buyer - HBC, GM, Candy, Tobacco | 180 |   | Procurement | Jackson office | buyer180@oldtracegrocery.com | Mon-Fri from 6:30 | PC |   |
| Director of Sales |   | Gloria Pena | Sales | Jackson office | gpena@oldtracegrocery.com | Mon-Fri from 6:00 | Laptop, phone |   |
| Territory Rep - Jackson North | 01 |   | Sales | Field | terr01@oldtracegrocery.com | Mon-Fri, on the road by 6:45 | Company phone |   |
| Territory Rep - Canton - Yazoo | 02 |   | Sales | Field | terr02@oldtracegrocery.com | Mon-Fri, on the road by 6:45 | Company phone |   |
| Territory Rep - Jackson South - Byram | 03 |   | Sales | Field | terr03@oldtracegrocery.com | Mon-Fri, on the road by 6:45 | Company phone |   |
| Territory Rep - Vicksburg - Port Gibson | 04 |   | Sales | Field | terr04@oldtracegrocery.com | Mon-Fri, on the road by 6:45 | Company phone |   |
| Territory Rep - Brandon - Rankin County | 05 |   | Sales | Field | terr05@oldtracegrocery.com | Mon-Fri, on the road by 6:45 | Company phone |   |
| Territory Rep - Copiah - Simpson | 06 |   | Sales | Field | terr06@oldtracegrocery.com | Mon-Fri, on the road by 6:45 | Company phone |   |
| Territory Rep - Brookhaven - McComb | 07 |   | Sales | Field | terr07@oldtracegrocery.com | Mon-Fri, on the road by 6:45 | Company phone |   |
| Territory Rep - Natchez | 08 |   | Sales | Field |   |   |   | Position open since 11/28. Territory 07 rep is covering; send to terr07 until filled. |
| Territory Rep - Hattiesburg | 09 |   | Sales | Field | terr09@oldtracegrocery.com | Mon-Fri, on the road by 6:45 | Company phone |   |
| Territory Rep - Laurel - Waynesboro | 10 |   | Sales | Field | terr10@oldtracegrocery.com | Mon-Fri, on the road by 6:45 | Company phone |   |
| Territory Rep - Meridian | 11 |   | Sales | Field | terr11@oldtracegrocery.com | Mon-Fri, on the road by 6:45 | Company phone |   |
| Territory Rep - Gulf Coast | 12 |   | Sales | Field | terr12@oldtracegrocery.com | Mon-Fri, on the road by 6:45 | Company phone |   |
| Customer Service Manager |   | Nicole Myers | Customer Service | Jackson office | nmyers@oldtracegrocery.com | Mon-Fri from 6:00 | PC |   |
| Customer Service Desk (6) |   |   | Customer Service | Jackson office | custserv@oldtracegrocery.com | Mon-Sat from 6:30 | PC | Shared mailbox |
| Controller |   |   | Accounting | Jackson office | controller@oldtracegrocery.com | Mon-Fri from 8:00 | Laptop |   |
| Accounts Receivable |   |   | Accounting | Jackson office | ar@oldtracegrocery.com | Mon-Fri from 8:00 | PC | Shared mailbox |
| IS Operations |   | Carol Ray | Information Systems | Jackson office | isops@oldtracegrocery.com | Daily, 24 hours | PC | Shared mailbox, watched overnight |
| Business Systems Manager |   | Opal Butler | Information Systems | Jackson office | obutler@oldtracegrocery.com | Mon-Fri from 8:00 | Laptop |   |
| Systems Analyst |   | Timothy Rivera | Information Systems | Jackson office | trivera@oldtracegrocery.com | Mon-Fri from 8:00 | Laptop |   |
| Programmer Analyst |   | Graciela Lynch | Information Systems | Jackson office | glynch@oldtracegrocery.com | Mon-Fri from 8:00 | Laptop |   |

**Sheet: Printers**

| PRINTER ID | LOCATION | TYPE | PAPER | USED BY |
|---|---|---|---|---|
| DC01SHIP1 | DC01 shipping office | Laser | Letter | Day and night shift supervisors |
| DC01RECV1 | DC01 receiving office | Laser | Letter | Receiving clerks |
| DC01LBL1 | DC01 repack | Label | 4 x 6 | Repack |
| DC02SHIP1 | DC02 shipping office | Laser | Letter | Day and night shift supervisors |
| DC02RECV1 | DC02 receiving office | Laser | Letter | Receiving clerks |
| OFFPROC1 | Jackson office, 2nd floor hall | Laser color | Letter | Procurement and Sales, shared |
| OFFACCT1 | Jackson office, 1st floor | Laser | Letter | Accounting |
| OFFISOP1 | Computer room | Laser | Letter | IS Operations |
