# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## ash\_program\_data\_dictionary\_v0.1.xlsx

[Open the file](output/ash_program_data_dictionary_v0.1.xlsx) · Excel workbook, 51 KB

**Sheet: Cover**

| Boulevard Tree Data  \|  Data dictionary |   |
|---|---|
| Subject area | Ash program |
| Version | 0.1 |
| Date | 2026-05-15 |
| Modeler | Igor Boyd |
| Ticket | BTD-418 |
| Status | Draft |
| Entities | One row per entity, core ones you use included. |
| Elements | One row per element. Seq is the order within the entity. For a core entity, list only what you change or add. |
| Code Sets | One row per code. Source value(s) is what people typed before, every spelling. |
| Relationships | One row per line on the diagram. Cardinality is 1, 0..1, 0..\* or 1..\*. |
| Element Use | Put the name of each use across the top. Fill with C, R, U or a mix. Skip surrogate and foreign keys. |
| Source Map | One row per source column or form box. Disposition is New, Core, Derived or Drop. |
| Core changes | None. The program needs no new or changed column in a core table. It adds 43 codes to core.code\_value. |
| Rows at load | Rows in each table once the load is done. New entities are counted from the spreadsheet as it stands. Core entities show the count in core dictionary v4.2, because the load adds no rows to them except the 43 codes (17 + 43 = 60). Contractors that are not in core organization yet would add a few. |
| Derived elements | Elements with Derived = Y are worked out when needed and not stored, so they have no column and are not on the diagram. Those under ash\_plan are the figures on the season summary, with the Harmon Lake 2025 values as examples. |
| Assumptions | 1. Product lots and applicator licenses are kept for good. The notes do not name them, and treatments from several cities point to the same ones. |
|   | 2. DBH classes are kept up under PLAN, together with the contract rates. The notes do not say who does it. |
|   | 3. Nobody in the notes is listed as reading a lot's received date or a yard's address. They are in the spreadsheet, so they stay: TREAT reads the date to check a lot can be used, and CLOSE reads the address to pick the right yard. |
|   | 4. Kimberly empties a sponsor's name, phone and email when contact\_wipe\_date comes. The notes do not say who does it. |
|   | 5. A treatment record can outlast a city's contract, because it is kept 7 years. Core keeps trees and sites only for the life of the contract. Keep the ones that have treatments until the 7 years are up, or the state record loses its address and customer. |
|   | 6. The stewards of the new entities are proposals. |
| Checks | Built and loaded once in a scratch PostgreSQL 16 database. All row counts matched the Entities tab, and every figure on the Harmon Lake 2025 season summary came out the same. For that test WO-25-02 and WO-26-04 had made-up dates, because the spreadsheet has none. |

**Sheet: Entities**

| Entity | Status | Type | Definition | Primary key | Alternate key | Rows at load | Retention | Steward |
|---|---|---|---|---|---|---|---|---|
| organization | Core | Fundamental | A company, city or agency we do business with, including ourselves. | organization\_id | organization\_name | 14 | Permanent | Kimberly Cooper |
| client | Core | Fundamental | An organization that has a contract with us to host its tree inventory. | client\_id | client\_code | 11 | Permanent | Kimberly Cooper |
| person | Core | Fundamental | A named staff member or business contact at an organization. Logins are tied to this entity. | person\_id | organization\_id + last\_name + first\_name | 46 | Permanent | Kimberly Cooper |
| zone | Core | Reference | An area a client uses to split its inventory for planning and reporting. | zone\_id | client\_id + zone\_code | 39 | Life of contract | Rachel Morris |
| site | Core | Fundamental | A numbered planting location on public property. The site stays when the tree is gone and may hold another tree later. It holds one living tree at a time. | site\_id | client\_id + site\_nbr | 61840 | Life of contract | Rachel Morris |
| species | Core | Reference | A tree species, with the code used on field sheets. | species\_id | species\_code | 212 | Permanent | Gerald Mills |
| tree | Core | Fundamental | One individual tree that stands or once stood at a site. | tree\_id | tree\_tag\_nbr | 58217 | Life of contract | Gerald Mills |
| inspection | Core | Fundamental | One visit by one inspector to one tree on one date, with the basic measurements taken. | inspection\_id | tree\_id + inspection\_date | 143906 | Life of contract | Gerald Mills |
| ash\_plan | New | Fundamental | What one city signed off for one calendar year: how often to treat, the cutoffs for treating, and the removal budget. | ash\_plan\_id | client\_id + plan\_year | 7 | Life of contract | Kimberly Cooper |
| ash\_assessment | New | Fundamental | The extra things we record about an ash on a regular inspection visit: its dieback, and whether we looked for signs of emerald ash borer (EAB). Who did it, when, and the DBH are on the core inspection. | ash\_assessment\_id | inspection\_id | 543 | Life of contract | Gerald Mills |
| ash\_assessment\_sign | New | Associative | One sign of EAB seen on one assessment. A tree showing three signs has three rows, and a tree showing none has no rows. | ash\_assessment\_id + eab\_sign\_code | None | 208 | Life of contract | Gerald Mills |
| ash\_decision | New | Fundamental | One decision to treat, remove or monitor one ash, with who made it, when and why. Every change adds a row. The newest row is the one that counts. | ash\_decision\_id | tree\_id + decision\_date | 279 | Life of contract | Gerald Mills |
| product | New | Reference | An injection product we use, as registered with the EPA. | product\_id | epa\_registration\_nbr | 2 | Permanent | Christian Spencer |
| product\_rate | New | Associative | The dose per inch of trunk for one product at its low, medium or high rate. | product\_id + dose\_rate\_code | None | 6 | Permanent | Christian Spencer |
| product\_lot | New | Fundamental | One manufacturer's lot of a product that we received, with its expiry date and how much came in. | product\_lot\_id | lot\_nbr | 10 | Permanent | Christian Spencer |
| applicator\_license | New | Fundamental | A state pesticide applicator license number held by one person. A person who gets a new number gets a new row, and the old one stays. | applicator\_license\_id | license\_nbr | 3 | Permanent | Gerald Mills |
| treatment | New | Fundamental | One visit to inject one tree, recorded on one preprinted paper form. A return visit is a new treatment on a new form. | treatment\_id | treatment\_nbr | 200 | 7 years (state needs 5) | Gerald Mills |
| treatment\_lot | New | Associative | How much of one product lot went into the tree on one treatment. A visit that finished one bottle and opened another lot has two rows. | treatment\_id + product\_lot\_id | None | 208 | 7 years, with its treatment | Christian Spencer |
| sponsor | New | Fundamental | A resident, or a household, who pays to treat a boulevard ash. Kept apart from core person, because logins hang off person. | sponsor\_id | None. Names can repeat and are wiped later. | 10 | Name, phone and email: 1 year after last sponsorship ends. Row: life of contract | Kimberly Cooper |
| sponsorship | New | Fundamental | One stretch of time during which one sponsor covers one tree. It has its own id because the same sponsor could end and later take the same tree on again. | sponsorship\_id | tree\_id + sponsorship\_start\_date | 11 | Life of contract | Kimberly Cooper |
| ash\_grant | New | Fundamental | A grant awarded to one city that can pay for ash work. | ash\_grant\_id | grant\_nbr | 2 | Life of contract | Kimberly Cooper |
| disposal\_yard | New | Reference | A yard that takes the wood from removed ash trees under a state compliance agreement. | disposal\_yard\_id | disposal\_yard\_name | 3 | Permanent | Kimberly Cooper |
| dbh\_class | New | Reference | A trunk-size band used to price removals and stumps. The bands are the same for every city and contractor. | dbh\_class\_id | dbh\_class\_nbr | 5 | Permanent | Kimberly Cooper |
| contract\_rate | New | Fundamental | The price per tree that one contractor charges one city for one kind of work in one DBH class, from a start date. A rebid adds new rows and the old prices stay. | contract\_rate\_id | client\_id + organization\_id + work\_type\_code + dbh\_class\_id + price\_start\_date | 50 | Life of contract | Kimberly Cooper |
| work\_order | New | Fundamental | An order we send one contractor to do work on a batch of trees for one city. | work\_order\_id | work\_order\_nbr | 13 | Life of contract | Kimberly Cooper |
| work\_order\_line | New | Fundamental | One job on one tree on a work order, either taking the tree down or grinding its stump. Removal and stump are separate lines, even on the same order. | work\_order\_line\_id | work\_order\_id + tree\_id + work\_type\_code | 162 | Life of contract | Kimberly Cooper |
| code\_value | Core | Reference | The one table that holds every simple code set in the database. Not drawn on diagrams. | code\_value\_id | code\_set\_name + code | 60 | Permanent | Jin Phillips |

