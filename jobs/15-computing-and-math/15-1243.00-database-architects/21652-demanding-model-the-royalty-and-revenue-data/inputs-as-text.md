# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CB-DM-02A\_Model\_Dictionary\_Template.xlsx

[Open the file](inputs/CB-DM-02A_Model_Dictionary_Template.xlsx) · Excel workbook, 12 KB

**Sheet: Cover**

| Calaveras Bend Mineral Management, LLC |   |   |   |
|---|---|---|---|
| Model Dictionary |   |   |   |
| Form CB-DM-02A rev 4. Use with CB-DM-02. |   |   |   |
| Subject area |   |   |   |
| Model version |   |   |   |
| Prepared by |   |   |   |
| Date |   |   |   |
| Sponsor |   |   |   |
| Sample used (files, as-of date) |   |   |   |
| Number of entities |   |   |   |
| Number of elements |   |   |   |
| Number of exceptions requested |   |   |   |
| Uses covered |   |   |   |
| Review |   |   |   |
| Department | Reviewer | Accepted (Y/N) | Date |
| Revenue Accounting | Carmen Dixon |   |   |
| Division Orders | Betty Kelley |   |   |
| Land | Linh Hernandez |   |   |
| Engineering and Valuation | Emeka Kaplan |   |   |
| Tax and Trust Reporting | Patrick Jensen |   |   |
| Systems | Ngozi Rios |   |   |

**Sheet: Entities**

| Entity | One row is... | Definition | Primary key | Natural key | Natural key tested (rows / duplicates) | History kept (how) | Data owner | Classification | Notes |
|---|---|---|---|---|---|---|---|---|---|
| VEHICLE (example) | One row is one company truck, from purchase to sale. | A motor vehicle titled to the company. | VEHICLE\_ID | VIN\_NO | 14 / 0 | None | Office manager | Internal | Delete example rows before review |

**Sheet: Elements**

| Entity | Element | Definition | Domain class | Type | Required (Y/N) | Key (PK / NK / FK to) | Code set | Classification | Uses | Source file.column | Restrictions on use |
|---|---|---|---|---|---|---|---|---|---|---|---|
| VEHICLE (example) | ODOMETER\_QTY | Whole miles shown on the vehicle's odometer at its last service. | (none) | INTEGER | N |   |   | Internal | V03 | fleet.xlsx.ODO | Do not add across vehicles. |

**Sheet: Relationships**

| Parent entity | Child entity | Parent to child (verb phrase) | Child to parent (verb phrase) | Parents per child (min, max) | Children per parent (min, max) | Foreign key | Tested against sample (count supporting / breaking) | Notes |
|---|---|---|---|---|---|---|---|---|
| VEHICLE (example) | SERVICE\_VISIT | is serviced at | is for | 1, 1 | 0, many | VEHICLE\_ID | 52 / 0 |   |

**Sheet: Code\_Sets**

| Code set | Issued by | Code as issued | Our code | Meaning |
|---|---|---|---|---|
| FUEL\_CD (example) | Calaveras Bend | D | D | Diesel |

**Sheet: Source\_Map**

| Source file | Sheet | Column | Entity | Element | Rule or conversion | Not carried (reason) |
|---|---|---|---|---|---|---|
| fleet.xlsx (example) | Sheet1 | ODO | VEHICLE | ODOMETER\_QTY | Round to whole miles |   |

**Sheet: Walkthrough**

| Use | Question | Entities used | Elements used | Calculation | Answer from the sample | Checked against |
|---|---|---|---|---|---|---|
| V03 (example) | Which trucks are past 100,000 miles? | VEHICLE | ODOMETER\_QTY | Rows where ODOMETER\_QTY &gt; 100000 | 3 trucks: 04, 09, 11 | Office manager's list, 3/1 |

**Sheet: Exceptions\_Issues**

| No. | Type (Exception / Issue) | Rule or file | What is asked for, or what was found | Why | What else was considered | If refused, or if not fixed | Owner | Decision |
|---|---|---|---|---|---|---|---|---|
| 1 (example) | Exception | CB-DM-02, 4.3 | INTEGER for odometer, no domain class | No class for whole miles | MONEY | Miles carried with cents | N. Rios |   |

## CB-DM-02\_Data\_Modeling\_Standard\_rev4.docx

[Open the file](inputs/CB-DM-02_Data_Modeling_Standard_rev4.docx) · Word document, 40 KB

**Calaveras Bend Mineral Management, LLC**

**Data Modeling Standard**

| **Document** | **Revision** | **Effective**     | **Owner**           | **Form**                             |
|--------------|--------------|-------------------|---------------------|--------------------------------------|
| CB-DM-02     | 4            | February 12, 2024 | Ngozi Rios, Systems | CB-DM-02A, Model Dictionary Template |

#### 1 Purpose

A data model at Calaveras Bend says what we keep data about, what each piece of data means, how the pieces connect and what each is used for. People outside Systems sign it, and the database is built from it. This standard applies to every new subject area and to any change that adds or removes an entity.

#### 2 The model package

2.1 Dictionary: form CB-DM-02A, all tabs completed. Do not rename tabs or columns. Columns may be added to the right.

2.2 Diagram: one sheet, PDF. See section 7.

2.3 Cover memo to the sponsor, two pages at most, covering the decisions the signers have to make.

2.4 The model is logical. Table spaces, indexes, partitions and screens are settled during build and do not belong in the package.

#### 3 Entities

3.1 An entity is named with a singular noun in UPPER_SNAKE case, 30 characters or fewer.

3.2 Every entity carries a statement beginning "One row is..." that a person in the department concerned would agree with.

3.3 Every entity has a one-column surrogate key (class ID) and a natural key. The natural key is the set of elements that makes a row unique in the business. Test it against the sample and record the result.

3.4 A subject area has no more than 20 entities. Associative entities count. A subject area that needs more is usually two subject areas.

3.5 Plain code lists (code, meaning, and the party that issues the code) go on the Code_Sets tab. They are not entities and do not count toward 3.4.

#### 4 Elements

4.1 An element is named in UPPER_SNAKE case, 30 characters or fewer, and ends in a class word from Appendix A. One name means one thing across the model, and one thing has one name.

4.2 A definition is one or two sentences. It says what the element is, gives the unit where there is one, and can be understood without the element name or the legacy system. "The owner number of the owner" is not a definition. Where two elements are likely to be confused, each definition says how it differs from the other.

4.3 Each element takes its type from a domain class in Appendix B.

4.4 An element that can be calculated from other elements in the model is not carried. Give the calculation on the Walkthrough tab.

4.5 Each element is traced to at least one numbered use, or marked KEY if it is there only to identify or connect. An element with no use is left out.

4.6 Every column in every source file appears on the Source_Map tab, with the element it feeds or the reason it is not carried.

4.7 If an element must not be added up, averaged or compared across some set of rows, say so in Restrictions on Use.

#### 5 Relationships and history

5.1 Relationships are read in both directions, with minimum and maximum at each end.

5.2 Many-to-many relationships are resolved.

5.3 A relationship is stated as the data behaves, and is tested against the sample. Record the count of rows that support or break it.

5.4 Where history matters, the entity carries one pair of elements, EFF_FROM_DT and EFF_TO_DT (or the month equivalents). An entity does not carry a second pair of dates of any kind for history.

5.5 Rows are closed and not deleted.

#### 6 Restricted data

6.1 Tax identification numbers and bank account numbers are Restricted. A Restricted element is held in its own entity, so that access to it can be granted separately, and is never a natural key of, or copied into, any other entity.

6.2 Names and addresses of individuals are Confidential. Everything else in the royalty and revenue area is Internal unless the owner of the data says otherwise.

#### 7 Diagram

7.1 Crow's foot (Information Engineering) notation, with optional or mandatory shown at both ends of every line and a verb phrase on every line.

7.2 One 11 x 17 inch landscape sheet. No type smaller than 7 point at that size.

7.3 Each entity shows its name, primary key, natural key and foreign keys. Other elements may be left to the dictionary.

7.4 Lines do not run through boxes or text. Related entities sit together. The sheet carries a title, date, version and legend.

#### 8 Walkthrough

8.1 Every numbered use is answered from the sample before review, using only what the model carries. The Walkthrough tab shows the entities and elements used, the calculation, and the answer. Long answers go on extra tabs named W_U01, W_U02 and so on.

8.2 If a use can be answered only by going back to the source files for something the model left out, the model is not finished.

#### 9 Exceptions

9.1 Any rule here may be set aside for good reason. Enter a request on the Exceptions_Issues tab giving the rule, what is asked for, why, what else was considered, and what happens if it is refused. Systems approves or refuses at review.

9.2 A departure that is not requested is a failed review. So is a model that follows a rule and cannot answer a numbered use.

#### Appendix A Class words

| **Class word** | **Use for**                                            |
|----------------|--------------------------------------------------------|
| ID             | Surrogate key or reference to one                      |
| NO             | Number or identifier assigned by us or by someone else |
| NM             | Name                                                   |
| CD             | Code from a code set                                   |
| DT             | Calendar date                                          |
| TS             | Date and time                                          |
| MO             | Calendar month, YYYY-MM                                |
| AMT            | Money                                                  |
| PRC            | Price per unit                                         |
| VOL            | Volume                                                 |
| AC             | Acres                                                  |
| FRC            | Fraction, share or decimal interest                    |
| FCT            | Conversion factor                                      |
| QTY            | Count                                                  |
| FL             | Y/N flag                                               |
| TX             | Free text                                              |

#### Appendix B Domain classes

| **Domain class** | **Type**      | **Notes**                                      |
|------------------|---------------|------------------------------------------------|
| KEY              | INTEGER       | Surrogate keys                                 |
| EXT_NUMBER       | VARCHAR(20)   | Identifiers as issued, including leading zeros |
| NAME             | VARCHAR(80)   |                                                |
| CODE             | VARCHAR(10)   | Must appear on Code_Sets                       |
| DATE             | DATE          |                                                |
| TIMESTAMP        | DATETIME2(0)  | Central time                                   |
| MONTH            | CHAR(7)       | YYYY-MM                                        |
| MONEY            | DECIMAL(13,2) |                                                |
| PRICE            | DECIMAL(11,4) |                                                |
| VOLUME           | DECIMAL(13,2) | Unit of measure in its own element             |
| ACREAGE          | DECIMAL(10,2) |                                                |
| FRACTION         | DECIMAL(9,6)  | All shares, interests and factors              |
| FLAG             | CHAR(1)       | Y or N                                         |
| TEXT             | VARCHAR(250)  |                                                |

#### Revision history

| **Rev** | **Date**   | **Change**                                         |
|---------|------------|----------------------------------------------------|
| 2       | 08/2019    | Domain classes added                               |
| 3       | 05/2022    | Restricted data moved to its own entity (6.1)      |
| 4       | 02/12/2024 | Entity limit set at 20; walkthrough made mandatory |

## CB-REQ-014\_Required\_Uses.pdf

[Open the file](inputs/CB-REQ-014_Required_Uses.pdf) · PDF, 3 KB

```
Calaveras Bend Mineral Management, LLC
Required uses: royalty and revenue subject area
CB-REQ-014, issue 1. April 10, 2026. Collected by A. Scott, agreed by the department leads.
The new model has to answer each of these. The last column sets what to run for the walkthrough required by CB-DM-02,
section 8.
Use
Asked by
Question
Walkthrough on the sample
U01
C. Dixon
Monthly
Cash received, by client, for any range of check dates.
Must tie to the check register to the cent.
Checks dated October 1 to December
31, 2025
U02
E. Kaplan
Monthly
Oil and condensate sold, full 8/8ths volume in barrels, by
property and production month, with all corrections
received to date.
Production July to December 2025,
every property
U03
E. Kaplan
Quarterly
Natural gas liquids sold, full 8/8ths volume in barrels, by
payor, with all corrections received to date.
Production October to December
2025
U04
P. Jensen
Yearly
Royalties we should expect in box 2 of each Form
1099-MISC, by payor and recipient tax ID.
Tax year 2025
U05
B. Kelley
On request
The decimal we had on record on any past date, for any
production month, next to what we have on record today.
List each owner and property where the two differ.
Production month August 2025: our
record on October 20, 2025 against
March 31, 2026
U06
B. Kelley, L.
Hernandez
Quarterly
For each owner and property, is the owner being paid on
the decimal they are entitled to for the production month?
Where not: what is it worth to date, which way does it run,
and whose record has to change?
All production months in the sample,
checks through March 2026. Amounts
as owner gross, before tax and
deductions
U07
L. Hernandez
On request
Net mineral acres by client and county, leased and open,
on any date.
March 31, 2026
U08
E. Kaplan
Quarterly
Number of wells that have come on production and have
not been plugged, by operator of record, on any date.
August 31, 2025 and March 31, 2026
Not in this subject area: lease bonus and rental payments, joint interest billing, ad valorem tax, investment accounts. They
may be modeled later.
```

