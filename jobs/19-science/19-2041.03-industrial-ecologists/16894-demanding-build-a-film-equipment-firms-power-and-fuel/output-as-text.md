# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## mpdb\_v4.sqlite

[Open the file](output/mpdb_v4.sqlite) · SQLite database, 18.2 MB

**Table: about** (14 rows)

| topic | text |
|---|---|
| Version | Mobile power database v4, built to MPDB-STD-4 issue 1. Period loaded: 2026H1, calendar half, Pacific time. |
| How to trace a production figure | SELECT \* FROM result\_trace WHERE production\_id='P-601' AND result\_column='nox\_kg'. The amounts add up to the figure in result\_production. Each row names the record, the factor and the source file and row. |
| Reading factor\_id in result\_trace | Generator NOx and PM name the two test points the hour falls between, for example NOX-SL1400-025..040 means NOX-SL1400-025 and NOX-SL1400-040. A straight line is drawn between them. Other ids are single rows in factor. |
| How to trace an energy alternative | SELECT sum(input\_amount)/sum(kwh\_delivered), sum(nox\_g)/sum(kwh\_delivered) FROM alternative\_trace WHERE option\_code='GEN-T4SCR' AND variant='R99'. CO2 columns are the input per kWh times the fuel, grid or upstream factors. |
| How to trace an hour | run\_hour.source\_ref is the line number in the csv. The untouched row is in telematics\_voltrak\_raw or telematics\_powerline\_raw under the same number. |
| How to trace fuel | fuel\_ticket.source\_ref is the row in the Dispensed sheet. tank\_receipt\_id gives the tank blend the fuel came from. period\_factor is 1 except on lines cut at a period end. |
| How to trace a battery charge | storage\_session.evidence says why the charge was put on that generator or on house power. storage\_feed\_hour holds the hours. |
| Delivered kWh | generated - gen\_to\_storage + storage\_discharged + fuelcell |
| energy\_alternative units | Every value is per kWh delivered. CO2 and CO2e columns in kg, nox\_g and pm\_g in grams, sample\_kwh in kWh delivered. co2e\_upstream is null where no source is held. |
| Total CO2e | co2e\_direct + co2e\_electricity. Biogenic CO2 and upstream fuel supply are outside it. |
| Quality codes | M measured. R reassigned or corrected from another record. E estimated. |
| NOx range | nox\_kg\_low and nox\_kg\_high cover exhaust test error and where between 25% and 40% load urea dosing starts on SCR units. For QT-60 and Tier 3 they cover -10% to a fuel-based upper value. Unit to unit spread is not in them. |
| Estimated rows | run\_hour rows with gap\_id have register or meter totals; only their clock hours are modelled. |
| v3 factors | Closed at 2025-12-31. The four 2026 statements were issued on them before v4 existed. |

**Table: source\_file** (11 rows)

| source\_file | content |
|---|---|
| mpdb\_v3.sqlite | v3 database |
| telematics\_voltrak\_export\_H1-2026.csv | VolTrak telematics |
| telematics\_powerline\_insight\_H1-2026.csv | PowerLine Insight telematics |
| rental\_contract\_lines\_H1-2026.xlsx | Rental contract lines |
| fuel\_log\_H1-2026.xlsx | Fuel log |
| battery\_fuelcell\_log\_H1-2026.xlsx | Battery and fuel cell log |
| shop\_service\_log\_H1-2026.xlsx | Shop service log |
| genset\_data\_sheets\_rev2025-11.pdf | Generator data sheets |
| AET-26-0319\_G-141\_emissions\_test.pdf | Exhaust test on G-141 |
| factor\_sources\_2026.xlsx | Factor sources |
| MPDB-STD-4\_data\_standard.docx | Data standard |

**Table: unit** (35 rows)

| unit\_id | description | unit\_class | model | option\_class | prime\_kva | prime\_kwe | engine\_kwm | alternator\_eff | storage\_kwh | inverter\_or\_stack\_kw | tier | aftertreatment | engine\_serial | v3\_rating\_kw | status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| G-101 | 60 kVA quiet genset | generator | Castellan QT-60 | GEN-T4S | 60 | 48 | 55 | 0.915 |   |   | Tier 4 final | DOC and DPF | CX4588813 | 60 | active |
| G-102 | 60 kVA quiet genset | generator | Castellan QT-60 | GEN-T4S | 60 | 48 | 55 | 0.915 |   |   | Tier 4 final | DOC and DPF | CX4393984 | 60 | active |
| G-103 | 60 kVA quiet genset | generator | Castellan QT-60 | GEN-T4S | 60 | 48 | 55 | 0.915 |   |   | Tier 4 final | DOC and DPF | CX2878354 | 60 | active |
| G-104 | 60 kVA quiet genset | generator | Castellan QT-60 | GEN-T4S | 60 | 48 | 55 | 0.915 |   |   | Tier 4 final | DOC and DPF | CX6228459 | 60 | active |
| G-105 | 60 kVA quiet genset | generator | Castellan QT-60 | GEN-T4S | 60 | 48 | 55 | 0.915 |   |   | Tier 4 final | DOC and DPF | CX2699902 | 60 | active |
| G-121 | 150 kVA quiet genset | generator | Castellan QT-150 | GEN-T4SCR | 150 | 120 | 140 | 0.93 |   |   | Tier 4 final | DOC, DPF and SCR (urea) | CX3131583 | 150 | active |
| G-122 | 150 kVA quiet genset | generator | Castellan QT-150 | GEN-T4SCR | 150 | 120 | 140 | 0.93 |   |   | Tier 4 final | DOC, DPF and SCR (urea) | CX3283992 | 150 | active |
| G-123 | 150 kVA quiet genset | generator | Castellan QT-150 | GEN-T4SCR | 150 | 120 | 140 | 0.93 |   |   | Tier 4 final | DOC, DPF and SCR (urea) | CX2317735 | 150 | active |
| G-124 | 150 kVA quiet genset | generator | Castellan QT-150 | GEN-T4SCR | 150 | 120 | 140 | 0.93 |   |   | Tier 4 final | DOC, DPF and SCR (urea) | CX7574313 | 150 | active |
| G-125 | 150 kVA quiet genset | generator | Castellan QT-150 | GEN-T4SCR | 150 | 120 | 140 | 0.93 |   |   | Tier 4 final | DOC, DPF and SCR (urea) | CX1926272 | 150 | active |
| G-126 | 150 kVA quiet genset | generator | Castellan QT-150 | GEN-T4SCR | 150 | 120 | 140 | 0.93 |   |   | Tier 4 final | DOC, DPF and SCR (urea) | CX3306807 | 150 | active |
| G-127 | 150 kVA quiet genset | generator | Castellan QT-150 | GEN-T4SCR | 150 | 120 | 140 | 0.93 |   |   | Tier 4 final | DOC, DPF and SCR (urea) | CX7315555 | 150 | active |
| G-128 | 150 kVA quiet genset | generator | Castellan QT-150 | GEN-T4SCR | 150 | 120 | 140 | 0.93 |   |   | Tier 4 final | DOC, DPF and SCR (urea) | CX4413403 | 150 | active |
| G-141 | 1400 A studio genset | generator | Norvik SL-1400 | GEN-T4SCR | 200 | 160 | 185 | 0.935 |   |   | Tier 4 final | DOC, DPF and SCR (urea) | NV5652778 | 160 | active |
| G-142 | 1400 A studio genset | generator | Norvik SL-1400 | GEN-T4SCR | 200 | 160 | 185 | 0.935 |   |   | Tier 4 final | DOC, DPF and SCR (urea) | NV6940396 | 160 | active |

… (20 more rows and more columns in the original file)

**Table: logger\_assignment** (39 rows)

| assignment\_id | logger\_sn | vendor | unit\_id | valid\_from\_utc | valid\_to\_utc | valid\_from\_pacific | valid\_to\_pacific | differs\_from\_v3 | evidence | source\_file | source\_ref |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | PLI-7312 | PowerLine Insight | G-101 | 2026-01-01T08:00:00Z |   | 2026-01-01T00:00:00-0800 |   | 0 | v3 logger list. Confirmed: engine hour meter and logger running hours agree for the half. | mpdb\_v3.sqlite | units.unit\_id=G-101; shop log meter reads |
| 2 | PLI-7315 | PowerLine Insight | G-102 | 2026-01-01T08:00:00Z |   | 2026-01-01T00:00:00-0800 |   | 0 | v3 logger list. Confirmed: engine hour meter and logger running hours agree for the half. | mpdb\_v3.sqlite | units.unit\_id=G-102; shop log meter reads |
| 3 | PLI-7318 | PowerLine Insight | G-103 | 2026-01-01T08:00:00Z |   | 2026-01-01T00:00:00-0800 |   | 0 | v3 logger list. Confirmed: engine hour meter and logger running hours agree for the half. | mpdb\_v3.sqlite | units.unit\_id=G-103; shop log meter reads |
| 4 | PLI-7321 | PowerLine Insight | G-104 | 2026-01-01T08:00:00Z |   | 2026-01-01T00:00:00-0800 |   | 0 | v3 logger list. Confirmed: engine hour meter and logger running hours agree for the half. | mpdb\_v3.sqlite | units.unit\_id=G-104; shop log meter reads |
| 5 | PLI-7324 | PowerLine Insight | G-105 | 2026-01-01T08:00:00Z |   | 2026-01-01T00:00:00-0800 |   | 0 | v3 logger list. Confirmed: engine hour meter and logger running hours agree for the half. | mpdb\_v3.sqlite | units.unit\_id=G-105; shop log meter reads |
| 6 | VT-20411 | VolTrak | G-121 | 2026-01-01T08:00:00Z |   | 2026-01-01T00:00:00-0800 |   | 0 | v3 logger list. Confirmed: engine hour meter and logger running hours agree for the half. | mpdb\_v3.sqlite | units.unit\_id=G-121; shop log meter reads |
| 7 | VT-20412 | VolTrak | G-122 | 2026-01-01T08:00:00Z |   | 2026-01-01T00:00:00-0800 |   | 0 | v3 logger list. Confirmed: engine hour meter and logger running hours agree for the half. | mpdb\_v3.sqlite | units.unit\_id=G-122; shop log meter reads |
| 8 | VT-20415 | VolTrak | G-123 | 2026-01-01T08:00:00Z |   | 2026-01-01T00:00:00-0800 |   | 0 | v3 logger list. Confirmed: engine hour meter and logger running hours agree for the half. | mpdb\_v3.sqlite | units.unit\_id=G-123; shop log meter reads |
| 9 | VT-20416 | VolTrak | G-124 | 2026-01-01T08:00:00Z |   | 2026-01-01T00:00:00-0800 |   | 0 | v3 logger list. Confirmed: engine hour meter and logger running hours agree for the half. | mpdb\_v3.sqlite | units.unit\_id=G-124; shop log meter reads |
| 10 | VT-20421 | VolTrak | G-126 | 2026-01-01T08:00:00Z |   | 2026-01-01T00:00:00-0800 |   | 0 | v3 logger list. Confirmed: engine hour meter and logger running hours agree for the half. | mpdb\_v3.sqlite | units.unit\_id=G-126; shop log meter reads |
| 11 | VT-20427 | VolTrak | G-128 | 2026-01-01T08:00:00Z |   | 2026-01-01T00:00:00-0800 |   | 0 | v3 logger list. Confirmed: engine hour meter and logger running hours agree for the half. | mpdb\_v3.sqlite | units.unit\_id=G-128; shop log meter reads |
| 12 | VT-20430 | VolTrak | G-141 | 2026-01-01T08:00:00Z |   | 2026-01-01T00:00:00-0800 |   | 0 | v3 logger list. Confirmed: engine hour meter and logger running hours agree for the half. | mpdb\_v3.sqlite | units.unit\_id=G-141; shop log meter reads |
| 13 | VT-20433 | VolTrak | G-142 | 2026-01-01T08:00:00Z |   | 2026-01-01T00:00:00-0800 |   | 0 | v3 logger list. Confirmed: engine hour meter and logger running hours agree for the half. | mpdb\_v3.sqlite | units.unit\_id=G-142; shop log meter reads |
| 14 | VT-20436 | VolTrak | G-144 | 2026-01-01T08:00:00Z |   | 2026-01-01T00:00:00-0800 |   | 0 | v3 logger list. Confirmed: engine hour meter and logger running hours agree for the half. | mpdb\_v3.sqlite | units.unit\_id=G-144; shop log meter reads |
| 15 | PLI-7350 | PowerLine Insight | G-146 | 2026-01-01T08:00:00Z |   | 2026-01-01T00:00:00-0800 |   | 0 | v3 logger list. Confirmed: engine hour meter and logger running hours agree for the half. | mpdb\_v3.sqlite | units.unit\_id=G-146; shop log meter reads |