**Sheet: Elements**

| Entity | Seq | Element | Status | Definition | Data type | Unit | Req'd | Key | References | Code set / valid range | Derived | Derivation rule | Sensitivity | Example |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| tree | 1 | ash\_ind | New | Whether the tree is an ash, and so part of this program. | boolean |   | N |   |   | true / false | Y | species.botanical\_name starts with "Fraxinus" | Public | true |
| tree | 2 | current\_decision\_code | New | The decision that counts for the tree today. | varchar(10) |   | N |   |   | ASH\_DECISION | Y | decision\_code on the tree's ash\_decision with the latest decision\_date. For a past date, the latest on or before that date. Codes are from ASH\_DECISION. | Public | TREAT |
| tree | 3 | last\_treatment\_date | New | Date the tree last had a complete treatment. | date |   | N |   |   |   | Y | Latest treatment\_date among the tree's treatments with result COMPLETE. Partial and stopped visits do not count. | Internal | 2025-07-14 |
| tree | 4 | next\_treatment\_year | New | Year the tree is next due for treatment. | smallint |   | N |   |   |   | Y | Only for trees with an empty removed\_date and current\_decision\_code TREAT. Year of last\_treatment\_date + treatment\_interval\_qty from the city's ash\_plan for the current year. If the tree never had a complete treatment, the current year. Empty until the city's plan for the current year is in. | Internal | 2028 |
| tree | 5 | stump\_waiting\_ind | New | Whether the tree is down but its stump is still in the ground. | boolean |   | N |   |   | true / false | Y | True when the tree has a REMOVAL line with a done\_date and no STUMP line with a done\_date. A stump counts as waiting even before it is on a work order. For a past date, use only done dates up to that date. | Internal | false |
| ash\_plan | 1 | ash\_plan\_id | New | System-assigned identifier for the plan. | bigint |   | Y | PK |   |   | N |   | Internal | 3 |
| ash\_plan | 2 | client\_id | New | The city the plan is for. | bigint |   | Y | FK, AK1 | client |   | N |   | Internal | 3 |
| ash\_plan | 3 | plan\_year | New | Calendar year the plan covers, January 1 to December 31. | smallint |   | Y | AK1 |   | 2023 or later | N |   | Public | 2025 |
| ash\_plan | 4 | person\_id | New | The person at the city who approved the plan. | bigint |   | Y | FK | person | works for the plan's city | N |   | Internal | 17 |
| ash\_plan | 5 | approved\_date | New | Date the city approved the plan. It can fall after January 1 of the plan year. | date |   | Y |   |   |   | N |   | Public | 2025-02-18 |
| ash\_plan | 6 | treatment\_interval\_qty | New | How many years after a complete treatment a tree is due again. | integer | years | Y |   |   | 1 or more | N |   | Public | 2 |
| ash\_plan | 7 | minimum\_treat\_dbh\_in | New | Smallest trunk diameter the city will pay to treat that year. Applies to decisions made in the plan year, and earlier decisions are not changed. | numeric(4,1) | inches | Y |   |   | 0.5 to 90.0 | N |   | Public | 10 |
| ash\_plan | 8 | maximum\_treat\_dieback\_pct | New | Highest dieback at which the city will still treat a tree that year. Applies to decisions made in the plan year, and earlier decisions are not changed. | numeric(5,2) | percent | Y |   |   | 0 to 100 | N |   | Public | 30 |
| ash\_plan | 9 | removal\_budget\_amt | New | Most the city plans to spend that year on removals and stumps together. | numeric(10,2) | US dollars | Y |   |   | 0 or more | N |   | Public | 18000 |
| ash\_plan | 10 | standing\_start\_qty | New | Ash trees standing on January 1 of the plan year. | integer |   | N |   |   |   | Y | Count the city's ash trees whose removed\_date is empty or on or after January 1 | Public | 114 |
| ash\_plan | 11 | removed\_tree\_qty | New | Ash trees taken down during the year. | integer |   | N |   |   |   | Y | Count REMOVAL lines with a done\_date in the year. Also by zone and by DBH class. | Public | 18 |
| ash\_plan | 12 | standing\_end\_qty | New | Ash trees standing on December 31. | integer |   | N |   |   |   | Y | Count the city's ash trees whose removed\_date is empty or after December 31. Also by zone, through core site. | Public | 96 |
| ash\_plan | 13 | standing\_treat\_qty | New | Trees standing on December 31 that were marked treat. | integer |   | N |   |   |   | Y | Of standing\_end\_qty, trees whose decision as of December 31 is TREAT | Public | 88 |
| ash\_plan | 14 | standing\_monitor\_qty | New | Trees standing on December 31 that were marked monitor. | integer |   | N |   |   |   | Y | Of standing\_end\_qty, trees whose decision as of December 31 is MONITOR | Public | 8 |
| ash\_plan | 15 | standing\_remove\_qty | New | Trees standing on December 31 that were marked remove. | integer |   | N |   |   |   | Y | Of standing\_end\_qty, trees whose decision as of December 31 is REMOVE | Public | 0 |
| ash\_plan | 16 | assessed\_tree\_qty | New | Trees assessed during the year, including any removed later that year. | integer |   | N |   |   |   | Y | Count trees with an ash\_assessment whose inspection\_date is in the year | Public | 109 |
| ash\_plan | 17 | average\_dieback\_pct | New | Average dieback of the trees still standing on December 31 and marked treat. | numeric(5,2) | percent | N |   |   |   | Y | Average this year's dieback\_pct over the trees in standing\_treat\_qty. Reports show one decimal. | Public | 14.7 |
| ash\_plan | 18 | treated\_tree\_qty | New | Trees that had a complete treatment during the year. | integer |   | N |   |   |   | Y | Count different trees with a treatment in the year whose result is COMPLETE. Also by zone, through core site. | Public | 47 |
| ash\_plan | 19 | treated\_dbh\_in | New | Trunk inches treated: the diameters of all completely treated trees added together. | numeric(7,1) | inches | N |   |   |   | Y | Sum dbh\_in over the year's treatments with result COMPLETE. Wider than a normal \_in element because it is a sum. | Public | 881.4 |
| ash\_plan | 20 | visit\_qty | New | Treatment visits during the year, return visits included. | integer |   | N |   |   |   | Y | Count the year's treatments | Public | 48 |
| ash\_plan | 21 | return\_visit\_qty | New | Visits that finished an earlier partial treatment. | integer |   | N |   |   |   | Y | Count the year's treatments where original\_treatment\_id is filled | Public | 1 |
| ash\_plan | 22 | product\_applied\_ml | New | Milliliters of product used during the year, shown for each product. | numeric(6,1) | mL | N |   |   |   | Y | Sum applied\_ml over the year's treatments, by product | Public | 3109 |
| ash\_plan | 23 | removal\_cost\_amt | New | Cost of the removals done during the year. | numeric(10,2) | US dollars | N |   |   |   | Y | Sum line\_cost\_amt over REMOVAL lines with a done\_date in the year. Also by DBH class. | Public | 11785 |
| ash\_plan | 24 | stump\_ground\_qty | New | Stumps ground during the year. | integer |   | N |   |   |   | Y | Count STUMP lines with a done\_date in the year. Also by DBH class. | Public | 17 |
| ash\_plan | 25 | stump\_cost\_amt | New | Cost of the stumps ground during the year. | numeric(10,2) | US dollars | N |   |   |   | Y | Sum line\_cost\_amt over STUMP lines with a done\_date in the year. Also by DBH class. | Public | 2055 |
| ash\_plan | 26 | total\_cost\_amt | New | Removal and stump cost together, to hold against the budget. | numeric(10,2) | US dollars | N |   |   |   | Y | removal\_cost\_amt + stump\_cost\_amt. Compare with removal\_budget\_amt. | Public | 13840 |
| ash\_plan | 27 | grant\_cost\_amt | New | Part of the year's cost paid by a grant, shown for each grant. | numeric(10,2) | US dollars | N |   |   |   | Y | Of total\_cost\_amt, lines with payer\_code GRANT, by grant\_nbr | Public | 4430 |
| ash\_plan | 28 | city\_cost\_amt | New | Part of the year's cost the city paid itself. | numeric(10,2) | US dollars | N |   |   |   | Y | Of total\_cost\_amt, lines with payer\_code CITY | Public | 9410 |
| ash\_plan | 29 | stump\_waiting\_qty | New | Stumps still waiting to be ground on December 31. | integer |   | N |   |   |   | Y | Count the city's trees with stump\_waiting\_ind true as of December 31. Also by zone, through core site. | Public | 13 |
| ash\_assessment | 1 | ash\_assessment\_id | New | System-assigned identifier for the assessment. | bigint |   | Y | PK |   |   | N |   | Internal | 391 |
| ash\_assessment | 2 | inspection\_id | New | The inspection visit on which the ash was assessed. Each visit has at most one assessment. | bigint |   | Y | FK, AK1 | inspection | the tree inspected is an ash | N |   | Internal | 139004 |
| ash\_assessment | 3 | dieback\_pct | New | Share of the crown that has died back, judged by eye in June and recorded to the nearest 5 percent. | numeric(5,2) | percent | N |   |   | 0 to 100 in steps of 5. Required from 2024 on, empty for 2023 | N |   | Public | 15 |
| ash\_assessment | 4 | dieback\_rating\_code | New | The 1 to 5 canopy rating used in 2023, before we changed to percent. Kept as it was and never turned into a percent. | varchar(10) |   | N |   |   | DIEBACK\_RATING. Required for 2023, empty from 2024 on | N |   | Public |   |
| ash\_assessment | 5 | eab\_sign\_recorded\_ind | New | True when signs of EAB were checked and recorded on this visit, so that no sign rows means none were seen. False only on older visits loaded from the spreadsheet, which did not keep the signs. | boolean |   | Y |   |   | true / false | N |   | Internal | true |
| ash\_assessment\_sign | 1 | ash\_assessment\_id | New | The assessment on which the sign was seen. | bigint |   | Y | PK, FK | ash\_assessment |   | N |   | Internal | 391 |
| ash\_assessment\_sign | 2 | eab\_sign\_code | New | The sign of EAB that was seen. | varchar(10) |   | Y | PK |   | EAB\_SIGN | N |   | Public | WOODPECKER |
| ash\_decision | 1 | ash\_decision\_id | New | System-assigned identifier for the decision. | bigint |   | Y | PK |   |   | N |   | Internal | 12 |
| ash\_decision | 2 | tree\_id | New | The ash the decision is about. | bigint |   | Y | FK, AK1 | tree | an ash | N |   | Internal | 51772 |
| ash\_decision | 3 | decision\_date | New | Date the decision was made. A tree has at most one decision a day, so the newest is always clear. | date |   | Y | AK1 |   | not in the future | N |   | Public | 2023-06-26 |
| ash\_decision | 4 | decision\_code | New | What was decided for the tree. | varchar(10) |   | Y |   |   | ASH\_DECISION | N |   | Public | TREAT |
| ash\_decision | 5 | person\_id | New | The person who made the decision, either one of us or the city forester. | bigint |   | Y | FK | person |   | N |   | Internal | 4 |
| ash\_decision | 6 | decision\_reason\_code | New | The main reason for the decision. | varchar(10) |   | N |   |   | DECISION\_REASON. Required for new decisions, empty for the 39 older ones whose reason was not kept | N |   | Public | CANOPY\_OK |
| product | 1 | product\_id | New | System-assigned identifier for the product. | bigint |   | Y | PK |   |   | N |   | Internal | 2 |
| product | 2 | epa\_registration\_nbr | New | Registration number the EPA gave the product, as printed on the label. | varchar(20) |   | Y | AK1 |   |   | N |   | Public | 91482-11 |
| product | 3 | product\_name | New | Trade name of the product as printed on the label. | varchar(80) |   | Y |   |   |   | N |   | Public | Arbamec 10 |
| product | 4 | active\_ingredient\_name | New | Chemical in the product that kills the borer, as named on the label. | varchar(80) |   | Y |   |   |   | N |   | Public | emamectin benzoate |
| product | 5 | active\_ingredient\_pct | New | Share of the product that is the active ingredient, from the label. | numeric(5,2) | percent | Y |   |   | more than 0, up to 100 | N |   | Public | 9.7 |
| product\_rate | 1 | product\_id | New | The product the rate is for. | bigint |   | Y | PK, FK | product |   | N |   | Internal | 2 |
| product\_rate | 2 | dose\_rate\_code | New | Which of the product's three rates this is. | varchar(10) |   | Y | PK |   | DOSE\_RATE | N |   | Public | MEDIUM |
| product\_rate | 3 | dose\_ml\_per\_in | New | Milliliters to inject for each inch of trunk diameter at this rate, from the label. Once a treatment has used it, the figure is not overwritten, because old forms depend on it. | numeric(4,1) | mL per inch | Y |   |   | more than 0 | N |   | Public | 3.5 |
| product\_lot | 1 | product\_lot\_id | New | System-assigned identifier for the lot. | bigint |   | Y | PK |   |   | N |   | Internal | 8 |
| product\_lot | 2 | lot\_nbr | New | Lot number the manufacturer printed on the bottle. | varchar(20) |   | Y | AK1 |   |   | N |   | Internal | A10-25492 |
| product\_lot | 3 | product\_id | New | The product in the bottles. | bigint |   | Y | FK | product |   | N |   | Internal | 2 |
| product\_lot | 4 | received\_date | New | Date the lot arrived. The lot cannot be used on a treatment before this date. | date |   | Y |   |   | not in the future | N |   | Internal | 2025-06-27 |

