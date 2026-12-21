# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LR-4\_Loan\_Records\_Register\_Procedure.docx

[Open the file](inputs/LR-4_Loan_Records_Register_Procedure.docx) · Word document, 39 KB

#### LR-4 Loan Records Register and Exception Report

Owner: Donna Wheeler, Loan Records Supervisor. Revised March 9, 2026.

##### 1. The register

The register is one workbook. Loans has one line per loan. Ticklers has one line per document we track on a loan. Batch Index records where every scanned page was filed. Paid Files lists paid loans by storage box. The last sheet is the most recent exception report. Each month end is saved under a new date; earlier lines are never deleted.

Tickler status:

- Active: we are waiting for the document, or it is on file and the next one falls due on the Due date.

- Deficient: something came in, but it does not satisfy the item.

- Closed: a one-time document is on file, or the loan is paid.

- Waived: credit approval did not require it.

##### 2. Items and due dates

| Item | Due date                                                                         | Acceptable when                                                            |
|------|----------------------------------------------------------------------------------|----------------------------------------------------------------------------|
| RDT  | 60 days after closing                                                            | Shows the county recording number and date                                 |
| FTP  | 120 days after closing                                                           | Final policy, not a commitment or pro forma                                |
| UCC  | 30 days after closing until the filing acknowledgment is in; then the lapse date | File-stamped acknowledgment from the Secretary of State                    |
| INS  | Policy expiration                                                                | Names the Association as mortgagee (real estate) or loss payee (equipment) |
| TAX  | July 31 after the fiscal year ends (both states run July 1 to June 30)           | Shows every installment paid for the year                                  |
| FIN  | 120 days after the borrower's fiscal year end                                    | Signed and dated by the borrower                                           |
| BBC  | 30 days after quarter end                                                        | Signed; operating lines only                                               |
| CAI  | April 15 of the crop year                                                        | Accepted by the insurance provider                                         |
| INSP | 12 months after the last inspection                                              | Signed by the officer                                                      |
| REC  | 45 days after payoff                                                             | Shows the county recording number and date                                 |
| UTM  | 30 days after payoff                                                             | File-stamped acknowledgment of the termination                             |

##### 3. Posting the weekly scan batches

The mailroom stamps and scans incoming loan documents each day and closes a batch every Friday. Recorded deeds of trust are scanned as the first page and the signature page; the original goes to the vault.

- Received is the date on the stamp.

- One-time item: enter Reference (recording, policy or filing number), Doc Date and Received, and set Status to Closed.

- Recurring item: enter the new Reference, Doc Date and Received, and move Due to the next due date. Status stays (or goes back to) Active.

- UCC: Reference and Doc Date stay with the original filing. When a continuation comes in, enter Received, put the UCC-3 number and filing date in Notes and move Due to the new lapse date. Other amendments are noted only.

- Not acceptable: set Status to Deficient and say in Notes what came in and what is wrong. Leave Reference, Doc Date, Received and Due as they were. A deed of trust returned by the recorder is handled the same way.

- Insurance cancellation notice: put the cancellation date in Due and the old expiration in Notes. If the policy is reinstated without a lapse, the old expiration goes back in Due.

- A document that covers more than one loan is posted to each loan. A borrower's financial statement counts for all of the borrower's loans.

- Delete notes that no longer apply once an item is satisfied.

##### 4. Batch Index

- Every page in a batch is accounted for, one line per document per loan. Posted To is the tickler line it was posted to.

- Image file name: loan number, code and document date, as in 4100000_INS_20260801. If that name is already in the index, add -2.

- Document date: recording date (RDT, REC); policy date (FTP); filing date of that particular filing (UCC, UTM); policy or endorsement effective date (INS); print date (TAX); statement or quarter-end date (FIN, BBC); insured's signature date (CAI); inspection date (INSP); letter or notice date for everything else.

- Insurance notices are filed under INS, and a recorder's return letter under RDT. Other letters are COR and are not posted.

- A second copy of a document already filed gets one index line marked Duplicate, with no file name and no posting.

##### 5. New loans, payoffs and changes

These come from the Loan Activity Report.

- New loan: add it to Loans and set up one tickler line for each item under Documents to Track, continuing the ID sequence. Enter the insurance policy from closing in INS. First FIN, BBC, TAX and CAI due dates are for the first fiscal year end, quarter end, tax year end and April 15 after closing. INSP is 12 months from closing. Set the loan up before posting mail to it.

- Payoff: set the loan to Paid and close its Active and Deficient lines with the note PIF and the payoff date. Add a REC line if we hold a deed of trust or a UTM line if we hold a UCC filing, unless the lien also secures another open loan.

- Paid file: move it to the next open slot in Paid Files in payoff-date order, 12 files to a box, and change File Location to the box number. Destroy After is December 31 of the seventh year after the year of payoff.

- Officer, name and maturity changes: change the Loans line and every tickler line for the loan. Image names and index lines already made are left alone.

##### 6. Exception report

Prepared as of the last Friday of the month and sent to the officers as a PDF. A copy stays in the register as the last sheet.

- Part 1 lists every Active line with a Due date before the report date, and every Deficient line whatever its Due date. Age counts from the Due date.

- Part 2 lists other Active lines due from the report date through 60 days after it.

- Part 3 lists UCC filings that can be continued now. A filing on this list is not repeated in Part 2. A UCC line still waiting for its first acknowledgment belongs in Part 1 or Part 2.

- REC and UTM lines on paid loans are included, under the officer who had the loan.

- Cleared and New compare Part 1 with Part 1 of the last report, line by line. New lines are marked Y.

## Loan\_Activity\_Report\_2026-09-25.xlsx

[Open the file](inputs/Loan_Activity_Report_2026-09-25.xlsx) · Excel workbook, 9 KB

**Sheet: New Loans**

| HUMBOLDT BASIN AG CREDIT, ACA |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| LOAN ACTIVITY REPORT - NEW LOANS |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Period 8/29/2026 - 9/25/2026     Run 9/25/2026 3:40 PM     Requested by Jin Huang, Loan Operations |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Loan No. | Borrower | Officer | Type | Closed | Maturity | Original Amount | FYE | Collateral | County | APN | Documents to Track | Policy No. (at closing) | Policy Expires | File Location |
| 4119207 | Fernley Sod &amp; Turf LLC | Abebe Lynch | Equipment Term | 2026-08-31 | 2033-09-01 | 188250 | 12/31 | Sod harvester, 2 forklifts | Lyon, NV |   | UCC, INS, FIN, INSP | RC718204 | 2027-08-28 | A-02 |
| 4119232 | Hungry Valley Organics LLC | Adaeze Herrera | RE Term | 2026-09-03 | 2046-09-01 | 935000 | 12/31 | DOT 64 ac, packing house | Washoe, NV | 008-360-08 | RDT, FTP, INS, TAX, FIN | SMF640917 | 2027-09-01 | C-02 |
| 4119239 | Orovada Grain LLC | Sven Morales | Operating Line | 2026-09-11 | 2027-09-01 | 800000 | 6/30 | Crops and inventory | Humboldt, NV |   | UCC, BBC, CAI, INSP, FIN |   |   | B-03 |
| 4119260 | Goose Lake Cattle LLC | Lawrence Pruitt | RE Term | 2026-09-18 | 2051-10-01 | 1560000 | 12/31 | DOT 710 ac, headquarters, corrals | Modoc, CA | 144-240-042 | RDT, FTP, INS, TAX, FIN | PAG-355082 | 2027-09-15 | D-03 |

**Sheet: Payoffs**

| HUMBOLDT BASIN AG CREDIT, ACA |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| LOAN ACTIVITY REPORT - PAYOFFS |   |   |   |   |   |   |
| Period 8/29/2026 - 9/25/2026     Run 9/25/2026 3:40 PM     Requested by Jin Huang, Loan Operations |   |   |   |   |   |   |
| Loan No. | Borrower | Officer | Type | Paid Off | Source | Remarks |
| 4110539 | Golconda Feed &amp; Grain Inc. | Sven Morales | Operating Line | 2026-09-02 | Borrower funds - line closed | UCC also secures 4112631, which stays open. Do not terminate. |
| 4100808 | Toulon Farms Inc. | Abebe Lynch | RE Term | 2026-09-09 | Sale of property | Request to reconvey sent to trustee 9/11 |
| 4108452 | East Fork Produce LLC | Adaeze Herrera | Equipment Term | 2026-09-16 | Refinance - other lender | Termination to be filed by closing dept. |

**Sheet: Maintenance**

| HUMBOLDT BASIN AG CREDIT, ACA |   |   |   |   |   |
|---|---|---|---|---|---|
| LOAN ACTIVITY REPORT - FILE MAINTENANCE |   |   |   |   |   |
| Period 8/29/2026 - 9/25/2026     Run 9/25/2026 3:40 PM     Requested by Jin Huang, Loan Operations |   |   |   |   |   |
| Effective | Loan No. | Borrower | Field | Old Value | New Value |
| 2026-09-01 | 4109120 | Carson Valley Haylage LLC | Maturity | 9/1/2026 | 9/1/2027 |
| 2026-09-01 | 4107894 | Fall River Mint Co. LLC | Interest rate (variable) | 8.150% | 7.900% |
| 2026-09-09 | 4116441 | Kessler Flat Hay LLC | Borrower name | Kessler Flat Hay LLC | Kessler Flat Farms LLC |
| 2026-09-14 | 4105081 | Madeline Plains Ranch LLC | Loan officer | Lawrence Pruitt | Adaeze Herrera |
| 2026-09-14 | 4110422 | Madeline Plains Ranch LLC | Loan officer | Lawrence Pruitt | Adaeze Herrera |

## Loan\_Records\_Register\_2026-08-28.xlsx

[Open the file](inputs/Loan_Records_Register_2026-08-28.xlsx) · Excel workbook, 37 KB

**Sheet: Loans**

