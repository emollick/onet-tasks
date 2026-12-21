# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Royalty\_Revenue\_Diagram.pdf

[Open the file](output/Royalty_Revenue_Diagram.pdf) · PDF, 12 KB

```
LEASE
A lease and its royalty
PK
LEASE_ID
NK
LEASE_NO
HAS ROYALTY_FRC
LEASE_COVERAGE
Which lease covers whose share
PK
LEASE_COVERAGE_ID
NK
TRACT_OWNERSHIP_ID +
LEASE_ID
FK
TRACT_OWNERSHIP_ID,
LEASE_ID
CLIENT
Who we report to
PK
CLIENT_ID
NK
CLIENT_NO
TAX_IDENTITY
RESTRICTED
Only Tax sees this
PK
TAX_IDENTITY_ID
NK
TAX_ID_NO
TRACT
A piece of land
PK
TRACT_ID
NK
TRACT_NO
TRACT_OWNERSHIP
1
Who owns the minerals, and since when
PK
TRACT_OWNERSHIP_ID
NK
TRACT_ID + OWNER_ID +
EFF_FROM_DT
FK
TRACT_ID, OWNER_ID
HAS MINERAL_FRC
OWNER
Who holds title
PK
OWNER_ID
NK
OWNER_NO
FK
CLIENT_ID, TAX_IDENTITY_ID
PAYOR_OWNER
The payor's number for our owner
PK
PAYOR_OWNER_ID
NK
COMPANY_ID +
PAYOR_OWNER_NO
FK
COMPANY_ID, OWNER_ID
REVENUE_CHECK
The money that came in
PK
REVENUE_CHECK_ID
NK
COMPANY_ID + CHECK_NO
FK
COMPANY_ID,
PAYOR_OWNER_ID,
REISSUE_OF_CHECK_ID
HAS CHECK_AMT, CHECK_DT
UNIT_TRACT
Acres a tract puts in a unit
PK
UNIT_TRACT_ID
NK
UNIT_ID + TRACT_ID +
EFF_FROM_DT
FK
UNIT_ID, TRACT_ID
HAS CONTRIB_AC
ORRI_ASSIGNMENT
An override and who holds it
PK
ORRI_ASSIGNMENT_ID
NK
ASSIGN_NO
FK
OWNER_ID, PROPERTY_ID
HAS ORRI_FRC
DECK_INTEREST
2
Our record of the decimal, then and now
PK
DECK_INTEREST_ID
NK
OWNER_ID + PROPERTY_ID +
INT_TYPE_CD + EFF_FROM_DT +
RECORDED_FROM_TS
FK
OWNER_ID, PROPERTY_ID
HAS DECK_FRC
DIVISION_ORDER
3
The decimal that was signed
PK
DIVISION_ORDER_ID
NK
DIV_ORDER_NO
FK
PAYOR_OWNER_ID,
PAYOR_PROPERTY_ID
HAS DIV_ORDER_FRC
REVENUE_LINE
4
What the stub says, line by line
PK
REVENUE_LINE_ID
NK
REVENUE_CHECK_ID + LINE_NO
FK
REVENUE_CHECK_ID,
PAYOR_PROPERTY_ID
HAS GROSS_VOL, PAID_FRC,
GROSS_VAL_AMT
UNIT
A pooled unit
PK
UNIT_ID
NK
UNIT_NO
PROPERTY_UNIT
Splits a well that crosses units
PK
PROPERTY_UNIT_ID
NK
PROPERTY_ID + UNIT_ID
FK
PROPERTY_ID, UNIT_ID
HAS ALLOC_FRC
PROPERTY
One RRC lease or gas well, for life
PK
PROPERTY_ID
NK
PROP_NO
PAYOR_PROPERTY
The payor's number for our property
PK
PAYOR_PROPERTY_ID
NK
COMPANY_ID + PAYOR_PROP_NO
FK
COMPANY_ID, PROPERTY_ID
LINE_DEDUCTION
Tax and costs taken out
PK
LINE_DEDUCTION_ID
NK
REVENUE_LINE_ID + DEDUCT_CD
FK
REVENUE_LINE_ID
UNIT_VERSION
Unit acreage, by amendment
PK
UNIT_VERSION_ID
NK
UNIT_ID + EFF_FROM_DT
FK
UNIT_ID
HAS UNIT_AC
WELL
One wellbore, however many laterals
PK
WELL_ID
NK
API_NO
FK
PROPERTY_ID
PROPERTY_OPERATOR
Who ran it, from when to when
PK
PROPERTY_OPERATOR_ID
NK
PROPERTY_ID + EFF_FROM_DT
FK
PROPERTY_ID, COMPANY_ID
COMPANY
Operator, payor, or both
PK
COMPANY_ID
NK
COMPANY_NO
covers
is leased by
is owned
through
contributes
takes in
is sized by
receives
reports for
is credited with
is shared out in
is operated during
operates during
numbers
is covered by
is asked to sign
is explained by
is reduced by
holds title by
is assigned
is burdened by
is split among
produces from
is used by
is paid through
is known to
payors as
receives
sets up
earns
issues
is reissued as
Royalty and revenue: logical data model
Calaveras Bend Mineral Management, LLC.  23 entities, 30 relationships.  Read with the Model Dictionary, form CB-DM-02A.
Version 1.0, for review April 28, 2026
Dated April 24, 2026.  Standard CB-DM-02, section 7
Four decimals, four names
1 Entitled. Worked out, not stored: tract acres / unit acres x
mineral share x lease royalty x well split, or the override.
The test for the others.
2 DECK_FRC. What our books say.
3 DIV_ORDER_FRC. What was signed.
4 PAID_FRC. What the stub used.
Barrels
GROSS_VOL on REVENUE_LINE is the full 8/8ths,
repeated on every owner's stub. Net one owner's
lines and take the figure once. Never add owners.
Legend
Land
Division Orders
Revenue Accounting
Tax and Trust Reporting
Color shows which department owns the data.
exactly one
none or one
one or more
none, one or more
The symbol beside a box says how many of that box go with one row at the other end of the line.
The words on a line read from the single-bar end (parent) to the crow's foot end (child).
PK
primary key: a number the system assigns
NK
natural key: what makes a row one of a kind in the business
FK
foreign key: points to another box.   HAS: a few other elements
```

## Royalty\_Revenue\_Dictionary.xlsx

[Open the file](output/Royalty_Revenue_Dictionary.xlsx) · Excel workbook, 99 KB

**Sheet: Cover**

