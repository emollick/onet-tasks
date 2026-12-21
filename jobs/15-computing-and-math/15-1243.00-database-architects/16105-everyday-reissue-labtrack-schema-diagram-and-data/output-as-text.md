# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## LabTrack\_Data\_Dictionary\_v7.4.xlsx

[Open the file](output/LabTrack_Data_Dictionary_v7.4.xlsx) · Excel workbook, 29 KB

**Sheet: Tables**

| Subject area | Table | Description | Primary key | Rows (approx.) |
|---|---|---|---|---|
| Clients &amp; Fields | account | Every customer of the lab: ag retailers, growers, consultants, research groups. Each branch of a dealer group is an account of its own | account\_id | 6842 |
| Clients &amp; Fields | account\_contact | People at an account. One row per person per account | contact\_id | 11027 |
| Clients &amp; Fields | county | Counties in ND, MN, SD and MT, for field locations and the fall summary maps | county\_fips | 262 |
| Clients &amp; Fields | field | A piece of ground sampled for a grower | field\_id | 148903 |
| Clients &amp; Fields | portal\_user | Customer portal logins. A contact has one or none; most have none | portal\_user\_id | 2316 |
| Samples | manure\_sample | What is recorded only for manure. One row for each sample of type M, with the same sample\_id | sample\_id | 21907 |
| Samples | plant\_sample | What is recorded only for plant tissue. One row for each sample of type P, with the same sample\_id | sample\_id | 164218 |
| Samples | sample | One bag, bottle or tissue sample with its own lab number. Splits the lab makes to check itself are rows here too. Detail for soil, tissue and manure is in soil\_sample, plant\_sample and manure\_sample | sample\_id | 2914376 |
| Samples | sample\_package | Packages ordered on a sample | sample\_id, package\_id | 3377204 |
| Samples | soil\_sample | What is recorded only for soil. One row for each sample of type S, with the same sample\_id | sample\_id | 2688940 |
| Samples | submission | One box or drop-off of samples received with one form | submission\_id | 187452 |
| Testing &amp; QC | analyte | What is measured | analyte\_id | 38 |
| Testing &amp; QC | batch | One run of one method on a tray of samples plus QC | batch\_id | 214655 |
| Testing &amp; QC | employee | Lab and office staff, past and present, incl. seasonal | employee\_id | 212 |
| Testing &amp; QC | instrument | Bench instruments that produce readings | instrument\_id | 29 |
| Testing &amp; QC | method | A lab procedure for one analyte. Several methods may exist for the same analyte | method\_id | 57 |
| Testing &amp; QC | package\_method | Methods that make up each package | package\_id, method\_id | 268 |
| Testing &amp; QC | qc\_result | Quality control readings run inside a batch | qc\_result\_id | 1103870 |
| Testing &amp; QC | reference\_material | Certified soils, tissues and solutions bought to check accuracy. One row per lot | ref\_material\_id | 46 |
| Testing &amp; QC | result | One measured value for a sample by a method on one run. A rerun is another row, so a sample and method can have more than one | result\_id | 31448902 |
| Testing &amp; QC | test\_package | A set of tests sold under one code | package\_id | 34 |
| Agronomy | crop | Crops we make recommendations for or test tissue from | crop\_id | 41 |
| Agronomy | recommendation | Nutrient rate worked out for a planned crop. One row per crop plan line and nutrient | recommendation\_id | 7855430 |
| Agronomy | sample\_crop\_plan | Crops the grower is thinking of planting on the ground a soil sample came from. Up to three per soil sample | sample\_id, plan\_seq | 3962115 |
| Agronomy | sufficiency\_range | Soil test levels used to rate a result Very Low to Very High by crop | crop\_id, analyte\_id, rating\_code | 1015 |
| Reporting &amp; Billing | invoice | Invoice header. One row per invoice sent to an account | invoice\_id | 96118 |
| Reporting &amp; Billing | invoice\_line | Invoice detail. One row per charge on an invoice | invoice\_id, line\_no | 402775 |
| Reporting &amp; Billing | report | Reports issued to customers. One row each time a report goes out, so a submission with reissues has more than one | report\_id | 191306 |
| Not modeled | instr\_load\_stage | Instrument loader landing table. Readings wait here until they are posted to result; emptied every night. In use, but do not report from it | none | 0 |
| Not modeled | result\_bak\_20251103 | Backup copy of rejected and changed results, taken before a cleanup in November 2025. Not part of the application. To be dropped after year-end close | none | 1204551 |
| Not modeled | tmp\_county\_2023 | FIPS list loaded once to fix the county names. No longer used; the live table is county | none | 262 |

**Sheet: Columns**

