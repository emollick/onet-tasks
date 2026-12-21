# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CUST\_MART\_steward\_intake.xlsx

[Open the file](inputs/CUST_MART_steward_intake.xlsx) · Excel workbook, 10 KB

**Sheet: Objects**

| CUST\_MART steward intake - objects |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Stewards answered in their own words. Row counts filled in by EDW from the 2/9 extract. |   |   |   |   |   |   |   |   |   |   |
| Object | Type | Rows | Subject area | Owning department | Steward | Steward network ID | Where the data comes from | How often it loads | How long we keep it | Answered |
| DIM\_CUSTOMER | Table | 8214667 | Customer | Loyalty Marketing | Christina Ramos | CRAMOS | CRM (Dynamics 365) | Nightly, after the 1:30 CRM export | As long as they are a customer, then 3 years | 2026-01-29 |
| DIM\_CUSTOMER\_ADDRESS | Table | 9870412 | Customer | Loyalty Marketing | Christina Ramos | CRAMOS | Customer hub, after address cleanse | Nightly | Same as the customer record | 2026-01-29 |
| DIM\_HOUSEHOLD | Table | 4406218 | Customer | Loyalty Marketing | Christina Ramos | CRAMOS | Outside data vendor append file | Once a month when the vendor file lands | 24 months, per vendor contract | 2026-01-29 |
| DIM\_LOYALTY\_ACCOUNT | Table | 6118930 | Loyalty | Loyalty Marketing | Christina Ramos | CRAMOS | Rewards platform | Nightly | Until the account closes, then 3 years | 2026-01-29 |
| DIM\_LOYALTY\_TIER | Table | 9 | Loyalty | Loyalty Marketing | Christina Ramos | CRAMOS | Rewards platform | Only when we change the program. Last time was Jan 2025 | Keep them all, we compare back to the old program | 2026-01-29 |
| DIM\_OFFER | Table | 48116 | Marketing | Loyalty Marketing | Christina Ramos | CRAMOS | Promo Manager | Nightly | 7 years, vendor funding audits | 2026-01-29 |
| FACT\_LOYALTY\_TXN | Table | 611482907 | Loyalty | Loyalty Marketing | Christina Ramos | CRAMOS | Store registers (POS) | Every 15 minutes while stores are open | 7 years | 2026-01-29 |
| FACT\_POINTS\_BALANCE\_DLY | Table | 5904118276 | Loyalty | Loyalty Marketing | Christina Ramos | CRAMOS | Rewards platform | Nightly snapshot | 5 years, Finance uses it for the points liability | 2026-01-29 |
| FACT\_OFFER\_REDEMPTION | Table | 94310552 | Marketing | Loyalty Marketing | Christina Ramos | CRAMOS | Store registers (POS) | Every 15 minutes, same job as the loyalty transactions | 7 years, goes with the offers | 2026-01-29 |
| FACT\_CREDIT\_APP | Table | 402655 | Credit | Credit Services | Henry Patterson | HPATTERSON | Commonwealth Heritage Bank file | One file a day, about 6 am | 25 months from the decision (Reg B) | 2026-01-30 |
| FACT\_CREDIT\_ACCT\_MTH | Table | 19874003 | Credit | Credit Services | Henry Patterson | HPATTERSON | Commonwealth Heritage Bank file | Third business day each month | While the account is open, then 5 years | 2026-01-30 |
| FACT\_EMAIL\_ENGAGEMENT | Table | 1288450931 | Marketing | Digital Marketing | Ebony Carroll | ECARROLL | Email service provider | Hourly | 13 months | 2026-02-02 |
| FACT\_CONSENT\_EVENT | Table | 22410877 | Customer | Privacy Office | Delia Khoury | DKHOURY | Web preference center, about 85% of rows. Store and phone consents come through CRM | Nightly, both feeds | 10 years | 2026-02-03 |
| DIM\_PET | Table | 2307741 | Pet services | Pet Health | Brittany Bell | BBELL | Pet pharmacy system | Nightly | While the pet profile is active, then 2 years | 2026-02-04 |
| FACT\_PET\_RX\_ORDER | Table | 3664209 | Pet services | Pet Health | Brittany Bell | BBELL | Pet pharmacy system | Nightly | 5 years | 2026-02-04 |
| DIM\_FARM\_EXEMPTION | Table | 318842 | Tax | Tax Accounting | Maria Morales | MMORALES | Exemption certificate system | Sundays | While the certificate is good, then 4 years | 2026-01-27 |
| FACT\_SURVEY\_RESPONSE | Table | 1974336 | Marketing | Digital Marketing | Ebony Carroll | ECARROLL | Survey vendor | Monday mornings | 18 months | 2026-02-02 |
| XREF\_CUSTOMER\_ID | Table | 24118059 | Customer | Data Management | Rachel Bennett | RBENNETT | Customer hub | Nightly | Never purged | 2026-01-26 |
| V\_CUSTOMER\_360 | View |   | Customer | Loyalty Marketing | Christina Ramos | CRAMOS | View | View | n/a | 2026-01-29 |
| V\_CREDIT\_APP\_SUMMARY\_MTH | View |   | Credit | Credit Services | Henry Patterson | HPATTERSON | View | View | n/a | 2026-01-30 |
| V\_STORE\_OFFER\_DLY | View |   | Marketing | Loyalty Marketing | Christina Ramos | CRAMOS | View | View | n/a | 2026-01-29 |

**Sheet: Column questions**

| CUST\_MART steward intake - column questions |   |   |   |   |
|---|---|---|---|---|
| Only the columns the stewards were asked about. Everything else goes by name, comment and the text profile. |   |   |   |   |
| Object | Column | Question | Steward answer | Answered by |
| DIM\_CUSTOMER | ALT\_ID\_TXT | What is this? | Driver's license number. Registers ask for it on paper check purchases and it comes over through CRM. | Christina Ramos |
| DIM\_CUSTOMER | CHURN\_SCORE | Vendor or ours? | Ours. The analytics team scores each customer every month. | Christina Ramos |
| DIM\_LOYALTY\_ACCOUNT | REFERRED\_BY\_NBR | Referred by whom? | Member number of the customer who sent them to us. Both get 500 points. | Christina Ramos |
| DIM\_LOYALTY\_TIER | (all) | Which columns does the public see? | Tier name, minimum spend, points multiplier and the benefit text are all on the Fencerow Rewards page. Cost per member is not and should never be. | Christina Ramos |
| DIM\_OFFER | (all) | Which columns does the public see? | Headline, terms, discount amount, start and end dates. These go in the circular and on the web. Offer code, type, segment, vendor number, funding and margin stay in house. | Christina Ramos |
| FACT\_OFFER\_REDEMPTION | OVERRIDE\_REASON\_TXT | Who types this? | Cashier or front end lead, when they force a coupon through. | Christina Ramos |
| FACT\_CREDIT\_APP | REF\_CD\_2 | What is this? Pilot marked it N. | Last four of the co-applicant's Social. The bank file calls it Reference 2. Blank when there is no co-applicant. | Henry Patterson |
| FACT\_CREDIT\_APP | UW\_NOTES\_TXT | What ends up in here? | Whatever the bank underwriter typed. They are not supposed to put account or Social numbers in it. | Henry Patterson |
| FACT\_CREDIT\_ACCT\_MTH | BANK\_CUST\_NBR | Ours or the bank's? | The bank's. It is on the customer's statement. | Henry Patterson |
| FACT\_PET\_RX\_ORDER | PHARM\_NOTE\_TXT | What ends up in here? | Call notes. Refill requests, dosing questions, "call after 5", that kind of thing. | Brittany Bell |
| DIM\_PET | MICROCHIP\_NBR | Can we look up an owner with it? | No. We only store it so the vet can match the animal. | Brittany Bell |
| DIM\_FARM\_EXEMPTION | FEIN\_NBR | Always a business? | Usually the farm's federal tax ID. Some sole proprietors put their Social in the same box on the paper form, reformatted to fit. | Maria Morales |
| FACT\_SURVEY\_RESPONSE | COMMENT\_TXT | What ends up in here? | Open comments from the customer. A lot of them leave a phone or email and ask for a call. | Ebony Carroll |
| XREF\_CUSTOMER\_ID | SRC\_CUSTOMER\_ID | Which IDs are in here? | CRM party GUIDs, web login names, member numbers from the rewards platform, and the bank's customer number. SRC\_SYS\_CD says which. | Rachel Bennett |

