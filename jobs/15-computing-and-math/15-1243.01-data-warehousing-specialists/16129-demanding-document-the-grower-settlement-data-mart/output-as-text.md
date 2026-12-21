# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Grower\_Mart\_Data\_Dictionary.xlsx

[Open the file](output/Grower_Mart_Data_Dictionary.xlsx) · Excel workbook, 42 KB

**Sheet: Read me**

| Grower Settlement Mart: data dictionary |   |
|---|---|
| What this covers | All 16 tables (166 columns) and both views (25 columns) in schema mart, database LGDW, server LG-SQL02. |
| As of | October 12, 2026. Structure, load code and data profile were all scripted that day. It describes the mart as it runs, including what is wrong with it. |
| Companion | Grower\_Mart\_Documentation.docx: diagrams, load schedule, month-end filters, two traced lots and the first reports. |
| Tabs |   |
| Tables | One row per table or view: what a row is, how it is loaded, who owns it, what to watch for. |
| Columns | One row per column. Filter by table or view name. This is the main reference. |
| Codes | Every code value and what it means, with row counts where the profile has them. |
| Joins | Every join between tables, and whether the database enforces it. |
| Columns tab, explained |   |
| Key | PK = primary key. UQ = part of a unique key. FK = join enforced by the database. fk = join by design, not enforced. |
| Source | Extract and field in PackTrak, such as RECEIPT.LOT\_NO, or how the load works it out. |
| Can it be added up? | Only filled for numbers. "Do not use" marks columns that give wrong answers today. |
| Caution | Read this before using the column. Orange = read carefully. Red = wrong, stopped or sensitive. |
| % blank, lowest, highest | From the October 12 profile. Withheld for grower names, contacts, tax IDs and bank accounts. Not profiled for views. |
| Times | Central unless the caution says UTC. Every load\_ts is UTC. Receipt times are UTC too. |
| Money | US dollars unless the column name ends in \_mxn. |

**Sheet: Tables**

| Tables and views in schema mart |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Table or view | Type | One row is | Rows | Columns | Primary key | Unique key | Loaded by | How it is loaded | PackTrak extract or source | Last load (UTC date) | Business owner | Use it for | Caution |
| dim\_lot | Table | One lot, received or repack | 28953 | 12 | lot\_key | lot\_no | LGDW\_020\_Dims step 4, usp\_load\_dim\_lot | Adds new lots. Updates only status and closed time. | RECEIPT (status C), REPACK\_HEADER | 2026-10-12 | Alexander Alvarez | The complete list of received lots (lot\_type R). Center of the model. | opened\_ts is UTC for received lots, Central for repack lots. |
| dim\_grower | Table | One grower under one set of contract terms | 210 | 17 | grower\_key | grower\_id, eff\_from | LGDW\_020\_Dims step 1, usp\_load\_dim\_grower | New row when region, contract type, commission or pay currency changes. Other columns overwritten on the current row. | GROWER | 2026-10-02 | Denise Johnston (terms), Barbara Jackson (rest) | Grower names, regions and contract terms over time. | Holds tax IDs, bank accounts and mobile numbers. Group by grower\_id. |
| dim\_item | Table | One item code | 54 | 10 | item\_key | item\_cd | LGDW\_020\_Dims step 2, usp\_load\_dim\_item | Insert and overwrite. No history. | ITEM | 2025-09-29 | Not assigned | Commodity, variety, pack and size. |   |
| dim\_customer | Table | One customer number | 143 | 9 | customer\_key | customer\_no | LGDW\_020\_Dims step 3, usp\_load\_dim\_customer | Insert and overwrite. No history. | CUSTOMER | 2026-09-18 | Evelyn Carpenter | Who bought the fruit. | One buyer can have several customer numbers. |
| dim\_facility | Table | One building | 4 | 6 | facility\_key |   | No job | Maintained by hand | None |   | Not assigned | Building names and codes. |   |
| dim\_charge\_type | Table | One deduction type | 8 | 6 | charge\_type\_key |   | No job | Maintained by hand | None |   | Denise Johnston | Names and groups for deductions. |   |
| dim\_date | Table | One calendar day | 2649 | 12 | date\_key |   | No job | Filled in advance to December 31, 2030 | None |   | Dwight Hernandez | Weeks, months and seasons. |   |
| bridge\_lot\_genealogy | Table | One source lot used in one repack lot | 9195 | 7 | parent\_lot\_key, child\_lot\_key |   | LGDW\_050\_Weekly step 1, usp\_load\_bridge\_lot\_genealogy | Emptied and reloaded in full on Sundays | REPACK\_INPUT | 2026-10-11 | Alexander Alvarez | Traces repacked fruit back to growers. | Up to a week behind. Walk it more than once: repack lots go into repack lots. |
| fact\_lot\_receipt | Table | One received lot, inspected lots only since March 10, 2025 | 21469 | 16 | receipt\_key | lot\_key | LGDW\_030\_Facts step 1, usp\_load\_fact\_lot\_receipt | Insert only. Never updated. | RECEIPT (status C), QC\_INSPECTION | 2026-10-12 | Alexander Alvarez (QC columns: Sharon Long) | Receiving detail and QC results for inspected lots. | INCOMPLETE: 3,376 of 24,845 received lots missing. Dates are UTC. late\_flag is wrong. |
| fact\_shipment\_line | Table | One invoiced shipment line | 127801 | 16 | shipment\_line\_key | shipment\_no, line\_no | LGDW\_030\_Facts step 2, usp\_load\_fact\_shipment\_line | Insert. Afterward only credit\_amt is updated. | SHIPMENT\_LINE (status I) | 2026-10-12 | Evelyn Carpenter | Sales by customer, item and lot. | Price and count corrections after invoicing are not picked up. |
| fact\_lot\_settlement | Table | One row type of one version of one settlement | 27449 | 18 | settlement\_key | settlement\_no, version\_no, row\_type | LGDW\_030\_Facts step 3, usp\_load\_fact\_lot\_settlement | Insert. A restatement adds a reversal (R) and a new version (S). paid\_date\_key and is\_current are updated. | SETTLEMENT (status P) | 2026-10-10 | Denise Johnston | Grower returns, as posted or as of today. | Choose the filter by the question. See section 6 of the documentation. |
| fact\_settlement\_charge | Table | One deduction line of one posted version | 131481 | 8 | charge\_key | settlement\_key, line\_no | LGDW\_030\_Facts step 4, usp\_load\_fact\_settlement\_charge | Insert only | SETTLEMENT\_CHARGE | 2026-10-10 | Denise Johnston | Deductions by type. Commission actually charged. | No lines for reversals. |
| fact\_lot\_inventory\_daily | Table | One lot on hand on one night | 229523 | 8 | snapshot\_date\_key, lot\_key |   | LGDW\_030\_Facts step 5, usp\_load\_fact\_lot\_inventory\_daily | Replaces the day's rows, adds a new day each night | INVENTORY | 2026-10-12 | Not assigned | Cartons on hand at a date. | Never add across dates. Snapshot date = close of the day before. |
| ref\_fx\_rate | Table | One Banxico FIX date | 699 | 6 | rate\_date, from\_ccy, to\_ccy |   | LGDW\_040\_FX step 2, usp\_load\_ref\_fx\_rate | Insert only | BANXICO\_FIX (not PackTrak) | 2026-10-10 | Denise Johnston | Pesos per dollar. | Loaded after the settlements that need it. |
| agg\_grower\_month | Table | One grower key in one month of receipt | 850 | 7 | month\_key, grower\_key |   | LGDW\_060\_AggGrowerMonth, DISABLED February 20, 2025 | Was rebuilt for the prior month on the 3rd | Other mart tables | 2025-02-03 | Not assigned | Nothing. Do not use. | STOPPED at January 2025. |
| etl\_load\_audit | Table | One run of one load procedure | 10002 | 8 | audit\_id |   | Every load procedure | One row per run | None | 2026-10-12 | Dwight Hernandez | Checking that a load finished. | A failed run shows R with no end time. |
| v\_settlement\_current | View | One settlement number, latest version only |   | 14 |   |   | Not loaded. Reads the tables live. | Filter: is\_current = 1 | fact\_lot\_settlement, dim\_lot, dim\_grower, dim\_date |   | Denise Johnston | Feeds Power BI "Grower Returns". Today's return per lot. | commission\_pct is not always the rate charged. net\_return\_mxn does not match statements. Restated lots move month. |
| v\_dock\_receipts | View | One received lot |   | 11 |   |   | Not loaded. Reads the tables live. | No filter of its own | fact\_lot\_receipt, dim\_date, dim\_facility, dim\_lot, dim\_grower, dim\_item |   | Alexander Alvarez | Feeds Power BI "Dock Board - History". | Same gaps and UTC dates as fact\_lot\_receipt. |

