# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## BPASC\_DW\_Naming\_Conventions\_v1.1.docx

[Open the file](inputs/BPASC_DW_Naming_Conventions_v1.1.docx) · Word document, 38 KB

#### Data Warehouse Naming Conventions

Brush Park Arts Services Cooperative  
Version 1.0, 6 May 2019, Monique Arnold  
Version 1.1, 16 August 2021, additions for the fundraising build

##### Tables

- Dimension tables start with Dim and fact tables start with Fact: DimVenue, FactTicketSales.

- Capitalize each word and do not use underscores.

- Staging tables go in the stg schema and keep the names used in the source file.

- Report tables go in the rpt schema. Name them so that the report can be recognized.

##### Columns

- Every dimension has an integer key made by the warehouse, named for the table plus Key: VenueKey.

- The number used by the source system is kept alongside it, normally ending in ID or No.

- Shorten words where the name is getting long. Use the list below if the word is there.

- Dates are datetime. Money is the money type.

- Yes/no columns end in Flg, or start with Is.

- Every table has LoadDate.

##### Unknown values

Each dimension has a row with key 0 called Unknown. Facts point to it when the source gives no match.

##### History

DimCustomer keeps history, with RowStartDate, RowEndDate and IsCurrent. The other dimensions are overwritten.

##### Additions for the fundraising build (August 2021)

- The fundraising tables come from the contractor’s toolkit, which writes names in capitals with underscores. This is accepted for those tables.

- Keys end in \_SK. Flags end in \_IND and hold Y or N. Load times are LOAD_DTTM and UPD_DTTM.

- The unknown row in the fundraising dimensions has key -1.

- DIM_MBR_LVL also keeps history, with EFF_DT, EXP_DT and CURR_IND.

##### Abbreviations

| **Short form** | **Word**                          | **Added** |
|----------------|-----------------------------------|-----------|
| Addr           | Address                           | 2019      |
| Amt            | Amount                            | 2019      |
| Cd             | Code                              | 2019      |
| Cust           | Customer                          | 2019      |
| Desc           | Description                       | 2019      |
| Disc           | Discount                          | 2019      |
| Dt             | Date, or date and time            | 2019      |
| Flg            | Flag                              | 2019      |
| FY             | Fiscal year                       | 2019      |
| Mo             | Month                             | 2019      |
| No             | Number                            | 2019      |
| Org            | Member organization               | 2019      |
| Perf           | Performance                       | 2019      |
| Promo          | Promotion                         | 2019      |
| Qty            | Quantity                          | 2019      |
| Svc            | Service                           | 2019      |
| Tkt            | Ticket                            | 2019      |
| Yr             | Year                              | 2019      |
| ACK            | Acknowledgment                    | 2021      |
| CAMP           | Campaign                          | 2021      |
| CONTRIB        | Contribution                      | 2021      |
| CT             | Count                             | 2021      |
| CURR           | Current                           | 2021      |
| EFF            | Effective                         | 2021      |
| EXP            | Expiration; also end of a version | 2021      |
| HH             | Household                         | 2021      |
| LVL            | Level                             | 2021      |
| MBR            | Member; membership                | 2021      |
| NM             | Name                              | 2021      |
| PLDG           | Pledge                            | 2021      |
| PMT            | Payment                           | 2021      |
| SOLIC          | Solicitor                         | 2021      |
| TRANS          | Transaction                       | 2021      |
| TYP            | Type                              | 2021      |

## BPASC\_DW\_object\_inventory\_2026-03-02.xlsx

[Open the file](inputs/BPASC_DW_object_inventory_2026-03-02.xlsx) · Excel workbook, 26 KB

**Sheet: Export notes**