## DG-014\_Warehouse\_Tagging\_Standard\_v2.1.docx

[Open the file](inputs/DG-014_Warehouse_Tagging_Standard_v2.1.docx) · Word document, 42 KB

**Stonefence Farm & Home Supply, Inc.**

**DG-014 Warehouse Tagging Standard**

| **Version** | **Date**   | **Change**                                                               | **Approved**          |
|-------------|------------|--------------------------------------------------------------------------|-----------------------|
| 1.0         | 2025-06-12 | First issue. Replaces the 2024 PII_FLAG pilot.                           | D. Khoury             |
| 2.0         | 2025-09-30 | Added RETENTION_CLASS and HIGHEST_SENSITIVITY. Views brought into scope. | D. Khoury             |
| 2.1         | 2025-12-04 | Added rules C8 and I3. Register layout fixed after INV_MART.             | D. Khoury, R. Bennett |

#### 1. Scope

This standard covers every table and view in a production schema of EDW_PRD. Schemas come onto the standard one at a time. SALES_MART and INV_MART are done. When a schema comes on, every object and every column in it is tagged in one release, and the pilot tag PII_FLAG comes off.

Tags live in GOVERNANCE.TAGS. Allowed values are enforced by Snowflake, so a misspelled value fails the release.

#### 2. The tags

| **Tag**             | **Set on**       | **Notes**                                                                                                                                            |
|---------------------|------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|
| DATA_DOMAIN         | Tables and views | Subject area.                                                                                                                                        |
| DATA_OWNER          | Tables and views | Department code, section 3.2.                                                                                                                        |
| DATA_STEWARD        | Tables and views | Network ID, upper case.                                                                                                                              |
| SOURCE_SYSTEM       | Tables and views | One value, section 3.1. Views are EDW_DERIVED.                                                                                                       |
| REFRESH_CADENCE     | Tables and views | Section 3.3. Views are ON_QUERY.                                                                                                                     |
| RETENTION_CLASS     | Tables only      | Section 3.4. Views store nothing, so they get none.                                                                                                  |
| HIGHEST_SENSITIVITY | Tables and views | The highest SENSITIVITY on any of its columns. Order is RESTRICTED, CONFIDENTIAL, INTERNAL, PUBLIC.                                                  |
| SENSITIVITY         | Every column     | Set on the column itself, including INTERNAL ones. Do not set it on a table or view. Columns would inherit it and a missed column would look tagged. |
| PII_CATEGORY        | Some columns     | Set only where section 4 gives a category. Leave it off otherwise.                                                                                   |

#### 3. Object tags

Stewards fill in an intake sheet in their own words. Whoever prepares the release turns the answers into tag values.

##### 3.1 Source system

Use the system that supplies the rows. If there are several, use the one that supplies the most.

##### 3.2 Owning department

| **Department**    | **Code**    | **Department**           | **Code**     |
|-------------------|-------------|--------------------------|--------------|
| Loyalty Marketing | MKT_LOYALTY | Data Management          | DATA_MGMT    |
| Digital Marketing | MKT_DIGITAL | Merchandising Operations | MERCH_OPS    |
| Credit Services   | CREDIT_SVC  | Supply Chain             | SUPPLY_CHAIN |
| Pet Health        | PET_HEALTH  | Financial Reporting      | FIN_RPT      |
| Tax Accounting    | TAX_ACCTG   | HR Operations            | HR_OPS       |
| Privacy Office    | PRIVACY_OFC |                          |              |

##### 3.3 Refresh cadence

INTRADAY is more than once a day. DAILY, WEEKLY and MONTHLY are as they sound. ON_CHANGE is for tables with no schedule that load only when someone changes the content.

##### 3.4 Retention class

| **Class** | **Meaning**                                                                 |
|-----------|-----------------------------------------------------------------------------|
| R13M      | 13 months from the record date                                              |
| R3Y       | 3 years from the record date                                                |
| R7Y       | 7 years from the record date                                                |
| R10Y      | 10 years from the record date                                               |
| ACTIVE3Y  | While the customer, account, profile or certificate is active, then 3 years |
| ACTIVE7Y  | While the customer, account, profile or certificate is active, then 7 years |
| PERM      | Not purged                                                                  |

If the period the steward gives falls between two classes, use the next longer one. Never pick a class shorter than the steward's period.

#### 4. Column rules

Work down the list. The first rule that fits decides the column. Record the rule number in the register.

##### RESTRICTED

| **Rule** | **Applies to**                                                                                                                                                                                                   | **PII_CATEGORY** |
|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------|
| R1       | Government-issued identifiers of a person, farm or business, whole or in part. Social Security number including the last four, driver's license, federal tax ID, agriculture exemption number, DEA registration. | GOVT_ID          |
| R2       | Full payment card number. Bank routing or account number.                                                                                                                                                        | FINANCIAL        |
| R3       | Full date of birth of a person.                                                                                                                                                                                  | DOB              |
| R4       | Credit application details. Stated income and housing cost, bureau score, decision, decline reasons, approved limit.                                                                                             | FINANCIAL        |
| R5       | Passwords, PINs and security answers, including hashes of them.                                                                                                                                                  | CREDENTIAL       |
| R6       | Free text where the text profile shows one or more Social Security or payment card pattern hits.                                                                                                                 | FREE_TEXT        |

##### CONFIDENTIAL

| **Rule** | **Applies to**                                                                                                                                                                            | **PII_CATEGORY** |
|----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------|
| C1       | Name of a person or household, and any farm or business name on a customer's record. Includes prescribers and co-applicants.                                                              | NAME             |
| C2       | Email address or phone number in its own column, including a hash of one. Free text that happens to contain one follows C9.                                                               | CONTACT          |
| C3       | Street address, ZIP+4, delivery point, or the latitude and longitude of an address. Includes a full address held in one column.                                                           | ADDRESS          |
| C4       | IDs that stand for a customer and that the customer or an outside party can see or use. Member number and its barcode, web login, the partner bank's customer number.                     | CUST_ID          |
| C5       | Store card account details and payment card remnants. Last four of a card, card token, credit limit, balance, payments, delinquency, charge-off.                                          | FINANCIAL        |
| C6       | IP address, cookie or device ID, browser user agent.                                                                                                                                      | ONLINE_ID        |
| C7       | Demographics and modeled values held against a person or household. Birth year, age or age band, gender, household size, income band, home ownership, acreage, model scores and segments. | DEMOGRAPHIC      |
| C8       | Associate employee number.                                                                                                                                                                | EMP_ID           |
| C9       | Free text typed by customers or associates about a customer, order or visit, with no R6 hits.                                                                                             | FREE_TEXT        |
| C10      | Commercial terms. Product or program cost, margin, vendor funding and vendor chargebacks, at any level of detail.                                                                         | none             |

##### PUBLIC

