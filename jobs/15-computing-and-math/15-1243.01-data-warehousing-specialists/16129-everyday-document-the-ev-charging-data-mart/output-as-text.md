# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## mart\_data\_dictionary\_2026.xlsx

[Open the file](output/mart_data_dictionary_2026.xlsx) · Excel workbook, 36 KB

**Sheet: Tables**

| Table | Type | One row is | What it is for | Comes from | Loaded | Primary key | Rows (as of 5/12/2026) |
|---|---|---|---|---|---|---|---|
| bridge\_site\_utility | Bridge | One site on one utility account | Split a utility bill between the sites on that account. A site can have two meters and one meter can feed two sites. | Elijah's utility sheet | Nightly, overwritten | site\_cd, utility\_acct\_key | 30 |
| dim\_date | Dimension | One calendar day | Group anything by month, quarter, weekday | Script. Covers 2023 through 2027 | Once. Needs extending before 2028 | date\_key | 1826 |
| dim\_driver | Dimension | One app account, plus row 0 for drivers with no account | Split residents from guests and walk-ups | CPMS (the charge point management system, the network software the chargers talk to) | Nightly, overwritten | driver\_key | 5994 |
| dim\_fault\_code | Dimension | One kind of fault a charger can report | Look up what a fault means, whether it takes the port down, and whether we are held to it | Yasmin's list | By hand, when she adds one | fault\_key | 13 |
| dim\_host | Dimension | One host: the owner, HOA or garage operator we have an agreement with and pay | Who we pay. Was dim\_owner. | Host register (Kimberly's Google Sheet) | Nightly, overwritten | host\_key | 27 |
| dim\_host\_agreement | Dimension | One signed agreement for one site. A renewal is a new row. | What share each host gets, on what basis, and the dates it applied | Host register | Nightly, overwritten | agreement\_key | 45 |
| dim\_port | Dimension | One port, meaning one plug. A charger with two cables is two ports. | Look up make, power and status of a port. Was dim\_charger. | CPMS + asset list (Yasmin) | Nightly, overwritten | port\_key | 224 |
| dim\_price\_plan | Dimension | One price plan between two dates. A price change is a new row. | What drivers were charged and when | CPMS tariffs | Nightly, versioned | price\_plan\_key | 11 |
| dim\_site | Dimension | One version of one site. A change of host, site name or access type starts a new row. | Where the chargers are and who the host was on any given day | Host register | Nightly, versioned | site\_key | 45 |
| dim\_utility\_account | Dimension | One electric meter that we hold the account for | Link utility bills to sites | Elijah's utility sheet | Nightly, overwritten | utility\_acct\_key | 29 |
| etl\_batch | Load log | One run of one load job | Check whether last night's load worked | The load jobs themselves | Every run | batch\_id | 572 |
| fact\_fault\_event | Fact | One fault on one port, from when it opened to when it cleared | What broke, how long it took, and how it was fixed. For uptime use fact\_port\_day. | CPMS fault log | Nightly, last 35 days reloaded plus anything still open | fault\_event\_key | 3981 |
| fact\_host\_statement | Fact | One statement: one site for one month. A voided statement and its reissue are two rows. | What we owe each host and how we got there. Leave out status V in any total. | Built from sessions, bills and agreements. Adjustments by hand (Kimberly). | Monthly, run by hand on the 5th business day | statement\_key | 868 |
| fact\_port\_day | Fact | One port on one day | Uptime, and daily use of each port. Starts 2/1/2024. | Built from sessions and faults | Nightly, last 35 days reloaded | date\_key, port\_key | 139900 |
| fact\_session | Fact | One charging session, from plug in to unplug | Usage and revenue. Starts 7/1/2023, when we moved to the current CPMS. | CPMS + Stripe (our card processor, for fees and refunds) | Nightly, last 35 days reloaded | session\_key | 113414 |
| fact\_session\_bak\_202411 | Backup, do not use | Old copy of fact\_session | DO NOT USE. Austin's copy from before the November 2024 rebuild, with the old column names and the promo\_cd column we dropped. Nothing reads it. Not in the Columns tab. | fact\_session | Never | None | Not counted |
| fact\_utility\_bill | Fact | One electric bill for one meter | What electricity cost us | Elijah's bill entry sheet, typed from the PDF bills | Nightly, adds new bills and corrects existing ones | bill\_key | 719 |
| v\_site\_current | View | One site, as it is now | Same columns as dim\_site, current rows only. Use this one when you join on site\_cd. | dim\_site where is\_current = true | Always up to date with dim\_site | None set. site\_key and site\_cd are both one per row. | 38 |

**Sheet: Columns**

| Table | # | Column | Type | Can be blank? | Key | Definition | Example or allowed values | How it is worked out | Personal data? | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| bridge\_site\_utility | 1 | site\_cd | varchar(5) | No | PK (with utility\_acct\_key)<br>Joins to v\_site\_current, not enforced | Site code | VNY02 | From the utility sheet | No | 27 of the 38 sites are here. Sites where the chargers run off the host's own meter have no utility account and no row. HWD01, NOH01 and VNY02 have two rows each. |
| bridge\_site\_utility | 2 | utility\_acct\_key | integer | No | PK (with site\_cd)<br>FK to dim\_utility\_account | Utility account that feeds the site | 6 | Looked up from the utility sheet | No |   |
| bridge\_site\_utility | 3 | alloc\_pct | numeric(5,4) | No |   | Part of this account's bill that the site carries, as a fraction. 1.0000 = all of it. | 0.4000 = 40% | From the utility sheet. Adds up to 1 for each account. | No | Always multiply the bill by this, or a shared bill is counted twice. Only VNY01 and VNY02 share an account, since February 2025.<br>Odd: only today's split is kept, with no dates. Reworking a month from before February 2025 would use the wrong split for the shared account. |
| bridge\_site\_utility | 4 | updated\_ts | timestamptz | No |   | When the row was last loaded | 2026-05-12 02:16 | Set by the nightly load | No | Every row is rewritten every night, so this is the last good load, not the last change. |
| dim\_date | 1 | date\_key | integer | No | PK | Date as a number, yyyymmdd | 20240906 | Pacific date | No | Every date key in the fact tables points here. |
| dim\_date | 2 | cal\_date | date | No | Unique | Calendar date | 2024-09-06 |   | No | Runs 1/1/2023 to 12/31/2027. |
| dim\_date | 3 | day\_of\_week | smallint | No |   | Day number, Monday = 1 | 5 |   | No | Sort day\_name by this. |
| dim\_date | 4 | day\_name | varchar(9) | No |   | Day name | Friday |   | No |   |
| dim\_date | 5 | is\_weekend | boolean | No |   | Saturday or Sunday | true, false |   | No |   |
| dim\_date | 6 | is\_holiday | boolean | No |   | Utility holiday: a holiday on Southern California Edison's time-of-use rates | true, false |   | No | Not our office holidays. 8 a year. |
| dim\_date | 7 | month\_start | date | No |   | First day of the month, use for monthly totals | 2024-09-01 |   | No |   |
| dim\_date | 8 | month\_name | varchar(9) | No |   | Month name | September |   | No | Has no year, so grouping by it mixes years. Group by month\_start. |
| dim\_date | 9 | cal\_quarter | char(6) | No |   | Calendar quarter | 2024Q3 |   | No |   |
| dim\_date | 10 | cal\_year | smallint | No |   | Calendar year | 2024 |   | No |   |
| dim\_date | 11 | utility\_season | char(1) | No |   | Season for electricity rates | H, L | H = June to September, L = October to May | No | See Codes. Confirmed for DWP and SCE only. Nothing in our files says whether BWP and GWP use the same months. |
| dim\_driver | 1 | driver\_key | integer | No | PK | Internal ID for the driver | 0 | Assigned in the mart | No | 0 = no app account. Follows one person around, so treat any list of sessions by driver as personal. |
| dim\_driver | 2 | driver\_ref | char(16) | Yes |   | Scrambled app user ID. It is not a name, but it is always the same for the same person. | 16 letters and numbers | SHA-256 hash of the CPMS app user ID, first 16 characters | Yes | No names or emails of drivers in the mart. Blank only on row 0. |
| dim\_driver | 3 | driver\_type\_cd | char(1) | No |   | Kind of driver | R, G, W, T | From the CPMS | No | See Codes. Today's type only, not what it was at the time of a session. |
| dim\_driver | 4 | home\_site\_cd | varchar(5) | Yes | Joins to v\_site\_current, not enforced | Site code of the building the resident registered from | KTN01 | From the CPMS | Yes | Residents only. Says where a person lives. |
| dim\_driver | 5 | home\_zip3 | char(3) | Yes |   | First 3 digits of home ZIP | 900 | From the CPMS | No | Blank for 1,062 of 5,994. |
| dim\_driver | 6 | signup\_date | date | Yes |   | Date the app account was opened | 2026-03-15 | From the CPMS | No | Some are from before 7/1/2023, when session history starts. |
| dim\_driver | 7 | is\_marketing\_ok | boolean | No |   | Driver said yes to marketing email | true, false | From the CPMS | No |   |
| dim\_driver | 8 | updated\_ts | timestamptz | No |   | When the row was last loaded | 2026-05-12 02:16 | Set by the nightly load | No | Every row is rewritten every night, so this is the last good load, not the last change. |
| dim\_fault\_code | 1 | fault\_key | integer | No | PK | Internal ID for the fault code | 1 | Assigned in the mart | No | 12 of the 13 codes have been used so far. |
| dim\_fault\_code | 2 | fault\_cd | varchar(12) | No | Unique | Short code the charger reports | VANDAL | Yasmin's list | No | 13 codes. This table is the full list, so they are not repeated in Codes.<br>Odd: the list is kept by hand, and a fault whose code is not on it is left out of fact\_fault\_event and the downtime with no warning. A new charger model could bring new codes. |
| dim\_fault\_code | 3 | fault\_desc | varchar(120) | No |   | What the fault is, in words | Vandalism or cable theft | Yasmin's list | No |   |
| dim\_fault\_code | 4 | severity\_cd | char(1) | No |   | How urgent it is | 1, 2, 3 | Yasmin's list | No | See Codes. Not the same as down: use counts\_as\_down for that. |
| dim\_fault\_code | 5 | counts\_as\_down | boolean | No |   | The port cannot charge a car while this fault is open | true, false | Yasmin's list | No | true for 9 of 13. A dead screen or card reader is false, because people can still charge from the app. |
| dim\_fault\_code | 6 | is\_excludable | boolean | No |   | Down time from this fault is not ours to answer for, so it is not held against uptime | true, false | Yasmin's list | No | true for 3 of 13. The rule is vandalism, power off on the host's side or at the utility, and maintenance we planned. If this is changed, only the last 35 days of fact\_port\_day follow. |
| dim\_host | 1 | host\_key | integer | No | PK | Internal ID for the host | 12 | Assigned in the mart | No | Was dim\_owner.owner\_key. Now "host" because we sometimes pay an HOA or a garage operator, not the owner. |
| dim\_host | 2 | host\_no | varchar(8) | No | Unique | Host number from the register | H-0103 | From the host register | No | Was dim\_owner.owner\_no. |
| dim\_host | 3 | legal\_name | varchar(120) | No |   | Legal name on the agreement | Yosemite Drive Investors LLC | From the host register | No |   |
| dim\_host | 4 | dba\_name | varchar(120) | Yes |   | Trading name if different | Eastside Lofts | From the host register | No | Filled in for 6 of 27. |
| dim\_host | 5 | host\_type\_cd | char(2) | No |   | Kind of property | MF, HO, RT, OF, PK | From the host register | No | See Codes |
| dim\_host | 6 | contact\_name | varchar(80) | Yes |   | Person we deal with | Not shown | From the host register | Yes | Blank for 1 host. |
| dim\_host | 7 | contact\_email | varchar(120) | Yes |   | Where emailed statements go | Not shown | From the host register | Yes | Blank for 1 host. There is no mailing address in the mart for the 4 hosts who get theirs by post. |
| dim\_host | 8 | statement\_delivery\_cd | char(1) | No |   | How they get the statement | E, P | From the host register | No | See Codes |
| dim\_host | 9 | onboard\_date | date | No |   | Date added to the register | 2022-07-05 | From the host register | No |   |
| dim\_host | 10 | is\_active | boolean | No |   | Has at least one live site | true, false | Set by the nightly load | No | 25 of 27 are true. |
| dim\_host | 11 | updated\_ts | timestamptz | No |   | When the row was last loaded | 2026-05-12 02:16 | Set by the nightly load | No | Every row is rewritten every night, so this is the last good load, not the last change. |
| dim\_host\_agreement | 1 | agreement\_key | integer | No | PK | Internal ID for the agreement | 17 | Assigned in the mart | No |   |
| dim\_host\_agreement | 2 | agreement\_no | varchar(8) | No | Unique | Agreement number | AG-0101 | From the host register | No |   |
| dim\_host\_agreement | 3 | host\_key | integer | No | FK to dim\_host | Host who signed it | 12 | Looked up from the host register | No |   |
| dim\_host\_agreement | 4 | site\_cd | varchar(5) | No | Joins to v\_site\_current, not enforced | Site it covers | KTN01 | From the host register | No | One site per agreement. A host with two sites has two agreements. |
| dim\_host\_agreement | 5 | share\_basis\_cd | char(1) | No |   | What the host's percentage is applied to | G, N | From the host register | No | See Codes. The amount itself is share\_basis\_amt in fact\_host\_statement. |
| dim\_host\_agreement | 6 | rev\_share\_pct | numeric(5,4) | No |   | Host's percentage, as a fraction | 0.2000 = 20% | From the host register | No | For a past month use rev\_share\_pct in fact\_host\_statement, which is the one that was applied. |
| dim\_host\_agreement | 7 | min\_monthly\_amt | numeric(8,2) | No |   | Least the host gets from the share each month, in dollars. 0 = no minimum. | 75.00 | From the host register | No | If the share comes out lower, we make up the difference. See min\_topup\_amt in fact\_host\_statement. |
| dim\_host\_agreement | 8 | elec\_reimb\_rate | numeric(6,4) | No |   | Dollars per kWh we pay the host back for electricity, where the chargers run off the host's own meter | 0.2200 | From the host register | No | 0 = we hold the utility account and pay the bill ourselves. |
| dim\_host\_agreement | 9 | start\_date | date | No |   | First day the agreement applies | 2022-08-15 | From the host register | No |   |
| dim\_host\_agreement | 10 | end\_date | date | Yes |   | Last day the agreement applies, blank if still running | 2025-12-31 | From the host register | No | A statement uses the agreement in force on the last day of the month, for the whole month. |
| dim\_host\_agreement | 11 | prior\_agreement\_key | integer | Yes | FK to dim\_host\_agreement | Agreement this one replaced at the same site, blank if it is the first | 3 | Looked up from the host register | No | Filled in for 7 of 45. |
| dim\_host\_agreement | 12 | signed\_doc\_ref | varchar(40) | No |   | File name of the signed agreement | HSA\_BUR01\_20230525.pdf | From the host register | No |   |
| dim\_host\_agreement | 13 | updated\_ts | timestamptz | No |   | When the row was last loaded | 2026-05-12 02:16 | Set by the nightly load | No | Every row is rewritten every night, so this is the last good load, not the last change. |
| dim\_port | 1 | port\_key | integer | No | PK | Internal ID for the port | 12 | Assigned in the mart | No | Was dim\_charger.charger\_key. We count ports, never chargers. |
| dim\_port | 2 | port\_id | varchar(8) | No | Unique | Port ID painted on the unit | KTN01-03 | From the CPMS | No | Site code + two-digit position. Was dim\_charger.charger\_id. EGR01-04 is one port, not a range. |
| dim\_port | 3 | site\_cd | varchar(5) | No | Joins to v\_site\_current, not enforced | Site the port is at | KTN01 | From the CPMS | No | Join to v\_site\_current. Joining to dim\_site on site\_cd repeats ports at any site with more than one version. |
| dim\_port | 4 | make\_model | varchar(60) | No |   | Manufacturer and model | ChargePoint CPF50 | From the CPMS | No |   |
| dim\_port | 5 | serial\_no | varchar(24) | No |   | Manufacturer serial number | AM23102972 | From Yasmin's asset list | No |   |
| dim\_port | 6 | level\_cd | char(2) | No |   | Charging level. Level 2 takes hours, DC is fast charging. | L2, DC | From the CPMS | No | See Codes |

… (143 more rows in the original file)

**Sheet: Joins**

| From table | From column | To table | To column | How many | Enforced by the database? | Notes |
|---|---|---|---|---|---|---|
| bridge\_site\_utility | site\_cd | v\_site\_current | site\_cd | Many rows to one site | No | Multiply the bill by alloc\_pct |
| bridge\_site\_utility | utility\_acct\_key | dim\_utility\_account | utility\_acct\_key | Many rows to one account | Yes | Two rows only for the account VNY01 and VNY02 share |
| dim\_driver | home\_site\_cd | v\_site\_current | site\_cd | Many drivers to one site, can be blank | No | Residents only |
| dim\_host\_agreement | host\_key | dim\_host | host\_key | Many agreements to one host | Yes |   |
| dim\_host\_agreement | site\_cd | v\_site\_current | site\_cd | Many agreements to one site | No | One after another, not at the same time |
| dim\_host\_agreement | prior\_agreement\_key | dim\_host\_agreement | agreement\_key | Many agreements to one earlier agreement, can be blank | Yes | Joins the table to itself. So far never more than one per earlier agreement. |
| dim\_port | site\_cd | v\_site\_current | site\_cd | Many ports to one site | No | Not to dim\_site, where site\_cd repeats |
| dim\_site | host\_key | dim\_host | host\_key | Many sites to one host | Yes | Same for host\_key in v\_site\_current |
| fact\_fault\_event | port\_key | dim\_port | port\_key | Many faults to one port | Yes |   |
| fact\_fault\_event | site\_key | dim\_site | site\_key | Many faults to one site version | Yes | Site as it was the day the fault opened |
| fact\_fault\_event | fault\_key | dim\_fault\_code | fault\_key | Many faults to one fault code | Yes |   |
| fact\_fault\_event | opened\_date\_key | dim\_date | date\_key | Many faults to one day | Yes |   |
| fact\_fault\_event | cleared\_date\_key | dim\_date | date\_key | Many faults to one day, can be blank | Yes | Blank while the fault is open, so use a left join |
| fact\_fault\_event | batch\_id | etl\_batch | batch\_id | Many faults to one load run | No |   |
| fact\_host\_statement | month\_date\_key | dim\_date | date\_key | Many statements to one day | Yes | Always the first of the month |
| fact\_host\_statement | host\_key | dim\_host | host\_key | Many statements to one host | Yes |   |
| fact\_host\_statement | site\_key | dim\_site | site\_key | Many statements to one site version | Yes | Site as it was on the last day of the month |
| fact\_host\_statement | agreement\_key | dim\_host\_agreement | agreement\_key | Many statements to one agreement | Yes |   |
| fact\_port\_day | date\_key | dim\_date | date\_key | Many port days to one day | No | Foreign key dropped January 2025 to speed up the load. Austin says the values are all good. |
| fact\_port\_day | port\_key | dim\_port | port\_key | Many port days to one port | No | Foreign key dropped January 2025, as above |
| fact\_port\_day | site\_key | dim\_site | site\_key | Many port days to one site version | No | Foreign key dropped January 2025, as above. Site as it was that day. |
| fact\_port\_day | batch\_id | etl\_batch | batch\_id | Many port days to one load run | No |   |
| fact\_session | port\_key | dim\_port | port\_key | Many sessions to one port | Yes |   |
| fact\_session | site\_key | dim\_site | site\_key | Many sessions to one site version | Yes | Site as it was the day the session started |
| fact\_session | driver\_key | dim\_driver | driver\_key | Many sessions to one driver | Yes | All walk-ups go to driver 0 |
| fact\_session | price\_plan\_key | dim\_price\_plan | price\_plan\_key | Many sessions to one price plan version | Yes |   |
| fact\_session | start\_date\_key | dim\_date | date\_key | Many sessions to one day | Yes | Use this one to match fact\_port\_day |
| fact\_session | end\_date\_key | dim\_date | date\_key | Many sessions to one day | Yes | Use this one to match host statements. Power BI keeps only one of the two date joins active at a time. |
| fact\_session | batch\_id | etl\_batch | batch\_id | Many sessions to one load run | No |   |
| fact\_utility\_bill | utility\_acct\_key | dim\_utility\_account | utility\_acct\_key | Many bills to one account | Yes |   |
| fact\_utility\_bill | period\_start\_date\_key | dim\_date | date\_key | Many bills to one day | Yes |   |
| fact\_utility\_bill | period\_end\_date\_key | dim\_date | date\_key | Many bills to one day | Yes | Use this one to match host statements |
| fact\_utility\_bill | bill\_date\_key | dim\_date | date\_key | Many bills to one day | Yes |   |

**Sheet: Codes**

| Column | Code | Meaning | Notes |
|---|---|---|---|
| host\_type\_cd | MF | Multifamily, rental |   |
| host\_type\_cd | HO | Homeowners association |   |
| host\_type\_cd | RT | Retail |   |
| host\_type\_cd | OF | Office or medical office |   |
| host\_type\_cd | PK | Parking operator |   |
| statement\_delivery\_cd | E | Email |   |
| statement\_delivery\_cd | P | Post |   |
| utility\_cd | DWP | Los Angeles Department of Water and Power |   |
| utility\_cd | SCE | Southern California Edison |   |
| utility\_cd | BWP | Burbank Water and Power |   |
| utility\_cd | GWP | Glendale Water and Power |   |
| access\_type\_cd | R | Residents only |   |
| access\_type\_cd | G | Residents and their guests (gate code) |   |
| access\_type\_cd | P | Public, anyone can park and charge |   |
| level\_cd | L2 | Level 2, 208/240 V AC |   |
| level\_cd | DC | DC fast charging |   |
| connector\_cd | J1772 | J1772, standard Level 2 plug |   |
| connector\_cd | CCS | CCS1, DC fast |   |
| connector\_cd | CHAdeMO | CHAdeMO, DC fast, older Nissan/Mitsubishi | We had one, at NOH01, retired 9/30/2025 |
| connector\_cd | NACS | NACS / J3400 (Tesla style), L2 or DC |   |
| port\_status\_cd | A | Active |   |
| port\_status\_cd | S | Suspended, off for now but not removed | No new sessions, still gets a row every day in fact\_port\_day |
| port\_status\_cd | R | Retired, removed | retired\_date is filled in |
| driver\_type\_cd | R | Resident of a host building |   |
| driver\_type\_cd | G | Guest, has the app but is not a registered resident |   |
| driver\_type\_cd | W | Walk-up, no app account | driver\_key 0 only |
| driver\_type\_cd | T | Staff test account |   |
| share\_basis\_cd | G | Gross: host share is a % of gross revenue |   |
| share\_basis\_cd | N | Net: host share is a % of what is left after card fees and electricity |   |
| severity\_cd | 1 | Safety or hardware, send someone same day |   |
| severity\_cd | 2 | Port unusable, fix within 2 business days |   |
| severity\_cd | 3 | Minor or planned |   |
| payment\_method\_cd | AP | App wallet (card on file) |   |
| payment\_method\_cd | CC | Card at the reader |   |
| payment\_method\_cd | RF | RFID badge, billed to the building monthly | No card fee. GLN02 only so far. |
| payment\_method\_cd | NA | No payment, free or test session |   |
| stop\_reason\_cd | LOCAL | Driver pressed stop or tapped card |   |
| stop\_reason\_cd | EVDISC | Driver unplugged |   |
| stop\_reason\_cd | REMOTE | Stopped from the app or by us |   |
| stop\_reason\_cd | PWRLOSS | Power lost |   |
| stop\_reason\_cd | EVFAULT | Car would not accept charge |   |
| stop\_reason\_cd | UNK | Unknown | Old charger software, none after Feb 2024 |
| resolution\_cd | SR | Self recovered |   |
| resolution\_cd | RS | Remote reset |   |
| resolution\_cd | RR | Repaired on site |   |
| resolution\_cd | RP | Part or whole unit replaced |   |
| resolution\_cd | PM | Planned maintenance finished |   |
| resolution\_cd | HP | Host or utility restored power |   |
| statement\_status\_cd | D | Draft |   |
| statement\_status\_cd | I | Issued to host, not paid yet |   |
| statement\_status\_cd | P | Paid |   |
| statement\_status\_cd | V | Void, replaced by a reissue | Leave out of any total |
| batch\_status\_cd | R | Running | Only seen while a job is running |
| batch\_status\_cd | S | Succeeded |   |
| batch\_status\_cd | F | Failed | finished\_ts and rows\_loaded stay blank |
| utility\_season | H | High season, June to September |   |
| utility\_season | L | Low season, October to May |   |

## mart\_erd\_20260512.pdf

[Open the file](output/mart_erd_20260512.pdf) · PDF, 55 KB

```
dim_price_plan
One row = one version of a plan
PK
price_plan_key
UQ
plan_cd + eff_from
dim_driver
One row = one app account
PK
driver_key
(FK) home_site_cd
blank ok
etl_batch
One row = one run of a load job
PK
batch_id
dim_fault_code
One row = one kind of fault
PK
fault_key
UQ
fault_cd
fact_session
One row = one charging session
PK
session_key
UQ
cpms_session_id
FK
price_plan_key
FK
driver_key
FK
start_date_key
FK
end_date_key
FK
port_key
FK
site_key
(FK) batch_id
fact_port_day
One row = one port on one day
PK (FK)
date_key
PK (FK)
port_key
(FK)
site_key
(FK)
batch_id
fact_fault_event
One row = one fault on one port
PK
fault_event_key
FK
opened_date_key
FK
cleared_date_key
blank ok
FK
port_key
FK
site_key
FK
fault_key
(FK) batch_id
dim_date
One row = one calendar day
PK
date_key
UQ
cal_date
dim_port
One row = one port (one plug)
PK
port_key
UQ
port_id
(FK) site_cd
v_site_current
One row = one site, as it is now
site_cd
dim_site
One row = one version of a site
PK
site_key
UQ
site_cd + eff_from
FK
host_key
fact_utility_bill
One row = one bill for one meter
PK
bill_key
FK
utility_acct_key
FK
period_start_date_key
FK
period_end_date_key
FK
bill_date_key
UQ
utility_acct_key +
period_end_date_key 
fact_host_statement
One row = one site, one month
PK
statement_key
UQ
statement_no
FK
month_date_key
FK
site_key
FK
agreement_key
FK
host_key
dim_utility_account
One row = one meter we pay for
PK
utility_acct_key
UQ
meter_no
bridge_site_utility
One row = one site on one account
PK FK
utility_acct_key
PK (FK)
site_cd
dim_host_agreement
One row = one signed agreement
PK
agreement_key
UQ
agreement_no
FK
prior_agreement_key blank ok
FK
host_key
(FK) site_cd
dim_host
One row = one host we pay
PK
host_key
UQ
host_no
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
Mart tables and how they join
From the 5/12/2026 schema dump. Keys only, see the data dictionary for every column.
Reading the lines
1
Forked end = many. Bar with a 1 = one.
Dot = lines meet and go to the same key. No dot = they just cross.
Dashed = the join works, but the database does not enforce it.
blank ok
The key can be empty. Use a left join to keep those rows.
Reading the boxes
PK
Primary key. Two PK lines = the pair is the key.
UQ
Also unique, so no two rows share it.
FK
Points at another table. (FK) = same, not enforced.
Fact
Dimension
Bridge, log, view
Joining to sites
dim_site has one row per version of a site, so site_cd repeats in it.
Have a site_key? Join to dim_site. You get the site as it was at the time.
Have only a site_cd? Join to v_site_current, which is dim_site with
current rows only. Joining to dim_site on site_cd repeats your rows.
```