| Source | Server BPDW01, database BPASC\_DW, SQL Server 2017 |
|---|---|
| Exported | 2026-03-02 |
| Exported by | Darnell Morris, Brush Park Arts Services Cooperative |
| Covers | Schemas dbo (core warehouse) and rpt (reports). The stg schema is left out because landing tables keep the names the source systems use. |
| Reads | Queries touching the object, 1 March 2025 to 28 February 2026. |
| Times | All times are Detroit local time unless the description says UTC. |
| Migration | "Do not migrate" objects will be dropped with the old server and need no new name. |
| Descriptions | From the extended properties, with gaps filled in from the load jobs. |

**Sheet: Objects**

| Schema | Object | Type | Created | Modified | Rows | Reads, 12 months | Migration | Description |
|---|---|---|---|---|---|---|---|---|
| dbo | BRG\_CUST\_HH | Table | 2021-08-23 | 2021-11-30 | 391870 | 14820 | Migrate | Links people to households, past and present |
| dbo | DIM\_CAMPAIGN | Table | 2021-08-23 | 2024-10-08 | 1296 | 33790 | Migrate | Fundraising campaigns and appeals |
| dbo | dim\_email\_campaigns | Table | 2023-05-16 | 2024-08-27 | 6402 | 20871 | Migrate | Emails sent to a list through the mailing service |
| dbo | DIM\_FUND | Table | 2021-08-23 | 2024-10-08 | 742 | 35107 | Migrate | Funds gifts are credited to |
| dbo | DIM\_HH | Table | 2021-08-23 | 2023-04-12 | 268114 | 60212 | Migrate | Households |
| dbo | DIM\_MBR\_LVL | Table | 2021-10-04 | 2024-01-09 | 213 | 27741 | Migrate | Membership levels. New row when dues or benefits change |
| dbo | dim\_promo\_codes | Table | 2023-02-07 | 2025-03-04 | 1938 | 18225 | Migrate | Promotion codes set up in ticketing |
| dbo | DIM\_SOLICITOR | Table | 2021-08-30 | 2022-02-15 | 87 | 9054 | Migrate | Development staff and volunteers credited with gifts |
| dbo | DimCustomer | Table | 2019-05-14 | 2025-02-11 | 412386 | 188703 | Migrate | Ticket buyers and donors. New row when name, address or household changes |
| dbo | DimDate | Table | 2019-05-14 | 2025-11-18 | 7672 | 96544 | Migrate | One row per calendar day, 2010 to 2030, plus rows 0 and -1 for unknown |
| dbo | DimOrganization | Table | 2019-05-14 | 2024-07-02 | 9 | 41210 | Migrate | One row per member organization of the Cooperative |
| dbo | DimPerformance | Table | 2019-05-14 | 2024-03-19 | 18844 | 131077 | Migrate | One row per performance, timed entry or class session with tickets on sale |
| dbo | DimPriceType | Table | 2019-06-03 | 2022-10-11 | 164 | 57320 | Migrate | Full price, senior, student, complimentary and so on |
| dbo | DimSalesChannel | Table | 2019-06-03 | 2021-01-26 | 6 | 30466 | Migrate | Box office, web, phone, partner |
| dbo | DimVenue | Table | 2019-05-14 | 2023-09-05 | 38 | 22918 | Migrate | Halls, theatres and galleries |
| dbo | fact\_attendance\_scans | Table | 2023-02-07 | 2025-09-16 | 4260981 | 102554 | Migrate | One row per ticket or membership card scanned at a door |
| dbo | fact\_email\_sends | Table | 2023-05-16 | 2024-08-27 | 19874036 | 44190 | Migrate | One row per email per recipient |
| dbo | FactTicketSales | Table | 2019-06-10 | 2025-02-11 | 6918452 | 240915 | Migrate | One row per seat sold or returned |
| dbo | FactTicketSales\_BAK\_20220614 | Table | 2022-06-14 | 2022-06-14 | 4107733 | 0 | Do not migrate | Copy taken before the 2022 fee correction |
| dbo | FCT\_CONTRIBUTION | Table | 2021-08-30 | 2025-06-24 | 538209 | 88246 | Migrate | One row per gift, per fund |
| dbo | FCT\_MBR\_TRANS | Table | 2021-10-04 | 2025-06-24 | 302618 | 70339 | Migrate | One row per join, renewal, upgrade, downgrade or cancellation |
| dbo | FCT\_PLEDGE\_PMT | Table | 2021-09-13 | 2022-12-06 | 71455 | 12683 | Migrate | One row per scheduled pledge payment |
| rpt | MEMBERSHIP\_RENEWAL\_RPT | Table | 2022-01-25 | 2024-01-09 | 4318 | 11946 | Migrate | Renewals by member organization, level and expiry month, rebuilt monthly |
| rpt | MonthlySalesByOrg | Table | 2019-09-09 | 2023-07-18 | 7104 | 15602 | Migrate | Ticket sales by member and month, rebuilt nightly |
| rpt | tmp\_gala\_2023\_list | Table | 2023-03-28 | 2023-04-17 | 611 | 0 | Do not migrate | Seating list for a 2023 benefit, loaded by hand |
| rpt | vw\_donor\_summary | View | 2021-12-07 | 2025-01-14 |   | 26377 | Migrate | One row per donor with giving totals |