… (24 more rows in the original file)

**Table: production** (36 rows)

| production\_id | working\_title | client | source\_file | source\_ref |
|---|---|---|---|---|
| P-540 | Vantage Point | Kestrel Commercials | mpdb\_v3.sqlite | productions.prod\_id=P-540 |
| P-541 | The Long Siding | Redstart Studios | mpdb\_v3.sqlite | productions.prod\_id=P-541 |
| P-542 | Marigold County | Kestrel Commercials | mpdb\_v3.sqlite | productions.prod\_id=P-542 |
| P-543 | Cinder Road | Palisade Content Group | mpdb\_v3.sqlite | productions.prod\_id=P-543 |
| P-544 | Second Harvest | Merrow Ridge Pictures | mpdb\_v3.sqlite | productions.prod\_id=P-544 |
| P-545 | Glasshouse | Palisade Content Group | mpdb\_v3.sqlite | productions.prod\_id=P-545 |
| P-546 | Tidewater S1 | Kestrel Commercials | mpdb\_v3.sqlite | productions.prod\_id=P-546 |
| P-547 | Bright Angel | Merrow Ridge Pictures | mpdb\_v3.sqlite | productions.prod\_id=P-547 |
| P-548 | Harbor Kings S1 | Redstart Studios | mpdb\_v3.sqlite | productions.prod\_id=P-548 |
| P-549 | Parallel Parking | Kestrel Commercials | mpdb\_v3.sqlite | productions.prod\_id=P-549 |
| P-550 | Mesa Verde Drive | Palisade Content Group | mpdb\_v3.sqlite | productions.prod\_id=P-550 |
| P-551 | Old Growth | Longbow Features | mpdb\_v3.sqlite | productions.prod\_id=P-551 |
| P-552 | Halfway House | Merrow Ridge Pictures | mpdb\_v3.sqlite | productions.prod\_id=P-552 |
| P-553 | Kite Season | Redstart Studios | mpdb\_v3.sqlite | productions.prod\_id=P-553 |
| P-554 | Night Register | Kestrel Commercials | mpdb\_v3.sqlite | productions.prod\_id=P-554 |

… (21 more rows in the original file)

**Table: contract\_line** (50 rows)

| contract\_line\_id | production\_id | unit\_id | description | out\_utc | in\_utc | out\_pacific | in\_pacific | period\_cut | location | desk | notes | source\_file | source\_ref |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C26-0020-01 | P-601 | G-141 | 1400 A studio genset | 2026-01-19T14:00:00Z | 2026-03-27T17:00:00Z | 2026-01-19T06:00:00-0800 | 2026-03-27T10:00:00-0700 |   | Placerita Canyon ranch, Santa Clarita | C. Berry |   | rental\_contract\_lines\_H1-2026.xlsx | Lines row 2 |
| C26-0020-02 | P-601 | G-124 | 150 kVA quiet genset | 2026-01-19T14:00:00Z | 2026-03-27T17:00:00Z | 2026-01-19T06:00:00-0800 | 2026-03-27T10:00:00-0700 |   | Placerita Canyon ranch, Santa Clarita | D. Park |   | rental\_contract\_lines\_H1-2026.xlsx | Lines row 3 |
| C26-0020-03 | P-601 | G-103 | 60 kVA quiet genset | 2026-02-02T14:00:00Z | 2026-03-20T18:00:00Z | 2026-02-02T06:00:00-0800 | 2026-03-20T11:00:00-0700 |   | Placerita Canyon ranch, Santa Clarita | D. Park |   | rental\_contract\_lines\_H1-2026.xlsx | Lines row 4 |
| C26-0020-04 | P-601 | B-05 | 225 kWh battery trailer | 2026-02-09T14:00:00Z | 2026-03-20T19:00:00Z | 2026-02-09T06:00:00-0800 | 2026-03-20T12:00:00-0700 |   | Placerita Canyon ranch, Santa Clarita | C. Berry |   | rental\_contract\_lines\_H1-2026.xlsx | Lines row 5 |
| C26-0020-05 | P-601 | B-03 | 90 kWh battery cart | 2026-03-02T14:00:00Z | 2026-03-27T16:00:00Z | 2026-03-02T06:00:00-0800 | 2026-03-27T09:00:00-0700 |   | Placerita Canyon ranch, Santa Clarita | C. Berry |   | rental\_contract\_lines\_H1-2026.xlsx | Lines row 6 |
| C26-0027-01 | P-602 | G-143 | 1400 A studio genset | 2026-04-20T13:00:00Z | 2026-05-23T06:00:00Z | 2026-04-20T06:00:00-0700 | 2026-05-22T23:00:00-0700 |   | Outer Harbor warehouse, San Pedro | D. Park |   | rental\_contract\_lines\_H1-2026.xlsx | Lines row 7 |
| C26-0027-02 | P-602 | G-126 | 150 kVA quiet genset | 2026-04-20T13:00:00Z | 2026-06-20T06:00:00Z | 2026-04-20T06:00:00-0700 | 2026-06-19T23:00:00-0700 |   | Outer Harbor warehouse, San Pedro | D. Park |   | rental\_contract\_lines\_H1-2026.xlsx | Lines row 8 |
| C26-0027-03 | P-602 | G-143 | 1400 A studio genset | 2026-06-01T13:00:00Z | 2026-06-20T06:00:00Z | 2026-06-01T06:00:00-0700 | 2026-06-19T23:00:00-0700 |   | Outer Harbor warehouse, San Pedro | D. Park |   | rental\_contract\_lines\_H1-2026.xlsx | Lines row 9 |
| C26-0027-04 | P-602 | B-07 | 225 kWh battery trailer | 2026-05-04T13:00:00Z | 2026-06-13T03:00:00Z | 2026-05-04T06:00:00-0700 | 2026-06-12T20:00:00-0700 |   | Outer Harbor warehouse, San Pedro | D. Park |   | rental\_contract\_lines\_H1-2026.xlsx | Lines row 10 |
| C26-0034-01 | P-603 | G-121 | 150 kVA quiet genset | 2026-02-02T14:00:00Z | 2026-03-27T05:00:00Z | 2026-02-02T06:00:00-0800 | 2026-03-26T22:00:00-0700 |   | Stage 9 backlot, Culver City | D. Park |   | rental\_contract\_lines\_H1-2026.xlsx | Lines row 11 |
| C26-0034-02 | P-603 | G-122 | 150 kVA quiet genset | 2026-02-09T14:00:00Z | 2026-03-14T04:00:00Z | 2026-02-09T06:00:00-0800 | 2026-03-13T21:00:00-0700 |   | Stage 9 backlot, Culver City | C. Berry |   | rental\_contract\_lines\_H1-2026.xlsx | Lines row 12 |
| C26-0034-03 | P-603 | B-01 | 90 kWh battery cart | 2026-02-02T14:00:00Z | 2026-03-27T05:00:00Z | 2026-02-02T06:00:00-0800 | 2026-03-26T22:00:00-0700 |   | Stage 9 backlot, Culver City | D. Park | house power available for charging | rental\_contract\_lines\_H1-2026.xlsx | Lines row 13 |
| C26-0041-01 | P-604 | G-162 | 1400 A studio genset | 2026-01-05T13:30:00Z | 2026-02-28T07:00:00Z | 2026-01-05T05:30:00-0800 | 2026-02-27T23:00:00-0800 |   | Chavez Ridge, Los Angeles | D. Park |   | rental\_contract\_lines\_H1-2026.xlsx | Lines row 14 |
| C26-0041-02 | P-604 | G-163 | 1400 A studio genset | 2026-01-12T14:00:00Z | 2026-02-21T07:00:00Z | 2026-01-12T06:00:00-0800 | 2026-02-20T23:00:00-0800 |   | Chavez Ridge, Los Angeles | C. Berry |   | rental\_contract\_lines\_H1-2026.xlsx | Lines row 15 |
| C26-0048-01 | P-605 | G-142 | 1400 A studio genset | 2026-03-02T14:00:00Z | 2026-04-11T06:00:00Z | 2026-03-02T06:00:00-0800 | 2026-04-10T23:00:00-0700 |   | Spring St, Downtown LA | D. Park |   | rental\_contract\_lines\_H1-2026.xlsx | Lines row 16 |

… (35 more rows in the original file)

**Table: telematics\_voltrak\_raw** (10,669 rows)

| source\_row | device\_sn | ts\_hour\_utc | received\_utc | run\_min | kw\_avg\_running | kwh\_reg | fuel\_gal\_reg | run\_h\_reg | status | reason | source\_file | source\_ref |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | VT-20441 | 2026-01-05T14:00Z | 2026-01-05T15:00:25Z | 24 | 20.4 | 85353.5 | 7231.89 | 3843.31 | used |   | telematics\_voltrak\_export\_H1-2026.csv | row 2 |
| 3 | VT-20447 | 2026-01-05T14:00Z | 2026-01-05T15:00:35Z | 36 | 28.8 | 15461.5 | 3415.01 | 326.09 | used |   | telematics\_voltrak\_export\_H1-2026.csv | row 3 |
| 4 | VT-20442 | 2026-01-05T14:00Z | 2026-01-05T15:02:13Z | 10 | 22.4 | 32452.3 | 8037.12 | 2013.27 | used |   | telematics\_voltrak\_export\_H1-2026.csv | row 4 |
| 5 | VT-20441 | 2026-01-05T15:00Z | 2026-01-05T16:02:02Z | 60 | 20.9 | 85374.4 | 7235.91 | 3844.31 | used |   | telematics\_voltrak\_export\_H1-2026.csv | row 5 |
| 6 | VT-20442 | 2026-01-05T15:00Z | 2026-01-05T16:02:15Z | 60 | 20.1 | 32472.4 | 8041.03 | 2014.27 | used |   | telematics\_voltrak\_export\_H1-2026.csv | row 6 |
| 7 | VT-20447 | 2026-01-05T15:00Z | 2026-01-05T16:02:50Z | 60 | 28.9 | 15490.4 | 3419.56 | 327.09 | used |   | telematics\_voltrak\_export\_H1-2026.csv | row 7 |
| 8 | VT-20441 | 2026-01-05T16:00Z | 2026-01-05T17:00:43Z | 60 | 42.3 | 85416.7 | 7241.43 | 3845.31 | used |   | telematics\_voltrak\_export\_H1-2026.csv | row 8 |
| 9 | VT-20447 | 2026-01-05T16:00Z | 2026-01-05T17:01:48Z | 60 | 64.3 | 15554.7 | 3426.39 | 328.09 | used |   | telematics\_voltrak\_export\_H1-2026.csv | row 9 |
| 10 | VT-20442 | 2026-01-05T16:00Z | 2026-01-05T17:02:05Z | 60 | 45.2 | 32517.6 | 8046.6 | 2015.27 | used |   | telematics\_voltrak\_export\_H1-2026.csv | row 10 |
| 11 | VT-20447 | 2026-01-05T17:00Z | 2026-01-05T18:01:46Z | 60 | 58 | 15612.7 | 3432.91 | 329.09 | used |   | telematics\_voltrak\_export\_H1-2026.csv | row 11 |
| 12 | VT-20441 | 2026-01-05T17:00Z | 2026-01-05T18:02:29Z | 60 | 41 | 85457.7 | 7246.85 | 3846.31 | used |   | telematics\_voltrak\_export\_H1-2026.csv | row 12 |
| 13 | VT-20442 | 2026-01-05T17:00Z | 2026-01-05T18:02:49Z | 60 | 42.1 | 32559.7 | 8051.99 | 2016.27 | used |   | telematics\_voltrak\_export\_H1-2026.csv | row 13 |
| 14 | VT-20441 | 2026-01-05T18:00Z | 2026-01-05T19:00:55Z | 60 | 45.7 | 85503.4 | 7252.58 | 3847.31 | used |   | telematics\_voltrak\_export\_H1-2026.csv | row 14 |
| 15 | VT-20442 | 2026-01-05T18:00Z | 2026-01-05T19:01:04Z | 60 | 44.6 | 32604.3 | 8057.53 | 2017.27 | used |   | telematics\_voltrak\_export\_H1-2026.csv | row 15 |
| 16 | VT-20447 | 2026-01-05T18:00Z | 2026-01-05T19:02:48Z | 60 | 60.5 | 15673.2 | 3439.63 | 330.09 | used |   | telematics\_voltrak\_export\_H1-2026.csv | row 16 |

