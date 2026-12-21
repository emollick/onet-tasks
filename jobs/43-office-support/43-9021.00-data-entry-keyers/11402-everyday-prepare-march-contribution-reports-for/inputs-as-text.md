# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Prep\_Workbook\_Template.xlsx

[Open the file](inputs/Prep_Workbook_Template.xlsx) · Excel workbook, 11 KB

**Sheet: Report Control**

| Charter Oak Interior Trades Benefit Funds - Report Control |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Run date: |   |   | Prepared by: |   |   |   |   |   |   |   |   |   |   |   |   |
| Employer No. | Employer Name | Work Month | Came By | Lines on Report | Hours on Report | Amount on Report | Receipt Ref. | Amount Received | Receipt Less Report | Lines Batched | Hours Batched | Amount Batched | Lines Held | Hours Held | Amount Held |

… (more columns in the original file)

**Sheet: Batch Headers**

| Charter Oak Interior Trades Benefit Funds - Batch Headers |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Run date: |   | Prepared by: |   |   |   |   |   |   |
| Batch No. | Work Month | Employers in Batch | Lines | Total Hours | Total Amount | Hash Total (Member ID) | Keyed By | Date Keyed |

**Sheet: Keying Lines**

| Charter Oak Interior Trades Benefit Funds - Keying Lines |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Run date: |   |   | Prepared by: |   |   |   |   |   |   |
| Batch No. | Line No. | Work Month | Employer No. | Member ID | Last Name | First Name | Class | Hours | Amount |

… (42 more rows in the original file)

**Sheet: Queries**

| Charter Oak Interior Trades Benefit Funds - Queries |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Run date: |   |   | Prepared by: |   |   |   |   |   |   |   |   |   |
| Item | Reason Code | Employer No. | Employer Name | Work Month | Member ID as Reported | Name as Reported | What Was Found | Action (Held / Keyed / Info) | Lines Held | Hours Held | Amount Held | Refer To |

## Report\_Prep\_Guide.docx

[Open the file](inputs/Report_Prep_Guide.docx) · Word document, 39 KB

Charter Oak Interior Trades Benefit Funds, Contributions Department. Revised January 5, 2026. Questions to Rosemary Cunningham.

#### 1. Reports

- **One report per employer per work month.** If the same report comes in twice by different routes, work from the portal copy and list the other under reason code 11.

- **Nil reports** get a row on Report Control with zeros. Nothing goes to keying.

- **Hours** are hours worked. Where regular and overtime are shown separately, add them.

- **Handwritten changes** initialed by the employer are read as the reported figure.

- **No member ID on the report?** Find the member by SSN last 4 and name.

- **Receipts.** Match each report to its bank receipt. Only receipts marked CONTRIB pay for reports. One check can cover several reports; compare the check with their combined total and enter each report's own share.

#### 2. Lines

- **Names** are keyed the way Member Records has them: capitals, no punctuation, no accents. Nicknames, initials, spacing and punctuation are not name differences and need no query.

- **Class** is the member's class for the work month, not the class today. Check the effective date on the member list. Foreperson (F1) is not on the list: employers may report any J1 as F1 for all or part of a month.

- **Status.** A (active) and I (no recent hours) are keyed as usual. R is retired.

- **Amount** is hours times the rate in section 6. Employers who work out each fund separately can be a few cents off. Up to \$0.05 a line, key our figure; no query. The cents show up in the Amount Difference column.

- **Same member, two classes in one report:** keep two lines.

#### 3. Reason codes

| **Code** | **What you find**                                                              | **What to do**                                                                                  | **Refer to**      |
|----------|--------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------|-------------------|
| 01       | Member not on the member list                                                  | Hold the line                                                                                   | Member Records    |
| 02       | Member ID does not match, but last 4 and name both agree with one member       | Key the line with the ID on the member list                                                     | Employer Services |
| 03       | Surname differs; ID and last 4 agree                                           | Key the line under the name on the member list                                                  | Member Records    |
| 04       | Class differs from the member's class for the work month                       | Hold the line                                                                                   | Employer Services |
| 05       | Line amount is off by more than \$0.05                                         | If our figure brings the lines to the report's own total, key our figure. If not, hold the line | Employer Services |
| 06       | Report total is wrong, but the lines are good and the receipt agrees with them | Key the lines                                                                                   | Employer Services |
| 07       | Same member twice in one report, same class                                    | Hours differ: combine into one line and key it. Hours identical: hold both lines                | Employer Services |
| 08       | More than 240 hours for a member in the work month, all employers together     | Hold the member's lines                                                                         | Employer Services |
| 09       | Retired member with hours                                                      | Hold the line                                                                                   | Pension           |
| 10       | Receipt differs from the report total by more than \$5.00                      | Hold the whole report                                                                           | Employer Services |
| 11       | Same report received twice                                                     | Use one; list the other                                                                         | None              |
| 12       | Contribution receipt with no report                                            | List it                                                                                         | Employer Services |

Everything with a reason code gets an entry on the Queries tab, held or not. Give the reported figure and ours, so that whoever picks it up can call without opening the report. A report held under code 10 is one entry.

#### 4. Batches

- Sort lines by work month, employer number, then member ID.

- A batch has one work month and no more than 50 lines. Older work months go first.

- Keep an employer's report in one batch. If the next report will not fit, close the batch and start another. Do not go back and fill gaps.

- Batch numbers are YYMM-nnn, in sequence. Line numbers start at 1 in each batch.

- Each batch header carries the number of lines, total hours, total amount and a hash total, which is the plain sum of the member IDs as keyed. Leave Keyed By and Date Keyed for the keying unit.

#### 5. Report Control

One row for each report, in the same order as the batches. Lines, hours and amount "on Report" are the count of lines sent and the employer's own printed totals. Held figures are as reported. Difference is the report less batched less held; explain any difference in the Note column. Put a totals row at the bottom.