… (90 more rows in the original file)

**Sheet: Code Sets**

| Code set | Code | Meaning | Source value(s) |
|---|---|---|---|
| ASH\_DECISION | TREAT | Treat: inject on the city's interval | T, Treat |
| ASH\_DECISION | REMOVE | Remove: send a contractor | R, Rem, Remove |
| ASH\_DECISION | MONITOR | Monitor: look again next year | M, Monitor |
| DECISION\_REASON | CANOPY\_OK | Healthy enough to treat | canopy ok |
| DECISION\_REASON | SIZE | Trunk is under the plan's smallest DBH | size |
| DECISION\_REASON | DIEBACK | Dieback is over the plan's cutoff | dieback |
| DECISION\_REASON | WIRES | Conflict with overhead lines | wires |
| DECISION\_REASON | STRUCTURE | Defect in the tree, not worth treating | structure |
| DECISION\_REASON | BUDGET | Would treat, but no money this year | budget |
| DECISION\_REASON | STORM | Storm damage | storm damage |
| DECISION\_REASON | REQUEST | A resident or the city asked for it | resident/city request |
| DIEBACK\_RATING | 1 | Full canopy (2023 only) | 1 |
| DIEBACK\_RATING | 2 | Slight thinning (2023 only) | 2 |
| DIEBACK\_RATING | 3 | Noticeable thinning (2023 only) | 3 |
| DIEBACK\_RATING | 4 | Sparse (2023 only) | 4 |
| DIEBACK\_RATING | 5 | Mostly dead (2023 only) | 5 |
| EAB\_SIGN | WOODPECKER | Woodpecker flecking on the bark | WP |
| EAB\_SIGN | SPROUT | Epicormic sprouts: new shoots from the trunk | ES |
| EAB\_SIGN | EXIT\_HOLE | D-shaped holes where adult borers came out | EH |
| EAB\_SIGN | BARK\_SPLIT | Splits in the bark | BS |
| EAB\_SIGN | GALLERY | S-shaped tunnels under the bark | GL |
| DOSE\_RATE | LOW | Low rate | L |
| DOSE\_RATE | MEDIUM | Medium rate | M |
| DOSE\_RATE | HIGH | High rate | H |
| WIND\_DIRECTION | N | From the north | N |
| WIND\_DIRECTION | NE | From the northeast | NE |
| WIND\_DIRECTION | E | From the east | E |
| WIND\_DIRECTION | SE | From the southeast | SE |
| WIND\_DIRECTION | S | From the south | S |
| WIND\_DIRECTION | SW | From the southwest | SW |
| WIND\_DIRECTION | W | From the west | W |
| WIND\_DIRECTION | NW | From the northwest | NW |
| SOIL\_MOISTURE | DRY | Dry | D |
| SOIL\_MOISTURE | MOIST | Moist | M |
| SOIL\_MOISTURE | WET | Wet | W |
| TREATMENT\_RESULT | COMPLETE | The tree took the full dose | C |
| TREATMENT\_RESULT | PARTIAL | Uptake stopped, needs a return visit | P |
| TREATMENT\_RESULT | STOPPED | Stopped and not going back | S (on the form, none so far) |
| PAYER | CITY | The city pays | City |
| PAYER | SPONSOR | A resident sponsor pays | Sponsor |
| PAYER | GRANT | A grant pays, and the line or treatment says which | DNR (spreadsheet), Grant (form) |
| WORK\_TYPE | REMOVAL | Take the tree down | Removal, Rem (column names) |
| WORK\_TYPE | STUMP | Grind the stump | Stump |