**Sheet: Columns**

| Schema | Object | No. | Column | Data type | Nullable | Key | References | Description |
|---|---|---|---|---|---|---|---|---|
| dbo | BRG\_CUST\_HH | 1 | CUST\_SK | int | No | PK, FK | dbo.DimCustomer.CustomerKey | Person |
| dbo | BRG\_CUST\_HH | 2 | HH\_SK | int | No | PK, FK | dbo.DIM\_HH.HH\_SK | Household |
| dbo | BRG\_CUST\_HH | 3 | ROLE\_CD | char(2) | No |   |   | HD head, SP spouse or partner, OT other |
| dbo | BRG\_CUST\_HH | 4 | ALLOC\_FCTR | decimal(5,4) | No |   |   | Share of household giving credited to the person; shares in a household add to 1 |
| dbo | BRG\_CUST\_HH | 5 | EFF\_DT | date | No |   |   | First day in the household |
| dbo | BRG\_CUST\_HH | 6 | EXP\_DT | date | Yes |   |   | Last day in the household; null if still in it |
| dbo | BRG\_CUST\_HH | 7 | CURR\_IND | char(1) | No |   |   | Y = still in the household |
| dbo | BRG\_CUST\_HH | 8 | LOAD\_DTTM | datetime2(0) | No |   |   | Row first loaded |
| dbo | BRG\_CUST\_HH | 9 | BATCH\_NO | int | No |   |   | Load run that wrote the row |
| dbo | DIM\_CAMPAIGN | 1 | CAMP\_SK | int | No | PK |   | Warehouse key |
| dbo | DIM\_CAMPAIGN | 2 | CAMP\_NO | varchar(10) | No |   |   | Campaign number in the fundraising system |
| dbo | DIM\_CAMPAIGN | 3 | ORG\_CD | char(3) | No |   |   | Member running the campaign |
| dbo | DIM\_CAMPAIGN | 4 | CAMP\_NM | varchar(80) | No |   |   | Campaign name |
| dbo | DIM\_CAMPAIGN | 5 | CAMP\_TYP\_CD | char(2) | No |   |   | AN annual, CP capital, EV event, EN endowment |
| dbo | DIM\_CAMPAIGN | 6 | STRT\_DT | date | Yes |   |   | First day |
| dbo | DIM\_CAMPAIGN | 7 | END\_DT | date | Yes |   |   | Last day |
| dbo | DIM\_CAMPAIGN | 8 | GOAL\_AMT | decimal(18,2) | Yes |   |   | Campaign goal |
| dbo | DIM\_CAMPAIGN | 9 | LOAD\_DTTM | datetime2(0) | No |   |   | Row first loaded |
| dbo | DIM\_CAMPAIGN | 10 | UPD\_DTTM | datetime2(0) | Yes |   |   | Row last changed by a load |
| dbo | DIM\_CAMPAIGN | 11 | BATCH\_NO | int | No |   |   | Load run that wrote the row |
| dbo | dim\_email\_campaigns | 1 | campaign\_key | int | No | PK |   | Warehouse key |
| dbo | dim\_email\_campaigns | 2 | campaign\_id | varchar(24) | No |   |   | ID issued by the mailing service |
| dbo | dim\_email\_campaigns | 3 | org\_code | char(3) | No |   |   | Sending member |
| dbo | dim\_email\_campaigns | 4 | campaign\_name | varchar(120) | No |   |   | Internal name of the email |
| dbo | dim\_email\_campaigns | 5 | subject\_line | varchar(200) | Yes |   |   | Subject line as sent |
| dbo | dim\_email\_campaigns | 6 | list\_name | varchar(80) | Yes |   |   | List it was sent to |
| dbo | dim\_email\_campaigns | 7 | sent\_at | datetime2(3) | Yes |   |   | Moment sending began, UTC |
| dbo | dim\_email\_campaigns | 8 | dw\_loaded\_at | datetime2(3) | No |   |   | Row loaded |
| dbo | DIM\_FUND | 1 | FUND\_SK | int | No | PK |   | Warehouse key |
| dbo | DIM\_FUND | 2 | FUND\_NO | varchar(10) | No |   |   | Fund number in the fundraising system |
| dbo | DIM\_FUND | 3 | ORG\_CD | char(3) | No |   |   | Member that owns the fund |
| dbo | DIM\_FUND | 4 | FUND\_NM | varchar(80) | No |   |   | Fund name |
| dbo | DIM\_FUND | 5 | RSTR\_CD | char(1) | No |   |   | U unrestricted, T purpose or time restricted, P permanently restricted |
| dbo | DIM\_FUND | 6 | GL\_ACCT\_NO | varchar(20) | Yes |   |   | General ledger account number the gift posts to |
| dbo | DIM\_FUND | 7 | ACTV\_IND | char(1) | No |   |   | Y = open to new gifts |
| dbo | DIM\_FUND | 8 | LOAD\_DTTM | datetime2(0) | No |   |   | Row first loaded |
| dbo | DIM\_FUND | 9 | UPD\_DTTM | datetime2(0) | Yes |   |   | Row last changed by a load |
| dbo | DIM\_FUND | 10 | BATCH\_NO | int | No |   |   | Load run that wrote the row |
| dbo | DIM\_HH | 1 | HH\_SK | int | No | PK |   | Warehouse key |
| dbo | DIM\_HH | 2 | HH\_NO | varchar(12) | No |   |   | Household number in the fundraising system |
| dbo | DIM\_HH | 3 | ORG\_CD | char(3) | No |   |   | Member that owns the record |
| dbo | DIM\_HH | 4 | HH\_NM | varchar(80) | Yes |   |   | Name line, e.g. The Alvarado Household |
| dbo | DIM\_HH | 5 | ADDR\_LN1 | varchar(60) | Yes |   |   | Street address |
| dbo | DIM\_HH | 6 | CITY\_NM | varchar(40) | Yes |   |   | City |
| dbo | DIM\_HH | 7 | ST\_CD | char(2) | Yes |   |   | Postal state abbreviation |
| dbo | DIM\_HH | 8 | ZIP\_CD | varchar(10) | Yes |   |   | ZIP or ZIP+4 |
| dbo | DIM\_HH | 9 | CUST\_CT | int | Yes |   |   | Number of people in the household |
| dbo | DIM\_HH | 10 | LOAD\_DTTM | datetime2(0) | No |   |   | Row first loaded |
| dbo | DIM\_HH | 11 | UPD\_DTTM | datetime2(0) | Yes |   |   | Row last changed by a load |
| dbo | DIM\_HH | 12 | BATCH\_NO | int | No |   |   | Load run that wrote the row |
| dbo | DIM\_MBR\_LVL | 1 | MBR\_LVL\_SK | int | No | PK |   | Warehouse key |
| dbo | DIM\_MBR\_LVL | 2 | MBR\_LVL\_CD | varchar(6) | No |   |   | Level code in the fundraising system |
| dbo | DIM\_MBR\_LVL | 3 | ORG\_CD | char(3) | No |   |   | Member organization that offers the level |
| dbo | DIM\_MBR\_LVL | 4 | MBR\_LVL\_NM | varchar(50) | No |   |   | Level name, e.g. Dual, Family, Patron |
| dbo | DIM\_MBR\_LVL | 5 | DUES\_AMT | decimal(18,2) | No |   |   | Annual dues |
| dbo | DIM\_MBR\_LVL | 6 | ADMIT\_CT | smallint | Yes |   |   | People admitted free on one card |
| dbo | DIM\_MBR\_LVL | 7 | GUEST\_CT | smallint | Yes |   |   | Guest passes a year |
| dbo | DIM\_MBR\_LVL | 8 | EFF\_DT | date | No |   |   | First day this version applies |
| dbo | DIM\_MBR\_LVL | 9 | EXP\_DT | date | Yes |   |   | Last day this version applies; null on the current version |