… (10,654 more rows in the original file)

**Table: telematics\_powerline\_raw** (3,526 rows)

| source\_row | logger | hour\_start\_pacific | run\_min | avg\_kva | avg\_pf | avg\_fuel\_l\_per\_h | status | reason | source\_file | source\_ref |
|---|---|---|---|---|---|---|---|---|---|---|
| 5 | PLI-7312 | 04/07/2026 07:00 | 15 | 11.3 | 0.82 | 5.08 | used |   | telematics\_powerline\_insight\_H1-2026.csv | row 5 |
| 6 | PLI-7312 | 04/07/2026 08:00 | 60 | 12.5 | 0.81 | 5.32 | used |   | telematics\_powerline\_insight\_H1-2026.csv | row 6 |
| 7 | PLI-7312 | 04/07/2026 09:00 | 60 | 23.7 | 0.86 | 7.74 | used |   | telematics\_powerline\_insight\_H1-2026.csv | row 7 |
| 8 | PLI-7312 | 04/07/2026 10:00 | 60 | 22.9 | 0.9 | 8.01 | used |   | telematics\_powerline\_insight\_H1-2026.csv | row 8 |
| 9 | PLI-7312 | 04/07/2026 11:00 | 60 | 26.1 | 0.8 | 7.9 | used |   | telematics\_powerline\_insight\_H1-2026.csv | row 9 |
| 10 | PLI-7312 | 04/07/2026 12:00 | 60 | 21.1 | 0.89 | 7.4 | used |   | telematics\_powerline\_insight\_H1-2026.csv | row 10 |
| 11 | PLI-7312 | 04/07/2026 13:00 | 60 | 21.3 | 0.9 | 7.58 | used |   | telematics\_powerline\_insight\_H1-2026.csv | row 11 |
| 12 | PLI-7312 | 04/07/2026 14:00 | 60 | 12.4 | 0.86 | 5.47 | used |   | telematics\_powerline\_insight\_H1-2026.csv | row 12 |
| 13 | PLI-7312 | 04/07/2026 15:00 | 60 | 21.3 | 0.9 | 7.59 | used |   | telematics\_powerline\_insight\_H1-2026.csv | row 13 |
| 14 | PLI-7312 | 04/07/2026 16:00 | 60 | 23.8 | 0.87 | 7.86 | used |   | telematics\_powerline\_insight\_H1-2026.csv | row 14 |
| 15 | PLI-7312 | 04/07/2026 17:00 | 60 | 22.4 | 0.86 | 7.6 | used |   | telematics\_powerline\_insight\_H1-2026.csv | row 15 |
| 16 | PLI-7312 | 04/07/2026 18:00 | 60 | 24 | 0.84 | 7.91 | used |   | telematics\_powerline\_insight\_H1-2026.csv | row 16 |
| 17 | PLI-7312 | 04/07/2026 19:00 | 60 | 22.7 | 0.91 | 7.95 | used |   | telematics\_powerline\_insight\_H1-2026.csv | row 17 |
| 18 | PLI-7312 | 04/07/2026 20:00 | 17 | 15.2 | 0.85 | 6.05 | used |   | telematics\_powerline\_insight\_H1-2026.csv | row 18 |
| 19 | PLI-7312 | 04/08/2026 08:00 | 23 | 12.5 | 0.82 | 5.37 | used |   | telematics\_powerline\_insight\_H1-2026.csv | row 19 |

… (3,511 more rows in the original file)

**Table: run\_gap** (10 rows)

| gap\_id | unit\_id | logger\_sn | contract\_line\_id | from\_pacific | to\_pacific | run\_h | kwh | engine\_gal | kw\_avg | scale\_on\_donor\_kw | donor\_days | quality\_code | source\_file | source\_ref |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | G-121 | VT-20411 | C26-0034-01 | 2026-02-16T20:00:00-0800 | 2026-02-20T06:00:00-0800 | 37.35 | 1247.3 | 132.5 | 33.4 | 0.911 | 2026-02-17 from 2026-02-16, 2026-02-18 from 2026-02-16, 2026-02-19 from 2026-02-20 | R | telematics\_voltrak\_export\_H1-2026.csv | rows 3468 and 3813 |
| 2 | G-124 | VT-20416 | C26-0020-02 | 2026-02-17T00:00:00-0800 | 2026-02-20T00:00:00-0800 | 42.58 | 796.3 | 112.6 | 18.7 | 1.123 | 2026-02-17 from 2026-02-16, 2026-02-18 from 2026-02-16, 2026-02-19 from 2026-02-20 | R | telematics\_voltrak\_export\_H1-2026.csv | rows 3481 and 3799 |
| 3 | G-126 | VT-20421 | C26-0027-02 | 2026-06-05T23:00:00-0700 | 2026-06-11T09:00:00-0700 | 12.69 | 263.6 | 35.2 | 20.8 | 0.809 | 2026-06-08 from 2026-06-05 | R | telematics\_voltrak\_export\_H1-2026.csv | rows 9824 and 10029 |
| 4 | G-128 | VT-20427 | C26-0055-02 | 2026-05-04T21:00:00-0700 | 2026-05-07T06:00:00-0700 | 27.88 | 652.5 | 81.9 | 23.4 | 0.823 | 2026-05-05 from 2026-05-04, 2026-05-06 from 2026-05-07 | R | telematics\_voltrak\_export\_H1-2026.csv | rows 8411 and 8533 |
| 5 | G-142 | VT-20433 | C26-0048-01 | 2026-03-20T20:00:00-0700 | 2026-03-27T08:00:00-0700 | 38.92 | 1872.1 | 186.9 | 48.1 | 1.203 | 2026-03-23 from 2026-03-20, 2026-03-24 from 2026-03-27, 2026-03-25 from 2026-03-27 | R | telematics\_voltrak\_export\_H1-2026.csv | rows 6513 and 6830 |
| 6 | G-144 | VT-20436 | C26-0111-01 | 2026-01-26T22:00:00-0800 | 2026-01-30T08:00:00-0800 | 38.27 | 1547.3 | 166.6 | 40.4 | 1.167 | 2026-01-27 from 2026-01-26, 2026-01-28 from 2026-01-26, 2026-01-29 from 2026-01-30 | R | telematics\_voltrak\_export\_H1-2026.csv | rows 1324 and 1737 |
| 7 | G-144 | VT-20436 | C26-0062-03 | 2026-06-12T17:00:00-0700 | 2026-06-18T04:00:00-0700 | 36.6 | 1478.4 | 158.8 | 40.4 | 0.79 | 2026-06-15 from 2026-06-12, 2026-06-16 from 2026-06-18, 2026-06-17 from 2026-06-18 | R | telematics\_voltrak\_export\_H1-2026.csv | rows 10155 and 10346 |
| 8 | G-164 | VT-20447 | C26-0081-03 | 2026-01-19T21:00:00-0800 | 2026-01-21T06:00:00-0800 | 11.92 | 623.3 | 73 | 52.3 | 1.025 | 2026-01-20 from 2026-01-19 | R | telematics\_voltrak\_export\_H1-2026.csv | rows 753 and 896 |
| 9 | G-165 | VT-20449 | C26-0069-01 | 2026-02-06T23:00:00-0800 | 2026-02-13T07:00:00-0800 | 24.04 | 884.4 | 121.9 | 36.8 | 1.016 | 2026-02-09 from 2026-02-06, 2026-02-10 from 2026-02-13 | R | telematics\_voltrak\_export\_H1-2026.csv | rows 2599 and 3227 |
| 10 | G-145 | PLI-7347 | C26-0076-02 | 2026-05-08T20:00:00-0700 | 2026-05-18T09:00:00-0700 | 64.3 | 3406.3 | 328.5 | 53 | 1.074 | 2026-05-11 from 2026-05-08, 2026-05-12 from 2026-05-08, 2026-05-13 from 2026-05-08, 2026-05-14 from 2026-05-18, 2026-05-15 from 2026-05-18 | E | shop\_service\_log\_H1-2026.xlsx | Shop log rows 57, 78 (hours); Dispensed tickets on C26-0076-02 (fuel) |

**Table: run\_hour** (14,357 rows)