#### 6. Class codes and hourly rates (work months from June 2025)

| **Code** | **Class**            | **Also seen as** | **Health** | **Pension** | **Annuity** | **Training** | **Total rate** |
|----------|----------------------|------------------|------------|-------------|-------------|--------------|----------------|
| J1       | Journeyworker        | Journeyman, JW   | 11.85      | 9.35        | 6.00        | 0.60         | 27.80          |
| F1       | Foreperson           | Foreman          | 11.85      | 9.35        | 7.00        | 0.60         | 28.80          |
| A1       | Apprentice, 1st year | Appr 1st yr      | 11.85      | 0.00        | 0.00        | 0.75         | 12.60          |
| A2       | Apprentice, 2nd year | Appr 2nd yr      | 11.85      | 2.35        | 1.45        | 0.75         | 16.40          |
| A3       | Apprentice, 3rd year | Appr 3rd yr      | 11.85      | 4.65        | 2.95        | 0.75         | 20.20          |
| A4       | Apprentice, 4th year | Appr 4th yr      | 11.85      | 7.00        | 4.40        | 0.75         | 24.00          |
| SW       | Shop worker          | Shop             | 11.85      | 3.10        | 1.00        | 0.25         | 16.20          |

## bank\_receipts\_2026-04-01\_to\_2026-04-16.csv

[Open the file](inputs/bank_receipts_2026-04-01_to_2026-04-16.csv) · CSV table, 1 KB

| DEPOSIT\_DATE | TYPE | REF\_NO | REMITTER | EMPLOYER\_NO | PURPOSE | MEMO | AMOUNT |
|---|---|---|---|---|---|---|---|
| 04/06/2026 | LBX | 1159 | COLTSVILLE FINISH CARPENTRY | 1318 | CONTRIB | FEB HOURS | 20633.60 |
| 04/07/2026 | ACH | 0407-221 | PEQUABUCK PARTITION CORP | 1455 | CONTRIB | PORTAL | 38799.90 |
| 04/08/2026 | LBX | 2287 | POPE PARK PLASTERING | 1231 | AUDIT | 2024 AUDIT INST 3 OF 6 | 612.50 |
| 04/09/2026 | ACH | 0409-118 | HANGING HILLS FLOORING LLC | 1291 | CONTRIB | MARCH | 9746.80 |
| 04/09/2026 | ACH | 0409-164 | TALCOTT RIDGE INTERIORS | 1042 | CONTRIB | PORTAL | 64023.45 |
| 04/10/2026 | ACH | 0410-097 | SHADE TOBACCO VALLEY INT | 1402 | CONTRIB | PORTAL | 55924.70 |
| 04/13/2026 | LBX | 20418 | HOCKANUM DRYWALL &amp; PLASTER |   | CONTRIB |   | 50288.80 |
| 04/13/2026 | LBX | 7736 | SILAS DEANE CEILINGS INC | 1205 | CONTRIB |   | 40026.55 |
| 04/13/2026 | ACH | 0413-203 | NORTHFIELD WALL SYSTEMS | 1274 | CONTRIB | PORTAL | 70550.40 |
| 04/14/2026 | LBX | 51107 | FARMINGTON VALLEY DRYWALL | 1187 | CONTRIB | 1187/1188 MARCH | 79284.20 |
| 04/14/2026 | LBX | 30552 | MATTABESETT PAINTING |   | CONTRIB | MAR 2026 | 31995.30 |
| 04/14/2026 | ACH | 0414-056 | MARLBOROUGH MILLWORK | 1163 | CONTRIB | MARCH | 36418.65 |
| 04/15/2026 | LBX | 1163 | COLTSVILLE FINISH CARPENTRY | 1318 | CONTRIB | MAR HOURS | 24512.60 |
| 04/15/2026 | ACH | 0415-140 | QUINNIPIAC GLASS GLAZING | 1249 | CONTRIB |   | 45759.27 |
| 04/15/2026 | ACH | 0415-188 | SCANTIC RIVER CONTRACTORS | 1333 | CONTRIB | PORTAL | 53899.20 |

## emailed\_reports\_March2026.xlsx

[Open the file](inputs/emailed_reports_March2026.xlsx) · Excel workbook, 14 KB

**Sheet: Received**

| Reports received by email, March 2026 work month |   |   |   |   |
|---|---|---|---|---|
| Attachments copied in as they came, one tab each.  S. Hawkins, Employer Services |   |   |   |   |
| Tab | Employer No. | Employer | Sent by | Received |
| 1163 | 1163 | Marlborough Millwork &amp; Install LLC | Peter Barnes | 04/14/2026 10:05 |
| 1187 | 1187 | Farmington Valley Drywall, Inc. | Reggie Marshall | 04/13/2026 08:41 |
| 1188 | 1188 | Farmington Valley Acoustics LLC | Reggie Marshall | 04/13/2026 08:41 |
| 1249 | 1249 | Quinnipiac Glass &amp; Glazing Corp. | Payroll Dept. | 04/15/2026 13:22 |
| 1402 | 1402 | Shade Tobacco Valley Interiors LLC | Payroll Dept. | 04/10/2026 11:52 |

**Sheet: 1163**