| Loan No. | Borrower | Officer | Type | Closed | Maturity | Original Amount | FYE | Collateral | County | APN | Status | File Location |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4100808 | Toulon Farms Inc. | Abebe Lynch | RE Term | 2011-10-14 | 2036-10-01 | 525000 | 12/31 | DOT 160 ac, hay barn | Pershing, NV | 010-550-43 | Active | A-02 |
| 4101001 | Unionville Ranch LLC | Abebe Lynch | RE Term | 2012-05-18 | 2032-05-01 | 410000 | 12/31 | DOT 200 ac | Pershing, NV | 003-600-20 | Paid | PF-118 |
| 4101440 | Big Meadow Alfalfa Inc. | Abebe Lynch | Operating Line | 2016-05-16 | 2027-05-01 | 900000 | 12/31 | Crops, hay inventory, A/R | Pershing, NV |   | Active | A-01 |
| 4101686 | Pit River Timber &amp; Cattle LLC | Lawrence Pruitt | RE Term | 2016-11-04 | 2036-11-01 | 1290000 | 12/31 | DOT 900 ac, barns | Modoc, CA | 119-370-009 | Active | D-02 |
| 4101769 | Carson Sink Dairy LLC | Abebe Lynch | RE Term | 2017-09-22 | 2037-09-01 | 2150000 | 12/31 | DOT 188 ac, milking parlor, freestalls | Churchill, NV | 007-430-08 | Active | A-01 |
| 4102365 | Honey Lake Alfalfa LLC | Lawrence Pruitt | RE Term | 2017-12-08 | 2042-12-01 | 1110000 | 12/31 | DOT 480 ac, 3 wells, shop | Lassen, CA | 140-230-029 | Active | D-01 |
| 4102444 | Diamond Valley Timothy LLC | Sven Morales | RE Term | 2018-03-23 | 2043-03-01 | 965000 | 12/31 | DOT 320 ac, hay press building | Eureka, NV | 001-410-48 | Active | B-01 |
| 4102923 | Jacks Valley Dairy LLC | Adaeze Herrera | RE Term | 2018-08-17 | 2038-08-01 | 1990000 | 12/31 | DOT 142 ac, dairy facility | Douglas, NV | 012-200-37 | Active | C-01 |
| 4103305 | Stillwater Slough Farms LLC | Abebe Lynch | RE Term | 2019-04-12 | 2039-04-01 | 1240000 | 12/31 | DOT 310 ac irrigated, barns, shop | Churchill, NV | 001-750-42 | Active | A-02 |
| 4103526 | Standish Dairy LLC | Lawrence Pruitt | RE Term | 2019-06-14 | 2044-06-01 | 1840000 | 12/31 | DOT 260 ac, dairy facility | Lassen, CA | 119-320-026 | Active | D-02 |
| 4103838 | Wellington Springs Ranch LLC | Adaeze Herrera | RE Term | 2019-10-11 | 2039-10-01 | 1075000 | 12/31 | DOT 360 ac, residence | Lyon, NV | 007-140-12 | Active | C-02 |
| 4104013 | Spring Creek Angus LLC | Sven Morales | RE Term | 2020-02-28 | 2040-02-01 | 845000 | 12/31 | DOT 210 ac, calving barn | Elko, NV | 004-700-36 | Active | B-03 |
| 4104292 | Dayton Valley Greenhouses Inc. | Adaeze Herrera | RE Term | 2020-07-31 | 2045-07-01 | 1420000 | 12/31 | DOT 22 ac, 6 greenhouses | Lyon, NV | 007-270-10 | Active | C-01 |
| 4104668 | Janesville Orchards LLC | Lawrence Pruitt | RE Term | 2020-10-02 | 2040-10-01 | 560000 | 12/31 | DOT 44 ac, cold storage | Lassen, CA | 140-190-009 | Active | D-01 |
| 4104883 | Paradise Valley Seed Potato LLC | Sven Morales | RE Term | 2020-11-20 | 2040-11-01 | 1610000 | 12/31 | DOT 400 ac, 2 storage cellars | Humboldt, NV | 005-190-30 | Active | B-02 |
| 4105081 | Madeline Plains Ranch LLC | Lawrence Pruitt | RE Term | 2021-03-19 | 2041-03-01 | 1735000 | 12/31 | DOT 1,600 ac, headquarters | Lassen, CA | 142-270-021 | Active | D-02 |
| 4105654 | Hualapai Flat Farms LLC | Sven Morales | Equipment Term | 2021-05-07 | 2028-05-01 | 127500 | 12/31 | Pivot, pump | Humboldt, NV |   | Paid | PF-118 |
| 4105909 | Palomino Valley Hay &amp; Horse LLC | Adaeze Herrera | RE Term | 2021-05-14 | 2046-05-01 | 690000 | 12/31 | DOT 80 ac, arena, hay barn | Washoe, NV | 010-420-11 | Active | C-01 |
| 4106482 | Rye Patch Hay &amp; Cattle LLC | Abebe Lynch | RE Term | 2021-06-11 | 2041-06-01 | 780000 | 12/31 | DOT 640 ac, bare land | Pershing, NV | 011-250-20 | Active | A-01 |
| 4106604 | Owyhee Fork Ranches LLC | Sven Morales | Equipment Term | 2021-10-14 | 2028-10-01 | 318000 | 12/31 | Feed trucks, 2 tractors | Elko, NV |   | Active | B-02 |
| 4106976 | Grass Valley Grazing LLC | Sven Morales | Equipment Term | 2021-11-30 | 2028-11-01 | 143200 | 12/31 | Excavator, dump trailer | Lander, NV |   | Active | B-01 |
| 4107535 | Surprise Valley Stockmen Inc. | Lawrence Pruitt | Operating Line | 2022-01-21 | 2027-01-01 | 850000 | 12/31 | Cow-calf herd, feed | Modoc, CA |   | Active | D-02 |
| 4107894 | Fall River Mint Co. LLC | Lawrence Pruitt | Operating Line | 2022-02-08 | 2027-02-01 | 720000 | 6/30 | Crops, mint oil inventory | Modoc, CA |   | Active | D-01 |
| 4108047 | Independence Range Sheep Co. LLC | Sven Morales | Operating Line | 2022-03-03 | 2027-03-01 | 380000 | 12/31 | Ewes, lambs, wool | Elko, NV |   | Active | B-01 |
| 4108452 | East Fork Produce LLC | Adaeze Herrera | Equipment Term | 2022-06-17 | 2029-06-01 | 98600 | 12/31 | Refrigerated truck, wash line | Douglas, NV |   | Active | C-01 |
| 4108564 | Lamoille Meadows Ranch LLC | Sven Morales | RE Term | 2022-07-15 | 2047-07-01 | 1325000 | 12/31 | DOT 275 ac, residence, barns | Elko, NV | 010-260-21 | Active | B-02 |
| 4108679 | Crescent Valley Hay LLC | Sven Morales | Equipment Term | 2022-08-19 | 2029-08-01 | 103000 | 12/31 | Baler, rake | Eureka, NV |   | Paid | PF-118 |
| 4109120 | Carson Valley Haylage LLC | Adaeze Herrera | Operating Line | 2022-09-01 | 2026-09-01 | 475000 | 6/30 | Crops, haylage inventory | Douglas, NV |   | Active | C-01 |
| 4109337 | Paradise Valley Seed Potato LLC | Sven Morales | Operating Line | 2023-02-24 | 2027-02-01 | 1100000 | 12/31 | Crops, stored potatoes, A/R | Humboldt, NV |   | Active | B-02 |
| 4109877 | Stillwater Slough Farms LLC | Abebe Lynch | Equipment Term | 2023-03-17 | 2030-03-01 | 286000 | 12/31 | 2 swathers, 1 big baler | Churchill, NV |   | Active | A-02 |
| 4110422 | Madeline Plains Ranch LLC | Lawrence Pruitt | Operating Line | 2023-04-14 | 2027-04-01 | 500000 | 12/31 | Yearling cattle, feed | Lassen, CA |   | Active | D-02 |
| 4110539 | Golconda Feed &amp; Grain Inc. | Sven Morales | Operating Line | 2023-09-15 | 2027-03-01 | 600000 | 12/31 | Inventory, A/R | Humboldt, NV |   | Active | B-01 |
| 4110900 | Truckee Meadows Nursery Inc. | Adaeze Herrera | Equipment Term | 2023-09-20 | 2030-09-01 | 118900 | 6/30 | Forklifts, delivery truck | Washoe, NV |   | Active | C-02 |
| 4111534 | Smith Valley Garlic LLC | Adaeze Herrera | Operating Line | 2024-01-26 | 2027-01-01 | 700000 | 6/30 | Crops and inventory | Lyon, NV |   | Active | C-02 |
| 4111740 | Lahontan Row Crops LLC | Abebe Lynch | Operating Line | 2024-02-09 | 2027-02-01 | 650000 | 12/31 | Crops and inventory | Churchill, NV |   | Active | A-01 |
| 4112065 | Big Valley Wild Rice LLC | Lawrence Pruitt | Operating Line | 2024-03-08 | 2027-03-01 | 625000 | 12/31 | Crops and inventory | Lassen, CA |   | Active | D-01 |
| 4112631 | Golconda Feed &amp; Grain Inc. | Sven Morales | Equipment Term | 2024-04-19 | 2031-04-01 | 255000 | 12/31 | Mixing mill, 2 trucks | Humboldt, NV |   | Active | B-01 |
| 4113257 | Swingle Bench Farms LLC | Abebe Lynch | Equipment Term | 2024-05-03 | 2031-05-01 | 212750 | 12/31 | Combine, header, grain cart | Churchill, NV |   | Active | A-02 |
| 4113793 | Walker Bend Ranch LLC | Abebe Lynch | Equipment Term | 2024-08-30 | 2031-08-01 | 164500 | 12/31 | Tractor, loader, stock trailer | Lyon, NV |   | Active | A-02 |
| 4114119 | Pyramid Rim Cattle LLC | Adaeze Herrera | Equipment Term | 2024-09-05 | 2031-09-01 | 136000 | 12/31 | Squeeze chute, tractor | Washoe, NV |   | Active | C-02 |
| 4114708 | Eagle Lake Haying LLC | Lawrence Pruitt | Equipment Term | 2024-09-13 | 2031-09-01 | 152300 | 12/31 | Big baler, bale wagon | Lassen, CA |   | Active | D-01 |
| 4115218 | Reese River Livestock LLC | Sven Morales | Operating Line | 2024-10-18 | 2027-03-01 | 540000 | 12/31 | Cow-calf herd, feed | Lander, NV |   | Active | B-03 |
| 4115801 | Soda Lake Melons LLC | Abebe Lynch | Operating Line | 2025-02-21 | 2027-02-01 | 425000 | 12/31 | Crops and inventory | Churchill, NV |   | Active | A-01 |
| 4116331 | Topaz Lake Sheep &amp; Goat LLC | Adaeze Herrera | Operating Line | 2025-03-14 | 2027-03-01 | 260000 | 12/31 | Flock, feed | Douglas, NV |   | Active | C-02 |
| 4116441 | Kessler Flat Hay LLC | Sven Morales | Equipment Term | 2025-04-25 | 2032-04-01 | 197300 | 12/31 | Hay squeeze, baler | Lander, NV |   | Active | B-01 |
| 4116734 | Likely Flat Farms LLC | Lawrence Pruitt | Equipment Term | 2025-08-20 | 2032-08-01 | 174800 | 12/31 | Swather, rake, tractor | Modoc, CA |   | Active | D-01 |
| 4117359 | Sierra Valley Grazing Assn. Inc. | Lawrence Pruitt | RE Term | 2026-03-20 | 2046-03-01 | 2275000 | 12/31 | DOT 1,450 ac, corrals | Plumas, CA | 140-150-013 | Active | D-02 |
| 4117569 | Quinn River Land &amp; Cattle Inc. | Sven Morales | RE Term | 2026-04-03 | 2046-04-01 | 3050000 | 12/31 | DOT 2,080 ac, headquarters | Humboldt, NV | 007-960-30 | Active | B-02 |
| 4117982 | Genoa Bench Vineyards LLC | Adaeze Herrera | RE Term | 2026-06-05 | 2051-06-01 | 1150000 | 12/31 | DOT 38 ac, winery building | Douglas, NV | 012-610-19 | Active | C-01 |
| 4118328 | Ruby Marsh Cattle Co. LLC | Sven Morales | RE Term | 2026-06-18 | 2046-06-01 | 2400000 | 12/31 | DOT 1,120 ac, headquarters | Elko, NV | 001-880-09 | Active | B-03 |
| 4118606 | Mason Valley Onion Co. LLC | Abebe Lynch | RE Term | 2026-07-10 | 2046-07-01 | 1875000 | 12/31 | DOT 240 ac, packing shed | Lyon, NV | 005-580-07 | Active | A-01 |
| 4118990 | Steptoe Pivot Farms LLC | Sven Morales | Equipment Term | 2026-08-12 | 2033-08-01 | 229400 | 12/31 | 3 center pivots | White Pine, NV |   | Active | B-03 |
| 4119177 | Maggie Creek Ranch LLC | Sven Morales | RE Term | 2026-08-14 | 2051-08-01 | 1480000 | 12/31 | DOT 520 ac, residence, shop | Elko, NV | 002-590-09 | Active | B-02 |

**Sheet: Ticklers**