| Table | # | Column | Data type | Null | Key | Default | Description |
|---|---|---|---|---|---|---|---|
| account | 1 | account\_id | int | N | PK | identity | Internal id, system assigned |
| account | 2 | account\_no | varchar(8) | N | AK |   | Account number printed on reports and invoices, e.g. D0412. Never reused |
| account | 3 | account\_name | varchar(80) | N |   |   | Business or farm name |
| account | 4 | account\_type | char(1) | N |   |   | Kind of customer, see Codes |
| account | 5 | parent\_account\_id | int | Y | FK |   | Head office account, when this account is a branch of a dealer group. Blank for head offices and for everyone not in a group |
| account | 6 | address\_1 | varchar(60) | Y |   |   | Mailing address |
| account | 7 | city | varchar(40) | Y |   |   | Mailing city |
| account | 8 | state\_code | char(2) | Y |   |   | State or province, postal abbreviation |
| account | 9 | postal\_code | varchar(10) | Y |   |   | ZIP or Canadian postal code |
| account | 10 | phone | varchar(20) | Y |   |   | Main phone, as typed |
| account | 11 | discount\_pct | decimal(5,2) | N |   | 0 | Percent off list price for this account, 0 to 100. Applied when the invoice is made |
| account | 12 | credit\_hold | bit | N |   | 0 | 1 = no new submissions released until A/R clears the account |
| account | 13 | is\_active | bit | N |   | 1 | 0 = closed, kept for history |
| account | 14 | created\_at | datetime2(0) | N |   | sysdatetime() | When the account was set up |
| account\_contact | 1 | contact\_id | int | N | PK | identity | Internal id |
| account\_contact | 2 | account\_id | int | N | FK |   | Account this person belongs to |
| account\_contact | 3 | first\_name | varchar(40) | N |   |   | Given name |
| account\_contact | 4 | last\_name | varchar(40) | N |   |   | Family name |
| account\_contact | 5 | email | varchar(120) | Y |   |   | Where report PDFs are sent if is\_report\_recipient is 1. Blank = mail paper copy |
| account\_contact | 6 | phone | varchar(20) | Y |   |   | Direct or cell number |
| account\_contact | 7 | is\_report\_recipient | bit | N |   | 1 | 1 = gets a copy of each report for the account |
| account\_contact | 8 | is\_active | bit | N |   | 1 | 0 = has left or asked to be removed |
| county | 1 | county\_fips | char(5) | N | PK |   | Five-digit FIPS code, state + county |
| county | 2 | county\_name | varchar(40) | N |   |   | County name without the word County |
| county | 3 | state\_code | char(2) | N |   |   | State postal abbreviation |
| field | 1 | field\_id | int | N | PK | identity | Internal id |
| field | 2 | grower\_account\_id | int | N | FK |   | Grower who farms the field |
| field | 3 | field\_name | varchar(60) | N |   |   | Grower's own name for it, e.g. Home NW |
| field | 4 | county\_fips | char(5) | Y | FK |   | County the field is in. Blank for Canadian fields |
| field | 5 | legal\_desc | varchar(60) | Y |   |   | Quarter-section-township-range, e.g. NW 14-139-49 |
| field | 6 | acres | decimal(7,1) | Y |   |   | Farmed acres |
| field | 7 | latitude | decimal(9,6) | Y |   |   | Center of the field, decimal degrees (WGS 84). Blank = field not mapped |
| field | 8 | longitude | decimal(9,6) | Y |   |   | Center of the field, decimal degrees (WGS 84). Blank = field not mapped |
| field | 9 | is\_active | bit | N |   | 1 | 0 = no longer farmed by this grower |
| portal\_user | 1 | portal\_user\_id | int | N | PK | identity | Internal id |
| portal\_user | 2 | contact\_id | int | N | FK, AK1 |   | Contact who holds the login. One login per contact |
| portal\_user | 3 | login\_email | varchar(120) | N | AK2 |   | Email address they sign in with. Can differ from the contact's email |
| portal\_user | 4 | status | char(1) | N |   | 'I' | Whether the login is invited, active or locked, see Codes |
| portal\_user | 5 | mfa\_enabled | bit | N |   | 0 | 1 = has set up two-step sign-in |
| portal\_user | 6 | last\_login\_at | datetime2(0) | Y |   |   | Last sign-in. Blank until they first sign in |
| manure\_sample | 1 | sample\_id | int | N | PK, FK |   | Sample this detail belongs to, same value as sample.sample\_id |
| manure\_sample | 2 | source\_code | char(3) | N |   |   | Kind of operation the manure came from, see Codes |
| manure\_sample | 3 | is\_liquid | bit | N |   |   | 1 = liquid or slurry, application rates on the report are per 1,000 gal. 0 = solid, rates are per ton |
| manure\_sample | 4 | application\_method | varchar(30) | Y |   |   | How the customer means to spread it, as written on the form, e.g. broadcast, injected |
| plant\_sample | 1 | sample\_id | int | N | PK, FK |   | Sample this detail belongs to, same value as sample.sample\_id |
| plant\_sample | 2 | crop\_id | int | N | FK |   | Crop the plant material is from |
| plant\_sample | 3 | growth\_stage | varchar(12) | Y |   |   | Growth stage when taken, e.g. V6, Feekes 5 |
| plant\_sample | 4 | plant\_part | varchar(30) | Y |   |   | Part of the plant sent, e.g. flag leaf, petiole |
| sample | 1 | sample\_id | int | N | PK | identity | Internal id |
| sample | 2 | submission\_id | int | N | FK |   | Submission it came in with |
| sample | 3 | lab\_year | smallint | N | AK |   | Calendar year of the lab number |
| sample | 4 | lab\_no | int | N | AK |   | Lab number on the sample bag label. Starts over at 1 each January, so it identifies a sample only together with lab\_year |
| sample | 5 | sample\_type | char(1) | N |   |   | What was sent in, see Codes. Decides the detail table: S soil\_sample, P plant\_sample, M manure\_sample, W none |
| sample | 6 | field\_id | int | Y | FK |   | Field it was taken from, when known |
| sample | 7 | client\_sample\_ref | varchar(30) | Y |   |   | Customer's own label for the sample |
| sample | 8 | parent\_sample\_id | int | Y | FK |   | On a split the lab made to check itself, the original sample. The split has its own lab number. Blank on ordinary samples |
| sample | 9 | collected\_on | date | Y |   |   | Date taken in the field, from the form |
| sample | 10 | status | char(1) | N |   | 'L' | Where the sample is, see Codes |
| sample\_package | 1 | sample\_id | int | N | PK, FK |   | Sample the package was ordered on |