| MARLBOROUGH MILLWORK &amp; INSTALL LLC |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Benefit fund hours, March 2026 |   |   |   |   |   |   |   |
| Paid by ACH 4/14/26 |   |   |   |   |   |   |   |
| Name | Member # | SS# (last 4) | Class | Reg Hrs | OT Hrs | Rate | Amount Due |
| Scott Brooks | 226596 | 0544 | J1 | 160 |   | 27.8 | 4448 |
| William Carbone | 255362 | 9387 | J1 | 40 |   | 27.8 | 1112 |
| Richard B. Caron | 214421 | 2335 | A4 | 154 | 6 | 24 | 3840 |
| Jennifer B. De La Cruz | 235016 | 1936 | A2 | 176 |   | 16.4 | 2886.4 |
| Michelle Esposito | 241962 | 1924 | A1 | 152 | 8 | 12.6 | 2016 |
| Adam H. Jenkins | 234242 | 2759 | J1 | 176 | 5.5 | 27.8 | 5045.7 |
| Piotr Keane | 206462 | 0906 | J1 | 32 |   | 27.8 | 889.6 |
| Anthony Kowalczyk | 232799 | 2783 | A1 | 176 | 5.5 | 12.6 | 2286.9 |
| Patrick Muñoz | 208079 | 7225 | J1 | 165.25 | 6 | 27.8 | 4760.75 |
| Daniel Nowak | 247669 | 9767 | J1 | 32 |   | 27.8 | 889.6 |
| Gary Silva | 213653 | 9758 | J1 | 176 | 4 | 27.8 | 5004 |
| Salvatore F. Sullivan | 212053 | 8555 | A3 | 155.5 | 8 | 20.2 | 3302.7 |
| TOTAL |   |   |   | 1594.75 | 43 |   | 36481.7 |

**Sheet: 1187**

| Farmington Valley Drywall, Inc. |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Union fringe hours - weeks ending in March 2026 (through 3/31) |   |   |   |   |   |   |   |   |   |   |   |
| One check covers Drywall and Acoustics.  R. Marshall |   |   |   |   |   |   |   |   |   |   |   |
| Employee | Last 4 | Trade | Job | 3/7 | 3/14 | 3/21 | 3/28 | 3/31 | Total Hrs | Rate | Contribution |
| CARON, DUC | 2411 | Journeyman | UHP Bldg 4 | 22 | 22 | 21.5 | 22 | 8.5 | 96 | 27.8 | 2668.8 |
| CARVALHO, ERROL | 7266 | Shop | UHP Bldg 4 | 20 | 20 | 20 | 20 | 8 | 88 | 16.2 | 1425.6 |
| CORDERO, ANDRE | 7302 | Appr 4th yr | Copper Beech Sch. | 36.5 | 36.5 | 36 | 36.5 | 14.5 | 160 | 24 | 3840 |
| CORDERO, JENNIFER | 8186 | Appr 2nd yr | Trumbull St. | 39 | 39 | 39.5 | 39 | 15.5 | 172 | 16.4 | 2820.8 |
| CYR, ERIC | 4630 | Journeyman | Copper Beech Sch. | 41 | 41 | 42 | 41 | 16.5 | 181.5 | 27.8 | 5045.7 |
| DELGADO, THOMAS | 2628 | Appr 1st yr | Trumbull St. | 41 | 41 | 40.5 | 41 | 16.5 | 180 | 12.6 | 2268 |
| FOSTER, ANDRE | 7983 | Journeyman | Copper Beech Sch. | 34.5 | 34.5 | 34.5 | 34.5 | 14 | 152 | 27.8 | 4225.6 |
| FRANCIS, JORGE | 8182 | Journeyman | Trumbull St. | 27.5 | 27.5 | 26.5 | 27.5 | 11 | 120 | 27.8 | 3336 |
| FRANCIS, TYRONE | 0612 | Journeyman | Copper Beech Sch. | 20 | 20 | 20 | 20 | 8 | 88 | 27.8 | 2446.4 |
| HOXHA, DOMINIC | 1174 | Journeyman | Trumbull St. | 34 | 34 | 33.25 | 34 | 13.5 | 148.75 | 27.8 | 4135.25 |
| O'BRIEN, DANIEL | 6753 | Journeyman | Copper Beech Sch. | 36.5 | 36.5 | 36 | 36.5 | 14.5 | 160 | 27.8 | 4448 |
| PELLETIER, WINSTON | 7344 | Journeyman | Trumbull St. | 32.5 | 32.5 | 33.5 | 32.5 | 13 | 144 | 27.8 | 4003.2 |
| RIVERA, JOSE | 1901 | Journeyman | UHP Bldg 4 | 38 | 38 | 38.5 | 38 | 15.5 | 168 | 27.8 | 4670.4 |
| ROMAN, WILLIAM | 2530 | Shop | Trumbull St. | 36.5 | 36.5 | 36 | 36.5 | 14.5 | 160 | 16.2 | 2592 |
| SANTIAGO, WILLIAM | 3083 | Journeyman | Copper Beech Sch. | 23.5 | 23.5 | 24 | 23.5 | 9.5 | 104 | 27.8 | 2891.2 |
| SANTIAGO, WILLIAM | 3083 | Journeyman | Trumbull St. | 14.5 | 14.5 | 14.5 | 14.5 | 6 | 64 | 27.8 | 1779.2 |
| WHITAKER, WINSTON | 4903 | Appr 1st yr | UHP Bldg 4 | 37.5 | 37.5 | 36.5 | 37.5 | 15 | 164 | 12.6 | 2066.4 |
| Total |   |   |   |   |   |   |   |   | 2350.25 |   | 54662.6 |

**Sheet: 1188**