## Interview\_Notes\_2026-04.docx

[Open the file](inputs/Interview_Notes_2026-04.docx) · Word document, 39 KB

**Interview notes: royalty and revenue subject area**

Taken by Arjun Scott, April 1 to 8, 2026. Read back to each person before filing. These are what people said, in the order they said it.

#### Carmen Dixon, Revenue Accounting. April 1

Carmen's group of three books every check that comes in, about 1,100 a month across all clients. Payors send the stub detail as a file. The sample came from those files with nothing taken out.

"A check belongs to one owner and one payor. Each line on it is one property, one month, one product." She looks checks up by check number.

Her biggest complaint is corrections. A payor will pay October, then in February send October again with a minus sign and a third time with the right figures. Others just send the difference. "I want the database to replace the old line with the right one so October shows one number. Clients do not want to see three."

She needs to tie to the bank to the penny. A check was voided and reissued last fall and it took her two days to find why the quarter was off.

Clients get a statement on the 20th of the month after each quarter closes. The third-quarter statements went out October 20.

Asked what "the decimal" is: "The one on the stub. That is what we got paid on."

#### Betty Kelley, Division Orders. April 1

Betty keeps the interest deck: who owns what share of which property, and from when. There are about 6,400 entries in the full system. When a deed or title opinion arrives she updates the deck, then writes to the payor.

"The decimal is what is in my deck. The stub is what the payor thinks." Division orders are a third version. The payor sends one, the owner signs it and it says what the payor is going to use. Most come through this office. A few owners sign their own and forget to tell us.

The old system holds one current value. A change log was switched on in January 2025 after an argument with a client about what a statement had said. She reads the log by eye when someone asks. "I get asked what we had on a given day about twice a month. It takes an afternoon."

On her list now: the Cibolo Valley Children's Foundation. "Their Cibolo Unit checks have run about eleven percent under my deck since last summer. I have a claim letter to Ranchero Eagle drafted and it goes in the April 30 batch."

The Haverty deed came in November and covered production from June. Saltgrass has moved the family over. The Kothmann title correction is done in the deck and is with the payor.

She would like one screen with one decimal per owner and property.

#### Linh Hernandez, Land. April 2

Linh keeps leases, tracts, units and ownership. Land works in acres. "Everyone's decimal starts on my side. If the land is right you can get to the number from there." Nobody routinely compares the two sides. She did it by hand for one audit in 2022.

Tracts can be split between units and a unit can be amended after it is formed. When a lease runs out and the same family signs a new one, the old rows stay.

"A well sits in a unit. A unit is a property. The property is its Railroad Commission number. If you want a key everybody in Texas knows, use that." She gets asked for net mineral acres by family and county a few times a year, usually for estate planning.

She sends Betty a note when a document changes a share. She does not always hear back.

#### Emeka Kaplan, Engineering and Valuation. April 2

Emeka forecasts production and values the interests. He does not need the owner's slice. "I want the whole well stream, every barrel, the full eight-eighths. It is right there on the stubs, so add it up."

He wants a property to have an unbroken history. When the Tres Hermanas properties sold to Nopalito last year he had to glue two halves together because everything about them was renumbered.

The company that runs the well and the company that writes the check are usually the same. Ecleto Creek oil is the one in the sample where they are not.

NGL is a nuisance because companies report it differently. He works in barrels.

#### Patrick Jensen, Tax and Trust Reporting. April 6

Patrick gets the 1099s in late January and February and checks them against our books before the clients' preparers see them. "I think of an owner as a tax ID. If you are building this fresh I would make that the owner number and be done with it."

He needs to see what each payor should have reported for the year, payor by payor. Last year he found two that were wrong and it took until April to fix them.

One of the Haverty sons had tax withheld from his Saltgrass checks because the payor had no W-9. He wants to be able to see that.

Tax IDs are visible to everyone in the old system. He wants that to stop.

#### Ngozi Rios, Systems. April 8

The old system is an Access database from 2009. The new one will be on SQL Server. Build starts in May from whatever is signed.

The sample is everything we hold on 17 of about 1,300 properties: checks dated January 2025 through March 2026 and the land, deck and cross-reference records as they stood on March 31, 2026. Tax IDs were swapped for tokens. The same tax ID always gets the same token. INT_TYPE RI is royalty interest and OR is overriding royalty. In the deck and the land files, a blank end date means still in effect.

Payor_xref is Betty's own workbook, combined with what she downloads from the payors' owner portals each month.

She will review against the standard. "I do not mind exceptions. I mind finding them myself."

## RE\_Owners\_004419\_and\_011873.eml

[Open the file](inputs/RE_Owners_004419_and_011873.eml) · email, 2 KB

```
From: Emily Phillips <ephillips@rancheroeagle.com>
To: Betty Kelley <bkelley@calaverasbend.com>
Cc: Linh Hernandez <lhernandez@calaverasbend.com>
Date: Wed, 18 Mar 2026 10:22:41 -0500
Subject: RE: Owners 004419 and 011873

Betty,

On your two:

004419, Kothmann Children's Trust. Your January 26 package was received and covers 1187-01. It is with our title group and I do not have a date. Until they release it we pay on the signed division order. If they agree, any difference is paid in one adjustment.

011873, Pruski Royalty Partners. The override is set up on 1203-01 from October 2025 production. We mailed the division order December 9 to 4471 FM 81 and have not had it back, so the account is in suspense. Once it is signed and returned the balance is released with the next check.

Emily Phillips
Owner Relations
Ranchero Eagle Operating, LLC

-----Original Message-----
From: Betty Kelley
Sent: Wednesday, March 11, 2026 3:47 PM
To: Emily Phillips
Cc: Linh Hernandez
Subject: Owners 004419 and 011873

Emily,

Can you tell me where these stand?

1. Kothmann Children's Trust, your 004419. I sent the title package January 26.
2. Pruski Royalty Partners, your 011873. They bought a 1% override effective October 1 and have not seen a check from you.

Thanks,
Betty

-----Original Message-----
From: Betty Kelley
Sent: Monday, January 26, 2026 9:05 AM
To: Owner Relations, Ranchero Eagle
Subject: Title correction, Kothmann Unit, owner 004419

Enclosed is supplemental title opinion no. 2 dated December 18, 2025. It finds that the Kothmann Children's Trust holds 1/4 of the minerals in tract T-101 and not the 3/16 carried since 2016. The correction runs from the date of the Trust's deed in 2016. The other owners in the tract are unchanged.

Please correct your pay deck for Kothmann Ut, 1187-01, and pay the difference.

Betty Kelley
Division Orders
Calaveras Bend Mineral Management, LLC
```

## check\_register.csv

[Open the file](inputs/check_register.csv) · CSV table, 28 KB

| PAYOR\_CD | CHECK\_NO | CHECK\_DT | PAY\_METHOD | PAYOR\_OWNER\_NO | CHECK\_AMT | STATUS | VOID\_DT | REISSUE\_OF | DEPOSIT\_REF |
|---|---|---|---|---|---|---|---|---|---|
| GB | 600415 | 2025-01-20 | CHK | 71150 | 3704.12 | CLEARED |   |   | DEP250120-1 |
| GB | 600416 | 2025-01-20 | CHK | 71151 | 7408.22 | CLEARED |   |   | DEP250120-2 |
| GB | 600418 | 2025-01-20 | CHK | 71152 | 14816.45 | CLEARED |   |   | DEP250120-3 |
| RE | 401183 | 2025-01-24 | ACH | 004417 | 7361.17 | CLEARED |   |   | DEP250124-4 |
| RE | 401184 | 2025-01-24 | ACH | 004418 | 22083.58 | CLEARED |   |   | DEP250124-5 |
| RE | 401185 | 2025-01-24 | ACH | 004419 | 11041.80 | CLEARED |   |   | DEP250124-6 |
| RE | 401186 | 2025-01-24 | ACH | 003902 | 36943.51 | CLEARED |   |   | DEP250124-7 |
| RE | 401188 | 2025-01-24 | ACH | 007711 | 11619.25 | CLEARED |   |   | DEP250124-1 |
| RE | 401189 | 2025-01-24 | ACH | 005120 | 12984.36 | CLEARED |   |   | DEP250124-2 |
| RE | 401190 | 2025-01-24 | ACH | 008206 | 5809.63 | CLEARED |   |   | DEP250124-3 |
| SG | 88211 | 2025-01-24 | CHK | HAVE001 | 39743.00 | CLEARED |   |   | DEP250124-4 |
| SG | 88212 | 2025-01-24 | CHK | CIBO002 | 3199.25 | CLEARED |   |   | DEP250124-5 |
| SG | 88213 | 2025-01-24 | CHK | LIND011 | 19472.48 | CLEARED |   |   | DEP250124-6 |
| SG | 88215 | 2025-01-24 | CHK | LIND012 | 19472.48 | CLEARED |   |   | DEP250124-7 |
| SG | 88218 | 2025-01-24 | CHK | TARP003 | 2833.33 | CLEARED |   |   | DEP250124-1 |
| NP | 401198 | 2025-01-27 | ACH | 2000011206 | 9317.03 | CLEARED |   |   | DEP250127-2 |
| NP | 401199 | 2025-01-27 | ACH | 2000011207 | 5984.67 | CLEARED |   |   | DEP250127-3 |
| NP | 401200 | 2025-01-27 | ACH | 2000011208 | 5984.67 | CLEARED |   |   | DEP250127-4 |
| TH | 15008 | 2025-01-28 | CHK | 10231 | 250.41 | CLEARED |   |   | DEP250128-5 |
| TH | 15009 | 2025-01-28 | CHK | 10233 | 500.86 | CLEARED |   |   | DEP250128-6 |
| TH | 15010 | 2025-01-28 | CHK | 10301 | 3698.30 | CLEARED |   |   | DEP250128-7 |
| TH | 15013 | 2025-01-28 | CHK | 10302 | 3698.30 | CLEARED |   |   | DEP250128-1 |
| TH | 15015 | 2025-01-28 | CHK | 10234 | 5026.24 | CLEARED |   |   | DEP250128-2 |
| TH | 15016 | 2025-01-28 | CHK | 10240 | 1001.72 | CLEARED |   |   | DEP250128-3 |
| TH | 15017 | 2025-01-28 | CHK | 10266 | 1675.42 | CLEARED |   |   | DEP250128-4 |
| FF | 22952 | 2025-01-30 | CHK | 10233 | 33447.41 | CLEARED |   |   | DEP250130-5 |
| FF | 22953 | 2025-01-30 | CHK | 10234 | 4386.86 | CLEARED |   |   | DEP250130-6 |
| FF | 22955 | 2025-01-30 | CHK | 10235 | 10990.92 | CLEARED |   |   | DEP250130-7 |
| FF | 22956 | 2025-01-30 | CHK | 09118 | 13806.52 | CLEARED |   |   | DEP250130-1 |
| GB | 600420 | 2025-02-20 | CHK | 71150 | 3665.20 | CLEARED |   |   | DEP250220-2 |
| GB | 600421 | 2025-02-20 | CHK | 71151 | 7330.39 | CLEARED |   |   | DEP250220-3 |
| GB | 600424 | 2025-02-20 | CHK | 71152 | 14660.79 | CLEARED |   |   | DEP250220-4 |
| SG | 88219 | 2025-02-25 | CHK | HAVE001 | 44113.93 | CLEARED |   |   | DEP250225-5 |
| SG | 88222 | 2025-02-25 | CHK | CIBO002 | 3517.40 | CLEARED |   |   | DEP250225-6 |
| SG | 88223 | 2025-02-25 | CHK | LIND011 | 21803.20 | CLEARED |   |   | DEP250225-7 |
| SG | 88225 | 2025-02-25 | CHK | LIND012 | 21803.20 | CLEARED |   |   | DEP250225-1 |
| SG | 88227 | 2025-02-25 | CHK | TARP003 | 3172.46 | CLEARED |   |   | DEP250225-2 |
| RE | 401191 | 2025-02-26 | ACH | 004417 | 8306.80 | CLEARED |   |   | DEP250226-3 |
| RE | 401192 | 2025-02-26 | ACH | 004418 | 24920.40 | CLEARED |   |   | DEP250226-4 |
| RE | 401193 | 2025-02-26 | ACH | 004419 | 12460.20 | CLEARED |   |   | DEP250226-5 |
| RE | 401194 | 2025-02-26 | ACH | 003902 | 41120.14 | CLEARED |   |   | DEP250226-6 |
| RE | 401195 | 2025-02-26 | ACH | 007711 | 12014.41 | CLEARED |   |   | DEP250226-7 |
| RE | 401196 | 2025-02-26 | ACH | 005120 | 13831.25 | CLEARED |   |   | DEP250226-1 |
| RE | 401197 | 2025-02-26 | ACH | 008206 | 6007.19 | CLEARED |   |   | DEP250226-2 |
| NP | 401201 | 2025-02-27 | ACH | 2000011206 | 13306.00 | CLEARED |   |   | DEP250227-3 |
| NP | 401202 | 2025-02-27 | ACH | 2000011207 | 8546.92 | CLEARED |   |   | DEP250227-4 |
| NP | 401203 | 2025-02-27 | ACH | 2000011208 | 8546.92 | CLEARED |   |   | DEP250227-5 |
| FF | 22959 | 2025-02-28 | CHK | 10233 | 35823.63 | CLEARED |   |   | DEP250228-6 |
| FF | 22960 | 2025-02-28 | CHK | 10234 | 4693.45 | CLEARED |   |   | DEP250228-7 |
| FF | 22963 | 2025-02-28 | CHK | 10235 | 11790.30 | CLEARED |   |   | DEP250228-1 |
| FF | 22966 | 2025-02-28 | CHK | 09118 | 19046.93 | CLEARED |   |   | DEP250228-2 |
| TH | 15019 | 2025-02-28 | CHK | 10231 | 307.72 | CLEARED |   |   | DEP250228-3 |
| TH | 15020 | 2025-02-28 | CHK | 10233 | 615.45 | CLEARED |   |   | DEP250228-4 |
| TH | 15021 | 2025-02-28 | CHK | 10301 | 4092.87 | CLEARED |   |   | DEP250228-5 |
| TH | 15022 | 2025-02-28 | CHK | 10302 | 4092.87 | CLEARED |   |   | DEP250228-6 |
| TH | 15023 | 2025-02-28 | CHK | 10234 | 5077.41 | CLEARED |   |   | DEP250228-7 |
| TH | 15024 | 2025-02-28 | CHK | 10240 | 1230.90 | CLEARED |   |   | DEP250228-1 |
| TH | 15027 | 2025-02-28 | CHK | 10266 | 1692.48 | CLEARED |   |   | DEP250228-2 |
| GB | 600426 | 2025-03-20 | CHK | 71150 | 3596.55 | CLEARED |   |   | DEP250320-3 |