**Sheet: Columns**

| Every column in schema mart: 166 in tables, 25 in views |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Table or view | Type | No. | Column | Data type | Can be blank | Key | Joins to | Meaning | Values | Source | Can it be added up? | Caution | % blank | Distinct values | Lowest |
| dim\_lot | Table | 1 | lot\_key | int | No | PK |   | Row number for the lot. |   | Assigned by the mart |   |   | 0 | 28953 | 1 |
| dim\_lot | Table | 2 | lot\_no | varchar(14) | No | UQ |   | PackTrak lot number. Received lots are yymm-nnnnn. Repack lots are RPyymm-nnnn. |   | RECEIPT.LOT\_NO or REPACK\_HEADER.NEW\_LOT\_NO |   |   | 0 | 28953 | 2401-10001 |
| dim\_lot | Table | 3 | lot\_type | char(1) | No |   |   | Received lot or repack lot. | R received, P repack | Set by the load |   | Use R to list every received lot. fact\_lot\_receipt is incomplete. | 0 | 2 | P |
| dim\_lot | Table | 4 | grower\_id | varchar(10) | Yes | fk | dim\_grower.grower\_id | Grower who sent the lot. |   | RECEIPT.GROWER\_ID |   | Blank on repack lots, which can hold several growers' fruit. Matches several dim\_grower rows: add the date range. | 14.19 | 68 | G-0101 |
| dim\_lot | Table | 5 | item\_key | int | No | fk | dim\_item.item\_key | Item received, or item made by the repack. |   | RECEIPT or REPACK\_HEADER.ITEM\_CD, looked up in dim\_item |   | Not corrected after the first load. | 0 | 53 | 1 |
| dim\_lot | Table | 6 | facility\_key | int | No | fk | dim\_facility.facility\_key | Building where the lot was received or repacked. |   | RECEIPT or REPACK\_HEADER.FACILITY\_CD, looked up in dim\_facility |   | Not corrected after the first load. | 0 | 3 | 1 |
| dim\_lot | Table | 7 | pallets\_in | smallint | Yes |   |   | Pallets received. |   | RECEIPT.PALLETS | Yes | Blank on repack lots. | 14.19 | 24 | 1 |
| dim\_lot | Table | 8 | coo\_cd | char(2) | Yes |   |   | Country of origin. | MX, US | RECEIPT or REPACK\_HEADER.COO\_CD |   |   | 0 | 2 | MX |
| dim\_lot | Table | 9 | status\_cd | char(1) | No |   |   | Where the lot stands. | O open, C sold out or dumped, S settled | RECEIPT or REPACK\_HEADER.LOT\_STATUS |   | Repack lots are never S. They settle through the received lots. | 0 | 3 | C |
| dim\_lot | Table | 10 | opened\_ts | datetime2(0) | No |   |   | When the lot was received (last pallet scanned) or repacked (ticket closed). |   | RECEIPT.RCV\_TS or REPACK\_HEADER.REPACK\_TS |   | UTC for type R. Central for type P. Convert R lots before taking the date. | 0 | 28397 | 2024-01-02 12:30:00 |
| dim\_lot | Table | 11 | closed\_ts | datetime2(0) | Yes |   |   | When cartons on hand reached zero. |   | RECEIPT or REPACK\_HEADER.CLOSED\_TS |   | Central. Blank while open. | 0.68 | 23377 | 2024-01-06 16:28:00 |
| dim\_lot | Table | 12 | load\_ts | datetime2(0) | No |   |   | When the row was last written. |   | Set by the load |   | UTC. Server time. | 0 | 917 | 2024-04-02 08:21:00 |
| dim\_grower | Table | 1 | grower\_key | int | No | PK |   | Row number for one grower under one set of contract terms. |   | Assigned by the mart |   | A grower has several. Group by grower\_id. -1 = Unknown. | 0 | 210 | -1 |
| dim\_grower | Table | 2 | grower\_id | varchar(10) | No | UQ |   | PackTrak grower number, G-nnnn. Stays the same for life. |   | GROWER.GROWER\_ID |   | Repeats in this table, once per set of terms. | 0 | 69 | G-0101 |
| dim\_grower | Table | 3 | grower\_name | nvarchar(80) | No |   |   | Grower's legal or personal name. |   | GROWER.GROWER\_NAME |   | Updated on the current row only. Older rows keep the old name. | 0 | 72 | withheld |
| dim\_grower | Table | 4 | contact\_name | nvarchar(60) | Yes |   |   | Contact person. |   | GROWER.CONTACT\_NAME |   | SENSITIVE. Personal data. Keep out of reports. | 0.48 | 66 | withheld |
| dim\_grower | Table | 5 | contact\_mobile | varchar(20) | Yes |   |   | Contact's mobile number. |   | GROWER.CONTACT\_MOBILE |   | SENSITIVE. Personal data. Keep out of reports. | 0.48 | 68 | withheld |
| dim\_grower | Table | 6 | tax\_id | varchar(13) | Yes |   |   | Mexican tax ID (RFC). |   | GROWER.TAX\_ID |   | SENSITIVE. Keep out of reports. | 9.52 | 61 | withheld |
| dim\_grower | Table | 7 | bank\_clabe | char(18) | Yes |   |   | Mexican bank account number (CLABE) for peso payments. |   | GROWER.BANK\_CLABE |   | SENSITIVE. Bank account. Keep out of reports. | 40.48 | 40 | withheld |
| dim\_grower | Table | 8 | region\_cd | char(3) | No |   |   | Growing region. | SIN, MIC, TAM, NLE, JAL, VER, SLP, RGV, UNK | GROWER.REGION\_CD |   | A change starts a new row. | 0 | 9 | JAL |
| dim\_grower | Table | 9 | contract\_type | char(4) | No |   |   | Contract type. | CONS consignment, MING minimum guarantee, UNK | GROWER.CONTRACT\_TYPE |   | A change starts a new row. The load treats both types the same. | 0 | 3 | CONS |
| dim\_grower | Table | 10 | commission\_pct | decimal(5,4) | No |   |   | Contract commission rate as a decimal: 0.10 = 10%. |   | GROWER.COMMISSION\_PCT | No | Right for a lot only through the receipt's grower\_key. Through the settlement's grower\_key it can be the next contract's rate. For commission charged, use fact\_settlement\_charge. | 0 | 15 | 0 |
| dim\_grower | Table | 11 | pay\_currency | char(3) | No |   |   | Currency the grower is paid in. | USD, MXN | GROWER.PAY\_CURRENCY |   | A change starts a new row. | 0 | 2 | MXN |
| dim\_grower | Table | 12 | qc\_program\_cd | char(4) | No |   |   | QC program: every load, or skip. | STD, SKIP | GROWER.QC\_PROGRAM\_CD |   | Updated on the current row only. Added August 11, 2025. Not a record of the program on an earlier date. | 0 | 2 | SKIP |
| dim\_grower | Table | 13 | eff\_from | date | No | UQ |   | First day these terms apply. |   | GROWER.TERMS\_EFF\_DATE |   |   | 0 | 17 | 1900-01-01 |
| dim\_grower | Table | 14 | eff\_to | date | No |   |   | First day these terms no longer apply. 9999-12-31 = still in force. |   | Start date of the next terms |   | Not inclusive. Use date &gt;= eff\_from AND date &lt; eff\_to. | 0 | 16 | 2024-10-01 |
| dim\_grower | Table | 15 | is\_current | bit | No |   |   | 1 = the terms in force at the last load. | 0 no, 1 yes | Set by the load |   |   | 0 | 2 | 0 |
| dim\_grower | Table | 16 | row\_hash | binary(32) | Yes |   |   | Fingerprint of region, contract type, commission and currency, used to spot a change of terms. |   | Calculated by the load |   | Technical. Blank on the Unknown row. | 0.48 | 117 | 0x002AD8EFF0C2... |
| dim\_grower | Table | 17 | load\_ts | datetime2(0) | No |   |   | When the row was last written. |   | Set by the load |   | UTC. Server time. | 0 | 16 | 2024-04-02 08:00:00 |
| dim\_item | Table | 1 | item\_key | int | No | PK |   | Row number for the item. |   | Assigned by the mart |   | -1 = Unknown. | 0 | 54 | -1 |
| dim\_item | Table | 2 | item\_cd | varchar(12) | No | UQ |   | PackTrak item code, such as LIM-175. |   | ITEM.ITEM\_CD |   |   | 0 | 54 | AVO-32 |
| dim\_item | Table | 3 | commodity | varchar(30) | No |   |   | Commodity, such as Limes or Avocados. |   | ITEM.COMMODITY |   | Nine commodities plus Unknown. | 0 | 10 | Avocados |
| dim\_item | Table | 4 | variety | varchar(30) | Yes |   |   | Variety, such as Persian or Hass. |   | ITEM.VARIETY |   |   | 1.85 | 10 | Ataulfo |
| dim\_item | Table | 5 | pack\_style | varchar(30) | No |   |   | Pack description, such as 40 lb carton. |   | ITEM.PACK\_DESC |   |   | 0 | 8 | 1-1/9 bu carton |
| dim\_item | Table | 6 | size\_cd | varchar(8) | Yes |   |   | Count or grade size. |   | ITEM.SIZE\_CD |   |   | 1.85 | 21 | 110 |
| dim\_item | Table | 7 | net\_lb\_per\_carton | decimal(6,2) | No |   |   | Standard net weight of one carton, pounds. |   | ITEM.NET\_LB | No | A standard, not a scale weight. | 0 | 8 | 0 |
| dim\_item | Table | 8 | organic\_flag | bit | No |   |   | 1 = organic. | 0 no, 1 yes | ITEM.ORGANIC\_YN (Y becomes 1) |   |   | 0 | 2 | 0 |
| dim\_item | Table | 9 | active\_flag | bit | No |   |   | 1 = active in PackTrak. | 0 no, 1 yes | ITEM.ACTIVE\_FLAG |   |   | 0 | 2 | 0 |
| dim\_item | Table | 10 | load\_ts | datetime2(0) | No |   |   | When the row was last written. |   | Set by the load |   | UTC. Server time. | 0 | 2 | 2024-04-02 08:00:00 |
| dim\_customer | Table | 1 | customer\_key | int | No | PK |   | Row number for the customer. |   | Assigned by the mart |   | -1 = Unknown. | 0 | 143 | -1 |
| dim\_customer | Table | 2 | customer\_no | varchar(10) | No | UQ |   | PackTrak customer number, Cnnnnn. |   | CUSTOMER.CUST\_NO |   | One buyer can have several numbers, for example one per distribution center. | 0 | 143 | C20100 |
| dim\_customer | Table | 3 | customer\_name | varchar(80) | No |   |   | Customer name. |   | CUSTOMER.CUST\_NAME |   | Overwritten. Past shipments show today's name. | 0 | 143 | Alamo City Produce |
| dim\_customer | Table | 4 | customer\_class | varchar(20) | Yes |   |   | Type of customer. | Foodservice, Retail DC, Wholesale | CUSTOMER.CUST\_CLASS |   |   | 0.7 | 4 | Foodservice |
| dim\_customer | Table | 5 | city | varchar(40) | Yes |   |   | City. |   | CUSTOMER.CITY |   |   | 0.7 | 12 | Atlanta |
| dim\_customer | Table | 6 | state\_cd | char(2) | Yes |   |   | US state. |   | CUSTOMER.STATE\_CD |   |   | 0.7 | 9 | CO |
| dim\_customer | Table | 7 | credit\_terms | varchar(10) | Yes |   |   | Payment terms. | PACA10, NET21, NET30 | CUSTOMER.TERMS\_CD |   | Today's terms, not those at the time of sale. | 0.7 | 3 | NET21 |
| dim\_customer | Table | 8 | active\_flag | bit | No |   |   | 1 = active in PackTrak. | 0 no, 1 yes | CUSTOMER.ACTIVE\_FLAG |   |   | 0 | 2 | 0 |
| dim\_customer | Table | 9 | load\_ts | datetime2(0) | No |   |   | When the row was last written. |   | Set by the load |   | UTC. Server time. | 0 | 138 | 2024-04-02 08:00:00 |
| dim\_facility | Table | 1 | facility\_key | int | No | PK |   | Row number for the building. |   | Entered by hand |   | -1 = Unknown. | 0 | 4 | -1 |
| dim\_facility | Table | 2 | facility\_cd | char(3) | No |   |   | Building code. | MCA, PHR, EDN, UNK | Entered by hand, matches FACILITY\_CD |   |   | 0 | 4 | EDN |
| dim\_facility | Table | 3 | facility\_name | varchar(40) | No |   |   | Building name. |   | Entered by hand |   |   | 0 | 4 | Edinburg Cold Annex |
| dim\_facility | Table | 4 | city | varchar(30) | No |   |   | City. |   | Entered by hand |   |   | 0 | 4 | Edinburg |
| dim\_facility | Table | 5 | dock\_doors | smallint | Yes |   |   | Number of dock doors. |   | Entered by hand | No |   | 25 | 3 | 6 |
| dim\_facility | Table | 6 | cold\_rooms | smallint | Yes |   |   | Number of cold rooms. |   | Entered by hand | No |   | 25 | 3 | 4 |
| dim\_charge\_type | Table | 1 | charge\_type\_key | int | No | PK |   | Row number for the deduction type. |   | Entered by hand |   |   | 0 | 8 | 1 |
| dim\_charge\_type | Table | 2 | charge\_cd | char(4) | No |   |   | PackTrak charge code. | COMM, FRT, XING, COOL, INSP, REPK, DUMP, ADJ | Entered by hand, matches CHARGE\_CD |   | A code missing from this table would be left out of fact\_settlement\_charge without an error. | 0 | 8 | ADJ |
| dim\_charge\_type | Table | 3 | charge\_name | varchar(40) | No |   |   | Name as printed on the statement. |   | Entered by hand |   |   | 0 | 8 | Bridge crossing &amp; broker |
| dim\_charge\_type | Table | 4 | charge\_group | varchar(20) | No |   |   | Group for reporting. | Commission, Freight, Warehouse, Other | Entered by hand |   | Commission, Freight, Warehouse, Other. | 0 | 4 | Commission |