| Farmington Valley Acoustics LLC |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Union fringe hours - weeks ending in March 2026 (through 3/31) |   |   |   |   |   |   |   |   |   |   |   |
| One check covers Drywall and Acoustics.  R. Marshall |   |   |   |   |   |   |   |   |   |   |   |
| Employee | Last 4 | Trade | Job | 3/7 | 3/14 | 3/21 | 3/28 | 3/31 | Total Hrs | Rate | Contribution |
| ALMEIDA, ANGEL | 1606 | Appr 3rd yr | Avon Town Hall | 40 | 40 | 40 | 40 | 16 | 176 | 20.2 | 3555.2 |
| BEAULIEU, MARCEL | 6183 | Appr 1st yr | Avon Town Hall | 16.5 | 16.5 | 16 | 16.5 | 6.5 | 72 | 12.6 | 907.2 |
| CARBONE, RAFAEL | 8447 | Appr 1st yr | Avon Town Hall | 40 | 40 | 40 | 40 | 16 | 176 | 12.6 | 2217.6 |
| DE LA CRUZ, HECTOR | 0582 | Journeyman | Trumbull St. | 36.5 | 36.5 | 36 | 36.5 | 14.5 | 160 | 27.8 | 4448 |
| DUBE, OMAR | 4328 | Journeyman | Avon Town Hall | 14.5 | 14.5 | 14.5 | 14.5 | 6 | 64 | 27.8 | 1779.2 |
| LINDGREN, MARCUS | 8454 | Appr 2nd yr | Trumbull St. | 22 | 22 | 21.5 | 22 | 8.5 | 96 | 16.4 | 1574.4 |
| ROY, SCOTT | 7538 | Journeyman | Avon Town Hall | 9 | 9 | 9.5 | 9 | 3.5 | 40 | 27.8 | 1112 |
| SOUSA, STANLEY | 7032 | Journeyman | Trumbull St. | 40 | 40 | 40 | 40 | 16 | 176 | 27.8 | 4892.8 |
| THIBODEAU, LISA | 8187 | Journeyman | Avon Town Hall | 34 | 34 | 33.25 | 34 | 13.5 | 148.75 | 27.8 | 4135.25 |
| Total |   |   |   |   |   |   |   |   | 1108.75 |   | 24621.7 |

**Sheet: 1249**

| Quinnipiac Glass &amp; Glazing Corp. - Contributions by Fund |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Period: 03/01/2026 - 03/31/2026 |   |   |   |   |   |   |   |   |   |   |
| ID | SSN4 | Last | First | Cls | Hours | Health | Pension | Annuity | Training | Total |
| 212200 | 5799 | Brooks | Eric | SW | 166.5 | 1973.03 | 516.15 | 166.5 | 41.63 | 2697.31 |
| 214764 | 0245 | Clarke | Desmond | J1 | 157.5 | 1866.38 | 1472.63 | 945 | 94.5 | 4378.51 |
| 226859 | 4783 | Dube | Patrick | J1 | 152 | 1801.2 | 1421.2 | 912 | 91.2 | 4225.6 |
| 228020 | 6208 | Hadzic | Gary | A2 | 166.5 | 1973.03 | 391.28 | 241.43 | 124.88 | 2730.62 |
| 239580 | 6605 | Hayes | Mark | J1 | 168 | 1990.8 | 1570.8 | 1008 | 100.8 | 4670.4 |
| 235176 | 3434 | Kovacs | Miguel | J1 | 171.25 | 2029.31 | 1601.19 | 1027.5 | 102.75 | 4760.75 |
| 205302 | 9987 | Lindgren | Paul | J1 | 32 | 379.2 | 299.2 | 192 | 19.2 | 889.6 |
| 249657 | 3615 | Maldonado | Piotr | J1 | 166.5 | 1973.03 | 1556.78 | 999 | 99.9 | 4628.71 |
| 212593 | 0979 | O'Brien | Kevin | J1 | 148.75 | 1762.69 | 1390.81 | 892.5 | 89.25 | 4135.25 |
| 247565 | 0369 | Pelletier-Grant | Denise | J1 | 160 | 1896 | 1496 | 960 | 96 | 4448 |
| 225468 | 8431 | Perry | Joao | A1 | 184 | 2180.4 | 0 | 0 | 138 | 2318.4 |
| 243211 | 3697 | Tanguay | Lisa | A3 | 154.5 | 1830.83 | 718.43 | 455.78 | 115.88 | 3120.92 |
| 208719 | 9828 | Whyte | Adam | A2 | 168 | 1990.8 | 394.8 | 243.6 | 126 | 2755.2 |
|   |   |   |   | Totals | 1995.5 | 23646.7 | 12829.3 | 8043.31 | 1239.99 | 45759.3 |

**Sheet: 1402**

| Shade Tobacco Valley Interiors LLC  (Employer 1402) |   |   |   |   |   |
|---|---|---|---|---|---|
| March 2026 fringe report - 16 employees |   |   |   |   |   |
| Member ID | SSN Last 4 | Employee Name | Class | Hours | Contribution |
| 203918 | 2623 | Silva, Miguel | J1 | 166.5 | 4628.7 |
| 205921 | 1889 | D'Amato, Jose | A3 | 144 | 2908.8 |
| 207792 | 8556 | Gorski, Piotr | A4 | 168 | 4032 |
| 214803 | 7901 | Chapman, Daniel | SW | 32 | 518.4 |
| 215508 | 7661 | Stanley, Patrick | J1 | 168 | 4670.4 |
| 218635 | 7172 | Treat, Jorge | J1 | 168 | 4670.4 |
| 219984 | 8739 | Donovan, Kenneth | J1 | 64 | 1779.2 |
| 226887 | 0788 | Sousa, Eric | J1 | 164 | 4559.2 |
| 228916 | 2207 | Rivera, Jose | J1 | 168 | 4670.4 |
| 247135 | 5699 | Esposito, Salvatore | A4 | 152 | 3648 |
| 249021 | 7807 | Ferraro, Jorge | A2 | 152 | 2492.8 |
| 250400 | 5611 | Esposito, Hector | J1 | 64 | 1779.2 |
| 262279 | 8742 | Lombardi, John | A4 | 157.5 | 3780 |
| 263248 | 9767 | Bouchard, Vincent | J1 | 176 | 4892.8 |
| 265311 | 0452 | Alvarado, Michael | J1 | 88 | 2446.4 |
| 267168 | 4543 | Treat, Victor | J1 | 160 | 4448 |
|   |   | Report total |   | 2192 | 55924.7 |