… (130 more rows in the original file)

**Sheet: Relationships**

| Parent table | Parent column(s) | Child table | Child column(s) | Parent end | Child end | Identifying | Enforced | Constraint name | Meaning |
|---|---|---|---|---|---|---|---|---|---|
| account | account\_id | account | parent\_account\_id | Zero or one | Zero or many | No | Yes | FK\_account\_account\_parent | A head office account has branch accounts. Blank on head offices and on accounts not in a dealer group |
| account | account\_id | account\_contact | account\_id | One and only one | Zero or many | No | Yes | FK\_account\_contact\_account | An account has contacts |
| account | account\_id | field | grower\_account\_id | One and only one | Zero or many | No | Yes | FK\_field\_account | A grower account farms fields |
| account | account\_id | submission | submitter\_account\_id | One and only one | Zero or many | No | Yes | FK\_submission\_account\_submitter | Submitter: the account that sent the samples in, normally the retailer or consultant |
| account | account\_id | submission | grower\_account\_id | Zero or one | Zero or many | No | Yes | FK\_submission\_account\_grower | Grower: the account the samples belong to. Blank if the submitter did not say |
| account | account\_id | invoice | account\_id | One and only one | Zero or many | No | Yes | FK\_invoice\_account | An account is billed on invoices |
| account\_contact | contact\_id | portal\_user | contact\_id | One and only one | Zero or one | No | Yes | FK\_portal\_user\_account\_contact | A contact has at most one portal login |
| account\_contact | contact\_id | submission | contact\_id | Zero or one | Zero or many | No | Yes | FK\_submission\_account\_contact | The contact to call with questions about a submission |
| county | county\_fips | field | county\_fips | Zero or one | Zero or many | No | Yes | FK\_field\_county | A county contains fields. Blank for Canadian fields |
| field | field\_id | sample | field\_id | Zero or one | Zero or many | No | Yes | FK\_sample\_field | A field has samples taken from it. Blank when the field is not known |
| sample | sample\_id | manure\_sample | sample\_id | One and only one | Zero or one | Yes | Yes | FK\_manure\_sample\_sample | Subtype of sample: the manure detail row, when sample\_type is M. Saved together with the sample. A sample is in only one detail table |
| sample | sample\_id | plant\_sample | sample\_id | One and only one | Zero or one | Yes | Yes | FK\_plant\_sample\_sample | Subtype of sample: the plant tissue detail row, when sample\_type is P. Saved together with the sample. A sample is in only one detail table |
| sample | sample\_id | sample | parent\_sample\_id | Zero or one | Zero or many | No | Yes | FK\_sample\_sample\_parent | An original sample has splits the lab made to check itself. Blank on ordinary samples |
| sample | sample\_id | sample\_package | sample\_id | One and only one | Zero or many | Yes | Yes | FK\_sample\_package\_sample | A sample has packages ordered on it. It can wait a day with none |
| sample | sample\_id | soil\_sample | sample\_id | One and only one | Zero or one | Yes | Yes | FK\_soil\_sample\_sample | Subtype of sample: the soil detail row, when sample\_type is S. Saved together with the sample. A sample is in only one detail table |
| sample | sample\_id | result | sample\_id | One and only one | Zero or many | No | Yes | FK\_result\_sample | A sample has results, one per method and run |
| soil\_sample | sample\_id | sample\_crop\_plan | sample\_id | One and only one | Zero or many | Yes | Yes | FK\_sample\_crop\_plan\_soil\_sample | A soil sample has up to three planned crops. Only soil samples have them, so the parent is soil\_sample, not sample |
| submission | submission\_id | sample | submission\_id | One and only one | One or many | No | Yes | FK\_sample\_submission | A submission contains samples. LabTrack will not save a submission without at least one |
| submission | submission\_no | invoice\_line | submission\_no | Zero or one | Zero or many | No | No (NE) | none | A submission is charged on invoice lines. Join text to text on the form number, not the id. Blank on freight and supply lines |
| submission | submission\_id | report | submission\_id | One and only one | Zero or many | No | Yes | FK\_report\_submission | A submission has an original report and any reissues |
| analyte | analyte\_id | method | analyte\_id | One and only one | Zero or many | No | Yes | FK\_method\_analyte | An analyte is measured by one or several methods |
| analyte | analyte\_id | recommendation | analyte\_id | One and only one | Zero or many | No | Yes | FK\_recommendation\_analyte | The nutrient, or lime, a recommended rate is for |
| analyte | analyte\_id | sufficiency\_range | analyte\_id | One and only one | Zero or many | Yes | Yes | FK\_sufficiency\_range\_analyte | An analyte is rated by ranges set for each crop |
| batch | batch\_id | qc\_result | batch\_id | One and only one | Zero or many | No | Yes | FK\_qc\_result\_batch | A batch is checked by QC readings. A batch can be open before any are posted |
| batch | batch\_id | result | batch\_id | Zero or one | Zero or many | No | No (NE) | none | A batch produces results. Blank for results keyed by hand. A batch can be open before any are posted |
| employee | employee\_id | submission | received\_by\_employee\_id | One and only one | Zero or many | No | Yes | FK\_submission\_employee | The employee who logged the submission in |
| employee | employee\_id | batch | analyst\_employee\_id | One and only one | Zero or many | No | Yes | FK\_batch\_employee | The analyst who ran the batch |
| employee | employee\_id | result | reviewed\_by\_employee\_id | Zero or one | Zero or many | No | Yes | FK\_result\_employee | The employee who released or rejected the result. Blank when nobody is recorded |
| employee | badge\_no | recommendation | approved\_by\_badge | Zero or one | Zero or many | No | No (NE) | none | The agronomist who signed off the recommendation. Join on badge number, not employee\_id. Blank until signed off |
| employee | employee\_id | report | issued\_by\_employee\_id | One and only one | Zero or many | No | Yes | FK\_report\_employee | The employee who released the report |
| instrument | instrument\_id | batch | instrument\_id | Zero or one | Zero or many | No | Yes | FK\_batch\_instrument | The instrument a batch was run on. Blank for manual methods |
| method | method\_id | batch | method\_id | One and only one | Zero or many | No | Yes | FK\_batch\_method | A method is run in batches, one method to a batch |
| method | method\_id | package\_method | method\_id | One and only one | Zero or many | Yes | Yes | FK\_package\_method\_method | A method is part of packages |
| method | method\_id | result | method\_id | One and only one | Zero or many | No | Yes | FK\_result\_method | A method is used for results and gives them their unit |
| reference\_material | ref\_material\_id | qc\_result | ref\_material\_id | Zero or one | Zero or many | No | Yes | FK\_qc\_result\_reference\_material | A lot of certified reference material is read in QC checks. Blank unless qc\_type is R |
| test\_package | package\_id | sample\_package | package\_id | One and only one | Zero or many | Yes | Yes | FK\_sample\_package\_test\_package | A package is ordered on samples |
| test\_package | package\_id | package\_method | package\_id | One and only one | Zero or many | Yes | Yes | FK\_package\_method\_test\_package | A package is made up of methods |
| test\_package | package\_id | invoice\_line | package\_id | Zero or one | Zero or many | No | Yes | FK\_invoice\_line\_test\_package | A package is billed on invoice lines. Blank on freight, bag and probe lines |
| crop | crop\_id | plant\_sample | crop\_id | One and only one | Zero or many | No | Yes | FK\_plant\_sample\_crop | The crop a tissue sample is from |
| crop | crop\_id | soil\_sample | previous\_crop\_id | Zero or one | Zero or many | No | Yes | FK\_soil\_sample\_crop | The crop on the field the season before a soil sample was taken. Blank when not given |
| crop | crop\_id | sample\_crop\_plan | crop\_id | One and only one | Zero or many | No | Yes | FK\_sample\_crop\_plan\_crop | A crop is named on crop plan lines |
| crop | crop\_id | sufficiency\_range | crop\_id | One and only one | Zero or many | Yes | Yes | FK\_sufficiency\_range\_crop | A crop has its own ranges for each analyte |
| sample\_crop\_plan | sample\_id, plan\_seq | recommendation | sample\_id, plan\_seq | One and only one | Zero or many | No | Yes | FK\_recommendation\_sample\_crop\_plan | A crop plan line gets one rate per nutrient. Join on both columns |
| invoice | invoice\_id | invoice\_line | invoice\_id | One and only one | One or many | Yes | Yes | FK\_invoice\_line\_invoice | An invoice is made up of lines. LabTrack will not save an invoice without at least one |

