# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## IT-07\_Database\_Documentation\_Standard.docx

[Open the file](inputs/IT-07_Database_Documentation_Standard.docx) · Word document, 38 KB

IT-07, revision 4. Effective 22 September 2025. Owner: Helen King, Director of Information Technology.

Applies to every database we build or maintain ourselves. Each one has two documents: a schema diagram and a data dictionary. Both are reissued together after a release that changes tables, and both carry the version number of that release.

#### 1. Files

| **Document**    | **File name**                                   | **Format**                                      |
|-----------------|-------------------------------------------------|-------------------------------------------------|
| Schema diagram  | \<Database\>\_ERD_v\<release\>.pdf              | PDF, 11 x 17 landscape. Vector, text searchable |
| Data dictionary | \<Database\>\_Data_Dictionary_v\<release\>.xlsx | Excel workbook                                  |

#### 2. Schema diagram

Physical model, crow's foot (Information Engineering) notation. The diagram shows what is in production, not what we wish were there.

##### Sheets

- Sheet 1 is the overview: every table by name, every relationship, no columns. Tables are grouped by subject area.

- Then one sheet per subject area showing all columns of its tables. A table from another area that a relationship reaches appears as a stub: name, its area, nothing else.

- Every sheet has a title block (database, release, sheet title, sheet number of total, date, drawn by) and a notation legend.

- Smallest text is 7 point. People print these and pin them up.

##### Tables and columns

- Table and column names exactly as in the database.

- Primary key columns first, above a rule. Mark columns PK, FK and AK (alternate key, any unique constraint or unique index). Number the AKs if a table has more than one.

- Give the data type with length, and show which columns are required.

##### Relationships