| **Rule** | **Applies to**                                                  | **PII_CATEGORY** |
|----------|-----------------------------------------------------------------|------------------|
| P1       | Content the steward confirms is already published to customers. | none             |

##### INTERNAL

| **Rule** | **Applies to**                                                                                                                                                                                                 | **PII_CATEGORY** |
|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------|
| I1       | Keys generated in the warehouse and source record IDs never shown outside the company.                                                                                                                         | none             |
| I2       | Everything else not listed here. Codes, flags, business transaction numbers (receipt, coupon, prescription, application, case), activity dates, sales, points, counts, survey ratings, record-matching scores. | none             |
| I3       | Animals. Pet name, species, breed, birth date, weight, microchip and tag numbers, drug dispensed. A pet is not a person.                                                                                       | none             |
| I4       | City, county, state and five-digit ZIP.                                                                                                                                                                        | none             |
| I5       | Load audit columns (DW\_ prefix).                                                                                                                                                                              | none             |
| I6       | Figures added up or averaged across people, where the query guarantees at least 10 people in every row.                                                                                                        | none             |

##### 4.1 Mixed columns

A column that holds more than one kind of content is tagged for the most sensitive kind in it.

##### 4.2 View columns

A view column that passes a base column through takes the base column's tags and rule number. If it combines several columns, use the highest of them. If the view reduces a column to something this section lists separately, such as a date of birth turned into an age band, tag what the view returns. Figures across people follow I6 if the query has the 10-person floor. Without one, they take the tags of the columns behind them.

Snowflake does not carry tags from a table to a view. View columns are tagged with ALTER VIEW.

#### 5. Release files

Each schema goes out as a deploy script, a backout script and a tag register.

##### 5.1 Deploy script

Named V\<release\>\_\_tag\_\<schema\>.sql. It runs as GOV_TAG_ADMIN from top to bottom with no edits. Use fully qualified names. The order is:

1.  Header comment and session context.

2.  Object tags, one statement per object.

3.  Column tags, one statement per column, in ordinal order. SENSITIVITY and PII_CATEGORY go in the same statement.

4.  Removal of PII_FLAG wherever it is set.

5.  A check query. The release team runs it and sees, for each object, how many columns there are, how many carry their own SENSITIVITY tag, and any that do not.

##### 5.2 Backout script

Named U\<release\>\_\_tag\_\<schema\>.sql. It puts the schema back exactly as it was in the tag reference extract, including any earlier values the deploy script changed or removed.

##### 5.3 Tag register

Named \<SCHEMA\>\_tag_register.xlsx. Stewards read it and sign off from it, so the Basis column is in plain words.

| **Sheet** | **Columns**                                                                                                                                                                |
|-----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Objects   | Object, Type, DATA_DOMAIN, DATA_OWNER, DATA_STEWARD, SOURCE_SYSTEM, REFRESH_CADENCE, RETENTION_CLASS, HIGHEST_SENSITIVITY, Columns, Steward approval (blank), Date (blank) |
| Columns   | Object, Ordinal, Column, Data type, SENSITIVITY, PII_CATEGORY, Rule, Basis, Prior PII_FLAG                                                                                 |

#### Appendix A. Extract from the INV_MART deploy script

> -- V2025.12.1\_\_tag_inv_mart.sql  
> -- DG-014 v2.1 tags for EDW_PRD.INV_MART Release 2025.12.1  
> -- Backout: U2025.12.1\_\_tag_inv_mart.sql  
> USE ROLE GOV_TAG_ADMIN;  
> USE WAREHOUSE WH_ADMIN_XS;  
> USE DATABASE EDW_PRD;  
>   
> -- 1. Object tags  
> ALTER TABLE EDW_PRD.INV_MART.DIM_VENDOR_ITEM SET TAG  
> GOVERNANCE.TAGS.DATA_DOMAIN = 'INVENTORY',  
> GOVERNANCE.TAGS.DATA_OWNER = 'MERCH_OPS',  
> GOVERNANCE.TAGS.DATA_STEWARD = 'KCARLSON',  
> GOVERNANCE.TAGS.SOURCE_SYSTEM = 'ERP_FIN',  
> GOVERNANCE.TAGS.REFRESH_CADENCE = 'DAILY',  
> GOVERNANCE.TAGS.RETENTION_CLASS = 'R7Y',  
> GOVERNANCE.TAGS.HIGHEST_SENSITIVITY = 'CONFIDENTIAL';  
> ...  
> -- 2. Column tags  
> ALTER TABLE EDW_PRD.INV_MART.DIM_VENDOR_ITEM MODIFY COLUMN VENDOR_ITEM_KEY SET TAG GOVERNANCE.TAGS.SENSITIVITY = 'INTERNAL';  
> ALTER TABLE EDW_PRD.INV_MART.DIM_VENDOR_ITEM MODIFY COLUMN BUYER_ASSOC_NBR SET TAG GOVERNANCE.TAGS.SENSITIVITY = 'CONFIDENTIAL', GOVERNANCE.TAGS.PII_CATEGORY = 'EMP_ID';  
> ...  
> -- 3. Retire PII_FLAG  
> ALTER TABLE EDW_PRD.INV_MART.DIM_VENDOR_ITEM MODIFY COLUMN BUYER_ASSOC_NBR UNSET TAG GOVERNANCE.TAGS.PII_FLAG;

## cust\_mart\_columns\_20260209.csv

[Open the file](inputs/cust_mart_columns_20260209.csv) · CSV table, 29 KB