… (133 more rows and more columns in the original file)

**Sheet: Codes**

| Code values |   |   |   |   |   |
|---|---|---|---|---|---|
| Table | Column | Code | Meaning | Rows, October 12, 2026 | Note |
| dim\_lot | lot\_type | R | Received from a grower | 24845 |   |
| dim\_lot | lot\_type | P | Made in repack | 4108 |   |
| dim\_lot | status\_cd | O | Open, cartons on hand | 196 |   |
| dim\_lot | status\_cd | C | Sold out or dumped | 4446 |   |
| dim\_lot | status\_cd | S | Settled | 24311 | Received lots only |
| dim\_lot | coo\_cd | MX | Mexico |   |   |
| dim\_lot | coo\_cd | US | United States |   |   |
| fact\_lot\_receipt | qc\_result\_cd | P | Pass | 17215 |   |
| fact\_lot\_receipt | qc\_result\_cd | C | Conditional: sell first | 1361 |   |
| fact\_lot\_receipt | qc\_result\_cd | F | Fail: grower decides whether to repack, dump or sell as is | 320 |   |
| fact\_lot\_receipt | qc\_result\_cd | (blank) | Not inspected | 2573 |   |
| fact\_lot\_receipt | qc\_result\_cd | V | Void: inspection keyed on the wrong lot | 0 | In PackTrak only. Lots with a void are left out of the table. |
| fact\_lot\_receipt | late\_flag | 1 | Marked late | 21343 | Wrong, do not use |
| fact\_lot\_receipt | late\_flag | 0 | Marked on time | 126 | Wrong, do not use |
| fact\_lot\_settlement | row\_type | S | A posted version | 25880 |   |
| fact\_lot\_settlement | row\_type | R | Reversal of a replaced version, amounts negative | 1569 |   |
| fact\_lot\_settlement | restate\_reason\_cd | CLM | Customer claim | 1728 | Counted twice: on the reversal and on the new version |
| fact\_lot\_settlement | restate\_reason\_cd | FRT | Freight bill | 604 | Counted twice: on the reversal and on the new version |
| fact\_lot\_settlement | restate\_reason\_cd | PRC | Price correction | 488 | Counted twice: on the reversal and on the new version |
| fact\_lot\_settlement | restate\_reason\_cd | QTY | Count | 318 | Counted twice: on the reversal and on the new version |
| fact\_lot\_settlement | restate\_reason\_cd | (blank) | Original version, not a restatement | 24311 |   |
| dim\_grower | contract\_type | CONS | Consignment | 168 |   |
| dim\_grower | contract\_type | MING | Consignment with minimum guarantee | 41 |   |
| dim\_grower | contract\_type | UNK | Unknown row | 1 |   |
| dim\_grower | region\_cd | SIN | Sinaloa | 22 | Name read from the abbreviation |
| dim\_grower | region\_cd | MIC | Michoacán | 41 | Name read from the abbreviation |
| dim\_grower | region\_cd | TAM | Tamaulipas | 25 | Name read from the abbreviation |
| dim\_grower | region\_cd | NLE | Nuevo León | 20 | Name read from the abbreviation |
| dim\_grower | region\_cd | JAL | Jalisco | 16 | Name read from the abbreviation |
| dim\_grower | region\_cd | VER | Veracruz | 35 | Name read from the abbreviation |
| dim\_grower | region\_cd | SLP | San Luis Potosí | 31 | Name read from the abbreviation |
| dim\_grower | region\_cd | RGV | Rio Grande Valley, Texas | 19 | Name read from the abbreviation |
| dim\_grower | region\_cd | UNK | Unknown row | 1 |   |
| dim\_grower | pay\_currency | MXN | Paid in pesos at the Banxico FIX | 125 |   |
| dim\_grower | pay\_currency | USD | Paid in dollars | 85 |   |
| dim\_grower | qc\_program\_cd | STD | Every load of five pallets or more is inspected | 157 |   |
| dim\_grower | qc\_program\_cd | SKIP | Skip program: about one load in three | 53 |   |
| dim\_charge\_type | charge\_cd | COMM | Commission. Group: Commission. Basis: % of gross. | 25880 | charge\_type\_key 1. Count is lines in fact\_settlement\_charge. |
| dim\_charge\_type | charge\_cd | FRT | Inbound freight. Group: Freight. Basis: Actual. | 25880 | charge\_type\_key 2. Count is lines in fact\_settlement\_charge. |
| dim\_charge\_type | charge\_cd | XING | Bridge crossing &amp; broker. Group: Freight. Basis: Actual. | 24493 | charge\_type\_key 3. Count is lines in fact\_settlement\_charge. |
| dim\_charge\_type | charge\_cd | COOL | Cooling &amp; handling. Group: Warehouse. Basis: Per carton in. | 25880 | charge\_type\_key 4. Count is lines in fact\_settlement\_charge. |
| dim\_charge\_type | charge\_cd | INSP | QC inspection. Group: Warehouse. Basis: Per lot. | 19656 | charge\_type\_key 5. Count is lines in fact\_settlement\_charge. |
| dim\_charge\_type | charge\_cd | REPK | Repack labor &amp; cartons. Group: Warehouse. Basis: Per carton repacked. | 7910 | charge\_type\_key 6. Count is lines in fact\_settlement\_charge. |
| dim\_charge\_type | charge\_cd | DUMP | Dump &amp; disposal. Group: Warehouse. Basis: Actual. | 1004 | charge\_type\_key 7. Count is lines in fact\_settlement\_charge. |
| dim\_charge\_type | charge\_cd | ADJ | Manual adjustment. Group: Other. Basis: Entered. | 778 | charge\_type\_key 8. Count is lines in fact\_settlement\_charge. |
| dim\_facility | facility\_cd | MCA | McAllen Main, McAllen | 11824 | facility\_key 1. Count is rows in fact\_lot\_receipt. |
| dim\_facility | facility\_cd | PHR | Pharr Bridge Dock, Pharr | 7443 | facility\_key 2. Count is rows in fact\_lot\_receipt. Key read from the profile's sample order; confirm in the table. |
| dim\_facility | facility\_cd | EDN | Edinburg Cold Annex, Edinburg | 2202 | facility\_key 3. Count is rows in fact\_lot\_receipt. Key read from the profile's sample order; confirm in the table. |
| dim\_facility | facility\_cd | UNK | Unknown row |   | facility\_key -1 |
| dim\_customer | customer\_class | Foodservice | Foodservice |   |   |
| dim\_customer | customer\_class | Retail DC | Retail distribution center |   |   |
| dim\_customer | customer\_class | Wholesale | Wholesale |   |   |
| dim\_customer | credit\_terms | PACA10 | PACA prompt payment terms |   |   |
| dim\_customer | credit\_terms | NET21 | Net 21 days |   |   |
| dim\_customer | credit\_terms | NET30 | Net 30 days |   |   |
| etl\_load\_audit | status\_cd | S | Finished | 9993 |   |
| etl\_load\_audit | status\_cd | R | Still running, or failed if ended\_ts is blank long after the start | 9 |   |
| etl\_load\_audit | status\_cd | F | Failed | 0 | Defined but never written |