| Tickler ID | Loan No. | Borrower | Officer | Item | Reference | Doc Date | Received | Due | Status | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| T-2101 | 4100808 | Toulon Farms Inc. | Abebe Lynch | RDT | 475645 | 2011-10-14 | 2011-11-14 | 2011-12-13 | Closed |   |
| T-2102 | 4100808 | Toulon Farms Inc. | Abebe Lynch | FTP | RC-81-37662 | 2011-10-14 | 2012-01-09 | 2012-02-11 | Closed |   |
| T-2103 | 4100808 | Toulon Farms Inc. | Abebe Lynch | INS | PAG-938668 | 2026-02-19 | 2026-02-18 | 2027-02-19 | Active |   |
| T-2104 | 4100808 | Toulon Farms Inc. | Abebe Lynch | TAX | FY 2024-25 | 2025-03-03 | 2025-07-09 | 2026-07-31 | Active |   |
| T-2105 | 4100808 | Toulon Farms Inc. | Abebe Lynch | FIN | FYE 12/31/2025 | 2025-12-31 | 2026-04-03 | 2027-04-30 | Active |   |
| T-2106 | 4101001 | Unionville Ranch LLC | Abebe Lynch | RDT | 477379 | 2012-05-21 | 2012-06-21 | 2012-07-17 | Closed | PIF 7/8/2026 |
| T-2107 | 4101001 | Unionville Ranch LLC | Abebe Lynch | FTP | RC-16-30135 | 2012-05-21 | 2012-07-05 | 2012-09-15 | Closed | PIF 7/8/2026 |
| T-2108 | 4101001 | Unionville Ranch LLC | Abebe Lynch | INS | SMF306498 | 2025-12-04 | 2025-11-27 | 2026-12-04 | Closed | PIF 7/8/2026 |
| T-2109 | 4101001 | Unionville Ranch LLC | Abebe Lynch | TAX | FY 2025-26 | 2026-03-02 | 2026-05-21 | 2027-07-31 | Closed | PIF 7/8/2026 |
| T-2110 | 4101001 | Unionville Ranch LLC | Abebe Lynch | FIN | FYE 12/31/2025 | 2025-12-31 | 2026-03-27 | 2027-04-30 | Closed | PIF 7/8/2026 |
| T-2111 | 4101440 | Big Meadow Alfalfa Inc. | Abebe Lynch | UCC | 2016382923-2 | 2016-05-16 | 2016-05-27 | 2031-05-16 | Active | Cont. 2021376461-4 filed 1/12/2021; cont. 2026197157-0 filed 1/20/2026 |
| T-2112 | 4101440 | Big Meadow Alfalfa Inc. | Abebe Lynch | FIN | FYE 12/31/2025 | 2025-12-31 | 2026-03-30 | 2027-04-30 | Active |   |
| T-2113 | 4101440 | Big Meadow Alfalfa Inc. | Abebe Lynch | BBC | QE 3/31/2026 | 2026-03-31 | 2026-04-23 | 2026-07-30 | Active |   |
| T-2114 | 4101440 | Big Meadow Alfalfa Inc. | Abebe Lynch | CAI | CY 2026 | 2026-03-02 | 2026-03-24 | 2027-04-15 | Active |   |
| T-2115 | 4101440 | Big Meadow Alfalfa Inc. | Abebe Lynch | INSP | Officer inspection | 2026-07-30 | 2026-08-03 | 2027-07-30 | Active |   |
| T-2116 | 4101686 | Pit River Timber &amp; Cattle LLC | Lawrence Pruitt | RDT | 2016-02693 | 2016-11-07 | 2016-12-06 | 2017-01-03 | Closed |   |
| T-2117 | 4101686 | Pit River Timber &amp; Cattle LLC | Lawrence Pruitt | FTP | PT-21-89905 | 2016-11-07 | 2017-01-12 | 2017-03-04 | Closed |   |
| T-2118 | 4101686 | Pit River Timber &amp; Cattle LLC | Lawrence Pruitt | INS | RC719821 | 2025-11-03 | 2025-11-03 | 2026-11-03 | Active |   |
| T-2119 | 4101686 | Pit River Timber &amp; Cattle LLC | Lawrence Pruitt | TAX | FY 2024-25 | 2025-03-03 | 2025-06-26 | 2026-07-31 | Active |   |
| T-2120 | 4101686 | Pit River Timber &amp; Cattle LLC | Lawrence Pruitt | FIN | FYE 12/31/2025 | 2025-12-31 | 2026-03-09 | 2027-04-30 | Active |   |
| T-2121 | 4101769 | Carson Sink Dairy LLC | Abebe Lynch | RDT | 472459 | 2017-09-25 | 2017-10-25 | 2017-11-21 | Closed |   |
| T-2122 | 4101769 | Carson Sink Dairy LLC | Abebe Lynch | FTP | PT-85-57164 | 2017-09-25 | 2017-11-09 | 2018-01-20 | Closed |   |
| T-2123 | 4101769 | Carson Sink Dairy LLC | Abebe Lynch | INS | PAG-892285 | 2025-12-31 | 2025-12-24 | 2026-12-31 | Active |   |
| T-2124 | 4101769 | Carson Sink Dairy LLC | Abebe Lynch | TAX | FY 2024-25 | 2025-03-03 | 2025-07-10 | 2026-07-31 | Active |   |
| T-2125 | 4101769 | Carson Sink Dairy LLC | Abebe Lynch | FIN | FYE 12/31/2025 | 2025-12-31 | 2026-03-24 | 2027-04-30 | Active |   |
| T-2126 | 4102365 | Honey Lake Alfalfa LLC | Lawrence Pruitt | RDT | 2017-04271 | 2017-12-11 | 2018-01-10 | 2018-02-06 | Closed |   |
| T-2127 | 4102365 | Honey Lake Alfalfa LLC | Lawrence Pruitt | FTP | PT-64-63184 | 2017-12-11 | 2018-04-02 | 2018-04-07 | Closed |   |
| T-2128 | 4102365 | Honey Lake Alfalfa LLC | Lawrence Pruitt | INS | SMF286254 | 2026-04-05 | 2026-03-30 | 2027-04-05 | Active |   |
| T-2129 | 4102365 | Honey Lake Alfalfa LLC | Lawrence Pruitt | TAX | FY 2024-25 | 2025-03-03 | 2025-06-12 | 2026-07-31 | Active |   |
| T-2130 | 4102365 | Honey Lake Alfalfa LLC | Lawrence Pruitt | FIN | FYE 12/31/2025 | 2025-12-31 | 2026-03-05 | 2027-04-30 | Active |   |
| T-2131 | 4102444 | Diamond Valley Timothy LLC | Sven Morales | RDT | 244040 | 2018-03-26 | 2018-05-01 | 2018-05-22 | Closed |   |
| T-2132 | 4102444 | Diamond Valley Timothy LLC | Sven Morales | FTP | PT-57-37967 | 2018-03-26 | 2018-05-30 | 2018-07-21 | Closed |   |
| T-2133 | 4102444 | Diamond Valley Timothy LLC | Sven Morales | INS | SMF294128 | 2025-07-22 | 2025-07-11 | 2026-07-22 | Active | Agent e-mailed 8/3 and 8/17 |
| T-2134 | 4102444 | Diamond Valley Timothy LLC | Sven Morales | TAX | FY 2025-26 | 2026-03-02 | 2026-04-30 | 2027-07-31 | Active |   |
| T-2135 | 4102444 | Diamond Valley Timothy LLC | Sven Morales | FIN | FYE 12/31/2025 | 2025-12-31 | 2026-04-06 | 2027-04-30 | Active |   |
| T-2136 | 4102923 | Jacks Valley Dairy LLC | Adaeze Herrera | RDT | 918481 | 2018-08-17 | 2018-09-04 | 2018-10-16 | Closed |   |
| T-2137 | 4102923 | Jacks Valley Dairy LLC | Adaeze Herrera | FTP | PT-48-21767 | 2018-08-17 | 2018-10-04 | 2018-12-15 | Closed |   |
| T-2138 | 4102923 | Jacks Valley Dairy LLC | Adaeze Herrera | INS | SMF989443 | 2026-03-01 | 2026-03-04 | 2027-03-01 | Active |   |
| T-2139 | 4102923 | Jacks Valley Dairy LLC | Adaeze Herrera | TAX | FY 2025-26 | 2026-03-02 | 2026-06-02 | 2027-07-31 | Active |   |
| T-2140 | 4102923 | Jacks Valley Dairy LLC | Adaeze Herrera | FIN | FYE 12/31/2025 | 2025-12-31 | 2026-03-24 | 2027-04-30 | Active |   |
| T-2141 | 4103305 | Stillwater Slough Farms LLC | Abebe Lynch | RDT | 477658 | 2019-04-15 | 2019-05-22 | 2019-06-11 | Closed |   |
| T-2142 | 4103305 | Stillwater Slough Farms LLC | Abebe Lynch | FTP | PT-62-85368 | 2019-04-15 | 2019-07-31 | 2019-08-10 | Closed |   |
| T-2143 | 4103305 | Stillwater Slough Farms LLC | Abebe Lynch | INS | PAG-815391 | 2025-08-15 | 2025-08-18 | 2026-08-15 | Active |   |
| T-2144 | 4103305 | Stillwater Slough Farms LLC | Abebe Lynch | TAX | FY 2025-26 | 2026-03-02 | 2026-07-24 | 2027-07-31 | Active |   |
| T-2145 | 4103305 | Stillwater Slough Farms LLC | Abebe Lynch | FIN | FYE 12/31/2025 | 2025-12-31 | 2026-05-04 | 2027-04-30 | Active |   |
| T-2146 | 4103526 | Standish Dairy LLC | Lawrence Pruitt | RDT | 2019-04157 | 2019-06-17 | 2019-07-09 | 2019-08-13 | Closed |   |
| T-2147 | 4103526 | Standish Dairy LLC | Lawrence Pruitt | FTP | RC-91-97854 | 2019-06-17 | 2019-08-09 | 2019-10-12 | Closed |   |
| T-2148 | 4103526 | Standish Dairy LLC | Lawrence Pruitt | INS | RC753484 | 2026-07-10 | 2026-07-06 | 2027-07-10 | Active |   |
| T-2149 | 4103526 | Standish Dairy LLC | Lawrence Pruitt | TAX | FY 2024-25 | 2025-03-03 | 2025-06-17 | 2026-07-31 | Active | Borrower letter sent 8/10 |
| T-2150 | 4103526 | Standish Dairy LLC | Lawrence Pruitt | FIN | FYE 12/31/2025 | 2025-12-31 | 2026-03-16 | 2027-04-30 | Active |   |
| T-2151 | 4103838 | Wellington Springs Ranch LLC | Adaeze Herrera | RDT | 624280 | 2019-10-14 | 2019-11-08 | 2019-12-10 | Closed |   |
| T-2152 | 4103838 | Wellington Springs Ranch LLC | Adaeze Herrera | FTP | PT-58-55942 | 2019-10-14 | 2020-02-03 | 2020-02-08 | Closed |   |
| T-2153 | 4103838 | Wellington Springs Ranch LLC | Adaeze Herrera | INS | PAG-627203 | 2025-10-12 | 2025-10-17 | 2026-10-12 | Active |   |
| T-2154 | 4103838 | Wellington Springs Ranch LLC | Adaeze Herrera | TAX | FY 2025-26 | 2026-03-02 | 2026-08-20 | 2027-07-31 | Active |   |
| T-2155 | 4103838 | Wellington Springs Ranch LLC | Adaeze Herrera | FIN | FYE 12/31/2024 | 2024-12-31 | 2025-05-08 | 2026-04-30 | Active | CPA extension - borrower expects Oct. |
| T-2156 | 4104013 | Spring Creek Angus LLC | Sven Morales | RDT | 762537 | 2020-03-02 | 2020-04-06 | 2020-04-28 | Closed |   |
| T-2157 | 4104013 | Spring Creek Angus LLC | Sven Morales | FTP | RC-44-46493 | 2020-03-02 | 2020-05-18 | 2020-06-27 | Closed |   |
| T-2158 | 4104013 | Spring Creek Angus LLC | Sven Morales | INS | SMF708387 | 2026-07-17 | 2026-07-08 | 2027-07-17 | Active |   |
| T-2159 | 4104013 | Spring Creek Angus LLC | Sven Morales | TAX | FY 2024-25 | 2025-03-03 | 2025-07-15 | 2026-07-31 | Active | Borrower letter sent 8/10 |

… (187 more rows in the original file)

**Sheet: Batch Index**