| TABLE\_CATALOG | TABLE\_SCHEMA | TABLE\_NAME | TABLE\_TYPE | COLUMN\_NAME | ORDINAL\_POSITION | IS\_NULLABLE | DATA\_TYPE | CHARACTER\_MAXIMUM\_LENGTH | NUMERIC\_PRECISION | NUMERIC\_SCALE | COMMENT |
|---|---|---|---|---|---|---|---|---|---|---|---|
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER | BASE TABLE | CUSTOMER\_KEY | 1 | NO | NUMBER |   | 38 | 0 | Surrogate key |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER | BASE TABLE | CRM\_PARTY\_ID | 2 | NO | TEXT | 36 |   |   | Dynamics record GUID, internal only |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER | BASE TABLE | LOYALTY\_NBR | 3 | YES | TEXT | 12 |   |   | Fencerow Rewards member number printed on card |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER | BASE TABLE | FIRST\_NM | 4 | YES | TEXT | 60 |   |   |   |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER | BASE TABLE | MIDDLE\_INIT | 5 | YES | TEXT | 1 |   |   |   |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER | BASE TABLE | LAST\_NM | 6 | YES | TEXT | 80 |   |   |   |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER | BASE TABLE | PREFERRED\_NM | 7 | YES | TEXT | 60 |   |   | What the customer likes to be called |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER | BASE TABLE | BIRTH\_DT | 8 | YES | DATE |   |   |   | Customer date of birth, from app or web profile |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER | BASE TABLE | BIRTH\_YR | 9 | YES | NUMBER |   | 4 | 0 | Year only, kept for customers who decline full date |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER | BASE TABLE | GENDER\_CD | 10 | YES | TEXT | 1 |   |   | F, M, U, X |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER | BASE TABLE | EMAIL\_ADDR | 11 | YES | TEXT | 254 |   |   |   |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER | BASE TABLE | EMAIL\_SHA256 | 12 | YES | TEXT | 64 |   |   | Lower-cased, trimmed, hashed. Used for ad platform match |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER | BASE TABLE | MOBILE\_PHONE | 13 | YES | TEXT | 15 |   |   | E.164 |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER | BASE TABLE | HOME\_PHONE | 14 | YES | TEXT | 15 |   |   |   |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER | BASE TABLE | EMAIL\_OPT\_IN\_FLG | 15 | NO | BOOLEAN |   |   |   |   |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER | BASE TABLE | SMS\_OPT\_IN\_FLG | 16 | NO | BOOLEAN |   |   |   |   |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER | BASE TABLE | CUSTOMER\_TYPE\_CD | 17 | NO | TEXT | 2 |   |   | HO hobby, FA farm, BU business, UN unknown |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER | BASE TABLE | HOME\_STORE\_NBR | 18 | YES | TEXT | 4 |   |   | Store with most visits, last 12 mo |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER | BASE TABLE | WEB\_LOGIN\_ID | 19 | YES | TEXT | 80 |   |   | User name on web account, not an email |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER | BASE TABLE | WEB\_PWD\_HASH | 20 | YES | TEXT | 128 |   |   | Legacy site, pre 2023 replatform |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER | BASE TABLE | CHURN\_SCORE | 21 | YES | NUMBER |   | 5 | 4 | Model output 0-1, refreshed monthly |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER | BASE TABLE | SPEND\_SEGMENT\_CD | 22 | YES | TEXT | 3 |   |   | Modeled segment for this customer |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER | BASE TABLE | ALT\_ID\_TXT | 23 | YES | TEXT | 30 |   |   | Alternate ID |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER | BASE TABLE | FIRST\_PURCHASE\_DT | 24 | YES | DATE |   |   |   |   |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER | BASE TABLE | EFF\_FROM\_DT | 25 | NO | DATE |   |   |   | SCD2 start |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER | BASE TABLE | EFF\_TO\_DT | 26 | NO | DATE |   |   |   | SCD2 end, 9999-12-31 if open |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER | BASE TABLE | CURRENT\_FLG | 27 | NO | BOOLEAN |   |   |   |   |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER | BASE TABLE | DW\_INSERT\_TS | 28 | NO | TIMESTAMP\_NTZ |   |   |   | Row insert time |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER | BASE TABLE | DW\_UPDATE\_TS | 29 | YES | TIMESTAMP\_NTZ |   |   |   | Row last update time |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER | BASE TABLE | DW\_BATCH\_ID | 30 | NO | NUMBER |   | 18 | 0 | Load batch |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER | BASE TABLE | DW\_SRC\_SYS\_CD | 31 | NO | TEXT | 10 |   |   | Source system code from loader |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER\_ADDRESS | BASE TABLE | ADDRESS\_KEY | 1 | NO | NUMBER |   | 38 | 0 | Surrogate key |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER\_ADDRESS | BASE TABLE | CUSTOMER\_KEY | 2 | NO | NUMBER |   | 38 | 0 | FK to DIM\_CUSTOMER |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER\_ADDRESS | BASE TABLE | ADDRESS\_TYPE\_CD | 3 | NO | TEXT | 2 |   |   | BI billing, SH shipping, FM farm gate |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER\_ADDRESS | BASE TABLE | ADDRESSEE\_NM | 4 | YES | TEXT | 120 |   |   | Person, farm or business name on the label |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER\_ADDRESS | BASE TABLE | ADDR\_LINE\_1 | 5 | YES | TEXT | 100 |   |   |   |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER\_ADDRESS | BASE TABLE | ADDR\_LINE\_2 | 6 | YES | TEXT | 100 |   |   |   |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER\_ADDRESS | BASE TABLE | CITY\_NM | 7 | YES | TEXT | 60 |   |   |   |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER\_ADDRESS | BASE TABLE | COUNTY\_NM | 8 | YES | TEXT | 60 |   |   |   |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER\_ADDRESS | BASE TABLE | COUNTY\_FIPS\_CD | 9 | YES | TEXT | 5 |   |   |   |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER\_ADDRESS | BASE TABLE | STATE\_CD | 10 | YES | TEXT | 2 |   |   |   |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER\_ADDRESS | BASE TABLE | ZIP5\_CD | 11 | YES | TEXT | 5 |   |   |   |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER\_ADDRESS | BASE TABLE | ZIP4\_CD | 12 | YES | TEXT | 4 |   |   |   |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER\_ADDRESS | BASE TABLE | DELIVERY\_POINT\_CD | 13 | YES | TEXT | 2 |   |   | USPS delivery point digits |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER\_ADDRESS | BASE TABLE | LATITUDE\_NBR | 14 | YES | NUMBER |   | 9 | 6 | Geocode of address |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER\_ADDRESS | BASE TABLE | LONGITUDE\_NBR | 15 | YES | NUMBER |   | 9 | 6 | Geocode of address |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER\_ADDRESS | BASE TABLE | GEOCODE\_QUALITY\_CD | 16 | YES | TEXT | 2 |   |   | RT rooftop, ST street, ZC zip centroid |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER\_ADDRESS | BASE TABLE | DELIVERY\_INSTR\_TXT | 17 | YES | TEXT | 500 |   |   | Instructions for bulk feed and fence drops, typed by customer |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER\_ADDRESS | BASE TABLE | VALID\_FLG | 18 | NO | BOOLEAN |   |   |   | Passed address cleanse |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER\_ADDRESS | BASE TABLE | DW\_INSERT\_TS | 19 | NO | TIMESTAMP\_NTZ |   |   |   | Row insert time |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER\_ADDRESS | BASE TABLE | DW\_UPDATE\_TS | 20 | YES | TIMESTAMP\_NTZ |   |   |   | Row last update time |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER\_ADDRESS | BASE TABLE | DW\_BATCH\_ID | 21 | NO | NUMBER |   | 18 | 0 | Load batch |
| EDW\_PRD | CUST\_MART | DIM\_CUSTOMER\_ADDRESS | BASE TABLE | DW\_SRC\_SYS\_CD | 22 | NO | TEXT | 10 |   |   | Source system code from loader |
| EDW\_PRD | CUST\_MART | DIM\_FARM\_EXEMPTION | BASE TABLE | FARM\_EXEMPT\_KEY | 1 | NO | NUMBER |   | 38 | 0 | Surrogate key |
| EDW\_PRD | CUST\_MART | DIM\_FARM\_EXEMPTION | BASE TABLE | CUSTOMER\_KEY | 2 | NO | NUMBER |   | 38 | 0 | FK to DIM\_CUSTOMER |
| EDW\_PRD | CUST\_MART | DIM\_FARM\_EXEMPTION | BASE TABLE | AG\_EXEMPT\_NBR | 3 | NO | TEXT | 12 |   |   | State agriculture exemption number |
| EDW\_PRD | CUST\_MART | DIM\_FARM\_EXEMPTION | BASE TABLE | FEIN\_NBR | 4 | YES | TEXT | 10 |   |   |   |
| EDW\_PRD | CUST\_MART | DIM\_FARM\_EXEMPTION | BASE TABLE | STATE\_CD | 5 | NO | TEXT | 2 |   |   | Issuing state |
| EDW\_PRD | CUST\_MART | DIM\_FARM\_EXEMPTION | BASE TABLE | FARM\_NM | 6 | YES | TEXT | 120 |   |   | Farm name on certificate |

… (266 more rows in the original file)

## cust\_mart\_tag\_references\_20260209.csv

[Open the file](inputs/cust_mart_tag_references_20260209.csv) · CSV table, 3 KB