**Sheet: Relationships**

| Parent | Parent card. | Verb phrase | Child | Child card. | FK element(s) | Rule |
|---|---|---|---|---|---|---|
| organization | 1 | holds contract as | client | 0..1 | organization\_id | Core relationship, unchanged. |
| organization | 1 | employs | person | 0..\* | organization\_id | Core relationship, unchanged. |
| client | 1 | divided into | zone | 0..\* | client\_id | Core relationship, unchanged. |
| client | 1 | owns | site | 0..\* | client\_id | Core relationship, unchanged. |
| zone | 0..1 | contains | site | 0..\* | zone\_id | Core relationship, unchanged. |
| site | 1 | holds over time | tree | 0..\* | site\_id | Core relationship, unchanged. |
| species | 1 | classifies | tree | 0..\* | species\_id | Core relationship, unchanged. |
| tree | 1 | is checked by | inspection | 0..\* | tree\_id | Core relationship, unchanged. |
| person | 1 | carries out | inspection | 0..\* | person\_id | Core relationship, unchanged. |
| client | 1 | signs off | ash\_plan | 0..\* | client\_id | One plan per city per year. |
| person | 1 | approves | ash\_plan | 0..\* | person\_id | The approver works for the city the plan is for. |
| inspection | 1 | includes | ash\_assessment | 0..1 | inspection\_id | Most inspections are not ash assessments. A visit has at most one. |
| ash\_assessment | 1 | shows | ash\_assessment\_sign | 0..\* | ash\_assessment\_id | No rows when eab\_sign\_recorded\_ind is false. |
| tree | 1 | is given | ash\_decision | 0..\* | tree\_id | Decisions are added, never overwritten. The newest counts. |
| person | 1 | makes | ash\_decision | 0..\* | person\_id | Staff or city forester. |
| product | 1 | is dosed at | product\_rate | 1..\* | product\_id | Each product has a low, medium and high rate. |
| product | 1 | arrives in | product\_lot | 0..\* | product\_id |   |
| person | 1 | holds | applicator\_license | 0..\* | person\_id | Old numbers stay when a person gets a new one. |
| tree | 1 | receives | treatment | 0..\* | tree\_id | Treatments outlast the city's contract if it ends within 7 years. Keep the tree, its site and its city in core until then. |
| product\_rate | 1 | sets dose for | treatment | 0..\* | product\_id, dose\_rate\_code | The two FK elements together point to one row. |
| applicator\_license | 1 | is used on | treatment | 0..\* | applicator\_license\_id | The license held on treatment\_date. |
| ash\_grant | 0..1 | pays for | treatment | 0..\* | ash\_grant\_id | Filled only when payer\_code is GRANT. The grant belongs to the tree's city. |
| treatment | 0..1 | is finished by | treatment | 0..1 | original\_treatment\_id | A return visit finishes one partial visit to the same tree. A form has at most one return. |
| treatment | 1 | uses | treatment\_lot | 1..\* | treatment\_id | Every treatment uses at least one lot. |
| product\_lot | 1 | supplies | treatment\_lot | 0..\* | product\_lot\_id | The lot is of the product on the treatment, and the lot's total never goes over what was received. |
| sponsor | 1 | takes on | sponsorship | 1..\* | sponsor\_id | One sponsor can cover several trees. |
| tree | 1 | is covered by | sponsorship | 0..\* | tree\_id | One sponsor at a time. |
| client | 1 | is awarded | ash\_grant | 0..\* | client\_id | A grant belongs to one city. |
| client | 1 | agrees to | contract\_rate | 0..\* | client\_id |   |
| organization | 1 | charges | contract\_rate | 0..\* | organization\_id | The organization is a contractor. |
| dbh\_class | 1 | sizes | contract\_rate | 0..\* | dbh\_class\_id |   |
| client | 1 | needs | work\_order | 0..\* | client\_id | One city per work order. |
| organization | 1 | is sent | work\_order | 0..\* | organization\_id | One contractor per work order. |
| work\_order | 1 | lists | work\_order\_line | 1..\* | work\_order\_id |   |
| tree | 1 | is named on | work\_order\_line | 0..\* | tree\_id | The tree belongs to the work order's city. A tree has one REMOVAL line that is not returned, and at most one STUMP line that is not returned. |
| ash\_grant | 0..1 | funds | work\_order\_line | 0..\* | ash\_grant\_id | Filled only when payer\_code is GRANT. The grant belongs to the work order's city. |
| disposal\_yard | 0..1 | accepts | work\_order\_line | 0..\* | disposal\_yard\_id | Filled on finished REMOVAL lines only. |