| Batch | Pages | Loan No. | Borrower | Code | Tab | Doc Date | Image File Name | Posted To | Remarks |
|---|---|---|---|---|---|---|---|---|---|
| SB-20260807 | 1 | 4101440 | Big Meadow Alfalfa Inc. | INSP | 3 | 2026-07-30 | 4101440\_INSP\_20260730 | T-2115 |   |
| SB-20260807 | 2 | 4108047 | Independence Range Sheep Co. LLC | BBC | 1 | 2026-06-30 | 4108047\_BBC\_20260630 | T-2214 |   |
| SB-20260807 | 3 | 4110539 | Golconda Feed &amp; Grain Inc. | BBC | 1 | 2026-06-30 | 4110539\_BBC\_20260630 | T-2248 |   |
| SB-20260807 | 4 | 4107535 | Surprise Valley Stockmen Inc. | BBC | 1 | 2026-06-30 | 4107535\_BBC\_20260630 | T-2205 |   |
| SB-20260807 | 5 | 4104883 | Paradise Valley Seed Potato LLC | TAX | 2 | 2026-03-02 | 4104883\_TAX\_20260302 | T-2174 |   |
| SB-20260807 | 6 | 4109337 | Paradise Valley Seed Potato LLC | INSP | 3 | 2026-08-03 | 4109337\_INSP\_20260803 | T-2237 |   |
| SB-20260807 | 7 | 4104292 | Dayton Valley Greenhouses Inc. | INS | 4 | 2026-08-01 | 4104292\_INS\_20260801 | T-2163 | Deficient - no mortgagee shown |
| SB-20260807 | 8 | 4116734 | Likely Flat Farms LLC | INS | 4 | 2026-08-18 | 4116734\_INS\_20260818 | T-2307 |   |
| SB-20260814 | 1 | 4110422 | Madeline Plains Ranch LLC | BBC | 1 | 2026-06-30 | 4110422\_BBC\_20260630 | T-2244 |   |
| SB-20260814 | 2 | 4118990 | Steptoe Pivot Farms LLC | INS | 4 | 2026-08-10 | 4118990\_INS\_20260810 | T-2336 | Closing package |
| SB-20260814 | 3-4 | 4118990 | Steptoe Pivot Farms LLC | FIN | 1 | 2025-12-31 | 4118990\_FIN\_20251231 | T-2337 | Closing package |
| SB-20260814 | 5 | 4119177 | Maggie Creek Ranch LLC | INS | 4 | 2026-08-14 | 4119177\_INS\_20260814 | T-2341 | Closing package |
| SB-20260814 | 6-7 | 4119177 | Maggie Creek Ranch LLC | FIN | 1 | 2025-12-31 | 4119177\_FIN\_20251231 | T-2343 | Closing package |
| SB-20260814 | 8 | 4116331 | Topaz Lake Sheep &amp; Goat LLC | COR | 5 | 2026-08-10 | 4116331\_COR\_20260810 |   | Borrower letter - new cell number |
| SB-20260821 | 1 | 4104668 | Janesville Orchards LLC | TAX | 2 | 2026-03-02 | 4104668\_TAX\_20260302 | T-2169 |   |
| SB-20260821 | 2 | 4118328 | Ruby Marsh Cattle Co. LLC | TAX | 2 | 2026-03-02 | 4118328\_TAX\_20260302 | T-2328 |   |
| SB-20260821 | 3 | 4118990 | Steptoe Pivot Farms LLC | INSP | 3 | 2026-08-12 | 4118990\_INSP\_20260812 | T-2338 |   |
| SB-20260821 | 4 | 4103838 | Wellington Springs Ranch LLC | TAX | 2 | 2026-03-02 | 4103838\_TAX\_20260302 | T-2154 |   |
| SB-20260821 | 5 | 4113257 | Swingle Bench Farms LLC | COR | 5 | 2026-08-17 | 4113257\_COR\_20260817 |   | Agent letter - renewal being quoted |
| SB-20260828 | 1 | 4117982 | Genoa Bench Vineyards LLC | TAX | 2 | 2026-03-02 | 4117982\_TAX\_20260302 | T-2323 |   |
| SB-20260828 | 2 | 4117569 | Quinn River Land &amp; Cattle Inc. | TAX | 2 | 2026-03-02 | 4117569\_TAX\_20260302 | T-2318 |   |
| SB-20260828 | 3 | 4108564 | Lamoille Meadows Ranch LLC | TAX | 2 | 2026-03-02 | 4108564\_TAX\_20260302 | T-2223 |   |

**Sheet: Paid Files**

| Box | Slot | Loan No. | Borrower | Type | Paid Off | Release Doc | Destroy After |
|---|---|---|---|---|---|---|---|
| PF-117 | 1 | 4110605 | Amargosa Alfalfa Partners LLC | RE Term | 2026-01-06 | REC | 2033-12-31 |
| PF-117 | 2 | 4112553 | Buffalo Creek Outfitters LLC | Equipment Term | 2026-01-13 | UTM | 2033-12-31 |
| PF-117 | 3 | 4113428 | Denio Junction Ranch LLC | RE Term | 2026-01-20 | REC | 2033-12-31 |
| PF-117 | 4 | 4114187 | Susan River Feed Co. Inc. | Operating Line | 2026-01-30 | UTM | 2033-12-31 |
| PF-117 | 5 | 4111082 | Antelope Valley Garlic LLC | Equipment Term | 2026-02-09 | UTM | 2033-12-31 |
| PF-117 | 6 | 4100875 | Big Smoky Hay Co. LLC | Equipment Term | 2026-02-18 | UTM | 2033-12-31 |
| PF-117 | 7 | 4108028 | Nixon Road Nursery LLC | RE Term | 2026-03-02 | REC | 2033-12-31 |
| PF-117 | 8 | 4104480 | Bly Mountain Cattle LLC | Operating Line | 2026-03-13 | UTM | 2033-12-31 |
| PF-117 | 9 | 4101249 | Pleasant Valley Poultry LLC | RE Term | 2026-03-23 | REC | 2033-12-31 |
| PF-117 | 10 | 4102254 | Jungo Flat Farms Inc. | Equipment Term | 2026-03-30 | UTM | 2033-12-31 |
| PF-117 | 11 | 4108085 | Cedarville Custom Haying LLC | Equipment Term | 2026-04-06 | UTM | 2033-12-31 |
| PF-117 | 12 | 4104439 | Wadsworth Produce LLC | Operating Line | 2026-04-17 | UTM | 2033-12-31 |
| PF-118 | 1 | 4109308 | Imlay Ranch Holdings LLC | RE Term | 2026-04-27 | REC | 2033-12-31 |
| PF-118 | 2 | 4109803 | Ravendale Sheep Co. LLC | Equipment Term | 2026-05-04 | UTM | 2033-12-31 |
| PF-118 | 3 | 4100614 | Dixie Valley Geothermal Greens LLC | Equipment Term | 2026-05-11 | UTM | 2033-12-31 |
| PF-118 | 4 | 4103950 | Canby Hay &amp; Grain Inc. | Operating Line | 2026-05-21 | UTM | 2033-12-31 |
| PF-118 | 5 | 4104979 | Markleeville Meadows LLC | RE Term | 2026-05-29 | REC | 2033-12-31 |
| PF-118 | 6 | 4114612 | Tuscarora Livestock LLC | Equipment Term | 2026-06-04 | UTM | 2033-12-31 |
| PF-118 | 7 | 4106780 | Silver Springs Turf LLC | Equipment Term | 2026-06-15 | UTM | 2033-12-31 |
| PF-118 | 8 | 4112883 | Adin Creek Ranch LLC | RE Term | 2026-06-22 | REC | 2033-12-31 |
| PF-118 | 9 | 4101001 | Unionville Ranch LLC | RE Term | 2026-07-08 | REC | 2033-12-31 |
| PF-118 | 10 | 4105654 | Hualapai Flat Farms LLC | Equipment Term | 2026-07-24 | UTM | 2033-12-31 |
| PF-118 | 11 | 4108679 | Crescent Valley Hay LLC | Equipment Term | 2026-08-19 | UTM | 2033-12-31 |

**Sheet: Codes**

| Code | Item | Kind | File Tab |
|---|---|---|---|
| RDT | Recorded deed of trust | One-time | 2 |
| FTP | Final title policy | One-time | 2 |
| UCC | UCC financing statement | Recurring | 3 |
| INS | Property / equipment insurance | Recurring | 4 |
| TAX | Property taxes paid, fiscal year | Recurring | 2 |
| FIN | Year-end financial statement | Recurring | 1 |
| BBC | Borrowing base certificate | Recurring | 1 |
| CAI | Crop insurance assignment of indemnity | Recurring | 3 |
| INSP | Chattel inspection | Recurring | 3 |
| REC | Recorded reconveyance (paid loans) | One-time | 2 |
| UTM | UCC termination acknowledgment (paid loans) | One-time | 3 |
| COR | Correspondence (index only, not tracked) | - | 5 |
| File tabs: 1 Credit   2 Real estate collateral   3 Chattel collateral   4 Insurance   5 Correspondence |   |   |   |
| Due-date and posting rules are in procedure LR-4. |   |   |   |

**Sheet: Aug 2026 Exceptions**