| unit\_id | hour\_utc | hour\_pacific | contract\_line\_id | use\_type | run\_min | kw\_running | kwh | engine\_gal | engine\_gal\_code | load\_fraction | nox\_g | pm\_g | nox\_g\_low | nox\_g\_high | factor\_set |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| G-101 | 2026-04-07T14:00:00Z | 2026-04-07T07:00:00-0700 | C26-0076-03 | production | 15 | 9.266 | 2.3165 | 0.3355 | M | 0.193 | 9.9242 | 0.0304 | 8.9318 | 14.4707 | QT60 |
| G-101 | 2026-04-07T15:00:00Z | 2026-04-07T08:00:00-0700 | C26-0076-03 | production | 60 | 10.125 | 10.125 | 1.4054 | M | 0.2109 | 43.377 | 0.1328 | 39.0393 | 60.3984 | QT60 |
| G-101 | 2026-04-07T16:00:00Z | 2026-04-07T09:00:00-0700 | C26-0076-03 | production | 60 | 20.382 | 20.382 | 2.0447 | M | 0.4246 | 87.3196 | 0.2673 | 78.5876 | 90.4351 | QT60 |
| G-101 | 2026-04-07T17:00:00Z | 2026-04-07T10:00:00-0700 | C26-0076-03 | production | 60 | 20.61 | 20.61 | 2.116 | M | 0.4294 | 88.2964 | 0.2703 | 79.4668 | 91.1028 | QT60 |
| G-101 | 2026-04-07T18:00:00Z | 2026-04-07T11:00:00-0700 | C26-0076-03 | production | 60 | 20.88 | 20.88 | 2.087 | M | 0.435 | 89.4531 | 0.2738 | 80.5078 | 91.8935 | QT60 |
| G-101 | 2026-04-07T19:00:00Z | 2026-04-07T12:00:00-0700 | C26-0076-03 | production | 60 | 18.779 | 18.779 | 1.9549 | M | 0.3912 | 80.4521 | 0.2463 | 72.4069 | 85.7409 | QT60 |
| G-101 | 2026-04-07T20:00:00Z | 2026-04-07T13:00:00-0700 | C26-0076-03 | production | 60 | 19.17 | 19.17 | 2.0024 | M | 0.3994 | 82.1272 | 0.2514 | 73.9145 | 86.8859 | QT60 |
| G-101 | 2026-04-07T21:00:00Z | 2026-04-07T14:00:00-0700 | C26-0076-03 | production | 60 | 10.664 | 10.664 | 1.445 | M | 0.2222 | 45.6862 | 0.1399 | 41.1176 | 61.9768 | QT60 |
| G-101 | 2026-04-07T22:00:00Z | 2026-04-07T15:00:00-0700 | C26-0076-03 | production | 60 | 19.17 | 19.17 | 2.0051 | M | 0.3994 | 82.1272 | 0.2514 | 73.9145 | 86.8859 | QT60 |
| G-101 | 2026-04-07T23:00:00Z | 2026-04-07T16:00:00-0700 | C26-0076-03 | production | 60 | 20.706 | 20.706 | 2.0764 | M | 0.4314 | 88.7077 | 0.2716 | 79.8369 | 91.3839 | QT60 |
| G-101 | 2026-04-08T00:00:00Z | 2026-04-07T17:00:00-0700 | C26-0076-03 | production | 60 | 19.264 | 19.264 | 2.0077 | M | 0.4013 | 82.5299 | 0.2526 | 74.2769 | 87.1611 | QT60 |
| G-101 | 2026-04-08T01:00:00Z | 2026-04-07T18:00:00-0700 | C26-0076-03 | production | 60 | 20.16 | 20.16 | 2.0896 | M | 0.42 | 86.3685 | 0.2644 | 77.7317 | 89.785 | QT60 |
| G-101 | 2026-04-08T02:00:00Z | 2026-04-07T19:00:00-0700 | C26-0076-03 | production | 60 | 20.657 | 20.657 | 2.1002 | M | 0.4304 | 88.4977 | 0.2709 | 79.648 | 91.2404 | QT60 |
| G-101 | 2026-04-08T03:00:00Z | 2026-04-07T20:00:00-0700 | C26-0076-03 | production | 17 | 12.92 | 3.6607 | 0.4528 | M | 0.2692 | 15.6829 | 0.048 | 14.1146 | 19.4319 | QT60 |
| G-101 | 2026-04-08T15:00:00Z | 2026-04-08T08:00:00-0700 | C26-0076-03 | production | 23 | 10.25 | 3.9292 | 0.5438 | M | 0.2135 | 16.8332 | 0.0515 | 15.1498 | 23.293 | QT60 |

… (14,342 more rows and more columns in the original file)

**Table: meter\_check** (24 rows)

| unit\_id | meter\_from | meter\_to | meter\_to\_date | meter\_h | logger\_h | difference\_h | source\_file | source\_ref |
|---|---|---|---|---|---|---|---|---|
| G-101 | 5927.3 | 6374.2 | 2026-05-26 | 446.9 | 446.9 | 0 | shop\_service\_log\_H1-2026.xlsx | Shop log rows 2 and 84 |
| G-102 | 7289.2 | 7289.2 | 2026-01-02 | 0 | 0 | 0 | shop\_service\_log\_H1-2026.xlsx | Shop log rows 3 and 3 |
| G-103 | 8490 | 8932.4 | 2026-03-24 | 442.4 | 442.4 | 0 | shop\_service\_log\_H1-2026.xlsx | Shop log rows 4 and 49 |
| G-104 | 9454.9 | 9454.9 | 2026-01-02 | 0 | 0 | 0 | shop\_service\_log\_H1-2026.xlsx | Shop log rows 5 and 5 |
| G-105 | 1702.8 | 2193.3 | 2026-04-29 | 490.5 | 490.6 | 0.1 | shop\_service\_log\_H1-2026.xlsx | Shop log rows 6 and 73 |
| G-121 | 6487.7 | 6953.2 | 2026-06-03 | 465.5 | 465.5 | 0 | shop\_service\_log\_H1-2026.xlsx | Shop log rows 7 and 87 |
| G-122 | 6221.2 | 6511.2 | 2026-04-13 | 290 | 290 | 0 | shop\_service\_log\_H1-2026.xlsx | Shop log rows 8 and 61 |
| G-123 | 4478.3 | 4954.3 | 2026-04-01 | 476 | 476 | 0 | shop\_service\_log\_H1-2026.xlsx | Shop log rows 9 and 51 |
| G-124 | 3537.9 | 4260.7 | 2026-04-09 | 722.8 | 722.8 | 0 | shop\_service\_log\_H1-2026.xlsx | Shop log rows 10 and 56 |
| G-125 | 2245 | 2460.9 | 2026-03-11 | 215.9 | 215.9 | 0 | shop\_service\_log\_H1-2026.xlsx | Shop log rows 11 and 41 |
| G-126 | 7560.3 | 8088.4 | 2026-06-23 | 528.1 | 528 | -0.1 | shop\_service\_log\_H1-2026.xlsx | Shop log rows 12 and 94 |
| G-127 | 9710.5 | 9952.7 | 2026-04-15 | 242.2 | 242.2 | 0 | shop\_service\_log\_H1-2026.xlsx | Shop log rows 13 and 70 |
| G-128 | 8037.7 | 8304.5 | 2026-05-16 | 266.8 | 266.7 | -0.1 | shop\_service\_log\_H1-2026.xlsx | Shop log rows 14 and 79 |
| G-141 | 7871.6 | 8538.2 | 2026-06-16 | 666.6 | 666.6 | 0 | shop\_service\_log\_H1-2026.xlsx | Shop log rows 15 and 91 |
| G-142 | 4117.1 | 4497.9 | 2026-05-21 | 380.8 | 380.8 | 0 | shop\_service\_log\_H1-2026.xlsx | Shop log rows 16 and 81 |

… (9 more rows in the original file)

**Table: shop\_log** (97 rows)

| source\_row | date\_pacific | unit\_id | job | engine\_hour\_meter | tech | remarks | source\_file | source\_ref |
|---|---|---|---|---|---|---|---|---|
| 2 | 2026-01-02 | G-101 | Meter read | 5927.3 | W. Cruz | start of year | shop\_service\_log\_H1-2026.xlsx | Shop log row 2 |
| 3 | 2026-01-02 | G-102 | Meter read | 7289.2 | P. Doan | start of year | shop\_service\_log\_H1-2026.xlsx | Shop log row 3 |
| 4 | 2026-01-02 | G-103 | Meter read | 8490 | W. Cruz | start of year | shop\_service\_log\_H1-2026.xlsx | Shop log row 4 |
| 5 | 2026-01-02 | G-104 | Meter read | 9454.9 | P. Doan | start of year | shop\_service\_log\_H1-2026.xlsx | Shop log row 5 |
| 6 | 2026-01-02 | G-105 | Meter read | 1702.8 | W. Cruz | start of year | shop\_service\_log\_H1-2026.xlsx | Shop log row 6 |
| 7 | 2026-01-02 | G-121 | Meter read | 6487.7 | M. Iglesias | start of year | shop\_service\_log\_H1-2026.xlsx | Shop log row 7 |
| 8 | 2026-01-02 | G-122 | Meter read | 6221.2 | P. Doan | start of year | shop\_service\_log\_H1-2026.xlsx | Shop log row 8 |
| 9 | 2026-01-02 | G-123 | Meter read | 4478.3 | W. Cruz | start of year | shop\_service\_log\_H1-2026.xlsx | Shop log row 9 |
| 10 | 2026-01-02 | G-124 | Meter read | 3537.9 | M. Iglesias | start of year | shop\_service\_log\_H1-2026.xlsx | Shop log row 10 |
| 11 | 2026-01-02 | G-125 | Meter read | 2245 | W. Cruz | start of year | shop\_service\_log\_H1-2026.xlsx | Shop log row 11 |
| 12 | 2026-01-02 | G-126 | Meter read | 7560.3 | M. Iglesias | start of year | shop\_service\_log\_H1-2026.xlsx | Shop log row 12 |
| 13 | 2026-01-02 | G-127 | Meter read | 9710.5 | M. Iglesias | start of year | shop\_service\_log\_H1-2026.xlsx | Shop log row 13 |
| 14 | 2026-01-02 | G-128 | Meter read | 8037.7 | P. Doan | start of year | shop\_service\_log\_H1-2026.xlsx | Shop log row 14 |
| 15 | 2026-01-02 | G-141 | Meter read | 7871.6 | W. Cruz | start of year | shop\_service\_log\_H1-2026.xlsx | Shop log row 15 |
| 16 | 2026-01-02 | G-142 | Meter read | 4117.1 | W. Cruz | start of year | shop\_service\_log\_H1-2026.xlsx | Shop log row 16 |

… (82 more rows in the original file)

**Table: fuel\_receipt** (9 rows)

| receipt\_id | receipt\_type | bol | received\_utc | received\_pacific | product | net\_gal | tank\_before\_gal | tank\_after\_gal | renewable\_fraction\_after | notes | source\_file | source\_ref |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Opening | opening stick |   | 2026-01-01T15:00:00Z | 2026-01-01T07:00:00-0800 | R99 | 5310 | 0 | 5310 | 0.99 | all R99 since Nov 2024 | fuel\_log\_H1-2026.xlsx | Yard tank receipts row 2 |
| PR-774102 | delivery | Pacific Rack 774102 | 2026-01-20T13:10:00Z | 2026-01-20T05:10:00-0800 | R99 | 7230 | 1863 | 9093 | 0.99 |   | fuel\_log\_H1-2026.xlsx | Yard tank receipts row 3 |
| PR-774655 | delivery | Pacific Rack 774655 | 2026-02-18T13:10:00Z | 2026-02-18T05:10:00-0800 | R99 | 7401 | 1836.5 | 9237.5 | 0.99 |   | fuel\_log\_H1-2026.xlsx | Yard tank receipts row 4 |
| PR-775310 | delivery | Pacific Rack 775310 | 2026-03-16T12:10:00Z | 2026-03-16T05:10:00-0700 | R99 | 7278 | 1632.3 | 8910.3 | 0.99 |   | fuel\_log\_H1-2026.xlsx | Yard tank receipts row 5 |
| PR-775984 | delivery | Pacific Rack 775984 | 2026-04-08T12:10:00Z | 2026-04-08T05:10:00-0700 | R99 | 7301 | 1528.6 | 8829.6 | 0.99 |   | fuel\_log\_H1-2026.xlsx | Yard tank receipts row 6 |
| PR-776201 | delivery | Pacific Rack 776201 | 2026-05-04T12:10:00Z | 2026-05-04T05:10:00-0700 | CARB ULSD clear | 6222 | 1534.5 | 7756.5 | 0.1959 | RD on allocation at rack | fuel\_log\_H1-2026.xlsx | Yard tank receipts row 7 |
| PR-776817 | delivery | Pacific Rack 776817 | 2026-05-21T12:10:00Z | 2026-05-21T05:10:00-0700 | CARB ULSD clear | 6118 | 1335.9 | 7453.9 | 0.0351 | RD on allocation at rack | fuel\_log\_H1-2026.xlsx | Yard tank receipts row 8 |
| PR-777450 | delivery | Pacific Rack 777450 | 2026-06-05T12:10:00Z | 2026-06-05T05:10:00-0700 | R99 | 7255 | 1197.8 | 8452.8 | 0.8547 |   | fuel\_log\_H1-2026.xlsx | Yard tank receipts row 9 |
| PR-778093 | delivery | Pacific Rack 778093 | 2026-06-19T12:10:00Z | 2026-06-19T05:10:00-0700 | R99 | 7235 | 1798 | 9033 | 0.9631 |   | fuel\_log\_H1-2026.xlsx | Yard tank receipts row 10 |