… (389 more rows in the original file)

## check\_stub\_detail.csv

[Open the file](inputs/check_stub_detail.csv) · CSV table, 551 KB

| PAYOR\_CD | CHECK\_NO | LINE\_NO | PAYOR\_OWNER\_NO | PAYOR\_PROP\_NO | PAYOR\_PROP\_NM | PROD\_MO | PROD\_CD | INT\_TYPE | UOM | BTU\_FACTOR | PRICE | GROSS\_VOL | GROSS\_VAL | DISB\_DEC | OWNER\_GROSS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GB | 600415 | 1 | 71150 | L-8842 | ECLETO CREEK UNIT TB | 2024-12 | 1 | ROY | BBL |   | 69.7403 | 6838.07 | 476889.05 | 0.00824065 | 3929.88 |
| GB | 600415 | 1 | 71150 | L-8842 | ECLETO CREEK UNIT TB | 2024-12 | 1 | ROY | BBL |   | 69.7403 | 6838.07 | 476889.05 | 0.00824065 | 3929.88 |
| GB | 600416 | 1 | 71151 | L-8842 | ECLETO CREEK UNIT TB | 2024-12 | 1 | ROY | BBL |   | 69.7403 | 6838.07 | 476889.05 | 0.01648130 | 7859.75 |
| GB | 600416 | 1 | 71151 | L-8842 | ECLETO CREEK UNIT TB | 2024-12 | 1 | ROY | BBL |   | 69.7403 | 6838.07 | 476889.05 | 0.01648130 | 7859.75 |
| GB | 600418 | 1 | 71152 | L-8842 | ECLETO CREEK UNIT TB | 2024-12 | 1 | ROY | BBL |   | 69.7403 | 6838.07 | 476889.05 | 0.03296260 | 15719.50 |
| GB | 600418 | 1 | 71152 | L-8842 | ECLETO CREEK UNIT TB | 2024-12 | 1 | ROY | BBL |   | 69.7403 | 6838.07 | 476889.05 | 0.03296260 | 15719.50 |
| RE | 401183 | 1 | 004417 | 1187-01 | KOTHMANN UT | 2024-11 | 200 | RI | MCF | 1.1922 | 2.2809 | 10065.91 | 22959.33 | 0.01555859 | 357.21 |
| RE | 401183 | 1 | 004417 | 1187-01 | KOTHMANN UT | 2024-11 | 200 | RI | MCF | 1.1922 | 2.2809 | 10065.91 | 22959.33 | 0.01555859 | 357.21 |
| RE | 401183 | 1 | 004417 | 1187-01 | KOTHMANN UT | 2024-11 | 200 | RI | MCF | 1.1922 | 2.2809 | 10065.91 | 22959.33 | 0.01555859 | 357.21 |
| RE | 401183 | 2 | 004417 | 1187-01 | KOTHMANN UT | 2024-11 | 400 | RI | GAL |   | 0.6550 | 26909.85 | 17625.95 | 0.01555859 | 274.23 |
| RE | 401183 | 2 | 004417 | 1187-01 | KOTHMANN UT | 2024-11 | 400 | RI | GAL |   | 0.6550 | 26909.85 | 17625.95 | 0.01555859 | 274.23 |
| RE | 401183 | 2 | 004417 | 1187-01 | KOTHMANN UT | 2024-11 | 400 | RI | GAL |   | 0.6550 | 26909.85 | 17625.95 | 0.01555859 | 274.23 |
| RE | 401183 | 3 | 004417 | 1187-01 | KOTHMANN UT | 2024-12 | 100 | RI | BBL |   | 68.4133 | 6744.47 | 461411.45 | 0.01555859 | 7178.91 |
| RE | 401184 | 1 | 004418 | 1187-01 | KOTHMANN UT | 2024-11 | 200 | RI | MCF | 1.1922 | 2.2809 | 10065.91 | 22959.33 | 0.04667578 | 1071.64 |
| RE | 401184 | 1 | 004418 | 1187-01 | KOTHMANN UT | 2024-11 | 200 | RI | MCF | 1.1922 | 2.2809 | 10065.91 | 22959.33 | 0.04667578 | 1071.64 |
| RE | 401184 | 1 | 004418 | 1187-01 | KOTHMANN UT | 2024-11 | 200 | RI | MCF | 1.1922 | 2.2809 | 10065.91 | 22959.33 | 0.04667578 | 1071.64 |
| RE | 401184 | 2 | 004418 | 1187-01 | KOTHMANN UT | 2024-11 | 400 | RI | GAL |   | 0.6550 | 26909.85 | 17625.95 | 0.04667578 | 822.70 |
| RE | 401184 | 2 | 004418 | 1187-01 | KOTHMANN UT | 2024-11 | 400 | RI | GAL |   | 0.6550 | 26909.85 | 17625.95 | 0.04667578 | 822.70 |
| RE | 401184 | 2 | 004418 | 1187-01 | KOTHMANN UT | 2024-11 | 400 | RI | GAL |   | 0.6550 | 26909.85 | 17625.95 | 0.04667578 | 822.70 |
| RE | 401184 | 3 | 004418 | 1187-01 | KOTHMANN UT | 2024-12 | 100 | RI | BBL |   | 68.4133 | 6744.47 | 461411.45 | 0.04667578 | 21536.74 |
| RE | 401185 | 1 | 004419 | 1187-01 | KOTHMANN UT | 2024-11 | 200 | RI | MCF | 1.1922 | 2.2809 | 10065.91 | 22959.33 | 0.02333789 | 535.82 |
| RE | 401185 | 1 | 004419 | 1187-01 | KOTHMANN UT | 2024-11 | 200 | RI | MCF | 1.1922 | 2.2809 | 10065.91 | 22959.33 | 0.02333789 | 535.82 |
| RE | 401185 | 1 | 004419 | 1187-01 | KOTHMANN UT | 2024-11 | 200 | RI | MCF | 1.1922 | 2.2809 | 10065.91 | 22959.33 | 0.02333789 | 535.82 |
| RE | 401185 | 2 | 004419 | 1187-01 | KOTHMANN UT | 2024-11 | 400 | RI | GAL |   | 0.6550 | 26909.85 | 17625.95 | 0.02333789 | 411.35 |
| RE | 401185 | 2 | 004419 | 1187-01 | KOTHMANN UT | 2024-11 | 400 | RI | GAL |   | 0.6550 | 26909.85 | 17625.95 | 0.02333789 | 411.35 |
| RE | 401185 | 2 | 004419 | 1187-01 | KOTHMANN UT | 2024-11 | 400 | RI | GAL |   | 0.6550 | 26909.85 | 17625.95 | 0.02333789 | 411.35 |
| RE | 401185 | 3 | 004419 | 1187-01 | KOTHMANN UT | 2024-12 | 100 | RI | BBL |   | 68.4133 | 6744.47 | 461411.45 | 0.02333789 | 10768.37 |
| RE | 401186 | 1 | 003902 | 1187-01 | KOTHMANN UT | 2024-11 | 200 | RI | MCF | 1.1922 | 2.2809 | 10065.91 | 22959.33 | 0.05906250 | 1356.04 |
| RE | 401186 | 1 | 003902 | 1187-01 | KOTHMANN UT | 2024-11 | 200 | RI | MCF | 1.1922 | 2.2809 | 10065.91 | 22959.33 | 0.05906250 | 1356.04 |
| RE | 401186 | 1 | 003902 | 1187-01 | KOTHMANN UT | 2024-11 | 200 | RI | MCF | 1.1922 | 2.2809 | 10065.91 | 22959.33 | 0.05906250 | 1356.04 |
| RE | 401186 | 2 | 003902 | 1187-01 | KOTHMANN UT | 2024-11 | 400 | RI | GAL |   | 0.6550 | 26909.85 | 17625.95 | 0.05906250 | 1041.03 |
| RE | 401186 | 2 | 003902 | 1187-01 | KOTHMANN UT | 2024-11 | 400 | RI | GAL |   | 0.6550 | 26909.85 | 17625.95 | 0.05906250 | 1041.03 |
| RE | 401186 | 2 | 003902 | 1187-01 | KOTHMANN UT | 2024-11 | 400 | RI | GAL |   | 0.6550 | 26909.85 | 17625.95 | 0.05906250 | 1041.03 |
| RE | 401186 | 3 | 003902 | 1187-01 | KOTHMANN UT | 2024-12 | 100 | RI | BBL |   | 68.4133 | 6744.47 | 461411.45 | 0.05906250 | 27252.11 |
| RE | 401186 | 4 | 003902 | 1203-01 | PRUSKI UT | 2024-11 | 200 | RI | MCF | 1.2916 | 2.6261 | 9730.06 | 25552.11 | 0.01717326 | 438.81 |
| RE | 401186 | 4 | 003902 | 1203-01 | PRUSKI UT | 2024-11 | 200 | RI | MCF | 1.2916 | 2.6261 | 9730.06 | 25552.11 | 0.01717326 | 438.81 |
| RE | 401186 | 4 | 003902 | 1203-01 | PRUSKI UT | 2024-11 | 200 | RI | MCF | 1.2916 | 2.6261 | 9730.06 | 25552.11 | 0.01717326 | 438.81 |
| RE | 401186 | 5 | 003902 | 1203-01 | PRUSKI UT | 2024-11 | 400 | RI | GAL |   | 0.6550 | 25040.57 | 16401.57 | 0.01717326 | 281.67 |
| RE | 401186 | 5 | 003902 | 1203-01 | PRUSKI UT | 2024-11 | 400 | RI | GAL |   | 0.6550 | 25040.57 | 16401.57 | 0.01717326 | 281.67 |
| RE | 401186 | 5 | 003902 | 1203-01 | PRUSKI UT | 2024-11 | 400 | RI | GAL |   | 0.6550 | 25040.57 | 16401.57 | 0.01717326 | 281.67 |
| RE | 401186 | 6 | 003902 | 1203-01 | PRUSKI UT | 2024-12 | 100 | RI | BBL |   | 68.6601 | 7485.90 | 513982.64 | 0.01717326 | 8826.76 |
| RE | 401188 | 1 | 007711 | 1466-01 | CIBOLO UT | 2024-11 | 200 | RI | MCF | 1.2948 | 2.5250 | 3252.49 | 8212.54 | 0.04687500 | 384.96 |
| RE | 401188 | 1 | 007711 | 1466-01 | CIBOLO UT | 2024-11 | 200 | RI | MCF | 1.2948 | 2.5250 | 3252.49 | 8212.54 | 0.04687500 | 384.96 |
| RE | 401188 | 1 | 007711 | 1466-01 | CIBOLO UT | 2024-11 | 200 | RI | MCF | 1.2948 | 2.5250 | 3252.49 | 8212.54 | 0.04687500 | 384.96 |
| RE | 401188 | 2 | 007711 | 1466-01 | CIBOLO UT | 2024-11 | 400 | RI | GAL |   | 0.6550 | 8355.89 | 5473.11 | 0.04687500 | 256.55 |
| RE | 401188 | 2 | 007711 | 1466-01 | CIBOLO UT | 2024-11 | 400 | RI | GAL |   | 0.6550 | 8355.89 | 5473.11 | 0.04687500 | 256.55 |
| RE | 401188 | 2 | 007711 | 1466-01 | CIBOLO UT | 2024-11 | 400 | RI | GAL |   | 0.6550 | 8355.89 | 5473.11 | 0.04687500 | 256.55 |
| RE | 401188 | 3 | 007711 | 1466-01 | CIBOLO UT | 2024-12 | 100 | RI | BBL |   | 66.9651 | 3703.94 | 248034.71 | 0.04687500 | 11626.63 |
| RE | 401189 | 1 | 005120 | 1203-01 | PRUSKI UT | 2024-11 | 200 | RI | MCF | 1.2916 | 2.6261 | 9730.06 | 25552.11 | 0.02477755 | 633.12 |
| RE | 401189 | 1 | 005120 | 1203-01 | PRUSKI UT | 2024-11 | 200 | RI | MCF | 1.2916 | 2.6261 | 9730.06 | 25552.11 | 0.02477755 | 633.12 |
| RE | 401189 | 1 | 005120 | 1203-01 | PRUSKI UT | 2024-11 | 200 | RI | MCF | 1.2916 | 2.6261 | 9730.06 | 25552.11 | 0.02477755 | 633.12 |
| RE | 401189 | 2 | 005120 | 1203-01 | PRUSKI UT | 2024-11 | 400 | RI | GAL |   | 0.6550 | 25040.57 | 16401.57 | 0.02477755 | 406.39 |
| RE | 401189 | 2 | 005120 | 1203-01 | PRUSKI UT | 2024-11 | 400 | RI | GAL |   | 0.6550 | 25040.57 | 16401.57 | 0.02477755 | 406.39 |
| RE | 401189 | 2 | 005120 | 1203-01 | PRUSKI UT | 2024-11 | 400 | RI | GAL |   | 0.6550 | 25040.57 | 16401.57 | 0.02477755 | 406.39 |
| RE | 401189 | 3 | 005120 | 1203-01 | PRUSKI UT | 2024-12 | 100 | RI | BBL |   | 68.6601 | 7485.90 | 513982.64 | 0.02477755 | 12735.23 |
| RE | 401190 | 1 | 008206 | 1466-01 | CIBOLO UT | 2024-11 | 200 | RI | MCF | 1.2948 | 2.5250 | 3252.49 | 8212.54 | 0.02343750 | 192.48 |
| RE | 401190 | 1 | 008206 | 1466-01 | CIBOLO UT | 2024-11 | 200 | RI | MCF | 1.2948 | 2.5250 | 3252.49 | 8212.54 | 0.02343750 | 192.48 |
| RE | 401190 | 1 | 008206 | 1466-01 | CIBOLO UT | 2024-11 | 200 | RI | MCF | 1.2948 | 2.5250 | 3252.49 | 8212.54 | 0.02343750 | 192.48 |
| RE | 401190 | 2 | 008206 | 1466-01 | CIBOLO UT | 2024-11 | 400 | RI | GAL |   | 0.6550 | 8355.89 | 5473.11 | 0.02343750 | 128.28 |