| Calaveras Bend Mineral Management, LLC |   |   |   |
|---|---|---|---|
| Model Dictionary |   |   |   |
| Form CB-DM-02A rev 4. Use with CB-DM-02. |   |   |   |
| Subject area | Royalty and revenue |   |   |
| Model version | 1.0, for review |   |   |
| Prepared by |   |   |   |
| Date | April 24, 2026 |   |   |
| Sponsor | Lauren Stewart |   |   |
| Sample used (files, as-of date) | check\_register.csv, check\_stub\_detail.csv, owner\_master.csv, interest\_deck.csv, deck\_change\_log.csv, land\_master.xlsx, payor\_xref.xlsx. Checks dated January 2025 to March 2026. Land, deck and cross-reference records as of March 31, 2026. |   |   |
| Number of entities | 23 |   |   |
| Number of elements | 135 |   |   |
| Number of exceptions requested | 4 |   |   |
| Uses covered | U01 to U08, all answered from the sample |   |   |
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
| CLIENT | One row is one client family, foundation or group that we manage minerals for and report to. | The party we have a management agreement with. A client can have several owners: individuals, trusts, partnerships and an estate. | CLIENT\_ID | CLIENT\_NO | 7 / 0 | None. A wrong row is corrected; nothing is deleted once used. | Division Orders (B. Kelley) | Confidential | Cash (U01) and acres (U07) are reported at this level. |
| OWNER | One row is one person, trust, estate or company that holds title to minerals or a royalty in its own name. | A legal owner of record. Two owners can share one tax ID, so the owner and the tax ID are kept apart. | OWNER\_ID | OWNER\_NO | 17 / 0 | None. When title passes to someone else, a new owner row is added and the old one stays. | Division Orders (B. Kelley) | Confidential | Decision: an owner is not a tax ID. Marjorie Kothmann (1001) and her revocable trust (1002) hold separate title and separate decimals under one tax ID (17 owners, 16 tax IDs). Assumed: if an owner is given a new tax ID, a new owner number is opened, so past tax years do not move. |
| TAX\_IDENTITY | One row is one tax identification number that payors report income under. | A taxpayer number, held alone so that access to it can be granted separately from everything else about the owner. | TAX\_IDENTITY\_ID | TAX\_ID\_NO | 16 / 0 | None. A wrong row is corrected; nothing is deleted once used. | Tax and Trust Reporting (P. Jensen) | Restricted | Required by CB-DM-02, 6.1. Other entities hold only TAX\_IDENTITY\_ID, which discloses nothing. The sample holds tokens, not real numbers. |
| COMPANY | One row is one oil and gas company that runs wells, writes us checks, or does both. | A company we deal with as operator of record, as payor, or as both. Held once, whichever part it plays. | COMPANY\_ID | COMPANY\_NO | 6 / 0 | None. A wrong row is corrected; nothing is deleted once used. | Division Orders (B. Kelley) | Internal | Operator and payor are separate roles. Ecleto Creek oil is run by Nopalito and paid by Gulf Bend, which operates nothing in the sample. |
| PROPERTY | One row is one producing property: one Railroad Commission oil lease or gas well, whoever runs it. | The level at which production is reported, decimals are set and checks are paid. It keeps our number for life, through any change of operator, payor or payor numbering. | PROPERTY\_ID | PROP\_NO | 17 / 0 | On PROPERTY\_OPERATOR and PAYOR\_PROPERTY. The property itself does not change when they do. | Land (L. Hernandez) | Internal | Decision: the key is our own number, not the Railroad Commission number. RRC number 17423 belongs to San Miguel (district 01) and to Ecleto Creek (district 02): 17 rows, 1 duplicate. District + type + number has no duplicates (17 / 0) and is kept as the second way to find a property. |
| PROPERTY\_OPERATOR | One row is one company being operator of record for one property over one stretch of time. | Who the Railroad Commission shows as running the property, and from when to when. | PROPERTY\_OPERATOR\_ID | PROPERTY\_ID + EFF\_FROM\_DT | 20 / 0 | EFF\_FROM\_DT, EFF\_TO\_DT. Old rows are closed, not deleted. | Land (L. Hernandez) | Internal | Three properties passed from Tres Hermanas to Nopalito on September 1, 2025. Assumed: the operator shown ran the property from first production unless a change is noted in the land remarks. |
| WELL | One row is one drilled well, however many laterals it has. | A physical wellbore, identified by the first ten digits of its API number. | WELL\_ID | API\_NO | 36 / 0 | None. First production and plugging are events in the life of one well. | Land (L. Hernandez) | Internal | Boehm-Haverty 2H and Las Animas 1H each have two laterals and two 14-digit API numbers but are one well each. The allocation well is listed twice in the land file, once per unit. 39 land rows become 36 wells. |
| UNIT | One row is one pooled unit. | A block of land joined together so that everyone in it shares production by acreage. | UNIT\_ID | UNIT\_NO | 14 / 0 | On UNIT\_VERSION. | Land (L. Hernandez) | Internal | Unit U07 holds two properties (2007 and 2016) and U08 holds two (2008 and 2015). "A unit is a property" does not hold: 14 units, 17 properties. |
| UNIT\_VERSION | One row is one recorded size of a pooled unit, from the original designation or from an amendment. | The unit acreage in force over a stretch of time and the county record that set it. | UNIT\_VERSION\_ID | UNIT\_ID + EFF\_FROM\_DT | 15 / 0 | EFF\_FROM\_DT, EFF\_TO\_DT. Old rows are closed, not deleted. | Land (L. Hernandez) | Internal | Cibolo Unit went from 580.00 to 655.42 acres on June 1, 2025. Every decimal in that unit fell with it. |
| PROPERTY\_UNIT | One row is the share of one property's production that belongs to one unit. | Connects properties to units. The share is 1 except for a well that crosses a unit line. | PROPERTY\_UNIT\_ID | PROPERTY\_ID + UNIT\_ID | 18 / 0 | None. A wrong row is corrected; nothing is deleted once used. | Land (L. Hernandez) | Internal | Kothmann-Pruski Alloc 1H is 58.2% Kothmann Unit and 41.8% Pruski Unit. Shares add to 1 for all 17 properties. Assumed: the split is the property's, because every well on a property has the same split (39 land rows, 0 exceptions). |
| TRACT | One row is one surveyed piece of land in which a client owns minerals. | A tract of land described by survey and abstract, with its full surface acreage. | TRACT\_ID | TRACT\_NO | 18 / 0 | None. A wrong row is corrected; nothing is deleted once used. | Land (L. Hernandez) | Internal | T-106 lies in two units. T-115 (Zavala County) lies in none. |
| UNIT\_TRACT | One row is the part of one tract that lies inside one pooled unit. | Connects tracts to units, with the acres the tract puts in. | UNIT\_TRACT\_ID | UNIT\_ID + TRACT\_ID + EFF\_FROM\_DT | 18 / 0 | EFF\_FROM\_DT, EFF\_TO\_DT. Old rows are closed, not deleted. | Land (L. Hernandez) | Internal | Only our clients' tracts are listed, so these acres do not add up to the unit. Assumed: the Cibolo amendment left T-112 at 290 acres; the land file has one figure for it. |
| TRACT\_OWNERSHIP | One row is one owner's share of the minerals under one tract, from the day title was received until it passed on. | Mineral title. This, not the deck, is where an entitled decimal starts. | TRACT\_OWNERSHIP\_ID | TRACT\_ID + OWNER\_ID + EFF\_FROM\_DT | 37 / 0 | EFF\_FROM\_DT, EFF\_TO\_DT. Old rows are closed, not deleted. | Land (L. Hernandez) | Internal | The land file repeats an owner every time a tract is leased again (43 rows). Title did not change, so those rows become one here (37) and the leases move to LEASE\_COVERAGE. Left as they were, adding the file up would count 410.675 net acres twice. |
| LEASE | One row is one oil and gas lease, from signing until it runs out. | A contract that sets the royalty share an owner is paid while it is in force. | LEASE\_ID | LEASE\_NO | 21 / 0 | EFF\_FROM\_DT, EFF\_TO\_DT. Old rows are closed, not deleted. | Land (L. Hernandez) | Internal | A lease held by production has no end date. Expired leases stay. |
| LEASE\_COVERAGE | One row is one lease covering one owner's share of one tract. | Connects mineral title to leases. A title row with no lease in force on a date is open on that date. | LEASE\_COVERAGE\_ID | TRACT\_OWNERSHIP\_ID + LEASE\_ID | 42 / 0 | Dates are those of the lease. | Land (L. Hernandez) | Internal | Resolves a many-to-many: one lease covers several owners, and one owner's share is leased again after the first lease ends. |
| ORRI\_ASSIGNMENT | One row is one recorded assignment of an overriding royalty in one property to one owner. | A royalty carved out of a lease. It depends on no acreage, so the recorded share is the entitled decimal. | ORRI\_ASSIGNMENT\_ID | ASSIGN\_NO | 2 / 0 | EFF\_FROM\_DT, EFF\_TO\_DT. Old rows are closed, not deleted. | Land (L. Hernandez) | Internal | A-2025-031 covers Pruski Unit wells 1H, 2H and 4H only. Those are all the wells on the property today. A new Pruski well would break the tie; see Exceptions\_Issues. |
| DECK\_INTEREST | One row is the decimal we had on record for one owner, property and interest type: the production it applied to and the time it stood on our books. | Our own record of an owner's share. Compare it with the entitled decimal (worked out from title) and the paid decimal (from the stub). Changing it adds a row; the earlier row is closed with the time of the change. | DECK\_INTEREST\_ID | OWNER\_ID + PROPERTY\_ID + INT\_TYPE\_CD + EFF\_FROM\_DT + RECORDED\_FROM\_TS | 58 / 0 | Two pairs. EFF\_FROM\_DT, EFF\_TO\_DT: production covered. RECORDED\_FROM\_TS, RECORDED\_TO\_TS: when we held it. Exception 1. | Division Orders (B. Kelley) | Internal | 58 rows rebuilt from 47 deck rows and 37 log entries, including 2 deleted entries. Between October 2 and 9, 2025 one owner had two live rows for the same share (1012 on 2003). Rule for build: one live row per owner, property, type and production date. |
| PAYOR\_OWNER | One row is the owner number one payor uses for one of our owners. | An owner's account at a payor, with whether it is being paid and whether the payor holds a W-9. | PAYOR\_OWNER\_ID | COMPANY\_ID + PAYOR\_OWNER\_NO | 40 / 0 | None. A wrong row is corrected; nothing is deleted once used. | Division Orders (B. Kelley) | Internal | Payors reuse each other's numbers: 10233 is Zaragoza-Ruiz Minerals at Frio Fork and Kothmann Land &amp; Minerals at Tres Hermanas. Number alone: 40 rows, 2 duplicates. |
| PAYOR\_PROPERTY | One row is the property number one payor uses for one of our properties. | Ties a payor's numbering to our property for the production months that payor used it. | PAYOR\_PROPERTY\_ID | COMPANY\_ID + PAYOR\_PROP\_NO | 21 / 0 | EFF\_FROM\_MO, EFF\_TO\_MO. | Division Orders (B. Kelley) | Internal | 40117 is Haverty Ranch at Saltgrass and Ecleto Creek at Nopalito. This is what keeps the Tres Hermanas and Nopalito halves of a property in one piece. |
| DIVISION\_ORDER | One row is one division order: the decimal a payor said it would use for one owner on one property. | A payor's statement of the owner's decimal, sent to be signed. It records what was agreed to be paid, which can be wrong. | DIVISION\_ORDER\_ID | DIV\_ORDER\_NO | 59 / 0 | EFF\_FROM\_DT, EFF\_TO\_DT. Old rows are closed, not deleted. | Division Orders (B. Kelley) | Internal | Payor owner and payor property belong to the same payor on every row (59 / 0). End dates for the 2 superseded and 3 closed orders come from the order or deck row that replaced them. |
| REVENUE\_CHECK | One row is one check or electronic payment from one payor to one owner. | Money received or voided. It is the record cash is counted from. | REVENUE\_CHECK\_ID | COMPANY\_ID + CHECK\_NO | 448 / 0 | None. A voided check stays, with its void date; a replacement is a new row that points back to it. | Revenue Accounting (C. Dixon) | Internal | Decision: a check number alone does not identify a check. In the sample, 50 check numbers were used by both Ranchero Eagle and Nopalito. Payor plus number has no duplicates. "A check belongs to one owner and one payor" holds (448 / 0). |
| REVENUE\_LINE | One row is one line of a check stub: one property, production month, product and interest type, as the payor stated it on that check. | What the payor says it is paying for, at full 8/8ths, and the decimal it used. Corrections arrive as new lines and are added, never written over the old ones. | REVENUE\_LINE\_ID | REVENUE\_CHECK\_ID + LINE\_NO | 1,775 / 0 | None. Lines are only ever added; the check date says when each was received. | Revenue Accounting (C. Dixon) | Internal | Decision: all lines are kept and reports show the net. Property, month and product do not identify a line: 16 pairs repeat on the same check (a minus line and its replacement). The stub file repeats a line once per deduction: 4,156 file rows are 1,775 stub lines plus 4 tax-withheld entries. |
| LINE\_DEDUCTION | One row is one tax or cost taken out of the owner's money on one stub line. | The owner's share of severance tax, gathering and processing, or transportation. | LINE\_DEDUCTION\_ID | REVENUE\_LINE\_ID + DEDUCT\_CD | 4,152 / 0 | None. Goes with its stub line. | Revenue Accounting (C. Dixon) | Internal | Needed to prove each check to the cent: owner gross, less these, less tax withheld, equals the check (448 / 0). |

**Sheet: Elements**