| TAG\_DATABASE | TAG\_SCHEMA | TAG\_ID | TAG\_NAME | TAG\_VALUE | OBJECT\_DATABASE | OBJECT\_SCHEMA | OBJECT\_ID | OBJECT\_NAME | OBJECT\_DELETED | DOMAIN | COLUMN\_ID | COLUMN\_NAME | APPLY\_METHOD |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GOVERNANCE | TAGS | 1104 | DATA\_OWNER | MKT\_DIGITAL | EDW\_PRD | CUST\_MART | 40961 | DIM\_CUSTOMER |   | TABLE |   |   | MANUAL |
| GOVERNANCE | TAGS | 1101 | PII\_FLAG | N | EDW\_PRD | CUST\_MART | 40961 | DIM\_CUSTOMER |   | COLUMN | 4096103 | LOYALTY\_NBR | MANUAL |
| GOVERNANCE | TAGS | 1101 | PII\_FLAG | Y | EDW\_PRD | CUST\_MART | 40961 | DIM\_CUSTOMER |   | COLUMN | 4096104 | FIRST\_NM | MANUAL |
| GOVERNANCE | TAGS | 1101 | PII\_FLAG | Y | EDW\_PRD | CUST\_MART | 40961 | DIM\_CUSTOMER |   | COLUMN | 4096106 | LAST\_NM | MANUAL |
| GOVERNANCE | TAGS | 1101 | PII\_FLAG | Y | EDW\_PRD | CUST\_MART | 40961 | DIM\_CUSTOMER |   | COLUMN | 4096108 | BIRTH\_DT | MANUAL |
| GOVERNANCE | TAGS | 1101 | PII\_FLAG | N | EDW\_PRD | CUST\_MART | 40961 | DIM\_CUSTOMER |   | COLUMN | 4096110 | GENDER\_CD | MANUAL |
| GOVERNANCE | TAGS | 1101 | PII\_FLAG | Y | EDW\_PRD | CUST\_MART | 40961 | DIM\_CUSTOMER |   | COLUMN | 4096111 | EMAIL\_ADDR | MANUAL |
| GOVERNANCE | TAGS | 1101 | PII\_FLAG | Y | EDW\_PRD | CUST\_MART | 40961 | DIM\_CUSTOMER |   | COLUMN | 4096113 | MOBILE\_PHONE | MANUAL |
| GOVERNANCE | TAGS | 1101 | PII\_FLAG | Y | EDW\_PRD | CUST\_MART | 40961 | DIM\_CUSTOMER |   | COLUMN | 4096114 | HOME\_PHONE | MANUAL |
| GOVERNANCE | TAGS | 1101 | PII\_FLAG | Y | EDW\_PRD | CUST\_MART | 40975 | DIM\_CUSTOMER\_ADDRESS |   | COLUMN | 4097505 | ADDR\_LINE\_1 | MANUAL |
| GOVERNANCE | TAGS | 1101 | PII\_FLAG | Y | EDW\_PRD | CUST\_MART | 40975 | DIM\_CUSTOMER\_ADDRESS |   | COLUMN | 4097506 | ADDR\_LINE\_2 | MANUAL |
| GOVERNANCE | TAGS | 1101 | PII\_FLAG | Y | EDW\_PRD | CUST\_MART | 40975 | DIM\_CUSTOMER\_ADDRESS |   | COLUMN | 4097507 | CITY\_NM | MANUAL |
| GOVERNANCE | TAGS | 1101 | PII\_FLAG | Y | EDW\_PRD | CUST\_MART | 40975 | DIM\_CUSTOMER\_ADDRESS |   | COLUMN | 4097511 | ZIP5\_CD | MANUAL |
| GOVERNANCE | TAGS | 1101 | PII\_FLAG | Y | EDW\_PRD | CUST\_MART | 41171 | DIM\_FARM\_EXEMPTION |   | COLUMN | 4117107 | SIGNER\_NM | MANUAL |
| GOVERNANCE | TAGS | 1101 | PII\_FLAG | Y | EDW\_PRD | CUST\_MART | 40989 | DIM\_HOUSEHOLD |   | COLUMN | 4098903 | HOUSEHOLD\_NM | MANUAL |
| GOVERNANCE | TAGS | 1104 | DATA\_OWNER | MKT\_LOYALTY | EDW\_PRD | CUST\_MART | 41031 | DIM\_OFFER |   | TABLE |   |   | MANUAL |
| GOVERNANCE | TAGS | 1101 | PII\_FLAG | Y | EDW\_PRD | CUST\_MART | 41143 | DIM\_PET |   | COLUMN | 4114303 | PET\_NM | MANUAL |
| GOVERNANCE | TAGS | 1101 | PII\_FLAG | Y | EDW\_PRD | CUST\_MART | 41143 | DIM\_PET |   | COLUMN | 4114306 | PET\_BIRTH\_DT | MANUAL |
| GOVERNANCE | TAGS | 1101 | PII\_FLAG | Y | EDW\_PRD | CUST\_MART | 41101 | FACT\_CREDIT\_ACCT\_MTH |   | COLUMN | 4110113 | AUTOPAY\_ACCT\_NBR | MANUAL |
| GOVERNANCE | TAGS | 1101 | PII\_FLAG | Y | EDW\_PRD | CUST\_MART | 41087 | FACT\_CREDIT\_APP |   | COLUMN | 4108707 | APPLICANT\_SSN\_LAST4 | MANUAL |
| GOVERNANCE | TAGS | 1101 | PII\_FLAG | Y | EDW\_PRD | CUST\_MART | 41087 | FACT\_CREDIT\_APP |   | COLUMN | 4108708 | APPLICANT\_BIRTH\_DT | MANUAL |
| GOVERNANCE | TAGS | 1101 | PII\_FLAG | Y | EDW\_PRD | CUST\_MART | 41087 | FACT\_CREDIT\_APP |   | COLUMN | 4108716 | COAPP\_NM | MANUAL |
| GOVERNANCE | TAGS | 1101 | PII\_FLAG | N | EDW\_PRD | CUST\_MART | 41087 | FACT\_CREDIT\_APP |   | COLUMN | 4108717 | REF\_CD\_2 | MANUAL |
| GOVERNANCE | TAGS | 1101 | PII\_FLAG | Y | EDW\_PRD | CUST\_MART | 41115 | FACT\_EMAIL\_ENGAGEMENT |   | COLUMN | 4111504 | RECIPIENT\_EMAIL | MANUAL |
| GOVERNANCE | TAGS | 1101 | PII\_FLAG | Y | EDW\_PRD | CUST\_MART | 41157 | FACT\_PET\_RX\_ORDER |   | COLUMN | 4115711 | PRESCRIBER\_NM | MANUAL |
| GOVERNANCE | TAGS | 1101 | PII\_FLAG | Y | EDW\_PRD | CUST\_MART | 41157 | FACT\_PET\_RX\_ORDER |   | COLUMN | 4115712 | PRESCRIBER\_PHONE | MANUAL |
| GOVERNANCE | TAGS | 1101 | PII\_FLAG | Y | EDW\_PRD | CUST\_MART | 41185 | FACT\_SURVEY\_RESPONSE |   | COLUMN | 4118508 | CALLBACK\_PHONE | MANUAL |
| GOVERNANCE | TAGS | 1101 | PII\_FLAG | Y | EDW\_PRD | CUST\_MART | 39207 | TMP\_CUST\_DEDUP\_2024 | 2024-11-22 16:04:31.118 -0500 | COLUMN | 3920701 | FIRST\_NM | MANUAL |
| GOVERNANCE | TAGS | 1101 | PII\_FLAG | Y | EDW\_PRD | CUST\_MART | 39207 | TMP\_CUST\_DEDUP\_2024 | 2024-11-22 16:04:31.118 -0500 | COLUMN | 3920702 | LAST\_NM | MANUAL |
| GOVERNANCE | TAGS | 1101 | PII\_FLAG | Y | EDW\_PRD | CUST\_MART | 39207 | TMP\_CUST\_DEDUP\_2024 | 2024-11-22 16:04:31.118 -0500 | COLUMN | 3920703 | EMAIL\_ADDR | MANUAL |