**Sheet: Element Use**

| Entity | Element | PLAN | SPONSOR | ASSESS | DECIDE | TREAT | ORDER | CLOSE | SUMMARY | STATE | GRANT |
|---|---|---|---|---|---|---|---|---|---|---|---|
| organization | organization\_name | R |   |   |   | R | R | R | R | R | R |
| organization | organization\_type\_code | R |   |   |   |   | R |   |   |   |   |
| person | first\_name | R |   |   | R | R |   |   | R | R |   |
| person | last\_name | R |   |   | R | R |   |   | R | R |   |
| person | job\_title\_name |   |   |   |   |   |   |   | R |   |   |
| zone | zone\_name |   |   |   |   |   |   |   | R |   |   |
| site | street\_address\_text |   | R | R |   | R | R | R |   | R |   |
| species | botanical\_name |   |   | R |   |   |   |   | R |   |   |
| tree | tree\_tag\_nbr |   | R | R | R | R | R | R |   | R | R |
| tree | tree\_status\_code |   |   | R |   |   |   | U |   |   |   |
| tree | removed\_date |   |   |   |   | R |   | U | R |   |   |
| tree | ash\_ind |   |   | R |   |   |   |   | R |   |   |
| tree | current\_decision\_code | R | R | R | R | R | R |   | R |   |   |
| tree | last\_treatment\_date |   |   |   |   | R |   |   |   |   |   |
| tree | next\_treatment\_year |   |   |   |   | R |   |   |   |   |   |
| tree | stump\_waiting\_ind |   |   |   |   |   | R |   | R |   |   |
| inspection | inspection\_date |   |   | CR | R |   |   |   | R |   |   |
| inspection | inspection\_type\_code |   |   | C |   |   |   |   |   |   |   |
| inspection | dbh\_in |   |   | C | R |   | R |   |   |   |   |
| inspection | condition\_code |   |   | C |   |   |   |   |   |   |   |
| inspection | note\_text |   |   | CR |   |   |   |   |   |   |   |
| ash\_plan | plan\_year | CR |   |   | R | R |   |   | R |   |   |
| ash\_plan | approved\_date | CR |   |   |   |   |   |   |   |   |   |
| ash\_plan | treatment\_interval\_qty | CR |   |   |   | R |   |   |   |   |   |
| ash\_plan | minimum\_treat\_dbh\_in | CR |   |   | R |   |   |   |   |   |   |
| ash\_plan | maximum\_treat\_dieback\_pct | CR |   |   | R |   |   |   |   |   |   |
| ash\_plan | removal\_budget\_amt | CR |   |   |   |   |   |   | R |   |   |
| ash\_plan | standing\_start\_qty |   |   |   |   |   |   |   | R |   |   |
| ash\_plan | removed\_tree\_qty |   |   |   |   |   |   |   | R |   |   |
| ash\_plan | standing\_end\_qty |   |   |   |   |   |   |   | R |   |   |
| ash\_plan | standing\_treat\_qty |   |   |   |   |   |   |   | R |   |   |
| ash\_plan | standing\_monitor\_qty |   |   |   |   |   |   |   | R |   |   |
| ash\_plan | standing\_remove\_qty |   |   |   |   |   |   |   | R |   |   |
| ash\_plan | assessed\_tree\_qty |   |   |   |   |   |   |   | R |   |   |
| ash\_plan | average\_dieback\_pct |   |   |   |   |   |   |   | R |   |   |
| ash\_plan | treated\_tree\_qty |   |   |   |   |   |   |   | R |   |   |
| ash\_plan | treated\_dbh\_in |   |   |   |   |   |   |   | R |   |   |
| ash\_plan | visit\_qty |   |   |   |   |   |   |   | R |   |   |
| ash\_plan | return\_visit\_qty |   |   |   |   |   |   |   | R |   |   |
| ash\_plan | product\_applied\_ml |   |   |   |   |   |   |   | R |   |   |
| ash\_plan | removal\_cost\_amt | R |   |   |   |   |   |   | R |   |   |
| ash\_plan | stump\_ground\_qty |   |   |   |   |   |   |   | R |   |   |
| ash\_plan | stump\_cost\_amt | R |   |   |   |   |   |   | R |   |   |
| ash\_plan | total\_cost\_amt | R |   |   |   |   |   |   | R |   |   |
| ash\_plan | grant\_cost\_amt | R |   |   |   |   |   |   | R |   |   |
| ash\_plan | city\_cost\_amt | R |   |   |   |   |   |   | R |   |   |
| ash\_plan | stump\_waiting\_qty |   |   |   |   |   |   |   | R |   |   |
| ash\_assessment | dieback\_pct | R |   | CR | R |   |   |   | R |   |   |
| ash\_assessment | dieback\_rating\_code |   |   | CR | R |   |   |   |   |   |   |
| ash\_assessment | eab\_sign\_recorded\_ind |   |   | CR | R |   |   |   |   |   |   |
| ash\_assessment\_sign | eab\_sign\_code |   |   | CR | R |   |   |   |   |   |   |
| ash\_decision | decision\_date |   |   |   | CR |   |   |   | R |   |   |
| ash\_decision | decision\_code | R | R | R | CR | R | R |   | R |   |   |
| ash\_decision | decision\_reason\_code |   |   |   | CR |   |   |   |   |   |   |
| product | epa\_registration\_nbr |   |   |   |   | CR |   |   |   | R |   |
| product | product\_name |   |   |   |   | CR |   |   | R | R |   |
| product | active\_ingredient\_name |   |   |   |   | C |   |   |   | R |   |
| product | active\_ingredient\_pct |   |   |   |   | C |   |   |   | R |   |
| product\_rate | dose\_rate\_code |   |   |   |   | CR |   |   |   | R |   |

