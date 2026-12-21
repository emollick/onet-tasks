# Mart table notes - storage reporting

Thuy Santiago, Data & Reporting. Last touched 4/29/2026 (charge codes, upload layout).

`cbts_mart.db` is the nightly SQLite copy of the mart. The copy in this folder is from Sunday night, 5/3/2026, so it has April complete plus the first couple of days of May.

## Facts

### fact_pipe_movement
One row per ticket line, customer / yard / item. Everything that changes what is on the ground.

| column | notes |
|---|---|
| movement_sk | assigned in load order. Some tickets get keyed a day or two late, so it is not strictly in date order |
| movement_date_key | YYYYMMDD, the day the pipe physically moved. Use this one, not load_ts |
| customer_sk, yard_sk, item_sk | keys to the dims. customer_sk is the version in force on the movement date |
| movement_type | see below |
| ticket_no | yard ticket. The two halves of a yard transfer share one ticket number |
| reference | customer PO / AFE / work order |
| joints, footage, net_tons | signed: in is positive, out is negative. net_tons = footage x lb/ft / 2000, to 3 places |
| void_flag | Y = ticket was voided in the yard system (keyed twice, wrong customer). Leave these out |

Movement types:

| type | meaning | sign |
|---|---|---|
| OPB | balance carried over when the mart was started, dated 12/31/2022. No earlier receipt date was kept, so 12/31/2022 is the receipt date for this pipe | + |
| RCV | receipt, truck or rail | + |
| REL | release / load-out | - |
| TRO | transfer out to another of our yards | - |
| TRI | transfer in from another of our yards, always same day and same tons as its TRO | + |
| ADJ | recount adjustment | + or - |

### fact_month_end_inventory
Balance on the ground at close of the last day of each month, customer / yard / item. Built from the non-void movements. Only items with a balance have a row; an item that has gone to zero has no row for that month.

## Dims

**dim_customer** is type 2. A name or rate change closes the old row (valid_to) and opens a new customer_sk. `customer_no` is the one that stays put, so that is what to group on across time. `storage_rate` is the flat $/ton/month. `bill_storage` = N is our own house stock.

**dim_item** one row per item_no. `lb_per_ft` is nominal weight with coupling.

**dim_yard** 01 Sheldon Road, 02 Beaumont Highway, 03 Hempstead Road.

**dim_date** 12/31/2022 to 12/31/2026.

**dim_charge_code** charge codes as set up in Sage, with unit of measure and GL account. The aged storage codes (STG210, STG220, STG230, STG290) went in 4/27/2026.

## Sage upload layout

Sage reads the file by column position. Header row, then one line per customer / yard / charge code, sorted in that order. No zero-amount lines.

| # | column | flat storage (STG100) | aged storage (STG210 / 220 / 230) | yard minimum (STG290) |
|---|---|---|---|---|
| 1 | BATCH | STG + YYYYMM | same | same |
| 2 | LINE | 1, 2, 3 ... through the whole file | same | same |
| 3 | CUSTNO | customer_no | same | same |
| 4 | INVDATE | last day of billing month, MM/DD/YYYY | same | same |
| 5 | CHGCODE | STG100 | by tier | STG290 |
| 6 | YARD | yard_code, 2 digits | same | same |
| 7 | QTY | month-end tons, 3 places | ton-days billed in that tier, 3 places | 1.000 |
| 8 | UOM | from dim_charge_code | same | same |
| 9 | RATE | $/ton/month, 4 places | $/ton/month for that tier, 4 places | same as AMOUNT, 4 places |
| 10 | AMOUNT | 2 places | 2 places | the top-up only, 2 places |
| 11 | GLACCT | from dim_charge_code | same | same |
| 12 | DESCR | charge_desc + MON YYYY, 40 characters max | same | same |

Sage does not recompute QTY x RATE, it takes AMOUNT as given.