… (9 more rows in the original file)

**Sheet: Joins**

| Joins between tables. Only eight are enforced by the database. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| From table | Column | To table | Column | Enforced | Constraint | Rows match | Note |
| fact\_lot\_receipt | lot\_key | dim\_lot | lot\_key | Yes | FK\_flr\_lot | At most one to one |   |
| fact\_lot\_receipt | grower\_key | dim\_grower | grower\_key | Yes | FK\_flr\_grower | Many to one |   |
| fact\_lot\_receipt | item\_key | dim\_item | item\_key | Yes | FK\_flr\_item | Many to one |   |
| fact\_lot\_receipt | facility\_key | dim\_facility | facility\_key | Yes | FK\_flr\_facility | Many to one |   |
| fact\_lot\_receipt | receipt\_date\_key | dim\_date | date\_key | Yes | FK\_flr\_date | Many to one |   |
| fact\_shipment\_line | lot\_key | dim\_lot | lot\_key | Yes | FK\_fsl\_lot | Many to one |   |
| fact\_shipment\_line | customer\_key | dim\_customer | customer\_key | Yes | FK\_fsl\_customer | Many to one |   |
| fact\_shipment\_line | ship\_date\_key | dim\_date | date\_key | Yes | FK\_fsl\_shipdate | Many to one |   |
| dim\_lot | item\_key | dim\_item | item\_key | No |   | Many to one |   |
| dim\_lot | facility\_key | dim\_facility | facility\_key | No |   | Many to one |   |
| dim\_lot | grower\_id | dim\_grower | grower\_id | No |   | Many to many | Add the date range: receipt date (Central) &gt;= eff\_from and &lt; eff\_to. |
| bridge\_lot\_genealogy | parent\_lot\_key | dim\_lot | lot\_key | No |   | Many to one | Repeat until the parent is a received lot. |
| bridge\_lot\_genealogy | child\_lot\_key | dim\_lot | lot\_key | No |   | Many to one |   |
| bridge\_lot\_genealogy | repack\_date\_key | dim\_date | date\_key | No |   | Many to one |   |
| fact\_shipment\_line | item\_key | dim\_item | item\_key | No |   | Many to one |   |
| fact\_shipment\_line | facility\_key | dim\_facility | facility\_key | No |   | Many to one |   |
| fact\_shipment\_line | order\_date\_key | dim\_date | date\_key | No |   | Many to one |   |
| fact\_lot\_settlement | lot\_key | dim\_lot | lot\_key | No |   | Many to one |   |
| fact\_lot\_settlement | grower\_key | dim\_grower | grower\_key | No |   | Many to one | Terms at load, not at receipt. |
| fact\_lot\_settlement | settle\_date\_key | dim\_date | date\_key | No |   | Many to one |   |
| fact\_lot\_settlement | paid\_date\_key | dim\_date | date\_key | No |   | Many to one | Left join: blank until paid. |
| fact\_settlement\_charge | settlement\_key | fact\_lot\_settlement | settlement\_key | No |   | Many to one |   |
| fact\_settlement\_charge | charge\_type\_key | dim\_charge\_type | charge\_type\_key | No |   | Many to one |   |
| fact\_lot\_inventory\_daily | snapshot\_date\_key | dim\_date | date\_key | No |   | Many to one |   |
| fact\_lot\_inventory\_daily | lot\_key | dim\_lot | lot\_key | No |   | Many to one |   |
| fact\_lot\_inventory\_daily | facility\_key | dim\_facility | facility\_key | No |   | Many to one |   |
| fact\_lot\_inventory\_daily | item\_key | dim\_item | item\_key | No |   | Many to one |   |
| agg\_grower\_month | month\_key | dim\_date | month\_key | No |   | Many to many | month\_key repeats in dim\_date. Table is stopped. |
| agg\_grower\_month | grower\_key | dim\_grower | grower\_key | No |   | Many to one |   |
| fact\_lot\_settlement | settlement\_no + version\_no | fact\_lot\_settlement | settlement\_no + version\_no | No |   | One to one | R row to the S row it reverses. Needed to get deductions for a reversal. |
| fact\_lot\_settlement | settle\_date\_key (as a date) | ref\_fx\_rate | rate\_date | No |   | Many to one | Use the last rate\_date on or before the settlement date to get the statement's rate. |