**Table: tank\_stick** (7 rows)

| stick\_utc | stick\_pacific | stick\_gal | book\_gal | difference\_gal | source\_file | source\_ref |
|---|---|---|---|---|---|---|
| 2026-01-01T15:00:00Z | 2026-01-01T07:00:00-0800 | 5310 | 5310 | 0 | fuel\_log\_H1-2026.xlsx | Yard tank sticks row 2 |
| 2026-02-01T15:00:00Z | 2026-02-01T07:00:00-0800 | 6370 | 6336.5 | 33.5 | fuel\_log\_H1-2026.xlsx | Yard tank sticks row 3 |
| 2026-03-01T15:00:00Z | 2026-03-01T07:00:00-0800 | 6000 | 5998.9 | 1.1 | fuel\_log\_H1-2026.xlsx | Yard tank sticks row 4 |
| 2026-04-01T14:00:00Z | 2026-04-01T07:00:00-0700 | 3180 | 3153.2 | 26.8 | fuel\_log\_H1-2026.xlsx | Yard tank sticks row 5 |
| 2026-05-01T14:00:00Z | 2026-05-01T07:00:00-0700 | 1780 | 1775.7 | 4.3 | fuel\_log\_H1-2026.xlsx | Yard tank sticks row 6 |
| 2026-06-01T14:00:00Z | 2026-06-01T07:00:00-0700 | 3960 | 3951.6 | 8.4 | fuel\_log\_H1-2026.xlsx | Yard tank sticks row 7 |
| 2026-07-01T00:00:00Z | 2026-06-30T17:00:00-0700 | 4850 | 4836.9 | 13.1 | fuel\_log\_H1-2026.xlsx | Yard tank sticks row 8 |

**Table: fuel\_ticket** (1,192 rows)

| ticket\_id | dispensed\_utc | dispensed\_pacific | time\_known | supplier | dispensed\_to | unit\_id | contract\_as\_written | contract\_line\_id | line\_match | use\_type | product\_as\_printed | dispensed\_gal | tank\_receipt\_id | renewable\_fraction | petroleum\_gal |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Y41003 | 2026-01-02T14:19:00Z | 2026-01-02T06:19:00-0800 | 1 | BSL-YARD | TRK-26 |   |   |   |   | truck | R99 | 53.5 | Opening | 0.99 | 0.535 |
| Y41004 | 2026-01-02T14:39:00Z | 2026-01-02T06:39:00-0800 | 1 | BSL-YARD | TRK-32 |   |   |   |   | truck | R99 | 36 | Opening | 0.99 | 0.36 |
| Y41005 | 2026-01-02T15:56:00Z | 2026-01-02T07:56:00-0800 | 1 | BSL-YARD | TRK-14 |   |   |   |   | truck | R99 | 60.8 | Opening | 0.99 | 0.608 |
| Y41006 | 2026-01-02T23:35:00Z | 2026-01-02T15:35:00-0800 | 1 | BSL-YARD | TRK-23 |   |   |   |   | truck | R99 | 44 | Opening | 0.99 | 0.44 |
| Y41007 | 2026-01-02T23:57:00Z | 2026-01-02T15:57:00-0800 | 1 | BSL-YARD | TRK-17 |   |   |   |   | truck | R99 | 65.5 | Opening | 0.99 | 0.655 |
| Y41008 | 2026-01-03T00:29:00Z | 2026-01-02T16:29:00-0800 | 1 | BSL-YARD | TRK-29 |   |   |   |   | truck | R99 | 30.6 | Opening | 0.99 | 0.306 |
| Y41009 | 2026-01-05T15:39:00Z | 2026-01-05T07:39:00-0800 | 1 | BSL-YARD | TRK-32 |   |   |   |   | truck | R99 | 34.7 | Opening | 0.99 | 0.347 |
| Y41010 | 2026-01-05T17:14:00Z | 2026-01-05T09:14:00-0800 | 1 | BSL-YARD | TRK-29 |   |   |   |   | truck | R99 | 53.4 | Opening | 0.99 | 0.534 |
| Y41011 | 2026-01-05T17:43:00Z | 2026-01-05T09:43:00-0800 | 1 | BSL-YARD | TRK-23 |   |   |   |   | truck | R99 | 52.9 | Opening | 0.99 | 0.529 |
| Y41012 | 2026-01-05T18:02:00Z | 2026-01-05T10:02:00-0800 | 1 | BSL-YARD | TRK-26 |   |   |   |   | truck | R99 | 36.8 | Opening | 0.99 | 0.368 |
| Y41013 | 2026-01-05T18:37:00Z | 2026-01-05T10:37:00-0800 | 1 | BSL-YARD | TRK-20 |   |   |   |   | truck | R99 | 65 | Opening | 0.99 | 0.65 |
| Y41014 | 2026-01-05T23:40:00Z | 2026-01-05T15:40:00-0800 | 1 | BSL-YARD | TRK-14 |   |   |   |   | truck | R99 | 49.7 | Opening | 0.99 | 0.497 |
| Y41015 | 2026-01-06T00:27:00Z | 2026-01-05T16:27:00-0800 | 1 | BSL-YARD | TRK-38 |   |   |   |   | truck | R99 | 42.1 | Opening | 0.99 | 0.421 |
| Y41016 | 2026-01-06T13:44:00Z | 2026-01-06T05:44:00-0800 | 1 | BSL-YARD | TRK-23 |   |   |   |   | truck | R99 | 51 | Opening | 0.99 | 0.51 |
| Y41017 | 2026-01-06T13:58:00Z | 2026-01-06T05:58:00-0800 | 1 | BSL-YARD | TRK-26 |   |   |   |   | truck | R99 | 52.7 | Opening | 0.99 | 0.527 |

… (1,177 more rows and more columns in the original file)

**Table: storage\_session** (292 rows)

| session\_id | unit\_id | contract\_line\_id | session\_type | start\_utc | end\_utc | start\_pacific | end\_pacific | kwh\_ac | charge\_source\_as\_logged | fed\_by\_unit\_id | fed\_by\_supply | quality\_code | evidence | status | reason |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S3101 | B-08 | C26-0111-04 | charge | 2026-01-12T02:56:00Z | 2026-01-12T06:42:00Z | 2026-01-11T18:56:00-0800 | 2026-01-11T22:42:00-0800 | 181.2 | DEPOT-SV |   | GRID-DEPOT | M | As logged | used |   |
| S3102 | B-08 | C26-0111-04 | discharge | 2026-01-12T19:00:00Z | 2026-01-13T01:18:00Z | 2026-01-12T11:00:00-0800 | 2026-01-12T17:18:00-0800 | 158.1 |   |   |   | M |   | used |   |
| S3103 | B-08 | C26-0111-04 | charge | 2026-01-13T01:33:00Z | 2026-01-13T04:58:00Z | 2026-01-12T17:33:00-0800 | 2026-01-12T20:58:00-0800 | 161.2 | DEPOT-SV |   | GRID-DEPOT | M | As logged | used |   |
| S3104 | B-08 | C26-0111-04 | discharge | 2026-01-13T18:12:00Z | 2026-01-14T00:12:00Z | 2026-01-13T10:12:00-0800 | 2026-01-13T16:12:00-0800 | 141.7 |   |   |   | M |   | used |   |
| S3105 | B-08 | C26-0111-04 | charge | 2026-01-14T03:34:00Z | 2026-01-14T08:06:00Z | 2026-01-13T19:34:00-0800 | 2026-01-14T00:06:00-0800 | 208 | DEPOT-SV |   | GRID-DEPOT | M | As logged | used |   |
| S3106 | B-08 | C26-0111-04 | discharge | 2026-01-14T17:45:00Z | 2026-01-15T01:37:00Z | 2026-01-14T09:45:00-0800 | 2026-01-14T17:37:00-0800 | 182.7 |   |   |   | M |   | used |   |
| S3107 | B-08 | C26-0111-04 | charge | 2026-01-16T02:13:00Z | 2026-01-16T06:38:00Z | 2026-01-15T18:13:00-0800 | 2026-01-15T22:38:00-0800 | 202.2 | DEPOT-SV |   | GRID-DEPOT | M | As logged | used |   |
| S3108 | B-08 | C26-0111-04 | discharge | 2026-01-16T17:00:00Z | 2026-01-17T01:15:00Z | 2026-01-16T09:00:00-0800 | 2026-01-16T17:15:00-0800 | 175.3 |   |   |   | M |   | used |   |
| S3109 | B-08 | C26-0111-04 | charge | 2026-01-19T03:33:00Z | 2026-01-19T07:38:00Z | 2026-01-18T19:33:00-0800 | 2026-01-18T23:38:00-0800 | 187.9 | DEPOT-SV |   | GRID-DEPOT | M | As logged | used |   |
| S3110 | B-08 | C26-0111-04 | discharge | 2026-01-19T18:44:00Z | 2026-01-20T01:26:00Z | 2026-01-19T10:44:00-0800 | 2026-01-19T17:26:00-0800 | 158.7 |   |   |   | M |   | used |   |
| S3111 | B-08 | C26-0111-04 | charge | 2026-01-20T03:11:00Z | 2026-01-20T06:43:00Z | 2026-01-19T19:11:00-0800 | 2026-01-19T22:43:00-0800 | 161.2 | DEPOT-SV |   | GRID-DEPOT | M | As logged | used |   |
| S3112 | B-08 | C26-0111-04 | discharge | 2026-01-20T19:53:00Z | 2026-01-21T02:42:00Z | 2026-01-20T11:53:00-0800 | 2026-01-20T18:42:00-0800 | 137.5 |   |   |   | M |   | used |   |

… (the rest is in the original file)

## mpdb\_v4\_release.xlsx

[Open the file](output/mpdb_v4_release.xlsx) · Excel workbook, 29 KB

**Sheet: Production results**