## mailed\_reports\_scan\_2026-04-16.pdf

[Open the file](inputs/mailed_reports_scan_2026-04-16.pdf) · PDF, 1.6 MB

6 drawn or scanned pages (1,640 KB).

## member\_and\_employer\_list\_2026-04-16.xlsx

[Open the file](inputs/member_and_employer_list_2026-04-16.xlsx) · Excel workbook, 20 KB

**Sheet: Members**

| Member ID | SSN4 | Last Name | First Name | MI | Class | Class Eff. Date | Prior Class | Status | Status Date | Last Employer No. |
|---|---|---|---|---|---|---|---|---|---|---|
| 233637 | 1606 | ALMEIDA | ANGEL |   | A3 | 07/01/2025 | A2 | A |   | 1188 |
| 265696 | 7515 | ALVARADO | LISA |   | J1 | 03/01/2010 | A4 | A |   | 1205 |
| 265311 | 0452 | ALVARADO | MICHAEL |   | J1 | 09/01/2021 |   | A |   | 1402 |
| 221889 | 7108 | BAPTISTE | MARIA | C | J1 | 06/01/2013 | A4 | A |   | 1402 |
| 245003 | 6420 | BEGOVIC | EDWIN | W | J1 | 09/01/2019 |   | A |   | 1376 |
| 202964 | 8363 | BIDWELL | ANDREW |   | J1 | 03/01/2009 | A4 | I | 07/15/2025 | 1218 |
| 225501 | 6072 | BIDWELL | JOHN | M | J1 | 09/01/2011 | A4 | A |   | 1231 |
| 263248 | 9767 | BOUCHARD | VINCENT |   | J1 | 01/01/2021 | A4 | A |   | 1402 |
| 265380 | 3081 | BOUCHER | ROBERT |   | J1 | 03/01/2024 | A4 | A |   | 1042 |
| 212200 | 5799 | BROOKS | ERIC | D | SW | 03/01/2020 |   | A |   | 1249 |
| 223097 | 2851 | BROOKS | MAREK |   | J1 | 01/01/2015 | A4 | A |   | 1455 |
| 222080 | 6361 | BROOKS | PIOTR | D | A3 | 01/01/2026 | A2 | A |   | 1333 |
| 226596 | 0544 | BROOKS | SCOTT |   | J1 | 06/01/2008 | A4 | A |   | 1163 |
| 248109 | 7152 | CAMPBELL | MICHAEL |   | A3 | 07/01/2025 | A2 | A |   | 1042 |
| 232569 | 8447 | CARBONE | RAFAEL | E | A1 | 11/01/2025 |   | A |   | 1188 |
| 230900 | 4353 | CARBONE | SCOTT | L | J1 | 01/01/2023 | A4 | I | 09/30/2025 | 1042 |
| 255362 | 9387 | CARBONE | WILLIAM |   | J1 | 01/01/2009 | A4 | A |   | 1163 |
| 207547 | 4431 | CARON | BRIAN |   | J1 | 09/01/2006 | A4 | A |   | 1302 |
| 266636 | 2411 | CARON | DUC | J | J1 | 01/01/2009 |   | A |   | 1187 |
| 214421 | 2335 | CARON | RICHARD | B | A4 | 09/01/2025 | A3 | A |   | 1163 |
| 221338 | 4924 | CARON | SALVATORE |   | J1 | 03/01/2015 | A4 | A |   | 1231 |
| 255572 | 3202 | CARVALHO | DUC |   | J1 | 03/01/2007 | A4 | A |   | 1351 |
| 251505 | 7266 | CARVALHO | ERROL |   | SW | 06/01/2021 |   | A |   | 1187 |
| 251342 | 7840 | CARVALHO | RYAN |   | A2 | 06/01/2025 | A1 | A |   | 1205 |
| 247118 | 9512 | CARVALHO | WILLIAM | B | A1 | 09/01/2025 |   | A |   | 1188 |
| 213466 | 7132 | CHAPMAN | ANTONIO |   | J1 | 06/01/2007 |   | A |   | 1218 |
| 214803 | 7901 | CHAPMAN | DANIEL |   | SW | 09/01/2022 |   | A |   | 1402 |
| 202924 | 2446 | CHAPMAN | DEVON |   | J1 | 06/01/2009 |   | A |   | 1455 |
| 267458 | 6902 | CHAPMAN | ERROL | D | J1 | 09/01/2009 | A4 | A |   | 1291 |
| 247179 | 6084 | CHAPMAN | KEITH | D | J1 | 03/01/2016 | A4 | I | 06/01/2025 | 1139 |
| 254598 | 0509 | CHAPMAN | MICHAEL |   | SW | 09/01/2021 |   | R | 01/01/2023 | 1042 |
| 224937 | 1540 | CHAPMAN | NELSON | J | J1 | 01/01/2011 | A4 | A |   | 1351 |
| 214764 | 0245 | CLARKE | DESMOND | R | J1 | 06/01/2012 | A4 | A |   | 1249 |
| 201953 | 0905 | CLARKE | STEVEN |   | SW | 06/01/2017 |   | A |   | 1042 |
| 252727 | 8150 | COLEMAN | DESMOND |   | A3 | 06/01/2025 | A2 | A |   | 1318 |
| 223599 | 7302 | CORDERO | ANDRE |   | A4 | 09/01/2025 | A3 | A |   | 1187 |
| 266849 | 8186 | CORDERO | JENNIFER | T | A2 | 06/01/2025 | A1 | A |   | 1187 |
| 251655 | 3594 | CORDERO | OMAR |   | J1 | 09/01/2023 | A4 | R | 10/01/2024 | 1351 |
| 216374 | 1755 | CORDERO | VICTOR | B | J1 | 03/01/2018 |   | I | 06/01/2025 | 1163 |
| 224566 | 1769 | CYR | ANGEL |   | J1 | 09/01/2009 |   | A |   | 1139 |
| 236777 | 4630 | CYR | ERIC | L | J1 | 01/01/2009 |   | A |   | 1187 |
| 235967 | 9506 | CYR | WINSTON |   | J1 | 01/01/2015 | A4 | I | 09/01/2025 | 1066 |
| 205921 | 1889 | DAMATO | JOSE |   | A3 | 11/01/2025 | A2 | A |   | 1402 |
| 212045 | 0582 | DELACRUZ | HECTOR |   | J1 | 06/01/2006 | A4 | A |   | 1188 |
| 235016 | 1936 | DELACRUZ | JENNIFER | B | A2 | 01/01/2026 | A1 | A |   | 1163 |
| 260504 | 9829 | DELACRUZ | THOMAS |   | SW | 06/01/2017 |   | A |   | 1274 |
| 204210 | 3313 | DELGADO | RAFAEL | G | J1 | 03/01/2017 | A4 | I | 10/30/2025 | 1302 |
| 208838 | 2628 | DELGADO | THOMAS | S | A1 | 01/01/2026 |   | A |   | 1187 |
| 231917 | 3134 | DEMERS | PAUL | B | J1 | 06/01/2016 | A4 | A |   | 1333 |
| 256469 | 6166 | DIPIETRO | ANDRE |   | J1 | 03/01/2008 | A4 | A |   | 1376 |
| 226272 | 4582 | DIPIETRO | JUAN | B | J1 | 09/01/2005 |   | A |   | 1231 |
| 215471 | 4005 | DOMBROWSKI | SCOTT |   | J1 | 09/01/2010 |   | A |   | 1333 |
| 209705 | 8974 | DOMBROWSKI | STANLEY | C | J1 | 09/01/2022 | A4 | A |   | 1455 |
| 241108 | 1885 | DONOVAN | BRIAN |   | A4 | 06/01/2025 | A3 | A |   | 1042 |
| 219984 | 8739 | DONOVAN | KENNETH | B | J1 | 09/01/2022 | A4 | A |   | 1402 |
| 265861 | 5011 | DUBE | ERIC |   | J1 | 03/01/2022 | A4 | A |   | 1205 |
| 224960 | 4328 | DUBE | OMAR | D | J1 | 03/01/2024 | A4 | A |   | 1188 |
| 226859 | 4783 | DUBE | PATRICK | R | J1 | 09/01/2023 |   | A |   | 1249 |
| 212007 | 6911 | ESPOSITO | ERIC |   | J1 | 09/01/2024 | A4 | A |   | 1351 |