| Humboldt Basin Ag Credit, ACA |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| LOAN DOCUMENT EXCEPTION REPORT |   |   |   |   |   |   |   |   |   |   |
| As of 8/28/2026 |   |   |   |   |   |   |   |   |   |   |
| Past due and deficient | Open 7/31/2026 | Cleared | New | Open 8/28/2026 |   |   |   |   |   |   |
| All officers | 22 | 9 | 15 | 28 |   |   |   |   |   |   |
| Officer | 1-30 | 31-60 | 61-90 | Over 90 | Not past due | Total | Of these, Deficient |   |   |   |
| Abebe Lynch | 7 | 0 | 0 | 2 | 0 | 9 | 0 |   |   |   |
| Sven Morales | 5 | 2 | 0 | 2 | 0 | 9 | 0 |   |   |   |
| Adaeze Herrera | 2 | 0 | 0 | 1 | 0 | 3 | 1 |   |   |   |
| Lawrence Pruitt | 4 | 1 | 0 | 2 | 0 | 7 | 0 |   |   |   |
| Total | 18 | 3 | 0 | 7 | 0 | 28 | 1 |   |   |   |
| PART 1 - PAST DUE AND DEFICIENT |   |   |   |   |   |   |   |   |   |   |
| Officer | Loan No. | Borrower | Item | Reference | Due | Days Past Due | Age | Status | New | Notes |
| Abebe Lynch | 4111740 | Lahontan Row Crops LLC | CAI | CY 2025 | 2026-04-15 | 135 | Over 90 | Active |   |   |
| Abebe Lynch | 4115801 | Soda Lake Melons LLC | CAI | CY 2025 | 2026-04-15 | 135 | Over 90 | Active |   | Agent says form is at AIP for approval |
| Abebe Lynch | 4101440 | Big Meadow Alfalfa Inc. | BBC | QE 3/31/2026 | 2026-07-30 | 29 | 1-30 | Active |   |   |
| Abebe Lynch | 4100808 | Toulon Farms Inc. | TAX | FY 2024-25 | 2026-07-31 | 28 | 1-30 | Active | Y |   |
| Abebe Lynch | 4101769 | Carson Sink Dairy LLC | TAX | FY 2024-25 | 2026-07-31 | 28 | 1-30 | Active | Y |   |
| Abebe Lynch | 4113793 | Walker Bend Ranch LLC | INSP | Officer inspection | 2026-08-14 | 14 | 1-30 | Active | Y |   |
| Abebe Lynch | 4103305 | Stillwater Slough Farms LLC | INS | PAG-815391 | 2026-08-15 | 13 | 1-30 | Active | Y |   |
| Abebe Lynch | 4109877 | Stillwater Slough Farms LLC | INS | PAG-815391 | 2026-08-15 | 13 | 1-30 | Active | Y |   |
| Abebe Lynch | 4101001 | Unionville Ranch LLC | REC |   | 2026-08-22 | 6 | 1-30 | Active | Y | PIF 7/8/2026 |
| Sven Morales | 4104883 | Paradise Valley Seed Potato LLC | FIN | FYE 12/31/2024 | 2026-04-30 | 120 | Over 90 | Active |   |   |
| Sven Morales | 4109337 | Paradise Valley Seed Potato LLC | FIN | FYE 12/31/2024 | 2026-04-30 | 120 | Over 90 | Active |   |   |
| Sven Morales | 4108047 | Independence Range Sheep Co. LLC | INSP | Officer inspection | 2026-07-09 | 50 | 31-60 | Active |   | Sheep on summer range; inspect at fall gather |
| Sven Morales | 4102444 | Diamond Valley Timothy LLC | INS | SMF294128 | 2026-07-22 | 37 | 31-60 | Active |   | Agent e-mailed 8/3 and 8/17 |
| Sven Morales | 4115218 | Reese River Livestock LLC | BBC | QE 3/31/2026 | 2026-07-30 | 29 | 1-30 | Active |   |   |
| Sven Morales | 4104013 | Spring Creek Angus LLC | TAX | FY 2024-25 | 2026-07-31 | 28 | 1-30 | Active | Y | Borrower letter sent 8/10 |
| Sven Morales | 4117569 | Quinn River Land &amp; Cattle Inc. | FTP |   | 2026-08-01 | 27 | 1-30 | Active | Y |   |
| Sven Morales | 4118328 | Ruby Marsh Cattle Co. LLC | RDT |   | 2026-08-17 | 11 | 1-30 | Active | Y |   |
| Sven Morales | 4105654 | Hualapai Flat Farms LLC | UTM |   | 2026-08-23 | 5 | 1-30 | Active | Y | PIF 7/24/2026 |
| Adaeze Herrera | 4103838 | Wellington Springs Ranch LLC | FIN | FYE 12/31/2024 | 2026-04-30 | 120 | Over 90 | Active |   | CPA extension - borrower expects Oct. |
| Adaeze Herrera | 4116331 | Topaz Lake Sheep &amp; Goat LLC | BBC | QE 3/31/2026 | 2026-07-30 | 29 | 1-30 | Active |   |   |
| Adaeze Herrera | 4104292 | Dayton Valley Greenhouses Inc. | INS | PAG-698202 | 2026-08-01 | 27 | 1-30 | Deficient | Y | 2026-27 dec page rec'd 8/6/2026 - HBAC not shown as mortgagee; endorsement requested 8/7 |
| Lawrence Pruitt | 4112065 | Big Valley Wild Rice LLC | FIN | FYE 12/31/2024 | 2026-04-30 | 120 | Over 90 | Active |   |   |
| Lawrence Pruitt | 4114708 | Eagle Lake Haying LLC | FIN | FYE 12/31/2024 | 2026-04-30 | 120 | Over 90 | Active |   | Second request sent 7/15 |
| Lawrence Pruitt | 4117359 | Sierra Valley Grazing Assn. Inc. | FTP |   | 2026-07-18 | 41 | 31-60 | Active |   | Title co. called 8/12 - waiting on recorded copy of water stock assignment |
| Lawrence Pruitt | 4101686 | Pit River Timber &amp; Cattle LLC | TAX | FY 2024-25 | 2026-07-31 | 28 | 1-30 | Active | Y |   |
| Lawrence Pruitt | 4102365 | Honey Lake Alfalfa LLC | TAX | FY 2024-25 | 2026-07-31 | 28 | 1-30 | Active | Y |   |
| Lawrence Pruitt | 4103526 | Standish Dairy LLC | TAX | FY 2024-25 | 2026-07-31 | 28 | 1-30 | Active | Y | Borrower letter sent 8/10 |
| Lawrence Pruitt | 4116734 | Likely Flat Farms LLC | INSP | At closing | 2026-08-20 | 8 | 1-30 | Active | Y |   |
| PART 2 - COMING DUE THROUGH 10/27/2026 |   |   |   |   |   |   |   |   |   |   |
| Officer | Loan No. | Borrower | Item | Reference | Due | Days Left |   |   |   |   |
| Abebe Lynch | 4113257 | Swingle Bench Farms LLC | INS | RC232617 | 2026-09-08 | 11 |   |   |   |   |
| Abebe Lynch | 4118606 | Mason Valley Onion Co. LLC | RDT |   | 2026-09-08 | 11 |   |   |   |   |
| Abebe Lynch | 4115801 | Soda Lake Melons LLC | INSP | Officer inspection | 2026-10-08 | 41 |   |   |   |   |
| Sven Morales | 4118990 | Steptoe Pivot Farms LLC | UCC |   | 2026-09-11 | 14 |   |   |   |   |
| Sven Morales | 4108679 | Crescent Valley Hay LLC | UTM |   | 2026-09-18 | 21 |   |   |   |   |
| Sven Morales | 4119177 | Maggie Creek Ranch LLC | RDT |   | 2026-10-13 | 46 |   |   |   |   |
| Sven Morales | 4118328 | Ruby Marsh Cattle Co. LLC | FTP |   | 2026-10-16 | 49 |   |   |   |   |
| Sven Morales | 4106976 | Grass Valley Grazing LLC | INS | PAG-294767 | 2026-10-25 | 58 |   |   |   |   |
| Adaeze Herrera | 4114119 | Pyramid Rim Cattle LLC | INS | RC816205 | 2026-09-05 | 8 |   |   |   |   |
| Adaeze Herrera | 4110900 | Truckee Meadows Nursery Inc. | INS | SMF573252 | 2026-09-20 | 23 |   |   |   |   |
| Adaeze Herrera | 4117982 | Genoa Bench Vineyards LLC | FTP |   | 2026-10-03 | 36 |   |   |   |   |
| Adaeze Herrera | 4103838 | Wellington Springs Ranch LLC | INS | PAG-627203 | 2026-10-12 | 45 |   |   |   |   |
| Lawrence Pruitt | 4114708 | Eagle Lake Haying LLC | INSP | Officer inspection | 2026-09-10 | 13 |   |   |   |   |
| Lawrence Pruitt | 4104668 | Janesville Orchards LLC | INS | RC907537 | 2026-10-01 | 34 |   |   |   |   |
| PART 3 - UCC FILINGS IN THE CONTINUATION WINDOW |   |   |   |   |   |   |   |   |   |   |
| Officer | Loan No. | Borrower | Item | File No. | Lapse Date | Days to Lapse | Window Opened |   |   |   |
| Sven Morales | 4106604 | Owyhee Fork Ranches LLC | UCC | 2021385599-6 | 2026-10-14 | 47 | 2026-04-14 |   |   |   |

… (3 more rows in the original file)

## SB-20260904.pdf

[Open the file](inputs/SB-20260904.pdf) · PDF, 22 KB

```
--- page 1 of 10 ---
SB-20260904   page 1
RECEIVED
AUG 31 2026
HBAC LOAN RECORDS
EVIDENCE OF COMMERCIAL PROPERTY INSURANCE
DATE  8/20/2026
This evidence is issued to the additional interest named below. It does not amend, extend or alter the coverage of the policy.
PRODUCER
High Sierra Farm & Ranch Ins. Agency
1140 Vista Blvd., Sparks, NV 89434
COMPANY
Pacific Agrarian Insurance Company
P.O. Box 4410, Sacramento, CA 95812
NAMED INSURED AND ADDRESS
Stillwater Slough Farms LLC
P.O. Box 1305
Fallon, NV 89406
POLICY NUMBER
PAG-815391
LOAN NUMBER
4103305
4109877
EFFECTIVE DATE
8/15/2026
EXPIRATION DATE
8/15/2027
CONTINUED UNTIL TERMINATED IF CHECKED
[   ]
PROPERTY INFORMATION - LOCATION / DESCRIPTION
Barn, shop, hay shed and irrigation equipment
Equipment floater: 2 swathers, 1 big baler
COVERAGE / PERILS / FORMS
AMOUNT OF INSURANCE
DEDUCTIBLE
Farm buildings - special form, RC
1,460,000
5,000
Scheduled farm equipment - ACV
310,000
2,500
Hay in storage
180,000
5,000
CANCELLATION
Should the policy be terminated, the company will give the additional interest identified below 10 days written notice for non-payment
of premium and 30 days for any other reason.
ADDITIONAL INTEREST - NAME AND ADDRESS
Humboldt Basin Ag Credit, ACA, ISAOA
5280 Longley Lane, Suite 200
Reno, NV 89511
INTEREST
[X] MORTGAGEE
[X] LENDER'S LOSS PAYABLE
[   ] ADDITIONAL INSURED
AUTHORIZED REPRESENTATIVE

--- page 2 of 10 ---
SB-20260904   page 2
RECEIVED
AUG 31 2026
HBAC LOAN RECORDS
NEVADA SECRETARY OF STATE
Commercial Recordings Division - Uniform Commercial Code
FILING ACKNOWLEDGMENT
DOCUMENT / FILE NUMBER
2026284417-3
FILED DATE AND TIME
08/27/2026  12:34 PDT
TRANSACTION TYPE
UCC-3 AMENDMENT - CONTINUATION
INITIAL FINANCING STATEMENT FILE NO.
2021385599-6
INITIAL FILING DATE
10/14/2021
DEBTOR
OWYHEE FORK RANCHES LLC
P.O. BOX 804
ELKO, NV 89801
SECURED PARTY OF RECORD
HUMBOLDT BASIN AG CREDIT, ACA
5280 LONGLEY LANE, SUITE 200
RENO, NV 89511
[X] CONTINUATION: Effectiveness of the Financing Statement identified above with
respect to the security interest(s) of the Secured Party authorizing this
Continuation Statement is continued for the additional period provided by applicable
law.
Filer reference: 4106604
Filed online. Fee charged to account. Please review for accuracy; errors must be corrected by amendment.

--- page 3 of 10 ---
SB-20260904   page 3
RECEIVED
SEP 01 2026
HBAC LOAN RECORDS
DOC # 782468
06/22/2026  10:23
Official Record
Requested by RUBY CREST TITLE CO.
ELKO COUNTY RECORDER
Fee: $43.00   RPTT: $0.00   Page 1 of 14
APN: 001-880-09
RECORDING REQUESTED BY:
Ruby Crest Title Co.   Order RC-26-71210
WHEN RECORDED MAIL TO:
Humboldt Basin Ag Credit, ACA
Attn: Loan Records
5280 Longley Lane, Suite 200
Reno, NV 89511
DEED OF TRUST, ASSIGNMENT OF RENTS,
SECURITY AGREEMENT AND FIXTURE FILING
THIS DEED OF TRUST is made as of June 18, 2026, by RUBY MARSH CATTLE CO. LLC, a Nevada
limited liability company ("Trustor"), to RUBY CREST TITLE CO. ("Trustee"), for the benefit of
HUMBOLDT BASIN AG CREDIT, ACA ("Beneficiary"), whose address is 5280 Longley Lane, Suite
200, Reno, NV 89511.
Trustor irrevocably grants, transfers and assigns to Trustee, in trust, with power of sale, all that real
property in the County of Elko, State of Nevada, described in Exhibit A, containing 1,120 acres, more or
less, together with all buildings, improvements, fixtures, wells, pumps, water rights, ditch and reservoir
rights, permits and certificates appurtenant to the property.
FOR THE PURPOSE OF SECURING:
(1) Payment of the indebtedness evidenced by a promissory note of even date in the original principal
amount of $2,400,000.00, with interest, having a final maturity of June 1, 2046; (2) future advances; and
(3) performance of each agreement of Trustor contained in this Deed of Trust and the Loan Agreement.
Trustor agrees to keep the property insured against loss by fire and other hazards with loss payable to
Beneficiary; to pay before delinquency all taxes and assessments; and to furnish financial information as
the Loan Agreement requires.

--- page 4 of 10 ---
SB-20260904   page 4
DOC # 782468   Page 13 of 14
IN WITNESS WHEREOF, Trustor has executed this Deed of Trust as of the date first written above.
TRUSTOR:
RUBY MARSH CATTLE CO. LLC
By: Manager
STATE OF NEVADA
COUNTY OF ELKO
This instrument was acknowledged before me on June 18, 2026, by the Manager of Ruby Marsh Cattle
Co. LLC.
Notary Public
NOTARY PUBLIC
STATE OF NEVADA
Elko County

--- page 5 of 10 ---
SB-20260904   page 5
RECEIVED
SEP 01 2026
HBAC LOAN RECORDS
Grass Valley Grazing LLC
P.O. Box 1176 | Battle Mountain, NV 89820
August 28, 2026
Humboldt Basin Ag Credit, ACA
5280 Longley Lane, Suite 200
Reno, NV 89511
Re: Loan 4106976 - change of mailing address
Effective October 1, 2026 please send all statements, notices and tax forms to our new mailing
address:
Grass Valley Grazing LLC
HC 61 Box 148
Battle Mountain, NV 89820
The equipment is staying where it is. The phone number and e-mail you have for us do not change.
Thank you,
Managing Member

--- page 6 of 10 ---
SB-20260904   page 6
RECEIVED
SEP 02 2026
HBAC LOAN RECORDS
CHURCHILL COUNTY CLERK / TREASURER
Fallon, NV 89406
SECURED PROPERTY TAX - PAYMENT HISTORY
FISCAL YEAR
7/1/2025 - 6/30/2026
PARCEL / ASSESSMENT NO.
007-430-08
PRINTED
8/24/2026
ASSESSED OWNER
Carson Sink Dairy LLC
P.O. Box 1669
Fallon, NV 89406
INSTALLMENT
DUE
AMOUNT
PENALTY
PAID DATE
BALANCE
1st
8/18/2025
3,816.25
0.00
8/14/2025
0.00
2nd
10/6/2025
3,816.25
0.00
10/2/2025
0.00
3rd
1/5/2026
3,816.25
0.00
12/30/2025
0.00
4th
3/2/2026
3,816.25
0.00
2/27/2026
0.00
TOTAL
15,265.00
0.00
0.00
2025-26 TAXES PAID IN FULL
No prior-year delinquencies on this parcel as of the print date. Retain this receipt for your records.

--- page 7 of 10 ---
SB-20260904   page 7
RECEIVED
SEP 02 2026
HBAC LOAN RECORDS
Paradise Valley Seed Potato LLC
BALANCE SHEET
As of December 31, 2025
CURRENT ASSETS
Cash and checking
97,500
Accounts receivable
201,400
Crop inventory
508,800
Supplies and prepaid inputs
85,500
Total current assets
893,200
NON-CURRENT ASSETS (cost or market per schedule)
Machinery and equipment
795,100
Vehicles
156,700
Land and improvements
3,527,300
Total non-current assets
4,479,100
TOTAL ASSETS
5,372,300
CURRENT LIABILITIES
Accounts payable
75,700
Operating line - Humboldt Basin Ag Credit
459,500
Current portion of term debt
85,900
Accrued interest and taxes
27,400
Total current liabilities
648,500
NON-CURRENT LIABILITIES
Real estate notes, less current portion
1,250,000
Equipment notes, less current portion
327,700
Total non-current liabilities
1,577,700
TOTAL LIABILITIES
2,226,200
MEMBERS' EQUITY
3,146,100

--- page 8 of 10 ---
SB-20260904   page 8
Paradise Valley Seed Potato LLC
STATEMENT OF INCOME
Year ended December 31, 2025
INCOME
Crop sales
2,258,700
Custom work and other farm income
134,200
Gross farm income
2,392,900
EXPENSES
Seed, fertilizer and chemicals
577,800
Labor
453,000
Fuel, power and pumping
280,000
Repairs
115,500
Interest
146,500
Insurance, taxes and other
100,300
Depreciation
159,000
Total expenses
1,832,100
NET FARM INCOME
560,800
The undersigned certifies to Humboldt Basin Ag Credit, ACA that this financial statement is true, complete
and correct as of the date shown.
Borrower signature / title
Date
8/31/2026

--- page 9 of 10 ---
SB-20260904   page 9
RECEIVED
SEP 03 2026
HBAC LOAN RECORDS
Sagebrush Mutual Insurance Company
900 Idaho Street, Elko, NV 89801
NOTICE OF CANCELLATION OF INSURANCE
Copy to Mortgagee
NAMED INSURED
Jacks Valley Dairy LLC
P.O. Box 923
Gardnerville, NV 89410
MORTGAGEE
Humboldt Basin Ag Credit, ACA, ISAOA
5280 Longley Lane, Suite 200
Reno, NV 89511
POLICY NUMBER
SMF989443
DATE OF NOTICE
8/31/2026
CANCELLATION EFFECTIVE
9/14/2026  12:01 A.M.
You are hereby notified that the above policy is cancelled as of the effective date and hour shown, in accordance
with the policy conditions.
Reason: NON-PAYMENT OF PREMIUM. Installment due: $2,318.00
If the full amount due is received in our office before the effective date, coverage will continue without interruption
and a notice of reinstatement will be sent to all parties. Payment received after the effective date does not by
itself reinstate the policy.
The interest of the mortgagee named above ends on the same effective date.
Authorized Representative
Form CN-10 (03/19)   Mailed first class, proof of mailing retained

--- page 10 of 10 ---
SB-20260904   page 10
RECEIVED
SEP 04 2026
HBAC LOAN RECORDS
Humboldt Basin Ag Credit, ACA
BORROWING BASE CERTIFICATE
Form LN-22 (rev. 1/24)
BORROWER
Big Meadow Alfalfa Inc.
LOAN NO.
4101440
QUARTER ENDED
6/30/2026
ELIGIBLE COLLATERAL
VALUE
ADVANCE RATE
LOANABLE VALUE
Growing crops - alfalfa, 2nd/3rd cutting
410,000
50%
205,000
Hay in stack, 1,180 tons @ $205
241,900
70%
169,330
Accounts receivable under 60 days
186,300
75%
139,725
TOTAL
514,055
Line commitment
900,000
Lesser of loanable value or commitment
514,055
Outstanding balance 6/30/2026
388,000
AVAILABLE
126,055
Borrower certifies that the collateral listed is owned free of liens other than those in favor of the Association, and that no
Event of Default exists.
Borrower signature
Date
9/2/2026
```