| Production results, first half of 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 January to 30 June 2026, Pacific time. CO2e total is direct plus purchased electricity. Biogenic CO2 and upstream fuel supply are outside it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Delivered = generated - generator to battery + battery discharged + fuel cell. NOx and PM come from one exhaust test and certification values, not from a meter. Quote NOx with its low and high, and as an estimate. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Corrected records: logger hours moved to the right unit, or recovered from the energy register after lost transmission. The energy itself was metered. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Production | Title | Client | Period | Generated, kWh | Generator to battery, kWh | Battery discharged, kWh | Fuel cell, kWh | Delivered, kWh | Petroleum diesel, gal | Renewable diesel, gal | Hydrogen, kg | Fossil CO2, kg | Biogenic CO2, kg (reported apart) | CH4, kg | N2O, kg |
| production\_id | working\_title | client | period | generated\_kwh | gen\_to\_storage\_kwh | storage\_discharged\_kwh | fuelcell\_kwh | delivered\_kwh | petroleum\_gal | renewable\_gal | h2\_kg | co2\_fossil\_kg | co2\_biogenic\_kg | ch4\_kg | n2o\_kg |
| P-601 | Saltgrass | Merrow Ridge Pictures | 2026H1 | 46884.3 | 5944 | 5094.8 | 0 | 46035.1 | 56.783 | 5621.52 | 0 | 579.754 | 51661.7 | 5.7351 | 5.3376 |
| P-602 | Low Tide Motel | Merrow Ridge Pictures | 2026H1 | 31227.4 | 0 | 2822.8 | 0 | 34050.2 | 1665.18 | 1989.62 | 0 | 17001.5 | 18284.6 | 3.6913 | 3.4355 |
| P-603 | The Understudy | Merrow Ridge Pictures | 2026H1 | 22373.3 | 0 | 1535 | 0 | 23908.3 | 25.667 | 2541.03 | 0 | 262.06 | 23352.1 | 2.5924 | 2.4127 |
| P-604 | Blackbird Summer | Redstart Studios | 2026H1 | 36022.7 | 0 | 0 | 0 | 36022.7 | 4493.11 | 258.39 | 0 | 45874.7 | 2374.6 | 4.799 | 4.4664 |
| P-605 | Hotel Cordova | Redstart Studios | 2026H1 | 51208.9 | 0 | 0 | 0 | 51208.9 | 5899.74 | 384.315 | 0 | 60236.4 | 3531.86 | 6.3469 | 5.907 |
| P-606 | Paper Lanterns | Palisade Content Group | 2026H1 | 18271.7 | 0 | 0 | 0 | 18271.7 | 125.565 | 2083.24 | 0 | 1282.02 | 19144.9 | 2.2309 | 2.0763 |
| P-607 | Deep Basin | Palisade Content Group | 2026H1 | 32809.5 | 0 | 0 | 0 | 32809.5 | 893.829 | 2913.29 | 0 | 9126 | 26773.2 | 3.8452 | 3.5787 |
| P-608 | Ninth &amp; Alameda | Longbow Features | 2026H1 | 56598.7 | 0 | 0 | 0 | 56598.7 | 6146.91 | 416.79 | 0 | 62760 | 3830.3 | 6.6293 | 6.1699 |
| P-609 | Copperline | Longbow Features | 2026H1 | 45107.1 | 3865.4 | 3320.2 | 0 | 44561.9 | 242.824 | 4655.18 | 0 | 2479.24 | 42781.1 | 4.947 | 4.6041 |
| P-610 | Harbor Kings S2 | Longbow Features | 2026H1 | 35646.8 | 0 | 0 | 0 | 35646.8 | 3964.05 | 227.376 | 0 | 40472.9 | 2089.58 | 4.2333 | 3.9399 |
| P-611 | Vela EV spot | Kestrel Commercials | 2026H1 | 1052.05 | 0 | 264.3 | 1729 | 3045.35 | 1.206 | 119.394 | 109.5 | 12.3133 | 1097.23 | 0.1218 | 0.1134 |
| P-612 | Norte Sportswear spot | Kestrel Commercials | 2026H1 | 1024.25 | 0 | 349.8 | 1999 | 3373.05 | 1.269 | 125.631 | 127.9 | 12.9565 | 1154.55 | 0.1282 | 0.1193 |
| P-613 | Quiet Hours | Redstart Studios | 2026H1 | 24994.1 | 2987 | 3844 | 5611 | 31462.1 | 1906.7 | 1150.4 | 346.2 | 19467.4 | 10572.2 | 3.0877 | 2.8737 |
| P-614 | Sundown League | Palisade Content Group | 2026H1 | 34045.9 | 0 | 2349.9 | 0 | 36395.8 | 41.334 | 4092.07 | 0 | 422.02 | 37606.1 | 4.1747 | 3.8854 |
| Total |   |   |   | 437267 | 12796.4 | 19580.8 | 9339 | 453390 | 25464.2 | 26578.2 | 583.6 | 259989 | 244254 | 52.5628 | 48.9199 |

… (more columns in the original file)

**Sheet: Energy alternatives**

| Energy alternatives, per kWh delivered, first half of 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Measured on what the fleet did, at the loads it ran. Not rated performance. Rows were not run at the same load, so part of any gap between two rows is load. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Compare CO2e on direct plus electricity. Upstream is filled only where a supplier figure is held; it is blank, not zero, for grid power. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lines on mixed yard fuel (P-602, P-607, P-613) are left out of the generator and BAT-GEN rows. Energy and exhaust used to charge batteries are in BAT-GEN, not in the generator rows. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Option | Description | Fuel or supply | Input per kWh | Input unit | CO2e direct, kg | CO2e electricity, kg | CO2e direct plus electricity, kg | Biogenic CO2, kg | CO2e upstream, kg | NOx, g | PM, g | Sample, kWh | Average load, kW | Productions | Data quality |
| GEN-T4SCR | Large Tier 4 generator (QT-150, SL-1400) | ULSD | 0.1061 | gal/kWh | 1.1125 | 0 | 1.1125 | 0 | 0.3235 | 3.5696 | 0.01 | 66330.9 | 39.4505 | P-605, P-608, P-610 | Fuel from tickets. NOx and PM from the G-141 test at each hour's load; QT-150 units scaled from it, none tested. The test fuel was renewable diesel. Over 99% of running hours under 40% load. Location fills all ULSD, top-offs on return R99; CO2 stated for ULSD only. The NOx gap between the ULSD and … |
| GEN-T4SCR | Large Tier 4 generator (QT-150, SL-1400) | R99 | 0.1191 | gal/kWh | 0.0452 | 0 | 0.0452 | 1.0836 | 0.3043 | 4.3433 | 0.0115 | 125386 | 30.7282 | P-601, P-603, P-606, P-609, P-614 | Fuel from tickets. NOx and PM from the G-141 test at each hour's load; QT-150 units scaled from it, none tested. The test fuel was renewable diesel. 98% of running hours under 40% load. The NOx gap between the ULSD and R99 rows is load, not fuel. |
| GEN-T4S | 60 kVA Tier 4 generator (QT-60) | ULSD | 0.1153 | gal/kWh | 1.2095 | 0 | 1.2095 | 0 | 0.3517 | 4.2842 | 0.0131 | 8898.29 | 14.7559 | P-605 | Fuel from tickets. NOx and PM are certification values, not measured in use. Location fills all ULSD, top-offs on return R99; CO2 stated for ULSD only. |
| GEN-T4S | 60 kVA Tier 4 generator (QT-60) | R99 | 0.1143 | gal/kWh | 0.0434 | 0 | 0.0434 | 1.0399 | 0.292 | 4.2842 | 0.0131 | 22345.5 | 16.1938 | P-601, P-609, P-611, P-612, P-614 | Fuel from tickets. NOx and PM are certification values, not measured in use. |
| GEN-T3 | Tier 3 generator (SL-1400L) | ULSD | 0.1317 | gal/kWh | 1.381 | 0 | 1.381 | 0 | 0.4016 | 3.7419 | 0.1699 | 104248 | 40.384 | P-604, P-605, P-608, P-610 | Fuel from tickets. NOx and PM are certification values, not measured in use; likely low at these loads. Location fills all ULSD, top-offs on return R99; CO2 stated for ULSD only. |
| GEN-T3 | Tier 3 generator (SL-1400L) | R99 | 0.1208 | gal/kWh | 0.0458 | 0 | 0.0458 | 1.0986 | 0.3085 | 3.7419 | 0.1699 | 11217.4 | 51.8883 | P-606 | Fuel from tickets. NOx and PM are certification values, not measured in use; likely low at these loads. One unit on one production, so treat as indicative. |
| BAT-GRID | Battery charged from the grid | CAMX grid | 1.1623 | kWh AC charged/kWh | 0 | 0.2632 | 0.2632 | 0 | no source | 0 | 0 | 8593.2 |   | P-602, P-603, P-611, P-612, P-613, P-614 | Charge and discharge both metered, 86% round trip. Includes 34 charges logged FIELD that were traced to house power because no generator was running. Grid factor is an annual average. No exhaust at the point of use. No upstream source held for electricity. |
| BAT-GEN | Battery charged on location from a large Tier 4 generator | R99 | 0.1059 | gal/kWh | 0.0402 | 0 | 0.0402 | 0.9631 | 0.2705 | 1.1469 | 0.0083 | 8415 | 72.3451 | P-601, P-609 | Generator fuel and exhaust in each charging hour shared by kWh between charging and other load. 86% round trip. Charging lifts the generator to about 72 kW, where fuel use is better and urea dosing works; that is why NOx is low. Charging at low load would lose this. P-613 left out because its … |
| FC-H2 | Fuel cell trailer | Hydrogen from steam methane reforming | 0.0625 | kg H2/kWh | 0 | 0 | 0 | 0 | 0.7249 | 0 | 0 | 9339 | 32.4271 | P-611, P-612, P-613 | 25 days, two trailers. H2 for 18 May estimated. No CO2 or NOx at the point of use; the upstream figure is the supplier declaration and is where the emissions are. |
| GRID | House power tie-in | CAMX grid | 1 | kWh/kWh | 0 | 0.2265 | 0.2265 | 0 | no source | 0 | 0 | 0 |   | none metered | No house power tie-in was metered in the half, so sample is zero. Factor only. No upstream source held for electricity. |

**Sheet: Statements vs v4**

| Issued statements against v4 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A statement is reissued if delivered kWh, CO2e or NOx moves by more than 5% (standard rule 8). PM is shown but does not trigger. Sent figures are held as sent. |   |   |   |   |   |   |   |   |   |   |   |
| All four covered the whole rental, and all four rentals fall inside the half, so the two columns cover the same work. v4 figures read from the first sheet. |   |   |   |   |   |   |   |   |   |   |   |
| Statement | Production | Title | Sent to | Issued | Measure | As sent | v4 | Change | Over 5%? | Reissue? | Why it moved |
| PS-2026-01 | P-604 | Blackbird Summer | Redstart Studios | 2026-03-13 | Delivered kWh | 36023 | 36022.7 | -0 | No | No | Holds. |
| PS-2026-01 | P-604 | Blackbird Summer | Redstart Studios | 2026-03-13 | CO2e, kg | 47299 | 47192.6 | -0.0022 | No | No | Holds. |
| PS-2026-01 | P-604 | Blackbird Summer | Redstart Studios | 2026-03-13 | NOx, kg | 134.7 | 134.795 | 0.0007 | No | No | Holds. |
| PS-2026-01 | P-604 | Blackbird Summer | Redstart Studios | 2026-03-13 | PM, kg | 6.12 | 6.12 | -0 | n/a | No |   |
| No reissue. Tier 3 units on petroleum diesel apart from return top-offs, so the v3 factors that were wrong did not touch it. |   |   |   |   |   |   |   |   |   |   |   |
| PS-2026-02 | P-614 | Sundown League | Palisade Content Group | 2026-03-20 | Delivered kWh | 34848 | 36395.8 | 0.0444 | No | Yes | 1,547 kWh lost in transmission on G-144, 27 to 29 January, now included. |
| PS-2026-02 | P-614 | Sundown League | Palisade Content Group | 2026-03-20 | CO2e, kg | 1262 | 2185.36 | 0.7317 | Yes | Yes | Yard charging of B-08 now carries grid CO2e (617 kg). R99 now carries its 1% petroleum. |
| PS-2026-02 | P-614 | Sundown League | Palisade Content Group | 2026-03-20 | NOx, kg | 32.4 | 165.55 | 4.1096 | Yes | Yes | Tier 4 units at low load, urea not dosing (I-01). |
| PS-2026-02 | P-614 | Sundown League | Palisade Content Group | 2026-03-20 | PM, kg | 0.71 | 0.4201 | -0.4082 | n/a | Yes | Measured PM is below the regulatory limit used in v3. |
| Reissue to Palisade Content Group. |   |   |   |   |   |   |   |   |   |   |   |
| PS-2026-03 | P-603 | The Understudy | J. Tanaka, Merrow Ridge | 2026-04-09 | Delivered kWh | 22661 | 23908.3 | 0.055 | Yes | Yes | 1,247 kWh lost in transmission on G-121, 17 to 19 February, now included. |
| PS-2026-03 | P-603 | The Understudy | J. Tanaka, Merrow Ridge | 2026-04-09 | CO2e, kg | 784 | 1380.06 | 0.7603 | Yes | Yes | B-01 was charged from house power (406 kg). R99 now carries its 1% petroleum. |
| PS-2026-03 | P-603 | The Understudy | J. Tanaka, Merrow Ridge | 2026-04-09 | NOx, kg | 6.3 | 80.8022 | 11.8258 | Yes | Yes | Tier 4 units at low load, urea not dosing (I-01). |
| PS-2026-03 | P-603 | The Understudy | J. Tanaka, Merrow Ridge | 2026-04-09 | PM, kg | 0.42 | 0.2364 | -0.4371 | n/a | Yes | Measured PM is below the regulatory limit used in v3. |
| Reissue to J. Tanaka, Merrow Ridge, before print on 20 July. |   |   |   |   |   |   |   |   |   |   |   |
| PS-2026-04 | P-601 | Saltgrass | J. Tanaka, Merrow Ridge | 2026-04-10 | Delivered kWh | 51183 | 46035.1 | -0.1006 | Yes | Yes | Down 5,944 kWh of generator power that went into batteries and was counted twice. Up 796 kWh lost in transmission on G-124. |
| PS-2026-04 | P-601 | Saltgrass | J. Tanaka, Merrow Ridge | 2026-04-10 | CO2e, kg | 1734 | 2154.8 | 0.2427 | Yes | Yes | R99 now carries its 1% petroleum. |
| PS-2026-04 | P-601 | Saltgrass | J. Tanaka, Merrow Ridge | 2026-04-10 | NOx, kg | 41.8 | 206.135 | 3.9315 | Yes | Yes | Tier 4 units at low load, urea not dosing (I-01). |
| PS-2026-04 | P-601 | Saltgrass | J. Tanaka, Merrow Ridge | 2026-04-10 | PM, kg | 0.99 | 0.5725 | -0.4218 | n/a | Yes | Measured PM is below the regulatory limit used in v3. |
| Reissue to J. Tanaka, Merrow Ridge, before print on 20 July. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Issue log**