## Grower\_Mart\_Documentation.docx

[Open the file](output/Grower_Mart_Documentation.docx) · Word document, 2.4 MB

System documentation. Schema mart, database LGDW, server LG-SQL02, Llano Grande Fresh Distributors. This replaces the 2024 Grower Mart Guide. The column-by-column reference is the companion workbook, Grower_Mart_Data_Dictionary.xlsx.

#### 1. Start here

The mart is a reporting copy of receiving, repack, shipping and grower settlement data from PackTrak, the operational system. It loads overnight, so it shows PackTrak as of about 1:30 AM Central. History starts January 2, 2024. It feeds two Power BI reports, Grower Returns and Dock Board - History. The general ledger is booked from PackTrak, not from the mart.

| **If you need**                                                          | **Go to**                                 |
|--------------------------------------------------------------------------|-------------------------------------------|
| Every table and how they join                                            | Section 2, with the ERD on one 11x17 page |
| Who does what from truck to payment, and the approvals (Janice A)        | Section 3                                 |
| When the mart loads, in what order, what happens on a failure (Janice B) | Section 4                                 |
| Whether every received lot is there (Janice C)                           | Section 5                                 |
| Monthly returns and deductions, as posted and as of today (Janice D)     | Section 6                                 |
| Lots 2608-33927 and 2609-34297 traced to the statement (Janice E)        | Section 7                                 |
| Tables, joins and filters for the six first reports (Jin 1 to 6)         | Section 8                                 |
| Who owns which data, and what is still unconfirmed                       | Section 9                                 |

##### Ten things to allow for

These describe the mart as it runs today. Nothing in the database has been changed. Until these are fixed, use the right-hand column.

|        | **What the mart does today**                                                                                                                                                                                                                             | **What to use instead**                                                                                                                     |
|--------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------|
| **1**  | **Receipts are incomplete.** Since March 10, 2025 fact_lot_receipt takes only lots with a valid QC inspection. 3,376 of 24,845 received lots are missing, and so are missing from v_dock_receipts and the Dock Board - History report.                   | dim_lot with lot_type = 'R' as the list of received lots. Section 5.                                                                        |
| **2**  | **Receipt times are UTC, not Central.** Trucks finished after 7 PM in summer (6 PM in winter) carry the next day's date. Alexander puts that at about four trucks in ten. Affects receipt_ts, receipt_date_key, and dim_lot.opened_ts for received lots. | Convert to Central first, then look up the date. Code in section 8, report 1. Ship, repack, settlement and payment dates are already local. |
| **3**  | **late_flag is wrong.** It compares a UTC time to a local appointment, so 99.4% of lots are marked late.                                                                                                                                                 | Nothing in the mart can replace it. Section 8, report 6.                                                                                    |
| **4**  | **commission_pct in v_settlement_current may not be the rate charged.** It is the grower's rate on the night the settlement loaded. The rate charged is the one in force when the truck was received.                                                    | The COMM line in fact_settlement_charge: charge_amt for dollars, rate_pct for the rate.                                                     |
| **5**  | **Peso amounts use the FIX of the banking day before.** fx_rate and net_return_mxn will not match grower statements.                                                                                                                                     | net_return_amt times the ref_fx_rate row for the settlement date (or the last one before it).                                               |
| **6**  | **A restated lot has several settlement rows:** the old version, its reversal, and the new version. The reversal has no deduction lines of its own.                                                                                                      | Choose the filter by the question: as posted, or as of today. Section 6.                                                                    |
| **7**  | **Repack shares are only refreshed on Sundays, and repack lots can be repacked again.** traced_sales_amt follows only the first repack.                                                                                                                  | Walk the bridge until you reach a received lot. Code in section 8, report 4.                                                                |
| **8**  | **Receipts and shipment lines are not corrected after loading,** except credit_amt, which is overwritten. A later price or count correction shows only in the settlement.                                                                                | fact_lot_settlement for settled sales and cartons.                                                                                          |
| **9**  | **agg_grower_month stopped at January 2025.** The old guide calls it the fastest source for monthly totals.                                                                                                                                              | Do not use it.                                                                                                                              |
| **10** | **A failed fact load can go unnoticed.** The job still reports success and sends no email.                                                                                                                                                               | The daily check in section 4.                                                                                                               |