## SB-20260911.pdf

[Open the file](inputs/SB-20260911.pdf) · PDF, 19 KB

```
--- page 1 of 10 ---
SB-20260911   page 1
RECEIVED
SEP 08 2026
HBAC LOAN RECORDS
LOAN POLICY OF TITLE INSURANCE
Issued by Intermountain Guaranty Title Insurance Company
through its agent Pinyon Title & Escrow
SCHEDULE A
POLICY NO.
PT-26-40871
DATE OF POLICY
4/6/2026 at 10:12 A.M.
AMOUNT OF INSURANCE
$3,050,000.00
1. Name of Insured: Humboldt Basin Ag Credit, ACA, its successors and/or assigns
2. The estate or interest in the Land encumbered by the Insured Mortgage is: Fee Simple
3. Title is vested in: Quinn River Land & Cattle Inc.
4. The Insured Mortgage and its assignments, if any, are described as follows:
Deed of Trust dated April 3, 2026, executed by Quinn River Land & Cattle Inc., recorded April 6, 2026, Official
Records of Humboldt County, Nevada.
5. The Land referred to in this policy is in Humboldt County, Nevada, APN 007-960-30, and is described in
Exhibit A.
6. Endorsements: ALTA 8.2 (Commercial Environmental), ALTA 9 (Restrictions), ALTA 17 (Access), ALTA 28
(Easements)
Authorized Countersignature - Pinyon Title & Escrow

--- page 2 of 10 ---
SB-20260911   page 2
SCHEDULE B - PART I
Policy No. PT-26-40871
This policy does not insure against loss or damage by reason of the following:
1. Taxes for the fiscal year 2026-27, a lien not yet due and payable.
2. Reservations in the patent from the United States of America.
3. Easement for electric transmission line in favor of the serving utility, recorded in Official Records of Humboldt
County.
4. Rights of way for existing roads, ditches and canals.
5. Water rights, claims or title to water, whether or not shown by the public records.
PART II
None.

--- page 3 of 10 ---
SB-20260911   page 3
RECEIVED
SEP 08 2026
HBAC LOAN RECORDS
Humboldt Basin Ag Credit, ACA
CHATTEL INSPECTION REPORT
Form LN-31 (rev. 6/22)
BORROWER
Walker Bend Ranch LLC
LOAN NO.
4113793
DATE OF INSPECTION
9/2/2026
INSPECTED BY
Abebe Lynch
LOCATION
Home ranch, Lyon County
ITEM
SERIAL / ID
HOURS
COND.
VALUE
Tractor, 125 hp MFWD
LV6125R-30417
1,884
Good
88,000
Loader attachment
H340-11906
Good
11,500
Stock trailer, 24 ft.
1S9GN2420R-0682
Fair
16,000
Total  115,500
Comments: All items seen at home ranch. Trailer floor has been replaced; some rust on gates. No change in storage
location.
Loan officer signature

--- page 4 of 10 ---
SB-20260911   page 4
RECEIVED
SEP 09 2026
HBAC LOAN RECORDS
NEVADA SECRETARY OF STATE
Commercial Recordings Division - Uniform Commercial Code
FILING ACKNOWLEDGMENT
DOCUMENT / FILE NUMBER
2026286950-1
FILED DATE AND TIME
09/02/2026  16:50 PDT
TRANSACTION TYPE
UCC-1 INITIAL FINANCING STATEMENT
DEBTOR
FERNLEY SOD & TURF LLC
P.O. BOX 107
FERNLEY, NV 89408
SECURED PARTY OF RECORD
HUMBOLDT BASIN AG CREDIT, ACA
5280 LONGLEY LANE, SUITE 200
RENO, NV 89511
COLLATERAL: All equipment now owned or hereafter acquired, including without
limitation one sod harvester and two forklifts, and all attachments, accessions,
replacements and proceeds.
Filer reference: 4119207
Filed online. Fee charged to account. Please review for accuracy; errors must be corrected by amendment.

--- page 5 of 10 ---
SB-20260911   page 5
RECEIVED
SEP 09 2026
HBAC LOAN RECORDS
LYON COUNTY RECORDER
27 South Main Street, Yerington, Nevada 89447
September 3, 2026
Humboldt Basin Ag Credit, ACA
Attn: Loan Records
5280 Longley Lane, Suite 200
Reno, NV 89511
RE: DOCUMENT RETURNED UNRECORDED
Deed of Trust - Mason Valley Onion Co. LLC
APN 005-580-07
The enclosed document is returned without recording for the reason(s) checked below:
[ ] Recording fee incorrect or missing
[ ] Assessor's parcel number missing from first page
[ ] Margins or page size do not meet requirements
[X] Notary acknowledgment incomplete - venue (state and county) and notary stamp missing on page 13
[ ] Legal description missing or illegible
Please correct and resubmit the entire document with this letter. Your check has been retained and will be
applied when the document is resubmitted within 60 days.
Deputy Recorder

--- page 6 of 10 ---
SB-20260911   page 6
RECEIVED
SEP 10 2026
HBAC LOAN RECORDS
RANGELAND CASUALTY COMPANY
Policy Service Center, Boise, ID 83707
RENEWAL DECLARATIONS
FARM EQUIPMENT FLOATER
POLICY NUMBER
RC232617
POLICY PERIOD  (12:01 A.M. Standard Time)
From 9/8/2026  to  9/8/2027
NAMED INSURED
Swingle Bench Farms LLC
P.O. Box 1757
Fallon, NV 89406
AGENT
Desert Rim Insurance Services
75 W. Williams Ave., Fallon, NV 89406
ITEM
DESCRIPTION
LIMIT
PREMIUM
1
Combine, 2023, s/n 1H0S7-8841
268,000
2,144
2
Draper header, 35 ft.
61,500
492
3
Grain cart, 1,100 bu.
38,200
306
TOTAL ANNUAL PREMIUM
2,942
Deductible: $2,500 each occurrence.   Forms attached: FEQ 100 (01/22), FEQ 214, IL 017.
LOSS PAYEE / ADDITIONAL INTERESTS
None
Countersigned
Date issued 9/5/2026

--- page 7 of 10 ---
SB-20260911   page 7
RECEIVED
SEP 10 2026
HBAC LOAN RECORDS
LASSEN COUNTY TREASURER - TAX COLLECTOR
Susanville, CA 96130
SECURED PROPERTY TAX BILL - PAID RECEIPT
FISCAL YEAR
7/1/2025 - 6/30/2026
PARCEL / ASSESSMENT NO.
140-230-029
PRINTED
9/1/2026
ASSESSED OWNER
Honey Lake Alfalfa LLC
P.O. Box 365
Susanville, CA 96130
INSTALLMENT
DELINQUENT AFTER
AMOUNT
PENALTY
PAID DATE
BALANCE
1st
12/10/2025
3,940.50
0.00
12/8/2025
0.00
2nd
4/10/2026
3,940.50
0.00
4/7/2026
0.00
TOTAL
7,881.00
0.00
0.00
2025-26 TAXES PAID IN FULL
No prior-year delinquencies on this parcel as of the print date. Retain this receipt for your records.

--- page 8 of 10 ---
SB-20260911   page 8
RECEIVED
SEP 11 2026
HBAC LOAN RECORDS
Sagebrush Mutual Insurance Company
900 Idaho Street, Elko, NV 89801
NOTICE OF REINSTATEMENT
NAMED INSURED
Jacks Valley Dairy LLC
P.O. Box 923
Gardnerville, NV 89410
MORTGAGEE
Humboldt Basin Ag Credit, ACA, ISAOA
5280 Longley Lane, Suite 200
Reno, NV 89511
POLICY NUMBER
SMF989443
DATE OF NOTICE
9/9/2026
POLICY EXPIRES
3/1/2027
The premium due on this policy has been received. The Notice of Cancellation dated 8/31/2026, to be effective
9/14/2026, is withdrawn.
The policy is reinstated with NO LAPSE in coverage. All terms, limits and interests remain as they were before
the notice.
Authorized Representative

--- page 9 of 10 ---
SB-20260911   page 9
RECEIVED
SEP 11 2026
HBAC LOAN RECORDS
Big Valley Wild Rice LLC
BALANCE SHEET
As of December 31, 2025
CURRENT ASSETS
Cash and checking
33,500
Accounts receivable
77,200
Crop inventory
181,400
Supplies and prepaid inputs
30,100
Total current assets
322,200
NON-CURRENT ASSETS (cost or market per schedule)
Machinery and equipment
350,600
Vehicles
55,800
Land and improvements
1,573,500
Total non-current assets
1,979,900
TOTAL ASSETS
2,302,100
CURRENT LIABILITIES
Accounts payable
33,900
Operating line - Humboldt Basin Ag Credit
170,700
Current portion of term debt
40,600
Accrued interest and taxes
10,400
Total current liabilities
255,600
NON-CURRENT LIABILITIES
Real estate notes, less current portion
517,700
Equipment notes, less current portion
111,400
Total non-current liabilities
629,100
TOTAL LIABILITIES
884,700
MEMBERS' EQUITY
1,417,400

--- page 10 of 10 ---
SB-20260911   page 10
Big Valley Wild Rice LLC
STATEMENT OF INCOME
Year ended December 31, 2025
INCOME
Crop sales
998,900
Custom work and other farm income
52,900
Gross farm income
1,051,800
EXPENSES
Seed, fertilizer and chemicals
271,600
Labor
193,600
Fuel, power and pumping
91,900
Repairs
51,500
Interest
52,700
Insurance, taxes and other
40,000
Depreciation
73,900
Total expenses
775,200
NET FARM INCOME
276,600
The undersigned certifies to Humboldt Basin Ag Credit, ACA that this financial statement is true, complete
and correct as of the date shown.
Borrower signature / title
Date
```