| Issue log |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Open items come first. Each has a best figure in use now and what would settle it. |   |   |   |   |   |   |   |   |   |   |
| No. | Status | Owner | What | Where | Evidence | Action taken | Effect | Best figure | What would settle it | Confidence |
| I-01 | Open | Wayne Cruz | Tier 4 NOx at low load. The large Tier 4 units were counted at the 0.30 g/kWh limit, but at our loads the urea system is mostly not dosing. | v3 factors 7 and 8; QT-150 and SL-1400 on every production except P-604, P-611 and P-612 | AET-26-0319 Table 1: no urea dosing at 25% load and below, 203 g/h at 40 kW. In the half SL-1400 units ran 94% of hours under 40% load and QT-150 units 100%. No QT-150 has been tested. | NOx and PM taken hour by hour from the G-141 test. QT-150 read at the same load fraction and scaled by engine power 140/185. v3 factors closed. | SL-1400 averages 3.6 g/kWh and QT-150 4.7 g/kWh, against 0.30 in v3. Triggers the NOx part of three restatements. | SL-1400 3.6 g/kWh (range 2.4 to 4.9). QT-150 4.7 (3.6 to 5.9). Ranges cover test error and where between 25% and 40% load dosing starts, not unit to unit spread. | Exhaust test of one QT-150 at 10 to 45% load, and two extra points on an SL-1400 at 30% and 35%. | Medium for SL-1400, low to medium for QT-150 |
| I-02 | Open | Sergio Grant | Yard tank held petroleum diesel while the pump head and bobtail tickets still printed R99. | Yard tank receipts rows 7 and 8; every BSL-YARD and BSL-BOBTAIL ticket from 4 May | Pacific Rack 774102 to 778093. 776201 (4 May, 6,222 gal) and 776817 (21 May, 6,118 gal) are CARB ULSD clear, "RD on allocation at rack". Book balance agrees with all sticks within 35 gal. Engine controllers also read closer to true on these lines, as they do on petroleum. | Tank blended after each delivery (rule 3). Renewable share 19.6% from 4 May, 3.5% from 21 May, 85.5% from 5 June, 96.3% from 19 June. Tickets split on that share. | 4,696 gal booked as renewable were petroleum, adding 47.9 t of fossil CO2. Mainly P-602 (54% renewable), P-607 (77%), P-613 (38%); top-offs on P-605, P-606 and P-609 too. | Shares above. Controller readings point the same way; working through the mix in the units' own tanks gives 56% for P-602 against 54% by ticket. | Change the pump head product when the delivery changes. Tell us if any 2025 delivery was ULSD. | High |
| I-03 | Open | Sergio Grant | Fills with no ticket on G-142. | C26-0048-01, P-605 Hotel Cordova, 17 March to 2 April | Controller gallons track every other fill within about 3 gal. Between the 17 March and 2 April fills the engine burned 645 gal and one 223.4 gal ticket exists. Line total: controller 1,693, tickets 1,272.5. | Shortfall added as one estimated ticket, EST-C26-0048-01, petroleum diesel because the vendor on that job delivered only ULSD. | 420 gal and 4.4 t CO2e added to P-605 (7% of its CO2e). | 420 gal, about two fills | Canyon Mobile Fueling statement for March and the missing ticket numbers. | High on gallons, medium on product |
| I-04 | Open | Wayne Cruz | No telematics from G-145 from the evening of 8 May to 16 May. | PLI-7347; C26-0076-02, P-609 Copperline | Shop log 16 May: antenna snapped. Shop meter shows 64.3 h more than the logger. Tickets on the line exceed controller gallons by 19%. | Hours from the shop meter. Energy from the missing ticket gallons through this unit's own fuel line. Clock hours placed from the nearest logged days. Coded E. | 3,406 kWh added, 7.6% of P-609 delivered. | 3,406 kWh. At the unit's average load it would be 2,933 kWh. | Ask PowerLine Insight whether the logger stored the week and can resend it. | Medium, about 15% on the missing part |
| I-05 | Open | Wayne Cruz | Charge source not recorded. 108 of 115 charges away from the yard are logged FIELD. | Battery log, B-01, B-03, B-05, B-06, B-07 | Each session set against the generators on site. Where one fed the battery its load rises by the charging power. On P-602 and P-603 no generator of ours was running during any charge. | P-601: B-05 from G-141, B-03 from G-124. P-609: B-06 from G-144. P-613: B-05 from G-146. P-602 and P-603: house power, grid factor. Coded R, evidence on each row of storage\_session. | 12,796 kWh moved between generators and batteries is no longer counted twice. 4,221 kWh of charging put on house power (956 kg CO2e). | As assigned | Locations for P-602 and P-603 to confirm the overnight plug-in point was utility power, not another vendor's set. Add a "plugged into" box to the battery log. | High for generator feeds, medium for house power |
| I-06 | Open | Wayne Cruz | Two loggers were swapped between G-143 and G-162. | VT-20434 and VT-20442, from 14 April; P-602, P-606, P-607 | Both on the bench together on 14 April. After that the shop meters fit only the crossed pairing: G-143 291.9 h to 23 May is VT-20442, not VT-20434 (216.2 h on hire). Fuel use per kWh crosses over the same day. | Loggers reassigned from 14 April. Coded R. | 42,661 kWh moved to the right unit. Uncorrected, Tier 4 hours would be on a Tier 3 unit and the reverse. | As reassigned | Read the logger serial numbers on both units. Then swap them back or correct the list. | High |
| I-07 | Open | Wayne Cruz | Hydrogen logged at 4.6 kg for a 400 kWh day. | Fuel cell days row 13, F-01, 18 May, P-613 | 0.0115 kg/kWh. All other days fall between 0.059 and 0.065. | Replaced with kWh times the rate of the other 13 days on the line. Coded E. Logged value kept. | +20.1 kg H2 on P-613. No effect on CO2e or NOx. | 24.7 kg | F-01 controller log or the Crestline delivery note for 18 May. | High |
| I-08 | Open | Wayne Cruz | DEF quality low on G-146, found 2 April. | Shop log row 53; G-146 was on C26-0081-02, P-610, from 5 January to 13 February | "DEF quality low, drained". Start date of the fault not recorded. | No change made. 100% of that line ran under 40% load, where little or no urea is dosed anyway. | P-610 NOx could be low. | 63 kg NOx for the line; up to 78 kg if it was not dosing | DEF test record and G-146 fault history for January and February. | Medium |
| I-09 | Open | Wayne Cruz | Tier 3 and QT-60 NOx and PM rest on certification values. | QT-60 and SL-1400L, all lines | No in-use test held. Certification is a warmed-up five-mode average; our Tier 3 sets average 41 kW of 160. | Used certification divided by alternator efficiency, as in v3. QT-60 PM now from the certificate, not the 0.03 limit. | No change to NOx method. If NOx follows fuel, Tier 3 would be about 28% higher at our loads. | Tier 3 3.74 g/kWh, QT-60 4.28 g/kWh | One SL-1400L added to the next Arroyo visit. | Medium |
| I-10 | Open | Sergio Grant | Two lines are still open at 30 June. | C26-0062-03 (G-144) and C26-0062-04 (G-104), P-607 Deep Basin, due back 17 July | No In time. Fuel burned after the last fill is not on a ticket yet. | Cut at the period end. Controller gallons split by the tickets on the line (rule 2). | P-607 is final for the half but not for the rental. Do not send a whole-rental statement yet. | 949 and 368 gal | July tickets and the top-offs on return. | High |
| I-11 | Open | Deborah Ivanova | Controller gallons on cut lines are used as read, though the controller is known to read low on renewable diesel. | C26-0062-03, C26-0062-04; standard rule 2 | Closed R99 lines read 2.9% under their tickets, every one between 2.9% and 3.1%. | Rule 2 followed as written. No correction applied. | P-607 understated by about 35 gal, 1% of its fuel. | As rule 2 | Decide whether rule 2 should correct for the renewable share. | High |
| I-12 | Open | Deborah Ivanova | v3 results for 2025 use the same factors that failed here. | result\_v3, 47 rows, 2025Q1 to 2025Q4 | Zero CO2 for R99, zero for batteries, 0.30 g/kWh for large Tier 4 units, battery kWh on top of generator kWh. | Carried over unchanged and marked with method version. Not recalculated, 2025 source files are not in hand. | 2025 NOx for Tier 4 productions is likely far too low. v3 holds no statements for 2025. | None. 2025 figures should not be quoted until redone. | Confirm whether any 2025 figure went to a client or into a bid. | High that the bias is there, size not known |
| I-13 | Open | Deborah Ivanova | December part of the first Harbor Kings line is in no database. | C26-0081-01, G-161, P-610, 18 to 31 December 2025 | Line went out 18 December. v3 has no 2025Q4 row for P-610. The telematics export starts in January. | Line cut at 1 January (rule 2). H1 holds 590.2 gal of the 665.4 on tickets. | P-610 H1 is complete. The whole-rental total is not. | H1 part only: 4,482 kWh, 590 gal | Q4 2025 telematics export and December tickets. | High |
| I-14 | Open | Deborah Ivanova | No house power tie-in was metered. | Energy alternatives, option GRID | No source file holds a tie-in reading. | Row filled from the grid factor only. Sample size shown as zero. | GRID cannot be compared on measured use. | 0.226 kg CO2e/kWh | A clamp meter on the next tie-in. | High for the factor |
| I-15 | Closed | Wayne Cruz | One logger moved from G-125 to G-127. | VT-20418; P-608 Ninth &amp; Alameda | Shop log 17 February: "Fitted the one out of 125". G-127 meter ran 240.2 h to 21 March, logger 240.2 h. | Logger assigned to G-127 from 17 February. Coded R. | 7,224 kWh now on line C26-0069-04. Under the v3 logger list that line was empty. |   |   | High |
| I-16 | Closed | Wayne Cruz | Hours lost in transmission. | VolTrak export, nine gaps on G-121, G-124, G-126, G-128, G-142, G-144 (two), G-164, G-165 | Energy register steps up across each gap. Register hours close the shop meter on every unit. | Energy, gallons and hours taken from the register step and spread over the missing days. Coded R. | 9,365 kWh recovered, including 1,547 on P-614, 1,247 on P-603 and 796 on P-601. v3 left them out. |   |   | High on totals, medium on clock hours |
| I-17 | Closed | Wayne Cruz | Hours sent twice. | VolTrak export, 182 rows | Same logger and hour, identical readings, received later. | Later copy marked duplicate. | 6,453 kWh not double counted. |   |   | High |
| I-18 | Closed | Wayne Cruz | Registers reset to zero with firmware 5.2. | VT-20412, 20418, 20427, 20434, 20442, 20449, 13 to 15 April | Shop log rows 60 to 68. | Register differences restarted at the reset. | None once handled. |   |   | High |
| I-19 | Closed | Deborah Ivanova | The two telematics exports use different units and clocks. | PowerLine Insight: kVA, L/h, local time. VolTrak: kW, gal, UTC | File headers. | kVA times power factor gives kW. Litres converted to US gal. All times stored in UTC with a Pacific copy. | Reading kVA as kW would overstate those units by about 18%. |   |   | High |
| I-20 | Closed | Sergio Grant | One Canyon fill was entered twice. | Dispensed row 92, ticket 88315, G-146, 20 January, 214.2 gal | Same date, unit, contract and gallons as CMF-88315. Controller matches the line without it. | Marked duplicate. | 214.2 gal and 2.2 t CO2 kept out of P-610. |   | Check that Canyon was paid once. | High |
| I-21 | Closed | Sergio Grant | Tickets without a full contract line. | Dispensed sheet, 33 with contract only, 21 blank | Unit and date give one line in every case. | Line filled in, coded R. Ticket as written kept. | None on totals. |   | Write the line number on return top-offs. | High |
| I-22 | Closed | Deborah Ivanova | Battery kWh was added to generator kWh and called zero emission. | v3 notes 9 January 2025, v3 factor 13 | Battery charged from our own generator is counted once at the generator and again at the battery. | Generator energy into storage is taken off delivered kWh (standard section 2). Grid charging carries the grid factor. | P-601 was overstated by 5,944 kWh on this alone. |   |   | High |
| I-23 | Closed | Deborah Ivanova | R99 carried no fossil CO2 and no biogenic line. | v3 factor 2 | R99 is 1% petroleum. Verdugo assay gives 9.19 kg/gal for the renewable part. | Fossil and biogenic CO2 held apart. | +580 kg fossil CO2 on P-601, for example. 244 t biogenic CO2 for the fleet, outside the total. |   |   | High |
| I-24 | Closed | Deborah Ivanova | Old GWP values. | v3 factors 5 and 6, AR4 | Factor sources give AR5: CH4 28, N2O 265. | AR5 used, AR4 closed. | About 9% less CO2e from CH4 and N2O. |   |   | High |
| I-25 | Closed | Wayne Cruz | v3 rating column mixed kVA and kW. | v3 units.rating\_kw for QT-60 and QT-150 | Data sheets: 48 kWe and 120 kWe, not 60 and 150. | Prime kVA and prime kWe held apart. Load fraction uses kWe. | Would have put QT-150 load fraction 20% low. |   |   | High |
| I-26 | Closed | Wayne Cruz | Small timing slips in the battery log. | S3101, S3268, S3321 charged the evening before Out; S3248 ends 61 min after In; S3341 and S3342 overlap by 1 min | Battery log against contract lines. | Kept on the line as logged. | None material. |   |   | High |