#### 2. The model

The lot is the center. Everything that happens to fruit hangs off dim_lot: the receipt, the repack, the shipments, the nightly inventory and the settlement. Row counts are from October 12, 2026.

| **Table**                    | **One row per**               | **Rows** | **Loaded** | **Notes**                                                                                               |
|------------------------------|-------------------------------|----------|------------|---------------------------------------------------------------------------------------------------------|
| **dim_lot**                  | Lot                           | 28,953   | Nightly    | R = received (24,845). P = repack output, number starts RP (4,108).                                     |
| **dim_grower**               | Grower per set of terms       | 210      | Nightly    | New row when region, contract type, commission or pay currency changes. 68 growers plus an Unknown row. |
| **dim_item**                 | Item code                     | 54       | Nightly    | Commodity, pack and size. Overwritten, no history.                                                      |
| **dim_customer**             | Customer number               | 143      | Nightly    | Overwritten, no history. One buyer can have several numbers.                                            |
| **dim_facility**             | Building                      | 4        | By hand    | McAllen, Pharr, Edinburg and Unknown.                                                                   |
| **dim_charge_type**          | Deduction type                | 8        | By hand    | COMM, FRT, XING, COOL, INSP, REPK, DUMP, ADJ.                                                           |
| **dim_date**                 | Day                           | 2,649    | No job     | October 1, 2023 to December 31, 2030.                                                                   |
| **bridge_lot_genealogy**     | Source lot per repack lot     | 9,195    | Sundays    | alloc_pct = source lot's share of the cartons put in. Adds to 1 per repack lot.                         |
| **fact_lot_receipt**         | Received lot                  | 21,469   | Nightly    | Incomplete, see point 1. Never updated after insert.                                                    |
| **fact_shipment_line**       | Invoiced line                 | 127,801  | Nightly    | Points at the lot picked, which may be a repack lot.                                                    |
| **fact_lot_settlement**      | Settlement, version, row type | 27,449   | Nightly    | S = a posted version. R = its reversal. is_current = 1 marks the latest version.                        |
| **fact_settlement_charge**   | Deduction line                | 131,481  | Nightly    | S rows only. Positive = taken from the grower.                                                          |
| **fact_lot_inventory_daily** | Lot on hand per night         | 229,523  | Nightly    | From April 3, 2024. Never add across dates.                                                             |
| **ref_fx_rate**              | Banxico FIX date              | 699      | Nightly    | Pesos per dollar. Banking days only.                                                                    |
| **agg_grower_month**         | Grower row per month          | 850      | Stopped    | January 2024 to January 2025 only.                                                                      |
| **etl_load_audit**           | Procedure run                 | 10,002   | Every run  | Load log.                                                                                               |

##### Rules for joining and adding

- Join on the \_key columns. Only eight joins are enforced by the database. The rest are by design (dashed on the ERD), so use a left join and look for gaps when you build something new.

- Group growers by grower_id, never by grower_key or name. One grower has several keys, and older rows keep older names.

- A key of -1 means the code was not found at load. No fact row has one today.

- Season runs October to September and is named for the year it ends in. Season 2026 is October 2025 to September 2026. Weeks run Monday to Sunday.

- Amounts are US dollars unless the name ends in \_mxn. Gross sales are already net of customer credits. Net return = gross sales less total charges.

- Joining a settlement to its charges repeats the settlement row once per charge line. Total cartons and sales before you join.

- dim_grower holds tax IDs, bank account numbers and mobile numbers. Leave them out of reports.

##### Entity relationship diagram: schema mart, 16 tables and 2 views

(picture: Entity relationship diagram of all 16 tables and 2 views in schema mart, with every column, key and join)

#### 3. From truck arrival to grower paid

(picture: Business process diagram in lanes by role, from booking the appointment to paying the grower. Approvals are in amber.)

##### Who does each step

Step numbers match the diagram. All of this happens in PackTrak. The mart picks it up the next morning.

| **Step**  | **Who**                      | **What happens**                                                                                                                                             | **What PackTrak shows**                                                                                                   |
|-----------|------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------|
| **1-2**   | Dispatch, dock clerk         | Books the truck. On arrival, checks the bill of lading and customs entry number against the booking. Valley-grown fruit has no entry.                        | If papers cannot be fixed or the load is hot, the truck is refused and the receipt is cancelled (X). Two or three a week. |
| **3-4**   | Dock crew                    | Assigns a lot number, one per grower per item, so one truck can be several lots. Unloads, scans pallets, probes three cartons for temperature.               | Receipt goes from open (O) to complete (C) when the last pallet is scanned.                                               |
| **5**     | QC (Sharon)                  | Inspects right after unloading. Not every lot: none under five pallets, about one load in three for growers on the skip program, every load for the rest.    | P pass, C conditional (sell first), F fail. V = void, meaning the inspector keyed the wrong lot.                          |
| **6-7**   | Repack crew (Alexander)      | On a ticket from sales, pulls cartons from one or more lots and dumps the culls. The good cartons become one new RP lot. Some RP lots are run a second time. | Each source lot's share goes by cartons put in, not cartons that came out.                                                |
| **8-9**   | Sales (Evelyn), warehouse    | Takes the order, picks lots, loads and ships. Fruit is sold for the grower's account.                                                                        | Line goes to invoiced (I) the same day.                                                                                   |
| **10**    | Sales (Evelyn)               | Agrees credits on claims. These can move up or down for weeks.                                                                                               | One running credit per shipment line.                                                                                     |
| **11-14** | Grower settlements (Barbara) | When a lot is sold out or dumped, reviews the draft, checks the freight bill and corrects it. Once approved it posts, and the statement is emailed.          | D draft, A approved, P posted. Only posted versions reach the mart.                                                       |
| **15-17** | AP, controller (Denise)      | AP builds the Friday payment file. Denise releases it at the bank. Peso growers are paid at the Banxico FIX for the settlement date.                         | Payment date is written back.                                                                                             |

##### Where the approvals are

| **Decision**                                 | **Approver**       | **Rule**                                                                                                                                                                                                                        |
|----------------------------------------------|--------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Customer credit**                          | Evelyn, or Denise  | Evelyn up to \$2,500 a line. Denise above that.                                                                                                                                                                                 |
| **Settlement, first version**                | Barbara, or Denise | Since August 1, 2026, Denise approves only when the net return is over \$25,000. Below that Barbara reviews and it posts on her approval. The statement then reads "auto-post". Before that date she approved every settlement. |
| **Restatement, any version after the first** | Denise             | Always, whatever the amount.                                                                                                                                                                                                    |
| **Payment**                                  | Denise             | Releases the Friday file at the bank.                                                                                                                                                                                           |

Both sample statements fit this rule. LS-44175 is \$2,288.20 and shows "B. Jackson / auto-post". LS-43999 version 2 is under \$25,000 but is a restatement, and shows "B. Jackson / D. Johnston".

**The mart does not record who approved anything, or when.** That evidence is in PackTrak and on the statement. Customer credits over \$2,500 can be found in fact_shipment_line.credit_amt, but only at today's amount.

##### Rules that drive the numbers

- **Commission** is the contract rate on the day the truck was received, even if the lot settles in the next season. Contracts renew October 1.

- **Repack labor** is charged to the grower once. If the fruit is run again, the company absorbs it.

- **Restatements** keep the settlement number and add a version. The old version is backed out and the new one posted, both dated the day of the restatement. If more is owed it goes in the next pay run. If the grower was overpaid, it comes out of his next settlement.

#### 4. How the mart loads

(picture: Load process flow: SQL Agent jobs in time order, steps in each job, sources, and what happens when a step fails)

##### What happens when a step fails