## SB-20260918.pdf

[Open the file](inputs/SB-20260918.pdf) · PDF, 21 KB

```
--- page 1 of 9 ---
SB-20260918   page 1
RECEIVED
SEP 14 2026
HBAC LOAN RECORDS
EVIDENCE OF COMMERCIAL PROPERTY INSURANCE
DATE  9/8/2026
This evidence is issued to the additional interest named below. It does not amend, extend or alter the coverage of the policy.
PRODUCER
High Sierra Farm & Ranch Ins. Agency
1140 Vista Blvd., Sparks, NV 89434
COMPANY
Rangeland Casualty Company
Policy Service Center, Boise, ID 83707
NAMED INSURED AND ADDRESS
Truckee Meadows Nursery Inc.
P.O. Box 1300
Reno, NV 89510
POLICY NUMBER
RC731566
LOAN NUMBER
EFFECTIVE DATE
9/20/2026
EXPIRATION DATE
9/20/2027
CONTINUED UNTIL TERMINATED IF CHECKED
[   ]
PROPERTY INFORMATION - LOCATION / DESCRIPTION
Scheduled mobile equipment: 3 forklifts, 2022 delivery truck box
Nursery yard, Reno, NV
COVERAGE / PERILS / FORMS
AMOUNT OF INSURANCE
DEDUCTIBLE
Scheduled mobile equipment - special form
148,000
1,000
Rented / leased equipment
25,000
1,000
CANCELLATION
Should the policy be terminated, the company will give the additional interest identified below 10 days written notice for non-payment
of premium and 30 days for any other reason.
ADDITIONAL INTEREST - NAME AND ADDRESS
Humboldt Basin Ag Credit, ACA, ISAOA
5280 Longley Lane, Suite 200
Reno, NV 89511
INTEREST
[   ] MORTGAGEE
[X] LENDER'S LOSS PAYABLE
[   ] ADDITIONAL INSURED
AUTHORIZED REPRESENTATIVE

--- page 2 of 9 ---
SB-20260918   page 2
RECEIVED
SEP 14 2026
HBAC LOAN RECORDS
STATE OF CALIFORNIA
Office of the Secretary of State
UCC Filing Acknowledgment  -  1500 11th Street, Sacramento, CA 95814
DOCUMENT / FILE NUMBER
U260118204973
FILED DATE AND TIME
09/10/2026  10:25 PDT
TRANSACTION TYPE
UCC-3 AMENDMENT - CONTINUATION
INITIAL FINANCING STATEMENT FILE NO.
U220183049003
INITIAL FILING DATE
01/21/2022
DEBTOR
SURPRISE VALLEY STOCKMEN INC.
P.O. BOX 1735
ALTURAS, CA 96101
SECURED PARTY OF RECORD
HUMBOLDT BASIN AG CREDIT, ACA
5280 LONGLEY LANE, SUITE 200
RENO, NV 89511
[X] CONTINUATION: Effectiveness of the Financing Statement identified above with
respect to the security interest(s) of the Secured Party authorizing this
Continuation Statement is continued for the additional period provided by applicable
law.
Filer reference: HBAC Loan Records
Filed online. Fee charged to account. Please review for accuracy; errors must be corrected by amendment.

--- page 3 of 9 ---
SB-20260918   page 3
RECEIVED
SEP 15 2026
HBAC LOAN RECORDS
EVIDENCE OF COMMERCIAL PROPERTY INSURANCE
DATE  8/20/2026
This evidence is issued to the additional interest named below. It does not amend, extend or alter the coverage of the policy.
PRODUCER
High Sierra Farm & Ranch Ins. Agency
1140 Vista Blvd., Sparks, NV 89434
COMPANY
Pacific Agrarian Insurance Company
P.O. Box 4410, Sacramento, CA 95812
NAMED INSURED AND ADDRESS
Stillwater Slough Farms LLC
P.O. Box 1305
Fallon, NV 89406
POLICY NUMBER
PAG-815391
LOAN NUMBER
4103305
4109877
EFFECTIVE DATE
8/15/2026
EXPIRATION DATE
8/15/2027
CONTINUED UNTIL TERMINATED IF CHECKED
[   ]
PROPERTY INFORMATION - LOCATION / DESCRIPTION
Barn, shop, hay shed and irrigation equipment
Equipment floater: 2 swathers, 1 big baler
COVERAGE / PERILS / FORMS
AMOUNT OF INSURANCE
DEDUCTIBLE
Farm buildings - special form, RC
1,460,000
5,000
Scheduled farm equipment - ACV
310,000
2,500
Hay in storage
180,000
5,000
CANCELLATION
Should the policy be terminated, the company will give the additional interest identified below 10 days written notice for non-payment
of premium and 30 days for any other reason.
ADDITIONAL INTEREST - NAME AND ADDRESS
Humboldt Basin Ag Credit, ACA, ISAOA
5280 Longley Lane, Suite 200
Reno, NV 89511
INTEREST
[X] MORTGAGEE
[X] LENDER'S LOSS PAYABLE
[   ] ADDITIONAL INSURED
AUTHORIZED REPRESENTATIVE

--- page 4 of 9 ---
SB-20260918   page 4
RECEIVED
SEP 15 2026
HBAC LOAN RECORDS
NEVADA SECRETARY OF STATE
Commercial Recordings Division - Uniform Commercial Code
FILING ACKNOWLEDGMENT
DOCUMENT / FILE NUMBER
2026288133-6
FILED DATE AND TIME
09/09/2026  16:27 PDT
TRANSACTION TYPE
UCC-3 AMENDMENT - PARTY INFORMATION CHANGE
INITIAL FINANCING STATEMENT FILE NO.
2025108262-8
INITIAL FILING DATE
04/25/2025
DEBTOR
KESSLER FLAT HAY LLC
P.O. BOX 1141
BATTLE MOUNTAIN, NV 89820
SECURED PARTY OF RECORD
HUMBOLDT BASIN AG CREDIT, ACA
5280 LONGLEY LANE, SUITE 200
RENO, NV 89511
[X] PARTY INFORMATION CHANGE. This change affects [X] Debtor [ ] Secured Party of
record.
[X] CHANGE name and/or address.
CURRENT RECORD INFORMATION: KESSLER FLAT HAY LLC
CHANGED (NEW) INFORMATION: KESSLER FLAT FARMS LLC
Filer reference: HBAC Loan Records
Filed online. Fee charged to account. Please review for accuracy; errors must be corrected by amendment.

--- page 5 of 9 ---
SB-20260918   page 5
RECEIVED
SEP 16 2026
HBAC LOAN RECORDS
HEARTLINE CROP INSURANCE SERVICES
An Approved Insurance Provider
ASSIGNMENT OF INDEMNITY
INSURED'S NAME
Lahontan Row Crops LLC
POLICY NUMBER
27-001-884316
CROP YEAR
2026
ASSIGNEE (CREDITOR)
Humboldt Basin Ag Credit, ACA
5280 Longley Lane, Suite 200
Reno, NV 89511
STATE / COUNTY
Nevada
Churchill
CROP(S)
Corn
Wheat
Forage production
The insured assigns to the creditor named above any indemnity which may become payable under the policy for the
crop year and crops shown. The assignment is subject to all terms of the policy, and payment will be made by joint
check to the insured and the assignee. It terminates at the end of the crop year shown.
Insured's signature
3/12/2026
Date
Assignee's signature
3/12/2026
FOR PROVIDER USE
Approved and accepted  3/19/2026      Copy re-sent to assignee 9/14/2026

--- page 6 of 9 ---
SB-20260918   page 6
RECEIVED
SEP 16 2026
HBAC LOAN RECORDS
Humboldt Basin Ag Credit, ACA
BORROWING BASE CERTIFICATE
Form LN-22 (rev. 1/24)
BORROWER
Reese River Livestock LLC
LOAN NO.
4115218
QUARTER ENDED
6/30/2026
ELIGIBLE COLLATERAL
VALUE
ADVANCE RATE
LOANABLE VALUE
Breeding cows, 318 hd @ $1,950
620,100
65%
403,065
Calves, 251 hd @ $980
245,980
65%
159,887
Feed on hand, 160 tons @ $190
30,400
60%
18,240
TOTAL
581,192
Line commitment
540,000
Lesser of loanable value or commitment
540,000
Outstanding balance 6/30/2026
402,500
AVAILABLE
137,500
Borrower certifies that the collateral listed is owned free of liens other than those in favor of the Association, and that no
Event of Default exists.
Borrower signature
Date
9/14/2026

--- page 7 of 9 ---
SB-20260918   page 7
RECEIVED
SEP 17 2026
HBAC LOAN RECORDS
Pacific Agrarian Insurance Company
P.O. Box 4410, Sacramento, CA 95812
NOTICE OF CANCELLATION OF INSURANCE
Copy to Mortgagee
NAMED INSURED
Palomino Valley Hay & Horse LLC
P.O. Box 109
Reno, NV 89510
MORTGAGEE
Humboldt Basin Ag Credit, ACA, ISAOA
5280 Longley Lane, Suite 200
Reno, NV 89511
POLICY NUMBER
PAG-519535
DATE OF NOTICE
9/9/2026
CANCELLATION EFFECTIVE
9/21/2026  12:01 A.M.
You are hereby notified that the above policy is cancelled as of the effective date and hour shown, in accordance
with the policy conditions.
Reason: NON-PAYMENT OF PREMIUM. Installment due: $1,094.00
If the full amount due is received in our office before the effective date, coverage will continue without interruption
and a notice of reinstatement will be sent to all parties. Payment received after the effective date does not by
itself reinstate the policy.
The interest of the mortgagee named above ends on the same effective date.
Authorized Representative
Form CN-10 (03/19)   Mailed first class, proof of mailing retained

--- page 8 of 9 ---
SB-20260918   page 8
RECEIVED
SEP 18 2026
HBAC LOAN RECORDS
DOC # 5268876
09/04/2026  12:26
Official Record
Requested by PINYON TITLE & ESCROW
WASHOE COUNTY RECORDER
Fee: $43.00   RPTT: $0.00   Page 1 of 14
APN: 008-360-08
RECORDING REQUESTED BY:
Pinyon Title & Escrow   Order PT-26-41377
WHEN RECORDED MAIL TO:
Humboldt Basin Ag Credit, ACA
Attn: Loan Records
5280 Longley Lane, Suite 200
Reno, NV 89511
DEED OF TRUST, ASSIGNMENT OF RENTS,
SECURITY AGREEMENT AND FIXTURE FILING
THIS DEED OF TRUST is made as of September 3, 2026, by HUNGRY VALLEY ORGANICS LLC, a
Nevada limited liability company ("Trustor"), to PINYON TITLE & ESCROW ("Trustee"), for the
benefit of HUMBOLDT BASIN AG CREDIT, ACA ("Beneficiary"), whose address is 5280 Longley
Lane, Suite 200, Reno, NV 89511.
Trustor irrevocably grants, transfers and assigns to Trustee, in trust, with power of sale, all that real
property in the County of Washoe, State of Nevada, described in Exhibit A, containing 64 acres, more or
less, together with all buildings, improvements, fixtures, wells, pumps, water rights, ditch and reservoir
rights, permits and certificates appurtenant to the property.
FOR THE PURPOSE OF SECURING:
(1) Payment of the indebtedness evidenced by a promissory note of even date in the original principal
amount of $935,000.00, with interest, having a final maturity of September 1, 2046; (2) future advances;
and (3) performance of each agreement of Trustor contained in this Deed of Trust and the Loan
Agreement.
Trustor agrees to keep the property insured against loss by fire and other hazards with loss payable to
Beneficiary; to pay before delinquency all taxes and assessments; and to furnish financial information as
the Loan Agreement requires.

--- page 9 of 9 ---
SB-20260918   page 9
DOC # 5268876   Page 13 of 14
IN WITNESS WHEREOF, Trustor has executed this Deed of Trust as of the date first written above.
TRUSTOR:
HUNGRY VALLEY ORGANICS LLC
By: Manager
STATE OF NEVADA
COUNTY OF WASHOE
This instrument was acknowledged before me on September 3, 2026, by the Manager of Hungry Valley
Organics LLC.
Notary Public
NOTARY PUBLIC
STATE OF NEVADA
Washoe County
```