## cust\_mart\_text\_profile\_20260209.csv

[Open the file](inputs/cust_mart_text_profile_20260209.csv) · CSV table, 8 KB

| TABLE\_NAME | COLUMN\_NAME | ROWS\_PROFILED | NULL\_PCT | DISTINCT\_CNT | MIN\_LEN | MAX\_LEN | TOP\_PATTERN | SSN\_PATTERN\_HITS | CARD\_PATTERN\_HITS | EMAIL\_PATTERN\_HITS | PHONE\_PATTERN\_HITS |
|---|---|---|---|---|---|---|---|---|---|---|---|
| DIM\_CUSTOMER | CRM\_PARTY\_ID | 8214667 | 0 | 7967697 | 36 | 36 | XXXXXXXX-XXXX-XXXX-XXXX-XXXXXXXXXXXX | 0 | 0 | 0 | 0 |
| DIM\_CUSTOMER | LOYALTY\_NBR | 8214667 | 25.5 | 5996782 | 12 | 12 | 999999999999 | 0 | 0 | 0 | 0 |
| DIM\_CUSTOMER | FIRST\_NM | 8214667 | 2.1 | 184220 | 1 | 41 | Aaaaaa | 0 | 0 | 0 | 0 |
| DIM\_CUSTOMER | MIDDLE\_INIT | 8214667 | 61.8 | 26 | 1 | 1 | A | 0 | 0 | 0 | 0 |
| DIM\_CUSTOMER | LAST\_NM | 8214667 | 1.9 | 412774 | 1 | 58 | Aaaaaaa | 0 | 0 | 0 | 0 |
| DIM\_CUSTOMER | PREFERRED\_NM | 8214667 | 88.4 | 39218 | 1 | 33 | Aaaa | 0 | 0 | 0 | 0 |
| DIM\_CUSTOMER | GENDER\_CD | 8214667 | 37.2 | 4 | 1 | 1 | A | 0 | 0 | 0 | 0 |
| DIM\_CUSTOMER | EMAIL\_ADDR | 8214667 | 22.6 | 6103462 | 7 | 118 | EMAIL | 0 | 0 | 6357103 | 0 |
| DIM\_CUSTOMER | EMAIL\_SHA256 | 8214667 | 22.6 | 6103519 | 64 | 64 | HEX64 | 0 | 0 | 0 | 0 |
| DIM\_CUSTOMER | MOBILE\_PHONE | 8214667 | 18.3 | 6240930 | 12 | 12 | +19999999999 | 0 | 0 | 0 | 6711097 |
| DIM\_CUSTOMER | HOME\_PHONE | 8214667 | 71.5 | 2129682 | 10 | 12 | 9999999999 | 0 | 0 | 0 | 2340945 |
| DIM\_CUSTOMER | CUSTOMER\_TYPE\_CD | 8214667 | 0 | 4 | 2 | 2 | AA | 0 | 0 | 0 | 0 |
| DIM\_CUSTOMER | HOME\_STORE\_NBR | 8214667 | 4.4 | 318 | 4 | 4 | 9999 | 0 | 0 | 0 | 0 |
| DIM\_CUSTOMER | WEB\_LOGIN\_ID | 8214667 | 58.2 | 3430072 | 5 | 64 | aaaaaa99 | 0 | 0 | 0 | 0 |
| DIM\_CUSTOMER | WEB\_PWD\_HASH | 8214667 | 81.7 | 1501362 | 60 | 60 | \$2a\$99\$... | 0 | 0 | 0 | 0 |
| DIM\_CUSTOMER | SPEND\_SEGMENT\_CD | 8214667 | 9.6 | 11 | 3 | 3 | A99 | 0 | 0 | 0 | 0 |
| DIM\_CUSTOMER | ALT\_ID\_TXT | 8214667 | 96.8 | 257568 | 7 | 14 | A99-999-999 | 0 | 0 | 0 | 0 |
| DIM\_CUSTOMER\_ADDRESS | ADDRESS\_TYPE\_CD | 9870412 | 0 | 3 | 2 | 2 | AA | 0 | 0 | 0 | 0 |
| DIM\_CUSTOMER\_ADDRESS | ADDRESSEE\_NM | 9870412 | 6.2 | 7499084 | 2 | 104 | Aaaa Aaaaaaa | 0 | 0 | 0 | 0 |
| DIM\_CUSTOMER\_ADDRESS | ADDR\_LINE\_1 | 9870412 | 1.4 | 8174856 | 4 | 88 | 9999 Aaaaaa Aa | 0 | 0 | 0 | 0 |
| DIM\_CUSTOMER\_ADDRESS | ADDR\_LINE\_2 | 9870412 | 89.1 | 61207 | 1 | 60 | Aaa 99 | 0 | 0 | 0 | 0 |
| DIM\_CUSTOMER\_ADDRESS | CITY\_NM | 9870412 | 1.2 | 14806 | 3 | 34 | Aaaaaaaaa | 0 | 0 | 0 | 0 |
| DIM\_CUSTOMER\_ADDRESS | COUNTY\_NM | 9870412 | 3.0 | 1208 | 3 | 28 | Aaaaaaa | 0 | 0 | 0 | 0 |
| DIM\_CUSTOMER\_ADDRESS | COUNTY\_FIPS\_CD | 9870412 | 3.0 | 1391 | 5 | 5 | 99999 | 0 | 0 | 0 | 0 |
| DIM\_CUSTOMER\_ADDRESS | STATE\_CD | 9870412 | 0.9 | 51 | 2 | 2 | AA | 0 | 0 | 0 | 0 |
| DIM\_CUSTOMER\_ADDRESS | ZIP5\_CD | 9870412 | 1.3 | 21877 | 5 | 5 | 99999 | 0 | 0 | 0 | 0 |
| DIM\_CUSTOMER\_ADDRESS | ZIP4\_CD | 9870412 | 17.5 | 9998 | 4 | 4 | 9999 | 0 | 0 | 0 | 0 |
| DIM\_CUSTOMER\_ADDRESS | DELIVERY\_POINT\_CD | 9870412 | 17.9 | 100 | 2 | 2 | 99 | 0 | 0 | 0 | 0 |
| DIM\_CUSTOMER\_ADDRESS | GEOCODE\_QUALITY\_CD | 9870412 | 5.5 | 3 | 2 | 2 | AA | 0 | 0 | 0 | 0 |
| DIM\_CUSTOMER\_ADDRESS | DELIVERY\_INSTR\_TXT | 9870412 | 93.7 | 546435 | 2 | 497 | free text | 0 | 0 | 212 | 94037 |
| DIM\_FARM\_EXEMPTION | AG\_EXEMPT\_NBR | 318842 | 0 | 317954 | 5 | 11 | A999999 | 0 | 0 | 0 | 0 |
| DIM\_FARM\_EXEMPTION | FEIN\_NBR | 318842 | 78.1 | 66944 | 10 | 10 | 99-9999999 | 0 | 0 | 0 | 0 |
| DIM\_FARM\_EXEMPTION | STATE\_CD | 318842 | 0 | 19 | 2 | 2 | AA | 0 | 0 | 0 | 0 |
| DIM\_FARM\_EXEMPTION | FARM\_NM | 318842 | 9.3 | 271144 | 3 | 97 | Aaaaaa Aaaaa Aaaa | 0 | 0 | 0 | 0 |
| DIM\_FARM\_EXEMPTION | SIGNER\_NM | 318842 | 0.5 | 294871 | 5 | 64 | Aaaaa Aaaaaaa | 0 | 0 | 0 | 0 |
| DIM\_FARM\_EXEMPTION | VERIFIED\_BY\_ASSOC\_NBR | 318842 | 2.4 | 4208 | 7 | 7 | 9999999 | 0 | 0 | 0 | 0 |
| DIM\_HOUSEHOLD | HOUSEHOLD\_NM | 4406218 | 0.8 | 830204 | 11 | 92 | AAAAAAA HOUSEHOLD | 0 | 0 | 0 | 0 |
| DIM\_HOUSEHOLD | HH\_INCOME\_BAND\_CD | 4406218 | 14.9 | 11 | 1 | 1 | A | 0 | 0 | 0 | 0 |
| DIM\_HOUSEHOLD | ACREAGE\_BAND\_CD | 4406218 | 31.3 | 8 | 1 | 2 | A9 | 0 | 0 | 0 | 0 |
| DIM\_LOYALTY\_ACCOUNT | LOYALTY\_NBR | 6118930 | 0 | 6118930 | 12 | 12 | 999999999999 | 0 | 0 | 0 | 0 |
| DIM\_LOYALTY\_ACCOUNT | APP\_BARCODE\_NBR | 6118930 | 44.0 | 3422503 | 14 | 14 | 99999999999999 | 0 | 0 | 0 | 0 |
| DIM\_LOYALTY\_ACCOUNT | PIN\_HASH | 6118930 | 52.6 | 2896910 | 64 | 64 | HEX64 | 0 | 0 | 0 | 0 |
| DIM\_LOYALTY\_ACCOUNT | REFERRED\_BY\_NBR | 6118930 | 94.1 | 259330 | 12 | 12 | 999999999999 | 0 | 0 | 0 | 0 |
| DIM\_LOYALTY\_ACCOUNT | ENROLL\_STORE\_NBR | 6118930 | 21.3 | 331 | 4 | 4 | 9999 | 0 | 0 | 0 | 0 |
| DIM\_LOYALTY\_ACCOUNT | ENROLL\_CHANNEL\_CD | 6118930 | 0 | 3 | 3 | 3 | AAA | 0 | 0 | 0 | 0 |
| DIM\_LOYALTY\_ACCOUNT | ENROLL\_ASSOC\_NBR | 6118930 | 22.0 | 28114 | 7 | 7 | 9999999 | 0 | 0 | 0 | 0 |
| DIM\_LOYALTY\_ACCOUNT | ACCT\_STATUS\_CD | 6118930 | 0 | 3 | 1 | 1 | A | 0 | 0 | 0 | 0 |
| DIM\_LOYALTY\_TIER | TIER\_CD | 9 | 0 | 9 | 2 | 2 | A9 | 0 | 0 | 0 | 0 |
| DIM\_LOYALTY\_TIER | TIER\_NM | 9 | 0 | 9 | 6 | 18 | Aaaaa Aaaa | 0 | 0 | 0 | 0 |
| DIM\_LOYALTY\_TIER | BENEFIT\_DESC | 9 | 0 | 9 | 118 | 644 | free text | 0 | 0 | 0 | 0 |
| DIM\_OFFER | OFFER\_CD | 48116 | 0 | 48116 | 10 | 10 | AA99999999 | 0 | 0 | 0 | 0 |
| DIM\_OFFER | OFFER\_HEADLINE\_TXT | 48116 | 0 | 36708 | 12 | 171 | free text | 0 | 0 | 0 | 0 |
| DIM\_OFFER | OFFER\_TERMS\_TXT | 48116 | 3.8 | 14337 | 40 | 1846 | free text | 0 | 0 | 0 | 0 |
| DIM\_OFFER | DISCOUNT\_TYPE\_CD | 48116 | 0 | 3 | 2 | 2 | AA | 0 | 0 | 0 | 0 |
| DIM\_OFFER | TARGET\_SEGMENT\_CD | 48116 | 55.4 | 11 | 3 | 3 | A99 | 0 | 0 | 0 | 0 |
| DIM\_OFFER | VENDOR\_NBR | 48116 | 28.7 | 1164 | 8 | 8 | 99999999 | 0 | 0 | 0 | 0 |
| DIM\_PET | PET\_NM | 2307741 | 0.7 | 208114 | 1 | 44 | Aaaaa | 0 | 0 | 0 | 0 |
| DIM\_PET | SPECIES\_CD | 2307741 | 0 | 4 | 3 | 3 | AAA | 0 | 0 | 0 | 0 |
| DIM\_PET | BREED\_NM | 2307741 | 12.9 | 611 | 3 | 48 | Aaaaaaaa Aaa | 0 | 0 | 0 | 0 |