… (4,097 more rows and more columns in the original file)

## deck\_change\_log.csv

[Open the file](inputs/deck_change_log.csv) · CSV table, 3 KB

| LOG\_ID | CHANGED\_AT | CHANGED\_BY | DECK\_ID | ACTION | FIELD | OLD\_VALUE | NEW\_VALUE |
|---|---|---|---|---|---|---|---|
| 7001 | 2025-02-06 15:12 | BKELLEY | 3135 | UPDATE | DECIMAL | 0.00547707 | 0.01095413 |
| 7002 | 2025-03-04 08:31 | BKELLEY | 3114 | UPDATE | REMARK |   | DO in file |
| 7003 | 2025-04-17 14:03 | BKELLEY | 3168 | INSERT | (row) |   | 1001\|2017\|RI\|0.00905510\|2025-03-01\| |
| 7004 | 2025-04-17 14:04 | BKELLEY | 3170 | INSERT | (row) |   | 1002\|2017\|RI\|0.02716530\|2025-03-01\| |
| 7005 | 2025-04-17 14:05 | BKELLEY | 3173 | INSERT | (row) |   | 1003\|2017\|RI\|0.01358265\|2025-03-01\| |
| 7006 | 2025-04-17 14:06 | BKELLEY | 3175 | INSERT | (row) |   | 1004\|2017\|RI\|0.04155280\|2025-03-01\| |
| 7007 | 2025-04-17 14:42 | BKELLEY | 3178 | INSERT | (row) |   | 1040\|2017\|RI\|0.01035702\|2025-03-01\| |
| 7008 | 2025-05-13 17:02 | BKELLEY | 3151 | UPDATE | REMARK |   | See 2006-0904 |
| 7009 | 2025-06-19 11:48 | LHERNANDEZ | 3156 | UPDATE | EFF\_FROM | 2014-04-01 | 2014-05-01 |
| 7010 | 2025-08-21 09:09 | BKELLEY | 3137 | UPDATE | REMARK |   | Trust A |
| 7011 | 2025-08-21 09:10 | BKELLEY | 3140 | UPDATE | REMARK |   | Trust B |
| 7012 | 2025-09-15 13:07 | TEMP2 | 3183 | INSERT | (row) |   | 1060\|2014\|RI\|0.00663776\|2017-04-01\| |
| 7013 | 2025-09-30 16:41 | BKELLEY | 3158 | UPDATE | DECIMAL | 0.01493497 | 0.01593063 |
| 7014 | 2025-10-02 09:55 | TEMP2 | 3184 | INSERT | (row) |   | 1012\|2003\|RI\|0.01537927\|2014-11-01\| |
| 7015 | 2025-10-09 08:20 | BKELLEY | 3184 | DELETE | (row) | 1012\|2003\|RI\|0.01537927\|2014-11-01\| |   |
| 7016 | 2025-10-14 10:05 | BKELLEY | 3116 | UPDATE | DECIMAL | 0.01117849 | 0.01118749 |
| 7017 | 2025-11-05 11:20 | LHERNANDEZ | 3158 | UPDATE | DECIMAL | 0.01593063 | 0.01991329 |
| 7018 | 2025-11-12 11:12 | BKELLEY | 3122 | UPDATE | EFF\_TO |   | 2025-05-31 |
| 7019 | 2025-11-12 11:13 | BKELLEY | 3122 | UPDATE | REMARK |   | Distributed to heirs |
| 7020 | 2025-11-12 11:14 | BKELLEY | 3123 | INSERT | (row) |   | 1021\|2005\|RI\|0.00487954\|2025-06-01\| |
| 7021 | 2025-11-12 11:15 | BKELLEY | 3125 | INSERT | (row) |   | 1022\|2005\|RI\|0.00487954\|2025-06-01\| |
| 7022 | 2025-11-12 11:16 | BKELLEY | 3126 | INSERT | (row) |   | 1023\|2005\|RI\|0.00487954\|2025-06-01\| |
| 7023 | 2025-11-12 12:12 | BKELLEY | 3128 | UPDATE | EFF\_TO |   | 2025-05-31 |
| 7024 | 2025-11-12 12:13 | BKELLEY | 3128 | UPDATE | REMARK |   | Distributed to heirs |
| 7025 | 2025-11-12 12:14 | BKELLEY | 3130 | INSERT | (row) |   | 1021\|2006\|RI\|0.00365138\|2025-06-01\| |
| 7026 | 2025-11-12 12:15 | BKELLEY | 3132 | INSERT | (row) |   | 1022\|2006\|RI\|0.00365138\|2025-06-01\| |
| 7027 | 2025-11-12 12:16 | BKELLEY | 3134 | INSERT | (row) |   | 1023\|2006\|RI\|0.00365138\|2025-06-01\| |
| 7028 | 2025-11-14 09:40 | BKELLEY | 3181 | INSERT | (row) |   | 1041\|2002\|OR\|0.01000000\|2025-10-01\| |
| 7029 | 2025-11-20 15:33 | BKELLEY | 3183 | DELETE | (row) | 1060\|2014\|RI\|0.00663776\|2017-04-01\| |   |
| 7030 | 2025-12-03 13:26 | BKELLEY | 3154 | UPDATE | REMARK |   | Opr now Nopalito |
| 7031 | 2025-12-03 13:27 | BKELLEY | 3156 | UPDATE | REMARK |   | Opr now Nopalito |
| 7032 | 2025-12-03 13:27 | BKELLEY | 3157 | UPDATE | REMARK |   | Opr now Nopalito |
| 7033 | 2026-01-22 09:14 | BKELLEY | 3106 | UPDATE | DECIMAL | 0.02333789 | 0.03111719 |
| 7034 | 2026-01-22 09:15 | BKELLEY | 3106 | UPDATE | REMARK |   | Corrected per supp. TO #2 |
| 7035 | 2026-02-10 08:52 | BKELLEY | 3180 | UPDATE | EFF\_TO |   | 2025-07-31 |
| 7036 | 2026-02-10 08:52 | BKELLEY | 3180 | UPDATE | REMARK |   | ORRI ended, partial release |
| 7037 | 2026-03-09 10:44 | BKELLEY | 3164 | UPDATE | REMARK |   | 2nd well on GU1 |

## interest\_deck.csv

[Open the file](inputs/interest_deck.csv) · CSV table, 4 KB