… (203 more rows in the original file)

**Sheet: Employers**

| Employer No. | Employer Name | City | Reports By |
|---|---|---|---|
| 1042 | Talcott Ridge Interiors, Inc. | Bloomfield | Portal |
| 1066 | Asylum Hill Painting Co. | Hartford | Mail |
| 1117 | Hockanum Drywall &amp; Plaster Co. | East Hartford | Mail |
| 1139 | Nepaug Ceiling &amp; Tile, Inc. | New Hartford | Portal |
| 1163 | Marlborough Millwork &amp; Install LLC | Marlborough | Email |
| 1187 | Farmington Valley Drywall, Inc. | Avon | Email |
| 1188 | Farmington Valley Acoustics LLC | Avon | Email |
| 1205 | Silas Deane Ceilings, Inc. | Wethersfield | Mail |
| 1218 | Salmon Brook Builders LLC | Granby | Email |
| 1231 | Pope Park Plastering | Hartford | Mail |
| 1249 | Quinnipiac Glass &amp; Glazing Corp. | Meriden | Email |
| 1274 | Northfield Wall Systems, Inc. | Windsor | Portal |
| 1291 | Hanging Hills Flooring LLC | Meriden | Mail |
| 1302 | Windsor Street Glass Co. | Hartford | Mail |
| 1318 | Coltsville Finish Carpentry | Hartford | Mail |
| 1333 | Scantic River Contractors, Inc. | South Windsor | Portal |
| 1351 | Keney Park Floor Covering | Hartford | Portal |
| 1376 | Mattabesett Painting Co. | Middletown | Mail |
| 1402 | Shade Tobacco Valley Interiors LLC | Windsor Locks | Portal |
| 1419 | Willimantic Wallboard, Inc. | Windham | Mail |
| 1455 | Pequabuck Partition Corp. | Bristol | Portal |

## portal\_export\_2026-04-16.csv

[Open the file](inputs/portal_export_2026-04-16.csv) · CSV table, 8 KB