**Sheet: Codes**

| Table | Column | Code | Meaning |
|---|---|---|---|
| account | account\_type | D | Dealer (ag retailer or co-op) |
| account | account\_type | G | Grower |
| account | account\_type | C | Crop consultant |
| account | account\_type | R | Research (university, extension, seed company trials) |
| portal\_user | status | I | Invited |
| portal\_user | status | A | Active |
| portal\_user | status | L | Locked after failed sign-ins |
| manure\_sample | source\_code | DAI | Dairy |
| manure\_sample | source\_code | BEF | Beef |
| manure\_sample | source\_code | SWN | Swine |
| manure\_sample | source\_code | PLT | Poultry |
| manure\_sample | source\_code | OTH | Other |
| sample | sample\_type | S | Soil |
| sample | sample\_type | P | Plant tissue |
| sample | sample\_type | W | Water |
| sample | sample\_type | M | Manure |
| sample | status | L | Logged in |
| sample | status | T | In testing |
| sample | status | C | All tests complete, not yet reported |
| sample | status | R | Reported |
| sample | status | X | Cancelled before testing |
| sample | status | H | On hold. Old code, on 14 samples from 2018 only. LabTrack no longer sets it; holds are now by account (account.credit\_hold) |
| submission | carrier\_code | UPS | UPS |
| submission | carrier\_code | FDX | FedEx |
| submission | carrier\_code | SPD | Regional parcel carrier |
| submission | carrier\_code | RTE | Our own pickup route |
| submission | carrier\_code | WLK | Walk-in |
| submission | carrier\_code | USP | US Mail |
| submission | status | O | Open, being logged |
| submission | status | T | In testing |
| submission | status | R | Ready to report |
| submission | status | C | Complete, report sent |
| batch | status | O | Open |
| batch | status | C | Closed |
| batch | status | V | Void, all samples rerun |
| employee | role\_code | ANL | Analyst |
| employee | role\_code | TEC | Lab technician |
| employee | role\_code | RCV | Receiving |
| employee | role\_code | AGR | Agronomist |
| employee | role\_code | ADM | Office and billing |
| employee | role\_code | SYS | IT |
| qc\_result | qc\_type | B | Blank |
| qc\_result | qc\_type | D | Duplicate |
| qc\_result | qc\_type | S | Spike |
| qc\_result | qc\_type | C | In-house check soil or tissue |
| qc\_result | qc\_type | R | Certified reference material |
| result | qualifier | &lt; | Below detection limit, value holds the limit |
| result | qualifier | &gt; | Above top standard, value holds the top standard |
| result | qualifier | E | Estimated, small sample |
| result | status | P | Preliminary |
| result | status | F | Final |
| result | status | J | Rejected |
| test\_package | sample\_type | S | Soil |
| test\_package | sample\_type | P | Plant tissue |
| test\_package | sample\_type | M | Manure |
| test\_package | sample\_type | W | Water |
| recommendation | basis\_code | S | Sufficiency |
| recommendation | basis\_code | M | Build and maintain |
| recommendation | basis\_code | R | Crop removal |