The server runs on UTC, so the jobs start an hour earlier by the wall clock in winter. Jobs start by the clock, not when the previous one finishes.

| **If this fails**                                             | **What happens that night**                                                                                     | **Does it fix itself?**                                                                                           |
|---------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------|
| **Stage**                                                     | Retried once, then the job fails. Dimensions and facts still run, on whatever is in staging.                    | Yes, if the next run works. Most extracts reach back three days.                                                  |
| **A dimension step**                                          | The remaining dimension steps are skipped. Facts still run. Lots not yet in dim_lot are left out of every fact. | Yes, next night.                                                                                                  |
| **Fact steps 1 to 4 (receipt, shipment, settlement, charge)** | The next step runs anyway. If step 5 works, **the job reports success and no email goes out.**                  | Yes, within three days. After that, rows can be lost for good unless PackTrak touches them again.                 |
| **Fact step 5 (inventory)**                                   | The job fails.                                                                                                  | No. That night's picture cannot be rebuilt. None is missing so far: all 923 nights since April 3, 2024 are there. |
| **FIX rate**                                                  | Retried three times, then the job fails.                                                                        | Yes. The file carries the last five rates.                                                                        |
| **Sunday repack bridge**                                      | The job goes on and can report success. The table is emptied before it is refilled, so it can be left empty.    | Not until the next Sunday, unless someone reruns it.                                                              |
| **Power BI refresh**                                          | Retried twice. It runs whether or not the loads worked.                                                         | Yes, next morning.                                                                                                |

**Who hears about it.** Failure emails go to the mailbox of the developer who left on October 2, 2026. Nobody else is on the alert.

##### How to check a night

A "Succeeded" job history does not prove the facts loaded. The load log does. A finished run is marked S. The procedures have no step that marks a run F, so a failed run stays at R with no end time. Nine of 10,002 runs look like that. The profile does not show which. This lists them, plus any zero-row settlement or shipment runs worth a look:

[TABLE]

For items, customers, lots and shipments, rows_inserted counts inserts and updates together and rows_updated is blank.

##### Recent record

All jobs succeeded every day from September 29 to October 12, 2026. On October 5 staging ran long and ended at 07:22, after the dimension job had started at 07:15 and finished at 07:20. Any rows missed that night would have been picked up the next night.

The Sunday bridge load was part of the nightly run until April 19, 2026, when it was moved because it was slow. On Sundays it runs after the facts. Repack tickets closed since the last Sunday have no bridge rows yet.

#### 5. Are all received lots there?

**Not in the receipts table.** The complete list is dim_lot with lot_type = 'R'. It takes every receipt PackTrak marks complete, inspected or not. fact_lot_receipt does not.

| **Count on October 12, 2026**             | **Lots**  |
|-------------------------------------------|-----------|
| Received lots in dim_lot                  | 24,845    |
| Received lots in fact_lot_receipt         | 21,469    |
| **Missing from fact_lot_receipt (13.6%)** | **3,376** |