| Entity | Element | Definition | Domain class | Type | Required (Y/N) | Key (PK / NK / FK to) | Code set | Classification | Uses | Source file.column | Restrictions on use |
|---|---|---|---|---|---|---|---|---|---|---|---|
| CLIENT | CLIENT\_ID | System-assigned whole number that stands for one client. It has no meaning outside the database. | KEY | INTEGER | Y | PK |   | Internal | KEY | (assigned by the new system) |   |
| CLIENT | CLIENT\_NO | Identifier we give to a client family, foundation or group. | EXT\_NUMBER | VARCHAR(20) | Y | NK |   | Internal | U01, U07 | owner\_master.csv.CLIENT\_GRP |   |
| CLIENT | CLIENT\_NM | Name we use for the client on statements. It is not necessarily the name any owner holds title in. | NAME | VARCHAR(80) | Y |   |   | Confidential | U01, U07 | owner\_master.csv.CLIENT\_NAME |   |
| OWNER | OWNER\_ID | System-assigned whole number that stands for one owner. It has no meaning outside the database. | KEY | INTEGER | Y | PK |   | Internal | KEY | (assigned by the new system) |   |
| OWNER | OWNER\_NO | Identifier we give to a legal owner. Not the number a payor uses for the same owner. | EXT\_NUMBER | VARCHAR(20) | Y | NK |   | Internal | U04, U05, U06 | owner\_master.csv.OWNER\_NO |   |
| OWNER | OWNER\_NM | Name in which title is held, as it appears on deeds and checks. | NAME | VARCHAR(80) | Y |   |   | Confidential | U04, U05, U06 | owner\_master.csv.OWNER\_NAME |   |
| OWNER | OWNER\_TYPE\_CD | Legal form of the owner. Payors are generally not required to send a 1099-MISC to a corporation or a tax-exempt body. | CODE | VARCHAR(10) | Y |   | OWNER\_TYPE\_CD | Internal | U04 | owner\_master.csv.ENTITY\_TYPE |   |
| OWNER | CLIENT\_ID | System-assigned whole number that stands for one client. It has no meaning outside the database. | KEY | INTEGER | Y | FK to CLIENT |   | Internal | U01, U07 | owner\_master.csv.CLIENT\_GRP |   |
| OWNER | TAX\_IDENTITY\_ID | System-assigned whole number that stands for one tax identification number. It has no meaning outside the database. | KEY | INTEGER | Y | FK to TAX\_IDENTITY |   | Internal | U04 | owner\_master.csv.TAX\_ID |   |
| TAX\_IDENTITY | TAX\_IDENTITY\_ID | System-assigned whole number that stands for one tax identification number. It has no meaning outside the database. | KEY | INTEGER | Y | PK |   | Internal | KEY | (assigned by the new system) |   |
| TAX\_IDENTITY | TAX\_ID\_NO | Number the IRS issued to a taxpayer (SSN or EIN). One number can cover more than one legal owner. | EXT\_NUMBER | VARCHAR(20) | Y | NK |   | Restricted | U04 | owner\_master.csv.TAX\_ID | Tax and Trust Reporting only. Do not use it to count owners, print it on client reports or copy it to another entity. |
| COMPANY | COMPANY\_ID | System-assigned whole number that stands for one oil and gas company. It has no meaning outside the database. | KEY | INTEGER | Y | PK |   | Internal | KEY | (assigned by the new system) |   |
| COMPANY | COMPANY\_NO | Short identifier we give to an operator or payor, such as RE. | EXT\_NUMBER | VARCHAR(20) | Y | NK |   | Internal | KEY | payor\_xref.xlsx.Payors.PAYOR\_CD |   |
| COMPANY | COMPANY\_NM | Legal name of an operator or payor. | NAME | VARCHAR(80) | Y |   |   | Internal | U03, U04, U08 | payor\_xref.xlsx.Payors.PAYOR\_NAME; land\_master.xlsx.Properties.OPERATOR |   |
| PROPERTY | PROPERTY\_ID | System-assigned whole number that stands for one producing property. It has no meaning outside the database. | KEY | INTEGER | Y | PK |   | Internal | KEY | (assigned by the new system) |   |
| PROPERTY | PROP\_NO | Identifier we give to a producing property. It stays the same when the operator or payor changes. | EXT\_NUMBER | VARCHAR(20) | Y | NK |   | Internal | U02, U05, U06 | land\_master.xlsx.Properties.PROP\_NO |   |
| PROPERTY | PROP\_NM | Name we use for a producing property. | NAME | VARCHAR(80) | Y |   |   | Internal | U02, U05, U06 | land\_master.xlsx.Properties.PROP\_NAME | Not unique across the industry; payors spell it differently. |
| PROPERTY | RRC\_DIST\_CD | Railroad Commission of Texas district that issued the property's regulatory number. | CODE | VARCHAR(10) | Y |   | RRC\_DIST\_CD | Internal | KEY | land\_master.xlsx.Properties.RRC\_DIST |   |
| PROPERTY | RRC\_TYPE\_CD | Whether the Railroad Commission numbered the property as an oil lease or as a gas well. | CODE | VARCHAR(10) | Y |   | RRC\_TYPE\_CD | Internal | KEY | land\_master.xlsx.Properties.OIL\_GAS |   |
| PROPERTY | RRC\_NO | Oil lease number or gas well ID issued by the Railroad Commission of Texas. | EXT\_NUMBER | VARCHAR(20) | Y |   |   | Internal | KEY | land\_master.xlsx.Properties.RRC\_NO | Do not search, match or join on it without district and type. The same number is issued in more than one district. |
| PROPERTY\_OPERATOR | PROPERTY\_OPERATOR\_ID | System-assigned whole number that stands for one stretch of time a company ran a property. It has no meaning outside the database. | KEY | INTEGER | Y | PK |   | Internal | KEY | (assigned by the new system) |   |
| PROPERTY\_OPERATOR | PROPERTY\_ID | System-assigned whole number that stands for one producing property. It has no meaning outside the database. | KEY | INTEGER | Y | NK, FK to PROPERTY |   | Internal | U08 | land\_master.xlsx.Properties.PROP\_NO |   |
| PROPERTY\_OPERATOR | COMPANY\_ID | System-assigned whole number that stands for one oil and gas company. It has no meaning outside the database. | KEY | INTEGER | Y | FK to COMPANY |   | Internal | U08 | land\_master.xlsx.Properties.OPERATOR; land\_master.xlsx.Properties.REMARKS |   |
| PROPERTY\_OPERATOR | EFF\_FROM\_DT | First calendar day on which the facts in the row apply in the real world. For a decimal, this is the first day of production it covers, not the day it was entered. | DATE | DATE | Y | NK |   | Internal | U08 | land\_master.xlsx.Properties.FIRST\_PROD; land\_master.xlsx.Properties.REMARKS |   |
| PROPERTY\_OPERATOR | EFF\_TO\_DT | Last calendar day on which the facts in the row apply in the real world. Blank means they still apply. | DATE | DATE | N |   |   | Internal | U08 | land\_master.xlsx.Properties.REMARKS |   |
| WELL | WELL\_ID | System-assigned whole number that stands for one drilled well. It has no meaning outside the database. | KEY | INTEGER | Y | PK |   | Internal | KEY | (assigned by the new system) |   |
| WELL | API\_NO | First ten digits of the American Petroleum Institute number: state, county and well. All laterals of one well share them. | EXT\_NUMBER | VARCHAR(20) | Y | NK |   | Internal | U08 | land\_master.xlsx.Wells.API\_NO | Count wells on this number, not on the 14-digit one, which counts each lateral. |
| WELL | WELL\_NM | Name the operator gave the well, without any lateral suffix. | NAME | VARCHAR(80) | Y |   |   | Internal | KEY | land\_master.xlsx.Wells.WELL\_NAME |   |
| WELL | PROPERTY\_ID | System-assigned whole number that stands for one producing property. It has no meaning outside the database. | KEY | INTEGER | Y | FK to PROPERTY |   | Internal | U08 | land\_master.xlsx.Wells.PROP\_NO |   |
| WELL | FIRST\_PROD\_DT | Day the well first produced. Where a well has several laterals, the earliest. Blank until it produces. | DATE | DATE | N |   |   | Internal | U08 | land\_master.xlsx.Wells.FIRST\_PROD |   |
| WELL | PLUG\_DT | Day the well was plugged and abandoned. Blank means not plugged. | DATE | DATE | N |   |   | Internal | U08 | land\_master.xlsx.Wells.PLUG\_DT |   |
| UNIT | UNIT\_ID | System-assigned whole number that stands for one pooled unit. It has no meaning outside the database. | KEY | INTEGER | Y | PK |   | Internal | KEY | (assigned by the new system) |   |
| UNIT | UNIT\_NO | Identifier we give to a pooled unit. | EXT\_NUMBER | VARCHAR(20) | Y | NK |   | Internal | KEY | land\_master.xlsx.Units.UNIT\_NO |   |
| UNIT | UNIT\_NM | Name of the pooled unit on the recorded designation. | NAME | VARCHAR(80) | Y |   |   | Internal | KEY | land\_master.xlsx.Units.UNIT\_NAME |   |
| UNIT\_VERSION | UNIT\_VERSION\_ID | System-assigned whole number that stands for one recorded size of a pooled unit. It has no meaning outside the database. | KEY | INTEGER | Y | PK |   | Internal | KEY | (assigned by the new system) |   |
| UNIT\_VERSION | UNIT\_ID | System-assigned whole number that stands for one pooled unit. It has no meaning outside the database. | KEY | INTEGER | Y | NK, FK to UNIT |   | Internal | U06 | land\_master.xlsx.Units.UNIT\_NO |   |
| UNIT\_VERSION | EFF\_FROM\_DT | First calendar day on which the facts in the row apply in the real world. For a decimal, this is the first day of production it covers, not the day it was entered. | DATE | DATE | Y | NK |   | Internal | U06 | land\_master.xlsx.Units.EFF\_DATE |   |
| UNIT\_VERSION | EFF\_TO\_DT | Last calendar day on which the facts in the row apply in the real world. Blank means they still apply. | DATE | DATE | N |   |   | Internal | U06 | land\_master.xlsx.Units.EFF\_DATE |   |
| UNIT\_VERSION | UNIT\_AC | Total acres in the pooled unit, all owners, leased by anyone. | ACREAGE | DECIMAL(10,2) | Y |   |   | Internal | U06 | land\_master.xlsx.Units.UNIT\_ACRES | Do not add the versions of one unit. Use the one in force on the first day of the production month. |
| UNIT\_VERSION | RECORD\_DOC\_NO | County clerk's number, or volume and page, of the designation or amendment that set the unit's size. | EXT\_NUMBER | VARCHAR(20) | Y |   |   | Internal | U06 | land\_master.xlsx.Units.CLERK\_DOC\_NO |   |
| PROPERTY\_UNIT | PROPERTY\_UNIT\_ID | System-assigned whole number that stands for one pairing of a property and a pooled unit. It has no meaning outside the database. | KEY | INTEGER | Y | PK |   | Internal | KEY | (assigned by the new system) |   |
| PROPERTY\_UNIT | PROPERTY\_ID | System-assigned whole number that stands for one producing property. It has no meaning outside the database. | KEY | INTEGER | Y | NK, FK to PROPERTY |   | Internal | U06 | land\_master.xlsx.Wells.PROP\_NO |   |
| PROPERTY\_UNIT | UNIT\_ID | System-assigned whole number that stands for one pooled unit. It has no meaning outside the database. | KEY | INTEGER | Y | NK, FK to UNIT |   | Internal | U06 | land\_master.xlsx.Wells.UNIT\_NO |   |
| PROPERTY\_UNIT | ALLOC\_FRC | Share of a property's production treated as coming from one pooled unit. It is 1 unless a well crosses a unit line. | FRACTION (exception 2) | DECIMAL(9,8) | Y |   |   | Internal | U06 | land\_master.xlsx.Wells.ALLOC\_PCT | Adds to 1 within a property. Do not add across properties. |
| TRACT | TRACT\_ID | System-assigned whole number that stands for one tract of land. It has no meaning outside the database. | KEY | INTEGER | Y | PK |   | Internal | KEY | (assigned by the new system) |   |
| TRACT | TRACT\_NO | Identifier we give to a surveyed piece of land. | EXT\_NUMBER | VARCHAR(20) | Y | NK |   | Internal | U06, U07 | land\_master.xlsx.Tracts.TRACT\_NO |   |
| TRACT | COUNTY\_CD | Texas county in which the tract lies. | CODE | VARCHAR(10) | Y |   | COUNTY\_CD | Internal | U07 | land\_master.xlsx.Tracts.COUNTY |   |
| TRACT | SURVEY\_NM | Name of the original land survey the tract is part of. | NAME | VARCHAR(80) | Y |   |   | Internal | KEY | land\_master.xlsx.Tracts.SURVEY |   |
| TRACT | ABSTRACT\_NO | Abstract number of that survey in the county records. | EXT\_NUMBER | VARCHAR(20) | Y |   |   | Internal | KEY | land\_master.xlsx.Tracts.ABSTRACT | Unique only within a county. |
| TRACT | GROSS\_AC | Full surface acres of the tract, before any owner's share is taken. | ACREAGE | DECIMAL(10,2) | Y |   |   | Internal | U07 | land\_master.xlsx.Tracts.GROSS\_ACRES | Do not add across owners of one tract. Multiply by each owner's mineral share first. |
| UNIT\_TRACT | UNIT\_TRACT\_ID | System-assigned whole number that stands for one pairing of a tract and a pooled unit. It has no meaning outside the database. | KEY | INTEGER | Y | PK |   | Internal | KEY | (assigned by the new system) |   |
| UNIT\_TRACT | UNIT\_ID | System-assigned whole number that stands for one pooled unit. It has no meaning outside the database. | KEY | INTEGER | Y | NK, FK to UNIT |   | Internal | U06 | land\_master.xlsx.Unit\_Tracts.UNIT\_NO |   |
| UNIT\_TRACT | TRACT\_ID | System-assigned whole number that stands for one tract of land. It has no meaning outside the database. | KEY | INTEGER | Y | NK, FK to TRACT |   | Internal | U06 | land\_master.xlsx.Unit\_Tracts.TRACT\_NO |   |
| UNIT\_TRACT | CONTRIB\_AC | Acres of the tract that lie inside the pooled unit. Can be less than the whole tract. | ACREAGE | DECIMAL(10,2) | Y |   |   | Internal | U06 | land\_master.xlsx.Unit\_Tracts.ACRES\_IN\_UNIT | Do not use for net mineral acres; it leaves out land outside a unit. Does not add up to the unit, because other people's tracts are not held. |
| UNIT\_TRACT | EFF\_FROM\_DT | First calendar day on which the facts in the row apply in the real world. For a decimal, this is the first day of production it covers, not the day it was entered. | DATE | DATE | Y | NK |   | Internal | U06 | land\_master.xlsx.Units.EFF\_DATE |   |
| UNIT\_TRACT | EFF\_TO\_DT | Last calendar day on which the facts in the row apply in the real world. Blank means they still apply. | DATE | DATE | N |   |   | Internal | U06 | (none in sample; every tract is still in its unit) |   |
| TRACT\_OWNERSHIP | TRACT\_OWNERSHIP\_ID | System-assigned whole number that stands for one mineral title holding. It has no meaning outside the database. | KEY | INTEGER | Y | PK |   | Internal | KEY | (assigned by the new system) |   |
| TRACT\_OWNERSHIP | TRACT\_ID | System-assigned whole number that stands for one tract of land. It has no meaning outside the database. | KEY | INTEGER | Y | NK, FK to TRACT |   | Internal | U06, U07 | land\_master.xlsx.Tract\_Ownership.TRACT\_NO |   |
| TRACT\_OWNERSHIP | OWNER\_ID | System-assigned whole number that stands for one owner. It has no meaning outside the database. | KEY | INTEGER | Y | NK, FK to OWNER |   | Internal | U06, U07 | land\_master.xlsx.Tract\_Ownership.OWNER\_NO |   |

… (76 more rows in the original file)

**Sheet: Relationships**