… (256 more rows in the original file)

## Working\_Group\_Minutes\_2026-02-24.pdf

[Open the file](inputs/Working_Group_Minutes_2026-02-24.pdf) · PDF, 77 KB

```
--- page 1 of 4 ---
Members’ Data Standards Working Group
Minutes of the meeting of Tuesday, 24 February 2026, 1:30 to 3:40 p.m.
Brush Park Arts Services Cooperative, conference room, Detroit
Present
For
Agnieszka Jordan (chair)
Rouge River Museum of Industry
Latoya Mejia
Grand Boulevard Theatre
Delia Austin
Palmer Park Opera
Charlotte Matthews
Detroit River Chamber Orchestra
Patrick Foster (minutes)
Chene Street Children’s Museum
Tuan Williamson, Technical Services Manager
Brush Park Arts Services Cooperative
Darnell Morris, Data Warehouse Specialist
Brush Park Arts Services Cooperative
Christopher Papadakis (guest)
Northline Reporting, contractor for the new marts
1. Background
Mr. Williamson confirmed that the warehouse moves from SQL Server to a hosted PostgreSQL 16 
service over the weekend of 27 and 28 June 2026. From May, Northline Reporting and analysts at 
three members will build marts there themselves. Until now only Cooperative staff have created 
tables. Mr. Papadakis said that his team had found three styles of naming in the present 
warehouse and had no way to tell which to follow. The 2019 conventions (version 1.1) will be 
replaced by a full standard, version 2.0.
2. Names
D1.
Names are lower case with underscores between words, and never need quotation marks 
in PostgreSQL. Letters, digits and underscores only. Words are in the singular.
D2.
Table and column names are no longer than 30 characters, because the members’ 
reporting tool cuts headings at 30. Constraint and index names may run to PostgreSQL’s 
own limit.
D3.
Tables carry their kind as a prefix: dim_, fact_ and bridge_. The Cooperative will set a 
prefix for summary tables. Views are named as tables would be, with nothing to mark 
them as views.
D4.
Every column name ends in a class word that says what kind of value it holds, and each 
class word has one written form and one PostgreSQL data type (or one family, where 
length or precision varies). The Cooperative will settle the list.
D5.
The business terms in Annex A are used in names, in place of the words shown beside 
them.
D6.
Words are spelled out unless they are on the approved abbreviation list. Once a word is 
on the list, the short form is always used. One short form stands for one word only. No 
word of eight letters or fewer goes on the list, and no word goes on it that the present 
Data Standards Working Group, 24 February 2026   Page 1

--- page 2 of 4 ---
inventory does not call for. Org, for a member organization, is on the list. Initialisms in 
everyday use, such as GL, may be added. Class words are outside this rule. Ms. Mejia 
asked that the list be kept short.
3. Keys and identifiers
D7.
Keys made by the warehouse end in _key. Identifiers issued by a source system end in _id, 
whatever the source calls them. Codes from a fixed list end in _code.
D8.
A foreign key column has the same name as the key it points to. Where a table points to 
the same dimension twice, or to the date dimension, the role goes in front: sale_date_key.
D9.
The date dimension keeps its YYYYMMDD integer key. All other warehouse keys carry no 
meaning.
D10.
In every dimension, key -1 means unknown and key -2 means not applicable. Key 0 is 
withdrawn. Foreign keys in fact tables are never null.
4. Values
D11.
Money is in US dollars, exact to the cent. Floating-point types are not used for money, 
rates or percentages.
D12.
Percentages are held as percentages: 15 percent is 15.00, not 0.15.
D13.
A day is held as a date. A moment is held with its time zone, and reports show it in Detroit 
time. Yes/no values are true or false.
D14.
Dimensions that keep history all use the same column names, and so do the columns 
recording when and by which run a row was loaded. The Cooperative will settle both sets.
5. Layers
D15.
There are four layers, each in its own schema or schemas: landing (as delivered, source 
names kept), core (shared dimensions and facts), mart (by subject) and work (temporary, 
cleared weekly). Members and contractors may create objects in mart and work only. The 
Cooperative will set the schema names.
6. Existing objects and later changes
D16.
All core and report objects are renamed at the June migration. Report objects move to the 
mart layer. Views under the old names will be kept until 31 December 2026, and then 
dropped. New objects follow the standard from the day it is adopted.
D17.
Anyone needing an exception, a new abbreviation or a new business term applies in 
writing to the Cooperative’s Data Warehouse Specialist, who answers within ten business 
days. This group hears disagreements. Exceptions are logged and lapse after twelve 
months unless renewed. The standard is reviewed each March.
7. What the standard should cover
The group asked that version 2.0 cover: purpose and scope; layers and schemas; table names; 
column names; class words and data types; abbreviations; business terms; keys, constraints and 
Data Standards Working Group, 24 February 2026   Page 2

--- page 3 of 4 ---
indexes; dimension, fact and bridge table design, including the statement of grain; history; load 
columns; nulls and unknown values; summary tables and views in marts; comments on tables 
and columns; existing objects; and exceptions and changes. Ms. Austin asked for right and wrong 
examples drawn from our own tables. Mr. Papadakis asked for rules firm enough for his team to 
check a table against before handing it over.
8. Next meeting
Thursday, 26 March 2026, 1:30 p.m. Version 2.0 will be put forward for adoption.
Data Standards Working Group, 24 February 2026   Page 3

--- page 4 of 4 ---
Annex A. Business terms agreed on 24 February 2026
Term
Meaning
Replaces
constituent
A person, business or foundation on record with a 
member, as buyer, giver, cardholder or recipient of 
mail
customer, patron, donor
household
Constituents who share an address and are written to 
together
family, HH
org
A member organization of the Cooperative. “Member” 
is not used in names, since members also have 
members.
member, client
membership
What a person buys from a museum or theatre in order 
to belong to it
member
membership level
The class of membership, such as Dual or Family
tier, category
gift
Money or property given, whether or not something 
comes back
contribution, donation, 
giving
pledge
A promise to give, paid in one or more pledge payments
commitment
gift officer
The staff member or volunteer credited with a gift
solicitor, fundraiser
campaign
A fundraising campaign or appeal, and nothing else
appeal, drive
mailing
One email sent to a list
email campaign, e-blast
production
The title under which performances are grouped, 
including an exhibition
show, title
performance
One dated occasion that tickets are sold for, including a 
timed entry
event
venue
A hall, theatre or gallery
facility, location
price type
Full price, senior, student and so on
ticket type
promotion
An offer with a code the buyer enters
promo code, offer
admission
One ticket or card scanned at a door
attendance, scan, visit
Data Standards Working Group, 24 February 2026   Page 4
```