… (52 more rows in the original file)

## cust\_mart\_views.sql

[Open the file](inputs/cust_mart_views.sql) · SQL code, 4 KB

```
-- EDW_PRD.CUST_MART views, GET_DDL output 2026-02-09

create or replace view EDW_PRD.CUST_MART.V_CREDIT_APP_SUMMARY_MTH (
    APP_MONTH_KEY, STORE_KEY, APP_CNT, APPROVED_CNT, APPROVAL_PCT,
    AVG_BUREAU_SCORE_NBR, AVG_STATED_INCOME_AMT
) as
select  trunc(a.APP_DATE_KEY / 100)::number(6,0)                     as APP_MONTH_KEY,
        a.STORE_KEY,
        count(*)                                                     as APP_CNT,
        sum(iff(a.DECISION_CD = 'A', 1, 0))                          as APPROVED_CNT,
        sum(iff(a.DECISION_CD = 'A', 1, 0)) / count(*)               as APPROVAL_PCT,
        round(avg(a.BUREAU_SCORE_NBR), 0)                            as AVG_BUREAU_SCORE_NBR,
        round(avg(a.STATED_INCOME_AMT), 0)                           as AVG_STATED_INCOME_AMT
from    EDW_PRD.CUST_MART.FACT_CREDIT_APP a
group by 1, 2
having  count(distinct a.CUSTOMER_KEY) >= 10;   -- HP 2024-06: no small stores


create or replace view EDW_PRD.CUST_MART.V_CUSTOMER_360 (
    CUSTOMER_KEY, LOYALTY_NBR, FULL_NM, EMAIL_ADDR, AGE_BAND_CD, HOUSEHOLD_NM,
    MAILING_ADDR_TXT, STATE_CD, TIER_NM, POINTS_CLOSE_QTY, SALES_12M_AMT,
    CARD_BALANCE_AMT, PET_CNT
) as
with pts as (
    select LOYALTY_ACCT_KEY, POINTS_CLOSE_QTY
    from   EDW_PRD.CUST_MART.FACT_POINTS_BALANCE_DLY
    where  SNAPSHOT_DATE_KEY = to_number(to_char(current_date - 1, 'YYYYMMDD'))
), sls as (
    select CUSTOMER_KEY, sum(NET_SALES_AMT) as SALES_12M_AMT
    from   EDW_PRD.CUST_MART.FACT_LOYALTY_TXN
    where  DATE_KEY >= to_number(to_char(dateadd(month, -12, current_date), 'YYYYMMDD'))
    group by CUSTOMER_KEY
), crd as (
    select CUSTOMER_KEY, STMT_BALANCE_AMT
    from   EDW_PRD.CUST_MART.FACT_CREDIT_ACCT_MTH
    qualify row_number() over (partition by CUSTOMER_KEY order by MONTH_KEY desc) = 1
), pet as (
    select CUSTOMER_KEY, count(*) as PET_CNT
    from   EDW_PRD.CUST_MART.DIM_PET
    where  PROFILE_STATUS_CD = 'A'
    group by CUSTOMER_KEY
)
select  c.CUSTOMER_KEY,
        c.LOYALTY_NBR,
        trim(coalesce(c.PREFERRED_NM, c.FIRST_NM) || ' ' || c.LAST_NM)  as FULL_NM,
        c.EMAIL_ADDR,
        case when c.BIRTH_DT is null                              then 'UNK'
             when datediff(year, c.BIRTH_DT, current_date) < 25   then '<25'
             when datediff(year, c.BIRTH_DT, current_date) < 45   then '25-44'
             when datediff(year, c.BIRTH_DT, current_date) < 65   then '45-64'
             else '65+' end                                             as AGE_BAND_CD,
        h.HOUSEHOLD_NM,
        a.ADDR_LINE_1 || ', ' || a.CITY_NM || ' ' || a.STATE_CD || ' ' || a.ZIP5_CD
                                                                        as MAILING_ADDR_TXT,
        a.STATE_CD,
        t.TIER_NM,
        pts.POINTS_CLOSE_QTY,
        sls.SALES_12M_AMT,
        crd.STMT_BALANCE_AMT                                            as CARD_BALANCE_AMT,
        pet.PET_CNT
from      EDW_PRD.CUST_MART.DIM_CUSTOMER c
left join EDW_PRD.CUST_MART.DIM_CUSTOMER_ADDRESS a
       on a.CUSTOMER_KEY = c.CUSTOMER_KEY and a.ADDRESS_TYPE_CD = 'BI'
left join EDW_PRD.CUST_MART.DIM_HOUSEHOLD h        on h.HEAD_CUSTOMER_KEY = c.CUSTOMER_KEY
left join EDW_PRD.CUST_MART.DIM_LOYALTY_ACCOUNT l  on l.CUSTOMER_KEY = c.CUSTOMER_KEY and l.ACCT_STATUS_CD = 'A'
left join EDW_PRD.CUST_MART.DIM_LOYALTY_TIER t     on t.LOYALTY_TIER_KEY = l.LOYALTY_TIER_KEY
left join pts on pts.LOYALTY_ACCT_KEY = l.LOYALTY_ACCT_KEY
left join sls on sls.CUSTOMER_KEY = c.CUSTOMER_KEY
left join crd on crd.CUSTOMER_KEY = c.CUSTOMER_KEY
left join pet on pet.CUSTOMER_KEY = c.CUSTOMER_KEY
where   c.CURRENT_FLG;


create or replace view EDW_PRD.CUST_MART.V_STORE_OFFER_DLY (
    DATE_KEY, STORE_KEY, OFFER_CD, OFFER_HEADLINE_TXT, REDEMPTION_CNT,
    DISCOUNT_GIVEN_AMT, VENDOR_BILLED_AMT
) as
select  r.DATE_KEY,
        r.STORE_KEY,
        o.OFFER_CD,
        o.OFFER_HEADLINE_TXT,
        count(*)                  as REDEMPTION_CNT,
        sum(r.DISCOUNT_GIVEN_AMT) as DISCOUNT_GIVEN_AMT,
        sum(r.VENDOR_BILLED_AMT)  as VENDOR_BILLED_AMT
from    EDW_PRD.CUST_MART.FACT_OFFER_REDEMPTION r
join    EDW_PRD.CUST_MART.DIM_OFFER o on o.OFFER_KEY = r.OFFER_KEY
group by 1, 2, 3, 4;
```