| Parent entity | Child entity | Parent to child (verb phrase) | Child to parent (verb phrase) | Parents per child (min, max) | Children per parent (min, max) | Foreign key | Tested against sample (count supporting / breaking) | Notes |
|---|---|---|---|---|---|---|---|---|
| CLIENT | OWNER | reports for | belongs to | 1, 1 | 1, many | CLIENT\_ID | 17 / 0 | In the sample, 1 to 4 per client. |
| TAX\_IDENTITY | OWNER | is used by | reports income under | 1, 1 | 1, many | TAX\_IDENTITY\_ID | 17 / 0 | In the sample, 1 to 2 per tax identification number. T-0001 serves 2 owners. "One owner, one tax ID" breaks on 1 of 16 tax IDs. |
| COMPANY | PROPERTY\_OPERATOR | operates during | names as operator | 1, 1 | 0, many | COMPANY\_ID | 20 / 0 | In the sample, 0 to 6 per oil and gas company. Gulf Bend operates none. |
| PROPERTY | PROPERTY\_OPERATOR | is operated during | is for | 1, 1 | 1, many | PROPERTY\_ID | 20 / 0 | In the sample, 1 to 2 per producing property. 3 properties have 2 operators in turn. Stretches do not overlap or leave gaps (17 / 0). |
| PROPERTY | WELL | produces from | produces for | 1, 1 | 1, many | PROPERTY\_ID | 36 / 0 | In the sample, 1 to 4 per producing property. Assumed: a well is not moved from one property to another. |
| PROPERTY | PROPERTY\_UNIT | is split among | splits | 1, 1 | 1, many | PROPERTY\_ID | 18 / 0 | In the sample, 1 to 2 per producing property. Linh: "A well sits in a unit." True for 16 properties; breaks for 2017, which has 2. Hence many-to-many, resolved here. |
| UNIT | PROPERTY\_UNIT | receives | allocates to | 1, 1 | 1, many | UNIT\_ID | 18 / 0 | In the sample, 1 to 2 per pooled unit. 4 units serve 2 properties each: U01, U02, U07 and U08. |
| UNIT | UNIT\_VERSION | is sized by | gives the size of | 1, 1 | 1, many | UNIT\_ID | 15 / 0 | In the sample, 1 to 2 per pooled unit. U09 has 2 versions. |
| UNIT | UNIT\_TRACT | takes in | lies in | 1, 1 | 1, many | UNIT\_ID | 18 / 0 | In the sample, 1 to 2 per pooled unit. |
| TRACT | UNIT\_TRACT | contributes | is part of | 1, 1 | 0, many | TRACT\_ID | 18 / 0 | In the sample, 0 to 2 per tract of land. T-115 is in no unit; T-106 is in 2. |
| TRACT | TRACT\_OWNERSHIP | is owned through | is a share of | 1, 1 | 1, many | TRACT\_ID | 37 / 0 | In the sample, 1 to 5 per tract of land. Shares in force on March 31, 2026 never exceed 1 on any tract, rounding aside (18 / 0). |
| OWNER | TRACT\_OWNERSHIP | holds title by | is held by | 1, 1 | 0, many | OWNER\_ID | 37 / 0 | In the sample, 1 to 4 per owner. An owner can hold only an override and no minerals. |
| TRACT\_OWNERSHIP | LEASE\_COVERAGE | is leased by | leases | 1, 1 | 0, many | TRACT\_OWNERSHIP\_ID | 42 / 0 | In the sample, 1 to 2 per mineral title holding. Every title row has had a lease at some time, but never-leased minerals are possible. 5 title rows have had 2. |
| LEASE | LEASE\_COVERAGE | covers | is under | 1, 1 | 1, many | LEASE\_ID | 42 / 0 | In the sample, 1 to 4 per oil and gas lease. On any one date no title row has more than 1 lease in force (0 breaks in all 16 production months). |
| OWNER | ORRI\_ASSIGNMENT | is assigned | is owned by | 1, 1 | 0, many | OWNER\_ID | 2 / 0 | In the sample, 0 to 1 per owner. |
| PROPERTY | ORRI\_ASSIGNMENT | is burdened by | burdens | 1, 1 | 0, many | PROPERTY\_ID | 2 / 0 | In the sample, 0 to 1 per producing property. |
| OWNER | DECK\_INTEREST | is credited with | credits | 1, 1 | 0, many | OWNER\_ID | 58 / 0 | In the sample, 2 to 7 per owner. |
| PROPERTY | DECK\_INTEREST | is shared out in | shares out | 1, 1 | 0, many | PROPERTY\_ID | 58 / 0 | In the sample, 1 to 7 per producing property. |
| COMPANY | PAYOR\_OWNER | sets up | is an account at | 1, 1 | 0, many | COMPANY\_ID | 40 / 0 | In the sample, 3 to 10 per oil and gas company. |
| OWNER | PAYOR\_OWNER | is paid through | is the account of | 1, 1 | 0, many | OWNER\_ID | 40 / 0 | In the sample, 1 to 4 per owner. |
| COMPANY | PAYOR\_PROPERTY | numbers | is numbered by | 1, 1 | 0, many | COMPANY\_ID | 21 / 0 | In the sample, 1 to 6 per oil and gas company. |
| PROPERTY | PAYOR\_PROPERTY | is known to payors as | identifies | 1, 1 | 0, many | PROPERTY\_ID | 21 / 0 | In the sample, 1 to 3 per producing property. Ecleto Creek has 3 numbers: Gulf Bend for oil, Tres Hermanas then Nopalito for gas and NGL. |
| PAYOR\_OWNER | DIVISION\_ORDER | is asked to sign | is addressed to | 1, 1 | 0, many | PAYOR\_OWNER\_ID | 59 / 0 | In the sample, 1 to 3 per owner account at a payor. |
| PAYOR\_PROPERTY | DIVISION\_ORDER | is covered by | covers | 1, 1 | 0, many | PAYOR\_PROPERTY\_ID | 59 / 0 | In the sample, 1 to 5 per property number at a payor. |
| COMPANY | REVENUE\_CHECK | issues | is issued by | 1, 1 | 0, many | COMPANY\_ID | 448 / 0 | In the sample, 45 to 105 per oil and gas company. Payor on the check and payor on the owner account agree on every check (448 / 0). |
| PAYOR\_OWNER | REVENUE\_CHECK | receives | pays | 1, 1 | 0, many | PAYOR\_OWNER\_ID | 448 / 0 | In the sample, 0 to 16 per owner account at a payor. One owner per check holds: owner on the stub matches owner on the register (4,156 / 0). Ranchero Eagle 011873 has received none. |
| REVENUE\_CHECK | REVENUE\_CHECK | is reissued as | replaces | 0, 1 | 0, 1 | REISSUE\_OF\_CHECK\_ID | 1 / 0 | In the sample, 0 to 1 per check or electronic payment. Frio Fork 29004 replaces voided 23009. Same entity at both ends. |
| REVENUE\_CHECK | REVENUE\_LINE | is explained by | is printed on | 1, 1 | 1, many | REVENUE\_CHECK\_ID | 1,775 / 0 | In the sample, 1 to 32 per check or electronic payment. |
| PAYOR\_PROPERTY | REVENUE\_LINE | earns | pays for | 1, 1 | 0, many | PAYOR\_PROPERTY\_ID | 1,775 / 0 | In the sample, 30 to 188 per property number at a payor. No line falls outside the production months its payor number was in use (1,775 / 0). |
| REVENUE\_LINE | LINE\_DEDUCTION | is reduced by | is taken from | 1, 1 | 0, many | REVENUE\_LINE\_ID | 4,152 / 0 | In the sample, 1 to 3 per check stub line. |

**Sheet: Code\_Sets**

| Code set | Issued by | Code as issued | Our code | Meaning |
|---|---|---|---|---|
| PRODUCT\_CD | Ranchero Eagle Operating, LLC | 100 | OIL | Crude oil |
| PRODUCT\_CD | Ranchero Eagle Operating, LLC | 200 | GAS | Natural gas |
| PRODUCT\_CD | Ranchero Eagle Operating, LLC | 300 | COND | Condensate: light oil that drops out of gas. Counts as oil in U02 (code not used in the sample) |
| PRODUCT\_CD | Ranchero Eagle Operating, LLC | 400 | NGL | Natural gas liquids |
| PRODUCT\_CD | Saltgrass Petroleum Co. | 100 | OIL | Crude oil |
| PRODUCT\_CD | Saltgrass Petroleum Co. | 200 | COND | Condensate: light oil that drops out of gas. Counts as oil in U02 (code not used in the sample) |
| PRODUCT\_CD | Saltgrass Petroleum Co. | 204 | GAS | Natural gas |
| PRODUCT\_CD | Saltgrass Petroleum Co. | 300 | NGL | Natural gas liquids |
| PRODUCT\_CD | Saltgrass Petroleum Co. | BWH | (none) | Backup withholding. Not a product. Goes to REVENUE\_CHECK.BACKUP\_WHLD\_AMT |
| PRODUCT\_CD | Tres Hermanas Energy, LLC | 01 | OIL | Crude oil |
| PRODUCT\_CD | Tres Hermanas Energy, LLC | 02 | GAS | Natural gas |
| PRODUCT\_CD | Tres Hermanas Energy, LLC | 03 | NGL | Natural gas liquids |
| PRODUCT\_CD | Nopalito Resources Corp. | 100 | OIL | Crude oil |
| PRODUCT\_CD | Nopalito Resources Corp. | 200 | GAS | Natural gas |
| PRODUCT\_CD | Nopalito Resources Corp. | 300 | NGL | Natural gas liquids |
| PRODUCT\_CD | Nopalito Resources Corp. | 400 | OTHER | Helium and other (code not used in the sample) |
| PRODUCT\_CD | Gulf Bend Crude Marketing, LP | 1 | OIL | Crude oil |
| PRODUCT\_CD | Gulf Bend Crude Marketing, LP | 2 | COND | Condensate: light oil that drops out of gas. Counts as oil in U02 (code not used in the sample) |
| PRODUCT\_CD | Frio Fork Operating, LLC | O | OIL | Crude oil |
| PRODUCT\_CD | Frio Fork Operating, LLC | C | COND | Condensate: light oil that drops out of gas. Counts as oil in U02 |
| PRODUCT\_CD | Frio Fork Operating, LLC | G | GAS | Natural gas |
| PRODUCT\_CD | Frio Fork Operating, LLC | P | NGL | Natural gas liquids |
| DEDUCT\_CD | Ranchero Eagle Operating, LLC | SEV | SEV | State severance tax |
| DEDUCT\_CD | Ranchero Eagle Operating, LLC | GTH | GATH | Gathering and processing |
| DEDUCT\_CD | Ranchero Eagle Operating, LLC | TRN | TRAN | Transportation, including trucking |
| DEDUCT\_CD | Saltgrass Petroleum Co. | 01 | SEV | State severance tax |
| DEDUCT\_CD | Saltgrass Petroleum Co. | 17 | GATH | Gathering and processing |
| DEDUCT\_CD | Saltgrass Petroleum Co. | 22 | TRAN | Transportation, including trucking |
| DEDUCT\_CD | Tres Hermanas Energy, LLC | TX | SEV | State severance tax |
| DEDUCT\_CD | Tres Hermanas Energy, LLC | GA | GATH | Gathering and processing |
| DEDUCT\_CD | Tres Hermanas Energy, LLC | TR | TRAN | Transportation, including trucking |
| DEDUCT\_CD | Nopalito Resources Corp. | SEV | SEV | State severance tax |
| DEDUCT\_CD | Nopalito Resources Corp. | GPT | GATH | Gathering and processing |
| DEDUCT\_CD | Nopalito Resources Corp. | TRN | TRAN | Transportation, including trucking |
| DEDUCT\_CD | Gulf Bend Crude Marketing, LP | ST | SEV | State severance tax |
| DEDUCT\_CD | Gulf Bend Crude Marketing, LP | TK | TRAN | Transportation, including trucking |
| DEDUCT\_CD | Frio Fork Operating, LLC | T1 | SEV | State severance tax |
| DEDUCT\_CD | Frio Fork Operating, LLC | D1 | GATH | Gathering and processing |
| DEDUCT\_CD | Frio Fork Operating, LLC | D2 | TRAN | Transportation, including trucking |
| INT\_TYPE\_CD | Calaveras Bend | RI | RI | Royalty interest: a landowner's share under a lease |
| INT\_TYPE\_CD | Calaveras Bend | OR | OR | Overriding royalty: a share carved out of a lease |
| INT\_TYPE\_CD | Ranchero Eagle Operating, LLC | RI | RI | Royalty interest: a landowner's share under a lease |
| INT\_TYPE\_CD | Ranchero Eagle Operating, LLC | OR | OR | Overriding royalty: a share carved out of a lease |
| INT\_TYPE\_CD | Saltgrass Petroleum Co. | 01 | RI | Royalty interest: a landowner's share under a lease |
| INT\_TYPE\_CD | Saltgrass Petroleum Co. | 03 | OR | Overriding royalty: a share carved out of a lease |
| INT\_TYPE\_CD | Tres Hermanas Energy, LLC | R | RI | Royalty interest: a landowner's share under a lease |
| INT\_TYPE\_CD | Tres Hermanas Energy, LLC | O | OR | Overriding royalty: a share carved out of a lease |
| INT\_TYPE\_CD | Nopalito Resources Corp. | RI | RI | Royalty interest: a landowner's share under a lease |
| INT\_TYPE\_CD | Nopalito Resources Corp. | ORRI | OR | Overriding royalty: a share carved out of a lease |
| INT\_TYPE\_CD | Gulf Bend Crude Marketing, LP | ROY | RI | Royalty interest: a landowner's share under a lease |
| INT\_TYPE\_CD | Gulf Bend Crude Marketing, LP | ORR | OR | Overriding royalty: a share carved out of a lease |
| INT\_TYPE\_CD | Frio Fork Operating, LLC | RI | RI | Royalty interest: a landowner's share under a lease |
| INT\_TYPE\_CD | Frio Fork Operating, LLC | OR | OR | Overriding royalty: a share carved out of a lease |
| UOM\_CD | Ranchero Eagle Operating, LLC, Saltgrass Petroleum Co., Tres Hermanas Energy, LLC, Nopalito Resources Corp., Gulf Bend Crude Marketing, LP, Frio Fork Operating, LLC | BBL | BBL | Barrel, 42 US gallons |
| UOM\_CD | Ranchero Eagle Operating, LLC, Tres Hermanas Energy, LLC, Nopalito Resources Corp. | GAL | GAL | US gallon. Divide by 42 for barrels |
| UOM\_CD | Ranchero Eagle Operating, LLC, Saltgrass Petroleum Co., Tres Hermanas Energy, LLC, Nopalito Resources Corp. | MCF | MCF | Thousand cubic feet of gas |
| UOM\_CD | Frio Fork Operating, LLC | MMBTU | MMBTU | Million British thermal units: gas measured by heat, not volume |
| ADJUST\_CD | Ranchero Eagle Operating, LLC, Tres Hermanas Energy, LLC, Frio Fork Operating, LLC | REV | REV | Takes back an earlier line |
| ADJUST\_CD | Ranchero Eagle Operating, LLC, Tres Hermanas Energy, LLC, Frio Fork Operating, LLC | PPA | PPA | Prior period adjustment: the corrected line |

… (28 more rows in the original file)

**Sheet: Source\_Map**