- Solid line for an identifying relationship (foreign key is part of the child's primary key), dashed for non-identifying.

- Parent end: one and only one when the foreign key is required, zero or one when it is nullable.

- Child end: many or one according to the keys. The minimum is zero unless the database or the application guarantees a row, in which case it is one.

- Label each relationship on the area sheets with a verb phrase or, where two tables are related more than once or a table is related to itself, the role.

- Supertype and subtypes use the IE subtype symbol, with the discriminator column named and an X in the symbol when the subtypes are exclusive.

- A relationship the application relies on but the database does not enforce is drawn like any other and tagged NE (not enforced).

##### Left off

Backup copies, one-time work tables and load staging tables are not drawn. They are listed in the dictionary so that nobody wonders what they are.

#### 3. Data dictionary

| **Sheet**     | **One row per**                             | **Columns**                                                                                                                          |
|---------------|---------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------|
| Tables        | Table, including those left off the diagram | Subject area, Table, Description, Primary key, Rows (approx.)                                                                        |
| Columns       | Column of every table on the diagram        | Table, \#, Column, Data type, Null, Key, Default, Description                                                                        |
| Relationships | Relationship on the diagram                 | Parent table, Parent column(s), Child table, Child column(s), Parent end, Child end, Identifying, Enforced, Constraint name, Meaning |
| Codes         | Code value of every coded column            | Table, Column, Code, Meaning                                                                                                         |
| Revisions     | Issue of the document                       | Document version, Date, By, Change                                                                                                   |

- Subject area for tables left off the diagram is "Not modeled".

- Columns are listed in database order.

- Descriptions say what the value means to the lab, with units where there are any. Repeating the column name is not a description.

- Keep earlier lines on the Revisions sheet and add to them.

Revision 4 added the Relationships sheet and the NE tag.

## LabTrack\_Data\_Dictionary\_v6.2.xlsx

[Open the file](inputs/LabTrack_Data_Dictionary_v6.2.xlsx) · Excel workbook, 18 KB

**Sheet: Tables**

| Subject area | Table | Description | Primary key | Rows (approx.) |
|---|---|---|---|---|
| Clients &amp; Fields | account | Every customer of the lab: ag retailers, growers, consultants | account\_id | 5906 |
| Clients &amp; Fields | account\_contact | People at an account. One row per person per account | contact\_id | 8740 |
| Clients &amp; Fields | county | Counties in ND, MN, SD and MT, for field locations and the fall summary maps | county\_fips | 262 |
| Clients &amp; Fields | field | A piece of ground sampled for a grower | field\_id | 97318 |
| Samples | sample | One bag, bottle or tissue sample with its own lab number | sample\_id | 1471208 |
| Samples | sample\_package | Packages ordered on a sample | sample\_id, package\_id | 1702866 |
| Samples | submission | One box or drop-off of samples received with one form | submission\_id | 96530 |
| Testing &amp; QC | analyte | What is measured | analyte\_id | 35 |
| Testing &amp; QC | batch | One run of one method on a tray of samples plus QC | batch\_id | 109874 |
| Testing &amp; QC | employee | Lab and office staff, past and present, incl. seasonal | employee\_id | 161 |
| Testing &amp; QC | instrument | Bench instruments that produce readings | instrument\_id | 24 |
| Testing &amp; QC | method | A lab procedure for one analyte. Several methods may exist for the same analyte | method\_id | 49 |
| Testing &amp; QC | package\_method | Methods that make up each package | package\_id, method\_id | 211 |
| Testing &amp; QC | qc\_result | Quality control readings run inside a batch | qc\_result\_id | 548203 |
| Testing &amp; QC | result | One measured value for a sample by a method | result\_id | 15906411 |
| Testing &amp; QC | test\_package | A set of tests sold under one code | package\_id | 27 |
| Agronomy | crop | Crops we make recommendations for or test tissue from | crop\_id | 38 |
| Agronomy | sufficiency\_range | Soil test levels used to rate a result Very Low to Very High by crop | crop\_id, analyte\_id, rating\_code | 940 |
| Reporting &amp; Billing | invoice | Invoice header | invoice\_id | 48277 |
| Reporting &amp; Billing | invoice\_line | Invoice detail | invoice\_id, line\_no | 203946 |
| Reporting &amp; Billing | price\_code | List prices by price code | price\_code\_id | 14 |
| Reporting &amp; Billing | report | Reports issued to customers | report\_id | 98112 |

**Sheet: Columns**

| Table | # | Column | Data type | Null | Key | Default | Description |
|---|---|---|---|---|---|---|---|
| account | 1 | account\_id | int | N | PK | identity | Internal id, system assigned |
| account | 2 | account\_no | varchar(8) | N | AK |   | Account number printed on reports and invoices, e.g. D0412. Never reused |
| account | 3 | account\_name | varchar(40) | N |   |   | Business or farm name |
| account | 4 | account\_type | char(1) | N |   |   | Kind of customer, see Codes |
| account | 5 | address\_1 | varchar(60) | Y |   |   | Mailing address |
| account | 6 | city | varchar(40) | Y |   |   | Mailing city |
| account | 7 | state\_code | char(2) | Y |   |   | State or province, postal abbreviation |
| account | 8 | postal\_code | varchar(10) | Y |   |   | ZIP or Canadian postal code |
| account | 9 | phone | varchar(20) | Y |   |   | Main phone, as typed |
| account | 10 | fax\_no | varchar(20) | Y |   |   | Fax number for reports |
| account | 11 | credit\_hold | bit | N |   | 0 | 1 = no new submissions released until A/R clears the account |
| account | 12 | is\_active | bit | N |   | 1 | 0 = closed, kept for history |
| account | 13 | created\_at | datetime2(0) | N |   | sysdatetime() | When the account was set up |
| account\_contact | 1 | contact\_id | int | N | PK | identity | Internal id |
| account\_contact | 2 | account\_id | int | N | FK |   | Account this person belongs to |
| account\_contact | 3 | first\_name | varchar(40) | N |   |   | Given name |
| account\_contact | 4 | last\_name | varchar(40) | N |   |   | Family name |
| account\_contact | 5 | email | varchar(120) | Y |   |   | Where report PDFs are sent. Blank = mail paper copy |
| account\_contact | 6 | phone | varchar(20) | Y |   |   | Direct or cell number |
| account\_contact | 7 | is\_active | bit | N |   | 1 | 0 = has left or asked to be removed |
| county | 1 | county\_fips | char(5) | N | PK |   | Five-digit FIPS code, state + county |
| county | 2 | county\_name | varchar(40) | N |   |   | County name without the word County |
| county | 3 | state\_code | char(2) | N |   |   | State postal abbreviation |
| field | 1 | field\_id | int | N | PK | identity | Internal id |
| field | 2 | grower\_account\_id | int | N | FK |   | Grower who farms the field |
| field | 3 | field\_name | varchar(60) | N |   |   | Grower's own name for it, e.g. Home NW |
| field | 4 | county\_fips | char(5) | Y | FK |   | County the field is in. Blank for Canadian fields |
| field | 5 | legal\_desc | varchar(60) | Y |   |   | Quarter-section-township-range, e.g. NW 14-139-49 |
| field | 6 | acres | decimal(7,1) | Y |   |   | Farmed acres |
| field | 7 | is\_active | bit | N |   | 1 | 0 = no longer farmed by this grower |
| sample | 1 | sample\_id | int | N | PK | identity | Internal id |
| sample | 2 | submission\_id | int | N | FK |   | Submission it came in with |
| sample | 3 | lab\_year | smallint | N | AK |   | Calendar year of the lab number |
| sample | 4 | lab\_no | int | N | AK |   | Lab number on the sample bag label. Starts over at 1 each January |
| sample | 5 | sample\_type | char(1) | N |   |   | What was sent in, see Codes |
| sample | 6 | field\_id | int | Y | FK |   | Field it was taken from, when known |
| sample | 7 | client\_sample\_ref | varchar(12) | Y |   |   | Customer's own label for the sample |
| sample | 8 | depth\_top\_in | decimal(4,1) | Y |   | 0 | Soil only. Top of the sampled depth, inches |
| sample | 9 | depth\_bottom\_in | decimal(4,1) | Y |   |   | Soil only. Bottom of the sampled depth, inches |
| sample | 10 | previous\_crop\_id | int | Y | FK |   | Soil only. Crop on the field the season before sampling |
| sample | 11 | grid\_zone | varchar(12) | Y |   |   | Soil only. Grid cell or management zone label |
| sample | 12 | next\_crop\_id | int | Y | FK |   | Soil only. Crop to be grown next |
| sample | 13 | yield\_goal | decimal(7,1) | Y |   |   | Soil only. Yield goal for the next crop, in the crop's yield unit |
| sample | 14 | crop\_id | int | Y | FK |   | Tissue only. Crop the plant material is from |
| sample | 15 | growth\_stage | varchar(12) | Y |   |   | Tissue only. Growth stage when taken, e.g. V6, Feekes 5 |
| sample | 16 | plant\_part | varchar(30) | Y |   |   | Tissue only. Part of the plant sent, e.g. flag leaf, petiole |
| sample | 17 | collected\_on | date | Y |   |   | Date taken in the field, from the form |
| sample | 18 | status | char(1) | N |   | 'L' | Where the sample is, see Codes |
| sample\_package | 1 | sample\_id | int | N | PK, FK |   | Sample |
| sample\_package | 2 | package\_id | int | N | PK, FK |   | Package ordered |
| sample\_package | 3 | ordered\_at | datetime2(0) | N |   | sysdatetime() | When it was added to the order |
| sample\_package | 4 | is\_add\_on | bit | N |   | 0 | 1 = added after the first report went out |
| submission | 1 | submission\_id | int | N | PK | identity | Internal id |
| submission | 2 | submission\_no | varchar(10) | N | AK |   | Number on the submission form, YY-nnnnnn |
| submission | 3 | submitter\_account\_id | int | N | FK |   | Account that sent the samples in, normally the retailer or consultant |
| submission | 4 | grower\_account\_id | int | Y | FK |   | Grower the samples belong to. Blank if the submitter did not say |
| submission | 5 | contact\_id | int | Y | FK |   | Person to call with questions about this submission |
| submission | 6 | received\_at | datetime2(0) | N |   | sysdatetime() | When the box was opened and logged |
| submission | 7 | received\_by\_employee\_id | int | N | FK |   | Who logged it |

… (96 more rows in the original file)

**Sheet: Codes**

| Table | Column | Code | Meaning |
|---|---|---|---|
| account | account\_type | D | Dealer (ag retailer or co-op) |
| account | account\_type | G | Grower |
| account | account\_type | C | Crop consultant |
| employee | role\_code | ANL | Analyst |
| employee | role\_code | TEC | Lab technician |
| employee | role\_code | RCV | Receiving |
| employee | role\_code | AGR | Agronomist |
| employee | role\_code | ADM | Office and billing |
| employee | role\_code | SYS | IT |
| submission | courier\_code | UPS | UPS |
| submission | courier\_code | FDX | FedEx |
| submission | courier\_code | SPD | Regional parcel carrier |
| submission | courier\_code | RTE | Our own pickup route |
| submission | courier\_code | WLK | Walk-in |
| submission | courier\_code | USP | US Mail |
| submission | status | O | Open, being logged |
| submission | status | T | In testing |
| submission | status | R | Ready to report |
| submission | status | C | Complete, report sent |
| sample | sample\_type | S | Soil |
| sample | sample\_type | P | Plant tissue |
| sample | sample\_type | W | Water |
| sample | status | L | Logged in |
| sample | status | T | In testing |
| sample | status | C | All tests complete, not yet reported |
| sample | status | R | Reported |
| test\_package | sample\_type | S, P, W | Same as sample.sample\_type |
| batch | status | O | Open |
| batch | status | C | Closed |
| batch | status | V | Void, all samples rerun |
| result | status | P | Preliminary |
| result | status | F | Final |
| result | status | J | Rejected |
| result | qualifier | &lt; | Below detection limit, value holds the limit |
| result | qualifier | &gt; | Above top standard, value holds the top standard |
| result | qualifier | E | Estimated, small sample |
| qc\_result | qc\_type | B | Blank |
| qc\_result | qc\_type | D | Duplicate |
| qc\_result | qc\_type | S | Spike |
| qc\_result | qc\_type | C | In-house check soil or tissue |
| sufficiency\_range | rating\_code | VL | Very low |
| sufficiency\_range | rating\_code | L | Low |
| sufficiency\_range | rating\_code | M | Medium |
| sufficiency\_range | rating\_code | H | High |
| sufficiency\_range | rating\_code | VH | Very high |
| invoice | status | O | Open |
| invoice | status | P | Paid |
| invoice | status | V | Void |
| invoice | status | W | Written off |

**Sheet: Revisions**

| Document version | Date | By | Change |
|---|---|---|---|
| 5.8 | 2019-11-18 | H. Evans | First issue |
| 6.0 | 2021-01-25 | H. Evans | Invoicing tables added |
| 6.2 | 2022-03-14 | H. Evans | qualifier on result, is\_seasonal on employee, role codes |

## LabTrack\_Release\_Notes\_6.3-7.4.docx

[Open the file](inputs/LabTrack_Release_Notes_6.3-7.4.docx) · Word document, 39 KB

Kept by Liam Smith, Software Development. Newest first. Screen fixes are in the ticket system; this covers what changed and why, with the database changes for each release.

#### 7.4 Sunday, 6 December 2026

Split samples, repeat runs and report revisions. Asked for by Quality after the September audit.

- New sample.parent_sample_id. When the lab splits a bag to check itself, the split gets its own lab number and points back to the original sample. Empty on ordinary samples.

- New result.run_no. First run is 1, reruns count up, so a rerun no longer overwrites the first value. The unique constraint is now sample, method and run.

- result.units dropped. The unit is method.reporting_unit, as it always should have been. result.result_value widened to decimal(12,4) at the same time because manure solids were rounding.

- New report.revision_no and report.reason_code. Original report is revision 0, and each reissue counts up from there. Reasons: OR original, CR client asked for a change, LC lab correction, AD tests added. Reissues from before this release were numbered in date order and all carry OR, since nobody recorded why.

#### 7.3 Monday, 12 January 2026

New-year pricing and certified reference materials.

- New table reference_material, part of testing and QC: the certified soils, tissues and solutions we buy to check accuracy. One row per lot (lot_no is unique), with material_name as on the certificate, supplier_name, received_on, and expires_on from the certificate (empty when the maker gives none).

- New qc_result.ref_material_id and QC type R, certified reference material. The column is filled for type R and empty for the other types.

- Price letters are gone. Table price_code and test_package.price_code_id dropped. The price in dollars per sample is now test_package.list_price.

- New account.discount_pct, percent off list for that account, 0 to 100. Applied when the invoice is made.

- New invoice_line.submission_no so customers can see which box a charge belongs to. Holds the number on the form, not the id, because the invoice export carries it to accounting. Empty on freight and supply lines.

#### 7.2 Monday, 10 March 2025

Customer portal.

- New table portal_user, with the client tables. A contact can have one portal login and most have none. login_email is what they sign in with and can differ from the contact's email. status is I invited, A active or L locked after failed sign-ins. mfa_enabled is 1 once they have set up two-step sign-in. last_login_at is empty until they first sign in. Passwords are held by the sign-in service, not here.

- New account_contact.is_report_recipient: 1 if this person gets a copy of each report for the account.

- New account type R, research (universities, extension, seed company trials).

#### 7.1 Monday, 5 August 2024

Manure testing.

- New sample type M and table manure_sample, the third sample detail table. source_code is the kind of operation it came from: DAI dairy, BEF beef, SWN swine, PLT poultry, OTH other. is_liquid is 1 for liquid or slurry, 0 for solid, and decides whether application rates on the report print per 1,000 gal or per ton. application_method is how the customer means to spread it, as written on the form, for example broadcast or injected.

- sample.client_sample_ref widened to varchar(30). Dealers were losing the end of their grid labels.

- New sample status X, cancelled before testing.

#### 7.0 Monday, 15 January 2024

Recommendations move into LabTrack. They had been a spreadsheet kept by the agronomists.

- The sample table was split. Columns common to everything stay in sample. Soil columns (depth_top_in, depth_bottom_in, previous_crop_id, grid_zone) moved to a new table soil_sample and tissue columns (crop_id, growth_stage, plant_part) to plant_sample. Each has at most one row per sample and uses the same sample_id. sample.sample_type says which detail table applies. A sample is never in more than one, and water samples have no detail table because there is nothing extra to record.

- New table sample_crop_plan, with the agronomy tables. The grower can name up to three crops he is thinking of planting on that soil sample's ground; plan_seq is 1 to 3 in the order on the form. yield_goal is in the crop's yield unit per acre. This replaces sample.next_crop_id and sample.yield_goal, which are dropped.

- New table recommendation, also agronomy. One row per crop plan line and nutrient. rate_lb_ac is pounds of nutrient to apply per acre (for phosphorus and potassium that is P2O5 and K2O, for lime it is pounds of product). basis_code is the approach used: S sufficiency, M build and maintain, R crop removal. approved_by_badge is the badge number of the agronomist who signed off, empty until then. created_at is when the rate was calculated.

#### 6.4 Monday, 13 February 2023

Instrument loader rewrite.

- The loader now writes readings to instr_load_stage, then posts them to result. The stage table is emptied every night.

- Foreign key from result to batch dropped. It was locking batch during loads.

- New batch.run_finished_at, time of the last reading. Empty while the batch is running.

- submission.courier_code renamed carrier_code. Same codes.

#### 6.3 Monday, 22 August 2022

Dealer groups and field mapping.

- New account.parent_account_id. Branch locations of a dealer group point to the head office account. Empty for head offices and for everyone who is not part of a group.

- account.account_name widened to varchar(80). account.fax_no dropped.

- New field.latitude and field.longitude, center of the field in decimal degrees (WGS 84). Empty when the field has not been mapped.

## RE\_LabTrack\_docs\_what\_wont\_show\_in\_the\_script.eml

[Open the file](inputs/RE_LabTrack_docs_what_wont_show_in_the_script.eml) · email, 2 KB

```
From: Liam Smith <lsmith@sheyenneaglabs.com>
To: Helen King <hking@sheyenneaglabs.com>
Date: Thu, 10 Dec 2026 15:42:08 -0600
Subject: RE: LabTrack docs - what won't show in the script

Helen,

Schema script, row counts and code counts are from production Monday morning, the day after 7.4 went in. Nothing has changed since. This is what you can't see from the script.

Joins the application depends on that have no foreign key. There are three:
- result.batch_id to batch.batch_id. Key dropped in 6.4. Empty for hand-keyed results.
- invoice_line.submission_no to submission.submission_no. Text to text, on the form number.
- recommendation.approved_by_badge to employee.badge_no. The recommendation engine only knows the badge.

Rows the application always makes together:
- It won't save a submission without at least one sample.
- It won't save an invoice without at least one line.
Nothing else is guaranteed. A sample can sit for a day with no package on it, and a batch can be opened before any results or QC are posted. Soil, tissue and manure samples do get their detail row in the same save as the sample.

Tables that aren't part of the application proper:
- result_bak_20251103: copy of rejected and changed results I took before a cleanup last November. Goes away after year-end close.
- tmp_county_2023: FIPS list somebody loaded to fix the county names. Dead.
- instr_load_stage: instrument loader landing table, emptied nightly. Live, but nobody should report from it.

Codes: there are 14 samples from 2018 with status H. That was "on hold", from before we had credit hold on the account. The program no longer sets it but the rows are staying.

Liam

-----Original Message-----
From: Helen King <hking@sheyenneaglabs.com>
Sent: Thursday, December 10, 2026 10:17 AM
To: Liam Smith <lsmith@sheyenneaglabs.com>
Subject: LabTrack docs - what won't show in the script

Liam,

Getting the LabTrack diagram and dictionary redone for 7.4. Send me a fresh script and counts, plus anything a person reading the script would miss: joins with no key, rules the program enforces, junk tables, odd codes.

Helen
```

## labtrack\_code\_values\_20261207.csv

[Open the file](inputs/labtrack_code_values_20261207.csv) · CSV table, 2 KB

| table\_name | column\_name | code\_value | row\_count |
|---|---|---|---|
| account | account\_type | D | 391 |
| account | account\_type | G | 6217 |
| account | account\_type | C | 208 |
| account | account\_type | R | 26 |
| employee | role\_code | ANL | 41 |
| employee | role\_code | TEC | 118 |
| employee | role\_code | RCV | 22 |
| employee | role\_code | AGR | 9 |
| employee | role\_code | ADM | 16 |
| employee | role\_code | SYS | 6 |
| submission | carrier\_code | UPS | 61204 |
| submission | carrier\_code | FDX | 18377 |
| submission | carrier\_code | SPD | 44910 |
| submission | carrier\_code | RTE | 39865 |
| submission | carrier\_code | WLK | 15622 |
| submission | carrier\_code | USP | 7474 |
| submission | status | O | 412 |
| submission | status | T | 905 |
| submission | status | R | 187 |
| submission | status | C | 185948 |
| sample | sample\_type | S | 2688940 |
| sample | sample\_type | P | 164218 |
| sample | sample\_type | M | 21907 |
| sample | sample\_type | W | 39311 |
| sample | status | L | 1204 |
| sample | status | T | 8611 |
| sample | status | C | 3377 |
| sample | status | R | 2894980 |
| sample | status | X | 6190 |
| sample | status | H | 14 |
| test\_package | sample\_type | S | 17 |
| test\_package | sample\_type | P | 8 |
| test\_package | sample\_type | M | 5 |
| test\_package | sample\_type | W | 4 |
| batch | status | O | 37 |
| batch | status | C | 213330 |
| batch | status | V | 1288 |
| result | status | P | 52816 |
| result | status | F | 31277639 |
| result | status | J | 118447 |
| result | qualifier | &lt; | 902114 |
| result | qualifier | &gt; | 61530 |
| result | qualifier | E | 20877 |
| result | qualifier | NULL | 30464381 |
| qc\_result | qc\_type | B | 226480 |
| qc\_result | qc\_type | D | 441905 |
| qc\_result | qc\_type | S | 118312 |
| qc\_result | qc\_type | C | 297947 |
| qc\_result | qc\_type | R | 19226 |
| portal\_user | status | I | 402 |
| portal\_user | status | A | 1883 |
| portal\_user | status | L | 31 |
| manure\_sample | source\_code | DAI | 7214 |
| manure\_sample | source\_code | BEF | 5630 |
| manure\_sample | source\_code | SWN | 4988 |
| manure\_sample | source\_code | PLT | 3377 |
| manure\_sample | source\_code | OTH | 698 |
| sufficiency\_range | rating\_code | VL | 203 |
| sufficiency\_range | rating\_code | L | 203 |

… (14 more rows in the original file)

## labtrack\_rowcounts\_20261207.csv

[Open the file](inputs/labtrack_rowcounts_20261207.csv) · CSV table, 1 KB

| schema\_name | table\_name | row\_count |
|---|---|---|
| dbo | account | 6842 |
| dbo | account\_contact | 11027 |
| dbo | analyte | 38 |
| dbo | batch | 214655 |
| dbo | county | 262 |
| dbo | crop | 41 |
| dbo | employee | 212 |
| dbo | field | 148903 |
| dbo | instr\_load\_stage | 0 |
| dbo | instrument | 29 |
| dbo | invoice | 96118 |
| dbo | invoice\_line | 402775 |
| dbo | manure\_sample | 21907 |
| dbo | method | 57 |
| dbo | package\_method | 268 |
| dbo | plant\_sample | 164218 |
| dbo | portal\_user | 2316 |
| dbo | qc\_result | 1103870 |
| dbo | recommendation | 7855430 |
| dbo | reference\_material | 46 |
| dbo | report | 191306 |
| dbo | result | 31448902 |
| dbo | result\_bak\_20251103 | 1204551 |
| dbo | sample | 2914376 |
| dbo | sample\_crop\_plan | 3962115 |
| dbo | sample\_package | 3377204 |
| dbo | soil\_sample | 2688940 |
| dbo | submission | 187452 |
| dbo | sufficiency\_range | 1015 |
| dbo | test\_package | 34 |
| dbo | tmp\_county\_2023 | 262 |

## labtrack\_schema\_20261207.sql

[Open the file](inputs/labtrack_schema_20261207.sql) · SQL code, 42 KB

```
USE [LabTrack]
GO
/****** Object:  Table [dbo].[account]    Script Date: 12/7/2026 8:12:41 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[account](
	[account_id] [int] IDENTITY(1,1) NOT NULL,
	[account_no] [varchar](8) NOT NULL,
	[account_name] [varchar](80) NOT NULL,
	[account_type] [char](1) NOT NULL,
	[parent_account_id] [int] NULL,
	[address_1] [varchar](60) NULL,
	[city] [varchar](40) NULL,
	[state_code] [char](2) NULL,
	[postal_code] [varchar](10) NULL,
	[phone] [varchar](20) NULL,
	[discount_pct] [decimal](5, 2) NOT NULL,
	[credit_hold] [bit] NOT NULL,
	[is_active] [bit] NOT NULL,
	[created_at] [datetime2](0) NOT NULL,
 CONSTRAINT [PK_account] PRIMARY KEY CLUSTERED 
(
	[account_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY],
 CONSTRAINT [UQ_account_account_no] UNIQUE NONCLUSTERED 
(
	[account_no] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[account_contact]    Script Date: 12/7/2026 8:12:41 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[account_contact](
	[contact_id] [int] IDENTITY(1,1) NOT NULL,
	[account_id] [int] NOT NULL,
	[first_name] [varchar](40) NOT NULL,
	[last_name] [varchar](40) NOT NULL,
	[email] [varchar](120) NULL,
	[phone] [varchar](20) NULL,
	[is_report_recipient] [bit] NOT NULL,
	[is_active] [bit] NOT NULL,
 CONSTRAINT [PK_account_contact] PRIMARY KEY CLUSTERED 
(
	[contact_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[analyte]    Script Date: 12/7/2026 8:12:41 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[analyte](
	[analyte_id] [int] IDENTITY(1,1) NOT NULL,
	[analyte_code] [varchar](8) NOT NULL,
	[analyte_name] [varchar](60) NOT NULL,
	[display_order] [smallint] NOT NULL,
 CONSTRAINT [PK_analyte] PRIMARY KEY CLUSTERED 
(
	[analyte_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY],
 CONSTRAINT [UQ_analyte_analyte_code] UNIQUE NONCLUSTERED 
(
	[analyte_code] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[batch]    Script Date: 12/7/2026 8:12:41 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[batch](
	[batch_id] [int] IDENTITY(1,1) NOT NULL,
	[batch_no] [varchar](14) NOT NULL,
	[method_id] [int] NOT NULL,
	[instrument_id] [int] NULL,
	[analyst_employee_id] [int] NOT NULL,
	[run_started_at] [datetime2](0) NOT NULL,
	[run_finished_at] [datetime2](0) NULL,
	[status] [char](1) NOT NULL,
 CONSTRAINT [PK_batch] PRIMARY KEY CLUSTERED 
(
	[batch_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY],
 CONSTRAINT [UQ_batch_batch_no] UNIQUE NONCLUSTERED 
(
	[batch_no] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[county]    Script Date: 12/7/2026 8:12:42 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[county](
	[county_fips] [char](5) NOT NULL,
	[county_name] [varchar](40) NOT NULL,
	[state_code] [char](2) NOT NULL,
 CONSTRAINT [PK_county] PRIMARY KEY CLUSTERED 
(
	[county_fips] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[crop]    Script Date: 12/7/2026 8:12:42 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[crop](
	[crop_id] [int] IDENTITY(1,1) NOT NULL,
	[crop_code] [varchar](6) NOT NULL,
	[crop_name] [varchar](40) NOT NULL,
	[yield_unit] [varchar](8) NOT NULL,
	[is_active] [bit] NOT NULL,
 CONSTRAINT [PK_crop] PRIMARY KEY CLUSTERED 
(
	[crop_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY],
 CONSTRAINT [UQ_crop_crop_code] UNIQUE NONCLUSTERED 
(
	[crop_code] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[employee]    Script Date: 12/7/2026 8:12:42 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[employee](
	[employee_id] [int] IDENTITY(1,1) NOT NULL,
	[badge_no] [varchar](6) NOT NULL,
	[first_name] [varchar](40) NOT NULL,
	[last_name] [varchar](40) NOT NULL,
	[role_code] [char](3) NOT NULL,
	[is_seasonal] [bit] NOT NULL,
	[is_active] [bit] NOT NULL,
 CONSTRAINT [PK_employee] PRIMARY KEY CLUSTERED 
(
	[employee_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[field]    Script Date: 12/7/2026 8:12:42 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[field](
	[field_id] [int] IDENTITY(1,1) NOT NULL,
	[grower_account_id] [int] NOT NULL,
	[field_name] [varchar](60) NOT NULL,
	[county_fips] [char](5) NULL,
	[legal_desc] [varchar](60) NULL,
	[acres] [decimal](7, 1) NULL,
	[latitude] [decimal](9, 6) NULL,
	[longitude] [decimal](9, 6) NULL,
	[is_active] [bit] NOT NULL,
 CONSTRAINT [PK_field] PRIMARY KEY CLUSTERED 
(
	[field_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[instr_load_stage]    Script Date: 12/7/2026 8:12:43 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[instr_load_stage](
	[file_name] [varchar](120) NULL,
	[line_no] [int] NULL,
	[asset_tag] [varchar](10) NULL,
	[batch_no] [varchar](14) NULL,
	[lab_no_text] [varchar](20) NULL,
	[channel] [varchar](12) NULL,
	[raw_value] [varchar](30) NULL,
	[read_at] [datetime2](0) NULL,
	[loaded_at] [datetime2](0) NULL
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[instrument]    Script Date: 12/7/2026 8:12:43 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[instrument](
	[instrument_id] [int] IDENTITY(1,1) NOT NULL,
	[asset_tag] [varchar](10) NOT NULL,
	[instrument_name] [varchar](60) NOT NULL,
	[serial_no] [varchar](40) NULL,
	[room_no] [varchar](8) NULL,
	[in_service_on] [date] NOT NULL,
	[out_of_service_on] [date] NULL,
 CONSTRAINT [PK_instrument] PRIMARY KEY CLUSTERED 
(
	[instrument_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY],
 CONSTRAINT [UQ_instrument_asset_tag] UNIQUE NONCLUSTERED 
(
	[asset_tag] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[invoice]    Script Date: 12/7/2026 8:12:43 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[invoice](
	[invoice_id] [int] IDENTITY(1,1) NOT NULL,
	[invoice_no] [varchar](10) NOT NULL,
	[account_id] [int] NOT NULL,
	[invoice_date] [date] NOT NULL,
	[due_date] [date] NOT NULL,
	[status] [char](1) NOT NULL,
 CONSTRAINT [PK_invoice] PRIMARY KEY CLUSTERED 
(
	[invoice_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY],
 CONSTRAINT [UQ_invoice_invoice_no] UNIQUE NONCLUSTERED 
(
	[invoice_no] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[invoice_line]    Script Date: 12/7/2026 8:12:43 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[invoice_line](
	[invoice_id] [int] NOT NULL,
	[line_no] [smallint] NOT NULL,
	[package_id] [int] NULL,
	[submission_no] [varchar](10) NULL,
	[line_desc] [varchar](80) NOT NULL,
	[quantity] [decimal](8, 2) NOT NULL,
	[unit_price] [decimal](9, 2) NOT NULL,
	[line_amount]  AS (CONVERT([decimal](11, 2),[quantity]*[unit_price])) PERSISTED NOT NULL,
 CONSTRAINT [PK_invoice_line] PRIMARY KEY CLUSTERED 
(
	[invoice_id] ASC,
	[line_no] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[manure_sample]    Script Date: 12/7/2026 8:12:44 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[manure_sample](
	[sample_id] [int] NOT NULL,
	[source_code] [char](3) NOT NULL,
	[is_liquid] [bit] NOT NULL,
	[application_method] [varchar](30) NULL,
 CONSTRAINT [PK_manure_sample] PRIMARY KEY CLUSTERED 
(
	[sample_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[method]    Script Date: 12/7/2026 8:12:44 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[method](
	[method_id] [int] IDENTITY(1,1) NOT NULL,
	[method_code] [varchar](12) NOT NULL,
	[method_name] [varchar](80) NOT NULL,
	[analyte_id] [int] NOT NULL,
	[reporting_unit] [varchar](12) NOT NULL,
	[detection_limit] [decimal](9, 4) NULL,
	[reference_text] [varchar](120) NULL,
	[effective_from] [date] NOT NULL,
	[retired_on] [date] NULL,
 CONSTRAINT [PK_method] PRIMARY KEY CLUSTERED 
(
	[method_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY],
 CONSTRAINT [UQ_method_method_code] UNIQUE NONCLUSTERED 
(
	[method_code] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[package_method]    Script Date: 12/7/2026 8:12:44 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[package_method](
	[package_id] [int] NOT NULL,
	[method_id] [int] NOT NULL,
	[run_seq] [smallint] NOT NULL,
 CONSTRAINT [PK_package_method] PRIMARY KEY CLUSTERED 
(
	[package_id] ASC,
	[method_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[plant_sample]    Script Date: 12/7/2026 8:12:44 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[plant_sample](
	[sample_id] [int] NOT NULL,
	[crop_id] [int] NOT NULL,
	[growth_stage] [varchar](12) NULL,
	[plant_part] [varchar](30) NULL,
 CONSTRAINT [PK_plant_sample] PRIMARY KEY CLUSTERED 
(
	[sample_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[portal_user]    Script Date: 12/7/2026 8:12:45 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[portal_user](
	[portal_user_id] [int] IDENTITY(1,1) NOT NULL,
	[contact_id] [int] NOT NULL,
	[login_email] [varchar](120) NOT NULL,
	[status] [char](1) NOT NULL,
	[mfa_enabled] [bit] NOT NULL,
	[last_login_at] [datetime2](0) NULL,
 CONSTRAINT [PK_portal_user] PRIMARY KEY CLUSTERED 
(
	[portal_user_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY],
 CONSTRAINT [UQ_portal_user_contact_id] UNIQUE NONCLUSTERED 
(
	[contact_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY],
 CONSTRAINT [UQ_portal_user_login_email] UNIQUE NONCLUSTERED 
(
	[login_email] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[qc_result]    Script Date: 12/7/2026 8:12:45 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[qc_result](
	[qc_result_id] [int] IDENTITY(1,1) NOT NULL,
	[batch_id] [int] NOT NULL,
	[qc_type] [char](1) NOT NULL,
	[ref_material_id] [int] NULL,
	[tray_position] [smallint] NOT NULL,
	[expected_value] [decimal](12, 4) NULL,
	[measured_value] [decimal](12, 4) NOT NULL,
	[passed] [bit] NOT NULL,
 CONSTRAINT [PK_qc_result] PRIMARY KEY CLUSTERED 
(
	[qc_result_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[recommendation]    Script Date: 12/7/2026 8:12:45 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[recommendation](
	[recommendation_id] [int] IDENTITY(1,1) NOT NULL,
	[sample_id] [int] NOT NULL,
	[plan_seq] [tinyint] NOT NULL,
	[analyte_id] [int] NOT NULL,
	[rate_lb_ac] [decimal](7, 1) NOT NULL,
	[basis_code] [char](1) NOT NULL,
	[approved_by_badge] [varchar](6) NULL,
	[created_at] [datetime2](0) NOT NULL,
 CONSTRAINT [PK_recommendation] PRIMARY KEY CLUSTERED 
(
	[recommendation_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY],
 CONSTRAINT [UQ_recommendation] UNIQUE NONCLUSTERED 
(
	[sample_id] ASC,
	[plan_seq] ASC,
	[analyte_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[reference_material]    Script Date: 12/7/2026 8:12:45 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[reference_material](
	[ref_material_id] [int] IDENTITY(1,1) NOT NULL,
	[lot_no] [varchar](20) NOT NULL,
	[material_name] [varchar](80) NOT NULL,
	[supplier_name] [varchar](60) NOT NULL,
	[received_on] [date] NOT NULL,
	[expires_on] [date] NULL,
 CONSTRAINT [PK_reference_material] PRIMARY KEY CLUSTERED 
(
	[ref_material_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY],
 CONSTRAINT [UQ_reference_material_lot_no] UNIQUE NONCLUSTERED 
(
	[lot_no] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[report]    Script Date: 12/7/2026 8:12:46 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[report](
	[report_id] [int] IDENTITY(1,1) NOT NULL,
	[submission_id] [int] NOT NULL,
	[revision_no] [tinyint] NOT NULL,
	[reason_code] [char](2) NOT NULL,
	[issued_at] [datetime2](0) NOT NULL,
	[issued_by_employee_id] [int] NOT NULL,
	[pdf_path] [varchar](200) NOT NULL,
 CONSTRAINT [PK_report] PRIMARY KEY CLUSTERED 
(
	[report_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY],
 CONSTRAINT [UQ_report] UNIQUE NONCLUSTERED 
(
	[submission_id] ASC,
	[revision_no] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[result]    Script Date: 12/7/2026 8:12:46 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[result](
	[result_id] [bigint] IDENTITY(1,1) NOT NULL,
	[sample_id] [int] NOT NULL,
	[method_id] [int] NOT NULL,
	[run_no] [tinyint] NOT NULL,
	[batch_id] [int] NULL,
	[result_value] [decimal](12, 4) NULL,
	[qualifier] [char](1) NULL,
	[status] [char](1) NOT NULL,
	[reviewed_by_employee_id] [int] NULL,
	[reviewed_at] [datetime2](0) NULL,
 CONSTRAINT [PK_result] PRIMARY KEY CLUSTERED 
(
	[result_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY],
 CONSTRAINT [UQ_result] UNIQUE NONCLUSTERED 
(
	[sample_id] ASC,
	[method_id] ASC,
	[run_no] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[result_bak_20251103]    Script Date: 12/7/2026 8:12:46 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[result_bak_20251103](
	[result_id] [bigint] NOT NULL,
	[sample_id] [int] NOT NULL,
	[method_id] [int] NOT NULL,
	[batch_id] [int] NULL,
	[result_value] [decimal](9, 3) NULL,
	[units] [varchar](12) NULL,
	[qualifier] [char](1) NULL,
	[status] [char](1) NOT NULL,
	[reviewed_by_employee_id] [int] NULL,
	[reviewed_at] [datetime2](0) NULL
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[sample]    Script Date: 12/7/2026 8:12:46 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[sample](
	[sample_id] [int] IDENTITY(1,1) NOT NULL,
	[submission_id] [int] NOT NULL,
	[lab_year] [smallint] NOT NULL,
	[lab_no] [int] NOT NULL,
	[sample_type] [char](1) NOT NULL,
	[field_id] [int] NULL,
	[client_sample_ref] [varchar](30) NULL,
	[parent_sample_id] [int] NULL,
	[collected_on] [date] NULL,
	[status] [char](1) NOT NULL,
 CONSTRAINT [PK_sample] PRIMARY KEY CLUSTERED 
(
	[sample_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY],
 CONSTRAINT [UQ_sample] UNIQUE NONCLUSTERED 
(
	[lab_year] ASC,
	[lab_no] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[sample_crop_plan]    Script Date: 12/7/2026 8:12:47 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[sample_crop_plan](
	[sample_id] [int] NOT NULL,
	[plan_seq] [tinyint] NOT NULL,
	[crop_id] [int] NOT NULL,
	[yield_goal] [decimal](7, 1) NULL,
 CONSTRAINT [PK_sample_crop_plan] PRIMARY KEY CLUSTERED 
(
	[sample_id] ASC,
	[plan_seq] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[sample_package]    Script Date: 12/7/2026 8:12:47 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[sample_package](
	[sample_id] [int] NOT NULL,
	[package_id] [int] NOT NULL,
	[ordered_at] [datetime2](0) NOT NULL,
	[is_add_on] [bit] NOT NULL,
 CONSTRAINT [PK_sample_package] PRIMARY KEY CLUSTERED 
(
	[sample_id] ASC,
	[package_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[soil_sample]    Script Date: 12/7/2026 8:12:47 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[soil_sample](
	[sample_id] [int] NOT NULL,
	[depth_top_in] [decimal](4, 1) NOT NULL,
	[depth_bottom_in] [decimal](4, 1) NOT NULL,
	[previous_crop_id] [int] NULL,
	[grid_zone] [varchar](12) NULL,
 CONSTRAINT [PK_soil_sample] PRIMARY KEY CLUSTERED 
(
	[sample_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[submission]    Script Date: 12/7/2026 8:12:47 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[submission](
	[submission_id] [int] IDENTITY(1,1) NOT NULL,
	[submission_no] [varchar](10) NOT NULL,
	[submitter_account_id] [int] NOT NULL,
	[grower_account_id] [int] NULL,
	[contact_id] [int] NULL,
	[received_at] [datetime2](0) NOT NULL,
	[received_by_employee_id] [int] NOT NULL,
	[carrier_code] [char](3) NOT NULL,
	[po_no] [varchar](20) NULL,
	[is_rush] [bit] NOT NULL,
	[status] [char](1) NOT NULL,
 CONSTRAINT [PK_submission] PRIMARY KEY CLUSTERED 
(
	[submission_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY],
 CONSTRAINT [UQ_submission_submission_no] UNIQUE NONCLUSTERED 
(
	[submission_no] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[sufficiency_range]    Script Date: 12/7/2026 8:12:48 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[sufficiency_range](
	[crop_id] [int] NOT NULL,
	[analyte_id] [int] NOT NULL,
	[rating_code] [char](2) NOT NULL,
	[low_value] [decimal](9, 3) NOT NULL,
	[high_value] [decimal](9, 3) NULL,
 CONSTRAINT [PK_sufficiency_range] PRIMARY KEY CLUSTERED 
(
	[crop_id] ASC,
	[analyte_id] ASC,
	[rating_code] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[test_package]    Script Date: 12/7/2026 8:12:48 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[test_package](
	[package_id] [int] IDENTITY(1,1) NOT NULL,
	[package_code] [varchar](8) NOT NULL,
	[package_name] [varchar](60) NOT NULL,
	[sample_type] [char](1) NOT NULL,
	[list_price] [decimal](9, 2) NOT NULL,
	[is_active] [bit] NOT NULL,
 CONSTRAINT [PK_test_package] PRIMARY KEY CLUSTERED 
(
	[package_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY],
 CONSTRAINT [UQ_test_package_package_code] UNIQUE NONCLUSTERED 
(
	[package_code] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, IGNORE_DUP_KEY = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
) ON [PRIMARY]
GO
/****** Object:  Table [dbo].[tmp_county_2023]    Script Date: 12/7/2026 8:12:48 AM ******/
SET ANSI_NULLS ON
GO
SET QUOTED_IDENTIFIER ON
GO
CREATE TABLE [dbo].[tmp_county_2023](
	[fips] [varchar](255) NULL,
	[county] [varchar](255) NULL,
	[st] [varchar](255) NULL
) ON [PRIMARY]
GO
SET ANSI_PADDING ON
GO
/****** Object:  Index [UX_employee_badge_no]    Script Date: 12/7/2026 8:12:48 AM ******/
CREATE UNIQUE NONCLUSTERED INDEX [UX_employee_badge_no] ON [dbo].[employee]
(
	[badge_no] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, SORT_IN_TEMPDB = OFF, DROP_EXISTING = OFF, ONLINE = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
GO
/****** Object:  Index [IX_field_grower]    Script Date: 12/7/2026 8:12:49 AM ******/
CREATE NONCLUSTERED INDEX [IX_field_grower] ON [dbo].[field]
(
	[grower_account_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, SORT_IN_TEMPDB = OFF, DROP_EXISTING = OFF, ONLINE = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
GO
/****** Object:  Index [IX_result_batch]    Script Date: 12/7/2026 8:12:49 AM ******/
CREATE NONCLUSTERED INDEX [IX_result_batch] ON [dbo].[result]
(
	[batch_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, SORT_IN_TEMPDB = OFF, DROP_EXISTING = OFF, ONLINE = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
GO
/****** Object:  Index [IX_sample_submission]    Script Date: 12/7/2026 8:12:49 AM ******/
CREATE NONCLUSTERED INDEX [IX_sample_submission] ON [dbo].[sample]
(
	[submission_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, SORT_IN_TEMPDB = OFF, DROP_EXISTING = OFF, ONLINE = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
GO
/****** Object:  Index [IX_sample_field]    Script Date: 12/7/2026 8:12:49 AM ******/
CREATE NONCLUSTERED INDEX [IX_sample_field] ON [dbo].[sample]
(
	[field_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, SORT_IN_TEMPDB = OFF, DROP_EXISTING = OFF, ONLINE = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
GO
/****** Object:  Index [IX_submission_submitter]    Script Date: 12/7/2026 8:12:50 AM ******/
CREATE NONCLUSTERED INDEX [IX_submission_submitter] ON [dbo].[submission]
(
	[submitter_account_id] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, SORT_IN_TEMPDB = OFF, DROP_EXISTING = OFF, ONLINE = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
GO
/****** Object:  Index [IX_submission_received]    Script Date: 12/7/2026 8:12:50 AM ******/
CREATE NONCLUSTERED INDEX [IX_submission_received] ON [dbo].[submission]
(
	[received_at] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, SORT_IN_TEMPDB = OFF, DROP_EXISTING = OFF, ONLINE = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
GO
/****** Object:  Index [IX_invoice_line_submission_no]    Script Date: 12/7/2026 8:12:50 AM ******/
CREATE NONCLUSTERED INDEX [IX_invoice_line_submission_no] ON [dbo].[invoice_line]
(
	[submission_no] ASC
)WITH (PAD_INDEX = OFF, STATISTICS_NORECOMPUTE = OFF, SORT_IN_TEMPDB = OFF, DROP_EXISTING = OFF, ONLINE = OFF, ALLOW_ROW_LOCKS = ON, ALLOW_PAGE_LOCKS = ON) ON [PRIMARY]
GO
ALTER TABLE [dbo].[account] ADD  CONSTRAINT [DF_account_discount_pct]  DEFAULT ((0)) FOR [discount_pct]
GO
ALTER TABLE [dbo].[account] ADD  CONSTRAINT [DF_account_credit_hold]  DEFAULT ((0)) FOR [credit_hold]
GO
ALTER TABLE [dbo].[account] ADD  CONSTRAINT [DF_account_is_active]  DEFAULT ((1)) FOR [is_active]
GO
ALTER TABLE [dbo].[account] ADD  CONSTRAINT [DF_account_created_at]  DEFAULT (sysdatetime()) FOR [created_at]
GO
ALTER TABLE [dbo].[account_contact] ADD  CONSTRAINT [DF_account_contact_is_report_recipient]  DEFAULT ((1)) FOR [is_report_recipient]
GO
ALTER TABLE [dbo].[account_contact] ADD  CONSTRAINT [DF_account_contact_is_active]  DEFAULT ((1)) FOR [is_active]
GO
ALTER TABLE [dbo].[analyte] ADD  CONSTRAINT [DF_analyte_display_order]  DEFAULT ((100)) FOR [display_order]
GO
ALTER TABLE [dbo].[batch] ADD  CONSTRAINT [DF_batch_status]  DEFAULT ('O') FOR [status]
GO
ALTER TABLE [dbo].[crop] ADD  CONSTRAINT [DF_crop_is_active]  DEFAULT ((1)) FOR [is_active]
GO
ALTER TABLE [dbo].[employee] ADD  CONSTRAINT [DF_employee_is_seasonal]  DEFAULT ((0)) FOR [is_seasonal]
GO
ALTER TABLE [dbo].[employee] ADD  CONSTRAINT [DF_employee_is_active]  DEFAULT ((1)) FOR [is_active]
GO
ALTER TABLE [dbo].[field] ADD  CONSTRAINT [DF_field_is_active]  DEFAULT ((1)) FOR [is_active]
GO
ALTER TABLE [dbo].[invoice] ADD  CONSTRAINT [DF_invoice_status]  DEFAULT ('O') FOR [status]
GO
ALTER TABLE [dbo].[package_method] ADD  CONSTRAINT [DF_package_method_run_seq]  DEFAULT ((1)) FOR [run_seq]
GO
ALTER TABLE [dbo].[portal_user] ADD  CONSTRAINT [DF_portal_user_status]  DEFAULT ('I') FOR [status]
GO
ALTER TABLE [dbo].[portal_user] ADD  CONSTRAINT [DF_portal_user_mfa_enabled]  DEFAULT ((0)) FOR [mfa_enabled]
GO
ALTER TABLE [dbo].[recommendation] ADD  CONSTRAINT [DF_recommendation_created_at]  DEFAULT (sysdatetime()) FOR [created_at]
GO
ALTER TABLE [dbo].[report] ADD  CONSTRAINT [DF_report_revision_no]  DEFAULT ((0)) FOR [revision_no]
GO
ALTER TABLE [dbo].[report] ADD  CONSTRAINT [DF_report_reason_code]  DEFAULT ('OR') FOR [reason_code]
GO
ALTER TABLE [dbo].[result] ADD  CONSTRAINT [DF_result_run_no]  DEFAULT ((1)) FOR [run_no]
GO
ALTER TABLE [dbo].[result] ADD  CONSTRAINT [DF_result_status]  DEFAULT ('P') FOR [status]
GO
ALTER TABLE [dbo].[sample] ADD  CONSTRAINT [DF_sample_status]  DEFAULT ('L') FOR [status]
GO
ALTER TABLE [dbo].[sample_package] ADD  CONSTRAINT [DF_sample_package_ordered_at]  DEFAULT (sysdatetime()) FOR [ordered_at]
GO
ALTER TABLE [dbo].[sample_package] ADD  CONSTRAINT [DF_sample_package_is_add_on]  DEFAULT ((0)) FOR [is_add_on]
GO
ALTER TABLE [dbo].[soil_sample] ADD  CONSTRAINT [DF_soil_sample_depth_top_in]  DEFAULT ((0)) FOR [depth_top_in]
GO
ALTER TABLE [dbo].[submission] ADD  CONSTRAINT [DF_submission_received_at]  DEFAULT (sysdatetime()) FOR [received_at]
GO
ALTER TABLE [dbo].[submission] ADD  CONSTRAINT [DF_submission_is_rush]  DEFAULT ((0)) FOR [is_rush]
GO
ALTER TABLE [dbo].[submission] ADD  CONSTRAINT [DF_submission_status]  DEFAULT ('O') FOR [status]
GO
ALTER TABLE [dbo].[test_package] ADD  CONSTRAINT [DF_test_package_is_active]  DEFAULT ((1)) FOR [is_active]
GO
ALTER TABLE [dbo].[account]  WITH CHECK ADD  CONSTRAINT [FK_account_account_parent] FOREIGN KEY([parent_account_id])
REFERENCES [dbo].[account] ([account_id])
GO
ALTER TABLE [dbo].[account] CHECK CONSTRAINT [FK_account_account_parent]
GO
ALTER TABLE [dbo].[account_contact]  WITH CHECK ADD  CONSTRAINT [FK_account_contact_account] FOREIGN KEY([account_id])
REFERENCES [dbo].[account] ([account_id])
GO
ALTER TABLE [dbo].[account_contact] CHECK CONSTRAINT [FK_account_contact_account]
GO
ALTER TABLE [dbo].[batch]  WITH CHECK ADD  CONSTRAINT [FK_batch_employee] FOREIGN KEY([analyst_employee_id])
REFERENCES [dbo].[employee] ([employee_id])
GO
ALTER TABLE [dbo].[batch] CHECK CONSTRAINT [FK_batch_employee]
GO
ALTER TABLE [dbo].[batch]  WITH CHECK ADD  CONSTRAINT [FK_batch_instrument] FOREIGN KEY([instrument_id])
REFERENCES [dbo].[instrument] ([instrument_id])
GO
ALTER TABLE [dbo].[batch] CHECK CONSTRAINT [FK_batch_instrument]
GO
ALTER TABLE [dbo].[batch]  WITH CHECK ADD  CONSTRAINT [FK_batch_method] FOREIGN KEY([method_id])
REFERENCES [dbo].[method] ([method_id])
GO
ALTER TABLE [dbo].[batch] CHECK CONSTRAINT [FK_batch_method]
GO
ALTER TABLE [dbo].[field]  WITH CHECK ADD  CONSTRAINT [FK_field_county] FOREIGN KEY([county_fips])
REFERENCES [dbo].[county] ([county_fips])
GO
ALTER TABLE [dbo].[field] CHECK CONSTRAINT [FK_field_county]
GO
ALTER TABLE [dbo].[field]  WITH CHECK ADD  CONSTRAINT [FK_field_account] FOREIGN KEY([grower_account_id])
REFERENCES [dbo].[account] ([account_id])
GO
ALTER TABLE [dbo].[field] CHECK CONSTRAINT [FK_field_account]
GO
ALTER TABLE [dbo].[invoice]  WITH CHECK ADD  CONSTRAINT [FK_invoice_account] FOREIGN KEY([account_id])
REFERENCES [dbo].[account] ([account_id])
GO
ALTER TABLE [dbo].[invoice] CHECK CONSTRAINT [FK_invoice_account]
GO
ALTER TABLE [dbo].[invoice_line]  WITH CHECK ADD  CONSTRAINT [FK_invoice_line_invoice] FOREIGN KEY([invoice_id])
REFERENCES [dbo].[invoice] ([invoice_id])
GO
ALTER TABLE [dbo].[invoice_line] CHECK CONSTRAINT [FK_invoice_line_invoice]
GO
ALTER TABLE [dbo].[invoice_line]  WITH CHECK ADD  CONSTRAINT [FK_invoice_line_test_package] FOREIGN KEY([package_id])
REFERENCES [dbo].[test_package] ([package_id])
GO
ALTER TABLE [dbo].[invoice_line] CHECK CONSTRAINT [FK_invoice_line_test_package]
GO
ALTER TABLE [dbo].[manure_sample]  WITH CHECK ADD  CONSTRAINT [FK_manure_sample_sample] FOREIGN KEY([sample_id])
REFERENCES [dbo].[sample] ([sample_id])
GO
ALTER TABLE [dbo].[manure_sample] CHECK CONSTRAINT [FK_manure_sample_sample]
GO
ALTER TABLE [dbo].[method]  WITH CHECK ADD  CONSTRAINT [FK_method_analyte] FOREIGN KEY([analyte_id])
REFERENCES [dbo].[analyte] ([analyte_id])
GO
ALTER TABLE [dbo].[method] CHECK CONSTRAINT [FK_method_analyte]
GO
ALTER TABLE [dbo].[package_method]  WITH CHECK ADD  CONSTRAINT [FK_package_method_method] FOREIGN KEY([method_id])
REFERENCES [dbo].[method] ([method_id])
GO
ALTER TABLE [dbo].[package_method] CHECK CONSTRAINT [FK_package_method_method]
GO
ALTER TABLE [dbo].[package_method]  WITH CHECK ADD  CONSTRAINT [FK_package_method_test_package] FOREIGN KEY([package_id])
REFERENCES [dbo].[test_package] ([package_id])
GO
ALTER TABLE [dbo].[package_method] CHECK CONSTRAINT [FK_package_method_test_package]
GO
ALTER TABLE [dbo].[plant_sample]  WITH CHECK ADD  CONSTRAINT [FK_plant_sample_crop] FOREIGN KEY([crop_id])
REFERENCES [dbo].[crop] ([crop_id])
GO
ALTER TABLE [dbo].[plant_sample] CHECK CONSTRAINT [FK_plant_sample_crop]
GO
ALTER TABLE [dbo].[plant_sample]  WITH CHECK ADD  CONSTRAINT [FK_plant_sample_sample] FOREIGN KEY([sample_id])
REFERENCES [dbo].[sample] ([sample_id])
GO
ALTER TABLE [dbo].[plant_sample] CHECK CONSTRAINT [FK_plant_sample_sample]
GO
ALTER TABLE [dbo].[portal_user]  WITH CHECK ADD  CONSTRAINT [FK_portal_user_account_contact] FOREIGN KEY([contact_id])
REFERENCES [dbo].[account_contact] ([contact_id])
GO
ALTER TABLE [dbo].[portal_user] CHECK CONSTRAINT [FK_portal_user_account_contact]
GO
ALTER TABLE [dbo].[qc_result]  WITH CHECK ADD  CONSTRAINT [FK_qc_result_batch] FOREIGN KEY([batch_id])
REFERENCES [dbo].[batch] ([batch_id])
GO
ALTER TABLE [dbo].[qc_result] CHECK CONSTRAINT [FK_qc_result_batch]
GO
ALTER TABLE [dbo].[qc_result]  WITH CHECK ADD  CONSTRAINT [FK_qc_result_reference_material] FOREIGN KEY([ref_material_id])
REFERENCES [dbo].[reference_material] ([ref_material_id])
GO
ALTER TABLE [dbo].[qc_result] CHECK CONSTRAINT [FK_qc_result_reference_material]
GO
ALTER TABLE [dbo].[recommendation]  WITH CHECK ADD  CONSTRAINT [FK_recommendation_analyte] FOREIGN KEY([analyte_id])
REFERENCES [dbo].[analyte] ([analyte_id])
GO
ALTER TABLE [dbo].[recommendation] CHECK CONSTRAINT [FK_recommendation_analyte]
GO
ALTER TABLE [dbo].[recommendation]  WITH CHECK ADD  CONSTRAINT [FK_recommendation_sample_crop_plan] FOREIGN KEY([sample_id], [plan_seq])
REFERENCES [dbo].[sample_crop_plan] ([sample_id], [plan_seq])
GO
ALTER TABLE [dbo].[recommendation] CHECK CONSTRAINT [FK_recommendation_sample_crop_plan]
GO
ALTER TABLE [dbo].[report]  WITH CHECK ADD  CONSTRAINT [FK_report_employee] FOREIGN KEY([issued_by_employee_id])
REFERENCES [dbo].[employee] ([employee_id])
GO
ALTER TABLE [dbo].[report] CHECK CONSTRAINT [FK_report_employee]
GO
ALTER TABLE [dbo].[report]  WITH CHECK ADD  CONSTRAINT [FK_report_submission] FOREIGN KEY([submission_id])
REFERENCES [dbo].[submission] ([submission_id])
GO
ALTER TABLE [dbo].[report] CHECK CONSTRAINT [FK_report_submission]
GO
ALTER TABLE [dbo].[result]  WITH CHECK ADD  CONSTRAINT [FK_result_method] FOREIGN KEY([method_id])
REFERENCES [dbo].[method] ([method_id])
GO
ALTER TABLE [dbo].[result] CHECK CONSTRAINT [FK_result_method]
GO
ALTER TABLE [dbo].[result]  WITH CHECK ADD  CONSTRAINT [FK_result_employee] FOREIGN KEY([reviewed_by_employee_id])
REFERENCES [dbo].[employee] ([employee_id])
GO
ALTER TABLE [dbo].[result] CHECK CONSTRAINT [FK_result_employee]
GO
ALTER TABLE [dbo].[result]  WITH CHECK ADD  CONSTRAINT [FK_result_sample] FOREIGN KEY([sample_id])
REFERENCES [dbo].[sample] ([sample_id])
GO
ALTER TABLE [dbo].[result] CHECK CONSTRAINT [FK_result_sample]
GO
ALTER TABLE [dbo].[sample]  WITH CHECK ADD  CONSTRAINT [FK_sample_field] FOREIGN KEY([field_id])
REFERENCES [dbo].[field] ([field_id])
GO
ALTER TABLE [dbo].[sample] CHECK CONSTRAINT [FK_sample_field]
GO
ALTER TABLE [dbo].[sample]  WITH CHECK ADD  CONSTRAINT [FK_sample_sample_parent] FOREIGN KEY([parent_sample_id])
REFERENCES [dbo].[sample] ([sample_id])
GO
ALTER TABLE [dbo].[sample] CHECK CONSTRAINT [FK_sample_sample_parent]
GO
ALTER TABLE [dbo].[sample]  WITH CHECK ADD  CONSTRAINT [FK_sample_submission] FOREIGN KEY([submission_id])
REFERENCES [dbo].[submission] ([submission_id])
GO
ALTER TABLE [dbo].[sample] CHECK CONSTRAINT [FK_sample_submission]
GO
ALTER TABLE [dbo].[sample_crop_plan]  WITH CHECK ADD  CONSTRAINT [FK_sample_crop_plan_crop] FOREIGN KEY([crop_id])
REFERENCES [dbo].[crop] ([crop_id])
GO
ALTER TABLE [dbo].[sample_crop_plan] CHECK CONSTRAINT [FK_sample_crop_plan_crop]
GO
ALTER TABLE [dbo].[sample_crop_plan]  WITH CHECK ADD  CONSTRAINT [FK_sample_crop_plan_soil_sample] FOREIGN KEY([sample_id])
REFERENCES [dbo].[soil_sample] ([sample_id])
GO
ALTER TABLE [dbo].[sample_crop_plan] CHECK CONSTRAINT [FK_sample_crop_plan_soil_sample]
GO
ALTER TABLE [dbo].[sample_package]  WITH CHECK ADD  CONSTRAINT [FK_sample_package_test_package] FOREIGN KEY([package_id])
REFERENCES [dbo].[test_package] ([package_id])
GO
ALTER TABLE [dbo].[sample_package] CHECK CONSTRAINT [FK_sample_package_test_package]
GO
ALTER TABLE [dbo].[sample_package]  WITH CHECK ADD  CONSTRAINT [FK_sample_package_sample] FOREIGN KEY([sample_id])
REFERENCES [dbo].[sample] ([sample_id])
GO
ALTER TABLE [dbo].[sample_package] CHECK CONSTRAINT [FK_sample_package_sample]
GO
ALTER TABLE [dbo].[soil_sample]  WITH CHECK ADD  CONSTRAINT [FK_soil_sample_crop] FOREIGN KEY([previous_crop_id])
REFERENCES [dbo].[crop] ([crop_id])
GO
ALTER TABLE [dbo].[soil_sample] CHECK CONSTRAINT [FK_soil_sample_crop]
GO
ALTER TABLE [dbo].[soil_sample]  WITH CHECK ADD  CONSTRAINT [FK_soil_sample_sample] FOREIGN KEY([sample_id])
REFERENCES [dbo].[sample] ([sample_id])
GO
ALTER TABLE [dbo].[soil_sample] CHECK CONSTRAINT [FK_soil_sample_sample]
GO
ALTER TABLE [dbo].[submission]  WITH CHECK ADD  CONSTRAINT [FK_submission_account_contact] FOREIGN KEY([contact_id])
REFERENCES [dbo].[account_contact] ([contact_id])
GO
ALTER TABLE [dbo].[submission] CHECK CONSTRAINT [FK_submission_account_contact]
GO
ALTER TABLE [dbo].[submission]  WITH CHECK ADD  CONSTRAINT [FK_submission_account_grower] FOREIGN KEY([grower_account_id])
REFERENCES [dbo].[account] ([account_id])
GO
ALTER TABLE [dbo].[submission] CHECK CONSTRAINT [FK_submission_account_grower]
GO
ALTER TABLE [dbo].[submission]  WITH CHECK ADD  CONSTRAINT [FK_submission_employee] FOREIGN KEY([received_by_employee_id])
REFERENCES [dbo].[employee] ([employee_id])
GO
ALTER TABLE [dbo].[submission] CHECK CONSTRAINT [FK_submission_employee]
GO
ALTER TABLE [dbo].[submission]  WITH CHECK ADD  CONSTRAINT [FK_submission_account_submitter] FOREIGN KEY([submitter_account_id])
REFERENCES [dbo].[account] ([account_id])
GO
ALTER TABLE [dbo].[submission] CHECK CONSTRAINT [FK_submission_account_submitter]
GO
ALTER TABLE [dbo].[sufficiency_range]  WITH CHECK ADD  CONSTRAINT [FK_sufficiency_range_analyte] FOREIGN KEY([analyte_id])
REFERENCES [dbo].[analyte] ([analyte_id])
GO
ALTER TABLE [dbo].[sufficiency_range] CHECK CONSTRAINT [FK_sufficiency_range_analyte]
GO
ALTER TABLE [dbo].[sufficiency_range]  WITH CHECK ADD  CONSTRAINT [FK_sufficiency_range_crop] FOREIGN KEY([crop_id])
REFERENCES [dbo].[crop] ([crop_id])
GO
ALTER TABLE [dbo].[sufficiency_range] CHECK CONSTRAINT [FK_sufficiency_range_crop]
GO
ALTER TABLE [dbo].[account]  WITH CHECK ADD  CONSTRAINT [CK_account_account_type] CHECK  (([account_type]='R' OR [account_type]='C' OR [account_type]='G' OR [account_type]='D'))
GO
ALTER TABLE [dbo].[account] CHECK CONSTRAINT [CK_account_account_type]
GO
ALTER TABLE [dbo].[batch]  WITH CHECK ADD  CONSTRAINT [CK_batch_status] CHECK  (([status]='V' OR [status]='C' OR [status]='O'))
GO
ALTER TABLE [dbo].[batch] CHECK CONSTRAINT [CK_batch_status]
GO
ALTER TABLE [dbo].[invoice]  WITH CHECK ADD  CONSTRAINT [CK_invoice_status] CHECK  (([status]='W' OR [status]='V' OR [status]='P' OR [status]='O'))
GO
ALTER TABLE [dbo].[invoice] CHECK CONSTRAINT [CK_invoice_status]
GO

… (the rest is in the original file)
```