**Which ones.** Lots with no QC inspection (under five pallets, or a skip-program grower's turn off) and lots whose inspection was voided. Lot 2609-34297 is one: three pallets, so never inspected.

**Why.** On March 10, 2025 a filter was added to leave out voided inspections. As written, it also drops any lot with no inspection at all. Lots loaded before that stayed, including 2,573 with no result. Spread over the period since, the gap is roughly one lot in four. That is an estimate that assumes even volume. The query gives exact counts by month (UTC):

[TABLE]

**What it does not affect.** Shipments, inventory and settlements join to dim_lot, so the missing lots are in all three. 24,311 lots are marked settled in dim_lot and there are 24,311 settlement numbers, LS-20001 to LS-44311 with no gaps. Grower returns and deductions are therefore not short because of this.

**Never in the mart by design:** refused trucks, lots still unloading at the overnight extract (they arrive the next night), and anything received before January 2, 2024.

**What the mart cannot prove.** That dim_lot itself holds every PackTrak receipt. For that, agree a PackTrak count of completed receipts (status C) to dim_lot for the test period. Start from PackTrak, because a lot the load never saw leaves no trace here.

#### 6. Returns and deductions for a month

There are two right answers, and they differ only by restatements. 1,459 of 24,311 settlements (6%) have been restated at least once.

|                        | **(i) As posted in the month**                                                                    | **(ii) As it stands today**                                             |
|------------------------|---------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------|
| **Use it for**         | Agreeing to the general ledger by settlement date                                                 | What the growers in that month have earned, with every later correction |
| **Table**              | fact_lot_settlement                                                                               | fact_lot_settlement                                                     |
| **Rows**               | **All of them.** Both S and R. No filter on is_current.                                           | is_current = 1 only                                                     |
| **Month comes from**   | settle_date_key on each row                                                                       | settle_date_key on the version 1 S row of the same settlement           |
| **Net return**         | Sum net_return_amt. Reversals are already negative.                                               | Sum net_return_amt                                                      |
| **Deductions by type** | Each row's charge lines. For an R row, take the lines of the S row it reverses and flip the sign. | Charge lines of the current row                                         |
| **Can it change?**     | No, once the month's last day has loaded                                                          | Yes, with every restatement. Keep the run date.                         |

**Why they differ, on settlement LS-43999.** It posted in September and was restated in October, when a customer claim came down by \$840.00.

| **LS-43999, US dollars**                     | **September 2026** | **October 2026**                | **Both months** |
|----------------------------------------------|--------------------|---------------------------------|-----------------|
| \(i\) As posted: net return                  | 18,780.58          | -18,780.58 + 19,536.58 = 756.00 | 19,536.58       |
| \(i\) As posted: commission                  | 2,457.62           | -2,457.62 + 2,541.62 = 84.00    | 2,541.62        |
| \(ii\) Today: net return                     | 19,536.58          | 0.00                            | 19,536.58       |
| \(ii\) Today: commission                     | 2,541.62           | 0.00                            | 2,541.62        |
| Grower Returns report (v_settlement_current) | 0.00               | 19,536.58                       | 19,536.58       |

**The Grower Returns report is a third view.** It shows the latest version under the latest version's own date. The lot drops out of September and lands whole in October. By month, that will not match the ledger whenever something was restated. This is read from the view. The report file itself was not reviewed.

To reconcile (i) to (ii) for a month: add restatements posted later on lots first settled in that month, and take off restatements posted in that month on lots first settled earlier. Over all months together, (i) and (ii) must be equal, and the sum of the charge lines must equal total_charges_amt. Both are useful checks.

[TABLE]

[TABLE]

For net return, gross sales and total deductions, use the same WHERE clauses without the two charge joins.

##### Before agreeing to the ledger

- **Two settlements have a version 3 but no version 2 in the mart.** Version 1 was reversed and version 3 posted, so today's figures hold, but the month version 2 was dated in may not match the ledger. The cause is not known. To find them: version 3 S rows with no version 2 S row for the same settlement_no.

- **Reversal rows only started with a load change on November 20, 2024.** We cannot tell how earlier restatements were treated. Agree months before that to the ledger before relying on them.

- **Payments are not in the mart.** paid_date_key is the pay run date. A restated version carries the full net return, not the difference paid.

#### 7. Two lots traced to the statement

##### Lot 2608-33927: LS-43999 version 2, Huertas Palo Blanco (G-0101)

Persian limes, received in McAllen, repacked twice, restated once. lot_key 27827.

| **Step**                          | **Where in the mart**                                                                                                   | **Mart**                            | **Statement**             | **Agrees**                       |
|-----------------------------------|-------------------------------------------------------------------------------------------------------------------------|-------------------------------------|---------------------------|----------------------------------|
| **Received**                      | fact_lot_receipt: receipt_ts, cartons                                                                                   | 08/19/2026 02:38 UTC, 1,080 cartons | 08/18/2026 9:38 PM, 1,080 | Yes, after converting (a)        |
| **Shipped from the lot**          | fact_shipment_line, lot_key 27827: 320 x 24.50, 216 x 25.00, 160 x 23.75, 84 x 22.00                                    | 780 cartons, 18,888.00              | 18,888.00                 | Yes                              |
| **Via RP2608-3935**               | Bridge: 300 of 400 cartons in = 0.75. Lot sold for 4,680.00 + 3,060.00 = 7,740.00                                       | x 0.75 = 5,805.00                   | 5,805.00, 75%             | Yes                              |
| **Via RP2609-3962**               | Bridge: 76 of 190 cartons came from RP2608-3935 = 0.40. 0.75 x 0.40 = 0.30. Lot sold for 2,268.00 + 1,476.00 = 3,744.00 | x 0.30 = 1,123.20                   | 1,123.20, 30%             | Yes                              |
| **Customer credit**               | credit_amt on SH380261                                                                                                  | -400.00                             | (400.00)                  | Yes (b)                          |
| **Gross sales**                   | gross_sales_amt, version 2 S row (key 27388)                                                                            | 25,416.20                           | 25,416.20                 | Yes                              |
| **Commission**                    | Charge COMM: 10% of 25,416.20                                                                                           | 2,541.62                            | 2,541.62, 10.00%          | Yes (c)                          |
| **Freight; crossing; inspection** | Charges FRT, XING, INSP                                                                                                 | 2,150.00; 385.00; 95.00             | Same                      | Yes                              |
| **Cooling; repack labor**         | COOL 1,080 cartons at 0.35; REPK 300 cartons at 1.10                                                                    | 378.00; 330.00                      | Same                      | Yes (d)                          |
| **Total deductions**              | total_charges_amt = sum of the lines                                                                                    | 5,879.62                            | 5,879.62                  | Yes                              |
| **Net return**                    | net_return_amt                                                                                                          | 19,536.58                           | 19,536.58                 | Yes                              |
| **Net return, pesos**             | net_return_mxn, at FIX 18.2197                                                                                          | 355,950.63                          | 357,189.25 at 18.2831     | **No (e)**                       |
| **Version 1, pesos**              | Version 1 S row, at FIX 18.2059                                                                                         | 341,917.36                          | 341,134.21 at 18.1642     | **No (e)**                       |
| **Additional due**                | Version 2 less version 1: 19,536.58 - 18,780.58                                                                         | 756.00                              | 756.00; MXN 13,822.02     | Yes in dollars. Pesos not stored |
| **Paid**                          | paid_date_key, version 2                                                                                                | 10/09/2026                          | Fri 10/09/2026            | Yes                              |

- **(a)** 02:38 UTC is 9:38 PM Central the day before. The mart dates this lot August 19. The statement is right.

- **(b)** The credit was \$1,240.00 when version 1 posted. It was overwritten with \$400.00 on October 7, so the old amount is no longer in the shipment table. The \$840.00 cut, less 10% commission, is the \$756.00.

- **(c)** v_settlement_current shows 11% for this settlement. That is the contract that began October 1, 2026. The lot was received on August 18 under 10%, and 10% was charged. grower_key on the version 2 row (166) has the same problem. The receipt's key (124) is right.

- **(d)** 300 is the first repack only. The second run is not charged, as the policy says.

- **(e)** The load used the FIX of October 5 for a settlement dated October 6, and of September 21 for September 22. The right rates arrived about two hours later. With the October 6 rate, 19,536.58 x 18.2831 = 357,189.25, which is the statement.

- **Cartons.** 780 shipped from the lot, plus its share of the repacked cartons sold (225 + 54), is 1,059. The other 21 are its share of the culls.

- **traced_sales_amt is 24,293.00, which is 1,123.20 below gross sales.** That is exactly the second repack, which the load does not follow. It is not missing revenue.

The three settlement rows net out: version 1 18,780.58, its reversal -18,780.58 dated October 6, version 2 19,536.58.

##### Lot 2609-34297: LS-44175 version 1, Productores de Tres Ríos (G-0168)

Jalapeños, three pallets, no repack, no restatement. lot_key 28288.

| **Step**                       | **Where in the mart**                                                               | **Mart**                          | **Statement**           | **Agrees**            |
|--------------------------------|-------------------------------------------------------------------------------------|-----------------------------------|-------------------------|-----------------------|
| **Received**                   | **No row in fact_lot_receipt** (f). dim_lot.opened_ts; cartons from cartons_settled | 09/10/2026 20:12 UTC, 180 cartons | 09/10/2026 3:12 PM, 180 | Yes, after converting |
| **Shipped**                    | fact_shipment_line: 120 x 18.25, 60 x 17.50                                         | 2,190.00 + 1,050.00 = 3,240.00    | 3,240.00                | Yes                   |
| **Gross sales**                | gross_sales_amt (key 27291). No credits                                             | 3,240.00                          | 3,240.00                | Yes                   |
| **Commission**                 | Charge COMM: 12% of 3,240.00                                                        | 388.80                            | 388.80, 12.00%          | Yes                   |
| **Freight; crossing; cooling** | FRT; XING; COOL 180 cartons at 0.35                                                 | 360.00; 140.00; 63.00             | Same                    | Yes                   |
| **Total deductions**           | total_charges_amt                                                                   | 951.80                            | 951.80                  | Yes                   |
| **Net return**                 | net_return_amt. Paid in dollars, so no FIX                                          | 2,288.20                          | 2,288.20                | Yes                   |
| **Paid**                       | paid_date_key                                                                       | 10/09/2026                        | Fri 10/09/2026          | Yes                   |

- **(f)** Three pallets is under the five-pallet minimum, so QC did not inspect it, and the receipt load dropped it (section 5). There is no inspection charge for the same reason. Every dollar amount agrees. The customs entry number, net weight and temperature are only in PackTrak.

#### 8. The six first reports

Everything here is read-only. Keep the SQL in your own files or in the Power BI query. Do not add views to the mart for now. The code in this document has not been run on LG-SQL02. Its logic was checked against the rows for the two traced lots.

##### 1. Lots and cartons received by week and region, last season against the one before (Alexander)

| **Start from** | dim_lot, not fact_lot_receipt or v_dock_receipts. Season 2025 is complete only until March, season 2026 is short throughout, so the receipts table would show a false drop. |
|----------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Filter**     | lot_type = 'R' and season_year IN (2025, 2026). As of October 2026 we are in season 2027.                                                                                   |
| **Measure**    | COUNT(\*) for lots. For cartons, the first that exists: receipt, current settlement, first inventory snapshot.                                                              |
| **Watch for**  | Group by season_year, then week_start_date. The week of October 1 is split between seasons. For a recent unsettled lot, the snapshot misses cartons shipped the same night. |

[TABLE]

##### 2. Commission as a percent of sales, by grower and settlement month (Denise)

| **Start from** | fact_lot_settlement, **not v_settlement_current**. The view's percent is wrong for lots received before a contract change and settled after it, which happens every October. Multiplying it by sales gives a commission nobody charged. |
|----------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Joins**      | To its own S row, then fact_settlement_charge, as in the as-posted query in section 6.                                                                                                                                                  |
| **Filter**     | charge_cd = 'COMM'. No filter on is_current, so the months agree to Denise's ledger.                                                                                                                                                    |
| **Measure**    | Signed charge_amt divided by SUM(gross_sales_amt). There is one COMM line per version, so this join does not repeat rows.                                                                                                               |
| **Watch for**  | Group by grower_id and month_key. Sales are net of credits. A month with only a restatement can have small or negative sales.                                                                                                           |

[TABLE]


… (the rest is in the original file)