| Source file | Sheet | Column | Entity | Element | Rule or conversion | Not carried (reason) |
|---|---|---|---|---|---|---|
| owner\_master.csv | (csv, one sheet) | OWNER\_NO | OWNER | OWNER\_NO | As is |   |
| owner\_master.csv | (csv, one sheet) | OWNER\_NAME | OWNER | OWNER\_NM | As is |   |
| owner\_master.csv | (csv, one sheet) | ENTITY\_TYPE | OWNER | OWNER\_TYPE\_CD | Code\_Sets, OWNER\_TYPE\_CD |   |
| owner\_master.csv | (csv, one sheet) | TAX\_ID | TAX\_IDENTITY | TAX\_ID\_NO | One row per different tax ID; owner points to it through TAX\_IDENTITY\_ID |   |
| owner\_master.csv | (csv, one sheet) | CLIENT\_GRP | CLIENT | CLIENT\_NO | One row per different value; owner points to it through CLIENT\_ID |   |
| owner\_master.csv | (csv, one sheet) | CLIENT\_NAME | CLIENT | CLIENT\_NM | As is |   |
| owner\_master.csv | (csv, one sheet) | ADDR |   |   |   | No numbered use. Mailing addresses are needed to send statements, but no use in CB-REQ-014 asks for them. Raised as issue 22. |
| owner\_master.csv | (csv, one sheet) | CITY |   |   |   | No numbered use. Mailing addresses are needed to send statements, but no use in CB-REQ-014 asks for them. Raised as issue 22. |
| owner\_master.csv | (csv, one sheet) | ST |   |   |   | No numbered use. Mailing addresses are needed to send statements, but no use in CB-REQ-014 asks for them. Raised as issue 22. |
| owner\_master.csv | (csv, one sheet) | ZIP |   |   |   | No numbered use. Mailing addresses are needed to send statements, but no use in CB-REQ-014 asks for them. Raised as issue 22. |
| owner\_master.csv | (csv, one sheet) | TRUSTEE |   |   |   | No numbered use. Trustees and executors sign; nothing in U01 to U08 reports on them. Issue 22. |
| owner\_master.csv | (csv, one sheet) | STATUS |   |   |   | No numbered use. A on all 17 rows. Whether an owner is active shows in its title rows. |
| owner\_master.csv | (csv, one sheet) | DATE\_ADDED |   |   |   | No numbered use. Clerical. |
| interest\_deck.csv | (csv, one sheet) | DECK\_ID |   |   |   | Old system's row number. Used once, to match the deck to its change log. Replaced by DECK\_INTEREST\_ID. |
| interest\_deck.csv | (csv, one sheet) | OWNER\_NO | DECK\_INTEREST | OWNER\_ID | Look up in OWNER |   |
| interest\_deck.csv | (csv, one sheet) | PROP\_NO | DECK\_INTEREST | PROPERTY\_ID | Look up in PROPERTY |   |
| interest\_deck.csv | (csv, one sheet) | INT\_TYPE | DECK\_INTEREST | INT\_TYPE\_CD | As is |   |
| interest\_deck.csv | (csv, one sheet) | DECIMAL | DECK\_INTEREST | DECK\_FRC | Current value. Keep 8 places |   |
| interest\_deck.csv | (csv, one sheet) | EFF\_FROM | DECK\_INTEREST | EFF\_FROM\_DT | As is |   |
| interest\_deck.csv | (csv, one sheet) | EFF\_TO | DECK\_INTEREST | EFF\_TO\_DT | Blank stays blank: still in effect |   |
| interest\_deck.csv | (csv, one sheet) | ENTERED\_ON | DECK\_INTEREST | RECORDED\_FROM\_TS | Start of that day, for rows with no INSERT in the log. Rows with an INSERT take its time |   |
| interest\_deck.csv | (csv, one sheet) | ENTERED\_BY |   |   |   | No numbered use. U05 asks what and when, not who. BKELLEY on all 47 rows, including ones the log shows others changed. Issue 19. |
| interest\_deck.csv | (csv, one sheet) | REMARK |   |   |   | No numbered use. Free text that repeats facts held properly elsewhere: operator changes, deeds, title opinions, division orders. |
| deck\_change\_log.csv | (csv, one sheet) | LOG\_ID |   |   |   | Old system's row number. Sets the order of changes during loading only. |
| deck\_change\_log.csv | (csv, one sheet) | CHANGED\_AT | DECK\_INTEREST | RECORDED\_FROM\_TS, RECORDED\_TO\_TS | Closes the row that was changed or deleted; opens the new one |   |
| deck\_change\_log.csv | (csv, one sheet) | CHANGED\_BY |   |   |   | No numbered use. U05 asks what and when, not who. Issue 19. |
| deck\_change\_log.csv | (csv, one sheet) | DECK\_ID |   |   |   | Matches a log entry to its deck row during loading only. |
| deck\_change\_log.csv | (csv, one sheet) | ACTION | DECK\_INTEREST | RECORDED\_FROM\_TS, RECORDED\_TO\_TS | INSERT opens a row. UPDATE closes one and opens another. DELETE closes one |   |
| deck\_change\_log.csv | (csv, one sheet) | FIELD |   |   |   | Says which element an entry changed; used during loading only. Changes to REMARK make no new row. |
| deck\_change\_log.csv | (csv, one sheet) | OLD\_VALUE | DECK\_INTEREST | DECK\_FRC, EFF\_FROM\_DT, EFF\_TO\_DT | Value on the row being closed. For a DELETE, split on \| to rebuild the whole row |   |
| deck\_change\_log.csv | (csv, one sheet) | NEW\_VALUE | DECK\_INTEREST | DECK\_FRC, EFF\_FROM\_DT, EFF\_TO\_DT | Value on the row being opened. Agreed with the next state on every entry that changes a carried value (23 / 0) |   |
| check\_register.csv | (csv, one sheet) | PAYOR\_CD | REVENUE\_CHECK | COMPANY\_ID | Look up in COMPANY |   |
| check\_register.csv | (csv, one sheet) | CHECK\_NO | REVENUE\_CHECK | CHECK\_NO | As is |   |
| check\_register.csv | (csv, one sheet) | CHECK\_DT | REVENUE\_CHECK | CHECK\_DT | As is |   |
| check\_register.csv | (csv, one sheet) | PAY\_METHOD |   |   |   | No numbered use. Check or ACH. Belongs with the bank feed, parked until June. |
| check\_register.csv | (csv, one sheet) | PAYOR\_OWNER\_NO | REVENUE\_CHECK | PAYOR\_OWNER\_ID | Look up in PAYOR\_OWNER with PAYOR\_CD |   |
| check\_register.csv | (csv, one sheet) | CHECK\_AMT | REVENUE\_CHECK | CHECK\_AMT | As is |   |
| check\_register.csv | (csv, one sheet) | STATUS | REVENUE\_CHECK | VOID\_DT | VOID has a void date and CLEARED does not (448 / 0), so the status itself is not kept. Bank clearing waits for the bank feed |   |
| check\_register.csv | (csv, one sheet) | VOID\_DT | REVENUE\_CHECK | VOID\_DT | As is |   |
| check\_register.csv | (csv, one sheet) | REISSUE\_OF | REVENUE\_CHECK | REISSUE\_OF\_CHECK\_ID | Look up the voided check, same payor |   |
| check\_register.csv | (csv, one sheet) | DEPOSIT\_REF |   |   |   | No numbered use. For matching to the bank, parked until June. Not unique either: 448 checks, 74 repeats. |
| check\_stub\_detail.csv | (csv, one sheet) | PAYOR\_CD | REVENUE\_LINE | REVENUE\_CHECK\_ID | With CHECK\_NO, look up the check |   |
| check\_stub\_detail.csv | (csv, one sheet) | CHECK\_NO | REVENUE\_LINE | REVENUE\_CHECK\_ID | With PAYOR\_CD, look up the check |   |
| check\_stub\_detail.csv | (csv, one sheet) | LINE\_NO | REVENUE\_LINE | LINE\_NO | The file repeats a line once per deduction. Load it once |   |
| check\_stub\_detail.csv | (csv, one sheet) | PAYOR\_OWNER\_NO |   |   |   | Same as the owner on the check (4,156 / 0), so it is held once, on REVENUE\_CHECK. |
| check\_stub\_detail.csv | (csv, one sheet) | PAYOR\_PROP\_NO | REVENUE\_LINE | PAYOR\_PROPERTY\_ID | Look up in PAYOR\_PROPERTY with PAYOR\_CD |   |
| check\_stub\_detail.csv | (csv, one sheet) | PAYOR\_PROP\_NM |   |   |   | Follows from the payor's property number (0 mismatches). Our own name is used in reports. |
| check\_stub\_detail.csv | (csv, one sheet) | PROD\_MO | REVENUE\_LINE | PROD\_MO | As is |   |
| check\_stub\_detail.csv | (csv, one sheet) | PROD\_CD | REVENUE\_LINE | PRODUCT\_CD | Code\_Sets, PRODUCT\_CD, by payor |   |
| check\_stub\_detail.csv | (csv, one sheet) | PROD\_CD | REVENUE\_CHECK | BACKUP\_WHLD\_AMT | Saltgrass BWH is tax withheld, not a product. These 4 rows go to the check and make no stub line |   |
| check\_stub\_detail.csv | (csv, one sheet) | INT\_TYPE | REVENUE\_LINE | INT\_TYPE\_CD | Code\_Sets, INT\_TYPE\_CD, by payor |   |
| check\_stub\_detail.csv | (csv, one sheet) | UOM | REVENUE\_LINE | UOM\_CD | As is |   |
| check\_stub\_detail.csv | (csv, one sheet) | BTU\_FACTOR |   |   |   | No numbered use. Needed to compare Frio Fork gas (MMBtu) with other payors' gas (MCF). No use asks for gas volume. Issue 22. |
| check\_stub\_detail.csv | (csv, one sheet) | PRICE |   |   |   | No numbered use. Close to full value divided by volume. |
| check\_stub\_detail.csv | (csv, one sheet) | GROSS\_VOL | REVENUE\_LINE | GROSS\_VOL | As reported; never converted on loading |   |
| check\_stub\_detail.csv | (csv, one sheet) | GROSS\_VAL | REVENUE\_LINE | GROSS\_VAL\_AMT | As is |   |
| check\_stub\_detail.csv | (csv, one sheet) | DISB\_DEC | REVENUE\_LINE | PAID\_FRC | Keep 8 places |   |
| check\_stub\_detail.csv | (csv, one sheet) | OWNER\_GROSS |   |   |   | Calculated (4.4): GROSS\_VAL\_AMT x PAID\_FRC, rounded to the cent. Matches the stub on all 1,775 lines. Reject any future line that does not. |
| check\_stub\_detail.csv | (csv, one sheet) | DED\_SEQ |   |   |   | Position within the line only. LINE\_DEDUCTION is identified by the kind of deduction. |

… (99 more rows in the original file)

**Sheet: Walkthrough**