## SB-20260925.pdf

[Open the file](inputs/SB-20260925.pdf) · PDF, 22 KB

```
--- page 1 of 11 ---
SB-20260925   page 1
RECEIVED
SEP 21 2026
HBAC LOAN RECORDS
PACIFIC AGRARIAN INSURANCE COMPANY
POLICY CHANGE ENDORSEMENT NO. 1
POLICY NUMBER
PAG-698202
POLICY PERIOD
8/1/2026 to 8/1/2027
NAMED INSURED
Dayton Valley Greenhouses Inc.
P.O. Box 392
Dayton, NV 89403
ENDORSEMENT EFFECTIVE
8/1/2026
DATE ISSUED
9/16/2026
In consideration of no change in premium, it is agreed that the following Mortgageholder is added to the Declarations,
as its interest may appear:
MORTGAGEHOLDER
Humboldt Basin Ag Credit, ACA, ISAOA
5280 Longley Lane, Suite 200
Reno, NV 89511
Applies to: Buildings 1 through 6 (greenhouses) and headhouse, 22 acres, Dayton, Lyon County, Nevada.
All other terms and conditions of the policy remain unchanged.
Authorized Representative
Agent: Carson River Insurance Center, Dayton, NV

--- page 2 of 11 ---
SB-20260925   page 2
RECEIVED
SEP 21 2026
HBAC LOAN RECORDS
Lamoille Meadows Ranch LLC
P.O. Box 864 | Elko, NV 89801
September 16, 2026
Humboldt Basin Ag Credit, ACA
Loan Records
5280 Longley Lane, Suite 200
Reno, NV 89511
Re: Loan 4108564
Please note that we have changed accountants. Beginning with the 2026 year our books and tax
returns will be prepared by Ruby Valley Accounting Group in Elko. They have our permission to
send our year-end statements and returns directly to you and to answer questions about them.
Our 2025 statements, which you already have, are not affected.
Sincerely,
Managing Member

--- page 3 of 11 ---
SB-20260925   page 3
RECEIVED
SEP 22 2026
HBAC LOAN RECORDS
DOC # 522936
08/31/2026  11:26
Official Record
Requested by RUBY CREST TITLE CO.
PERSHING COUNTY RECORDER
Fee: $43.00    Page 1 of 1
APN: 003-600-20
WHEN RECORDED MAIL TO:
Unionville Ranch LLC
P.O. Box 901
Lovelock, NV 89419
SUBSTITUTION OF TRUSTEE AND
DEED OF FULL RECONVEYANCE
Humboldt Basin Ag Credit, ACA, the present Beneficiary under the Deed of Trust dated May 18, 2012,
made by Unionville Ranch LLC, Trustor, and recorded May 21, 2012 as Document No. 477379, Official
Records of Pershing County, Nevada, hereby substitutes Ruby Crest Title Co. as Trustee.
The Trustee, having received from the Beneficiary a written request to reconvey stating that all sums
secured by the Deed of Trust have been fully paid, hereby RECONVEYS, without warranty, to the person
or persons legally entitled to it, the estate now held by it under the Deed of Trust.
Dated: August 26, 2026
Beneficiary: Humboldt Basin Ag Credit, ACA
Trustee: Ruby Crest Title Co.
(Acknowledgments on attached page)

--- page 4 of 11 ---
SB-20260925   page 4
RECEIVED
SEP 22 2026
HBAC LOAN RECORDS
LOAN POLICY OF TITLE INSURANCE
Issued by Intermountain Guaranty Title Insurance Company
through its agent Ruby Crest Title Co.
SCHEDULE A
POLICY NO.
RC-26-71942
DATE OF POLICY
6/8/2026 at 10:12 A.M.
AMOUNT OF INSURANCE
$1,150,000.00
1. Name of Insured: Humboldt Basin Ag Credit, ACA, its successors and/or assigns
2. The estate or interest in the Land encumbered by the Insured Mortgage is: Fee Simple
3. Title is vested in: Genoa Bench Vineyards LLC
4. The Insured Mortgage and its assignments, if any, are described as follows:
Deed of Trust dated June 5, 2026, executed by Genoa Bench Vineyards LLC, recorded June 8, 2026, Official
Records of Douglas County, Nevada.
5. The Land referred to in this policy is in Douglas County, Nevada, APN 012-610-19, and is described in Exhibit
A.
6. Endorsements: ALTA 8.2 (Commercial Environmental), ALTA 9 (Restrictions), ALTA 17 (Access), ALTA 28
(Easements)
Authorized Countersignature - Ruby Crest Title Co.

--- page 5 of 11 ---
SB-20260925   page 5
SCHEDULE B - PART I
Policy No. RC-26-71942
This policy does not insure against loss or damage by reason of the following:
1. Taxes for the fiscal year 2026-27, a lien not yet due and payable.
2. Reservations in the patent from the United States of America.
3. Easement for electric transmission line in favor of the serving utility, recorded in Official Records of Douglas
County.
4. Rights of way for existing roads, ditches and canals.
5. Water rights, claims or title to water, whether or not shown by the public records.
PART II
None.

--- page 6 of 11 ---
SB-20260925   page 6
RECEIVED
SEP 23 2026
HBAC LOAN RECORDS
NEVADA SECRETARY OF STATE
Commercial Recordings Division - Uniform Commercial Code
FILING ACKNOWLEDGMENT
DOCUMENT / FILE NUMBER
2026290278-0
FILED DATE AND TIME
09/17/2026  11:12 PDT
TRANSACTION TYPE
UCC-3 AMENDMENT - TERMINATION
INITIAL FINANCING STATEMENT FILE NO.
2021199591-6
INITIAL FILING DATE
05/07/2021
DEBTOR
HUALAPAI FLAT FARMS LLC
P.O. BOX 1754
WINNEMUCCA, NV 89445
SECURED PARTY OF RECORD
HUMBOLDT BASIN AG CREDIT, ACA
5280 LONGLEY LANE, SUITE 200
RENO, NV 89511
[X] TERMINATION: Effectiveness of the Financing Statement identified above is
terminated with respect to the security interest(s) of the Secured Party authorizing
this Termination Statement.
Filer reference: HBAC Loan Records
Filed online. Fee charged to account. Please review for accuracy; errors must be corrected by amendment.

--- page 7 of 11 ---
SB-20260925   page 7
RECEIVED
SEP 23 2026
HBAC LOAN RECORDS
Humboldt Basin Ag Credit, ACA
CHATTEL INSPECTION REPORT
Form LN-31 (rev. 6/22)
BORROWER
Likely Flat Farms LLC
LOAN NO.
4116734
DATE OF INSPECTION
9/16/2026
INSPECTED BY
Lawrence Pruitt
LOCATION
Home ranch, Modoc County
ITEM
SERIAL / ID
HOURS
COND.
VALUE
Swather, 16 ft. disc header
WR99-70215
612
Good
121,000
Twin rake
VR1428-3309
Good
24,500
Tractor, 100 hp
6100M-58840
1,120
Good
67,000
Total  212,500
Comments: All items accounted for. Swather in the field, finishing third cutting. Serial numbers checked against
security agreement schedule.
Loan officer signature

--- page 8 of 11 ---
SB-20260925   page 8
RECEIVED
SEP 24 2026
HBAC LOAN RECORDS
Smith Valley Garlic LLC
BALANCE SHEET
As of June 30, 2026
CURRENT ASSETS
Cash and checking
42,100
Accounts receivable
87,600
Crop inventory
271,700
Supplies and prepaid inputs
31,000
Total current assets
432,400
NON-CURRENT ASSETS (cost or market per schedule)
Machinery and equipment
419,700
Vehicles
72,200
Land and improvements
877,200
Total non-current assets
1,369,100
TOTAL ASSETS
1,801,500
CURRENT LIABILITIES
Accounts payable
34,400
Operating line - Humboldt Basin Ag Credit
237,300
Current portion of term debt
46,400
Accrued interest and taxes
10,300
Total current liabilities
328,400
NON-CURRENT LIABILITIES
Real estate notes, less current portion
673,000
Equipment notes, less current portion
120,000
Total non-current liabilities
793,000
TOTAL LIABILITIES
1,121,400
MEMBERS' EQUITY
680,100

--- page 9 of 11 ---
SB-20260925   page 9
Smith Valley Garlic LLC
STATEMENT OF INCOME
Year ended June 30, 2026
INCOME
Crop sales
1,148,200
Custom work and other farm income
57,200
Gross farm income
1,205,400
EXPENSES
Seed, fertilizer and chemicals
305,500
Labor
169,000
Fuel, power and pumping
120,200
Repairs
56,900
Interest
66,100
Insurance, taxes and other
50,600
Depreciation
81,100
Total expenses
849,400
NET FARM INCOME
356,000
The undersigned certifies to Humboldt Basin Ag Credit, ACA that this financial statement is true, complete
and correct as of the date shown.
Borrower signature / title
Date
9/21/2026

--- page 10 of 11 ---
SB-20260925   page 10
RECEIVED
SEP 24 2026
HBAC LOAN RECORDS
RANGELAND CASUALTY COMPANY
Policy Service Center, Boise, ID 83707
RENEWAL DECLARATIONS
FARM AND RANCH PACKAGE POLICY
POLICY NUMBER
RC907537
POLICY PERIOD  (12:01 A.M. Standard Time)
From 10/1/2026  to  10/1/2027
NAMED INSURED
Janesville Orchards LLC
P.O. Box 768
Susanville, CA 96130
AGENT
Lassen Valley Insurance
2210 Main St., Susanville, CA 96130
ITEM
DESCRIPTION
LIMIT
PREMIUM
1
Cold storage building, 6,400 sq. ft.
485,000
2,813
2
Equipment shed
92,000
534
3
Farm personal property - scheduled
140,000
910
TOTAL ANNUAL PREMIUM
4,257
Deductible: $5,000 each occurrence.   Forms attached: FRP 001 (04/21), FRP 030, FRP 412 Mortgageholders.
MORTGAGEHOLDER
Humboldt Basin Ag Credit, ACA, its successors and/or assigns, ATIMA
5280 Longley Lane, Suite 200, Reno, NV 89511
Countersigned
Date issued 9/17/2026

--- page 11 of 11 ---
SB-20260925   page 11
RECEIVED
SEP 25 2026
HBAC LOAN RECORDS
MODOC COUNTY TREASURER - TAX COLLECTOR
Alturas, CA 96101
SECURED PROPERTY TAX BILL - PAID RECEIPT
FISCAL YEAR
7/1/2025 - 6/30/2026
PARCEL / ASSESSMENT NO.
119-370-009
PRINTED
9/15/2026
ASSESSED OWNER
Pit River Timber & Cattle LLC
P.O. Box 1586
Alturas, CA 96101
INSTALLMENT
DELINQUENT AFTER
AMOUNT
PENALTY
PAID DATE
BALANCE
1st
12/10/2025
4,579.50
0.00
12/8/2025
0.00
2nd
4/10/2026
4,579.50
0.00
4/7/2026
0.00
TOTAL
9,159.00
0.00
0.00
2025-26 TAXES PAID IN FULL
No prior-year delinquencies on this parcel as of the print date. Retain this receipt for your records.
```