| DECK\_ID | OWNER\_NO | PROP\_NO | INT\_TYPE | DECIMAL | EFF\_FROM | EFF\_TO | ENTERED\_ON | ENTERED\_BY | REMARK |
|---|---|---|---|---|---|---|---|---|---|
| 3103 | 1001 | 2001 | RI | 0.01555859 | 2012-09-01 |   | 2022-02-21 | BKELLEY |   |
| 3105 | 1002 | 2001 | RI | 0.04667578 | 2016-08-01 |   | 2021-05-17 | BKELLEY |   |
| 3106 | 1003 | 2001 | RI | 0.03111719 | 2016-08-01 |   | 2020-09-15 | BKELLEY | Corrected per supp. TO #2 |
| 3107 | 1004 | 2001 | RI | 0.05906250 | 2012-09-01 |   | 2022-01-17 | BKELLEY |   |
| 3110 | 1004 | 2002 | RI | 0.01717326 | 2013-06-01 |   | 2021-07-28 | BKELLEY |   |
| 3113 | 1040 | 2002 | RI | 0.02477755 | 2013-06-01 |   | 2022-04-19 | BKELLEY |   |
| 3114 | 1010 | 2003 | RI | 0.03914210 | 2014-11-01 |   | 2019-03-02 | BKELLEY | DO in file |
| 3116 | 1011 | 2003 | RI | 0.01118749 | 2014-11-01 |   | 2023-05-01 | BKELLEY |   |
| 3117 | 1012 | 2003 | RI | 0.01537927 | 2014-11-01 |   | 2023-06-20 | BKELLEY |   |
| 3118 | 1010 | 2004 | RI | 0.02570585 | 2015-01-01 |   | 2023-11-26 | BKELLEY |   |
| 3119 | 1012 | 2004 | RI | 0.00642646 | 2015-01-01 |   | 2020-07-09 | BKELLEY |   |
| 3122 | 1020 | 2005 | RI | 0.01463861 | 2023-05-01 | 2025-05-31 | 2023-05-11 | BKELLEY | Distributed to heirs |
| 3123 | 1021 | 2005 | RI | 0.00487954 | 2025-06-01 |   | 2025-11-12 | BKELLEY | Haverty distribution deed |
| 3125 | 1022 | 2005 | RI | 0.00487954 | 2025-06-01 |   | 2025-11-12 | BKELLEY | Haverty distribution deed |
| 3126 | 1023 | 2005 | RI | 0.00487954 | 2025-06-01 |   | 2025-11-12 | BKELLEY | Haverty distribution deed |
| 3128 | 1020 | 2006 | RI | 0.01095413 | 2023-05-01 | 2025-05-31 | 2023-05-12 | BKELLEY | Distributed to heirs |
| 3130 | 1021 | 2006 | RI | 0.00365138 | 2025-06-01 |   | 2025-11-12 | BKELLEY | Haverty distribution deed |
| 3132 | 1022 | 2006 | RI | 0.00365138 | 2025-06-01 |   | 2025-11-12 | BKELLEY | Haverty distribution deed |
| 3134 | 1023 | 2006 | RI | 0.00365138 | 2025-06-01 |   | 2025-11-12 | BKELLEY | Haverty distribution deed |
| 3135 | 1030 | 2006 | RI | 0.01095413 | 2015-08-01 |   | 2023-08-13 | BKELLEY |   |
| 3136 | 1020 | 2007 | RI | 0.05349724 | 2023-05-01 |   | 2023-05-12 | BKELLEY | Held in estate, codicil contested |
| 3137 | 1050 | 2007 | RI | 0.03436319 | 2016-10-01 |   | 2019-10-16 | BKELLEY | Trust A |
| 3140 | 1051 | 2007 | RI | 0.03436319 | 2016-10-01 |   | 2022-09-06 | BKELLEY | Trust B |
| 3143 | 1060 | 2008 | RI | 0.03125000 | 2010-01-01 |   | 2022-10-02 | BKELLEY |   |
| 3145 | 1060 | 2009 | RI | 0.03710938 | 2010-05-01 |   | 2023-06-25 | BKELLEY |   |
| 3146 | 1030 | 2010 | RI | 0.04687500 | 2017-12-01 |   | 2022-04-19 | BKELLEY |   |
| 3149 | 1051 | 2010 | RI | 0.02343750 | 2017-12-01 |   | 2023-01-08 | BKELLEY |   |
| 3150 | 1010 | 2011 | RI | 0.01562500 | 2016-01-01 |   | 2021-10-14 | BKELLEY |   |
| 3151 | 1012 | 2011 | RI | 0.00520833 | 2016-01-01 |   | 2020-03-13 | BKELLEY | See 2006-0904 |
| 3154 | 1002 | 2012 | RI | 0.00824065 | 2016-08-01 |   | 2021-11-22 | BKELLEY | Opr now Nopalito |
| 3156 | 1004 | 2012 | RI | 0.01648130 | 2014-05-01 |   | 2020-03-22 | BKELLEY | Opr now Nopalito |
| 3157 | 1041 | 2012 | RI | 0.03296260 | 2014-05-01 |   | 2020-11-11 | BKELLEY | Opr now Nopalito |
| 3158 | 1040 | 2013 | RI | 0.01991329 | 2013-10-01 |   | 2019-06-12 | BKELLEY |   |
| 3159 | 1060 | 2013 | RI | 0.00663776 | 2013-10-01 |   | 2021-12-22 | BKELLEY |   |
| 3160 | 1011 | 2014 | RI | 0.00954746 | 2017-04-01 |   | 2019-06-05 | BKELLEY |   |
| 3161 | 1012 | 2014 | RI | 0.00954746 | 2017-04-01 |   | 2020-01-01 | BKELLEY |   |
| 3164 | 1060 | 2015 | RI | 0.03125000 | 2013-03-01 |   | 2020-09-11 | BKELLEY | 2nd well on GU1 |
| 3165 | 1020 | 2016 | RI | 0.05349724 | 2023-05-01 |   | 2023-05-12 | BKELLEY | Held in estate, codicil contested |
| 3166 | 1050 | 2016 | RI | 0.03436319 | 2018-07-01 |   | 2023-12-26 | BKELLEY |   |
| 3167 | 1051 | 2016 | RI | 0.03436319 | 2018-07-01 |   | 2019-01-07 | BKELLEY |   |
| 3168 | 1001 | 2017 | RI | 0.00905510 | 2025-03-01 |   | 2025-04-17 | BKELLEY | Alloc well, 58.2 / 41.8 per opr |
| 3170 | 1002 | 2017 | RI | 0.02716530 | 2025-03-01 |   | 2025-04-17 | BKELLEY | Alloc well, 58.2 / 41.8 per opr |
| 3173 | 1003 | 2017 | RI | 0.01358265 | 2025-03-01 |   | 2025-04-17 | BKELLEY | Alloc well, 58.2 / 41.8 per opr |
| 3175 | 1004 | 2017 | RI | 0.04155280 | 2025-03-01 |   | 2025-04-17 | BKELLEY | Alloc well, 58.2 / 41.8 per opr |
| 3178 | 1040 | 2017 | RI | 0.01035702 | 2025-03-01 |   | 2025-04-17 | BKELLEY | Alloc well, 58.2 / 41.8 per opr |
| 3180 | 1060 | 2007 | OR | 0.00500000 | 2017-01-01 | 2025-07-31 | 2023-03-12 | BKELLEY | ORRI ended, partial release |
| 3181 | 1041 | 2002 | OR | 0.01000000 | 2025-10-01 |   | 2025-11-14 | BKELLEY | Assignment A-2025-031 |

## land\_master.xlsx

[Open the file](inputs/land_master.xlsx) · Excel workbook, 18 KB

**Sheet: Properties**

| PROP\_NO | PROP\_NAME | COUNTY | RRC\_DIST | RRC\_NO | OIL\_GAS | UNIT\_NO | OPERATOR | FIRST\_PROD | STATUS | REMARKS |
|---|---|---|---|---|---|---|---|---|---|---|
| 2001 | Kothmann Unit | Karnes | 02 | 10884 | O | U01 | Ranchero Eagle Operating, LLC | 2012-09-01 | PR |   |
| 2002 | Pruski Unit | Karnes | 02 | 11020 | O | U02 | Ranchero Eagle Operating, LLC | 2013-06-01 | PR |   |
| 2003 | Zaragoza A Unit | La Salle | 01 | 18206 | O | U03 | Frio Fork Operating, LLC | 2014-11-01 | PR |   |
| 2004 | Zaragoza B Unit | La Salle | 01 | 18207 | O | U04 | Frio Fork Operating, LLC | 2015-01-01 | PR |   |
| 2005 | Haverty Ranch Unit | DeWitt | 02 | 09871 | O | U05 | Saltgrass Petroleum Co. | 2014-02-01 | PR |   |
| 2006 | Boehm-Haverty Unit | DeWitt | 02 | 10412 | O | U06 | Saltgrass Petroleum Co. | 2015-08-01 | PR |   |
| 2007 | Lindqvist Unit | McMullen | 01 | 17955 | O | U07 | Saltgrass Petroleum Co. | 2016-10-01 | PR |   |
| 2008 | Tarpley GU 1 #1 | Webb | 04 | 254310 | G | U08 | Frio Fork Operating, LLC | 2010-01-01 | PR |   |
| 2009 | Tarpley GU 2 #1 | Webb | 04 | 255078 | G | U13 | Frio Fork Operating, LLC | 2010-05-01 | PR |   |
| 2010 | Cibolo Unit | Gonzales | 01 | 18840 | O | U09 | Ranchero Eagle Operating, LLC | 2017-12-01 | PR |   |
| 2011 | San Miguel Unit | Dimmit | 01 | 17423 | O | U10 | Frio Fork Operating, LLC | 2016-01-01 | PR |   |
| 2012 | Ecleto Creek Unit | Karnes | 02 | 17423 | O | U11 | Nopalito Resources Corp. | 2014-05-01 | PR | Opr chg Tres Hermanas to Nopalito eff 9/1/2025 (P-4). Oil sold to and paid by Gulf Bend. |
| 2013 | Las Animas Unit | Live Oak | 02 | 10977 | O | U12 | Nopalito Resources Corp. | 2013-10-01 | PR | Opr chg Tres Hermanas to Nopalito eff 9/1/2025 (P-4) |
| 2014 | Nueces Bluff Unit | La Salle | 01 | 18655 | O | U14 | Nopalito Resources Corp. | 2017-04-01 | PR | Opr chg Tres Hermanas to Nopalito eff 9/1/2025 (P-4) |
| 2015 | Tarpley GU 1 #2 | Webb | 04 | 261144 | G | U08 | Frio Fork Operating, LLC | 2013-03-01 | PR | Same unit as 2008 |
| 2016 | Lindqvist Unit B #1 | McMullen | 01 | 270466 | G | U07 | Nopalito Resources Corp. | 2018-07-01 | PR |   |
| 2017 | Kothmann-Pruski Alloc 1H | Karnes | 02 | 19306 | O | U01/U02 | Ranchero Eagle Operating, LLC | 2025-03-01 | PR | Allocation well, no pooling. Crosses U01 and U02. |

**Sheet: Wells**

| API\_NO | WELL\_NAME | PROP\_NO | UNIT\_NO | ALLOC\_PCT | FIRST\_PROD | PLUG\_DT | STATUS | REMARKS |
|---|---|---|---|---|---|---|---|---|
| 42255334360000 | Kothmann Unit 1H | 2001 | U01 | 1 | 2012-09-01 |   | PR |   |
| 42255334580000 | Kothmann Unit 2H | 2001 | U01 | 1 | 2013-04-01 |   | PR |   |
| 42255335150000 | Kothmann Unit 3H | 2001 | U01 | 1 | 2013-11-01 |   | PR |   |
| 42255335270000 | Pruski Unit 1H | 2002 | U02 | 1 | 2013-06-01 |   | PR |   |
| 42255335650000 | Pruski Unit 2H | 2002 | U02 | 1 | 2014-01-01 |   | PR |   |
| 42255336020000 | Pruski Unit 4H | 2002 | U02 | 1 | 2014-08-01 |   | PR |   |
| 42283309860000 | Zaragoza A Unit 1H | 2003 | U03 | 1 | 2014-11-01 |   | PR |   |
| 42283309910000 | Zaragoza A Unit 2H | 2003 | U03 | 1 | 2015-06-01 |   | PR |   |
| 42283310180000 | Zaragoza B Unit 1H | 2004 | U04 | 1 | 2015-01-01 |   | PR |   |
| 42283310250000 | Zaragoza B Unit 2H | 2004 | U04 | 1 | 2015-08-01 |   | PR |   |
| 42283310770000 | Zaragoza B Unit 3H | 2004 | U04 | 1 | 2025-11-14 |   | PR | New well |
| 42123322750000 | Haverty Ranch Unit 1H | 2005 | U05 | 1 | 2014-02-01 |   | PR |   |
| 42123323280000 | Haverty Ranch Unit 2H | 2005 | U05 | 1 | 2014-09-01 | 2025-02-11 | PA | P&amp;A, W-3 filed |
| 42123323850000 | Haverty Ranch Unit 3H | 2005 | U05 | 1 | 2015-04-01 |   | PR |   |
| 42123324330000 | Haverty Ranch Unit 4H | 2005 | U05 | 1 | 2015-11-01 |   | PR |   |
| 42123324760000 | Boehm-Haverty Unit 1H | 2006 | U06 | 1 | 2015-08-01 |   | PR |   |
| 42123324930000 | Boehm-Haverty Unit 2H | 2006 | U06 | 1 | 2016-03-01 |   | PR | Austin Chalk dual lateral, leg 1 |
| 42123324930100 | Boehm-Haverty Unit 2H L2 | 2006 | U06 | 1 | 2016-04-01 |   | PR | Austin Chalk dual lateral, leg 2 |
| 42311302010000 | Lindqvist Unit 1H | 2007 | U07 | 1 | 2016-10-01 |   | PR |   |
| 42311302220000 | Lindqvist Unit 2H | 2007 | U07 | 1 | 2017-05-01 |   | PR |   |
| 42311302730000 | Lindqvist Unit 3H | 2007 | U07 | 1 | 2017-12-01 |   | PR |   |
| 42479330850000 | Tarpley GU 1 1 | 2008 | U08 | 1 | 2010-01-01 |   | PR |   |
| 42479331010000 | Tarpley GU 2 1 | 2009 | U13 | 1 | 2010-05-01 |   | PR |   |
| 42177335600000 | Cibolo Unit 1H | 2010 | U09 | 1 | 2017-12-01 |   | PR |   |
| 42177336020000 | Cibolo Unit 2H | 2010 | U09 | 1 | 2018-07-01 |   | PR |   |
| 42127302000000 | San Miguel Unit 1H | 2011 | U10 | 1 | 2016-01-01 |   | PR |   |
| 42127302600000 | San Miguel Unit 2H | 2011 | U10 | 1 | 2016-08-01 |   | PR |   |
| 42255336200000 | Ecleto Creek Unit 1H | 2012 | U11 | 1 | 2014-05-01 |   | PR |   |
| 42255336400000 | Ecleto Creek Unit 2H | 2012 | U11 | 1 | 2014-12-01 |   | PR |   |
| 42255336510000 | Ecleto Creek Unit 3H | 2012 | U11 | 1 | 2015-07-01 |   | PR |   |
| 42297353010000 | Las Animas Unit 1H | 2013 | U12 | 1 | 2013-10-01 |   | PR | Austin Chalk dual lateral, leg 1 |
| 42297353010100 | Las Animas Unit 1H L2 | 2013 | U12 | 1 | 2013-11-01 |   | PR | Austin Chalk dual lateral, leg 2 |
| 42297353080000 | Las Animas Unit 2H | 2013 | U12 | 1 | 2014-05-01 |   | PR |   |
| 42283311140000 | Nueces Bluff Unit 1H | 2014 | U14 | 1 | 2017-04-01 |   | PR |   |
| 42283311460000 | Nueces Bluff Unit 2H | 2014 | U14 | 1 | 2017-11-01 |   | PR |   |
| 42479331340000 | Tarpley GU 1 2 | 2015 | U08 | 1 | 2013-03-01 |   | PR |   |
| 42311303190000 | Lindqvist Unit B 1 | 2016 | U07 | 1 | 2018-07-01 |   | PR |   |
| 42255336800000 | Kothmann-Pruski Alloc 1H | 2017 | U01 | 0.582 | 2025-03-01 |   | PR | Allocation by perforated lateral length |
| 42255336800000 | Kothmann-Pruski Alloc 1H | 2017 | U02 | 0.418 | 2025-03-01 |   | PR | Allocation by perforated lateral length |