| Use | Question | Entities used | Elements used | Calculation | Answer from the sample | Checked against |
|---|---|---|---|---|---|---|
| U01 | Cash received, by client, for checks dated October 1 to December 31, 2025. Must tie to the check register to the cent. | REVENUE\_CHECK, PAYOR\_OWNER, OWNER, CLIENT. For the tie: REVENUE\_LINE, LINE\_DEDUCTION | CLIENT\_NO, CLIENT\_NM, CHECK\_NO, CHECK\_DT, CHECK\_AMT, BACKUP\_WHLD\_AMT, VOID\_DT, GROSS\_VAL\_AMT, PAID\_FRC, DEDUCT\_CD, DEDUCT\_AMT | Take checks with CHECK\_DT in range and no VOID\_DT. Reach the client through the owner account and owner. Add CHECK\_AMT.<br>Tie, for every check: add ROUND(GROSS\_VAL\_AMT x PAID\_FRC, 2) over its lines, less DEDUCT\_AMT, less BACKUP\_WHLD\_AMT. It must equal CHECK\_AMT. | \$1,009,157.40 on 94 checks.<br>Kothmann Family: \$426,191.09<br>Zaragoza-Ruiz Family: \$144,733.07<br>Haverty Heirs: \$126,848.51<br>Cibolo Valley Children's Foundation: \$28,426.23<br>Pruski: \$97,400.33<br>Lindqvist Trusts: \$136,156.60<br>Tarpley: \$49,401.57<br>Checks and months: W\_U01. | check\_register.csv, good checks in range: \$1,009,157.40. Difference 0.00. All 448 checks tie to their stubs to the cent. |
| U02 | Oil and condensate sold, full 8/8ths barrels, by property and production month, July to December 2025, with all corrections received to date. | REVENUE\_LINE, REVENUE\_CHECK, PAYOR\_OWNER, PAYOR\_PROPERTY, PROPERTY | PROP\_NO, PROP\_NM, VOID\_DT, PROD\_MO, PRODUCT\_CD, INT\_TYPE\_CD, ADJUST\_CD, GROSS\_VOL, UOM\_CD | Leave out lines on voided checks. Take OIL and COND lines. Add GROSS\_VOL by payor property, product, month, owner and interest type. Drop results of zero (transferred away). Those left for one property, product and month are all the same figure: take it once. Add products and payors for the … | 403,397.12 barrels in all. 07/25: 74,020.92; 08/25: 71,120.65; 09/25: 68,221.55; 10/25: 65,964.22; 11/25: 63,381.83; 12/25: 60,687.95. 4 property-months changed after first being reported. All 17 properties by month: W\_U02. | Second calculation straight from the stub file: 403,397.12. Across all products and months, 569 of 679 property-product-months have 2 or more owners; their net volumes agree every time. |
| U03 | Natural gas liquids sold, full 8/8ths barrels, by payor, production October to December 2025, with all corrections received to date. | REVENUE\_LINE, REVENUE\_CHECK, PAYOR\_OWNER, PAYOR\_PROPERTY, COMPANY, PROPERTY | COMPANY\_NM, VOID\_DT, PROD\_MO, PRODUCT\_CD, INT\_TYPE\_CD, ADJUST\_CD, GROSS\_VOL, UOM\_CD | As U02, for NGL. Where UOM\_CD is GAL, divide by 42. Add properties by payor. | 21,215.81 barrels. Ranchero Eagle 5,899.41; Saltgrass 4,821.96; Nopalito 4,328.46; Frio Fork 6,165.98; Tres Hermanas 0; Gulf Bend 0. By month and property: W\_U03. | Net volumes agree across owners, as U02. Gallons and barrels by property add to the payor totals. |
| U04 | Royalties to expect in box 2 of each Form 1099-MISC, by payor and recipient tax ID, tax year 2025. | REVENUE\_LINE, REVENUE\_CHECK, PAYOR\_OWNER, OWNER, TAX\_IDENTITY, COMPANY | OWNER\_NO, OWNER\_NM, OWNER\_TYPE\_CD, TAX\_ID\_NO, COMPANY\_NM, W9\_FL, CHECK\_DT, BACKUP\_WHLD\_AMT, VOID\_DT, GROSS\_VAL\_AMT, PAID\_FRC | Take lines on checks with CHECK\_DT in 2025 and no VOID\_DT. Add ROUND(GROSS\_VAL\_AMT x PAID\_FRC, 2) by payor and TAX\_IDENTITY\_ID. Deductions and BACKUP\_WHLD\_AMT are not taken off. | 38 forms, \$4,918,858.99 in all. Largest: Ranchero Eagle to T-0003, \$847,894.20. Ranchero Eagle to T-0001 is one form for two owners, \$708,130.75. Saltgrass to T-0008: \$14,687.51, with \$3,525.00 withheld shown apart. All forms: W\_U04. | Box 2 total less deductions and tax withheld equals good checks dated 2025: \$4,522,774.86. Difference 0.00. |
| U05 | The decimal on record for August 2025 production on October 20, 2025 next to March 31, 2026. List each owner and property where the two differ. | DECK\_INTEREST, OWNER, PROPERTY | OWNER\_NO, OWNER\_NM, PROP\_NO, PROP\_NM, INT\_TYPE\_CD, DECK\_FRC, EFF\_FROM\_DT, EFF\_TO\_DT, RECORDED\_FROM\_TS, RECORDED\_TO\_TS | Take DECK\_INTEREST rows with EFF\_FROM\_DT on or before, and EFF\_TO\_DT on or after, August 1, 2025. Keep those where RECORDED\_FROM\_TS is on or before the date asked and RECORDED\_TO\_TS is after it or blank. Do it for both dates, match on owner, property and interest type, list differences. | 12 differ. Kothmann Children's Trust on 2001; the Haverty Estate and three heirs on 2005 and 2006 (8); Pruski Cattle on 2013; Tarpley on 2007 (override) and on 2014. Both decimals for each: W\_U05. | All 37 change log entries accounted for. The 12 trace to entries 7017, 7018, 7020 to 7023, 7025 to 7027, 7029, 7033 and 7035. |
| U06 | For each owner and property, is the owner paid on the decimal they are entitled to for the production month? Where not: worth to date, which way, and whose record has to change. All months, checks through March 2026. | TRACT\_OWNERSHIP, LEASE\_COVERAGE, LEASE, UNIT\_TRACT, UNIT, UNIT\_VERSION, PROPERTY\_UNIT, ORRI\_ASSIGNMENT, PROPERTY, OWNER, DECK\_INTEREST, DIVISION\_ORDER, PAYOR\_OWNER, PAYOR\_PROPERTY, REVENUE\_CHECK, REVENUE\_LINE | OWNER\_NO, OWNER\_NM, PROP\_NO, PROP\_NM, EFF\_FROM\_DT, EFF\_TO\_DT, UNIT\_AC, RECORD\_DOC\_NO, ALLOC\_FRC, TRACT\_NO, CONTRIB\_AC, MINERAL\_FRC, SOURCE\_DOC\_TX, LEASE\_NO, ROYALTY\_FRC, ASSIGN\_NO, ORRI\_FRC, SCOPE\_TX, INT\_TYPE\_CD, DECK\_FRC, PAYOR\_OWNER\_NO, SETUP\_STATUS\_CD, DIV\_ORDER\_NO, DIV\_ORDER\_FRC, SIGNED\_DT, … | Entitled, royalty = sum over units and tracts of CONTRIB\_AC / UNIT\_AC x MINERAL\_FRC x ROYALTY\_FRC x ALLOC\_FRC, to 8 places. Entitled, override = ORRI\_FRC. All as of the first day of PROD\_MO.<br>Compare with PAID\_FRC on the lines that stand after reversals, then with DECK\_FRC and … | 42 of 47 owner-property shares are paid right in every month. 5 are not:<br>Kothmann Children's Trust, 2001: owed \$50,059.15. Payor's record.<br>Kothmann Children's Trust, 2017: owed \$55,968.11. Both records.<br>Pruski Royalty Partners override, 2002: owed \$19,146.89. Division order … | Paid amounts add to owner gross on all good stub lines, \$5,904,125.82. Where nothing is wrong, entitled, paid, deck and division order agree to 8 places. |
| U07 | Net mineral acres by client and county, leased and open, March 31, 2026. | TRACT\_OWNERSHIP, TRACT, LEASE\_COVERAGE, LEASE, OWNER, CLIENT | CLIENT\_NO, CLIENT\_NM, TRACT\_NO, COUNTY\_CD, GROSS\_AC, MINERAL\_FRC, EFF\_FROM\_DT, EFF\_TO\_DT, LEASE\_NO | Take TRACT\_OWNERSHIP in force on the date. GROSS\_AC x MINERAL\_FRC. Leased if any LEASE reached through LEASE\_COVERAGE is in force on the date; otherwise open. Add by client and county. | 2,352.555 net acres leased, 105.000 open. The open acres are Zaragoza-Ruiz, Zavala County. 14 client-county rows: W\_U07. | land\_master.xlsx: title shares in force do not exceed 1 on any tract. T-105, T-113 and T-115 are counted once, not once per lease. |
| U08 | Wells that have come on production and have not been plugged, by operator of record, August 31, 2025 and March 31, 2026. | WELL, PROPERTY, PROPERTY\_OPERATOR, COMPANY | COMPANY\_NM, EFF\_FROM\_DT, EFF\_TO\_DT, API\_NO, FIRST\_PROD\_DT, PLUG\_DT | Count WELL rows with FIRST\_PROD\_DT on or before the date and PLUG\_DT blank or later. Group by the PROPERTY\_OPERATOR company in force on the date. | August 31, 2025: 34. Ranchero Eagle 9; Saltgrass Petroleum 8; Tres Hermanas 7; Nopalito Resources 1; Frio Fork 9.<br>March 31, 2026: 35. Ranchero Eagle 9; Saltgrass Petroleum 8; Nopalito Resources 8; Frio Fork 10.<br>Well list: W\_U08. | land\_master.xlsx.Wells: 39 rows, less 2 second laterals, less 1 repeat of the allocation well = 36 wells. One plugged February 11, 2025. One came on November 14, 2025. |

**Sheet: W\_U01**

| U01  Cash received by client, checks dated October 1 to December 31, 2025 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| US dollars. CHECK\_AMT added by client, leaving out any check with a VOID\_DT. The client totals add up the list below. |   |   |   |   |   |   |   |
| Client no. | Client | Checks | October | November | December | Total |   |
| C01 | Kothmann Family | 24 | 152346 | 144103 | 129742 | 426191 |   |
| C02 | Zaragoza-Ruiz Family | 20 | 67625.8 | 38673.2 | 38434 | 144733 |   |
| C03 | Haverty Heirs | 9 | 40147.4 | 32624.2 | 54076.8 | 126849 |   |
| C04 | Cibolo Valley Children's Foundation | 6 | 10395.6 | 9176.49 | 8854.09 | 28426.2 |   |
| C05 | Pruski | 13 | 35283.3 | 32289.1 | 29827.9 | 97400.3 |   |
| C06 | Lindqvist Trusts | 15 | 46882.8 | 45451.9 | 43821.9 | 136157 |   |
| C07 | Tarpley | 7 | 16656.5 | 16069 | 16676.1 | 49401.6 |   |
| All |   | 94 | 369337 | 318387 | 321433 | 1,009,157.40 |   |
|   | Check register, good checks |   |   |   |   | 1,009,157.40 |   |
|   | Difference |   |   |   |   | 0 |   |
| Payor | Payor name | Check date | Check no. | Owner no. | Client no. | Amount | Replaces check |
| FF | Frio Fork Operating, LLC | 2025-10-15 | 29004 | 1010 | C02 | 26557.1 | 23009 (void) |
| GB | Gulf Bend Crude Marketing, LP | 2025-10-20 | 600463 | 1002 | C01 | 2661.36 |   |
| GB | Gulf Bend Crude Marketing, LP | 2025-10-20 | 600464 | 1004 | C01 | 5322.72 |   |
| GB | Gulf Bend Crude Marketing, LP | 2025-10-20 | 600465 | 1041 | C05 | 10645.5 |   |
| RE | Ranchero Eagle Operating, LLC | 2025-10-24 | 401275 | 1001 | C01 | 13970.7 |   |
| RE | Ranchero Eagle Operating, LLC | 2025-10-24 | 401276 | 1002 | C01 | 41912.1 |   |
| RE | Ranchero Eagle Operating, LLC | 2025-10-24 | 401277 | 1003 | C01 | 20956.1 |   |
| RE | Ranchero Eagle Operating, LLC | 2025-10-24 | 401278 | 1004 | C01 | 66840.1 |   |
| RE | Ranchero Eagle Operating, LLC | 2025-10-24 | 401281 | 1030 | C04 | 8168.91 |   |
| RE | Ranchero Eagle Operating, LLC | 2025-10-24 | 401283 | 1040 | C05 | 19918.4 |   |
| RE | Ranchero Eagle Operating, LLC | 2025-10-24 | 401286 | 1051 | C06 | 4084.45 |   |
| SG | Saltgrass Petroleum Co. | 2025-10-24 | 88285 | 1020 | C03 | 29182.7 |   |
| SG | Saltgrass Petroleum Co. | 2025-10-24 | 88286 | 1030 | C04 | 2226.74 |   |
| SG | Saltgrass Petroleum Co. | 2025-10-24 | 88287 | 1050 | C06 | 14356.1 |   |
| SG | Saltgrass Petroleum Co. | 2025-10-24 | 88290 | 1051 | C06 | 14356.1 |   |
| NP | Nopalito Resources Corp. | 2025-10-27 | 401239 | 1011 | C02 | 2084.8 |   |
| NP | Nopalito Resources Corp. | 2025-10-27 | 401242 | 1012 | C02 | 2084.8 |   |
| NP | Nopalito Resources Corp. | 2025-10-27 | 401243 | 1020 | C03 | 10964.8 |   |
| NP | Nopalito Resources Corp. | 2025-10-27 | 401244 | 1040 | C05 | 3338.86 |   |
| NP | Nopalito Resources Corp. | 2025-10-27 | 401245 | 1050 | C06 | 7043.08 |   |
| NP | Nopalito Resources Corp. | 2025-10-27 | 401247 | 1051 | C06 | 7043.08 |   |
| NP | Nopalito Resources Corp. | 2025-10-27 | 401248 | 1060 | C07 | 1112.96 |   |
| TH | Tres Hermanas Energy, LLC | 2025-10-28 | 15099 | 1002 | C01 | 227.57 |   |
| TH | Tres Hermanas Energy, LLC | 2025-10-28 | 15100 | 1004 | C01 | 455.1 |   |
| TH | Tres Hermanas Energy, LLC | 2025-10-28 | 15103 | 1011 | C02 | 486.62 |   |
| TH | Tres Hermanas Energy, LLC | 2025-10-28 | 15104 | 1012 | C02 | 486.62 |   |
| TH | Tres Hermanas Energy, LLC | 2025-10-28 | 15105 | 1040 | C05 | 470.33 |   |
| TH | Tres Hermanas Energy, LLC | 2025-10-28 | 15106 | 1041 | C05 | 910.21 |   |
| TH | Tres Hermanas Energy, LLC | 2025-10-28 | 15107 | 1060 | C07 | 156.78 |   |
| FF | Frio Fork Operating, LLC | 2025-10-30 | 23015 | 1010 | C02 | 24676.8 |   |
| FF | Frio Fork Operating, LLC | 2025-10-30 | 23016 | 1011 | C02 | 3165.82 |   |
| FF | Frio Fork Operating, LLC | 2025-10-30 | 23017 | 1012 | C02 | 8083.24 |   |
| FF | Frio Fork Operating, LLC | 2025-10-30 | 23018 | 1060 | C07 | 15386.8 |   |
| GB | Gulf Bend Crude Marketing, LP | 2025-11-20 | 600468 | 1002 | C01 | 2367.62 |   |
| GB | Gulf Bend Crude Marketing, LP | 2025-11-20 | 600471 | 1004 | C01 | 4735.23 |   |
| GB | Gulf Bend Crude Marketing, LP | 2025-11-20 | 600474 | 1041 | C05 | 9470.45 |   |
| SG | Saltgrass Petroleum Co. | 2025-11-25 | 88291 | 1020 | C03 | 21467.1 |   |
| SG | Saltgrass Petroleum Co. | 2025-11-25 | 88292 | 1030 | C04 | 2095.33 |   |
| SG | Saltgrass Petroleum Co. | 2025-11-25 | 88295 | 1050 | C06 | 13789 |   |
| SG | Saltgrass Petroleum Co. | 2025-11-25 | 88296 | 1051 | C06 | 13789 |   |
| RE | Ranchero Eagle Operating, LLC | 2025-11-26 | 401288 | 1001 | C01 | 13286.2 |   |
| RE | Ranchero Eagle Operating, LLC | 2025-11-26 | 401289 | 1002 | C01 | 39858.5 |   |
| RE | Ranchero Eagle Operating, LLC | 2025-11-26 | 401290 | 1003 | C01 | 19929.2 |   |
| RE | Ranchero Eagle Operating, LLC | 2025-11-26 | 401292 | 1004 | C01 | 63240.2 |   |
| RE | Ranchero Eagle Operating, LLC | 2025-11-26 | 401294 | 1030 | C04 | 7081.16 |   |
| RE | Ranchero Eagle Operating, LLC | 2025-11-26 | 401295 | 1040 | C05 | 18473.8 |   |