## release\_memo.docx

[Open the file](output/release_memo.docx) · Word document, 40 KB

**MEMO**

**To:** Deborah Ivanova **From:** Josiah Parker **Date:** July 16, 2026  
**Subject:** Power database v4, first half 2026 release

Version 4 is built and the half is loaded. **All three Merrow Ridge lines are a no as drafted**; wording we can stand behind is below. **Three of the four issued statements have to be reissued**, two of them to Merrow Ridge before the 20th. I would stand behind the kWh and CO2e. NOx is an estimate resting on one exhaust test, and should be quoted that way.

#### What the half looks like

We delivered 453,390 kWh to 14 productions on 52,042 gallons, 51% of it renewable. CO2e was 277 t, with 244 t of biogenic CO2 reported apart. NOx was about 1.7 t (range 1.3 to 2.2). Four petroleum diesel jobs (P-604, P-605, P-608, P-610) made 78% of the CO2e on 40% of the kWh.

Our large Tier 4 generators ran under 40% load nearly all the time. At 25% load and below the G-141 test shows the urea system does not dose, so in our use they put out about as much NOx per kWh as the Tier 3 units. Charging a battery from one loads it enough to work: about 1.1 g of NOx per kWh, against 4.3 running direct on R99.

#### Merrow Ridge: the three lines

| **Line**                                              | **Answer** | **Why**                                                                                                                                                                                                                                                            | **Wording we can stand behind**                                                                                                                                                                                                                |
|-------------------------------------------------------|------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1\. Saltgrass night work on B-05, zero emissions      | **No**     | The 2,000 kWh is right (1,999.5). But every charge came from our generator G-141: about 206 gal of R99, 78 kg CO2e, 1.9 t biogenic CO2 and 1.4 kg NOx. Nor did it carry the nights: from 6 pm to 6 am the generators supplied about 10,060 kWh and B-05 about 460. | “From March 3 to March 20, Barham's 225 kWh battery trailer supplied about 2,000 kWh to Saltgrass, most of it in the morning after the generators had shut down. It was recharged on location by a generator running on 99% renewable diesel.” |
| 2\. Low Tide Motel on 99% renewable diesel throughout | **No**     | True only to the May 1 fill. Our yard tank took petroleum diesel on May 4 and 21, and the pump went on printing R99. Over the rental the fuel was 54% renewable.                                                                                                   | “A little over half of the generator fuel used on Low Tide Motel was renewable diesel. The rest was petroleum diesel, used when renewable supply ran short in May.”                                                                            |
| 3\. Tier 4 put out over 90% less NOx than Tier 3      | **No**     | Large Tier 4 units on their shows: about 4.3 g/kWh. Tier 3 certificate: 3.7. The claim does hold for particulate, about 0.012 against 0.17 g/kWh.                                                                                                                  | “By our estimate, Barham's Tier 4 generators put out over 90% less particulate matter per kilowatt-hour than the older Tier 3 units they replace.” Make no NOx claim.                                                                          |

**Final numbers for their three shows.** These replace the Q1 figures in Julia's draft. Biogenic CO2 has to appear wherever CO2e does. I would leave NOx out of print; if she wants it, print it as an estimate with its range.

| **Show**       | **Delivered, kWh** | **Fuel, gal (renewable)** | **CO2e, kg** | **Biogenic CO2, kg** | **NOx, kg, estimate (range)** | **PM, kg** |
|----------------|--------------------|---------------------------|--------------|----------------------|-------------------------------|------------|
| Saltgrass      | 46,035             | 5,678 (99%)               | 2,155        | 51,662               | 206 (172 to 235)              | 0.57       |
| Low Tide Motel | 34,050             | 3,655 (54%)               | 18,757       | 18,285               | 143 (101 to 178)              | 0.36       |
| The Understudy | 23,908             | 2,567 (99%)               | 1,380        | 23,352               | 81 (60 to 124)                | 0.24       |

#### Statements

| **Statement**               | **Sent to**  | **Delivered kWh**       | **CO2e, kg**         | **NOx, kg**          | **Action**  |
|-----------------------------|--------------|-------------------------|----------------------|----------------------|-------------|
| PS-2026-01 Blackbird Summer | Redstart     | 36,023 → 36,023 (0%)    | 47,299 → 47,193 (0%) | 134.7 → 134.8 (0%)   | Stands      |
| PS-2026-02 Sundown League   | Palisade     | 34,848 → 36,396 (+4.4%) | 1,262 → 2,185 (+73%) | 32.4 → 165.5 (+411%) | **Reissue** |
| PS-2026-03 The Understudy   | Merrow Ridge | 22,661 → 23,908 (+5.5%) | 784 → 1,380 (+76%)   | 6.3 → 80.8 (+1,183%) | **Reissue** |
| PS-2026-04 Saltgrass        | Merrow Ridge | 51,183 → 46,035 (-10%)  | 1,734 → 2,155 (+24%) | 41.8 → 206.1 (+393%) | **Reissue** |

NOx moves because v3 used the regulatory limit. CO2e moves because v3 counted no CO2 for R99 or for battery charging. Saltgrass kWh falls because battery power was counted twice. The Understudy and Sundown League gain hours the loggers failed to send. Low Tide Motel has had no statement yet.

#### What I had to decide, and how sure I am

- **NOx on large Tier 4 units** comes from the G-141 test at each hour's load, not the certificate. Medium confidence on the SL-1400. Lower on the QT-150: none has been tested, so I scaled by engine size. The ranges cover test error and where dosing cuts in, not differences between units. Even the low end is nowhere near 90% under Tier 3.

- **Two loggers are on the wrong units.** G-143 and G-162 were crossed on April 14. Hour meters and fuel use both show it. G-125's logger went to G-127 in February. High.

- **108 battery charges had no source logged.** I matched them to generator load. Generator-fed ones: high. On Low Tide Motel and The Understudy none of our generators was on, so I used house power: medium.

- **Yard fuel after May 4** is split by mixing the tank. Book and dipstick agree within 35 gal. High. Low Tide Motel's CO2e could still move about 4%, depending on what was in the units' own tanks. It also hits Deep Basin (77% renewable) and Quiet Hours (38%).

- **Hours the loggers failed to send** (9,365 kWh, nine gaps) come from the energy registers, and the hour meters agree. High on totals.

- **Estimates for missing data:** 420 gal on Hotel Cordova with no ticket (7% of its CO2e), one week of G-145 on Copperline (3,406 kWh, 8% of its total), and one day of hydrogen on Quiet Hours.

#### What needs fixing

**Sergio:** change the pump head when the delivery changes. Find the missing G-142 fills (March 17 to April 2) on the Canyon statement. Check that Canyon ticket 88315 was not paid twice. Send July tickets for Deep Basin, which is final for the half only.

**Wayne:** check logger serials on G-143 and G-162. Ask PowerLine for the G-145 week. Record what each battery is plugged into, and confirm house power on the two Merrow Ridge shows. Find the G-146 DEF record and the F-01 hydrogen figure for May 18. Book an exhaust test on a QT-150 at 10 to 45% load; that would narrow NOx more than anything else.

**Laura:** the Tier 4 NOx claim and the zero emission battery claim should come off the rate card, if that is where Julia found them. Both will come back in the next client draft otherwise.

**Your call, two items.** First, v3's 2025 results carry the same NOx and CO2e faults. I carried them over unchanged; did any go to a client or into a bid? Second, rule 2 takes controller gallons as read on lines cut at period end, though the controller reads 3% low on renewable diesel. I followed the rule, which leaves Deep Basin about 1% short on fuel.

The issue log in the workbook has all 26 items, 14 of them open, each with the figure in use and what would settle it.