**Sheet: Units**

| UNIT\_NO | UNIT\_NAME | COUNTY | DESIGNATION | UNIT\_ACRES | EFF\_DATE | CLERK\_DOC\_NO |
|---|---|---|---|---|---|---|
| U01 | Kothmann Unit | Karnes | Original | 640 | 2012-05-01 | 2012-003417 |
| U02 | Pruski Unit | Karnes | Original | 702.4 | 2013-02-01 | 2013-000988 |
| U03 | Zaragoza A Unit | La Salle | Original | 1043.71 | 2014-07-01 | DOC 88214 |
| U04 | Zaragoza B Unit | La Salle | Original | 880.15 | 2014-07-01 | DOC 88215 |
| U05 | Haverty Ranch Unit | DeWitt | Original | 655.8 | 2013-11-01 | 2013-51207 |
| U06 | Boehm-Haverty Unit | DeWitt | Original | 712.06 | 2015-03-01 | 2015-60442 |
| U07 | Lindqvist Unit | McMullen | Original | 960.33 | 2016-04-01 | V.614 P.221 |
| U08 | Tarpley Gas Unit 1 | Webb | Original | 704 | 2009-10-01 | 1042277 |
| U09 | Cibolo Unit | Gonzales | Original | 580 | 2017-08-01 | 271904 |
| U09 | Cibolo Unit | Gonzales | 1st Amendment | 655.42 | 2025-06-01 | 318855 |
| U10 | San Miguel Unit | Dimmit | Original | 1120.5 | 2015-09-01 | 2015-1873 |
| U11 | Ecleto Creek Unit | Karnes | Original | 533.18 | 2014-01-01 | 2014-000106 |
| U12 | Las Animas Unit | Live Oak | Original | 668.9 | 2013-06-01 | 241177 |
| U13 | Tarpley Gas Unit 2 | Webb | Original | 640 | 2010-02-01 | 1051930 |
| U14 | Nueces Bluff Unit | La Salle | Original | 801.26 | 2016-12-01 | DOC 95120 |

**Sheet: Unit\_Tracts**

| UNIT\_NO | TRACT\_NO | ACRES\_IN\_UNIT |
|---|---|---|
| U01 | T-101 | 318.64 |
| U01 | T-102 | 151.2 |
| U02 | T-103 | 77.35 |
| U02 | T-104 | 96.5 |
| U03 | T-105 | 212.3 |
| U03 | T-106 | 140 |
| U04 | T-106 | 181 |
| U05 | T-107 | 48 |
| U06 | T-108 | 62.4 |
| U07 | T-109 | 264 |
| U07 | T-116 | 205.5 |
| U08 | T-110 | 352 |
| U09 | T-112 | 290 |
| U10 | T-113 | 186.75 |
| U11 | T-114 | 140.6 |
| U12 | T-117 | 88.8 |
| U13 | T-111 | 118.75 |
| U14 | T-118 | 122.4 |

**Sheet: Tracts**

| TRACT\_NO | COUNTY | SURVEY | ABSTRACT | GROSS\_ACRES |
|---|---|---|---|---|
| T-101 | Karnes | Carlos Martinez Svy | A-6 | 318.64 |
| T-102 | Karnes | Carlos Martinez Svy | A-6 | 151.2 |
| T-103 | Karnes | Juan Delgado Svy | A-83 | 77.35 |
| T-104 | Karnes | Juan Delgado Svy | A-83 | 96.5 |
| T-105 | La Salle | BS&amp;F Svy 41 | A-1027 | 212.3 |
| T-106 | La Salle | BS&amp;F Svy 43 | A-1028 | 321 |
| T-107 | DeWitt | J. Quinn Lge | A-391 | 48 |
| T-108 | DeWitt | V. Ramos Lge | A-402 | 62.4 |
| T-109 | McMullen | H&amp;GN RR Svy 17 | A-233 | 264 |
| T-110 | Webb | Porcion 34 | A-1301 | 352 |
| T-111 | Webb | Porcion 35 | A-1302 | 118.75 |
| T-112 | Gonzales | Wm. House Lge | A-35 | 290 |
| T-113 | Dimmit | GH&amp;SA RR Svy 9 | A-118 | 186.75 |
| T-114 | Karnes | Wm. Riddle Svy | A-244 | 140.6 |
| T-115 | Zavala | I&amp;GN RR Svy 22 | A-506 | 210 |
| T-116 | McMullen | H&amp;GN RR Svy 18 | A-234 | 240 |
| T-117 | Live Oak | Jas. McGloin Svy | A-27 | 88.8 |
| T-118 | La Salle | CT&amp;M Svy 5 | A-1140 | 160 |

**Sheet: Tract\_Ownership**

| TRACT\_NO | OWNER\_NO | MINERAL\_INT | LEASE\_NO | FROM\_DATE | TO\_DATE | SOURCE\_DOC |
|---|---|---|---|---|---|---|
| T-101 | 1001 | 1/8 | L-0112 | 1998-04-02 |   | Vol 611 Pg 88 |
| T-101 | 1002 | 3/8 | L-0112 | 2016-08-02 |   | Doc 2016-004410 |
| T-101 | 1003 | 1/4 | L-0112 | 2016-08-02 |   | Doc 2016-004411; supp. title opinion no. 2 dtd 12/18/2025 |
| T-102 | 1004 | 1/1 | L-0113 | 2009-01-05 |   | Doc 2009-000071 |
| T-103 | 1040 | 1/1 | L-0127 | 1987-10-19 |   | Vol 540 Pg 301 |
| T-104 | 1004 | 1/2 | L-0128 | 2009-01-05 |   | Doc 2009-000071 |
| T-105 | 1010 | 1/2 | L-0071 | 2005-02-14 | 2012-05-01 | DOC 61190 |
| T-105 | 1011 | 1/4 | L-0071 | 2005-02-14 | 2012-05-01 | DOC 61190 |
| T-105 | 1012 | 1/4 | L-0071 | 2005-02-14 | 2012-05-01 | DOC 61190 |
| T-105 | 1010 | 1/2 | L-0140 | 2005-02-14 |   | DOC 61190 |
| T-105 | 1011 | 1/4 | L-0140 | 2005-02-14 |   | DOC 61190 |
| T-105 | 1012 | 1/4 | L-0140 | 2005-02-14 |   | DOC 61190 |
| T-106 | 1010 | 1/2 | L-0141 | 2005-02-14 |   | DOC 61190 |
| T-106 | 1012 | 1/8 | L-0141 | 2011-09-30 |   | DOC 79003 |
| T-107 | 1020 | 1/1 | L-0133 | 2023-04-17 | 2025-05-31 | Cause 23-P-0119 |
| T-107 | 1021 | 1/3 | L-0133 | 2025-06-01 |   | Exec. distribution deed 2025-71830 |
| T-107 | 1022 | 1/3 | L-0133 | 2025-06-01 |   | Exec. distribution deed 2025-71830 |
| T-107 | 1023 | 1/3 | L-0133 | 2025-06-01 |   | Exec. distribution deed 2025-71830 |
| T-108 | 1020 | 1/2 | L-0150 | 2023-04-17 | 2025-05-31 | Cause 23-P-0119 |
| T-108 | 1021 | 1/6 | L-0150 | 2025-06-01 |   | Exec. distribution deed 2025-71830 |
| T-108 | 1022 | 1/6 | L-0150 | 2025-06-01 |   | Exec. distribution deed 2025-71830 |
| T-108 | 1023 | 1/6 | L-0150 | 2025-06-01 |   | Exec. distribution deed 2025-71830 |
| T-108 | 1030 | 1/2 | L-0151 | 2012-12-20 |   | 2012-47766 |
| T-109 | 1050 | 1/2 | L-0166 | 2012-12-27 |   | V.580 P.14 |
| T-109 | 1051 | 1/2 | L-0166 | 2012-12-27 |   | V.580 P.14 |
| T-110 | 1060 | 1/4 | L-0088 | 2003-05-06 |   | 861220 |
| T-111 | 1060 | 1/1 | L-0089 | 2003-05-06 |   | 861220 |
| T-112 | 1030 | 1/2 | L-0172 | 2012-12-20 |   | 255013 |
| T-112 | 1051 | 1/4 | L-0172 | 2014-02-01 |   | 259448 |
| T-113 | 1010 | 3/8 | L-0079 | 2006-06-30 | 2013-02-11 | 2006-0904 |
| T-113 | 1012 | 1/8 | L-0079 | 2006-06-30 | 2013-02-11 | 2006-0904 |
| T-113 | 1010 | 3/8 | L-0158 | 2006-06-30 |   | 2006-0904 |
| T-113 | 1012 | 1/8 | L-0158 | 2006-06-30 |   | 2006-0904 |
| T-114 | 1002 | 1/8 | L-0136 | 2016-08-02 |   | Doc 2016-004410 |
| T-114 | 1004 | 1/4 | L-0136 | 2009-01-05 |   | Doc 2009-000071 |
| T-114 | 1041 | 1/2 | L-0136 | 2010-07-01 |   | Doc 2010-002214 |
| T-115 | 1010 | 1/2 | L-0181 | 2010-03-03 | 2024-03-15 | V.402 P.77 |
| T-115 | 1010 | 1/2 |   | 2010-03-03 |   | V.402 P.77 |
| T-116 | 1020 | 1/1 | L-0167 | 2023-04-17 |   | Cause 23-P-0119 (contested codicil, not distributed) |
| T-117 | 1040 | 3/4 | L-0129 | 1991-01-15 |   | Vol 388 Pg 40 |
| T-117 | 1060 | 1/4 | L-0129 | 2003-05-06 |   | Vol 401 Pg 9 |
| T-118 | 1011 | 1/4 | L-0170 | 2005-02-14 |   | DOC 61190 |
| T-118 | 1012 | 1/4 | L-0170 | 2005-02-14 |   | DOC 61190 |

**Sheet: Leases**