… (13 more rows in the original file)

**Sheet: Revisions**

| Document version | Date | By | Change |
|---|---|---|---|
| 5.8 | 2019-11-18 | H. Evans | First issue |
| 6.0 | 2021-01-25 | H. Evans | Invoicing tables added |
| 6.2 | 2022-03-14 | H. Evans | qualifier on result, is\_seasonal on employee, role codes |
| 7.4 | 2026-12-11 | N. Vasquez | Reissued for 7.4, covering releases 6.3 to 7.4. Seven tables added: portal\_user, soil\_sample, plant\_sample, manure\_sample, reference\_material, sample\_crop\_plan, recommendation. price\_code removed. Columns, types, keys and codes matched to the production script of 2026-12-07; row counts are from the … |

## LabTrack\_ERD\_v7.4.pdf

[Open the file](output/LabTrack_ERD_v7.4.pdf) · PDF, 108 KB

```
--- page 1 of 6 ---
Sheyenne Agronomic Laboratories, Inc.
Schema diagram
Database
LabTrack
Release
7.4
Sheet title
Overview
Sheet
1 of 6
Date
11 December 2026
Drawn by
N. Vasquez
Notation: crow's foot (IE), physical model
one and only one
zero or one
one or many
zero or many
identifying: the foreign key is part of
the child's primary key
non-identifying
NE
not enforced: LabTrack relies on the
join, the database has no foreign key
Area sheets show every column and label each line.
subtype symbol, with the column that
decides the subtype. X = exclusive: a row
is in one subtype at most
Clients & Fields
Samples
Testing & QC
Agronomy
Reporting & Billing
Notes
• 28 tables, 44 relationships. 41 are foreign keys in the database, 3 are not enforced.
• Join columns for every line are on the Relationships sheet of
LabTrack_Data_Dictionary_v7.4.xlsx.
• Not drawn: instr_load_stage, result_bak_20251103, tmp_county_2023. The dictionary says
what they are.
• Drawn from the production schema script of 7 December 2026.
portal_user
account_contact
account
county
field
submission
sample
sample_package
soil_sample
plant_sample
manure_sample
test_package
result
employee
analyte
reference_material
package_method
method
batch
instrument
qc_result
sample_crop_plan
crop
recommendation
sufficiency_range
invoice
invoice_line
report
Clients & Fields
Samples
Testing & QC
Agronomy
Reporting & Billing
sample_type
NE
NE
NE

--- page 2 of 6 ---
Sheyenne Agronomic Laboratories, Inc.
Schema diagram
Database
LabTrack
Release
7.4
Sheet title
Clients & Fields
Sheet
2 of 6
Date
11 December 2026
Drawn by
N. Vasquez
Notation: crow's foot (IE), physical model
one and only one
zero or one
one or many
zero or many
identifying: the foreign key is part of
the child's primary key
non-identifying
NE
not enforced: LabTrack relies on the
join, the database has no foreign key
Labels read parent to child, or name the role. Lines
join tables, not rows.
subtype symbol, with the column that
decides the subtype. X = exclusive: a row
is in one subtype at most
table
area
table from another area, see its own sheet
PK primary key  FK foreign key  AK alternate key (unique)
Bold and NN = required. Plain = can be empty (NULL)
Notes
• account and submission are joined twice. submitter_account_id is who sent the samples in;
grower_account_id is who they belong to and can be empty.
• A branch of a dealer group is an account of its own. parent_account_id leads to the head
office.
• portal_user.login_email can differ from account_contact.email.
field
PK
field_id
int
NN
FK
grower_account_id
int
NN
field_name
varchar(60)
NN
FK
county_fips
char(5)
legal_desc
varchar(60)
acres
decimal(7,1)
latitude
decimal(9,6)
longitude
decimal(9,6)
is_active
bit
NN
account
PK
account_id
int
NN
AK
account_no
varchar(8)
NN
account_name
varchar(80)
NN
account_type
char(1)
NN
FK
parent_account_id
int
address_1
varchar(60)
city
varchar(40)
state_code
char(2)
postal_code
varchar(10)
phone
varchar(20)
discount_pct
decimal(5,2)
NN
credit_hold
bit
NN
is_active
bit
NN
created_at
datetime2(0)
NN
account_contact
PK
contact_id
int
NN
FK
account_id
int
NN
first_name
varchar(40)
NN
last_name
varchar(40)
NN
email
varchar(120)
phone
varchar(20)
is_report_recipient
bit
NN
is_active
bit
NN
county
PK
county_fips
char(5)
NN
county_name
varchar(40)
NN
state_code
char(2)
NN
portal_user
PK
portal_user_id
int
NN
FK, AK1
contact_id
int
NN
AK2
login_email
varchar(120)
NN
status
char(1)
NN
mfa_enabled
bit
NN
last_login_at
datetime2(0)
sample
Samples
invoice
Reporting & Billing
submission
Samples
farms
has
contains
is billed on
signs in as
submitter
grower
head office / branch
is sampled as
answers for

--- page 3 of 6 ---
Sheyenne Agronomic Laboratories, Inc.
Schema diagram
Database
LabTrack
Release
7.4
Sheet title
Samples
Sheet
3 of 6
Date
11 December 2026
Drawn by
N. Vasquez
Notation: crow's foot (IE), physical model
one and only one
zero or one
one or many
zero or many
identifying: the foreign key is part of
the child's primary key
non-identifying
NE
not enforced: LabTrack relies on the
join, the database has no foreign key
Labels read parent to child, or name the role. Lines
join tables, not rows.
subtype symbol, with the column that
decides the subtype. X = exclusive: a row
is in one subtype at most
table
area
table from another area, see its own sheet
PK primary key  FK foreign key  AK alternate key (unique)
Bold and NN = required. Plain = can be empty (NULL)
Notes
• lab_no starts over at 1 each January. Find a sample by lab_year and lab_no together.
• soil_sample, plant_sample and manure_sample use the sample_id of their sample. Join on
sample_id.
• invoice_line points to submission by submission_no, the number on the form, not by
submission_id.
• Lab splits are rows in sample with parent_sample_id filled.
submission
PK
submission_id
int
NN
AK
submission_no
varchar(10)
NN
FK
submitter_account_id
int
NN
FK
grower_account_id
int
FK
contact_id
int
received_at
datetime2(0)
NN
FK
received_by_employee_id
int
NN
carrier_code
char(3)
NN
po_no
varchar(20)
is_rush
bit
NN
status
char(1)
NN
sample
PK
sample_id
int
NN
FK
submission_id
int
NN
AK
lab_year
smallint
NN
AK
lab_no
int
NN
sample_type
char(1)
NN
FK
field_id
int
client_sample_ref
varchar(30)
FK
parent_sample_id
int
collected_on
date
status
char(1)
NN
sample_package
PK, FK
sample_id
int
NN
PK, FK
package_id
int
NN
ordered_at
datetime2(0)
NN
is_add_on
bit
NN
soil_sample
PK, FK
sample_id
int
NN
depth_top_in
decimal(4,1)
NN
depth_bottom_in
decimal(4,1)
NN
FK
previous_crop_id
int
grid_zone
varchar(12)
plant_sample
PK, FK
sample_id
int
NN
FK
crop_id
int
NN
growth_stage
varchar(12)
plant_part
varchar(30)
manure_sample
PK, FK
sample_id
int
NN
source_code
char(3)
NN
is_liquid
bit
NN
application_method
varchar(30)
account
Clients & Fields
account_contact
Clients & Fields
employee
Testing & QC
report
Reporting & Billing
invoice_line
Reporting & Billing
field
Clients & Fields
test_package
Testing & QC
result
Testing & QC
sample_crop_plan
Agronomy
crop
Agronomy
sample_type
W water has no detail table
is sampled as
answers for
has ordered
is reported in
contains
has planned
grower
is sampled as
P  tissue
is ordered on
is tested in
submitter
NE is charged on
invoice_line.submission_no
= submission.submission_no
logs in
was grown before
original / split
M  manure
S  soil

--- page 4 of 6 ---
Sheyenne Agronomic Laboratories, Inc.
Schema diagram
Database
LabTrack
Release
7.4
Sheet title
Testing & QC
Sheet
4 of 6
Date
11 December 2026
Drawn by
N. Vasquez
Notation: crow's foot (IE), physical model
one and only one
zero or one
one or many
zero or many
identifying: the foreign key is part of
the child's primary key
non-identifying
NE
not enforced: LabTrack relies on the
join, the database has no foreign key
Labels read parent to child, or name the role. Lines
join tables, not rows.
subtype symbol, with the column that
decides the subtype. X = exclusive: a row
is in one subtype at most
table
area
table from another area, see its own sheet
PK primary key  FK foreign key  AK alternate key (unique)
Bold and NN = required. Plain = can be empty (NULL)
Notes
• A sample and method can have more than one result, one for each run_no. Expect extra
rows unless you pick a run.
• result has no unit. Take it from method.reporting_unit.
• Hand-keyed results have no batch_id, so an inner join to batch drops them.
• recommendation points to employee by badge number, not employee_id.
reference_material
PK
ref_material_id
int
NN
AK
lot_no
varchar(20)
NN
material_name
varchar(80)
NN
supplier_name
varchar(60)
NN
received_on
date
NN
expires_on
date
employee
PK
employee_id
int
NN
AK
badge_no
varchar(6)
NN
first_name
varchar(40)
NN
last_name
varchar(40)
NN
role_code
char(3)
NN
is_seasonal
bit
NN
is_active
bit
NN
qc_result
PK
qc_result_id
int
NN
FK
batch_id
int
NN
qc_type
char(1)
NN
FK
ref_material_id
int
tray_position
smallint
NN
expected_value
decimal(12,4)
measured_value
decimal(12,4)
NN
passed
bit
NN
batch
PK
batch_id
int
NN
AK
batch_no
varchar(14)
NN
FK
method_id
int
NN
FK
instrument_id
int
FK
analyst_employee_id
int
NN
run_started_at
datetime2(0)
NN
run_finished_at
datetime2(0)
status
char(1)
NN
result
PK
result_id
bigint
NN
FK, AK
sample_id
int
NN
FK, AK
method_id
int
NN
AK
run_no
tinyint
NN
FK NE
batch_id
int
result_value
decimal(12,4)
qualifier
char(1)
status
char(1)
NN
FK
reviewed_by_employee_id
int
reviewed_at
datetime2(0)
instrument
PK
instrument_id
int
NN
AK
asset_tag
varchar(10)
NN
instrument_name
varchar(60)
NN
serial_no
varchar(40)
room_no
varchar(8)
in_service_on
date
NN
out_of_service_on
date
method
PK
method_id
int
NN
AK
method_code
varchar(12)
NN
method_name
varchar(80)
NN
FK
analyte_id
int
NN
reporting_unit
varchar(12)
NN
detection_limit
decimal(9,4)
reference_text
varchar(120)
effective_from
date
NN
retired_on
date
analyte
PK
analyte_id
int
NN
AK
analyte_code
varchar(8)
NN
analyte_name
varchar(60)
NN
display_order
smallint
NN
package_method
PK, FK
package_id
int
NN
PK, FK
method_id
int
NN
run_seq
smallint
NN
test_package
PK
package_id
int
NN
AK
package_code
varchar(8)
NN
package_name
varchar(60)
NN
sample_type
char(1)
NN
list_price
decimal(9,2)
NN
is_active
bit
NN
submission
Samples
report
Reporting & Billing
sample
Samples
recommendation
Agronomy
sufficiency_range
Agronomy
sample_package
Samples
invoice_line
Reporting & Billing
releases
is tested in
logs in
is billed on
is read in
is ordered on
is rated by
NE produces
result.batch_id
= batch.batch_id
runs
is run in
is listed in
is checked by
is measured by
is made up of
NE signs off
recommendation.approved_by_badge
= employee.badge_no
is used for
is used for
reviews
is applied in

--- page 5 of 6 ---
Sheyenne Agronomic Laboratories, Inc.
Schema diagram
Database
LabTrack
Release
7.4
Sheet title
Agronomy
Sheet
5 of 6
Date
11 December 2026
Drawn by
N. Vasquez
Notation: crow's foot (IE), physical model
one and only one
zero or one
one or many
zero or many
identifying: the foreign key is part of
the child's primary key
non-identifying
NE
not enforced: LabTrack relies on the
join, the database has no foreign key
Labels read parent to child, or name the role. Lines
join tables, not rows.
subtype symbol, with the column that
decides the subtype. X = exclusive: a row
is in one subtype at most
table
area
table from another area, see its own sheet
PK primary key  FK foreign key  AK alternate key (unique)
Bold and NN = required. Plain = can be empty (NULL)
Notes
• Join recommendation to sample_crop_plan on both columns, sample_id and plan_seq.
• sample_crop_plan and recommendation exist for soil samples only. Their sample_id is the
same value as sample.sample_id.
• recommendation points to employee by badge number, not employee_id.
sample_crop_plan
PK, FK
sample_id
int
NN
PK
plan_seq
tinyint
NN
FK
crop_id
int
NN
yield_goal
decimal(7,1)
crop
PK
crop_id
int
NN
AK
crop_code
varchar(6)
NN
crop_name
varchar(40)
NN
yield_unit
varchar(8)
NN
is_active
bit
NN
recommendation
PK
recommendation_id
int
NN
FK, AK
sample_id
int
NN
FK, AK
plan_seq
tinyint
NN
FK, AK
analyte_id
int
NN
rate_lb_ac
decimal(7,1)
NN
basis_code
char(1)
NN
FK NE
approved_by_badge
varchar(6)
created_at
datetime2(0)
NN
sufficiency_range
PK, FK
crop_id
int
NN
PK, FK
analyte_id
int
NN
PK
rating_code
char(2)
NN
low_value
decimal(9,3)
NN
high_value
decimal(9,3)
soil_sample
Samples
plant_sample
Samples
employee
Testing & QC
analyte
Testing & QC
NE signs off
recommendation.approved_by_badge
= employee.badge_no
is sampled as
is applied in
has planned
gets
is rated by
is rated by
is named on
was grown before

--- page 6 of 6 ---
Sheyenne Agronomic Laboratories, Inc.
Schema diagram
Database
LabTrack
Release
7.4
Sheet title
Reporting & Billing
Sheet
6 of 6
Date
11 December 2026
Drawn by
N. Vasquez
Notation: crow's foot (IE), physical model
one and only one
zero or one
one or many
zero or many
identifying: the foreign key is part of
the child's primary key
non-identifying
NE
not enforced: LabTrack relies on the
join, the database has no foreign key
Labels read parent to child, or name the role. Lines
join tables, not rows.
subtype symbol, with the column that
decides the subtype. X = exclusive: a row
is in one subtype at most
table
area
table from another area, see its own sheet
PK primary key  FK foreign key  AK alternate key (unique)
Bold and NN = required. Plain = can be empty (NULL)
Notes
• invoice_line points to submission by submission_no, the number on the form, not by
submission_id. It is empty on freight and supply lines.
• A submission has one report row for each time it went out. revision_no 0 is the original.
reason_code OR is also on reissues from before 7.4.
invoice
PK
invoice_id
int
NN
AK
invoice_no
varchar(10)
NN
FK
account_id
int
NN
invoice_date
date
NN
due_date
date
NN
status
char(1)
NN
invoice_line
PK, FK
invoice_id
int
NN
PK
line_no
smallint
NN
FK
package_id
int
FK NE
submission_no
varchar(10)
line_desc
varchar(80)
NN
quantity
decimal(8,2)
NN
unit_price
decimal(9,2)
NN
line_amount
decimal(11,2)
NN
report
PK
report_id
int
NN
FK, AK
submission_id
int
NN
AK
revision_no
tinyint
NN
reason_code
char(2)
NN
issued_at
datetime2(0)
NN
FK
issued_by_employee_id
int
NN
pdf_path
varchar(200)
NN
account
Clients & Fields
test_package
Testing & QC
submission
Samples
employee
Testing & QC
is billed on
releases
is made up of
is billed on
is reported in
NE is charged on
invoice_line.submission_no
= submission.submission_no
```