… (48 more rows in the original file)

**Sheet: W\_U02**

| U02  Oil and condensate sold, full 8/8ths, by property and production month, July to December 2025 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Barrels. All corrections on checks through March 30, 2026 are in. For each property, product and month: add each owner's lines, then take the figure once. Every owner whose lines do not cancel out gives the same figure. |   |   |   |   |   |   |   |   |
| Property 2016 sold gas only. Gulf Bend reports the oil for 2012. |   |   |   |   |   |   |   |   |
| Property no. | Property | 2025-07 | 2025-08 | 2025-09 | 2025-10 | 2025-11 | 2025-12 | Total |
| 2001 | Kothmann Unit | 5868.34 | 5575.32 | 5889.85 | 5907.35 | 5672.4 | 5046.21 | 33959.5 |
| 2002 | Pruski Unit | 6258.88 | 6519.26 | 6632.62 | 5922.45 | 6414.74 | 5616.71 | 37364.7 |
| 2003 | Zaragoza A Unit | 4489.79 | 4278.12 | 3960.45 | 3898.39 | 4023.38 | 3697.77 | 24347.9 |
| 2004 | Zaragoza B Unit | 5609.86 | 5799.73 | 5304.86 | 5350.05 | 5042.03 | 5178.05 | 32284.6 |
| 2005 | Haverty Ranch Unit | 5080 | 5069.39 | 4695.16 | 4598.47 | 4261.32 | 4213.26 | 27917.6 |
| 2006 | Boehm-Haverty Unit | 3313.36 | 3276.1 | 3165.8 | 3112.36 | 3353.22 | 2949.09 | 19169.9 |
| 2007 | Lindqvist Unit | 6368.16 | 6215.73 | 6003.7 | 5914.8 | 5744.63 | 5540.25 | 35787.3 |
| 2008 | Tarpley GU 1 #1 | 111.46 | 140 | 75.49 | 142.49 | 99.73 | 154.79 | 723.96 |
| 2009 | Tarpley GU 2 #1 | 178.44 | 143.89 | 143.34 | 88.34 | 156.23 | 173.87 | 884.11 |
| 2010 | Cibolo Unit | 2969.29 | 2916.74 | 3205.24 | 2864.41 | 2730.09 | 2686.41 | 17372.2 |
| 2011 | San Miguel Unit | 3796.24 | 3521.25 | 3669.15 | 3250.56 | 3454.71 | 3192.93 | 20884.8 |
| 2012 | Ecleto Creek Unit | 5751.19 | 5453.74 | 5403.42 | 5045.45 | 4615.57 | 5110.1 | 31379.5 |
| 2013 | Las Animas Unit | 2779.69 | 2566.97 | 2769.74 | 2525.3 | 2654.44 | 2562.08 | 15858.2 |
| 2014 | Nueces Bluff Unit | 4606.65 | 4001.75 | 3707.16 | 3929.76 | 3569.17 | 3586.04 | 23400.5 |
| 2015 | Tarpley GU 1 #2 | 69.27 | 185.17 | 148.59 | 135.15 | 152.19 | 156.69 | 847.06 |
| 2016 | Lindqvist Unit B #1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2017 | Kothmann-Pruski Alloc 1H | 16770.3 | 15457.5 | 13447 | 13278.9 | 11438 | 10823.7 | 81215.3 |
| All |   | 74020.9 | 71120.6 | 68221.6 | 65964.2 | 63381.8 | 60687.9 | 403397 |
| Corrections already in the figures above |   |   |   |   |   |   |   |   |
| Property no. | Property | Month | Product | First reported | Now | Change | Corrected on | Reason code |
| 2002 | Pruski Unit | 2025-10 | OIL | 6308.59 | 5922.45 | -386.14 | 2026-02-26 | PPA, REV |
| 2002 | Pruski Unit | 2025-11 | OIL | 6172.97 | 6414.74 | 241.77 | 2026-02-26 | PPA, REV |
| 2007 | Lindqvist Unit | 2025-09 | OIL | 5891.3 | 6003.7 | 112.4 | 2026-01-23 | none printed |
| 2014 | Nueces Bluff Unit | 2025-07 | OIL | 4288.13 | 4606.65 | 318.52 | 2025-12-26 | PPA, REV |

**Sheet: W\_U03**

| U03  Natural gas liquids sold, full 8/8ths, by payor, October to December 2025 production |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Barrels, rounded to the hundredth after adding. Same reading of the stubs as U02. Ranchero Eagle and Nopalito report gallons: divided by 42. Corrections through March 30, 2026 are in. |   |   |   |   |   |   |   |
| Payor | Code | Note | Reported in | 2025-10 | 2025-11 | 2025-12 | Total |
| Ranchero Eagle Operating, LLC | RE |   | GAL | 2121.36 | 1921.79 | 1856.26 | 5899.41 |
| Saltgrass Petroleum Co. | SG |   | BBL | 1652.56 | 1626.2 | 1543.2 | 4821.96 |
| Tres Hermanas Energy, LLC | TH | Last production month August 2025 | none | 0 | 0 | 0 | 0 |
| Nopalito Resources Corp. | NP |   | GAL | 1501.95 | 1414.1 | 1412.41 | 4328.46 |
| Gulf Bend Crude Marketing, LP | GB | Buys crude oil only | none | 0 | 0 | 0 | 0 |
| Frio Fork Operating, LLC | FF |   | BBL | 2077.34 | 2087.96 | 2000.68 | 6165.98 |
| All |   |   |   | 7353.21 | 7050.05 | 6812.55 | 21215.8 |
| By property |   |   |   |   |   |   |   |
| Payor | Code | Property | Property no. | 2025-10 | 2025-11 | 2025-12 | Total |
| Ranchero Eagle Operating, LLC | RE | Kothmann Unit | 2001 | 498.533 | 404.243 | 424.297 | 1327.07 |
| Ranchero Eagle Operating, LLC | RE | Pruski Unit | 2002 | 488.586 | 487.603 | 440.587 | 1416.78 |
| Ranchero Eagle Operating, LLC | RE | Cibolo Unit | 2010 | 138.919 | 135.819 | 133.985 | 408.723 |
| Ranchero Eagle Operating, LLC | RE | Kothmann-Pruski Alloc 1H | 2017 | 995.323 | 894.12 | 857.394 | 2746.84 |
| Saltgrass Petroleum Co. | SG | Haverty Ranch Unit | 2005 | 371.41 | 347.9 | 342.71 | 1062.02 |
| Saltgrass Petroleum Co. | SG | Boehm-Haverty Unit | 2006 | 318.01 | 323.8 | 291.9 | 933.71 |
| Saltgrass Petroleum Co. | SG | Lindqvist Unit | 2007 | 963.14 | 954.5 | 908.59 | 2826.23 |
| Nopalito Resources Corp. | NP | Ecleto Creek Unit | 2012 | 385.384 | 363.844 | 388.336 | 1137.56 |
| Nopalito Resources Corp. | NP | Las Animas Unit | 2013 | 358.631 | 373.552 | 353.589 | 1085.77 |
| Nopalito Resources Corp. | NP | Nueces Bluff Unit | 2014 | 757.936 | 676.707 | 670.485 | 2105.13 |
| Frio Fork Operating, LLC | FF | Zaragoza A Unit | 2003 | 676.56 | 688.67 | 634.52 | 1999.75 |
| Frio Fork Operating, LLC | FF | Zaragoza B Unit | 2004 | 835.72 | 815.5 | 834.28 | 2485.5 |
| Frio Fork Operating, LLC | FF | San Miguel Unit | 2011 | 565.06 | 583.79 | 531.88 | 1680.73 |
| Corrections already in the figures above |   |   |   |   |   |   |   |
| Payor | Code | Property | Month | First reported | Now | Change | Corrected on |
| Ranchero Eagle Operating, LLC | RE | Kothmann Unit (GAL; code PPA, REV) | 2025-11 | 19162.2 | 16978.2 | -2184 | 2026-03-26 |

**Sheet: W\_U04**