… (78 more rows in the original file)

**Sheet: Source Map**

| Source | Tab / form | Column or box | Disposition | Target entity | Target element | Rule / note |
|---|---|---|---|---|---|---|
| Ash\_Tracking\_2023-2026.xlsx | Ash List | Tag | Core | tree | tree\_tag\_nbr | Match to the core tree. One sheet row is one tree, 240 in all. |
| Ash\_Tracking\_2023-2026.xlsx | Ash List | City | Core | organization | organization\_name | Core has the city through site and client. Harmon Lake is tag prefix HL, Nordby is ND. |
| Ash\_Tracking\_2023-2026.xlsx | Ash List | Site # | Core | site | site\_nbr | Already in core. Use it with the city to check the tag match. |
| Ash\_Tracking\_2023-2026.xlsx | Ash List | Address | Core | site | street\_address\_text | Already in core. Not a key: six addresses in the sheet have two ash trees. |
| Ash\_Tracking\_2023-2026.xlsx | Ash List | Loc | Core | site | site\_location\_code | Already in core. blvd = BLVD, median = MED, park = PARK. |
| Ash\_Tracking\_2023-2026.xlsx | Ash List | Zone | Core | zone | zone\_code | Already in core through the site. |
| Ash\_Tracking\_2023-2026.xlsx | Ash List | Species | Core | species | common\_name | Already in core. Spelled "green ash" and "Green Ash" in the sheet, which are the same species. |
| Ash\_Tracking\_2023-2026.xlsx | Ash List | DBH | Core | inspection | dbh\_in | The DBH from the last visit. It is on the core inspection of the "Last assess" date, so do not load it again. |
| Ash\_Tracking\_2023-2026.xlsx | Ash List | DBH yr | Core | inspection | inspection\_date | The year of that inspection. Same year as "Last assess" on all 240 rows. |
| Ash\_Tracking\_2023-2026.xlsx | Ash List | DB 23 (1-5) | New | ash\_assessment | dieback\_rating\_code | 152 assessments. Find the tree's regular June 2023 inspection in core and attach to it. Keep the rating, do not turn it into a percent. |
| Ash\_Tracking\_2023-2026.xlsx | Ash List | DB 24 % | New | ash\_assessment | dieback\_pct | 209 assessments. Attach to the tree's regular June 2024 inspection in core. |
| Ash\_Tracking\_2023-2026.xlsx | Ash List | DB 25 % | New | ash\_assessment | dieback\_pct | 182 assessments. Attach to the tree's regular June 2025 inspection in core. |
| Ash\_Tracking\_2023-2026.xlsx | Ash List | DB 26 % | New | ash\_assessment | dieback\_pct | No values yet, so no rows at load. |
| Ash\_Tracking\_2023-2026.xlsx | Ash List | EAB signs | New | ash\_assessment\_sign<br>ash\_assessment | eab\_sign\_code<br>eab\_sign\_recorded\_ind | Split at the comma, one row per sign, 208 rows. They belong to the "Last assess" visit only. Set eab\_sign\_recorded\_ind true on those 240 assessments and false on the other 303. A blank cell is read as none seen. |
| Ash\_Tracking\_2023-2026.xlsx | Ash List | Assessed by | Core | inspection | person\_id | Already on the core inspection. GM = Gerald Mills, CS = Christian Spencer. |
| Ash\_Tracking\_2023-2026.xlsx | Ash List | Last assess | Core | inspection | inspection\_date | Already on the core inspection. Use tag and date to find it. |
| Ash\_Tracking\_2023-2026.xlsx | Ash List | Decision | New | ash\_decision | decision\_code | One row for the current decision, 240 rows. Seven spellings, see Code Sets. |
| Ash\_Tracking\_2023-2026.xlsx | Ash List | Dec date | New | ash\_decision | decision\_date | Ten cells hold the date as text, such as 6/23/23. Convert them as month/day/year. |
| Ash\_Tracking\_2023-2026.xlsx | Ash List | Decided by | New | ash\_decision | person\_id | GM = Gerald Mills, LM = Lars Moreno, JM = Joyce Mendoza. All are in core person. |
| Ash\_Tracking\_2023-2026.xlsx | Ash List | Why | New | ash\_decision | decision\_reason\_code | See Code Sets. |
| Ash\_Tracking\_2023-2026.xlsx | Ash List | Prev decision | New | ash\_decision<br>ash\_decision<br>ash\_decision | decision\_code<br>decision\_date<br>person\_id | 39 more ash\_decision rows. Split at the spaces into code, date and initials. Leave the reason empty. |
| Ash\_Tracking\_2023-2026.xlsx | Ash List | Sponsor | New | sponsor<br>sponsorship | sponsor\_name<br>sponsor\_id | 9 sponsors on 10 trees. ND-1646 and ND-1663 have the same sponsor, so make one sponsor and two sponsorships. Start date is the tree's first treatment date, except ND-1142, where this sponsor starts 2025-09-16. See the last rows of this tab for the sponsor before. |
| Ash\_Tracking\_2023-2026.xlsx | Ash List | Sponsor ph | New | sponsor | phone\_nbr | Digits only. Written four different ways in the sheet. |
| Ash\_Tracking\_2023-2026.xlsx | Ash List | Sponsor email | New | sponsor | email\_text | Copy as is. Three sponsors have none. |
| Ash\_Tracking\_2023-2026.xlsx | Ash List | Last tx | Derived | tree | last\_treatment\_date | Worked out from treatments. The rule gives the sheet's date on all 144 trees that have one. |
| Ash\_Tracking\_2023-2026.xlsx | Ash List | Next tx due | Derived | tree | next\_treatment\_year | Worked out. The rule gives the sheet's year on all 138 trees that have one. |
| Ash\_Tracking\_2023-2026.xlsx | Ash List | Gone | Core | tree | tree\_status\_code | Y = REMOVED. The 76 trees are the ones with a Removed date on the Removals tab. |
| Ash\_Tracking\_2023-2026.xlsx | Ash List | Notes | Core | inspection | note\_text | Add to the core inspection of the "Last assess" date, 12 notes. The note on ND-1142 about the sponsor before is not copied, because it names a resident. It becomes a sponsorship. |
| Ash\_Tracking\_2023-2026.xlsx | Treatments | Tx # | New | treatment | treatment\_nbr | One row per form, 200 rows. |
| Ash\_Tracking\_2023-2026.xlsx | Treatments | Tag | New | treatment | tree\_id | Find the tree in core by its tag. |
| Ash\_Tracking\_2023-2026.xlsx | Treatments | City | Core | organization | organization\_name | From the tree. Same as the Ash List on all 200 rows. |
| Ash\_Tracking\_2023-2026.xlsx | Treatments | Address | Core | site | street\_address\_text | From the tree. Same as the Ash List on all 200 rows. |
| Ash\_Tracking\_2023-2026.xlsx | Treatments | Tx date | New | treatment | treatment\_date | Copy. |
| Ash\_Tracking\_2023-2026.xlsx | Treatments | Start | New | treatment | start\_time | Copy. |
| Ash\_Tracking\_2023-2026.xlsx | Treatments | Finish | New | treatment | finish\_time | Copy. |
| Ash\_Tracking\_2023-2026.xlsx | Treatments | DBH | New | treatment | dbh\_in | The DBH measured on the day. Not the same fact as the core inspection DBH. |
| Ash\_Tracking\_2023-2026.xlsx | Treatments | Product | New | treatment | product\_id | Find the product by name. "Arbamec 4%" (20 rows) is Arbamec 4. |
| Ash\_Tracking\_2023-2026.xlsx | Treatments | EPA reg | New | product | epa\_registration\_nbr | Comes from the product. Agrees with it on all 200 rows. |
| Ash\_Tracking\_2023-2026.xlsx | Treatments | Rate | New | treatment | dose\_rate\_code | L, M or H. See Code Sets. |
| Ash\_Tracking\_2023-2026.xlsx | Treatments | mL/in | New | product\_rate | dose\_ml\_per\_in | Comes from the product and rate. Agrees on all 200 rows. |
| Ash\_Tracking\_2023-2026.xlsx | Treatments | Dose calc mL | Derived | treatment | dose\_ml | Worked out. All 200 rows agree if an exact half goes to the even number. With halves rounded up, 11 rows would be 1 mL off. |
| Ash\_Tracking\_2023-2026.xlsx | Treatments | Lot 1 | New | treatment\_lot | product\_lot\_id | 200 treatment\_lot rows. Find the lot by its number. |
| Ash\_Tracking\_2023-2026.xlsx | Treatments | mL 1 | New | treatment\_lot | applied\_ml | Goes with Lot 1. |
| Ash\_Tracking\_2023-2026.xlsx | Treatments | Lot 2 | New | treatment\_lot | product\_lot\_id | 8 more treatment\_lot rows, where filled. |
| Ash\_Tracking\_2023-2026.xlsx | Treatments | mL 2 | New | treatment\_lot | applied\_ml | Goes with Lot 2. |
| Ash\_Tracking\_2023-2026.xlsx | Treatments | Total mL | Derived | treatment | total\_applied\_ml | Sum of the lots. Agrees on all 200 rows. |
| Ash\_Tracking\_2023-2026.xlsx | Treatments | Ports | New | treatment | port\_qty | Copy. |
| Ash\_Tracking\_2023-2026.xlsx | Treatments | Applicator | New | applicator\_license | person\_id | CS = Christian Spencer, GM = Gerald Mills. The treatment points to the license, and the license to the person. |
| Ash\_Tracking\_2023-2026.xlsx | Treatments | Lic # | New | applicator\_license<br>treatment | license\_nbr<br>applicator\_license\_id | 3 licenses: 20231187 and 20254406 (Christian Spencer), 20164029 (Gerald Mills). |
| Ash\_Tracking\_2023-2026.xlsx | Treatments | Temp F | New | treatment | temperature\_f | Copy. |
| Ash\_Tracking\_2023-2026.xlsx | Treatments | Wind mph | New | treatment | wind\_mph | "calm" (36 rows) = 0. |
| Ash\_Tracking\_2023-2026.xlsx | Treatments | Wind dir | New | treatment | wind\_direction\_code | Empty on the 36 calm rows. |
| Ash\_Tracking\_2023-2026.xlsx | Treatments | Soil | New | treatment | soil\_moisture\_code | See Code Sets. |
| Ash\_Tracking\_2023-2026.xlsx | Treatments | Result | New | treatment | treatment\_result\_code | See Code Sets. |
| Ash\_Tracking\_2023-2026.xlsx | Treatments | Return of | New | treatment | original\_treatment\_id | 9 rows. Find the earlier treatment by its Tx #. |
| Ash\_Tracking\_2023-2026.xlsx | Treatments | Paid by | New | treatment | payer\_code | See Code Sets. No treatment has been paid by a grant so far. |
| Ash\_Tracking\_2023-2026.xlsx | Treatments | Notes | New | treatment | remark\_text | Copy, 18 rows. |
| Ash\_Tracking\_2023-2026.xlsx | Removals | WO # | New | work\_order<br>work\_order\_line<br>work\_order\_line | work\_order\_nbr<br>work\_order\_id<br>work\_type\_code | 11 work orders. Each sheet row makes one REMOVAL line, 83 in all. |
| Ash\_Tracking\_2023-2026.xlsx | Removals | WO date | New | work\_order | work\_order\_date | The same on every row of a work order. |