| LEASE\_NO | LESSOR | LESSEE | LEASE\_DATE | PRIMARY\_TERM\_END | ROYALTY | STATUS | EXPIRED\_ON |
|---|---|---|---|---|---|---|---|
| L-0071 | H. Zaragoza et al | Cotulla Draw Exploration | 2007-05-01 | 2012-05-01 | 3/16 | EXPIRED | 2012-05-01 |
| L-0079 | E. Ruiz et al | Cotulla Draw Exploration | 2008-02-11 | 2013-02-11 | 3/16 | EXPIRED | 2013-02-11 |
| L-0088 | Tarpley Mineral Trust | Frio Fork Operating, LLC | 2008-11-03 | 2011-11-03 | 1/4 | HBP |   |
| L-0089 | Tarpley Mineral Trust | Frio Fork Operating, LLC | 2008-11-03 | 2011-11-03 | 1/5 | HBP |   |
| L-0112 | M. E. Kothmann et al | Ranchero Eagle Operating, LLC | 2011-06-14 | 2014-06-14 | 1/4 | HBP |   |
| L-0113 | Kothmann Land &amp; Minerals, LP | Ranchero Eagle Operating, LLC | 2011-06-14 | 2014-06-14 | 1/4 | HBP |   |
| L-0127 | Pruski Cattle Company, Inc. | Ranchero Eagle Operating, LLC | 2012-03-02 | 2015-03-02 | 0.225 | HBP |   |
| L-0128 | Kothmann Land &amp; Minerals, LP | Ranchero Eagle Operating, LLC | 2012-03-09 | 2015-03-09 | 1/4 | HBP |   |
| L-0129 | Pruski Cattle Company, Inc. et al | Tres Hermanas Energy, LLC | 2012-08-08 | 2015-08-08 | 1/5 | HBP |   |
| L-0133 | Dell R. Haverty | Saltgrass Petroleum Co. | 2012-10-05 | 2015-10-05 | 1/5 | HBP |   |
| L-0136 | Kothmann / Pruski joint lease | Tres Hermanas Energy, LLC | 2013-01-30 | 2016-01-30 | 1/4 | HBP |   |
| L-0140 | H. Zaragoza et al | Frio Fork Operating, LLC | 2013-08-20 | 2016-08-20 | 0.22 | HBP |   |
| L-0141 | Zaragoza-Ruiz Minerals, LLC | Frio Fork Operating, LLC | 2013-08-20 | 2016-08-20 | 1/4 | HBP |   |
| L-0150 | Dell R. Haverty | Saltgrass Petroleum Co. | 2014-04-22 | 2017-04-22 | 1/4 | HBP |   |
| L-0151 | Cibolo Valley Children's Foundation | Saltgrass Petroleum Co. | 2014-04-22 | 2017-04-22 | 1/4 | HBP |   |
| L-0158 | E. Ruiz et al | Frio Fork Operating, LLC | 2014-11-19 | 2017-11-19 | 1/4 | HBP |   |
| L-0166 | Lindqvist 2012 GST Trusts A and B | Saltgrass Petroleum Co. | 2015-07-15 | 2018-07-15 | 1/4 | HBP |   |
| L-0167 | Dell R. Haverty | Saltgrass Petroleum Co. | 2015-07-28 | 2018-07-28 | 1/4 | HBP |   |
| L-0170 | H. Zaragoza et al | Tres Hermanas Energy, LLC | 2016-02-25 | 2019-02-25 | 1/4 | HBP |   |
| L-0172 | Cibolo Valley Children's Foundation et al | Ranchero Eagle Operating, LLC | 2016-10-10 | 2019-10-10 | 3/16 | HBP |   |
| L-0181 | Zaragoza-Ruiz Minerals, LLC | Cotulla Draw Exploration | 2021-03-15 | 2024-03-15 | 1/4 | EXPIRED | 2024-03-15 |

**Sheet: ORRI**

| ASSIGN\_NO | OWNER\_NO | PROP\_NO | NET\_DECIMAL | EFF\_FROM | EFF\_TO | REMARKS |
|---|---|---|---|---|---|---|
| A-2016-022 | 1060 | 2007 | 0.005 | 2017-01-01 | 2025-07-31 | Ends with partial release of L-0166 depths, rel. rec. 7/31/2025 |
| A-2025-031 | 1041 | 2002 | 0.01 | 2025-10-01 |   | Wellbore assignment, Pruski Unit 1H, 2H and 4H only |

## owner\_master.csv

[Open the file](inputs/owner_master.csv) · CSV table, 2 KB

| OWNER\_NO | OWNER\_NAME | ENTITY\_TYPE | TAX\_ID | CLIENT\_GRP | CLIENT\_NAME | ADDR | CITY | ST | ZIP | TRUSTEE | STATUS | DATE\_ADDED |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1001 | Marjorie E. Kothmann | INDIVIDUAL | T-0001 | C01 | Kothmann Family | 118 Geneseo Rd | San Antonio | TX | 78209 |   | A | 2014-03-11 |
| 1002 | Marjorie E. Kothmann Revocable Living Trust | TRUST | T-0001 | C01 | Kothmann Family | 118 Geneseo Rd | San Antonio | TX | 78209 | Marjorie E. Kothmann | A | 2016-08-02 |
| 1003 | Kothmann Children's Trust | TRUST | T-0002 | C01 | Kothmann Family | 118 Geneseo Rd | San Antonio | TX | 78209 | Alamo Crescent Trust Co. | A | 2016-08-02 |
| 1004 | Kothmann Land &amp; Minerals, LP | PARTNERSHIP | T-0003 | C01 | Kothmann Family | PO Box 6114 | San Antonio | TX | 78209 |   | A | 2014-03-11 |
| 1010 | Zaragoza-Ruiz Minerals, LLC | LLC | T-0004 | C02 | Zaragoza-Ruiz Family | 2207 Fredericksburg Rd Ste 4 | San Antonio | TX | 78201 |   | A | 2015-01-20 |
| 1011 | Hector Zaragoza | INDIVIDUAL | T-0005 | C02 | Zaragoza-Ruiz Family | 414 Hollywood Ave | San Antonio | TX | 78212 |   | A | 2015-01-20 |
| 1012 | Elena Ruiz | INDIVIDUAL | T-0006 | C02 | Zaragoza-Ruiz Family | 9 Campanile Ct | Laredo | TX | 78041 |   | A | 2015-01-20 |
| 1020 | Estate of Dell R. Haverty | ESTATE | T-0007 | C03 | Haverty Heirs | c/o Grant Haverty, 5310 FM 766 | Cuero | TX | 77954 | Grant Haverty, Indep. Executor | A | 2023-04-17 |
| 1021 | Grant Haverty | INDIVIDUAL | T-0008 | C03 | Haverty Heirs | 5310 FM 766 | Cuero | TX | 77954 |   | A | 2025-11-12 |
| 1022 | Susan Haverty Boyle | INDIVIDUAL | T-0009 | C03 | Haverty Heirs | 77 Wickford Way | Boerne | TX | 78006 |   | A | 2025-11-12 |
| 1023 | Thomas Haverty | INDIVIDUAL | T-0010 | C03 | Haverty Heirs | 1809 Garden St Unit B | Austin | TX | 78702 |   | A | 2025-11-12 |
| 1030 | Cibolo Valley Children's Foundation | CHARITY | T-0011 | C04 | Cibolo Valley Children's Foundation | 600 Main St Ste 210 | Schertz | TX | 78154 |   | A | 2018-06-05 |
| 1040 | Pruski Cattle Company, Inc. | CORP | T-0012 | C05 | Pruski | 4471 FM 81 | Panna Maria | TX | 78144 |   | A | 2017-02-28 |
| 1041 | Pruski Royalty Partners, Ltd. | PARTNERSHIP | T-0013 | C05 | Pruski | 4471 FM 81 | Panna Maria | TX | 78144 |   | A | 2017-02-28 |
| 1050 | Lindqvist 2012 GST Trust A | TRUST | T-0014 | C06 | Lindqvist Trusts | PO Box 17720 | San Antonio | TX | 78217 | Alamo Crescent Trust Co. | A | 2019-09-30 |
| 1051 | Lindqvist 2012 GST Trust B | TRUST | T-0015 | C06 | Lindqvist Trusts | PO Box 17720 | San Antonio | TX | 78217 | Alamo Crescent Trust Co. | A | 2019-09-30 |
| 1060 | Tarpley Mineral Trust | TRUST | T-0016 | C07 | Tarpley | 12 Mill Race | New Braunfels | TX | 78130 | Roy D. Tarpley | A | 2020-01-14 |

## payor\_xref.xlsx

[Open the file](inputs/payor_xref.xlsx) · Excel workbook, 16 KB

**Sheet: Payors**

| PAYOR\_CD | PAYOR\_NAME | PAYS | OWNER\_RELATIONS\_PHONE |
|---|---|---|---|
| RE | Ranchero Eagle Operating, LLC | All products | (210) 555-0140 |
| SG | Saltgrass Petroleum Co. | All products | (210) 555-0147 |
| TH | Tres Hermanas Energy, LLC | Production through 8/2025 | (210) 555-0154 |
| NP | Nopalito Resources Corp. | All products | (210) 555-0161 |
| GB | Gulf Bend Crude Marketing, LP | Oil only, as first purchaser | (210) 555-0168 |
| FF | Frio Fork Operating, LLC | All products | (210) 555-0175 |

**Sheet: Owner\_Xref**

| PAYOR\_CD | PAYOR\_OWNER\_NO | OWNER\_NO | SETUP\_STATUS | W9\_ON\_FILE |
|---|---|---|---|---|
| RE | 004417 | 1001 | PAY | Y |
| RE | 004418 | 1002 | PAY | Y |
| RE | 004419 | 1003 | PAY | Y |
| RE | 003902 | 1004 | PAY | Y |
| RE | 005120 | 1040 | PAY | Y |
| RE | 011873 | 1041 | SUSPENSE | Y |
| RE | 007711 | 1030 | PAY | Y |
| RE | 008206 | 1051 | PAY | Y |
| SG | HAVE001 | 1020 | PAY | Y |
| SG | HAVE014 | 1021 | PAY | N |
| SG | HAVE015 | 1022 | PAY | Y |
| SG | HAVE016 | 1023 | PAY | Y |
| SG | CIBO002 | 1030 | PAY | Y |
| SG | LIND011 | 1050 | PAY | Y |
| SG | LIND012 | 1051 | PAY | Y |
| SG | TARP003 | 1060 | PAY | Y |
| FF | 10233 | 1010 | PAY | Y |
| FF | 10234 | 1011 | PAY | Y |
| FF | 10235 | 1012 | PAY | Y |
| FF | 09118 | 1060 | PAY | Y |
| TH | 10231 | 1002 | PAY | Y |
| TH | 10233 | 1004 | PAY | Y |
| TH | 10240 | 1041 | PAY | Y |
| TH | 10234 | 1040 | PAY | Y |
| TH | 10266 | 1060 | PAY | Y |
| TH | 10301 | 1011 | PAY | Y |
| TH | 10302 | 1012 | PAY | Y |
| NP | 2000018843 | 1002 | PAY | Y |
| NP | 2000018844 | 1004 | PAY | Y |
| NP | 2000018845 | 1041 | PAY | Y |
| NP | 2000018846 | 1040 | PAY | Y |
| NP | 2000018847 | 1060 | PAY | Y |
| NP | 2000018848 | 1011 | PAY | Y |
| NP | 2000018849 | 1012 | PAY | Y |
| NP | 2000011206 | 1020 | PAY | Y |
| NP | 2000011207 | 1050 | PAY | Y |
| NP | 2000011208 | 1051 | PAY | Y |
| GB | 71150 | 1002 | PAY | Y |
| GB | 71151 | 1004 | PAY | Y |
| GB | 71152 | 1041 | PAY | Y |

**Sheet: Property\_Xref**

| PAYOR\_CD | PAYOR\_PROP\_NO | PAYOR\_PROP\_NM | PROP\_NO | PRODUCTS | FROM\_PROD\_MO | TO\_PROD\_MO |
|---|---|---|---|---|---|---|
| RE | 1187-01 | KOTHMANN UT | 2001 | ALL |   |   |
| RE | 1203-01 | PRUSKI UT | 2002 | ALL |   |   |
| RE | 1466-01 | CIBOLO UT | 2010 | ALL |   |   |
| RE | 1187-07 | KOTHMANN-PRUSKI ALLOC 1H | 2017 | ALL | 2025-03 |   |
| SG | 40117 | HAVERTY RANCH UNIT | 2005 | ALL |   |   |
| SG | 40233 | BOEHM-HAVERTY UNIT | 2006 | ALL |   |   |
| SG | 40301 | LINDQVIST UNIT | 2007 | ALL |   |   |
| FF | 7701 | ZARAGOZA A U | 2003 | ALL |   |   |
| FF | 7702 | ZARAGOZA B U | 2004 | ALL |   |   |
| FF | 5510 | TARPLEY GU 1 #1 | 2008 | ALL |   |   |
| FF | 5531 | TARPLEY GU 2 #1 | 2009 | ALL |   |   |
| FF | 7740 | SAN MIGUEL U | 2011 | ALL |   |   |
| FF | 5512 | TARPLEY GU 1 #2 | 2015 | ALL |   |   |
| TH | 3305 | ECLETO CREEK UNIT OIL | 2012 | GAS, NGL |   | 2025-08 |
| TH | 3290 | LAS ANIMAS UNIT OIL | 2013 | ALL |   | 2025-08 |
| TH | 3412 | NUECES BLUFF UNIT OIL | 2014 | ALL |   | 2025-08 |
| NP | 40117 | Ecleto Creek Unit | 2012 | GAS, NGL | 2025-09 |   |
| NP | 40118 | Las Animas Unit | 2013 | ALL | 2025-09 |   |
| NP | 40119 | Nueces Bluff Unit | 2014 | ALL | 2025-09 |   |
| NP | 38820 | Lindqvist Unit B #1 | 2016 | ALL |   |   |
| GB | L-8842 | ECLETO CREEK UNIT TB | 2012 | OIL |   |   |