| U04  Royalties to expect in box 2 of each 2025 Form 1099-MISC, by payor and recipient tax ID |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| US dollars. Owner gross, before severance tax, costs and tax withheld, on good checks dated in 2025. Owner gross = GROSS\_VAL\_AMT x PAID\_FRC, rounded to the cent on each line. Tax ID column holds the sample's tokens, not real numbers. In the live system only Tax and Trust Reporting sees this column. |   |   |   |   |   |   |
| Payors are generally not required to send a 1099-MISC to a corporation or a tax-exempt charity. Those rows are marked; a missing form there is not an error. |   |   |   |   |   |   |
| Payor | Tax ID | Recipient | Type | Box 2, royalties | Tax withheld (not in box 2) | Note |
| Ranchero Eagle Operating, LLC | T-0001 | Marjorie E. Kothmann; Marjorie E. Kothmann Revocable Living Trust | INDIV / TRUST | 708131 |   | Two owners, one form |
| Ranchero Eagle Operating, LLC | T-0002 | Kothmann Children's Trust | TRUST | 265549 |   |   |
| Ranchero Eagle Operating, LLC | T-0003 | Kothmann Land &amp; Minerals, LP | PARTNER | 847894 |   |   |
| Ranchero Eagle Operating, LLC | T-0011 | Cibolo Valley Children's Foundation | CHARITY | 119750 |   | Form may not be sent |
| Ranchero Eagle Operating, LLC | T-0012 | Pruski Cattle Company, Inc. | CORP | 253722 |   | Form may not be sent |
| Ranchero Eagle Operating, LLC | T-0015 | Lindqvist 2012 GST Trust B | TRUST | 59874.8 |   |   |
| Saltgrass Petroleum Co. | T-0007 | Estate of Dell R. Haverty | ESTATE | 416195 |   | Includes \$14,240.70 also paid to the heirs in 2025 (issue 18) |
| Saltgrass Petroleum Co. | T-0008 | Grant Haverty | INDIV | 14687.5 | 3525 | No W-9 at the payor |
| Saltgrass Petroleum Co. | T-0009 | Susan Haverty Boyle | INDIV | 14687.5 |   |   |
| Saltgrass Petroleum Co. | T-0010 | Thomas Haverty | INDIV | 14687.5 |   |   |
| Saltgrass Petroleum Co. | T-0011 | Cibolo Valley Children's Foundation | CHARITY | 34185.6 |   | Form may not be sent |
| Saltgrass Petroleum Co. | T-0014 | Lindqvist 2012 GST Trust A | TRUST | 221029 |   |   |
| Saltgrass Petroleum Co. | T-0015 | Lindqvist 2012 GST Trust B | TRUST | 221029 |   |   |
| Saltgrass Petroleum Co. | T-0016 | Tarpley Mineral Trust | TRUST | 23653.7 |   |   |
| Tres Hermanas Energy, LLC | T-0001 | Marjorie E. Kothmann Revocable Living Trust | TRUST | 3501.44 |   |   |
| Tres Hermanas Energy, LLC | T-0003 | Kothmann Land &amp; Minerals, LP | PARTNER | 7002.91 |   |   |
| Tres Hermanas Energy, LLC | T-0005 | Hector Zaragoza | INDIV | 33758.7 |   |   |
| Tres Hermanas Energy, LLC | T-0006 | Elena Ruiz | INDIV | 33758.7 |   |   |
| Tres Hermanas Energy, LLC | T-0012 | Pruski Cattle Company, Inc. | CORP | 43460.4 |   | Form may not be sent |
| Tres Hermanas Energy, LLC | T-0013 | Pruski Royalty Partners, Ltd. | PARTNER | 14005.8 |   |   |
| Tres Hermanas Energy, LLC | T-0016 | Tarpley Mineral Trust | TRUST | 14486.8 |   |   |
| Nopalito Resources Corp. | T-0001 | Marjorie E. Kothmann Revocable Living Trust | TRUST | 537.85 |   |   |
| Nopalito Resources Corp. | T-0003 | Kothmann Land &amp; Minerals, LP | PARTNER | 1075.68 |   |   |
| Nopalito Resources Corp. | T-0005 | Hector Zaragoza | INDIV | 7483.81 |   |   |
| Nopalito Resources Corp. | T-0006 | Elena Ruiz | INDIV | 7483.81 |   |   |
| Nopalito Resources Corp. | T-0007 | Estate of Dell R. Haverty | ESTATE | 195769 |   |   |
| Nopalito Resources Corp. | T-0012 | Pruski Cattle Company, Inc. | CORP | 10909.2 |   | Form may not be sent |
| Nopalito Resources Corp. | T-0013 | Pruski Royalty Partners, Ltd. | PARTNER | 2151.35 |   |   |
| Nopalito Resources Corp. | T-0014 | Lindqvist 2012 GST Trust A | TRUST | 125750 |   |   |
| Nopalito Resources Corp. | T-0015 | Lindqvist 2012 GST Trust B | TRUST | 125750 |   |   |
| Nopalito Resources Corp. | T-0016 | Tarpley Mineral Trust | TRUST | 3636.4 |   |   |
| Gulf Bend Crude Marketing, LP | T-0001 | Marjorie E. Kothmann Revocable Living Trust | TRUST | 37604.3 |   |   |
| Gulf Bend Crude Marketing, LP | T-0003 | Kothmann Land &amp; Minerals, LP | PARTNER | 75208.6 |   |   |
| Gulf Bend Crude Marketing, LP | T-0013 | Pruski Royalty Partners, Ltd. | PARTNER | 150417 |   |   |
| Frio Fork Operating, LLC | T-0004 | Zaragoza-Ruiz Minerals, LLC | LLC | 369914 |   |   |
| Frio Fork Operating, LLC | T-0005 | Hector Zaragoza | INDIV | 48609.3 |   |   |
| Frio Fork Operating, LLC | T-0006 | Elena Ruiz | INDIV | 121544 |   |   |
| Frio Fork Operating, LLC | T-0016 | Tarpley Mineral Trust | TRUST | 269963 |   |   |
| All |   |   |   | 4,918,858.99 | 3525 |   |
| Proof against cash |   |   |   |   |   |   |
|   |   | Box 2, all payors |   | 4,918,858.99 |   |   |
|   |   | Less severance tax and costs |   | -392559 |   |   |
|   |   | Less tax withheld |   | -3525 |   |   |
|   |   | Should equal cash |   | 4,522,774.86 |   |   |
|   |   | Good checks dated 2025, check register |   | 4,522,774.86 |   |   |
|   |   | Difference |   | 0 |   |   |

**Sheet: W\_U05**

| U05  Decimals on record for August 2025 production: October 20, 2025 against March 31, 2026 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| DECK\_INTEREST rows covering August 1, 2025 that were on our books at the end of each day. "None" means we had no decimal on record. 47 combinations of owner, property and interest type were on record on one date or the other; these 12 differ. |   |   |   |   |   |   |   |   |   |
| Owner no. | Owner | Property no. | Property | Interest | October 20, 2025 | March 31, 2026 | Change | Our record changed on | Why |
| 1003 | Kothmann Children's Trust | 2001 | Kothmann Unit | RI | 0.0233 | 0.0311 | 0.0078 | 2026-01-22 09:14 | Title opinion no. 2 (tract T-101) |
| 1020 | Estate of Dell R. Haverty | 2005 | Haverty Ranch Unit | RI | 0.0146 | None | -0.0146 | 2025-11-12 11:12 | Estate distributed to heirs |
| 1020 | Estate of Dell R. Haverty | 2006 | Boehm-Haverty Unit | RI | 0.011 | None | -0.011 | 2025-11-12 12:12 | Estate distributed to heirs |
| 1021 | Grant Haverty | 2005 | Haverty Ranch Unit | RI | None | 0.0049 | 0.0049 | 2025-11-12 11:14 | Heir's share from June 1, 2025 |
| 1021 | Grant Haverty | 2006 | Boehm-Haverty Unit | RI | None | 0.0037 | 0.0037 | 2025-11-12 12:14 | Heir's share from June 1, 2025 |
| 1022 | Susan Haverty Boyle | 2005 | Haverty Ranch Unit | RI | None | 0.0049 | 0.0049 | 2025-11-12 11:15 | Heir's share from June 1, 2025 |
| 1022 | Susan Haverty Boyle | 2006 | Boehm-Haverty Unit | RI | None | 0.0037 | 0.0037 | 2025-11-12 12:15 | Heir's share from June 1, 2025 |
| 1023 | Thomas Haverty | 2005 | Haverty Ranch Unit | RI | None | 0.0049 | 0.0049 | 2025-11-12 11:16 | Heir's share from June 1, 2025 |
| 1023 | Thomas Haverty | 2006 | Boehm-Haverty Unit | RI | None | 0.0037 | 0.0037 | 2025-11-12 12:16 | Heir's share from June 1, 2025 |
| 1040 | Pruski Cattle Company, Inc. | 2013 | Las Animas Unit | RI | 0.0159 | 0.0199 | 0.004 | 2025-11-05 11:20 | Our earlier decimal was too low |
| 1060 | Tarpley Mineral Trust | 2007 | Lindqvist Unit | OR | 0.005 | None | -0.005 | 2026-02-10 08:52 | Override ended July 31, 2025 |
| 1060 | Tarpley Mineral Trust | 2014 | Nueces Bluff Unit | RI | 0.0066 | None | -0.0066 | 2025-11-20 15:33 | False entry, since deleted (issue 19) |

… (4 more sheets in the original file: W\_U06, W\_U07, W\_U08, Exceptions\_Issues)

## Royalty\_Revenue\_Memo.docx

[Open the file](output/Royalty_Revenue_Memo.docx) · Word document, 40 KB

**Memo**

**To:** Lauren Stewart **Date:** April 24, 2026

**Subject:** Royalty and revenue data model: what to sign Tuesday, and what cannot wait

The model is ready to sign. It answers all eight uses from the sample, and cash ties to the check register to the cent. On Tuesday I need each lead to agree to the points below and Ngozi to rule on four exceptions. **One thing cannot wait for Tuesday: Betty's Cibolo claim letter must come out of the April 30 batch. The payor is right and we are wrong.**

#### Act now

| **What the records show**                                                                                                                                                                       | **Dollars\***                                 | **Who** | **What to do**                                                                       |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------|---------|--------------------------------------------------------------------------------------|
| **Cibolo Foundation claim is wrong.** The unit grew from 580 to 655.42 acres on June 1, 2025, so the Foundation's share fell. Our deck was never updated. Lindqvist Trust B has the same error. | \$9,100.20 claimed, not owed                  | Betty   | Pull the letter. Correct both deck entries.                                          |
| **Kothmann Children's Trust is underpaid on a second property**, the allocation well. Nobody is chasing it, and our own deck is wrong too.                                                      | \$55,968.11 owed, growing                     | Betty   | Correct the deck. Send Ranchero Eagle a title package for 1187-07.                   |
| **Kothmann Children's Trust, Kothmann Unit.** Ranchero Eagle has had our package since January 26 and gives no date.                                                                            | \$50,059.15 owed since Nov. 2024              | Betty   | Press for a date. Add the years back to August 2016, which are not in the sample.    |
| **Pruski Royalty Partners has been paid nothing on its override.** The division order mailed December 9 never went back.                                                                        | \$19,146.89 held                              | Betty   | Get it signed and returned.                                                          |
| **Grant Haverty has no W-9 at Saltgrass**, which is sending 24% of his money to the IRS.                                                                                                        | \$5,081.44 withheld, about \$540 more a month | Patrick | Get the W-9 in. Check that his 2025 return claims the \$3,525.00 withheld that year. |
| **Haverty Estate was paid for August 2025 (Boehm-Haverty) as well as the heirs.** Saltgrass has not finished moving the family over.                                                            | \$2,461.35 overpaid                           | Betty   | Tell Saltgrass and the executor. Do not distribute it.                               |
| **Haverty 1099s overlap.** Some 2025 money was paid to the heirs before it was taken back from the Estate.                                                                                      | \$14,240.70 on both                           | Patrick | Warn the Estate's and heirs' tax preparers.                                          |
| **Elena Ruiz, Zaragoza B.** Frio Fork switched two digits. Two of four months are still not corrected.                                                                                          | \$116.87 owed                                 | Betty   | Ask for the rest.                                                                    |
| **A login named TEMP2 put two bad entries in the deck.** One credited Tarpley with a property it does not own, and stood on October 20 when statements went out.                                | None found                                    | Ngozi   | Find the user, close the login. Check Tarpley's statement.                           |

\*Owner's share before tax and costs, on checks through March 2026; the W-9 figure is tax actually withheld. In all, clients are owed **\$125,291.02**, all but \$116.87 of it by Ranchero Eagle.

#### What I decided where the interviews disagreed

- **"The decimal" is four facts, each with its own name:** what the owner is entitled to, what our deck says, what the division order says, and what the stub used. The entitled decimal, worked out from Linh's land records, is the test for the other three. Betty asked for a single decimal. That would have hidden most of the table above.

- **Corrections are added, never written over.** Carmen asked for replacement. The old line was paid on a real check, so replacing it breaks the tie to the bank. Clients will still see one net number.

- **An owner is not a tax ID.** Patrick asked for them to be the same. Marjorie Kothmann and her trust share a tax ID but own different interests. Tax IDs are held apart, where only Tax can see them.

- **A property keeps our number for life.** Linh suggested the Railroad Commission number, but 17423 belongs to two of our properties. With our number, Emeka's history survives a sale like Tres Hermanas to Nopalito.

- **Barrels are read once per property, not added across stubs.** Every owner's stub repeats the full volume. Adding them, as Emeka suggested, gives 1,283,320 barrels of oil for July to December 2025. The right figure is 403,397.

- **A check is known by payor and number together.** Fifty check numbers in the sample were used by two payors.

- **A well is one wellbore, and it can cross two units.** Linh said a well sits in one unit. The Kothmann-Pruski well sits in two, and that is where the second Kothmann underpayment is.

#### What I need each of you to agree to

| **Who** | **Please agree that**                                                                                                                                                                                                                                                                            |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Carmen  | Every stub line is kept, and reports show the net. A voided check never counts. Its replacement counts on its own date.                                                                                                                                                                          |
| Betty   | The deck is our record, not proof of what is owed. No claim goes out until it is checked against the entitled decimal. A deck change adds an entry and keeps the old one.                                                                                                                        |
| Linh    | Your title, lease and unit records decide the entitled decimal, so every change to them goes to Betty as a task she closes. Please confirm two assumptions: land released by depth from lease L-0166 still counts as leased, and the new Pruski override covers every well now on that property. |
| Emeka   | One barrel figure per property, product and month. A well counts once, however many laterals it has.                                                                                                                                                                                             |
| Patrick | 1099s are added up by payor and tax ID. Only your group sees tax IDs.                                                                                                                                                                                                                            |
| Lauren  | The check of paid against entitled runs every quarter, and Betty and Linh both answer for the result. Access is kept as a read-only copy after it is switched off.                                                                                                                               |

#### Exceptions I want from Ngozi

1.  **Two sets of dates on the deck record:** the months a decimal covers, and when we had it on file. Without both, we cannot say what we had on a past date (use U05).

2.  **Decimals kept to eight places, not six.** At six, 419 of the 447 good checks no longer tie to the cent.

3.  **23 kinds of record, not 20.** Testing a decimal needs land and checks in one model, so it cannot be split. If refused, three can be folded in, at a cost set out in the dictionary.

4.  **Two items on the check kept though they could be worked out:** its amount and its payor. The tie needs an amount that does not come from the stub, and a check number means nothing without its payor.

#### Limits

What we had on file before January 2025 cannot be recovered, because changes were not logged. I left out anything no use asks for: owner addresses and trustees, gas heating value, prices, original lessees. Statements will need addresses. **If anyone needs one of these, name the use on Tuesday and it goes in.** Other assumptions are on the last tab of the dictionary.