… (96 more rows in the original file)

## ash\_program\_model\_v0.1.pdf

[Open the file](output/ash_program_model_v0.1.pdf) · PDF, 68 KB

```
dbh_class
PK
dbh_class_id
AK
dbh_class_nbr
minimum_dbh_in
maximum_dbh_in
disposal_yard
PK
disposal_yard_id
AK
disposal_yard_name
compliance_agreement_nbr
street_address_text
city_name
state_code
zone
PK
zone_id
FK,AK
client_id
AK
zone_code
contract_rate
PK
contract_rate_id
FK,AK
client_id
FK,AK
organization_id
AK
work_type_code
FK,AK
dbh_class_id
AK
price_start_date
price_end_date
price_amt
work_order
PK
work_order_id
AK
work_order_nbr
FK
client_id
FK
organization_id
work_order_date
work_order_line
PK
work_order_line_id
FK,AK
work_order_id
FK,AK
tree_id
AK
work_type_code
dbh_in
door_notice_date
agreed_price_amt
agreed_price_reason_text
payer_code
FK
ash_grant_id
done_date
FK
disposal_yard_id
returned_ind
returned_reason_text
site
PK
site_id
FK,AK
client_id
AK
site_nbr
organization
PK
organization_id
AK
organization_name
client
PK
client_id
AK
client_code
ash_grant
PK
ash_grant_id
AK
grant_nbr
FK
client_id
grant_name
grant_start_date
grant_end_date
award_amt
tree
PK
tree_id
AK
tree_tag_nbr
species
PK
species_id
AK
species_code
person
PK
person_id
FK,AK
organization_id
AK
last_name
AK
first_name
ash_plan
PK
ash_plan_id
FK,AK
client_id
AK
plan_year
FK
person_id
approved_date
treatment_interval_qty
minimum_treat_dbh_in
maximum_treat_dieback_pct
removal_budget_amt
ash_decision
PK
ash_decision_id
FK,AK
tree_id
AK
decision_date
decision_code
FK
person_id
decision_reason_code
inspection
PK
inspection_id
FK,AK
tree_id
AK
inspection_date
ash_assessment
PK
ash_assessment_id
FK,AK
inspection_id
dieback_pct
dieback_rating_code
eab_sign_recorded_ind
applicator_license
PK
applicator_license_id
AK
license_nbr
FK
person_id
treatment
PK
treatment_id
AK
treatment_nbr
FK
tree_id
treatment_date
start_time
finish_time
dbh_in
FK
product_id
FK
dose_rate_code
port_qty
temperature_f
wind_mph
wind_direction_code
soil_moisture_code
treatment_result_code
FK
original_treatment_id
FK
applicator_license_id
payer_code
FK
ash_grant_id
remark_text
sponsorship
PK
sponsorship_id
FK,AK
tree_id
AK
sponsorship_start_date
FK
sponsor_id
sponsorship_end_date
ash_assessment_sign
PK,FK
ash_assessment_id
PK
eab_sign_code
product_rate
PK,FK
product_id
PK
dose_rate_code
dose_ml_per_in
product
PK
product_id
AK
epa_registration_nbr
product_name
active_ingredient_name
active_ingredient_pct
product_lot
PK
product_lot_id
AK
lot_nbr
FK
product_id
received_date
expiration_date
bottle_ml
bottle_qty
treatment_lot
PK,FK
treatment_id
PK,FK
product_lot_id
applied_ml
sponsor
PK
sponsor_id
sponsor_name
phone_nbr
email_text
sizes
charges
employs
agrees to
is sent
needs
holds contract as
signs off
approves
holds
lists
accepts
funds
is awarded
divided into
owns
contains
holds over time
is named on
classifies
is given
is checked by
receives
is covered by
makes
carries out
pays for
includes
shows
is used on
sets dose for
is dosed at
arrives in
supplies
uses
is finished by
takes on
Ash program: logical model
Notation
exactly one
zero or one
zero or many
one or many
new entity, all stored elements
core entity, PK and AK only
PK primary key   AK alternate key   FK foreign key
Several AK marks in one box make one key together.
Lines that cross without a symbol do not connect.
code_value is left off, as on all our diagrams.
Boulevard Tree Data LLC    Ash program
Modeler: Igor Boyd
Version 0.1
2026-05-15
Ticket BTD-418
```