**Sheet: Division\_Orders**

| DO\_NO | PAYOR\_CD | PAYOR\_OWNER\_NO | PAYOR\_PROP\_NO | INT\_TYPE | DO\_DECIMAL | EFF\_DATE | STATUS | SIGNED\_DT | SIGNED\_BY |
|---|---|---|---|---|---|---|---|---|---|
| DO-RE-0001 | RE | 004417 | 1187-01 | RI | 0.0156 | 2012-09-01 | SIGNED | 2012-11-10 | CBMM as agent |
| DO-RE-0002 | RE | 004418 | 1187-01 | RI | 0.0467 | 2016-08-01 | SIGNED | 2016-09-19 | CBMM as agent |
| DO-RE-0003 | RE | 004419 | 1187-01 | RI | 0.0233 | 2016-08-01 | SIGNED | 2016-09-19 | CBMM as agent |
| DO-RE-0004 | RE | 003902 | 1187-01 | RI | 0.0591 | 2012-09-01 | SIGNED | 2012-11-16 | CBMM as agent |
| DO-RE-0005 | RE | 003902 | 1203-01 | RI | 0.0172 | 2013-06-01 | SIGNED | 2013-08-03 | CBMM as agent |
| DO-RE-0006 | RE | 005120 | 1203-01 | RI | 0.0248 | 2013-06-01 | SIGNED | 2013-08-11 | CBMM as agent |
| DO-FF-0007 | FF | 10233 | 7701 | RI | 0.0391 | 2014-11-01 | SIGNED | 2015-01-14 | CBMM as agent |
| DO-FF-0008 | FF | 10234 | 7701 | RI | 0.0112 | 2014-11-01 | SIGNED | 2015-01-11 | CBMM as agent |
| DO-FF-0009 | FF | 10235 | 7701 | RI | 0.0154 | 2014-11-01 | SIGNED | 2015-01-08 | CBMM as agent |
| DO-FF-0010 | FF | 10233 | 7702 | RI | 0.0257 | 2015-01-01 | SIGNED | 2015-03-12 | CBMM as agent |
| DO-FF-0011 | FF | 10235 | 7702 | RI | 0.0064 | 2015-01-01 | SIGNED | 2015-03-23 | CBMM as agent |
| DO-SG-0012 | SG | HAVE001 | 40117 | 01 | 0.0146 | 2023-05-01 | CLOSED | 2023-06-30 | CBMM as agent |
| DO-SG-0013 | SG | HAVE014 | 40117 | 01 | 0.0049 | 2025-06-01 | SIGNED | 2025-11-24 | Owner |
| DO-SG-0014 | SG | HAVE015 | 40117 | 01 | 0.0049 | 2025-06-01 | SIGNED | 2025-11-24 | Owner |
| DO-SG-0015 | SG | HAVE016 | 40117 | 01 | 0.0049 | 2025-06-01 | SIGNED | 2025-11-24 | Owner |
| DO-SG-0016 | SG | HAVE001 | 40233 | 01 | 0.011 | 2023-05-01 | CLOSED | 2023-06-30 | CBMM as agent |
| DO-SG-0017 | SG | HAVE014 | 40233 | 01 | 0.0037 | 2025-06-01 | SIGNED | 2025-11-24 | Owner |
| DO-SG-0018 | SG | HAVE015 | 40233 | 01 | 0.0037 | 2025-06-01 | SIGNED | 2025-11-24 | Owner |
| DO-SG-0019 | SG | HAVE016 | 40233 | 01 | 0.0037 | 2025-06-01 | SIGNED | 2025-11-24 | Owner |
| DO-SG-0020 | SG | CIBO002 | 40233 | 01 | 0.011 | 2015-08-01 | SIGNED | 2015-10-24 | CBMM as agent |
| DO-SG-0021 | SG | HAVE001 | 40301 | 01 | 0.0535 | 2016-10-01 | SIGNED | 2016-12-03 | CBMM as agent |
| DO-SG-0022 | SG | LIND011 | 40301 | 01 | 0.0344 | 2016-10-01 | SIGNED | 2016-12-23 | CBMM as agent |
| DO-SG-0023 | SG | LIND012 | 40301 | 01 | 0.0344 | 2016-10-01 | SIGNED | 2016-12-14 | CBMM as agent |
| DO-FF-0024 | FF | 09118 | 5510 | RI | 0.0312 | 2010-01-01 | SIGNED | 2010-03-16 | CBMM as agent |
| DO-FF-0025 | FF | 09118 | 5531 | RI | 0.0371 | 2010-05-01 | SIGNED | 2010-07-24 | CBMM as agent |
| DO-RE-0026 | RE | 007711 | 1466-01 | RI | 0.0469 | 2017-12-01 | SUPERSEDED | 2018-02-17 | CBMM as agent |
| DO-RE-0027 | RE | 007711 | 1466-01 | RI | 0.0415 | 2025-06-01 | SIGNED | 2025-07-17 | Owner |
| DO-RE-0028 | RE | 008206 | 1466-01 | RI | 0.0234 | 2017-12-01 | SUPERSEDED | 2018-02-14 | CBMM as agent |
| DO-RE-0029 | RE | 008206 | 1466-01 | RI | 0.0207 | 2025-06-01 | SIGNED | 2025-07-13 | Owner |
| DO-FF-0030 | FF | 10233 | 7740 | RI | 0.0156 | 2016-01-01 | SIGNED | 2016-03-15 | CBMM as agent |
| DO-FF-0031 | FF | 10235 | 7740 | RI | 0.0052 | 2016-01-01 | SIGNED | 2016-03-26 | CBMM as agent |
| DO-GB-0032 | GB | 71150 | L-8842 | ROY | 0.0082 | 2016-08-01 | SIGNED | 2016-09-19 | CBMM as agent |
| DO-NP-0033 | NP | 2000018843 | 40117 | RI | 0.0082 | 2025-09-01 | SIGNED | 2025-10-03 | CBMM as agent |
| DO-TH-0034 | TH | 10231 | 3305 | R | 0.0082 | 2016-08-01 | SIGNED | 2016-09-19 | CBMM as agent |
| DO-GB-0035 | GB | 71151 | L-8842 | ROY | 0.0165 | 2014-05-01 | SIGNED | 2014-07-07 | CBMM as agent |
| DO-NP-0036 | NP | 2000018844 | 40117 | RI | 0.0165 | 2025-09-01 | SIGNED | 2025-10-05 | CBMM as agent |
| DO-TH-0037 | TH | 10233 | 3305 | R | 0.0165 | 2014-05-01 | SIGNED | 2014-07-15 | CBMM as agent |
| DO-GB-0038 | GB | 71152 | L-8842 | ROY | 0.033 | 2014-05-01 | SIGNED | 2014-07-22 | CBMM as agent |
| DO-NP-0039 | NP | 2000018845 | 40117 | RI | 0.033 | 2025-09-01 | SIGNED | 2025-10-05 | CBMM as agent |
| DO-TH-0040 | TH | 10240 | 3305 | R | 0.033 | 2014-05-01 | SIGNED | 2014-07-07 | CBMM as agent |
| DO-NP-0041 | NP | 2000018846 | 40118 | RI | 0.0199 | 2025-09-01 | SIGNED | 2025-10-02 | CBMM as agent |
| DO-TH-0042 | TH | 10234 | 3290 | R | 0.0199 | 2013-10-01 | SIGNED | 2013-12-14 | CBMM as agent |
| DO-NP-0043 | NP | 2000018847 | 40118 | RI | 0.0066 | 2025-09-01 | SIGNED | 2025-10-02 | CBMM as agent |
| DO-TH-0044 | TH | 10266 | 3290 | R | 0.0066 | 2013-10-01 | SIGNED | 2013-12-10 | CBMM as agent |
| DO-NP-0045 | NP | 2000018848 | 40119 | RI | 0.0095 | 2025-09-01 | SIGNED | 2025-10-01 | CBMM as agent |
| DO-TH-0046 | TH | 10301 | 3412 | R | 0.0095 | 2017-04-01 | SIGNED | 2017-06-04 | CBMM as agent |
| DO-NP-0047 | NP | 2000018849 | 40119 | RI | 0.0095 | 2025-09-01 | SIGNED | 2025-10-02 | CBMM as agent |
| DO-TH-0048 | TH | 10302 | 3412 | R | 0.0095 | 2017-04-01 | SIGNED | 2017-06-22 | CBMM as agent |
| DO-FF-0049 | FF | 09118 | 5512 | RI | 0.0312 | 2013-03-01 | SIGNED | 2013-05-23 | CBMM as agent |
| DO-NP-0050 | NP | 2000011206 | 38820 | RI | 0.0535 | 2018-07-01 | SIGNED | 2018-09-18 | CBMM as agent |
| DO-NP-0051 | NP | 2000011207 | 38820 | RI | 0.0344 | 2018-07-01 | SIGNED | 2018-09-26 | CBMM as agent |
| DO-NP-0052 | NP | 2000011208 | 38820 | RI | 0.0344 | 2018-07-01 | SIGNED | 2018-09-13 | CBMM as agent |
| DO-RE-0053 | RE | 004417 | 1187-07 | RI | 0.0091 | 2025-03-01 | SIGNED | 2025-05-22 | CBMM as agent |
| DO-RE-0054 | RE | 004418 | 1187-07 | RI | 0.0272 | 2025-03-01 | SIGNED | 2025-05-24 | CBMM as agent |
| DO-RE-0055 | RE | 004419 | 1187-07 | RI | 0.0136 | 2025-03-01 | SIGNED | 2025-05-22 | CBMM as agent |
| DO-RE-0056 | RE | 003902 | 1187-07 | RI | 0.0416 | 2025-03-01 | SIGNED | 2025-05-14 | CBMM as agent |
| DO-RE-0057 | RE | 005120 | 1187-07 | RI | 0.0104 | 2025-03-01 | SIGNED | 2025-05-27 | CBMM as agent |
| DO-SG-0058 | SG | TARP003 | 40301 | 03 | 0.005 | 2017-01-01 | CLOSED | 2017-02-21 | CBMM as agent |
| DO-RE-0059 | RE | 011873 | 1203-01 | OR | 0.01 | 2025-10-01 | SENT |   |   |

**Sheet: Product\_Codes**

| PAYOR\_CD | PROD\_CD | PAYOR\_DESCRIPTION |
|---|---|---|
| RE | 100 | Crude oil |
| RE | 200 | Gas |
| RE | 300 | Condensate |
| RE | 400 | Plant products (NGL) |
| SG | 100 | Crude oil |
| SG | 200 | Condensate |
| SG | 204 | Residue gas |
| SG | 300 | NGL |
| SG | BWH | Backup withholding |
| TH | 01 | Oil |
| TH | 02 | Gas |
| TH | 03 | NGL |
| NP | 100 | Oil |
| NP | 200 | Gas |
| NP | 300 | Natural gas liquids |
| NP | 400 | Helium / other |
| GB | 1 | Crude |
| GB | 2 | Condensate |
| FF | O | Oil |
| FF | C | Condensate |
| FF | G | Gas (MMBtu basis) |
| FF | P | Products |

**Sheet: Deduct\_Codes**

| PAYOR\_CD | DED\_CD | PAYOR\_DESCRIPTION |
|---|---|---|
| RE | SEV | State severance tax |
| RE | GTH | Gathering / processing |
| RE | TRN | Transportation |
| SG | 01 | State severance tax |
| SG | 17 | Gathering / processing |
| SG | 22 | Transportation |
| TH | TX | State severance tax |
| TH | GA | Gathering / processing |
| TH | TR | Transportation |
| NP | SEV | State severance tax |
| NP | GPT | Gathering / processing |
| NP | TRN | Transportation |
| GB | ST | State severance tax |
| GB | TK | Trucking |
| FF | T1 | State severance tax |
| FF | D1 | Gathering / processing |
| FF | D2 | Transportation |

**Sheet: Int\_Type\_Codes**

| PAYOR\_CD | INT\_TYPE | MEANING |
|---|---|---|
| RE | RI | Royalty interest |
| RE | OR | Overriding royalty |
| SG | 01 | Royalty interest |
| SG | 03 | Overriding royalty |
| TH | R | Royalty interest |
| TH | O | Overriding royalty |
| NP | RI | Royalty interest |
| NP | ORRI | Overriding royalty |
| GB | ROY | Royalty interest |
| GB | ORR | Overriding royalty |
| FF | RI | Royalty interest |
| FF | OR | Overriding royalty |