| CONF\_NO | SUBMITTED | EMPLOYER\_NO | WORK\_MONTH | SEQ | MEMBER\_ID | SSN4 | LAST\_NAME | FIRST\_NAME | CLASS | HOURS | AMOUNT | REPORT\_HOURS | REPORT\_AMOUNT |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P88214 | 04/07/2026 09:14 | 1455 | 202603 | 1 | 223097 | 2851 | Brooks | Marek | J1 | 96.00 | 2668.80 | 1681.50 | 38799.90 |
| P88214 | 04/07/2026 09:14 | 1455 | 202603 | 2 | 209705 | 8974 | Dombrowski | Stanley | J1 | 184.00 | 5115.20 | 1681.50 | 38799.90 |
| P88214 | 04/07/2026 09:14 | 1455 | 202603 | 3 | 248713 | 1403 | Goodwin | Thomas | J1 | 120.00 | 3336.00 | 1681.50 | 38799.90 |
| P88214 | 04/07/2026 09:14 | 1455 | 202603 | 4 | 234377 | 0512 | Jablonski | Desmond | A3 | 157.50 | 3181.50 | 1681.50 | 38799.90 |
| P88214 | 04/07/2026 09:14 | 1455 | 202603 | 5 | 268775 | 2596 | Levesque | Jamal | J1 | 120.00 | 3336.00 | 1681.50 | 38799.90 |
| P88214 | 04/07/2026 09:14 | 1455 | 202603 | 6 | 265542 | 9175 | Perry | Anthony | J1 | 88.00 | 2446.40 | 1681.50 | 38799.90 |
| P88214 | 04/07/2026 09:14 | 1455 | 202603 | 7 | 245206 | 5870 | Perry | Kenneth | A3 | 144.00 | 2908.80 | 1681.50 | 38799.90 |
| P88214 | 04/07/2026 09:14 | 1455 | 202603 | 8 | 208429 | 8100 | Santoro | Michael | SW | 152.00 | 2462.40 | 1681.50 | 38799.90 |
| P88214 | 04/07/2026 09:14 | 1455 | 202603 | 9 | 228332 | 9449 | Sullivan | Errol | A2 | 160.00 | 2624.00 | 1681.50 | 38799.90 |
| P88214 | 04/07/2026 09:14 | 1455 | 202603 | 10 | 249037 | 6981 | Treat | Jamal | A1 | 136.00 | 1713.60 | 1681.50 | 38799.90 |
| P88214 | 04/07/2026 09:14 | 1455 | 202603 | 11 | 203627 | 6140 | Treat | Stanley | J1 | 152.00 | 4225.60 | 1681.50 | 38799.90 |
| P88214 | 04/07/2026 09:14 | 1455 | 202603 | 12 | 248939 | 4744 | Wojcik | Minh | J1 | 172.00 | 4781.60 | 1681.50 | 38799.90 |
| P88242 | 04/09/2026 16:02 | 1042 | 202603 | 1 | 265380 | 3081 | Boucher | Robert | J1 | 157.50 | 4378.50 | 2634.50 | 64023.45 |
| P88242 | 04/09/2026 16:02 | 1042 | 202603 | 2 | 248109 | 7152 | Campbell | Michael | A3 | 160.00 | 3232.00 | 2634.50 | 64023.45 |
| P88242 | 04/09/2026 16:02 | 1042 | 202603 | 3 | 201953 | 0905 | Clarke | Steven | SW | 96.00 | 1555.20 | 2634.50 | 64023.45 |
| P88242 | 04/09/2026 16:02 | 1042 | 202603 | 4 | 241108 | 1885 | Donovan | Brian | A4 | 40.00 | 960.00 | 2634.50 | 64023.45 |
| P88242 | 04/09/2026 16:02 | 1042 | 202603 | 5 | 235557 | 2860 | Esposito | Jason | A4 | 154.50 | 3708.00 | 2634.50 | 64023.45 |
| P88242 | 04/09/2026 16:02 | 1042 | 202603 | 6 | 256980 | 5421 | Foster | Devon | J1 | 168.00 | 4670.40 | 2634.50 | 64023.45 |
| P88242 | 04/09/2026 16:02 | 1042 | 202603 | 7 | 249460 | 3016 | Hayes | Tomasz | J1 | 171.25 | 4760.75 | 2634.50 | 64023.45 |
| P88242 | 04/09/2026 16:02 | 1042 | 202603 | 8 | 249423 | 4913 | Lavoie | Joao | SW | 160.00 | 2592.00 | 2634.50 | 64023.45 |
| P88242 | 04/09/2026 16:02 | 1042 | 202603 | 9 | 229382 | 6317 | Lombardi | William | J1 | 168.00 | 4670.40 | 2634.50 | 64023.45 |
| P88242 | 04/09/2026 16:02 | 1042 | 202603 | 10 | 242205 | 8134 | Michaud | Timothy | J1 | 144.00 | 4003.20 | 2634.50 | 64023.45 |
| P88242 | 04/09/2026 16:02 | 1042 | 202603 | 11 | 214070 | 7279 | Olmsted | Juan | J1 | 88.00 | 2446.40 | 2634.50 | 64023.45 |
| P88242 | 04/09/2026 16:02 | 1042 | 202603 | 12 | 250644 | 3424 | Ortiz | Tomasz | J1 | 168.00 | 4670.40 | 2634.50 | 64023.45 |
| P88242 | 04/09/2026 16:02 | 1042 | 202603 | 13 | 232674 | 5631 | Pelletier | Hector | A2 | 148.75 | 2439.50 | 2634.50 | 64023.45 |
| P88242 | 04/09/2026 16:02 | 1042 | 202603 | 14 | 265542 | 9175 | Perry | Anthony | J1 | 72.00 | 2001.60 | 2634.50 | 64023.45 |
| P88242 | 04/09/2026 16:02 | 1042 | 202603 | 15 | 262204 | 0513 | Pham | Gary | J1 | 154.50 | 4295.10 | 2634.50 | 64023.45 |
| P88242 | 04/09/2026 16:02 | 1042 | 202603 | 16 | 207821 | 0432 | Rivera | Timothy | A4 | 176.00 | 4224.00 | 2634.50 | 64023.45 |
| P88242 | 04/09/2026 16:02 | 1042 | 202603 | 17 | 259289 | 8702 | Stevens | Duc | F1 | 80.00 | 2304.00 | 2634.50 | 64023.45 |
| P88242 | 04/09/2026 16:02 | 1042 | 202603 | 18 | 259289 | 8702 | Stevens | Duc | J1 | 96.00 | 2668.80 | 2634.50 | 64023.45 |
| P88242 | 04/09/2026 16:02 | 1042 | 202603 | 19 | 260429 | 5900 | Theriault | Steven | A3 | 168.00 | 3393.60 | 2634.50 | 64023.45 |
| P88242 | 04/09/2026 16:02 | 1042 | 202603 | 20 | 230937 | 3913 | Zielinski | Luis | A2 | 64.00 | 1049.60 | 2634.50 | 64023.45 |
| P88256 | 04/10/2026 11:37 | 1402 | 202603 | 1 | 265311 | 0452 | Alvarado | Michael | J1 | 88.00 | 2446.40 | 2192.00 | 55924.70 |
| P88256 | 04/10/2026 11:37 | 1402 | 202603 | 2 | 263248 | 9767 | Bouchard | Vincent | J1 | 176.00 | 4892.80 | 2192.00 | 55924.70 |
| P88256 | 04/10/2026 11:37 | 1402 | 202603 | 3 | 214803 | 7901 | Chapman | Daniel | SW | 32.00 | 518.40 | 2192.00 | 55924.70 |
| P88256 | 04/10/2026 11:37 | 1402 | 202603 | 4 | 205921 | 1889 | D'Amato | Jose | A3 | 144.00 | 2908.80 | 2192.00 | 55924.70 |
| P88256 | 04/10/2026 11:37 | 1402 | 202603 | 5 | 219984 | 8739 | Donovan | Kenneth | J1 | 64.00 | 1779.20 | 2192.00 | 55924.70 |
| P88256 | 04/10/2026 11:37 | 1402 | 202603 | 6 | 250400 | 5611 | Esposito | Hector | J1 | 64.00 | 1779.20 | 2192.00 | 55924.70 |
| P88256 | 04/10/2026 11:37 | 1402 | 202603 | 7 | 247135 | 5699 | Esposito | Salvatore | A4 | 152.00 | 3648.00 | 2192.00 | 55924.70 |
| P88256 | 04/10/2026 11:37 | 1402 | 202603 | 8 | 249021 | 7807 | Ferraro | Jorge | A2 | 152.00 | 2492.80 | 2192.00 | 55924.70 |
| P88256 | 04/10/2026 11:37 | 1402 | 202603 | 9 | 207792 | 8556 | Gorski | Piotr | A4 | 168.00 | 4032.00 | 2192.00 | 55924.70 |
| P88256 | 04/10/2026 11:37 | 1402 | 202603 | 10 | 262279 | 8742 | Lombardi | John | A4 | 157.50 | 3780.00 | 2192.00 | 55924.70 |
| P88256 | 04/10/2026 11:37 | 1402 | 202603 | 11 | 228916 | 2207 | Rivera | Jose | J1 | 168.00 | 4670.40 | 2192.00 | 55924.70 |
| P88256 | 04/10/2026 11:37 | 1402 | 202603 | 12 | 203918 | 2623 | Silva | Miguel | J1 | 166.50 | 4628.70 | 2192.00 | 55924.70 |
| P88256 | 04/10/2026 11:37 | 1402 | 202603 | 13 | 226887 | 0788 | Sousa | Eric | J1 | 164.00 | 4559.20 | 2192.00 | 55924.70 |
| P88256 | 04/10/2026 11:37 | 1402 | 202603 | 14 | 215508 | 7661 | Stanley | Patrick | J1 | 168.00 | 4670.40 | 2192.00 | 55924.70 |
| P88256 | 04/10/2026 11:37 | 1402 | 202603 | 15 | 218635 | 7172 | Treat | Jorge | J1 | 168.00 | 4670.40 | 2192.00 | 55924.70 |
| P88256 | 04/10/2026 11:37 | 1402 | 202603 | 16 | 267168 | 4543 | Treat | Victor | J1 | 160.00 | 4448.00 | 2192.00 | 55924.70 |
| P88288 | 04/13/2026 14:20 | 1274 | 202603 | 1 | 260504 | 9829 | De La Cruz | Thomas | SW | 163.50 | 2648.70 | 2852.00 | 70550.40 |
| P88288 | 04/13/2026 14:20 | 1274 | 202603 | 2 | 241397 | 1911 | Gordon | Marco | J1 | 96.00 | 2668.80 | 2852.00 | 70550.40 |
| P88288 | 04/13/2026 14:20 | 1274 | 202603 | 3 | 266547 | 5486 | Guzman | Rafael | A3 | 144.00 | 2908.80 | 2852.00 | 70550.40 |
| P88288 | 04/13/2026 14:20 | 1274 | 202603 | 4 | 234552 | 0525 | Hayes | Denise | J1 | 64.00 | 1779.20 | 2852.00 | 70550.40 |
| P88288 | 04/13/2026 14:20 | 1274 | 202603 | 5 | 231877 | 2913 | Hernandez | Crystal | J1 | 160.00 | 4448.00 | 2852.00 | 70550.40 |
| P88288 | 04/13/2026 14:20 | 1274 | 202603 | 6 | 234779 | 8441 | Jenkins | William | J1 | 64.00 | 1779.20 | 2852.00 | 70550.40 |
| P88288 | 04/13/2026 14:20 | 1274 | 202603 | 7 | 252124 | 7830 | Kellogg | James | J1 | 40.00 | 1112.00 | 2852.00 | 70550.40 |
| P88288 | 04/13/2026 14:20 | 1274 | 202603 | 8 | 232603 | 7186 | Larsen | Kevin | J1 | 166.50 | 4628.70 | 2852.00 | 70550.40 |
| P88288 | 04/13/2026 14:20 | 1274 | 202603 | 9 | 261741 | 6080 | Larsen | Tyrone | J1 | 184.00 | 5115.20 | 2852.00 | 70550.40 |
| P88288 | 04/13/2026 14:20 | 1274 | 202603 | 10 | 265478 | 1669 | McCarthy | Juan | J1 | 32.00 | 889.60 | 2852.00 | 70550.40 |
| P88288 | 04/13/2026 14:20 | 1274 | 202603 | 11 | 218711 | 2597 | O'Brien | Jamal | J1 | 148.75 | 4135.25 | 2852.00 | 70550.40 |

… (26 more rows in the original file)