## governance\_tags.sql

[Open the file](inputs/governance_tags.sql) · SQL code, 3 KB

```
-- GOVERNANCE.TAGS  tag definitions, as deployed in production
-- Pulled with GET_DDL 2026-02-09. Values follow DG-014 v2.1.
-- Owner role for these objects: GOV_TAG_ADMIN (holds APPLY TAG ON ACCOUNT)
-- No masking policies are attached to any tag. Masking is a separate project, DG-022.

USE DATABASE GOVERNANCE;
USE SCHEMA TAGS;

-- object level --------------------------------------------------------------
CREATE TAG IF NOT EXISTS DATA_DOMAIN
  ALLOWED_VALUES 'CUSTOMER','LOYALTY','MARKETING','CREDIT','PET_SERVICES','TAX',
                 'INVENTORY','SALES','VENDOR','FINANCE','WORKFORCE','REFERENCE'
  COMMENT = 'Business subject area. One per table or view.';

CREATE TAG IF NOT EXISTS DATA_OWNER
  ALLOWED_VALUES 'MKT_LOYALTY','MKT_DIGITAL','CREDIT_SVC','PET_HEALTH','TAX_ACCTG',
                 'PRIVACY_OFC','DATA_MGMT','MERCH_OPS','SUPPLY_CHAIN','FIN_RPT','HR_OPS'
  COMMENT = 'Owning department code, DG-014 section 3.2.';

CREATE TAG IF NOT EXISTS DATA_STEWARD
  COMMENT = 'Network ID of the named steward, upper case. Open value list.';

CREATE TAG IF NOT EXISTS SOURCE_SYSTEM
  ALLOWED_VALUES 'CRM365','MDM_HUB','LOYALTY_ENG','PROMO_MGR','POS','PLCC_BANK','EMAIL_ESP',
                 'WEB_COMMERCE','PETRX','TAX_CERT','SURVEY','THIRD_PARTY','WMS','ERP_FIN',
                 'HRIS','EDW_DERIVED'
  COMMENT = 'System that supplies the rows. EDW_DERIVED for views.';

CREATE TAG IF NOT EXISTS REFRESH_CADENCE
  ALLOWED_VALUES 'INTRADAY','DAILY','WEEKLY','MONTHLY','ON_CHANGE','ON_QUERY'
  COMMENT = 'How often the object is loaded. ON_QUERY for views.';

CREATE TAG IF NOT EXISTS RETENTION_CLASS
  ALLOWED_VALUES 'R13M','R3Y','R7Y','R10Y','PERM','ACTIVE3Y','ACTIVE7Y'
  COMMENT = 'Retention class, DG-014 section 3.4. Tables only.';

CREATE TAG IF NOT EXISTS HIGHEST_SENSITIVITY
  ALLOWED_VALUES 'PUBLIC','INTERNAL','CONFIDENTIAL','RESTRICTED'
  COMMENT = 'Highest SENSITIVITY found on any column of the object.';

-- column level --------------------------------------------------------------
CREATE TAG IF NOT EXISTS SENSITIVITY
  ALLOWED_VALUES 'PUBLIC','INTERNAL','CONFIDENTIAL','RESTRICTED'
  COMMENT = 'Set on every column. Never set on the table or view itself.';

CREATE TAG IF NOT EXISTS PII_CATEGORY
  ALLOWED_VALUES 'NAME','CONTACT','ADDRESS','GOVT_ID','DOB','FINANCIAL','CREDENTIAL',
                 'CUST_ID','ONLINE_ID','DEMOGRAPHIC','EMP_ID','FREE_TEXT'
  COMMENT = 'Kind of personal data. Only where DG-014 section 4 gives one.';

-- retired -------------------------------------------------------------------
-- 2024 pilot tag. Taken off each schema as the schema comes onto DG-014.
-- Drop once no references are left.
CREATE TAG IF NOT EXISTS PII_FLAG
  ALLOWED_VALUES 'Y','N'
  COMMENT = 'RETIRED. 2024 pilot, set by column name search.';
```
